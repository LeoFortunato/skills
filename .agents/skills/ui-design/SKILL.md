---
name: ui-design
description: "Design, update, or audit semantic HTML and plain CSS interfaces, including multi-brand themes, responsive grids, forms, analytical tables, data visualizations, WCAG 2.2 AA accessibility, and UX/visual quality checks. Use when lightweight framework-free UI and design-token standards apply."
---

# UI Design

Interface design standards and UX/visual quality checks for semantic HTML and plain CSS applications. Enforces visual consistency, WCAG 2.2 AA accessibility, multi-brand theming, and technical simplicity without heavy frameworks.

## Core Directives

1. **Technical Simplicity:** Semantic HTML + plain CSS (single stylesheet or scoped `<style>`). No frameworks, bundlers, or heavy external dependencies. Do not use JavaScript unless explicitly requested by the user.
2. **Strict Brand Scoping via Semantic Tokens:** When a project serves multiple brands or themes, inspect the repository's design-token documentation or stylesheet first, and declare the active brand on the root selector (e.g., `:root[data-brand="brand-light"]` or `:root[data-brand="brand-dark"]`). Never mix brand palettes or hardcode raw hex values inside component CSS rules.
3. **Accessibility & Contrast (WCAG 2.2 AA):** Enforce a minimum contrast ratio of **4.5:1** for normal text and **3:1** for large text, UI controls, and focus indicators (`:focus-visible`). Enforce a `44px` minimum touch target, provide a skip link, and never rely on color alone for state. Always verify mid-tone grays on dark surfaces (e.g., `#646464` passes on `#FFFFFF` at 5.92:1, but fails on `#000000` at 3.55:1—use light foreground text on dark surfaces).
4. **Target-Locale Copy:** Keep all user-facing labels, buttons, tooltips, table headers, and error messages in the target language required by the project (commonly natural Brazilian Portuguese for local business tools).

## Modular Reference Guides (`references/`)

Load only the reference relevant to the active task:

- [`references/color-system.md`](references/color-system.md) — Multi-brand color roles, semantic state palettes, and WCAG 2.2 AA contrast guardrails.
- [`references/design-tokens.md`](references/design-tokens.md) — Token layers (source, semantic, component), naming taxonomy, typography, and spacing scale.
- [`references/layout-grid.md`](references/layout-grid.md) — Canonical viewport checks (`320`–`1440px`), column breakpoints (`560`/`850px`), and pure-CSS grid/table scroll patterns.
- [`references/form-design.md`](references/form-design.md) — Accessible form inputs, BR tax/currency fields, `44px` targets, and inline validation on `blur`.
- [`references/data-visualization.md`](references/data-visualization.md) — Analytical tables, tabular numerals, KPI cards, data-ink ratio, and pure-CSS bars.
- [`references/ux-audit-checklist.md`](references/ux-audit-checklist.md) — Visual/UX critique, pre-ship polish, responsive/a11y audit, and state completeness checklist.

## Workflow

1. **Confirm brand/theme:** Inspect the project's existing stylesheets or ask which brand theme (`data-brand`) applies.
2. **Apply semantic tokens:** Consume `--color-canvas`, `--color-surface`, `--color-text-primary`, `--color-action-primary`, and focus tokens in components.
3. **Load reference on demand:** Read only the relevant file in `references/` for the specific task.
4. **Build and verify in pure CSS:** Single stylesheet or scoped `<style>`, checking responsive layout and `references/ux-audit-checklist.md` before handoff.
