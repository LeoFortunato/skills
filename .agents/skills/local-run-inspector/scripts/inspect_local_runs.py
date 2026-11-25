#!/usr/bin/env python3
"""Inspect and evaluate local PyTorch checkpoints and training runs."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import torch


def _cfg_get(config: Any, *keys: str, default: Any = None) -> Any:
    """Read the first available field from a dict or config object."""
    for key in keys:
        if isinstance(config, dict) and key in config and config[key] is not None:
            return config[key]
        if not isinstance(config, dict) and hasattr(config, key):
            val = getattr(config, key)
            if val is not None:
                return val
    return default


def inspect_checkpoint(checkpoint_path: Path) -> dict[str, Any]:
    """Inspect a single checkpoint file safely without allocating tensors on GPU."""
    stat = checkpoint_path.stat()
    size_mb = round(stat.st_size / (1024 * 1024), 2)

    try:
        ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=False)
    except Exception as exc:
        return {
            "name": checkpoint_path.name,
            "path": str(checkpoint_path),
            "size_mb": size_mb,
            "valid": False,
            "error": str(exc),
        }

    if not isinstance(ckpt, dict):
        return {
            "name": checkpoint_path.name,
            "path": str(checkpoint_path),
            "size_mb": size_mb,
            "valid": False,
            "error": f"Unexpected checkpoint type: {type(ckpt).__name__}",
        }

    config = ckpt.get("training_config") or ckpt.get("config") or {}
    data_mode = _cfg_get(config, "data_mode", "profile", "dataset", default="default")
    seed = _cfg_get(config, "seed")
    variant = _cfg_get(config, "model_variant", "variant", "arch", "backbone", default="-")
    configured_epochs = _cfg_get(config, "epochs")

    metrics = ckpt.get("metrics", {})
    if not isinstance(metrics, dict):
        metrics = {}
    best_epoch = ckpt.get("best_epoch")
    total_epoch = ckpt.get("epoch")
    history = ckpt.get("history", [])

    best_history = None
    if isinstance(history, list):
        for entry in history:
            if isinstance(entry, dict) and entry.get("epoch") == best_epoch:
                best_history = entry
                break

    best_metric = ckpt.get("best_metric")
    best_val_acc = ckpt.get("best_validation_accuracy")
    selection_metric = (
        ckpt.get("selection_metric")
        or metrics.get("selection_metric")
        or _cfg_get(config, "selection_metric", default="best_metric")
    )
    status = ckpt.get("best_checkpoint_status", "eligible" if best_metric is not None else "unknown")
    eligible = ckpt.get("best_checkpoint_eligible", best_metric is not None)
    is_legacy = bool(ckpt.get("legacy") or ckpt.get("deprecated"))

    extra_metrics: dict[str, Any] = {}
    if best_history is not None:
        for k, v in best_history.items():
            if k not in {"epoch", "train_loss", "validation_loss"} and isinstance(v, (int, float)):
                extra_metrics[k] = v

    return {
        "name": checkpoint_path.name,
        "path": str(checkpoint_path),
        "size_mb": size_mb,
        "valid": True,
        "is_legacy": is_legacy,
        "data_mode": str(data_mode),
        "seed": seed,
        "model_variant": str(variant),
        "configured_epochs": configured_epochs,
        "best_epoch": best_epoch,
        "total_epochs": len(history) if isinstance(history, list) and history else total_epoch,
        "selection_metric": str(selection_metric),
        "best_metric": best_metric,
        "best_validation_accuracy": best_val_acc,
        "validation_loss": best_history.get("validation_loss") if best_history else None,
        "train_loss": best_history.get("train_loss") if best_history else None,
        "extra_metrics": extra_metrics,
        "status": status,
        "eligible": eligible,
    }


def format_metric(val: float | None, as_pct: bool = True) -> str:
    """Format numeric metric values cleanly."""
    if val is None:
        return "-"
    if as_pct and 0.0 <= val <= 1.0:
        return f"{val * 100:.2f}%"
    return f"{val:.4f}" if isinstance(val, float) else str(val)


def generate_markdown_report(
    results: list[dict[str, Any]],
    evaluations_report_path: Path | None = None,
) -> str:
    """Generate a standardized Markdown report for local checkpoint inspection."""
    valid_runs = [r for r in results if r.get("valid") and not r.get("is_legacy")]
    corrupted_runs = [r for r in results if not r.get("valid")]
    legacy_runs = [r for r in results if r.get("is_legacy")]

    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in valid_runs:
        grouped[r.get("data_mode", "default")].append(r)

    for runs in grouped.values():
        runs.sort(key=lambda x: x.get("best_metric") if isinstance(x.get("best_metric"), (int, float)) else -1.0, reverse=True)

    lines: list[str] = [
        "# Local Runs Evaluation Report",
        "",
        "Technical evaluation of local PyTorch checkpoints discovered in the runs directory.",
        "",
        "---",
        "",
        "## 1. Inventory Overview",
        "",
        f"Analyzed **{len(results)} local records**:",
        "",
    ]

    for mode in sorted(grouped):
        lines.append(f"- **{len(grouped[mode])} Intact Checkpoint(s)** (`{mode}`)")
    lines.extend([
        f"- **{len(corrupted_runs)} Corrupted Checkpoint(s)**",
        f"- **{len(legacy_runs)} Legacy / Deprecated Run(s)**",
        "",
        "---",
        "",
        "## 2. Intact Checkpoints",
        "",
    ])

    if not grouped:
        lines.append("No intact checkpoints found.")
    else:
        for mode in sorted(grouped):
            runs = grouped[mode]
            lines.extend([
                f"### Profile / Data Mode: `{mode}`",
                "",
                "| Checkpoint | Variant | Seed | Best Epoch / Total | Primary Metric | Val Accuracy | Val Loss | Status |",
                "|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|",
            ])
            for idx, r in enumerate(runs):
                is_top = idx == 0
                name = f"**`{r['name']}`**" if is_top else f"`{r['name']}`"
                variant = r.get("model_variant", "-")
                seed = str(r.get("seed") if r.get("seed") is not None else "-")
                epochs = f"{r.get('best_epoch') or '-'} / {r.get('total_epochs') or '-'}"
                metric_str = format_metric(r.get("best_metric"), as_pct=True)
                if is_top and metric_str != "-":
                    metric_str = f"**{metric_str}**"
                acc_str = format_metric(r.get("best_validation_accuracy"), as_pct=True)
                if is_top and acc_str != "-":
                    acc_str = f"**{acc_str}**"
                vloss = r.get("validation_loss")
                vloss_str = f"{vloss:.4f}" if isinstance(vloss, (int, float)) else "-"
                status = str(r.get("status", "eligible"))
                if is_top:
                    status = f"**{status} (Top)**"
                lines.append(
                    f"| {name} | {variant} | {seed} | {epochs} | {metric_str} | {acc_str} | {vloss_str} | {status} |"
                )
            lines.append("")

    lines.extend([
        "---",
        "",
        "## 3. Corrupted Checkpoints Diagnostic",
        "",
    ])

    if corrupted_runs:
        lines.extend([
            "| Filename | Disk Size | Error Diagnostic |",
            "|---|:---:|---|",
        ])
        for r in corrupted_runs:
            err = r.get("error", "Unknown error")
            if "PytorchStreamReader failed reading file" in err:
                stream_part = err.split("failed reading file ")[-1].split(":")[0]
                diag = f"Stream failure at `{stream_part}` (truncated/incomplete file)"
            else:
                diag = err[:80]
            lines.append(f"| `{r['name']}` | {r['size_mb']} MB | {diag} |")
        lines.extend([
            "",
            "> [!TIP]",
            "> Re-download interrupted checkpoints from your remote storage/volume or remove truncated files before re-running.",
        ])
    else:
        lines.append("No corrupted checkpoints detected.")

    lines.extend([
        "",
        "---",
        "",
        "## 4. Benchmark & Head-to-Head Comparison",
        "",
    ])

    if evaluations_report_path and evaluations_report_path.exists():
        lines.append(
            f"Evaluation report detected at [`{evaluations_report_path.name}`]({evaluations_report_path.resolve().as_uri()})."
        )
    else:
        lines.append("No existing benchmark comparison report detected in `--evaluations-dir`.")

    lines.extend([
        "",
        "---",
        "",
        "## 5. Legacy / Deprecated Runs Status",
        "",
    ])

    if legacy_runs:
        for r in legacy_runs:
            lines.append(f"- **`{r['name']}`**: Flagged as legacy/deprecated in checkpoint metadata.")
    else:
        lines.append("No legacy runs detected.")

    lines.extend([
        "",
        "---",
        "",
        "## 6. Suggested Next Steps",
        "",
        "1. **Benchmark the leading candidate**: Evaluate the highest-scoring checkpoint on your held-out test/production benchmark.",
        "2. **Purge or re-download**: Clean up truncated files or re-fetch fresh copies from remote storage.",
        "",
    ])

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect and evaluate local PyTorch checkpoints and training runs."
    )
    parser.add_argument(
        "--runs-dir",
        type=Path,
        default=Path(".local-assets/runs"),
        help="Directory containing local checkpoint runs (default: .local-assets/runs)",
    )
    parser.add_argument(
        "--evaluations-dir",
        type=Path,
        default=Path(".local-assets/evaluations"),
        help="Directory containing local evaluation reports (default: .local-assets/evaluations)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output raw JSON array of inspected runs",
    )
    parser.add_argument(
        "--artifact-file",
        type=Path,
        default=None,
        help="Optional path to write the formatted markdown artifact",
    )
    args = parser.parse_args()

    runs_dir: Path = args.runs_dir
    if not runs_dir.exists():
        print(f"Error: runs directory '{runs_dir}' not found.", file=sys.stderr)
        return 1

    checkpoint_files = sorted(runs_dir.glob("*.pt"))
    for sub in sorted(runs_dir.iterdir()):
        if sub.is_dir() and (sub / "checkpoint.pt").exists():
            checkpoint_files.append(sub / "checkpoint.pt")

    results: list[dict[str, Any]] = []
    for ckpt_path in checkpoint_files:
        res = inspect_checkpoint(ckpt_path)
        if ckpt_path.name == "checkpoint.pt":
            res["name"] = f"{ckpt_path.parent.name}/checkpoint.pt"
        results.append(res)

    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    eval_report = None
    if args.evaluations_dir.exists():
        md_reports = sorted(args.evaluations_dir.glob("*.md"))
        if md_reports:
            eval_report = md_reports[0]

    markdown_doc = generate_markdown_report(results, evaluations_report_path=eval_report)

    if args.artifact_file is not None:
        args.artifact_file.parent.mkdir(parents=True, exist_ok=True)
        args.artifact_file.write_text(markdown_doc, encoding="utf-8")
        print(f"Artifact successfully written to: {args.artifact_file}")

    print(markdown_doc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
