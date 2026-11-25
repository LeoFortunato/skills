---
name: modal-training
description: Configure and parameterize serverless GPU training workloads on Modal using dedicated GPUs, persistent volumes, and detached execution for user execution.
---

# Modal Serverless Training

Operational standard for parameterizing and managing serverless PyTorch GPU training runs on the [Modal](https://modal.com) cloud platform (via a project's `<TRAIN_SCRIPT>`, e.g., `scripts/train_modal.py`).

---

## 1. Execution Authority and Agent Role

The user maintains exclusive execution authority over all Modal cloud commands. The agent acts as a technical planning assistant.

### Workflow Sequence
1. Inspect the active repository's Modal entrypoint (`scripts/train_modal.py` or equivalent) to confirm exact supported flags and defaults.
2. Register the experiment specification in `docs/experiments/modal_runs/<run_id>.md` (or the repository's experiment log directory).
3. Provide the user with exact, copy-ready CLI commands for terminal execution, always including `--detach` so cloud execution remains independent of terminal and network stability.

### Detached Cloud Lifecycle Policy
- All `modal run` invocations must specify `--detach` (or `-d`).
- By default, Modal cancels cloud jobs if the local client disconnects. Adding `--detach` decouples cloud execution from the local terminal, preventing job abortion when closing terminals, sleeping laptops, or encountering network drops.
- Once launched, the user can safely disconnect (`Ctrl+C` or exit shell); containers continue running on Modal until completion or explicit termination (`modal app stop <APP_ID>`).

---

## 2. Modal Infrastructure & Storage Architecture

### Typical Container & Hardware Specifications
- **Accelerator:** Dedicated NVIDIA GPU (e.g., `L40S`, `A100`, `H100`, or `L4` matched to model VRAM and batch throughput).
- **CPU & RAM:** Match physical CPU cores and RAM to DataLoader concurrency (e.g., `cpu=4.0`, `memory=16384`).
- **Execution Ceiling:** Set `timeout` appropriately (e.g., `timeout=14400` seconds for multi-hour training).
- **CUDA Acceleration:** Enable `--device cuda`, `--amp` (BF16 on Ampere+/Ada), `--channels-last`, `--pin-memory`, `--non-blocking-transfer`, and `--cudnn-benchmark` (for fixed input resolution).
- **Data Staging:** Bake immutable datasets into the container image layer when possible, or stage `.tar` archives from `/storage/datasets/` onto container local SSD (`/tmp`) via `--stage-to-local` to avoid slow random reads over network volumes.

### Persistent Storage (`<VOLUME_NAME>`)
Source checkpoints, dataset archives, and training outputs reside on a persistent Modal Volume mounted at `/storage`:

```text
/storage/
├── checkpoints/
│   └── <pretrained_checkpoint>
├── datasets/
│   └── <dataset>.tar
└── runs/
    └── <run_id>/
        ├── <run_id>.pt        # Best model weights selected by validation metric
        └── logs/              # Step metrics and execution telemetry
```

### Volume Commitment
Ensure the Modal execution wrapper invokes `volume.commit()` before exit so all checkpoints and logs persist to cloud storage.

> [!NOTE]
> For initial storage volume provisioning, asset uploads, or cloud account migrations, refer exclusively to the `modal-bootstrap` skill before launching training workloads.

---

## 3. Experiment Registration Policy

Prior to presenting execution commands to the user, record the experiment specification in `docs/experiments/modal_runs/<run_id>.md` (matching the project's convention):

1. **Run Identifier (`run_id`)**: Consistent format `<VARIANT>_seed<SEED>` (e.g., `S4_seed20260821`).
2. **Motivation & Technical Hypothesis**: Concise statement of evaluated architecture, hyperparameters, and expected metrics.
3. **Parameter Table**: Complete parameter specification matching the project's `<TRAIN_SCRIPT>` flags.
4. **CLI Command**: Exact `uv run modal run --detach ...` command formatted for direct execution.
5. **Retrieval Command**: The `uv run modal volume get ...` command to download the finished checkpoint.

---

## 4. Graph Compilation & Persistent Compiler Profiles (Optional)

When `torch.compile` (`--compile`) is enabled on dedicated GPUs, use a persistent compiler cache directory on `/storage/compile_profiles/` (e.g., `--compile-profile auto`) so Triton/Inductor kernels are cached across fresh container runs instead of repeating 10–15 minutes of JIT autotuning.

---

## 5. Modal Operations Playbook

> [!NOTE]
> If the persistent storage volume (`<VOLUME_NAME>`) has not yet been provisioned or dataset/checkpoint assets have not been uploaded, refer exclusively to the `modal-bootstrap` skill before launching training.

### Step 1: Detached Training Execution
Adapt flags to the active repository's `<TRAIN_SCRIPT>`:
```bash
uv run modal run --detach <TRAIN_SCRIPT> \
    --run-id <RUN_ID> \
    --gpu <GPU_TYPE> \
    --device cuda \
    --dataset-root <DATASET_ROOT> \
    --output-dir /storage/runs \
    --checkpoint /storage/checkpoints/<CHECKPOINT_FILE> \
    --epochs <EPOCHS> \
    --batch-size <BATCH_SIZE> \
    --amp \
    --pin-memory \
    --non-blocking-transfer \
    --seed <SEED>
```

### Step 2: Job Monitoring & Detached Operations
When launched with `--detach`, training continues uninterrupted in the cloud even if the terminal is closed or disconnected:
```bash
# 1. List active and recent apps
uv run modal app list

# 2. Stream real-time logs from cloud container
uv run modal app logs <APP_ID>

# 3. Stop running app if needed
uv run modal app stop <APP_ID>
```
Track live GPU telemetry, loss curves, and step outputs via the web dashboard URL (`https://modal.com/apps/...`) printed upon startup.

### Step 3: Checkpoint Retrieval
```bash
uv run modal volume ls <VOLUME_NAME> runs/<RUN_ID>
uv run modal volume get <VOLUME_NAME> runs/<RUN_ID>/<RUN_ID>.pt ./runs/<RUN_ID>/<RUN_ID>.pt
```
