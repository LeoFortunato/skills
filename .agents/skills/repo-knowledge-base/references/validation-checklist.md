# Audit Checklist — Governance and Traceability

Use before commit/PR or when asked to `audit docs`. Mark OK / Warning / Missing per `AGENTS.md` rules.

## Structure and Taxonomy (Workflows + Transversals)

- [ ] Each project is under the folder for its primary deliverable, with its code, data, assets, and instructions together?
- [ ] `conhecimento/index.md` links to every active project and shared standard?
- [ ] If a project declares a domain, is it supported by its README and sources?
- [ ] `common/` exists only if >= 2 workflows share code? Has `README.md`?
- [ ] `conhecimento/knowledge-base/` exists with `README.md` + >= 1 profile in `empresas/` + `matriz-sistemas.md` + `glossario.md` (`knowledge-base-schema.md`)? (Both)
- [ ] `conhecimento/oportunidades/backlog.md` exists with columns ID | Titulo | Dominio | Origem | Impacto | Esforco | Status | Dono (`opportunities-schema.md`)? (Simple backlog)

## Workflow Content (Required Sections)

- [ ] Purpose (1–2 sentences) + Scope (inputs/outputs) completed without unwanted placeholders?
- [ ] Rules/Controls documented and auditable?
- [ ] Traceability: inputs, rules, outputs, sources, and assumptions documented?
- [ ] For `reconciliacao` / `controles-financeiros`: `docs/reconciliation.md` exists with rules + expected vs. actual validation?
- [ ] Validation described (command or manual check with expected vs. actual for financial logic)?

## Consistency and Governance

- [ ] `AGENTS.md` reflects current repository structure (no non-existent directories)?
- [ ] Root `README.md` links to `conhecimento/index.md`?
- [ ] Valid relative internal links? No invented URLs or proprietary systems?
- [ ] For relevant changes, `[Unreleased]` records the current change (`AGENTS.md` changelog rule). Consult only this section; do not read previous releases.
- [ ] For Layout C, ADR created for significant architectural decisions?

## Security and Sensitive Data (Alert Only)

- [ ] No versioned `.env`? `.env.example` contains no real secrets?
- [ ] No hard-coded credentials or tokens in docs or scripts?
- [ ] No sensitive financial data logged in examples or test outputs?

## Expected Audit Output (`scripts/audit_docs.py`)

```markdown
## Auditoria docs — YYYY-MM-DD

| Item | Status | Arquivo | Acao |
|---|---|---|---|
| workflow sem Dominio | Falta | meu-workflow/README.md:2 | declarar Dominio: reconciliacao |
| reconciliation.md ausente | Falta | reconciliacao-x/docs/reconciliation.md | criar via scaffold --domain reconciliacao |
| conhecimento/index.md dominio divergente | Atencao | conhecimento/index.md:7 | corrigir dominio |
| base sem ficha | Falta | conhecimento/knowledge-base/empresas/ | criar ficha via knowledge-base-empresa.md |
| backlog sem colunas | Falta | conhecimento/oportunidades/backlog.md:3 | copiar oportunidades-backlog.md |
| CHANGELOG sem entrada | Atencao | CHANGELOG.md:9 | adicionar em [Unreleased] |
| possivel segredo | Atencao | docs/overview.md:42 | remover e usar placeholder |
```
