---
name: repo-knowledge-base
description: "Audit, query, or maintain this repository knowledge base, project index, company profiles, workflow documentation, traceability, or opportunity backlog. Use when organizing or verifying repository knowledge; start from conhecimento/index.md and preserve source evidence."
---

# Repo Knowledge Base

Agnostic knowledge base for this repository. Place each project under its primary deliverable folder and keep its inputs, rules, outputs, and instructions together. Use `conhecimento/index.md` as the central entry point.

## Domains and Transversals

See `references/domain-taxonomy.md` for the 8 domains. `references/knowledge-base-schema.md` and `references/opportunities-schema.md` define the transversals. Never invent proprietary systems; if information is not in the repository, ask the author (`AGENTS.md`).

## Principles

- **Agnostic:** Does not assume company/system/credentials. Rely on repository evidence; do not invent facts.
- **Missing information:** Check the repository first. If a required factual detail is missing, ask the author before filling or generating the affected document. Continue independent work when possible.
- **No unwanted placeholders:** Do not replace missing information with placeholders, fictitious examples, "to be specified", "TBD", or equivalent text. Use placeholders only when the user explicitly requests them. Bracketed/curly tokens in templates are internal instructions and must not remain in delivered materials.
- **Security:** Do not solicit or record secrets or sensitive data. If a necessary field could expose sensitive data, ask which safe alternative should be used; do not invent a value.
- **Single source of truth:** The repository is the source of truth. Preserve reconciliation and traceability: auditable inputs, rules, and outputs; document assumptions and data sources (`AGENTS.md`).
- **Simplicity:** Follow the solution folders in `AGENTS.md`; use a shared folder only when at least two projects reuse its contents (`AGENTS.md`).
- **Deliverables in PT-BR:** For relevant changes, consult and update only `CHANGELOG.md#[Unreleased]`; do not read historical sections unless explicitly requested. Alert on secrets and sensitive data.

## When to Read References (`references/`)

- `references/domain-taxonomy.md` — classify workflow by domain and required sections.
- `references/knowledge-base-schema.md` — when creating/consulting root base (companies, matrix, glossary).
- `references/opportunities-schema.md` — when registering/consulting opportunity backlog (simple format).
- `references/layouts.md` — detect/migrate Layouts A/B/C; B is default.
- `conhecimento/index.md` — central project index by primary deliverable.
- `references/validation-checklist.md` — comprehensive audit (workflows + transversals).
- `assets/templates/` — scaffolding; copy without loading everything into context.

## General Workflow

1. Detect layout (A/B/C) — see `references/layouts.md`. B is default; preserve existing layout.
2. Classify intent:
   **Query?** -> Section 1 | **Create workflow?** -> Section 2 | **Audit?** -> Section 3 | **Root base (companies/glossary)?** -> Section 4 | **Opportunities/backlog?** -> Section 5
3. Execute and, upon structural change, update `conhecimento/index.md` and record in `CHANGELOG.md#[Unreleased]`.

## 1. Query / Answer (Q&A and onboarding)

Use for "where is reconciliation X", "which company uses system Y", "which opportunity covers Z".

1. Scan: `AGENTS.md` -> `README.md` -> `conhecimento/index.md` -> `conhecimento/knowledge-base/` -> `conhecimento/oportunidades/` -> domain workflow `README.md` -> workflow `docs/`. Do not read the changelog during queries; when a task requires checking or recording the current change, consult only `[Unreleased]`. Do not reread files already in context unless modified.
2. Answer citing `path:line` and `AGENTS.md` where applicable. For financial logic (`AGENTS.md`), include expected vs. actual values if available.
3. If not found, describe what is missing, indicate the probable domain/transversal, and ask the author for required facts. Offer scaffold (Sec. 2/4/5) or indexing where appropriate; do not fill gaps with placeholders without explicit instruction.
4. Never expose `.env` or sensitive financial data; alert if requested.

## 2. Create / Scaffold (new workflow)

Use for "create reconciliation workflow X", "new integration Y".

1. Gather a hyphen-case name, primary deliverable folder, and domain when relevant, using repository evidence. Ask for missing factual requirements, including inputs, outputs, rules, sources, assumptions, and validation.
2. Generate material only after obtaining required facts. If an essential fact is missing, ask the author rather than leaving placeholders; use placeholders only when explicitly requested. Validate the name; verify `common/` only if reused across >= 2 workflows.
3. Modular Layout B structure:
   ```
   <solution-folder>/<workflow>/
   ├── README.md        # purpose, domain, scope, controls
   ├── docs/{overview.md,reconciliation.md?,runbook.md}
   └── scripts/
   ```
   Copy `assets/templates/workflow-readme.md` and `overview.md`; for `reconciliacao`/`controles-financeiros`, include `reconciliation.md`. Adapt for A/C via `references/layouts.md`.
