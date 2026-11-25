# Design Tokens e Nomenclatura

Diretrizes para declaração e uso de tokens em CSS puro com arquitetura em três camadas.

## 1. Níveis de Tokens

1. **Tokens de Origem (Globais):** Representam os valores literais da paleta da marca ativa.
   - `--brand-color-primary: <hex>;`
   - `--brand-color-secondary: <hex>;`
   - `--brand-color-accent: <hex>;`
2. **Tokens Semânticos (Alias):** Representam o papel funcional na interface. **São estes que os componentes devem consumir.**
   - `--color-canvas`: Cor de fundo da janela/página.
   - `--color-surface`: Superfície de contêineres e cards.
   - `--color-text-primary`: Texto de primeiro plano.
   - `--color-text-secondary`: Texto auxiliar ou de apoio.
   - `--color-action-primary`: Cor de fundo de botões e links de destaque.
   - `--color-action-primary-text`: Cor do texto dentro da ação primária.
   - `--color-border`: Cor padrão de bordas e divisores.
   - `--color-focus`: Cor do anel de foco acessível (`:focus-visible`).
3. **Tokens de Componente:** Criados apenas quando um componente tem lógica ou escopo muito específico (ex.: `--table-row-hover`, `--calculator-header-bg`).

## 2. Tipografia

Declare a família tipográfica da marca no escopo raiz com fallback de sistema:
- **Exemplo de pilha sans-serif:** `font-family: var(--font-sans, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif);`
- **Pesos usuais:** 400 (corpo), 500 (médio), 600–700 (títulos e destaques).
- **Escala de tamanhos:**
  - Pequeno / Auxiliar: `0.8125rem` (13px)
  - Corpo padrão: `0.9375rem` (15px) ou `1rem` (16px)
  - Subtítulos / H3: `1.125rem` (18px)
  - Títulos de seção / H2: `1.375rem` (22px)
  - Título principal / H1: `1.75rem` (28px) a `2rem` (32px)

## 3. Escala de Espaçamento Modular

Base de múltiplos de 4px / 8px para manter ritmo vertical consistente:
- `--space-xs`: `0.25rem` (4px)
- `--space-sm`: `0.5rem` (8px)
- `--space-md`: `1rem` (16px)
- `--space-lg`: `1.5rem` (24px)
- `--space-xl`: `2rem` (32px)
- `--space-2xl`: `3rem` (48px)
