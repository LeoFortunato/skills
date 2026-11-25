---
name: ui-design
description: "Design, update, or review semantic HTML and plain CSS interfaces, including multi-brand themes, layouts, forms, data visualizations, responsive behavior, and WCAG AA accessibility. Use when lightweight framework-free UI and design-token standards apply."
---

# UI Design

Interface design standards for semantic HTML and plain CSS applications. Enforces visual consistency, WCAG AA accessibility, multi-brand theming, and technical simplicity without heavy frameworks.

## Core Directives

1. **Technical Simplicity:** Semantic HTML + plain CSS only. No frameworks, bundlers, or heavy external dependencies. Do not use JavaScript unless explicitly requested by the user.
2. **Strict Brand Scoping via Semantic Tokens:** When a project serves multiple brands or themes, inspect the repository's design-token documentation or stylesheet first, and declare the active brand on the root selector (e.g., `:root[data-brand="brand-light"]` or `:root[data-brand="brand-dark"]`). Never hardcode raw hex values inside component CSS rules.
3. **Accessibility & Contrast (WCAG 2.1 AA):** Enforce a minimum contrast ratio of **4.5:1** for normal text and **3:1** for large text and UI controls. Always verify mid-tone grays on dark surfaces (e.g., `#646464` passes on `#FFFFFF` at 5.92:1, but fails on `#000000` at 3.55:1—use light foreground text on dark surfaces).
4. **Target-Locale Copy:** Keep all user-facing labels, buttons, tooltips, table headers, and error messages in the target language required by the project (commonly natural Brazilian Portuguese for local business tools).

## Modular Reference Guides (`references/`)

Consult the relevant reference on demand:

- [`references/color-system.md`](references/color-system.md) — Multi-brand color roles, semantic state palettes, and WCAG 2.1 AA contrast ratios.
- [`references/design-tokens.md`](references/design-tokens.md) — Token layers (global, semantic, component), naming taxonomy, typography, and spacing scale.
- [`references/layout-grid.md`](references/layout-grid.md) — Responsive breakpoints (640px, 768px, 1024px, 1280px), grid, flexbox, and container constraints.
- [`references/form-design.md`](references/form-design.md) — Accessible form inputs, tax/currency fields, inline validation, and error placement.
- [`references/data-visualization.md`](references/data-visualization.md) — Analytical tables, KPI cards, tabular numbers, data-ink ratio, and pure CSS indicators.

## Workflow

1. **Confirm brand/theme:** Inspect the project's existing stylesheets or ask which brand theme (`data-brand`) applies.
2. **Apply semantic tokens:** Consume `--color-canvas`, `--color-surface`, `--color-text-primary`, and `--color-action-primary` in components.
3. **Load reference on demand:** Read only the relevant file in `references/` for the specific task.
4. **Build in pure CSS:** Single stylesheet or scoped `<style>`, with native responsive behavior.
