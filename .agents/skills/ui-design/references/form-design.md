# Form Design & Inputs

Patterns for operational forms, parameter inputs, and accessible inline validation.

## Structure and Accessibility

- Group fields into logical sections with clear headings and visible `<label for="...">` above each control; never rely on `placeholder` as a label.
- Match field width to expected data (short for NCM/CEP, wide for corporate names).
- Enforce `min-height: 44px` on interactive controls and keep visible focus rings (`:focus-visible`).

## Common Brazilian Operational Fields

| Data type | Input pattern | Note |
| --- | --- | --- |
| NCM (8 digits) | `<input type="text" maxlength="10" placeholder="0000.00.00">` | Accept masked or raw digits |
| Currency (`R$`/`US$`) | `<input type="number" step="0.01" min="0">` | Show currency unit in label/prefix |
| Tax rate (`%`) | `<input type="number" step="0.01" min="0" max="100">` | Show `%` suffix |
| Few choices (`<= 4`) | `<div role="radiogroup">` + radio inputs | Keep all options visible |
| Many choices (`> 4`) | Native `<select>` | Accessible across devices |

## Inline Validation

- Validate on `blur` or submit; place target-locale error text directly below the field using error semantic color + descriptive text.
- Bind labels with `for`/`id`, and set `aria-invalid="true"` plus `aria-describedby="<error-id>"` on invalid controls.
