# Corporate DOCX Template Anatomy & Migration Guide

Read when inspecting identification fields, locating the revision table, or migrating a legacy manual. Always inspect the active repository's current DOCX template first; the actual template file remains the design authority.

## Expected Model Structure

A standard corporate DOCX manual template typically contains:

- An A4 portrait section and the company logo in a header table.
- Header identification labels: document title, document code, original issue date (`Data emissão:`), latest revision date (`Data de Revisão:`), and current revision number (`Revisão: 00`).
- A six-column revision table in `word/document.xml`, near the beginning of the body: `Revisão N°`, `Data`, `Descrição da Revisão`, `Elaborador`, `Data de Aprovação`, `Aprovador`.
- An initial row with revision `00` and blank metadata cells. Those blanks are input fields to complete, never permission to omit metadata.
- A footer containing only the company's ownership/confidentiality notice, with no revision table.
- Plain cell text rather than `{{placeholders}}`, bookmarks, content controls, or field instructions linking the revision table to the footer.

Do not locate the revision table by a hard-coded paragraph or table index, as templates differ in leading empty paragraphs. Identify its six column labels instead. Normalizing accents, case, and `N°`/`Nº` for lookup is acceptable; preserve the displayed labels.

The table renders once near the beginning of the document. Fill it in place and place the manual's content after it. Keep its column order and cell formatting. Assess exact vertical placement and page spacing in the rendered output.

Inspect `word/header*.xml` and `word/footer*.xml` as well as `word/document.xml`. A body-only paragraph/table listing cannot establish whether the document code, dates, company notice, or a legacy footer revision table are present.

## Legacy Manual Migration Pitfalls

Older corporate manuals often place their revision table inside the footer, repeated on every page, or leave header codes, dates, or preparer/approver fields incomplete:

- Use legacy manuals only as content and screenshot sources; NEVER treat them as template authority for revision control.
- Never copy a name, approval, date, or code from an unrelated manual.
- Do not carry over vague descriptions such as `OK` or `Atualizado` without authorization; keep verified historical descriptions verbatim and flag incomplete historical rows for confirmation.
- When migrating content into a copy of the current template, copy only body content and valid figures—do not copy the old footer or whole section settings, which would restore the obsolete footer revision table.

## Visual QA Observations

When exporting the generated DOCX to PDF for visual inspection:

- Verify that the body revision table stays independent of the footer notice and does not split awkwardly across page breaks.
- Keep headings with their first paragraph and screenshots with their captions.
- Remove unnecessary manual page breaks or oversized screenshots inherited from legacy drafts.
- Confirm that example transactions, screenshots, and fiscal parameters are labeled or replaced with process-confirmed details.

These observations guide safe generation and migration; do not rewrite unrelated legacy manuals automatically unless requested.
