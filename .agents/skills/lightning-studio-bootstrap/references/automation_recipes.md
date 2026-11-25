# Lightning AI Studio Provisioning Recipes

Standalone, reusable Python automation patterns for creating, starting, provisioning, and bootstrapping repositories and assets on Lightning AI.

## 1. End-to-End Bootstrap Script Pattern

This script can run locally via `uv run --with lightning-sdk python bootstrap_studio.py` or directly in CI/CD.

```python
#!/usr/bin/env python3
"""
Agnostic Lightning Studio Provisioning Script.
Provisions a studio, clones an arbitrary git repo, downloads external assets,
validates checksums, and bootstraps dependencies.
"""

from __future__ import annotations

import argparse
import sys
from typing import NamedTuple

from lightning_sdk import Machine, Studio, Teamspace


class AssetSpec(NamedTuple):
    download_url: str
    target_path: str
    expected_sha256: str | None = None


def resolve_teamspace(teamspace_arg: str | None = None) -> Teamspace:
    """Resolve Teamspace from argument, config, or user prompt."""
    if teamspace_arg:
        if "/" in teamspace_arg:
            owner, name = teamspace_arg.split("/", 1)
            return Teamspace(name, org=owner)
        return Teamspace(teamspace_arg)
    
    # Fallback to lightning config default
    import subprocess
    try:
        ts_str = subprocess.check_output(
            ["lightning", "config", "get", "teamspace"],
            text=True
        ).strip()
        if "/" in ts_str:
            owner, name = ts_str.split("/", 1)
            return Teamspace(name, org=owner)
        return Teamspace(ts_str)
    except Exception:
        raise ValueError(
            "Could not resolve teamspace automatically. Please pass --teamspace <owner>/<name>."
        )


def run_remote_command(studio: Studio, cmd: str, description: str) -> None:
    """Execute a shell command inside the running studio with error checking."""
    print(f"\n[Remote] Executing: {description}...")
    out, code = studio.run_with_exit_code(cmd)
    if out.strip():
        print(out.strip())
    if code != 0:
        print(f"Error: command failed with exit code {code}", file=sys.stderr)
        raise RuntimeError(f"Step '{description}' failed.")


def provision_studio(
    studio_name: str,
    teamspace: Teamspace,
    repo_url: str,
    repo_dir: str,
    branch_or_commit: str | None = None,
    assets: list[AssetSpec] | None = None,
    git_submodules: list[tuple[str, str, str]] | None = None,
    bootstrap_cmd: str | None = None,
) -> None:
    print(f"Connecting to Studio '{studio_name}' in teamspace '{teamspace.name}'...")
    studio = Studio(name=studio_name, teamspace=teamspace, create_ok=True)

    if studio.status != "Running":
        print(f"Starting compute on CPU for cost-effective provisioning...")
        studio.start(machine=Machine.CPU)
        print(f"Studio compute is active ({studio.status}).")

    # Step 1: Clone or update repository
    clone_script = f"""
    if [ ! -d "{repo_dir}" ]; then
      git clone "{repo_url}" "{repo_dir}"
      {f'git -C "{repo_dir}" checkout "{branch_or_commit}"' if branch_or_commit else ''}
    else
      git -C "{repo_dir}" pull --ff-only || true
    fi
    """
    run_remote_command(studio, clone_script, f"Clone/pull repository '{repo_url}'")

    # Step 2: Download external assets & verify checksums
    if assets:
        for asset in assets:
            dl_script = f"""
            mkdir -p "$(dirname "{asset.target_path}")"
            curl -fSL "{asset.download_url}" -o "{asset.target_path}"
            """
            run_remote_command(studio, dl_script, f"Download asset {asset.download_url}")

            if asset.expected_sha256:
                check_script = f"""
                actual_sha=$(sha256sum "{asset.target_path}" | awk '{{print $1}}')
                if [ "$actual_sha" != "{asset.expected_sha256}" ]; then
                  echo "Checksum mismatch for {asset.target_path}!" >&2
                  echo "Expected: {asset.expected_sha256}, Got: $actual_sha" >&2
                  exit 1
                fi
                echo "Checksum verified: $actual_sha"
                """
                run_remote_command(studio, check_script, f"Verify checksum for {asset.target_path}")

    # Step 3: Pinned external source dependencies (if any)
    if git_submodules:
        for sub_url, sub_path, sub_commit in git_submodules:
            sub_script = f"""
            if [ ! -d "{sub_path}" ]; then
              mkdir -p "$(dirname "{sub_path}")"
              git clone "{sub_url}" "{sub_path}"
              git -C "{sub_path}" checkout "{sub_commit}"
            fi
            """
            run_remote_command(studio, sub_script, f"Clone pinned dependency '{sub_url}' at {sub_commit}")

    # Step 4: Bootstrap environment / run pre-flight check
    if bootstrap_cmd:
        run_remote_command(studio, f"cd '{repo_dir}' && {bootstrap_cmd}", "Environment bootstrap")

    print(f"\nProvisioning complete for studio '{studio_name}'!")


def parse_args():
    parser = argparse.ArgumentParser(description="Provision Lightning AI Studio")
    parser.add_argument("--name", required=True, help="Studio name")
    parser.add_argument("--teamspace", help="Teamspace in owner/name format")
    parser.add_argument("--repo-url", required=True, help="Git repository URL")
    parser.add_argument("--repo-dir", help="Directory name for cloned repo")
    parser.add_argument("--branch", help="Git branch or commit")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    ts = resolve_teamspace(args.teamspace)
    target_dir = args.repo_dir or args.repo_url.rstrip("/").split("/")[-1].replace(".git", "")
    provision_studio(
        studio_name=args.name,
        teamspace=ts,
        repo_url=args.repo_url,
        repo_dir=target_dir,
        branch_or_commit=args.branch,
    )
```

