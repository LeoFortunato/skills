# {{workflow-name}}
Dominio: {{dominio}}

Proposito: [1-2 frases — o que este workflow entrega e para quem; dominio {{dominio}}].

## Escopo

- Entradas: [arquivos/sistemas — a especificar pelo autor, nunca inventar]
- Saidas: [artefatos/relatorios]
- Regras/Controles: [regras auditaveis; para reconciliacao/controles-financeiros detalhar em docs/reconciliation.md]

## Como usar

1. [Passo 1]
2. [Passo 2 — comando: `python {{workflow-name}}/scripts/...` ou VBA `.bas`]

## Estrutura

```
{{workflow-name}}/
├── README.md          # este arquivo (dominio + controles)
├── docs/
│   ├── overview.md    # contexto, fontes, assuncoes
│   ├── reconciliation.md # obrigatorio se dominio=reconciliacao/controles-financeiros
│   └── runbook.md     # opcional, operacao manual
└── scripts/           # Python/VBA/HTML (ver AGENTS.md)
```

## Traceabilidade (auditavel — `AGENTS.md`)

- Inputs: `{{workflow-name}}/inputs/` — fonte: [a especificar], formato: [xlsx/csv/api]
- Regras: [resumo ou `docs/reconciliation.md`]
- Outputs: `{{workflow-name}}/outputs/` — [artefatos]
- Assuncoes: [documentadas]
- Validacao: [esperado vs. realizado — para logica financeira, check manual; `AGENTS.md`]
- CHANGELOG: `CHANGELOG.md#[Unreleased]` — adicionar entrada ao alterar este workflow

## Referencias

- `AGENTS.md` — diretrizes e dominios
- `conhecimento/index.md` — indice global
- `references/domain-taxonomy.md` — definicao do dominio
