# Data Visualization & Analytical Tables

Standards for quantitative summaries, tax/financial simulations, and operational comparisons.

## Principles

- Maximize data-ink ratio: avoid saturated full-table backgrounds and decorative charts.
- Prefer structured tables over charts for financial/tax values that require exact cent or rate auditing.
- Build simple bars and progress indicators in pure CSS (`flex` / percentage `width`) before adding JS libraries.

## Table and KPI Formatting

- Apply `font-variant-numeric: tabular-nums` to all numeric columns.
- **Alignment:** labels/tax names `left`; dates/NCM/status `center`; currency/rates/quantities `right`.
- Highlight total/subtotal rows with a stronger top border or subtle surface contrast (`--color-surface-hover`); keep headers clear inside scrollable wrappers.
- On KPI cards, display the main metric prominently (`1.5rem–2rem`) with its concise label adjacent and semantic deltas when comparing values.
