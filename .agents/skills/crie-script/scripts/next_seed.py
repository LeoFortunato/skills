#!/usr/bin/env python3
"""Discover the latest training run script, its version, and compute the next auto-incremental seed (+1234)."""

from __future__ import annotations

import argparse
import glob
import re
import sys
from pathlib import Path

DEFAULT_SEED_DELTA = 1234
BENCHMARK_SPLIT_SEED = 20260821


def find_runs(scripts_dir: Path) -> list[dict[str, int | str]]:
    """Scan scripts directory for run_lightning_decision_v*.sh scripts."""
    pattern = str(scripts_dir / "run_lightning_decision_*.sh")
    run_files = glob.glob(pattern)
    runs = []

    for file_path_str in sorted(run_files):
        path = Path(file_path_str)
        filename = path.name
        match = re.search(r"_v(\d+)", filename)
        if not match:
            continue
        version = int(match.group(1))

        content = path.read_text(encoding="utf-8")
        training_seeds = re.findall(r"--seed\s+(\d+)", content)
        # Filter out split/fisher/benchmark constants
        seeds = [int(s) for s in training_seeds if int(s) != BENCHMARK_SPLIT_SEED]
        run_seed = seeds[0] if seeds else None

        runs.append({
            "version": version,
            "filename": filename,
            "path": str(path),
            "seed": run_seed,
        })

    runs.sort(key=lambda r: int(r["version"]))
    return runs


def main() -> int:
    parser = argparse.ArgumentParser(description="Find latest run and calculate next seed.")
    parser.add_argument(
        "--scripts-dir",
        type=Path,
        default=Path(__file__).resolve().parents[4] / "scripts",
        help="Path to scripts directory (default: workspace scripts/)",
    )
    parser.add_argument(
        "--source-version",
        type=int,
        help="Derive seed specifically from this version instead of the latest",
    )
    parser.add_argument(
        "--delta",
        type=int,
        default=DEFAULT_SEED_DELTA,
        help="Seed increment delta (default: 1234)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as machine-readable JSON",
    )
    args = parser.parse_args()

    runs = find_runs(args.scripts_dir)
    if not runs:
        print(f"No run scripts found in {args.scripts_dir}", file=sys.stderr)
        return 1

    if args.source_version is not None:
        matched = [r for r in runs if r["version"] == args.source_version]
        if not matched:
            print(f"Version v{args.source_version} not found in {args.scripts_dir}", file=sys.stderr)
            return 1
        source_run = matched[0]
    else:
        source_run = runs[-1]

    source_version = int(source_run["version"])
    source_seed = int(source_run["seed"]) if source_run["seed"] is not None else 0
    next_version = int(runs[-1]["version"]) + 1 if args.source_version is None else source_version + 1
    next_seed = source_seed + args.delta

    if args.json:
        import json
        print(json.dumps({
            "latest_version": runs[-1]["version"],
            "latest_filename": runs[-1]["filename"],
            "source_version": source_version,
            "source_seed": source_seed,
            "next_version": next_version,
            "next_seed": next_seed,
            "suggested_filename": f"run_lightning_decision_v{next_version}_training.sh",
        }, indent=2))
    else:
        print(f"Latest run script: v{runs[-1]['version']} ({runs[-1]['filename']})")
        print(f"Source run: v{source_version} (seed: {source_seed})")
        print(f"Next version: v{next_version}")
        print(f"Next auto-incremental seed: {next_seed} (source_seed {source_seed} + {args.delta})")
        print(f"Suggested filename: run_lightning_decision_v{next_version}_training.sh")

    return 0


if __name__ == "__main__":
    sys.exit(main())
