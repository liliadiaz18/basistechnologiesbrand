# Color

Source: `archive/04-color.pdf` and `imagery/color-roles-and-gradients-sheet.jpg`. Machine-readable values live in [`tokens/`](../tokens).

## Main colors

| Name | Hex | Role |
|---|---|---|
| Basis Blue | `#0158FF` | Text accent color, CTA, object accent color |
| Ultra Violet | `#C700FF` | Visual highlight, object accent color |
| Crimson Red | `#E8341B` | Visual highlight, object accent color |

## Supporting colors

| Name | Hex | Role |
|---|---|---|
| Light Blue | `#E6EEFF` | Object accent color (selective use) |
| Grey | `#F0F0F0` | Alternate background color |
| Dark Anchor | `#292521` | Nav, footer anchor, CTA button |
| Black | `#000514` | Labeled "Blacker-Black" on the color sheet |

## Tints

Each main color may be used at 100, 80, 60, 40, and 20 percent. A tint is the color mixed with white at that percentage.

| | 100% | 80% | 60% | 40% | 20% |
|---|---|---|---|---|---|
| Basis Blue | `#0158FF` | `#3479FF` | `#679BFF` | `#99BCFF` | `#CCDEFF` |
| Ultra Violet | `#C700FF` | `#D233FF` | `#DD66FF` | `#E999FF` | `#F4CCFF` |
| Crimson Red | `#E8341B` | `#ED5D49` | `#F18576` | `#F6AEA4` | `#FAD6D1` |

The tint hex values are calculated, not printed on the color sheet.

## How to use the roles

- Basis Blue carries text accents, links, and calls to action.
- Ultra Violet and Crimson Red are highlights and decorative shapes. Do not use them for body text.
- Light Blue is a selective accent surface, not a default background. Use Grey for an alternate page background.
- Dark Anchor anchors navigation and footers.
- Backgrounds are light: white, or Grey as the alternate. Black and Dark Anchor are never backgrounds. See [Design Direction](design-direction.md).

## Gradients

There are three gradients. All are labeled "Shape Fill" on the color sheet. Use the exact stops below and do not invent other pairings.

| Name | Stops | CSS |
|---|---|---|
| Blue to Violet | `#0158FF` to `#C700FF` | `linear-gradient(90deg, #0158FF, #C700FF)` |
| Red to Violet | `#E8341B` to `#C700FF` | `linear-gradient(90deg, #E8341B, #C700FF)` |
| Red to Violet to Black | `#E8341B`, `#C700FF`, `#000514` | `linear-gradient(90deg, #E8341B, #C700FF, #000514)` |

- Gradients are shape fills. Do not use them as a text color.
- The Logo Usage page shows the Red to Violet gradient running the other way, so direction can change to suit the layout.
- The sheet gives no angles or stop positions beyond a horizontal run. Equal spacing is assumed.

## Buttons

The color sheet shows two "Contact Us" buttons: a dark button with white text and a Basis Blue button with white text. Both have 10pt rounded corners (see [Design Direction](design-direction.md)), a soft shadow, and sentence-case Inter Regular text. Size and shadow are not specified.

The website has its own button spec and extended palette from Figma. See [Website Design System](website-design-system.md) and [Website Components](website-components.md#button).

Open question: the sheet names Dark Anchor `#292521` for CTA buttons, but the dark button in the mock is closer to `#0A0E11`. Use `#292521` until this is confirmed.
