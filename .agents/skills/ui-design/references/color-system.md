# Sistema de Cores e Acessibilidade

Diretrizes para aplicação de cores, papéis semânticos, suporte a múltiplas marcas/temas e conformidade de contraste WCAG 2.1 AA. Consulte os tokens ou folhas de estilo do projeto ativo como fonte canônica quando existentes.

## 1. Estrutura Multi-Marca por Escopo (`data-brand`)

Separe temas ou marcas usando atributos na raiz (`:root[data-brand="<marca>"]`) mapeados para tokens semânticos:

### Exemplo de Tema Claro (`:root[data-brand="brand-light"]`)
- **Primária / Ação:** Cor de destaque com alto contraste para botões principais e chamadas para ação.
- **Secundária / Texto:** Tom escuro profundo para texto principal sobre fundo claro e cabeçalhos.
- **Texto Secundário:** Cinza neutro legível sobre superfícies brancas (razão ≥ 4.5:1).
- **Fundo Claro (Canvas):** Cinza muito claro (ex.: `#F2F3F5`) para fundo geral da página.
- **Superfície:** `#FFFFFF` para cards, painéis e tabelas.

### Exemplo de Tema Escuro (`:root[data-brand="brand-dark"]`)
- **Fundo Principal (Canvas):** `#000000` ou tom escuro profundo.
- **Superfície Escura:** `#111111` ou `#222222` para cards e divisores.
- **Texto Principal:** `#FFFFFF` para leitura confortável em fundos escuros.
- **Neutro Médio:** `#646464` para bordas e detalhes em superfícies claras.
- **Neutro Claro:** `#CCCCCC` ou `#999999` para textos secundários sobre fundo escuro.

## 2. Cores Semânticas de Estado

Devem ser independentes da marca da empresa e sempre acompanhadas por texto explicativo ou ícone legível:

| Papel | Tom Sugerido | Uso |
|---|---|---|
| **Sucesso** | `#1B7F45` (texto/borda) / `#E8F5ED` (fundo) | Confirmações, cálculos validados, registros corretos |
| **Aviso** | `#9E6500` (texto/borda) / `#FEF6E7` (fundo) | Atenção, estimativa, campo opcional não conferido |
| **Erro** | `#C5221F` (texto/borda) / `#FCE8E6` (fundo) | Erro de validação, código inválido, divergência |
| **Informativo** | `#1A73E8` (texto/borda) / `#E8F0FE` (fundo) | Orientações de preenchimento, referências normativas |

## 3. Requisitos Mandatórios de Contraste (WCAG 2.1 AA)

- **Texto normal (< 18pt regular):** Razão mínima de **4.5:1** contra o fundo.
- **Texto grande (≥ 18pt ou ≥ 14pt bold):** Razão mínima de **3:1**.
- **Controles interativos e bordas de foco:** Razão mínima de **3:1** contra superfícies adjacentes.
- **Atenção em temas escuros:** Cinzas médios como `#646464` atingem 5,92:1 sobre `#FFFFFF` (adequado), mas caem para 3,55:1 sobre `#000000` (insuficiente para texto normal). Use `#FFFFFF` ou cinzas claros (`#CCCCCC`) para texto legível sobre superfícies escuras.
- **Nunca use cor como único canal de informação:** Sempre combine cor com rótulo textual, símbolo ou indicador descritivo.
