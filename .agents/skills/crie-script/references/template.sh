#!/usr/bin/env bash
# Launch a reproducible PyTorch training and evaluation run.
# Profile description / hypothesis summary.

set -euo pipefail

usage() {
  printf 'Usage: %s RUN_ID DATASET_ROOT [PRETRAINED_CHECKPOINT]\n' "${0##*/}" >&2
}

if [[ $# -lt 2 || $# -gt 3 ]]; then
  usage
  exit 64
fi

run_id=$1
dataset_root=$2
model_variant="<MODEL_VARIANT>"

if [[ ! $run_id =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]]; then
  printf 'RUN_ID must contain only letters, digits, dot, underscore, or hyphen.\n' >&2
  exit 64
fi
if [[ ! -d $dataset_root ]]; then
  printf 'Dataset root does not exist: %s\n' "$dataset_root" >&2
  exit 66
fi

repository_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
artifacts_root=${TRAINING_ARTIFACTS_DIR:-"$repository_root/.local-assets"}
runs_root="$artifacts_root/runs"
run_dir="$runs_root/$run_id"

# Optional pretrained checkpoint resolution (override via 3rd positional arg)
pretrained_checkpoint=""
if [[ $# -ge 3 && -n "$3" ]]; then
  pretrained_checkpoint=$3
elif [[ -n "${DEFAULT_PRETRAINED_CHECKPOINT:-}" ]]; then
  pretrained_checkpoint=$DEFAULT_PRETRAINED_CHECKPOINT
fi

if [[ -n "$pretrained_checkpoint" && ! -f "$pretrained_checkpoint" ]]; then
  if [[ -n "${PRETRAINED_CHECKPOINT_URL:-}" ]]; then
    printf 'Pretrained checkpoint not found at %s. Downloading...\n' "$pretrained_checkpoint"
    mkdir -p "$(dirname "$pretrained_checkpoint")"
    curl -fSL "$PRETRAINED_CHECKPOINT_URL" -o "$pretrained_checkpoint"
  else
    printf 'Pretrained checkpoint not found: %s\n' "$pretrained_checkpoint" >&2
    exit 66
  fi
fi

mkdir -p "$runs_root"
if ! mkdir -p "$run_dir"; then
  printf 'Run directory already exists or cannot be created: %s\n' "$run_dir" >&2
  exit 73
fi

started_at=$(date -u '+%Y-%m-%dT%H:%M:%SZ')
run_status=running
run_exit_code=null

write_state() {
  local temporary_path
  local updated_at

  updated_at=$(date -u '+%Y-%m-%dT%H:%M:%SZ')
  temporary_path=$(mktemp "$run_dir/.run-state.XXXXXX")
  printf '{"run_id":"%s","status":"%s","started_at":"%s","updated_at":"%s","exit_code":%s}\n' \
    "$run_id" "$run_status" "$started_at" "$updated_at" "$run_exit_code" \
    > "$temporary_path"
  mv -f "$temporary_path" "$run_dir/run-state.json"
}

finish() {
  local shell_exit_code=$?

  if [[ $run_status == running ]]; then
    if [[ $shell_exit_code -eq 0 ]]; then
      run_status=completed
    else
      run_status=failed
    fi
    run_exit_code=$shell_exit_code
  fi
  write_state
}

trap finish EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
trap 'exit 129' HUP

git_commit=unknown
if git_commit_value=$(git -C "$repository_root" rev-parse HEAD 2>/dev/null); then
  git_commit=$git_commit_value
fi

# Step 1: Deterministic split preparation (adapt <DATA_MODULE> and flags to target project)
split_command=(
  uv run --project "$repository_root" python -m "<DATA_MODULE>"
  "$dataset_root"
  --output-directory "$run_dir/splits"
  --seed 20260821
)
printf '%q ' "${split_command[@]}" > "$run_dir/split-command.txt"
printf '\n' >> "$run_dir/split-command.txt"
"${split_command[@]}" > "$run_dir/split.log" 2>&1

checkpoint_args=()
if [[ -n "$pretrained_checkpoint" ]]; then
  checkpoint_args=(--checkpoint "$pretrained_checkpoint")
fi

resume_args=()
if [[ -f "$run_dir/checkpoint.pt" ]]; then
  printf 'Existing partial checkpoint found. Resuming with --resume...\n'
  resume_args=(--resume "$run_dir/checkpoint.pt")
fi

# Step 2: Training command (hyperparameters embedded directly without intermediate variable overhead)
training_command=(
  uv run --project "$repository_root" python -m "<TRAINING_MODULE>"
  "$dataset_root"
  --variant "$model_variant"
  --training-mode supervised
  ${checkpoint_args[@]+"${checkpoint_args[@]}"}
  ${resume_args[@]+"${resume_args[@]}"}
  --train-labels "$run_dir/splits/train.csv"
  --validation-labels "$run_dir/splits/selection.csv"
  --output "$run_dir/checkpoint.pt"
  --epochs 50
  --batch-size 64
  --val-batch-size 512
  --num-workers 8
  --prefetch-factor 4
  --persistent-workers
  --device cuda
  --amp
  --channels-last
  --pin-memory
  --non-blocking-transfer
  --cudnn-benchmark
  --learning-rate 3.0e-4
  --backbone-learning-rate 3.0e-5
  --weight-decay 1.0e-4
  --label-smoothing 0.05
  --max-grad-norm 1.0
  --scheduler cosine
  --warmup-epochs 4
  --ema-decay 0.9995
  --selection-metric validation_macro_f1
  --early-stopping-patience 10
  --early-stopping-min-delta 0.0002
  --seed 20260821 # auto-incremental: source_seed + 1234
  --progress
  --progress-interval 50
)

printf '%q ' "${training_command[@]}" > "$run_dir/command.txt"
printf '\n' >> "$run_dir/command.txt"
printf '{"run_id":"%s","git_commit":"%s","model_variant":"%s","started_at":"%s","training_mode":"supervised","selection_metric":"validation_macro_f1","epochs":50,"batch_size":64,"seed":20260821}\n' \
  "$run_id" "$git_commit" "$model_variant" "$started_at" \
  > "$run_dir/run-metadata.json"
write_state

set +e
"${training_command[@]}" 2>&1 | tee "$run_dir/train.log"
pipeline_exit_codes=("${PIPESTATUS[@]}")
set -e

training_exit_code=${pipeline_exit_codes[0]}
log_exit_code=${pipeline_exit_codes[1]}
evaluation_exit_code=0

# Step 3: Optional held-out evaluation (adapt script and flags to target project)
evaluation_script="$repository_root/scripts/evaluate_runs.py"
if [[ $training_exit_code -eq 0 && $log_exit_code -eq 0 && -f "$evaluation_script" ]]; then
  evaluation_command=(
    uv run --project "$repository_root" --all-groups python
    "$evaluation_script"
    --dataset-root "$dataset_root"
    --runs-root "$runs_root"
    --run-id "$run_id"
    --evaluation-labels "$run_dir/splits/evaluation.csv"
    --output-dir "$run_dir/final-evaluation"
    --device cuda
    --batch-size 512
    --seed 20260821
  )
  printf '%q ' "${evaluation_command[@]}" > "$run_dir/evaluation-command.txt"
  printf '\n' >> "$run_dir/evaluation-command.txt"
  set +e
  "${evaluation_command[@]}" 2>&1 | tee "$run_dir/evaluation.log"
  evaluation_pipeline_exit_codes=("${PIPESTATUS[@]}")
  set -e
  evaluation_exit_code=${evaluation_pipeline_exit_codes[0]}
  if [[ $evaluation_exit_code -ne 0 || ${evaluation_pipeline_exit_codes[1]} -ne 0 ]]; then
    evaluation_exit_code=${evaluation_exit_code:-70}
    if [[ $evaluation_exit_code -eq 0 ]]; then
      evaluation_exit_code=70
    fi
  fi
fi

if [[ $training_exit_code -ne 0 ]]; then
  run_status=failed
  run_exit_code=$training_exit_code
elif [[ $log_exit_code -ne 0 ]]; then
  run_status=failed
  run_exit_code=70
elif [[ $evaluation_exit_code -ne 0 ]]; then
  run_status=failed
  run_exit_code=$evaluation_exit_code
else
  run_status=completed
  run_exit_code=0
fi

exit "$run_exit_code"
