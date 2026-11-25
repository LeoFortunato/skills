---
name: pandas-pro
description: "Clean, join, aggregate, reconcile, or reshape tabular data with pandas. Use when type handling, repeated transformations, or data volume needs a DataFrame workflow; not for workbook formatting or live Excel control."
---

# Pandas Pro

Use this skill for DataFrame transformations, especially repeated processing of spreadsheet or CSV exports. It covers data preparation rather than workbook formatting or control of a live Excel application.

## Workflow

1. Inspect columns, data types, row counts, keys, date fields, and missing values. Keep raw inputs unchanged and record the source of each input file.
2. Normalize identifiers before joining. Preserve identifiers such as CNPJ as text, including leading zeros, and use explicit date and numeric conversions appropriate to the source locale.
3. For joins, state expected cardinality and use `merge(validate=...)` where possible. Inspect unmatched records and unexpected row multiplication before aggregating.
4. Aggregate at the business grain the task requires. Keep transaction dates, billing dates, and receipt dates distinct when they represent different events.
5. Reconcile record counts and monetary totals with the source and check missing or duplicate keys. Optimize memory or chunk input only when data size justifies it.

Prefer clear vectorized operations, but choose the simplest correct method for the data. Do not fill missing financial values, interpolate dates, or drop rows without an explicit business rule. Use `.loc` for assignment to avoid ambiguous chained indexing.

Read only the reference relevant to the current transformation:

- [DataFrame operations](references/dataframe-operations.md) for indexing, filtering, and sorting.
- [Data cleaning](references/data-cleaning.md) for missing values, duplicates, and conversions.
- [Aggregation and GroupBy](references/aggregation-groupby.md) for summaries and pivots.
- [Merging and joining](references/merging-joining.md) for reconciliation across sources.
- [Performance optimization](references/performance-optimization.md) when memory or runtime is a real constraint.

Adapted from [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills/tree/main/skills/pandas-pro).
