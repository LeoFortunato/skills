# Layout, Grid & Responsive Behavior

Pure-CSS page structure, grid, and responsive table guidelines (Flexbox and CSS Grid).

## Canonical Breakpoints and Checks

- **Form and card columns:** `<= 560px` -> 1 column; `561–850px` -> 2 columns; `> 850px` -> up to 3 columns when the task fits.
- **Required viewport checks:** `320px`, `560px`, `768px`, `1024px`, `1440px` — zero horizontal page overflow.
- **Container constraints:** Cap standard reading/form pages at `max-width: 1200px; margin: 0 auto; padding: 0 1rem;`. Dense analytical tables or simulators may use fluid containers up to `1440px` with container-scoped horizontal scroll (`overflow-x: auto`).

## Pure-CSS Patterns

```css
.grid-metrics {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: var(--space-4, 1rem);
}

.table-responsive {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
}
```

- Align currency, rates, and quantities to the right with `font-variant-numeric: tabular-nums;`.
