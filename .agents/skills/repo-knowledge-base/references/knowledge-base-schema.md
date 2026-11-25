# Schema — Root Knowledge Base (Transversal)

This is not a workflow; it is transversal documentation maintained in `docs/knowledge-base/`. It covers the **Both** scope: individual company profiles + consolidated view + glossary. Company-agnostic; inspect the repository and ask the author for any missing factual details. Do not use placeholders or "TBD" unless explicitly requested by the user.

## Structure

```
docs/knowledge-base/
├── README.md              # base index
├── empresas/
│   ├── empresa-a.md       # individual company profile
│   └── empresa-b.md
│   matriz-sistemas.md     # consolidated view: systems x companies x workflows
└── glossario.md           # group glossary
```

`conhecimento/index.md` must include the section:

```markdown
## Base de Conhecimento
- [Empresas](docs/knowledge-base/empresas/) — fichas por empresa
- [Matriz de sistemas](docs/knowledge-base/matriz-sistemas.md) — visao consolidada
- [Glossario](docs/knowledge-base/glossario.md)
```

## Company Profile (`empresas/<slug>.md`)

Copy from `assets/templates/knowledge-base-empresa.md`. Mandatory fields:

- Identification: legal company name and hyphen-case slug. Do not include real CNPJ; if another identifier is required, ask the author for a safe alternative.
- Context: role within the corporate group, business segment, non-sensitive notes.
- Systems: list of systems confirmed by the author or verified repository sources; never invent systems.
- Related workflows: relative links to `../<workflow>/README.md` + domain slug.
- Roles/Owners: business role or functional title (avoid personal names if sensitive), generic contact.
- Sources/Assumptions: information origin, verification date, recorded assumptions (`AGENTS.md`).

Header example:
```markdown
# Empresa A
Slug: empresa-a
```

## Consolidated Systems Matrix (`matriz-sistemas.md`)

Copy from `assets/templates/knowledge-base-matriz.md`. Table structure:

| Empresa | Sistema | Workflow | Dominio | Status |
|---|---|---|---|---|
| empresa-a | [sistema] | [link workflow] | reconciliacao | ativo |

Maintains a group-wide consolidated overview; update whenever a new workflow is scaffolded.

## Glossary (`glossario.md`)

Copy from `assets/templates/glossario.md`. Table format: Term | Definition | Domain | Source. Include group acronyms and terms across all 8 domains.

## Rules

- Never commit sensitive data (real CNPJs, credentials, bank account numbers). Ask the author for a safe alternative; use placeholders only if explicitly requested.
- Each company has its own file in `empresas/`; do not aggregate multiple companies in a single document.
- During documentation audits, `audit_docs.py` checks: Does `README.md` exist? Is there >= 1 company profile? Do `matriz-sistemas.md` and `glossario.md` exist?
