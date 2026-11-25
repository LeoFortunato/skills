# Overview — {{workflow-name}}
Dominio: {{dominio}}

## Contexto

[Por que este workflow existe. 2-3 frases. Relacao com mapping/integracao/governanca se aplicavel.]

## Regras de negocio (auditaveis)

- [Regra 1 — ex: todo lancamento deve ter centro de custo]
- [Regra 2 — ex: marketplace taxa X%]

## Dados e fontes (`AGENTS.md`)

- Fonte: [a especificar — nunca inventar sistema]
- Formato: [xlsx, csv, API, VBA]
- Linhagem: [origem → transformacao → destino]

## Controles e reconciliacao

- [Controle 1 — ex: soma inputs = soma outputs]
- Assuncoes: [ex: cambio do dia D]
- Ver `docs/reconciliation.md` se dominio=reconciliacao/controles-financeiros

## Governanca

- Dono: [area/papel]
- Qualidade: [regras de validacao]
- Retencao: [politica se aplicavel]

## Como validar (`AGENTS.md`)

[Para logica financeira: check manual esperado vs. realizado]

Ex:
- Input: `inputs/extrato.csv` (100 linhas, total R$ 10.000)
- Esperado: `outputs/conciliado.csv` com 100 linhas, diferenca 0
- Comando: `python {{workflow-name}}/scripts/validar.py` ou manual
