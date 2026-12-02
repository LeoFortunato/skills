# DataFrame Operations

Concise `pandas` 2.0+ selection, filtering, sorting, and column transformation patterns.

## Selection (`.loc` and `.iloc`)

- **Labels & conditions:** `df.loc[mask, ["col_a", "col_b"]]` (slice end is inclusive).
- **Integer positions:** `df.iloc[:5, 0:2]` (slice end is exclusive).
- **Always copy subsets** before mutating to avoid `SettingWithCopyWarning` / CoW errors:
  ```python
  subset = df.loc[df["uf"] == "SC"].copy()
  subset["aliquota"] = 0.17
  ```

## Filtering & strings

- Parenthesize compound masks: `df.loc[(df["valor"] > 0) & (df["uf"].isin(["SC", "PR"]))]`.
- Readable dynamic filters: `df.query("valor > @min_val and status != 'cancelado'")`.
- Always pass `na=False` in string predicates:
  ```python
  df.loc[df["chave_nfe"].str.startswith("42", na=False)]
  ```

## Column transforms & sorting

- Prefer `.assign()` for method chaining and `np.where` / `np.select` for vectorized branching:
  ```python
  df = df.assign(
      tipo=np.where(df["valor"] >= 0, "credito", "debito")
  ).sort_values(["data", "doc_id"], ascending=[True, True]).reset_index(drop=True)
  ```
- Drop/reorder explicitly: `df.drop(columns=["tmp_col"])`, `df[["id", "data", "valor"]]`.
- MultiIndex cross-section: `df.xs("SC", level="uf")`.

## Anti-patterns

- **Never** chain brackets (`df["a"]["b"] = 1`) — use `df.loc[cond, "b"] = 1`.
- **Never** loop with `df.iterrows()` for filtering or calculations — use boolean masks or vectorized `.str`/NumPy ops.
