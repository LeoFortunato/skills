# Visualização de Dados e Tabelas Analíticas

Padrões para apresentação de dados quantitativos, simulações tributárias, relatórios de frete e comparativos operacionais.

## 1. Princípios de Clareza

- **Proporção Tinta-Dados (Data-Ink Ratio):** Maximize a informação útil e elimine ruídos visuais decorativos. Evite fundos coloridos saturados em tabelas inteiras.
- **Tabelas como Primeira Escolha:** Em dados financeiros e tributários, uma tabela bem estruturada supera gráficos decorativos, pois permite conferência exata de centavos e alíquotas.
- **Gráficos em CSS Puro:** Para dashboards simples no repositório, prefira barras horizontais e indicadores construídos em CSS puro (`flex` / `width: X%`) antes de pensar em bibliotecas JS pesadas.

## 2. Formatação de Tabelas Operacionais

- **Cabeçalhos fixos ou destacados:** Use `th` semântico com fundo sutil e texto em negrito suave.
- **Números tabulares:** Aplique `font-variant-numeric: tabular-nums;` para que dígitos ocupem a mesma largura e colunas numéricas alinhem perfeitamente.
- **Destaque de Totais e Subtotais:** Linhas de total devem ter borda superior reforçada ou fundo ligeiramente diferenciado (`--color-surface-hover`).
- **Alinhamento:**
  - Textos / Nomes de impostos: Alinhados à esquerda (`left`).
  - Datas / Códigos NCM / Status: Centralizados (`center`).
  - Valores monetários / Alíquotas / Bases de cálculo: Alinhados à direita (`right`).

## 3. Indicadores e Cartões de Resumo (KPI Cards)

- Destaque o valor principal em tamanho grande (ex.: `1.5rem` a `2rem`) e posicione o rótulo descritivo imediatamente acima ou abaixo.
- Em comparações (ex.: Alíquota Efetiva vs. Alíquota Base), exiba a variação ou delta com cor semântica moderada.
