# Merging, Joining, and Reconciliation

Reliable multi-source joins and row/value reconciliation in `pandas` 2.0+.

## 1. Pre-merge key hygiene

- Align dtypes (`string` for CNPJ/NF-e/keys, never `int` vs `str`), strip whitespace, and zero-pad codes when applicable before joining.
- Confirm key uniqueness on the expected side(s) before merging to prevent silent row multiplication.

## 2. Validated `merge()` with audit indicator

Always declare `how`, custom `suffixes`, and `validate` when cardinality is known (`"1:1"`, `"1:m"`, `"m:1"`):

```python
reconciled = pd.merge(
    erp_df,
    banco_df,
    left_on="nosso_numero",
    right_on="titulo_id",
    how="outer",
    suffixes=("_erp", "_banco"),
    validate="1:1",
    indicator=True,
)
print(reconciled["_merge"].value_counts())
so_erp = reconciled[reconciled["_merge"] == "left_only"]
so_banco = reconciled[reconciled["_merge"] == "right_only"]
```

## 3. Anti-joins, `concat`, and `merge_asof`

- **Anti-join (fast):** `df_a[~df_a["id"].isin(df_b["id"])]` or filter `indicator=True` on `"left_only"`.
- **Stacking monthly extracts (`concat`):**
  ```python
  combined = pd.concat(frames, ignore_index=True)  # pass join="inner" only if dropping extra cols is intended
  ```
- **Nearest-date / time-series match (`merge_asof`):** Requires both frames sorted ascending by the `on` key:
  ```python
  matched = pd.merge_asof(
      movimentos.sort_values("data"),
      cotacoes.sort_values("data"),
      on="data", by="moeda", direction="backward",
  )
  ```

## 4. Post-merge reconciliation check

Verify row counts and monetary sums before and after every join:
- `len(left) == len(merged)` for `left` joins with `validate="m:1"` or `"1:1"`.
- Compare `left["valor"].sum()` vs `merged["valor_erp"].sum()` to catch duplicated or dropped amounts immediately.
