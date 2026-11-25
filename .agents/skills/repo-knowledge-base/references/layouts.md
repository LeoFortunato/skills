# Documentation Layouts

Layout B is the default (`AGENTS.md` — each workflow in its own topical folder). The skill detects existing layouts and migrates only upon explicit confirmation.

## Layout A — Minimalist Flat

For early exploration (1–3 workflows). Not recommended as the repository expands.

```
/
├── AGENTS.md / CHANGELOG.md / README.md
└── docs/
    ├── index.md        # index with columns: Workflow | Domain | Purpose | Docs
    ├── overview.md
    └── workflows.md    # sections grouped by domain
```

- When to use: Proof-of-concept, small single-purpose workflows.
- Trade-off: Makes domain-specific traceability and audit trail harder to maintain.
- Skill support: Scaffold adds a section to `workflows.md` with domain tag; audit checks declared domain.

## Layout B — Modular by Workflow + Transversals (Default Standard)

Explicit domain per workflow directory; co-located traceability. `common/` only when reused across >= 2 workflows. Transversals (root knowledge base and improvement backlog) reside in `docs/` outside workflow folders.

```
/
├── AGENTS.md / CHANGELOG.md / README.md
├── docs/
│   ├── index.md        # global index: Workflow | Domain | Purpose | Docs | Status + transversal sections
│   ├── knowledge-base/
│   │   ├── README.md              # root KB index (Both)
│   │   ├── empresas/{empresa-a.md}
│   │   ├── matriz-sistemas.md     # consolidated systems matrix
│   │   └── glossario.md
│   ├── oportunidades/
│   │   └── backlog.md             # simple backlog table
│   └── _templates/     # optional
├── <workflow>-mapping/
│   ├── README.md       # Domain: mapping
│   ├── docs/{overview.md,reconciliation.md?,runbook.md}
│   └── scripts/
├── <workflow>-reconciliacao/
│   └── ...
├── <workflow>-dashboards/
│   └── ...
└── common/             # only when reuse is proven
```

- When to use: Official repo standard; scales with data governance, reconciliation, and audit requirements.
- Skill support: `scaffold_workflow.py <name> --domain <domain>` creates layout with required sections by domain; `audit_docs.py` validates `conhecimento/index.md` against folders and requires `reconciliation.md` for `reconciliacao` and `controles-financeiros`.

## Layout C — Knowledge Hub (Diataxis + ADRs)

For mature enterprise repositories with broad stakeholder audiences and formal architectural decisions.

```
docs/
├── index.md            # with Domain column
├── tutorials/ how-to/ reference/ explanation/
├── adr/                # 0001-... for integration/governance architectural decisions
└── runbooks/
workflows/
└── <workflow>/
    ├── README.md       # Domain: ...
    └── ...
```

- When to use: Requirement for formal ADRs, structured tutorials, and split runbooks across domains.
- Trade-off: Higher maintenance overhead.
- Skill support: Scaffold creates `docs/<type>/` and ADRs; audit checks ADRs for integration/governance decisions.

## Layout Detection

1. `docs/tutorials/` or `docs/adr/` exists -> Layout C
2. >= 2 root directories with `README.md` containing `Dominio:` / `Domain:` -> Layout B
3. Otherwise -> Layout A
