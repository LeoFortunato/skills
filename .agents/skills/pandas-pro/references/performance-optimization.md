# Performance Optimization

Pragmatic memory and speed practices for `pandas` 2.0+, plus when to switch to DuckDB.

## 1. Know when to switch to DuckDB

If inputs exceed available RAM or require multi-table SQL joins across large history, run the query/ELT in **DuckDB** instead of forcing in-memory `pandas`.

## 2. Profile & reduce memory early

- Inspect real memory: `df.info(memory_usage="deep")` or `df.memory_usage(deep=True).sum() / 1e6`.
- Read only needed columns and set dtypes upfront in `read_csv(..., usecols=..., dtype=...)`.
- Convert repeated low-cardinality text columns (UF, status, filial, categoria) to `"category"`.
- Filter rows **before** running expensive calculations or merges.

## 3. Vectorize (never `iterrows`)

```python
# Vectorized branching (10-100x faster than apply(axis=1) or iterrows)
df["faixa"] = np.select(
    [df["dias"] <= 0, df["dias"] <= 30],
    ["no_prazo", "ate_30d"],
    default="acima_30d",
)
```

- Use `.str.*` methods instead of `.apply(lambda s: ...)`.
- If Python row iteration is unavoidable (e.g., complex external API calls), use `df.itertuples(index=False)` instead of `df.iterrows()`.

## 4. Large files & intermediate storage

- Process multi-million-row CSVs in chunks (`pd.read_csv(path, chunksize=100_000)`) filtering/aggregating per chunk before `pd.concat`.
- Cache intermediate cleaned tables as `.parquet` (`df.to_parquet(path, index=False)`) instead of re-parsing CSV/XLSX repeatedly.
- Use `groupby(..., sort=False)` when data is already pre-sorted and `observed=True` on categorical keys.
