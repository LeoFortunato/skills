# Design Tokens & Naming

Three-layer token architecture for plain CSS interfaces without frameworks. Consult the active project's stylesheet or token specification first when present.

## 1. Token Layers

1. **Source tokens (brand primitives):** Literal values of the active brand palette.
   - `--brand-color-primary: <hex>;`
   - `--brand-color-secondary: <hex>;`
   - `--brand-color-accent: <hex>;`
2. **Semantic tokens (consumed by components):** Functional UI roles mapped per `:root[data-brand="<brand>"]`.
   - `--font-family-brand`: Active brand font stack with system fallback.
   - `--color-canvas`: Page background.
   - `--color-surface` / `--color-surface-inverse`: Card, panel, and table surfaces.
   - `--color-text-primary` / `--color-text-secondary`: Foreground and supporting text (or `--color-text-on-dark` / `--color-text-on-light` on mixed-polarity themes).
   - `--color-action-primary`, `--color-action-primary-text`, `--color-action-primary-border`: Primary CTA styling.
   - `--color-border`: Standard borders and dividers.
   - `--color-focus` (or `--color-focus-on-light` / `--color-focus-on-dark`): Accessible `:focus-visible` ring.
3. **Component tokens:** Create only for genuinely reusable component-specific rules (e.g., `--table-row-hover`, `--calculator-header-bg`).

## 2. Typography

Declare the brand font stack at root with local system fallbacks:
- **Sans-serif fallback stack:** `font-family: var(--font-family-brand, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif);`
- **Typical weights:** `400` (body), `500` (medium), `600–700` (headings and emphasis).
- **Modular type scale:** `12px` / `14px` / `16px` / `20px` / `32px` (or `0.75rem`–`2rem` proportional steps).

## 3. Spacing & Radii Scale

Use consistent 4px-step numeric tokens (`--space-1` = `4px` through `--space-16` = `64px`) rather than ambiguous t-shirt aliases when starting new stylesheets, and standardize border radii (`4px` / `8px` / `12px`).
