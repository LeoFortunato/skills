---
name: xlsx-manipulation
description: "Create, read, or edit standalone .xlsx/.xlsm workbooks with openpyxl (formulas, BR formats, style preservation, reconciliation). Use for offline file-based workbook changes; use live Excel automation for open sessions and pandas-pro for tabular ETL."
license: MIT
---

# XLSX Manipulation (openpyxl)

Offline `.xlsx` and `.xlsm` workbook edits with `openpyxl` for financial and operational spreadsheets.

## Tool selection

- **`openpyxl`:** Offline creation, formatting, formulas, and structured updates to `.xlsx`/`.xlsm`.
- **Live Excel automation (e.g., `xlwings` / COM):** Open Excel workbooks, live formula recalculation, or VBA execution when running on a supported desktop environment.
- **`pandas-pro`:** Heavy DataFrame cleaning, joins, or reconciliation before exporting to Excel.

## Preservation & safety rules

- Work on a separate copy or save atomically; preserve untouched sheets, styles, merged cells, and charts.
- Pass `keep_vba=True` when loading and saving `.xlsm` workbooks.
- `load_workbook(path, data_only=True)` reads cached values only and strips formulas—**never** save a `data_only=True` workbook back over the source file.

## Brazilian formats & identifiers

- **Currency & numbers:** `R$ #,##0.00;[Red]-R$ #,##0.00` (or `#,##0.00` for plain numeric tables) and `0.00%` for rates.
- **Dates:** Write native Python `date`/`datetime` objects with `number_format = "DD/MM/YYYY"`.
- **Tax IDs & codes:** Store CNPJ (numeric or 14-char alphanumeric), CPF, NCM, and 44-char DF-e keys as strings with `number_format = "@"` to prevent leading-zero stripping or scientific notation.

## Formulas & readability

- Write Excel formulas using **English** function names (`=SUM(...)`, `=IF(...)`, `=SUMIFS(...)`), even for PT-BR Excel installations.
- Set explicit column widths with buffer, apply `ws.freeze_panes = "A2"` and `ws.auto_filter.ref` on tabular sheets, and use `NamedStyle` / `PatternFill` sparingly for headers and totals.

## Verification

- Re-open the saved file to verify sheet names, row counts, and reconciled monetary totals against the source.
- Remember `openpyxl` does not evaluate formulas: if downstream consumers read cached values without opening Excel, recalculate cached formula results before handoff.
