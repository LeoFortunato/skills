---
name: pandas-pro
description: "Clean, join, aggregate, reconcile, or reshape tabular data with pandas. Use when type handling, repeated transformations, or data volume needs a DataFrame workflow; not for workbook formatting or live Excel control."
---

# Pandas Pro

Tabular ETL and financial/fiscal reconciliation in Python (`pandas` 2.0+). For workbook formatting use `xlsx-manipulation`; for large analytical datasets or multi-table SQL pipelines, prefer **DuckDB**.

## Workflow

1. **Inspect first:** Check `.shape`, `.dtypes`, nulls, and duplicate keys; keep raw inputs untouched and record source paths.
2. **Preserve identifiers:** Load numeric/alphanumeric CNPJ, CPF, NCM, and DF-e keys as `string` dtype (never `int`/`float`) and use explicit BR locale parsing (`cp1252`/`utf-8-sig`, `sep=";"`, `decimal=","`).
3. **Validate joins:** Normalize keys before merging, state expected cardinality (`validate="1:1"|"1:m"|"m:1"`), and inspect `indicator=True` mismatches before aggregating.
4. **Separate event grains:** Keep transaction, billing, competence, and settlement dates distinct; use `Decimal` or integer cents when exact cent parity is required.
5. **Reconcile totals:** Verify pre/post row counts and monetary sums against the source. Never impute financial amounts, interpolate dates, or drop rows without an explicit business rule.

## References (read only what the step needs)

- [`references/dataframe-operations.md`](references/dataframe-operations.md) — `.loc`/`.iloc`, boolean masks, `.assign()`, `.copy()`, MultiIndex.
- [`references/data-cleaning.md`](references/data-cleaning.md) — BR CSV/ERP parsing, nulls, duplicates, nullable dtypes, validation.
- [`references/aggregation-groupby.md`](references/aggregation-groupby.md) — named `.agg()`, `transform`, `pivot_table`, `melt`, window ops.
- [`references/merging-joining.md`](references/merging-joining.md) — `merge(validate=...)`, `indicator=True`, anti-joins, `merge_asof`, `concat`.
- [`references/performance-optimization.md`](references/performance-optimization.md) — memory profiling, vectorization, chunking, Parquet, DuckDB handoff.

Adapted from [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills/tree/main/skills/pandas-pro).
