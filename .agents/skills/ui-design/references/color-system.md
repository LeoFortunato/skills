# Color System & WCAG 2.2 AA Contrast

Guidelines for multi-brand color scoping, semantic state roles, and WCAG 2.2 AA contrast compliance. Consult the active project's design tokens or stylesheets as canonical authority when present.

## 1. Multi-Brand Scoping (`data-brand`)

Isolate themes or brands with root attributes (`:root[data-brand="<brand>"]`) mapped to semantic tokens:

### Light Theme Pattern (`:root[data-brand="brand-light"]`)
- **Primary / Action:** High-contrast accent for primary CTAs (pair bright accents like yellow with dark text and borders).
- **Secondary / Text:** Deep dark tone for body text on light surfaces and headings.
- **Secondary Text:** Readable neutral gray on white surfaces (`>= 4.5:1`; avoid low-contrast grays on light-gray canvases).
- **Canvas:** Very light neutral (e.g., `#F2F3F5`) for page background.
- **Surface:** `#FFFFFF` for cards, panels, and tables.

### Dark Theme Pattern (`:root[data-brand="brand-dark"]`)
- **Canvas:** `#000000` or deep dark neutral.
- **Dark Surface:** `#111111` or `#222222` for cards and dividers (or explicit inverse `#FFFFFF` cards).
- **Primary Text:** `#FFFFFF` for readable foreground text on dark surfaces.
- **Mid Neutral:** `#646464` for borders and details on light surfaces.
- **Light Neutral:** `#CCCCCC` or `#999999` for secondary text on dark backgrounds.

## 2. Semantic State Colors (Brand-Neutral)

Keep state colors independent of brand identity and always pair color with text, icon, or shape:

| State | Text / Border | Surface | Typical use |
| --- | --- | --- | --- |
| Success | `#1B7F45` | `#E8F5ED` | Validated calculation, confirmed record |
| Warning | `#9E6500` | `#FEF6E7` | Estimated rate, pending confirmation |
| Error | `#C5221F` | `#FCE8E6` | Invalid input, validation mismatch |
| Info | `#1A73E8` | `#E8F0FE` | Fill guidance, regulatory note |

## 3. Contrast Guardrails (WCAG 2.2 AA)

- **Normal text (`< 18pt` regular):** `>= 4.5:1` against its background. Do not round failing ratios up.
- **Large text (`>= 18pt` or `>= 14pt` bold) and UI/focus indicators:** `>= 3:1` against adjacent surfaces.
- **Bright accents on white:** Saturated yellows/bright accents fail text contrast on `#FFFFFF` (e.g., `#FFB817` on `#FFFFFF` is 1.73:1)—never use them for text; use them as fills with dark foreground text and borders.
- **Mid-tone grays on dark surfaces:** `#646464` passes on `#FFFFFF` (5.92:1) but fails normal text on `#000000` (3.55:1); use `#FFFFFF` or light grays for readable text on dark backgrounds.
- **Never use color alone:** Always combine state color with a descriptive label, icon, or symbol.
