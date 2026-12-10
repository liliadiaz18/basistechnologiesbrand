# Figma exports

Exports from the Figma file **Basis Website Design System**, page **Styles & Components** ([open in Figma](https://www.figma.com/design/5XPddVzqFYLvzwF4MfwTfR/Basis-Website-Design-System?node-id=9-4756)). Exported read-only on 2026-12-10. Nothing in the Figma file was changed.

The written rules are in [`guidelines/website-design-system.md`](../guidelines/website-design-system.md) and [`guidelines/website-components.md`](../guidelines/website-components.md). The tokens are in [`tokens/website.json`](../tokens/website.json) and [`tokens/website.css`](../tokens/website.css).

## `components/`

One SVG per component set, showing every variant as laid out in Figma. Text is converted to outlines, so the files look the same without Inter installed.

| File | Figma component set | Variants |
|---|---|---|
| `text-input.svg` | Form / Text input | Default, Hover, Focus, Filled, Error, Disabled |
| `password-input.svg` | Form / Password input | Same six states |
| `search-input.svg` | Form / Search input | Same six states |
| `textarea.svg` | Form / Textarea | Same six states |
| `select.svg` | Form / Select | Default, Hover, Focus, Expanded, Error, Disabled |
| `checkbox.svg` | Form / Checkbox | Unchecked, Checked, Indeterminate × Default, Hover, Focus, Disabled |
| `radio.svg` | Form / Radio | Unselected, Selected × Default, Hover, Focus, Disabled |
| `toggle.svg` | Form / Toggle | Off, On × Default, Hover, Focus, Disabled |
| `button.svg` | Form / Button | Primary, Secondary × Default, Hover, Disabled |
| `link.svg` | Form / Link | Default, Hover, Disabled |

These are reference pictures, not production assets. Build components in code from the specs and tokens.

## `reference-sheets/`

PNG screenshots of the reference sheets on the Styles & Components page.

| File | Sheet |
|---|---|
| `color.png` | Color reference (76 variables, paint styles) |
| `typography.png` | Typography reference (43 text styles) |
| `spacing.png` | Spacing reference (27 variables) |
| `corner-radii.png` | Corner radii and nesting guidance |
| `layout-grid.png` | 12 Column Desktop and 4 Column Mobile grids |
| `effects.png` | Drop shadows (8 effect styles) |
| `glass-effects.png` | Glass effects |
| `form-elements.png` | Form elements control reference |

## Updating

Figma is the source of truth. When the file changes, re-export the changed sheet or component set, update the guideline and token files to match, and add a line to the [CHANGELOG](../CHANGELOG.md).
