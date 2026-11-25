---
name: local-run-inspector
description: Inspect, audit, and evaluate local PyTorch training checkpoints (`.pt`), validate archive integrity and convergence across experiment profiles, and generate standardized evaluation artifacts.
---

# Local Run Inspector & Evaluation

Operational standard for inspecting, auditing archive integrity, and evaluating local PyTorch training checkpoints stored in `.local-assets/runs/` (or a custom `--runs-dir`) and benchmark reports in `.local-assets/evaluations/`.

## Agent Execution Contract

When the user requests to evaluate, list, audit, or compare local runs or checkpoints:
1. **Execute the automated inspection tool**:
   ```bash
   uv run python .agents/skills/local-run-inspector/scripts/inspect_local_runs.py
   ```
2. **Generate or update the formal artifact** in the session's output or artifact directory:
   ```bash
   uv run python .agents/skills/local-run-inspector/scripts/inspect_local_runs.py --artifact-file <output-dir>/local_runs_evaluation.md
   ```
3. **Respond to the user following the Style and Formatting Rules**, including a clickable link to the generated artifact.

---

## 1. Automated Inspection Script (`inspect_local_runs.py`)

The companion script locates `.pt` checkpoint files under `--runs-dir`, inspects dictionary metadata without loading heavy weight tensors onto GPU, validates zip archive integrity (`miniz`), dynamically groups intact runs by their discovered `data_mode` (or `profile`), flags corrupted or legacy/incompatible checkpoints, and outputs either JSON (`--json`) or a formatted Markdown report.

### Available CLI Flags

| Flag | Default | Description |
|---|---|---|
| `--runs-dir` | `.local-assets/runs` | Directory containing `.pt` checkpoints (top-level or `<run>/checkpoint.pt`). |
| `--evaluations-dir` | `.local-assets/evaluations` | Directory containing production evaluation reports. |
| `--artifact-file` | `None` | Destination path to save the generated Markdown artifact. |
| `--json` | `False` | Outputs raw JSON array for programmatic parsing. |

### Fast Python One-Liner (Fallback Inspection)

To quickly extract checkpoint metadata without generating a full report:

```bash
uv run python -c "
import torch
ckpt = torch.load('.local-assets/runs/<CHECKPOINT>.pt', map_location='cpu', weights_only=False)
print('Config:', ckpt.get('training_config'))
print('Best Epoch:', ckpt.get('best_epoch'), 'Metric:', ckpt.get('best_metric'), 'Acc:', ckpt.get('best_validation_accuracy'))
"
```

---

## 2. Artifact Structure

Save the report at `<output-dir>/local_runs_evaluation.md` (or a localized filename when the conversation language requires it) with these sections:

1. **Inventory Overview**:
   - Total records analyzed.
   - Segmented counts grouped dynamically by `data_mode` / profile, corrupted files, and legacy/incompatible runs.
2. **Intact Checkpoints**:
   - Comparative tables grouped by `data_mode` (or `"default"` when unspecified).
   - Sorted in descending order of the primary selection metric (`best_metric`).
3. **Corrupted Checkpoints Diagnostic**:
   - Table detailing files failing archive reads (`PytorchStreamReader` / `miniz`).
   - Recovery guidance (`> [!TIP]`) to re-download or regenerate truncated checkpoints.
4. **Benchmark & Head-to-Head Comparison**:
   - Reference to existing calibration/benchmark reports in `--evaluations-dir` when present.
5. **Legacy / Incompatible Runs Status**:
   - Identification of checkpoints marked as deprecated/legacy in their metadata or lacking current evaluation contracts.
6. **Suggested Next Steps**:
   - Actionable recommendations (e.g., evaluate the top candidate on the held-out benchmark, purge or re-download truncated files).

---

## 3. Formatting Guidelines

- **Bold Highlights**: Wrap `**...**` around the leading filename in each category and its winning metrics.
- **Percentage Formatting**: Format ratios/percentages consistently with two decimal places followed by `%` (e.g., `61.52%`).
- **Auxiliary Metrics**: Include extra metric columns (such as secondary task accuracy or MAE) dynamically when checkpoints record them; otherwise use `-`.
- **GitHub Alerts**:
  - Use `> [!NOTE]` for contextual remarks on training regimes or metric definitions.
  - Use `> [!TIP]` for recovery commands or recommended next actions.
  - Use `> [!WARNING]` when truncated checkpoints or regressions are detected.
  - Never nest alerts or place consecutive alerts without intervening body text.
- **User Response**: State the quantitative verdict in the first sentence, link to the generated artifact, and avoid duplicating full tables in chat.
