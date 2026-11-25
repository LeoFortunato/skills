# Schema — Improvement Opportunities (Simple Backlog)

Transversal documentation maintained in `docs/oportunidades/`. Selected format: **simple backlog** — single table in `backlog.md`, without a Kanban pipeline. Agnostic; never invent systems or metrics.

## Structure

```
docs/oportunidades/
├── README.md      # optional, short index pointing to backlog.md
└── backlog.md     # single table (source of truth)
```

`conhecimento/index.md` must include the section:

```markdown
## Oportunidades
- [Backlog](docs/oportunidades/backlog.md) — 12 oportunidades, 3 em analise
```

## `backlog.md` — Schema

Copy `assets/templates/oportunidades-backlog.md`. Mandatory columns (simple):

| ID | Titulo | Dominio | Origem | Impacto | Esforco | Status | Dono | Workflow/Docs |
|---|---|---|---|---|---|---|---|---|
| OPP-001 | Automatizar batimento X | reconciliacao | mapeamento Y | alto | medio | backlog | a definir | [link] |
| OPP-002 | Criar dashboard Z | dashboards | gap de visibilidade | medio | baixo | em-analise | | |

Rules:

- ID: `OPP-###` sequential, never reused.
- Domain: one of the 8 domain slugs (`domain-taxonomy.md`) or `transversal`.
- Origin: workflow, knowledge base, audit finding, etc. — concise.
- Impact: `baixo | medio | alto | critico` (initial assessment).
- Effort: `baixo | medio | alto` (t-shirt sizing).
- Status: `backlog | em-analise | aprovado | feito | arquivado`.
- Owner: role or functional responsibility, avoiding individual names if sensitive. If unspecified, ask the author; use placeholders only if explicitly requested.
- Workflow/Docs: relative link to workflow or `docs/knowledge-base/...` where applicable.

## Adding an Opportunity

Do not create an individual file per opportunity (prevents file sprawl). Add a **row** directly to the table in `backlog.md` using `assets/templates/oportunidade-linha.md` as reference. Example:

```markdown
| OPP-003 | Revisar controle Y | controles-financeiros | auditoria 2026-09 | alto | medio | backlog | financeiro | [controles-teste/README.md](../controles-teste/README.md) |
```

## Audit Checks

`audit_docs.py` checks: Does `backlog.md` exist? Are mandatory columns present? Are IDs unique? Are sensitive details excluded?
`validation-checklist.md` includes verification items for the opportunity backlog.
