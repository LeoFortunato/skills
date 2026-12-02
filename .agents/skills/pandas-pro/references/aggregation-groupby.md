# Aggregation and GroupBy

Vectorized summarization, pivoting, and window calculations in `pandas` 2.0+.

## 1. Named aggregations (preferred)

Use one `.groupby().agg(...)` call instead of separate passes per metric:

```python
resumo = (
    df.groupby(["empresa", "competencia"], observed=True)
    .agg(
        qtd=("doc_id", "count"),
        total_bruto=("valor_bruto", "sum"),
        ticket_medio=("valor_bruto", "mean"),
    )
    .reset_index()
)
```

## 2. `transform` vs. `apply` vs. `filter`

- **`transform`:** Returns a Series aligned to the original index (group totals, share `%`, ranks):
  ```python
  df["pct_empresa"] = df["valor"] / df.groupby("empresa")["valor"].transform("sum")
  ```
- **`filter`:** Keeps or drops entire groups matching an aggregate condition (`len(g) >= 2`).
- **`apply`:** Last resort for multi-column custom group logic; pass `group_keys=False` when preserving flat rows.

## 3. Top-N & window functions

- Top-N per group without `apply`: `df.sort_values("valor", ascending=False).groupby("empresa", sort=False).head(3)`.
- Within-group running totals and lags:
  ```python
  df = df.sort_values(["conta", "data"])
  df["saldo_acum"] = df.groupby("conta")["valor"].cumsum()
  df["var_anterior"] = df.groupby("conta")["valor"].diff()
  ```

## 4. Pivot & reshape (`melt`)

- Wide summary matrix (always pass `observed=True` for categoricals):
  ```python
  matriz = df.pivot_table(
      values="valor", index="categoria", columns="mes",
      aggfunc="sum", fill_value=0, margins=True, observed=True,
  )
  ```
- Unpivot wide columns back to long tidy rows: `pd.melt(df, id_vars=["produto"], var_name="mes", value_name="valor")`.

## Anti-patterns

- Avoid `groupby().apply(lambda x: x.sum())` — use built-in `"sum"`, `"mean"`, `"count"`, `"nunique"`, `"first"`, `"last"`.
- Avoid manual `for key, group in df.groupby(...)` loops when vectorized `.agg()` or `.transform()` works.
