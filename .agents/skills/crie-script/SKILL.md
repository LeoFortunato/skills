---
name: crie-script
description: Generate, configure, and standardize bash training and evaluation run scripts for PyTorch/ML experiments with optional pretrained checkpoint resolution, minimal variable overhead, and auto-incremental seed management.
---

# Crie Script (Training & Evaluation Run Generator)

Generate reproducible, production-ready bash training and evaluation run scripts following a standardized layout (e.g., `scripts/run_<profile>_v<N>_training.sh`).

## Core Invariants & Rules

1. **Optional Pretrained Checkpoint Resolution**:
   - Accept an optional checkpoint argument: `Usage: run_*.sh RUN_ID DATASET_ROOT [PRETRAINED_CHECKPOINT]`.
   - When the 3rd argument is omitted, resolve to the project's default checkpoint path under `$artifacts_root/checkpoints/` (or fetch from a configured URL if missing).
   - If the project pins an external model implementation, resolve or clone the target commit into `$artifacts_root/source/` only when required.

2. **Minimal Variable Overhead**:
   - Do **not** declare redundant intermediate shell variables for training hyperparameters (avoid separate variables for epochs, learning rates, weight decay, loss weights, etc.).
   - Embed all training flags directly into the `training_command=( ... )` bash array.
   - Keep only essential runtime and environment variables (`run_id`, `dataset_root`, `pretrained_checkpoint`, `model_variant`, `repository_root`, `artifacts_root`, `runs_root`, `run_dir`, `started_at`, `run_status`, `run_exit_code`, `git_commit`).

3. **Seed Policies (Static vs Auto-Incremental)**:
   - **Training Seed (`--seed`)**: Increment from previous runs (`seed = source_seed + 1234`) so consecutive experiments remain distinct.
   - **Static Protocol Seeds**: Keep split, evaluation, and parameter-importance (e.g., `--fisher-seed 20260821`) seeds constant across runs for comparable benchmarks.
   - Use the bundled helper script to discover the latest run script in `scripts/` and compute the next training seed:
     ```bash
     uv run .agents/skills/crie-script/scripts/next_seed.py
     ```
   - When branching from a specific prior version (e.g., `v42`), run:
     ```bash
     uv run .agents/skills/crie-script/scripts/next_seed.py --source-version 42
     ```

4. **Lifecycle, Safety & Traps**:
   - Always include `set -euo pipefail`.
   - Trap `EXIT`, `INT`, `TERM`, `HUP` to atomically write `run-state.json` (`running`, `completed`, `failed`) via a temporary file.
   - Standard exit codes: `64` for invalid arguments, `66` for missing paths, `73` for run directory creation errors, `70` for internal logging/evaluation errors.
   - Step 1: Deterministic split preparation (when the repository uses a data preparation module).
   - Step 2: Resumption check (`if [[ -f "$run_dir/checkpoint.pt" ]]; then resume_args=(--resume "$run_dir/checkpoint.pt"); fi`).
   - Step 3: Training execution with `tee` logging and `${PIPESTATUS[@]}` verification.
   - Step 4: Held-out evaluation (when the repository provides an evaluation script).

## Workflow to Generate a New Script

### 1. Calculate Next Version & Seed

Run the helper to find the latest script in `scripts/` and compute the next seed:
```bash
uv run .agents/skills/crie-script/scripts/next_seed.py
```

### 2. Formulate Hypothesis & Hyperparameters

Identify the architectural or training changes (e.g., optimizer, loss weights, scheduler warmup, augmentations). See [references/hyperparameters_cheatsheet.md](references/hyperparameters_cheatsheet.md) for common PyTorch training CLI patterns.

### 3. Generate the Run Script

Adapt [references/template.sh](references/template.sh) to the active repository's Python modules and flags:
- Add a header comment describing the experiment profile and hypothesis.
- Set `model_variant` (and checkpoint source if applicable).
- Set the incremental seed in `--seed <NEXT_SEED>`.
- Embed flags directly into `training_command` and `run-metadata.json`.

Save under `scripts/` following the project's naming convention (e.g., `scripts/run_<profile>_v<N>_training.sh`).

### 4. Validate Syntax

Verify that the generated bash script has valid syntax:
```bash
bash -n scripts/run_<profile>_v<N>_training.sh
```

## Quick Reference Links

- Canonical Run Script Template: [references/template.sh](references/template.sh)
- Hyperparameters & CLI Flags: [references/hyperparameters_cheatsheet.md](references/hyperparameters_cheatsheet.md)
- Seed & Version Discovery Script: [scripts/next_seed.py](scripts/next_seed.py)
