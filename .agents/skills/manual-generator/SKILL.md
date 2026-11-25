---
name: manual-generator
description: "Create, revise, or review human-facing corporate manuals in an existing DOCX template, including procedures, policies, training, and reference guides. Use when the deliverable needs company-specific identification and revision history; not for generic Word-file operations."
---

# Manual Generator

Create manuals for people to read and use, in natural Brazilian Portuguese, from the current company template. Preserve its identity and make the instructions accurate, clear, and usable. A final manual MUST have complete identification and revision control; filling only the header does not satisfy this requirement.

## 1. Establish scope and required information

Read the user's instructions, attachments, and relevant source files. Establish the company, subject, audience, purpose, process boundaries, prerequisites, responsible roles, actions, decisions, and expected results.

- Cover operations, policy, training, reference, products, services, or technical work; do not assume the subject is software.
- For software procedures, describe what a person does in the interface. Preserve exact screen, field, button, menu, and file names from the sources.
- Do not invent company rules, systems, credentials, endpoints, responsibilities, approval limits, fiscal parameters, or legal requirements. A screenshot of one transaction is not authority for a general business rule.
- For a revision, identify the existing manual and what changed. Read its content and revision history before drafting.

Collect the following metadata from the user or explicitly applicable sources:

| Required information | Use |
|---|---|
| Company and document title | Select the model and replace the header title |
| Document code | Replace the example code with the confirmed identifier |
| Original issue date | Fill the header; preserve it when revising |
| Current revision number and date | Fill the header and the corresponding history row |
| Description of this issue/change | Explain what was issued or changed |
| Preparer | Identify the person or role confirmed for this document |
| Approval date and approver | Record actual, confirmed approval |

Reuse metadata only when it belongs to the same document and remains applicable. Do not copy a person's name, approval, date, or code from an unrelated example. Do not infer the preparer or approver from the operating-system account, DOCX properties, or an agent's name.

Ask for missing facts early, grouping related questions. Pause only the dependent work; continue extraction, content planning, and template inspection. Do not insert `[A DEFINIR]`, blanks, or invented approval into a final manual. If the user explicitly requests a draft, identify it as `RASCUNHO — NÃO APROVADO`, fill the known information, and clearly identify outstanding metadata. A draft does not pass the final-delivery gate.

## 2. Inspect the current template and relevant examples

Discover the template and output folder in the repository (for example under `manuais/`, `templates/`, or `docs/`), or ask the user to confirm the source DOCX template and destination folder if unclear. Inspect only the selected model during generation; inspect multiple models only when the task explicitly concerns the templates or this skill.

Read [template-and-examples.md](references/template-and-examples.md) when locating fields, selecting an example, or migrating an older manual. It records the inspected structure and known legacy defects. The actual current template takes precedence over that reference.

- Inspect body, header, and footer separately, including their tables, text split across runs, styles, relationships, images, and section settings. Body-only extraction misses document identification.
- The current models place the six-column revision table in the document body, near the beginning. It is independent of the footer. Keep that placement and fill its cells directly.
- The header contains the company logo, title, code, issue date, revision date, and revision number. `NOME IT (Nome Processo)` and `PRO-FIN-01` are sample values, not ready-to-use metadata.
- The footer contains the company's ownership notice. Preserve its exact text and formatting.
- The inspected models have no `{{placeholders}}`, bookmarks, or linked revision fields. Do not assume a template-filling tool or updating Word fields will populate them.

## 3. Edit a separate copy safely

Use [office-mcp](../office-mcp/SKILL.md) when its tools are available. Prefer template-safe edits through Windows Word COM or OOXML when a generic tool cannot preserve the model.

- Never alter or overwrite a source template. Start from a separate copy of the current company model; do not rebuild it from scratch.
- Preserve the logo, colors, fonts, page size, header/footer structure, table geometry, borders, and section settings. Adjust body spacing and image size only as needed to prevent collisions and improve legibility.
- Identify tables by their labels, not a fixed index; there are tables in both the header and body. Preserve cell properties, merged cells, paragraph formatting, and run formatting when changing text.
- When migrating an older manual, transfer its supported content, images, and revision history into a copy of the current template. Do not copy the old footer or whole section settings, which would restore the obsolete revision table. Preserve valid history verbatim; flag incomplete historical rows for confirmation instead of inventing missing data.
- Keep embedded-image relationships and media files valid. Do not replace all cell or paragraph XML in a way that removes formatting, logos, or references.
- Use Word COM in a separate invisible instance, disable macros and automatic external-link updates, open source documents read-only, and close documents and that instance in `finally`. Never close the user's Word session.
- Use native Windows commands and paths. Do not install tools solely because a named MCP tool is unavailable. For OOXML inspection, Python's `zipfile` and XML libraries can read DOCX directly.

## 4. Fill the revision table — mandatory

The versioning table is an independent record in the body. NEVER move it to the footer, recreate it there, link it to footer fields, or leave it empty in a final manual. Complete all six cells in every recorded revision row:

| Column in the model | Required content |
|---|---|
| `Revisão N°` | Confirmed revision number, retaining the document's numbering convention |
| `Data` | Actual issue/revision date, formatted `DD/MM/AAAA` |
| `Descrição da Revisão` | A specific description of the issue or change, in PT-BR |
| `Elaborador` | Confirmed preparer for that revision |
| `Data de Aprovação` | Actual, confirmed approval date, formatted `DD/MM/AAAA` |
| `Aprovador` | Confirmed approver for that revision |

- For a new document, the models start at `00`; confirm a different starting number only when the user or applicable document control requires it. Use `Emissão inicial` for a confirmed first issue.
- For an update, preserve previous rows and add a new row using the existing formatting. Advance the revision number according to the document's convention; do not reset it to `00`, reuse a revision number, or erase history.
- Describe the change specifically, such as `Inclui conferência dos produtos antes da importação`, rather than `OK`, `Atualizado`, or an approval status. Do not rewrite historical descriptions without authorization.
- Keep the header's revision number and revision date identical to the latest row's `Revisão N°` and `Data`. On initial issue, use the issue date as the initial revision date. Preserve the original issue date on subsequent revisions.
- Fill every occurrence in the headers used by the document, including separate first/even-page headers when present. Preserve intentional section links for headers; the independent body revision table must not become a repeating header/footer table.
- Never substitute today's date for an unknown historical date or approval date. Never infer that drafting, generating a file, or reviewing its layout constitutes business approval.
- Do not use `N/A`, dashes, `Pendente`, or placeholders to make a final table appear complete. Missing approval requires confirmed information or an explicitly requested draft.

## 5. Write and illustrate for the reader

Write all manual content in natural PT-BR using [better-portuguese](../better-portuguese/SKILL.md).

- Explain actions in the order a person performs them. State who acts, what they do, and how they recognize the result.
- For procedures, use a brief purpose, relevant prerequisites, numbered actions, and completion checks. Add exceptions, warnings, records, and escalation paths only when supported by sources and useful for this process.
- For policies, training, or reference guides, organize around the reader's questions and decisions. Do not force a procedural outline onto every subject.
- Distinguish example data from instructions. Names, amounts, fiscal codes, and options shown in one capture must not become defaults for other operations.
- Preserve source-supported distinctions such as draft versus authorized document, full versus partial operation, and actions after success or failure. Do not invent outcomes that the sources do not show.
- Avoid code, APIs, database structures, or implementation notes unless the user requests technical instructions that require them.

Use relevant attached images or images embedded in the source manual. Inspect local images with the image-viewing tool; use OCR only as an aid and verify recognized labels visually. For PDF sources, use available extraction tools or [office-mcp](../office-mcp/SKILL.md); use OCR for scanned pages.

- Place each useful figure near its related action, with a sequential PT-BR caption and an explicit reference when helpful.
- Preserve aspect ratio and ensure labels are readable at the final page size. Crop only irrelevant areas, retaining necessary context. Do not fabricate screens or mix company assets.
- Prefer images in line with text. Keep a heading with its first paragraph, and an image with its caption. Avoid isolated captions, split revision rows, oversized screenshots, and excessive blank pages.
- Ask when an attachment is unreadable, contradictory, or insufficient to establish a step. Continue work that does not depend on that answer.

## 6. Verify and deliver

Save to the user's chosen location, otherwise the company's folder above. Use a descriptive filename identifying the company and subject; retain an established code and filename convention when supplied. For updates, create a separate revision copy unless replacing the existing deliverable is explicitly authorized.

Run the bundled read-only checker from the repository root:

```bash
python .agents/skills/manual-generator/scripts/check_revision_control.py "<output-folder>/<Manual_Name>.docx"
```

The checker validates the DOCX package, revision-table placement and completeness, dates, revision order, and header consistency. Exit code `0` means these structural checks passed; `1` means corrections are required; `2` means the file could not be inspected. It does not verify actual approval, source accuracy, company identity, or visual layout. A draft may fail it and MUST NOT be presented as final.

Render the finished DOCX to PDF using an available Office conversion tool or Windows Word COM. Visually inspect every page at a readable scale, including all header/footer variants. Keep the PDF as a QA intermediate unless requested as a deliverable. Correct defects and render again. If reliable rendering is unavailable, report that layout verification remains pending.

Before final delivery, confirm:

- [ ] Correct current company template, logo, ownership notice, title, and confirmed code.
- [ ] Revision table in the body only, with all six fields complete in every history row.
- [ ] Header dates/revision consistent with the history; original issue date preserved on updates.
- [ ] Preparer, approver, and approval dates supported by confirmed information.
- [ ] No unresolved placeholders, sample metadata, invented rules, or unexplained example values.
- [ ] Actions, exceptions, and figures supported by the supplied sources; language reviewed in PT-BR.
- [ ] DOCX opens correctly; relationships and images preserved; structural checker passes.
- [ ] All pages visually checked for readable figures, table alignment, spacing, clipping, and page breaks.
- [ ] Source templates and unrequested existing deliverables preserved.

Provide a link to the DOCX and briefly state its company, code, revision, and validation outcome. Report any pending information or verification explicitly; do not call an incomplete or unapproved document final. When editing repository files, update only `[Unreleased]` in the root changelog.