## 2. Dataset Upload & Remote Archive Extraction Pattern

Use when datasets or large archives reside locally and need to be transferred to the Studio, unpacked, and verified:

```python
#!/usr/bin/env python3
"""
Agnostic Dataset Transfer and Remote Extraction.
Uploads archives/manifests to a studio, decompresses them remotely, and audits file counts.
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path
from lightning_sdk import Studio, Teamspace


def upload_and_extract_dataset(
    studio: Studio,
    archive_local_path: str,
    remote_dest_dir: str,
    manifest_files: list[str] | None = None,
    expected_file_counts: dict[str, int] | None = None,
) -> None:
    """Uploads an archive and metadata files to studio, unzips remotely, and validates file counts."""
    archive_name = Path(archive_local_path).name
    remote_archive_path = f"{remote_dest_dir}/{archive_name}"

    studio.run(f"mkdir -p {remote_dest_dir}")

    # 1. Upload manifest files (CSVs, JSONs, metadata)
    if manifest_files:
        for mf in manifest_files:
            mf_name = Path(mf).name
            print(f"Uploading metadata manifest: {mf_name}...")
            studio.upload_file(mf, remote_path=f"{remote_dest_dir}/{mf_name}")

    # 2. Upload main archive
    print(f"Uploading archive: {archive_name} ({os.path.getsize(archive_local_path) / (1024*1024):.1f} MB)...")
    start_time = time.time()
    studio.upload_file(archive_local_path, remote_path=remote_archive_path)
    print(f"Upload complete in {time.time() - start_time:.1f}s.")

    # 3. Decompress remotely
    print(f"Extracting {archive_name} on remote studio...")
    if archive_name.endswith(".zip"):
        extract_cmd = f"cd {remote_dest_dir} && unzip -q -o {archive_name}"
    elif archive_name.endswith((".tar.gz", ".tgz")):
        extract_cmd = f"cd {remote_dest_dir} && tar -xzf {archive_name}"
    elif archive_name.endswith((".tar", ".tar.bz2")):
        extract_cmd = f"cd {remote_dest_dir} && tar -xf {archive_name}"
    else:
        raise ValueError(f"Unsupported archive format: {archive_name}")

    out, code = studio.run_with_exit_code(extract_cmd)
    if code != 0:
        raise RuntimeError(f"Remote extraction failed: {out}")

    # 4. Audit structural file counts
    if expected_file_counts:
        for sub_dir, expected_count in expected_file_counts.items():
            count_cmd = f"find {remote_dest_dir}/{sub_dir} -type f | wc -l"
            out, code = studio.run_with_exit_code(count_cmd)
            actual_count = int(out.strip())
            print(f"Verified '{sub_dir}': {actual_count} files (expected {expected_count})")
            if actual_count != expected_count:
                raise ValueError(
                    f"Count mismatch in '{sub_dir}': expected {expected_count}, found {actual_count}"
                )

    print("Dataset upload, extraction, and structural verification completed successfully!")
```

## 3. Best Practices & Invariants

1. **Start on CPU**: Always provision storage, clone repos, and download weights on CPU compute to avoid wasting GPU credits.
2. **Switch to GPU On Demand**: Use `studio.switch_machine(Machine.<TYPE>)` once data and environment preparation succeed.
3. **Always Verify Checksums**: Ensure large binaries, model weights, and tar archives match their expected cryptographic hash before starting workflows.
4. **Audit Dataset Structure**: Verify extracted file counts against dataset manifest rows before initiating training runs.
5. **Clean Detach or Stop**: When setup completes and no immediate active job is running, call `studio.stop()` to pause compute billing while preserving the disk state.

