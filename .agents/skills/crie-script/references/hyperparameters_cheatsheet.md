# Training CLI Hyperparameters Reference

Reference pattern of standard CLI flags for reproducible PyTorch training scripts. Adapt exact flag names and defaults to the target repository's CLI entrypoint (`python -m <training_module> --help`).

---

## 1. Data, Architecture & Checkpoints

| Argument | Type / Options | Typical Default | Description |
|---|---|---|---|
| `dataset_root` / `--dataset-root` | Path | *(required)* | Root directory containing dataset assets and manifests |
| `--variant` / `--arch` | String | Project default | Model backbone or architecture variant |
| `--checkpoint` | Path | `None` | Optional pretrained backbone weights path |
| `--output` | Path | *(required)* | Destination path for saved output `.pt` checkpoint |
| `--output-dir` | Path | `None` | Alternative output directory (saves as `checkpoint.pt`) |
| `--resume` | Path | `None` | Existing partial checkpoint to resume training |
| `--train-labels` | Path | `None` | Split manifest for training samples |
| `--validation-labels` | Path | `None` | Split manifest for validation/selection samples |

---

## 2. Optimization, Learning Rate & Scheduler

| Argument | Type / Options | Typical Default | Description |
|---|---|---|---|
| `--epochs` | Positive int | `30`–`50` | Total training epochs |
| `--batch-size` | Positive int | `64` | Training batch size per optimization step |
| `--val-batch-size` | Positive int | `512` | Batch size during validation evaluation |
| `--learning-rate` | Float | `3e-4` | Base learning rate for heads/full model |
| `--backbone-learning-rate` | Float | `None` | Differential learning rate for pretrained backbone layers |
| `--weight-decay` | Float | `1e-4` | L2 weight decay regularization |
| `--optimizer-mode` | `adamw`, `sam` | `adamw` | Optimizer choice (standard AdamW vs Sharpness-Aware Minimization) |
| `--sam-rho` | Positive float | `0.05` | Neighborhood perturbation radius for SAM |
| `--scheduler` | `cosine`, `none` | `cosine` | Learning rate decay schedule |
| `--warmup-epochs` | Non-negative int | `1`–`4` | Initial linear warmup epochs before decay |
| `--max-grad-norm` | Float | `1.0` | Gradient norm clipping threshold |
| `--ema-decay` | Float | `0.9995` | Exponential moving average decay for evaluation weights |

---

## 3. Loss Formulations, Sampling & Distillation

| Argument | Type / Options | Typical Default | Description |
|---|---|---|---|
| `--loss-mode` | `ce`, `class_balanced`, `focal`, `composite` | `ce` | Base loss formulation |
| `--label-smoothing` | Float | `0.05` | Uniform label smoothing regularization |
| `--class-weighting` | `none`, `balanced` | `none` | Inverse-frequency class weighting |
| `--sampling` | `none`, `balanced` | `none` | DataLoader sampling strategy |
| `--training-mode` | `supervised`, `distillation` | `supervised` | Standard supervised vs teacher-student distillation |
| `--teacher-checkpoint` | Path | `None` | Path to verified `.pt` teacher checkpoint |
| `--kd-temperature` | Positive float | `3.0` | Softmax temperature for distillation logits |

---

## 4. Acceleration, Hardware & Precision

| Argument | Type / Options | Typical Default | Description |
|---|---|---|---|
| `--device` | `auto`, `cuda`, `mps`, `cpu` | `auto` | Target compute device |
| `--amp` / `--no-amp` | Boolean | `True` | Mixed precision (BF16 on Ampere+/Ada CUDA, FP16 on MPS) |
| `--channels-last` / `--no-channels-last` | Boolean | `True` | NHWC memory layout optimization for Tensor Cores |
| `--pin-memory` / `--no-pin-memory` | Boolean | `True` | Pin host memory for asynchronous DMA GPU transfers |
| `--non-blocking-transfer` / `--no-non-blocking-transfer` | Boolean | `True` | Overlap host-to-device copy with compute |
| `--cudnn-benchmark` / `--no-cudnn-benchmark` | Boolean | `True` | cuDNN convolution autotuning for fixed input shapes |
| `--num-workers` | Non-negative int | `4`–`16` | DataLoader worker subprocesses |
| `--prefetch-factor` | Positive int | `2`–`4` | Batches prefetched per worker |
| `--persistent-workers` / `--no-persistent-workers` | Boolean | `True` | Keep DataLoader workers alive across epochs |
| `--compile` / `--no-compile` | Boolean | `False` | Enable `torch.compile` graph compilation |
| `--compile-backend` | `auto`, `inductor`, `aot_eager`, `eager` | `auto` | PyTorch compiler backend |
| `--compile-mode` | `default`, `reduce-overhead`, `max-autotune` | `default` | Graph compilation optimization mode |

---

## 5. Checkpoint Selection, Merging & Reproducibility

| Argument | Type / Options | Typical Default | Description |
|---|---|---|---|
| `--selection-metric` | String | `validation_macro_f1` | Primary metric used to track and save the best checkpoint |
| `--early-stopping-patience` | Positive int | `10` | Epochs without improvement before stopping |
| `--early-stopping-min-delta` | Float | `0.0002` | Minimum metric gain required to reset patience |
| `--compute-fisher` / `--no-compute-fisher` | Boolean | `False` | Compute diagonal Fisher importance weights for model merging/soup |
| `--fisher-seed` | Int | `20260821` | **Static protocol seed** across runs for comparable Fisher estimates |
| `--seed` | Int | `source + 1234` | **Auto-incremental training seed** generated via `scripts/next_seed.py` |
| `--progress` / `--no-progress` | Boolean | `True` | Interactive console progress logging |
| `--progress-interval` | Positive int | `50` | Logging interval in training steps |
