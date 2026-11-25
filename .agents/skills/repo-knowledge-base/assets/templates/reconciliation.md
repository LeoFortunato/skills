# Reconciliacao — {{workflow-name}}
Dominio: {{dominio}}

> Obrigatorio para dominios `reconciliacao` e `controles-financeiros`. Opcional para demais.

## Regras de reconciliacao (auditaveis)

| # | Regra | Fonte | Validacao |
|---|-------|-------|-----------|
| 1 | Soma de entradas = soma de saidas | [a especificar] | `sum(inputs) == sum(outputs)` |
| 2 | [Regra de consistencia] | | |

## Controles financeiros

- [Controle 1 — ex: limite de valor, aprovacao]
- [Risco mitigado]

## Fontes e assuncoes (`AGENTS.md`)

- Inputs: `{{workflow-name}}/inputs/` — [descricao]
- Outputs: `{{workflow-name}}/outputs/` — [descricao]
- Assuncoes: [ex: taxa fixa, data de corte]

## Validacao — esperado vs. realizado (`AGENTS.md`)

Check leve, co-localizado com workflow; nao suite completa salvo solicitado.

```
Input exemplo:  [descrever]
Esperado:       [total, contagem, saldo]
Realizado:      [resultado do script/manual]
Diferenca:      [0 se ok]
Comando:        `python {{workflow-name}}/scripts/reconciliar.py` ou VBA
```

Registrar eviencia em `docs/evidencias/` se necessario para auditoria (nao versionar dados sensiveis).
