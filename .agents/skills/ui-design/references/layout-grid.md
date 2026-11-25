# Layout, Grid e Responsividade

Orientações para estruturação de páginas, tabelas e grids responsivos usando CSS puro (Flexbox e CSS Grid).

## 1. Breakpoints Canônicos

Breakpoints recomendados para adaptação responsiva:

| Nome | Largura Mínima | Uso Típico |
|---|---|---|
| `sm` | `640px` | Telas compactas e tablets pequenos |
| `md` | `768px` | Tablets e telas intermediárias |
| `lg` | `1024px` | Notebooks e desktops compactos |
| `xl` | `1280px` | Monitores desktop padrão |

## 2. Estrutura de Contêineres

- Limite máximo recomendado para contêiner de leitura: `max-width: 1200px; margin: 0 auto; padding: 0 1rem;`.
- Para formulários densos e tabelas analíticas (como o simulador NCM), contêineres fluidos com largura máxima de `1440px` ou `100%` com rolagem horizontal controlada são preferíveis a quebras artificiais de linha.

## 3. Padrões de Alinhamento com CSS Puro

- **Grids de formulários e métricas:**
  ```css
  .grid-metrics {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 1rem;
  }
  ```
- **Tabelas com rolagem horizontal em telas menores:**
  ```css
  .table-responsive {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  ```
- **Alinhamento numérico em tabelas:** Valores monetários, alíquotas e quantidades devem ser sempre **alinhados à direita** (`text-align: right; font-variant-numeric: tabular-nums;`).
