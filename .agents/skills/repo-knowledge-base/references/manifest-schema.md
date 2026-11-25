# Manifest and Global Index Schema

## `conhecimento/index.md` (Mandatory, Layout B)

Single entry point for the repository. Maintained through skills in §2-§5. Includes a Domain column (`domain-taxonomy.md`) and transversal sections (root knowledge base and improvement opportunities).

```markdown
# Indice de Documentacao

> Atualizado em: YYYY-MM-DD | Layout: B | Dominios: mapping, integracao, controles-financeiros, reconciliacao, traceabilidade, dashboards, governanca, marketplace

| Workflow | Dominio | Proposito (1 linha) | Docs | Status |
|---|---|---|---|---|
| reconciliacao-pagamentos | reconciliacao | Batimento pagamentos vs. extrato | [README](reconciliacao-pagamentos/README.md) · [reconciliation](reconciliacao-pagamentos/docs/reconciliation.md) | ativo |
| integracao-erp | integracao | Sincroniza ERP ↔ planilha | [README](integracao-erp/README.md) | ativo |
| common | — | Scripts compartilhados | [README](common/README.md) | compartilhado |

## Base de Conhecimento
- [Empresas](docs/knowledge-base/empresas/) — fichas por empresa (Ambos: fichas + visao consolidada)
- [Matriz de sistemas](docs/knowledge-base/matriz-sistemas.md)
- [Glossario](docs/knowledge-base/glossario.md)

## Oportunidades
- [Backlog](docs/oportunidades/backlog.md) — 12 oportunidades, 3 em analise

## Regras globais
- Fonte: AGENTS.md, CHANGELOG.md
- Cada workflow declara Dominio no README.md
- `common/` so se reuso ≥2 workflows
```

Rules:
- One line per workflow. Domain must match one of the 8 slugs (`domain-taxonomy.md`).
- Relative links only; no invented URLs.
- Status: `ativo` | `rascunho` | `depreciado` | `compartilhado`.
- For `reconciliacao` and `controles-financeiros`, a link to `docs/reconciliation.md` is expected.
- The rows above are examples. In the actual index, use verified facts; ask the author when purpose or status cannot be confirmed. Do not leave placeholders or fictitious entries unless explicitly requested.

## Workflow `README.md` (Layout B)

```markdown
# reconciliacao-pagamentos
Dominio: reconciliacao

Propósito: 1-2 frases — o que entrega e para quem.

## Escopo
- Entradas: [arquivos/sistemas]
- Saídas: [artefatos/relatorios]
- Regras: [regras de negocio auditaveis]

## Controles / Reconciliacao
- [Regra auditavel 1]
- Validacao: esperado vs. realizado (ex: soma inputs = outputs)

## Como usar
1. ...

## Traceabilidade
- Inputs: `caminho/arquivo` (fonte + formato)
- Regras: `docs/reconciliation.md` ou secao acima
- Outputs: `caminho/arquivo`
- Assuncoes: [documentadas]
- CHANGELOG: `CHANGELOG.md#[Unreleased]`
```

## ADR (Layout C)

`docs/adr/0001-titulo.md` — use for significant integration, governance, or marketplace architectural decisions.
Never invent systems; ask the author when the repository does not confirm which system is in use. Use placeholders only if explicitly requested.
