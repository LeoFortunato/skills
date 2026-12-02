# UX & Visual Audit Checklist

Use when critiquing, polishing, or running pre-ship checks on semantic HTML and plain CSS interfaces.

## 1. Visual Hierarchy & Layout

- Clear primary focal point, scannable heading hierarchy without skipped levels, and disciplined density.
- Content max-width (`1200px` reading/form cap, or `1440px`/full-width when justified by dense analytical tables or portals) with consistent spacing rhythm.
- Zero horizontal page overflow at `320`, `560`, `768`, `1024`, and `1440px`; wide tables scroll inside their own container with preserved headers.

## 2. Brand Isolation & Token Discipline

- Every rule consumes semantic/brand CSS variables scoped under `:root[data-brand="<brand>"]` (or explicit brand wrappers in multi-brand views).
- Zero hardcoded brand hex values in component styles; brand logos remain unaltered in color and aspect ratio.

## 3. Accessibility (WCAG 2.2 AA) & Interaction

- Contrast `>= 4.5:1` for normal text and `>= 3:1` for large text, borders, icons, and focus rings (verify mid-tone grays like `#646464` are never used for normal text on `#000000`, and bright accents are paired with dark text).
- Minimum `44px` height/target for buttons, inputs, and interactive controls; clear `:focus-visible` indicator and working skip link.
- States pair color with text, icon, or shape (never color alone).

## 4. Resilience, States & Copy

- Verify empty, loading, and inline error states (with actionable recovery text in the target language next to the failing field).
- Concise, natural target-locale labels (1–3 words for actions/headers) and `tabular-nums` on monetary/fiscal columns.
- Transitions `<= 200ms` and wrapped/disabled under `@media (prefers-reduced-motion: reduce)`.
