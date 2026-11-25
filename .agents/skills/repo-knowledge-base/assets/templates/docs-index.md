# Indice de Documentacao

> Atualizado em: {{date}} | Layout: {{layout}} | Repo: {{repo-name}} | Dominios: mapping, integracao, controles-financeiros, reconciliacao, traceabilidade, dashboards, governanca, marketplace

| Workflow | Dominio | Proposito (1 linha) | Docs | Status |
|----------|---------|---------------------|------|--------|
| {{workflow}} | {{dominio}} | [descrever] | [README]({{workflow}}/README.md) · [overview]({{workflow}}/docs/overview.md){{reconciliation-link}} | ativo |

## Base de Conhecimento

- [Empresas](docs/knowledge-base/empresas/) — fichas por empresa (Ambos: fichas + visao consolidada)
- [Matriz de sistemas](docs/knowledge-base/matriz-sistemas.md) — visao consolidada
- [Glossario](docs/knowledge-base/glossario.md) — termos e siglas

## Oportunidades

- [Backlog](docs/oportunidades/backlog.md) — backlog simples

## Regras globais

- Fonte da verdade: `AGENTS.md`, `CHANGELOG.md`, `README.md`
- Cada workflow declara `Dominio: <um dos 8>` no README.md (`references/domain-taxonomy.md`)
- Layout B modular por padrao; `common/` apenas se reuso ≥2 workflows
- Nunca versionar `.env`; documentar variaveis de ambiente sem incluir segredos reais
- Para logica financeira: validacao esperado vs. realizado (`AGENTS.md`)

## Como contribuir

1. `py .agents/skills/repo-knowledge-base/scripts/scaffold_workflow.py <nome> --domain <dominio>`
2. Preencher secoes obrigatorias por dominio
3. Atualizar este indice
4. Adicionar entrada em `CHANGELOG.md#[Unreleased]`
