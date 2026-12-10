# Color

Sources: the Figma file **Basis Website Design System**, which is the source of truth wherever it and the older material differ (Lilia, December 2026), plus `archive/04-color.pdf` and `imagery/color-roles-and-gradients-sheet.jpg` for color roles. Machine-readable values live in [`tokens/`](../tokens). The full palette, with every scale step, neutrals, and status colors, is in [Website Design System](website-design-system.md#color).

These rules apply to everything: web, slides, documents, print, and email.

## Main colors

| Name | Figma name | Hex | Role |
|---|---|---|---|
| Basis Blue | Color/Primary/Blue | `#0158FF` | Text accent color, CTA, object accent color |
| Ultra Violet | Color/Primary/Purple | `#C700FF` | Visual highlight, object accent color |
| Crimson Red | Color/Primary/Red | `#E8341B` | Visual highlight, object accent color |

## Supporting colors

| Name | Figma name | Hex | Role |
|---|---|---|---|
| BlueBlack | Color/Secondary/BlueBlack | `#0A0D10` | Headlines, body text, nav, footer, dark UI |
| Marigold | Color/Secondary/Marigold | `#FFBF3D` | Supporting accent and the warning color |
| Light Blue | Color/Blue/50 | `#E6EEFF` | Object accent color (selective use), info background |
| Lightest grey | Color/Neutral/Lightest | `#EEEEEE` | Alternate background color, dividers, disabled fills |

BlueBlack replaces the older Black `#000514` and Dark Anchor `#292521`, and Lightest grey `#EEEEEE` replaces the older Grey `#F0F0F0`. The old values stay in `tokens/` as aliases that point to the new ones, so existing files keep working, but do not use the old hex codes in new work.

## Scales and tints

Each color family runs from 50 (lightest) to 900 (darkest) with the brand color at 500: Blue, Red, Purple, BlueBlack, and Marigold. The 100, 200, 300, and 400 steps are the familiar 20, 40, 60, and 80 percent tints.

| | 500 (100%) | 400 (80%) | 300 (60%) | 200 (40%) | 100 (20%) |
|---|---|---|---|---|---|
| Basis Blue | `#0158FF` | `#3479FF` | `#679BFF` | `#99BCFF` | `#CCDEFF` |
| Ultra Violet | `#C700FF` | `#D233FF` | `#DD66FF` | `#E999FF` | `#F4CCFF` |
| Crimson Red | `#E8341B` | `#ED5D49` | `#F18576` | `#F6AEA4` | `#FAD6D1` |

The 50 step and the 600 to 900 shades, plus the eight neutrals and the success, warning, error, and info colors, are listed in [Website Design System](website-design-system.md#color). All of them are approved.

## How to use the roles

- Basis Blue carries text accents, links, and calls to action.
- Ultra Violet and Crimson Red are highlights and decorative shapes. Do not use them for body text.
- BlueBlack is the text color for headlines and body, and the color for nav and footer elements. It is never a background (see [Design Direction](design-direction.md)).
- Light Blue is a selective accent surface, not a default background. Use Lightest grey `#EEEEEE` for an alternate page background.
- Status colors are for status: success, warning, error, and info messages. Each has a Subtle background, a Default icon or dot, and a Strong text color.

## Gradients

There are two gradients, both Figma paint styles. Use the exact stops and do not invent other pairings.

| Name | Figma style | Stops | CSS |
|---|---|---|---|
| Blue to Purple | Gradient/BluePurple | `#0158FF` to `#C700FF` | `linear-gradient(168.89deg, #0158FF 7.71%, #C700FF 99.26%)` |
| Red to Purple | Gradient/RedPurple | `#E8341B` to `#C700FF` | `linear-gradient(90deg, #E8341B, #C700FF)` |

- Gradients are shape fills. Do not use them as a text color.
- Blue to Purple runs at about 169 degrees (top-left to bottom-right, mostly vertical). Red to Purple runs left to right. Direction can be flipped or rotated to suit the layout.
- The older Red to Violet to Black gradient is retired because it is not in the Figma file.

## Buttons

Buttons follow the Figma `Form / Button` component. Full spec in [Website Components](website-components.md#button).

| | Primary | Secondary |
|---|---|---|
| Fill | Basis Blue `#0158FF` | White |
| Label | White, Inter Medium 16 px | Basis Blue, Inter Medium 16 px |
| Icon | Arrow after the label | Arrow after the label |

- Corners 8 px (radius/08), padding 8 px by 16 px, no shadow. Disabled is 40 percent opacity.
- There is no dark button. Use Primary for the main action and Secondary for the alternative.
- In slides and print, 8 px is 6pt.
