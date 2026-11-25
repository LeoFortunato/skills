---
name: modal-bootstrap
description: Provision, upload assets, and bootstrap persistent Modal Volumes and cloud storage environments. Use strictly when the user explicitly requests to prepare, bootstrap, migrate, or set up the Modal environment.
---

# Modal Cloud Storage Bootstrap & Environment Provisioning

Operational standard for provisioning, uploading, and validating persistent assets on [Modal](https://modal.com) (`<VOLUME_NAME>` Volume mounted at `/storage`).

---

## 1. Activation Scope & Execution Authority

- **Strict Activation Constraint:** Invoke this skill **exclusively** when the user explicitly asks to set up, bootstrap, migrate, or prepare the Modal environment/storage (e.g., "preparar o ambiente no modal", "fazer setup no modal", "provisionar storage do modal", "migrar conta do modal").
- **Do Not Use for Training Runs:** Routine training, hyperparameter configuration, or daily monitoring belong strictly to `modal-training`.
- **User Execution Authority:** Modal commands mutate cloud state and authentication credentials. Provide exact, copy-ready commands; execution is conducted by the user.

---

## 2. Asset Inventory Pattern

Resolve local datasets, pretrained checkpoints, and optional pinned source dependencies from the project's local assets directory (e.g., `.local-assets/` or `<LOCAL_ASSETS_DIR>`) before uploading:

| Asset Category | Local Source Example | Target Volume Path | Purpose |
|---|---|---|---|
| **Dataset Archive** | `<LOCAL_ASSETS_DIR>/<dataset>.tar` | `datasets/<dataset>.tar` | Consolidated dataset archive for container image baking or fast local SSD staging (`/tmp`). |
| **Pretrained Checkpoints** | `<LOCAL_ASSETS_DIR>/checkpoints/<checkpoint>.pt` | `checkpoints/<checkpoint>.pt` | Pretrained backbone or teacher weights. |
| **Pinned Source (Optional)** | `<LOCAL_ASSETS_DIR>/source/` | `source/` | Optional pinned external implementation fallback if not installed via image packages. |

---

## 3. Bootstrap Workflow Playbook

### Step 1: Account Authentication & Workspace Setup
Authenticate the local environment with the target Modal account or workspace:
```bash
uv run modal setup
```
Verify which account/workspace is currently active:
```bash
uv run modal profile current
```

---

### Step 2: Pack Local Tar Archives (Optional)
When uploading raw dataset directories, pack them into `.tar` archives first (stripping macOS extended attributes to prevent `LIBARCHIVE.xattr` pax header warnings on Linux):
```bash
COPYFILE_DISABLE=1 tar --no-xattrs -cf <LOCAL_ASSETS_DIR>/<dataset>.tar -C <LOCAL_ASSETS_DIR> <dataset_dir>
```

---

### Step 3: Create & Upload Datasets to Persistent Volume
Create the persistent volume if it does not exist yet:
```bash
uv run modal volume create <VOLUME_NAME>
```

Upload the consolidated dataset archive(s):
```bash
uv run modal volume put <VOLUME_NAME> <LOCAL_ASSETS_DIR>/<dataset>.tar datasets/<dataset>.tar
```

---

### Step 4: Upload Pretrained Checkpoints
Upload pretrained backbone or initial checkpoints into `/storage/checkpoints`:
```bash
uv run modal volume put <VOLUME_NAME> <LOCAL_ASSETS_DIR>/checkpoints/<checkpoint_file> checkpoints/<checkpoint_file>
```

---

### Step 5: Upload Pinned External Source (Optional Fallback)
If the Modal training script supports a volume-mounted source fallback:
```bash
uv run modal volume put <VOLUME_NAME> <LOCAL_ASSETS_DIR>/source source
```

---

### Step 6: PyTorch Inductor Pre-compiled Profile (Optional)
If running `torch.compile` workloads with reduced cold-start JIT compilation latency, pre-generate and persist compiler cache artifacts using the project's profiling script (when present):
```bash
uv run modal run <PROFILE_SCRIPT> --variant <MODEL_VARIANT> --batch-size <BATCH_SIZE>
```

---

### Step 7: Integrity & Layout Audit
Verify all uploaded paths, directories, and file sizes in the volume:
```bash
# List volume root
uv run modal volume ls <VOLUME_NAME>

# Verify datasets and checkpoints directories
uv run modal volume ls <VOLUME_NAME> datasets
uv run modal volume ls <VOLUME_NAME> checkpoints
```

Expected volume layout:
```text
/storage/
├── datasets/
│   └── <dataset>.tar
├── checkpoints/
│   └── <checkpoint_file>
├── runs/
└── compile_profiles/ (optional)
    └── <gpu>_<variant>_b<batch_size>/
```
Once verified, the environment is bootstrapped and ready for `modal-training`.
