# Data Cleaning & BR Parsing

Safe ingestion, null/duplicate auditing, type conversion, and validation for Brazilian ERP and spreadsheet exports.

## 1. Inspect before transforming

```python
print(df.shape, df.duplicated().sum())
print(df.isna().sum())
print(df.dtypes)
```

## 2. Brazilian CSV / ERP ingestion

Preserve tax IDs/codes as text and specify ERP encoding (`cp1252` or `utf-8-sig`) and BR number/date formats upfront:

```python
df = pd.read_csv(
    path,
    sep=";",
    encoding="cp1252",  # or "utf-8-sig"
    decimal=",",
    thousands=".",
    dtype={"cnpj": "string", "cpf": "string", "ncm": "string", "chave": "string"},
    na_values=["", "-", "N/A", "NULL"],
)
df["data_emissao"] = pd.to_datetime(df["data_emissao"], format="%d/%m/%Y", errors="coerce")
```

- Clean whitespace-only strings before null checks: `df[col] = df[col].replace(r"^\s*$", pd.NA, regex=True)`.
- Strip and uppercase alphanumeric CNPJ/keys without dropping letters: `df["cnpj"] = df["cnpj"].str.strip().str.upper()`.

## 3. Nullable types & monetary precision

- Use nullable pandas dtypes (`"Int64"`, `"Float64"`, `"string"`, `"boolean"`) so integers tolerate missing values.
- For cent-exact financial reconciliation, convert monetary strings/values to `Decimal` or integer cents (`int64`) instead of floating-point arithmetic.
- Safe numeric coercion: `pd.to_numeric(s, errors="coerce")` and verify which rows became `NaN` before proceeding.

## 4. Duplicate & invariant checks

- Audit **all** conflicting rows before deduplicating:
  ```python
  dups = df[df.duplicated(subset=["doc_id"], keep=False)]
  ```
- Only call `drop_duplicates(subset=..., keep=...)` when a documented business rule defines the winning record (or aggregate duplicates instead).
- **Never** fill missing monetary amounts with `0`, interpolate dates, or silently drop unmatched rows without explicit business approval.