4. Fill required sections (`domain-taxonomy.md`): Purpose, Scope, Rules/Controls, Traceability, Sources/Assumptions, Validation (expected vs. actual). Resolve template markers; do not output them as placeholders.
5. Add the project to `conhecimento/index.md` under its primary deliverable, linking to its own README.
6. Validate with `validation-checklist.md`. For relevant changes, update only `[Unreleased]`; do not read or edit historical release sections.

> **Security:** Never request or store secret values. If configuration requires environment variables, confirm variable names and usage; create `.env.example` with dummy values only if requested. For financial logic, require manual verification of expected vs. actual (`AGENTS.md`).

## 3. Audit / Validate (governance and traceability)

Use before commit/PR or when asked to "audit docs".

1. Run `references/validation-checklist.md`:
   - Projects: each project is in the correct solution folder, has its own README, and is linked from `conhecimento/index.md`; check traceability where relevant.
   - Transversals: `conhecimento/knowledge-base/` has company profiles + consolidated view? `conhecimento/oportunidades/backlog.md` exists and follows the simple schema?
   - `AGENTS.md`/`CHANGELOG.md` consistent? No unspecified systems? Sensitive data alerts respected?
2. Output: report `OK / Warning / Missing` with `file:line` and action. Do not auto-correct without confirmation.
3. Automation from repo root: `python .agents/skills/repo-knowledge-base/scripts/audit_docs.py` (terminal report; `--strict` exits `1` on `Falta`; `--output <path>` saves without overwriting) and `python .agents/skills/repo-knowledge-base/scripts/scaffold_workflow.py <name> --domain <domain> --type <solution-folder>`.

## 4. Root Knowledge Base (transversal)

Use for "create knowledge base", "document group companies", "glossary".

Covers the **Both** scope: company profiles + consolidated view + glossary. This is transversal documentation, not a workflow; located in `conhecimento/knowledge-base/`.

Before creating profiles, matrix, or glossary, inspect the repository and ask the author for missing factual details (companies, systems, owners, sources, and terms). Do not fill gaps with placeholders or fictitious examples; use placeholders only if explicitly requested. Do not solicit or record sensitive data.

Structure (`references/knowledge-base-schema.md`):
```
conhecimento/knowledge-base/
├── README.md              # base index (lists companies + links)
├── empresas/
│   ├── _template.md       # copied from assets/templates/knowledge-base-empresa.md
│   ├── empresa-a.md
│   └── ...
├── matriz-sistemas.md     # systems x companies x workflows (consolidated view)
└── glossario.md           # group terms, acronyms, domains
```
Scaffold from repo root: `python .agents/skills/repo-knowledge-base/scripts/scaffold_knowledge_base.py` or manual template copying after collecting necessary information. Each profile contains safe identification, context, systems, related workflows (links to folders), owners, sources/assumptions. Ask the author for any missing factual field. Consolidated matrix reflects confirmed data. Update `conhecimento/index.md` with a "Base de Conhecimento" section.

## 5. Improvement Opportunities (simple backlog)

Use for "register opportunity", "list backlog", "prioritize improvements".

Uses the **simple backlog** format: single table in `conhecimento/oportunidades/backlog.md` (no Kanban pipeline). See `references/opportunities-schema.md`.

When registering an opportunity, use facts provided by the user or found in the repository. Ask for missing title, domain, origin, impact, effort, status, owner, or links; do not create fictitious entries or placeholders without explicit request.

Columns: `ID | Titulo | Dominio | Origem | Impacto | Esforco | Status | Dono | Workflow/Docs`. Status values: `backlog | em-analise | aprovado | feito | arquivado`. Copy `assets/templates/oportunidades-backlog.md` to start; add rows using `assets/templates/oportunidade-linha.md` as reference. Update `conhecimento/index.md` with an "Oportunidades" section.

## Resources

- `scripts/scaffold_workflow.py` — `python .agents/skills/repo-knowledge-base/scripts/scaffold_workflow.py my-workflow --domain reconciliacao --type analises-e-planilhas` (run from root)
- `scripts/scaffold_knowledge_base.py` — `python .agents/skills/repo-knowledge-base/scripts/scaffold_knowledge_base.py` (creates root structure; run from root)
- `scripts/audit_docs.py` — `python .agents/skills/repo-knowledge-base/scripts/audit_docs.py` validates workflows + root KB + opportunities and prints report; `--strict` exits `1` on `Falta` findings and `--output <path>` saves without overwriting (run from root)
- `assets/templates/` — `workflow-readme.md`, `overview.md`, `reconciliation.md`, `docs-index.md`, `adr.md`, `knowledge-base-empresa.md`, `knowledge-base-matriz.md`, `glossario.md`, `oportunidades-backlog.md`
- `references/` — `domain-taxonomy.md`, `knowledge-base-schema.md`, `opportunities-schema.md`, `layouts.md`, `manifest-schema.md`, `validation-checklist.md`
