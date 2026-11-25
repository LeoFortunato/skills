---
name: lightning-studio-bootstrap
description: Bootstrap, provision, and configure Lightning AI Studios end-to-end. Use when spinning up a cloud studio, cloning a remote repository, downloading external weights or datasets, verifying cryptographic checksums, and bootstrapping the project environment.
---

# Lightning AI Studio Bootstrap & Provisioning

Automate the lifecycle of creating, starting, provisioning, and validating cloud environments on Lightning AI Studios with repository cloning, asset acquisition, cryptographic integrity verification, and environment bootstrapping.

## Core Workflow

```
1. Resolve Org & Teamspace
       │
       ▼
2. Create / Start Studio (Start on CPU for low cost)
       │
       ▼
3. Clone / Update Repository
       │
       ▼
4. Provision Assets & External Dependencies (Downloads + Checksum Audit)
       │
       ▼
5. Environment Bootstrap & Sanity Verification
       │
       ▼
6. Ready for Interactive Work, Training, or Machine Switch (GPU)
```

---

## 1. Resolve Org & Teamspace

Never guess or hardcode teamspaces. Resolve in this order:

1. Explicit user parameter or `--teamspace <owner>/<teamspace>`.
2. Existing configuration: `lightning config get teamspace` or env vars (`LIGHTNING_ORG`, `LIGHTNING_TEAMSPACE`).
3. Query accessible memberships via the API and set default:

```bash
# List available teamspaces
lightning api /v1/memberships | jq -r '.memberships[] | [.ownerType, .name, .projectId] | @tsv'

# For scoped API keys or to set default:
lightning config set teamspace "<owner-slug>/<teamspace-name>"
```

---

## 2. Studio Initialization & Hardware Tier

Always start the Studio on **CPU** (`Machine.CPU` / `--machine CPU`) during repository cloning, downloading, and environment setup to minimize compute cost. Switch to GPU only when active training or heavy GPU execution begins.

### CLI

```bash
# Start studio compute (creates if missing)
lightning studio start --name "<studio-name>" --teamspace "<owner>/<teamspace>" --machine CPU --create
```

### Python SDK (`lightning_sdk`)

```python
from lightning_sdk import Machine, Studio, Teamspace

ts = Teamspace("<teamspace-name>", org="<org-slug>")  # or user="<username>"
studio = Studio(name="<studio-name>", teamspace=ts, create_ok=True)

if studio.status != "Running":
    studio.start(machine=Machine.CPU)
```

---

## 3. Remote Repository Provisioning

Execute idempotent repository setup inside the Studio:

```bash
# Clone if missing, or fetch latest if already present
REPO_URL="<git-repository-url>"
REPO_DIR="<target-directory-name>"
BRANCH_OR_TAG="<optional-branch-or-commit>"

if [ ! -d "$REPO_DIR" ]; then
  git clone "$REPO_URL" "$REPO_DIR"
  if [ -n "$BRANCH_OR_TAG" ]; then
    git -C "$REPO_DIR" checkout "$BRANCH_OR_TAG"
  fi
else
  git -C "$REPO_DIR" pull --ff-only || true
fi
```

Via Python SDK:

```python
out, code = studio.run_with_exit_code(f"""
if [ ! -d "{repo_dir}" ]; then
  git clone "{repo_url}" "{repo_dir}"
else
  git -C "{repo_dir}" pull --ff-only || true
fi
""")
if code != 0:
    raise RuntimeError(f"Git clone failed: {out}")
```

---

## 4. Asset & Dataset Acquisition, Extraction, and Integrity Verification

When tasks require external model checkpoints, weights, datasets, or pinned source dependencies not tracked in Git:

### Strategy A: Direct Remote Download
1. Create designated asset directories (e.g. `.local-assets/`, `weights/`, `data/`).
2. Download via resilient HTTP/S3 fetch (`curl -fSL`, `wget -q -c`, `hf download`, etc.).
3. If pinned third-party source repos are required, clone and checkout the exact target commit.

### Strategy B: Local-to-Remote Upload & Archive Extraction
For local datasets, pre-acquired archives, or private files:
1. Upload archive and manifest files via SDK (`studio.upload_file`) or CLI (`lightning cp`).
2. Extract archives directly on remote Studio compute:
   ```bash
   # Zip archives
   unzip -q -o "<path/to/archive.zip>" -d "<target/extract/dir>"
   # Tar archives
   tar -xzf "<path/to/archive.tar.gz>" -C "<target/extract/dir>"
   ```

### Integrity & Structural Verification
Always verify cryptographic hashes and dataset volume before downstream training:
1. **Cryptographic verification**:
   ```bash
   TARGET_FILE="<path/to/downloaded-asset>"
   EXPECTED_SHA256="<expected-hex-digest>"

   if [ -n "$EXPECTED_SHA256" ]; then
     ACTUAL_SHA256=$(sha256sum "$TARGET_FILE" | awk '{print $1}')
     if [ "$ACTUAL_SHA256" != "$EXPECTED_SHA256" ]; then
       echo "Checksum mismatch! Expected: $EXPECTED_SHA256, Got: $ACTUAL_SHA256" >&2
       exit 1
     fi
     echo "Checksum verified: $ACTUAL_SHA256"
   fi
   ```
2. **Dataset structural audit**:
   ```bash
   # Compare extracted file count against manifest row counts
   IMAGE_COUNT=$(find "<dataset-dir>/train" -type f | wc -l)
   echo "Extracted files count: $IMAGE_COUNT"
   ```

---

## 5. Dependency Resolution & Pre-flight Verification

Bootstrap the project environment according to the project's tooling (`uv`, `pip`, `conda`, `poetry`, `npm`, etc.):

```bash
# Python uv project — this repository requires uv:
cd "$REPO_DIR"
uv sync --all-groups

# Run pre-flight health check / test suite if provided by the repo
if [ -f "scripts/bootstrap_check.py" ]; then
  uv run scripts/bootstrap_check.py
fi
```

---

## 6. Machine Switching & Lifecycle Management

- **Switch to GPU**: When ready for compute-heavy workloads, switch machine without recreating:
  ```python
  studio.switch_machine(Machine.L4)  # Machine.A100, Machine.T4, etc.
  ```
- **Stop Compute When Inactive**: Release billable compute when provisioning or execution finishes:
  ```python
  studio.stop()  # Keeps filesystem and storage intact
  ```

---

## Complete Automation Recipe

For full standalone Python provisioning scripts and patterns, refer to [references/automation_recipes.md](references/automation_recipes.md).
