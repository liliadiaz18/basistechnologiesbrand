# Figma Design System and Components (reference)

Copied from `guidelines/website-design-system.md` and `guidelines/website-components.md` in the brand repo, which come from the Figma file "Basis Website Design System". Keep this file in sync with those two. The CSS variables are in this skill's `assets/tokens/website.css`. The brand repo's `figma/` folder has SVGs of every component and screenshots of each reference sheet.

Figma is the source of truth for the whole brand. Where it differs from the older guidelines, Figma wins (Lilia, December 2026). The px values are built for screens; for slides and print, convert at 0.75 pt per px.

# Part 1: Website Design System

Source: the Figma file **Basis Website Design System**, page **Styles & Components** ([open in Figma](https://www.figma.com/design/5XPddVzqFYLvzwF4MfwTfR/Basis-Website-Design-System?node-id=9-4756)). Read on 2026-12-10. Figma is the source of truth. This file and `tokens/website.json` are copies of it, so when the Figma file changes, update them to match.

Machine-readable values: `tokens/website.json` and `tokens/website.css`. Component specs: Website Components. Screenshots of each Figma reference sheet: `figma/reference-sheets/`.

## Where these rules apply

These values were built for the website and digital product UI, and they are also the brand's source of truth. Where this file and the older guideline PDFs differ, this file wins for all materials (Lilia, December 2026). Color, Typography, and Design Direction have been updated to match. For slides and print, convert px to pt at 96 px per inch (multiply by 0.75).

## Color

76 color variables in one collection, plus paint styles for the gradients. Full list in `tokens/website.json`. Screenshot: `color.png`.

### Primary and secondary

| Figma name | Hex | Brand name |
|---|---|---|
| Color/Primary/Blue | `#0158FF` | Basis Blue |
| Color/Primary/Red | `#E8341B` | Crimson Red |
| Color/Primary/Purple | `#C700FF` | Ultra Violet |
| Color/Secondary/BlueBlack | `#0A0D10` | Text and dark UI color on the website |
| Color/Secondary/White | `#FFFFFF` | |
| Color/Secondary/Marigold | `#FFBF3D` | Warning color and supporting accent |

### Color scales (50 to 900)

Each family runs from 50 (lightest) to 900 (darkest), with the brand color at 500. The 100 to 400 steps match the brand tints (20, 40, 60, 80 percent).

| Step | Blue | Red | Purple | BlueBlack | Marigold |
|---|---|---|---|---|---|
| 50 | `#E6EEFF` | `#FDEBE8` | `#F9E5FF` | `#E7E7E7` | `#FFF9EC` |
| 100 | `#CCDEFF` | `#FAD6D1` | `#F4CCFF` | `#CECFCF` | `#FFF2D8` |
| 200 | `#99BCFF` | `#F6AEA4` | `#E999FF` | `#9D9E9F` | `#FFE5B1` |
| 300 | `#679BFF` | `#F18576` | `#DD66FF` | `#6C6E70` | `#FFD98B` |
| 400 | `#3479FF` | `#ED5D49` | `#D233FF` | `#3B3D40` | `#FFCC64` |
| **500** | `#0158FF` | `#E8341B` | `#C700FF` | `#0A0D10` | `#FFBF3D` |
| 600 | `#0146CC` | `#BA2A16` | `#9F00CC` | `#080A0D` | `#CC9931` |
| 700 | `#013599` | `#8B1F10` | `#770099` | `#06080A` | `#997325` |
| 800 | `#002366` | `#5D150B` | `#500066` | `#040506` | `#664C18` |
| 900 | `#001233` | `#2E0A05` | `#280033` | `#020303` | `#33260C` |

Blue/50 `#E6EEFF` is the brand's Light Blue.

### Neutrals

White `#FFFFFF` · Lightest `#EEEEEE` · Lighter `#CCCCCC` · Light `#AAAAAA` · Medium `#666666` · Dark `#444444` · Darker `#222222` · Darkest `#000000`

In the components, Light `#AAAAAA` is the default border, Medium `#666666` is helper and placeholder text, and Lightest `#EEEEEE` is the disabled fill and divider.

### Status colors

| Status | Use | Subtle | Default | Strong |
|---|---|---|---|---|
| Success | Confirmations, completed states | `#E8F7EF` | `#12A150` | `#0B6B36` |
| Warning | Needs attention, not blocking | `#FFF9EC` | `#FFBF3D` | `#664C18` |
| Error | Failures, destructive actions | `#FDEBE8` | `#E8341B` | `#8B1F10` |
| Info | Neutral guidance, tips | `#E6EEFF` | `#0158FF` | `#013599` |

Subtle is the background of a status message, Default is its dot or icon, and Strong is its text.

### Gradients

| Figma style | Stops | CSS |
|---|---|---|
| Gradient/BluePurple | `#0158FF` to `#C700FF` | `linear-gradient(168.89deg, #0158FF 7.71%, #C700FF 99.26%)` |
| Gradient/RedPurple | `#E8341B` to `#C700FF` | `linear-gradient(90deg, #E8341B, #C700FF)` |

These are the same pairings as the brand's gradients. The Figma file gives Blue to Purple a near-vertical angle (about 169 degrees) with stops at 8 and 99 percent.

## Typography

43 text styles, all Inter except H1, which is **Inter Tight**. Screenshot: `typography.png`.

### Headings

| Style | Font | Size | Weight | Line height |
|---|---|---|---|---|
| Text/Heading/Display | Inter | 96 px | Semi Bold 600 | 100% |
| Text/Heading/H1 | Inter Tight | 64 px | SemiBold 600 | 120% |
| Text/Heading/H2 | Inter | 48 px | Semi Bold 600 | 120% |
| Text/Heading/H3 | Inter | 40 px | Semi Bold 600 | 120% |
| Text/Heading/H4 | Inter | 32 px | Medium 500 | 130% |
| Text/Heading/H5 | Inter | 24 px | Medium 500 | 140% |
| Text/Heading/H6 | Inter | 20 px | Medium 500 | 140% |
| Text/Heading/Tagline | Inter | 16 px | Semi Bold 600 | 150%, 10% letter spacing, uppercase |

Headings are sentence case. The tagline is the only uppercase style.

### Body

| Style group | Size | Line height |
|---|---|---|
| Text/XL | 20 px | 150% |
| Text/L | 18 px | 150% |
| Text/M | 16 px | 150% |
| Text/S | 14 px | 150% |
| Text/XS | 12 px | 150% |

Each size comes in seven treatments: Light 300, Regular 400, Medium 500, Semi Bold 600, Bold 700, Extra Bold 800, and Link (Regular 400, underlined). Letter spacing is 0 throughout.

All six Inter weights and Inter Tight are in the repo's `fonts/` folder and this skill's `assets/fonts/`.

## Spacing

27 spacing variables on an 8 px rhythm: `0`, `4`, then every 8 from `8` to `200` (`spacing/8`, `spacing/16` ... `spacing/200`). Use them for padding, gaps, and margins. `4` is the only step under 8. Screenshot: `spacing.png`.

## Corner radius

Four radii, applied to all four corners. Screenshot: `corner-radii.png`.

| Token | Value | Used on |
|---|---|---|
| radius/04 | 4 px | Checkboxes, menu options, innermost elements |
| radius/08 | 8 px | Buttons, inputs, selects, swatches |
| radius/16 | 16 px | Nested containers |
| radius/24 | 24 px | Outer containers, cards, sheets |

**Nesting rule:** when containers sit inside each other, the radius steps down one size per level: 24, then 16, then 08, then 04. This keeps the hierarchy clear while every shape stays rounded.

## Layout grid

Screenshot: `layout-grid.png`.

| Grid | Columns | Gutter | Side margins | Alignment |
|---|---|---|---|---|
| 12 Column Desktop | 12 | 32 px | 64 px each | Stretch |
| 4 Column Mobile | 4 | 20 px | 20 px each | Stretch |

Margins and gutters are fixed. Columns stretch to fill the frame:

- Desktop column width = (frame width − 2 × 64 − 11 × 32) ÷ 12. At 1552 px that is 89⅓ px.
- Mobile column width = (frame width − 2 × 20 − 3 × 20) ÷ 4. At 390 px that is 72.5 px.

In Figma the guides are `#FF0000` at 10 percent.

## Shadows

Eight effect styles. Screenshot: `effects.png`.

| Figma style | CSS |
|---|---|
| Shadow/xxsmall | `0 1px 2px 0 rgba(0,0,0,.05)` |
| Shadow/xsmall | `0 1px 2px 0 rgba(0,0,0,.06), 0 1px 3px 0 rgba(0,0,0,.10)` |
| Shadow/small | `0 2px 4px -2px rgba(0,0,0,.06), 0 4px 8px -2px rgba(0,0,0,.10)` |
| Shadow/medium | `0 4px 6px -2px rgba(0,0,0,.03), 0 12px 16px -4px rgba(0,0,0,.08)` |
| Shadow/large | `0 8px 8px -4px rgba(0,0,0,.03), 0 20px 24px -4px rgba(0,0,0,.08)` |
| Shadow/lxlarge | `0 24px 48px -12px rgba(0,0,0,.18)` |
| Shadow/lxxlarge | `0 32px 64px -12px rgba(0,0,0,.14)` |
| Shadow/Fan Cards Drop Shadow | `0 8px 32px -2px rgba(0,18,51,.20)` |

The reference sheet labels the two largest xlarge and xxlarge. Fan Cards is a dark-blue shadow (Blue/900 at 20 percent) for the fanned card stack. Its second, blue layer is switched off in Figma, so it is left out here. Use the neutral shadows everywhere else.

## Glass effects

Three Figma glass treatments, all with Refraction 80, Depth 20, Dispersion 50, Frost 0, Splay 0. Screenshot: `glass-effects.png`.

| Effect | Fill |
|---|---|
| A | `#FFFFFF` at 0 percent |
| B | `#FFFFFF` at 6 percent |
| C | `#9F9F9F` at 6 percent |

These are Figma glass effect settings. CSS has no exact match. A close web stand-in is a translucent fill with `backdrop-filter: blur()`, but say it is an approximation.

## What changed from the older guidelines

Figma wins wherever it differs from the 2026 guideline PDFs. These are the changes that follow:

| Topic | Now (Figma) | Before |
|---|---|---|
| Corner radius | 4, 8, 16, 24 px scale with nesting (3, 6, 12, 18pt) | 10pt on every box |
| Dark text and dark UI | BlueBlack `#0A0D10` | Black `#000514` for headlines, Dark Anchor `#292521` for body, nav, footer |
| Alternate background | Lightest grey `#EEEEEE` | Grey `#F0F0F0` |
| Palette | Full 50 to 900 scales, Marigold, neutrals, status colors | Three main colors, four supporting colors, 80 to 20 percent tints |
| Buttons | Basis Blue Primary or white Secondary, 8 px corners, Inter Medium, no shadow | Blue or dark, 10pt corners, soft shadow, Inter Regular |
| Headline font | Inter Tight for H1, Inter for the rest | Inter Semibold |
| Gradients | Blue to Purple and Red to Purple | Those two plus Red to Violet to Black |
| Editable files (PowerPoint, Word) | Inter and Inter Tight, on this type scale converted at 0.75 pt per px | Franklin Gothic |

For slides, see the `basis-deck` skill.

---

# Part 2: Website Components

Source: the **Form elements** reference sheet and the **Form elements — Master components** frame on the Styles & Components page of the Figma file **Basis Website Design System** ([open in Figma](https://www.figma.com/design/5XPddVzqFYLvzwF4MfwTfR/Basis-Website-Design-System?node-id=9-4756)). Read on 2026-12-10. Figma is the source of truth.

Token names below (`Blue`, `BlueBlack`, `Neutral/Light`, `radius/08`, `spacing/16`) are defined in Website Design System and `tokens/website.css`. Every component has an SVG of all its variants in `figma/components/`, and the full sheet is in `form-elements.png`.

## Shared field anatomy

Text input, password, search, textarea, and select all share this structure, top to bottom with an 8 px gap:

1. **Label.** Text/M/Medium (Inter Medium 16 px), BlueBlack `#0A0D10`. Mark required fields with ` *` after the label, and add a "* Required field" note to the form.
2. **Field.** White fill, 1 px Neutral/Light `#AAAAAA` border, radius/08 (8 px), 48 px tall, 16 px side padding, 8 px gap between the value and any icon.
3. **Helper text.** Text/S/Regular (Inter Regular 14 px), Neutral/Medium `#666666`.

Value text is Text/M/Regular (16 px) in BlueBlack. Placeholder text is the same size in Neutral/Medium `#666666`. Icons are 20 px.

### Field states

| State | Border | Fill | Text | Helper |
|---|---|---|---|---|
| Default | 1 px Neutral/Light `#AAAAAA` | White | Placeholder in `#666666` | `#666666` |
| Hover | 1 px BlueBlack `#0A0D10` | White | Placeholder in `#666666` | `#666666` |
| Focus | **2 px** Basis Blue `#0158FF` | White | Value in BlueBlack, 1 px Basis Blue caret | `#666666` |
| Filled | 1 px Neutral/Light `#AAAAAA` | White | Value in BlueBlack | `#666666` |
| Error | 1 px Red `#E8341B` | White | Value in BlueBlack, `circle-alert` icon at the right | Error message in Red `#E8341B` |
| Disabled | 1 px Neutral/Light `#AAAAAA` | Neutral/Lightest `#EEEEEE` | Label and value in `#666666` | `#666666` |

Error messages say what to do: "Enter a valid email address." Disabled helper text says how to get the value changed: "Contact your administrator to update."

## Text input

`Form / Text input` · States: Default, Hover, Focus, Filled, Error, Disabled · `text-input.svg`

The shared field with no icon.

## Password input

`Form / Password input` · Same six states · `password-input.svg`

The shared field with an `eye-off` icon at the right to show or hide the value. Helper text gives the rule, for example "Use at least 12 characters."

## Search input

`Form / Search input` · Same six states · `search-input.svg`

The shared field with a `search` icon at the right. Placeholder says what can be found, for example "Find a team member."

## Textarea

`Form / Textarea` · Same six states · `textarea.svg`

- The shared field at 192 px tall, with 16 px padding on all sides. Text wraps from the top left.
- A 16 px `grip` resize handle sits in the bottom right corner.
- Below the field, helper text on the left and a character counter on the right, both Text/S/Regular in `#666666`, for example "Optional · up to 500 characters" and "64 / 500".

## Select

`Form / Select` · States: Default, Hover, Focus, Expanded, Error, Disabled · `select.svg`

- The shared field with a chevron at the right. The chevron points up when the menu is open.
- **Expanded:** the field takes the focus style (2 px Basis Blue border). The option list opens below it.
- **Option list:** white, 1 px Neutral/Light `#AAAAAA` border, radius/08, 8 px padding.
- **Option:** 40 px tall, 8 px side padding, radius/04 (4 px), Text/M/Regular in BlueBlack.
- **Selected option:** Blue/50 `#E6EEFF` fill, Text/M/Medium in Basis Blue, and a `check` icon at the right.

## Checkbox

`Form / Checkbox` · Selection: Unchecked, Checked, Indeterminate · State: Default, Hover, Focus, Disabled · Label can be hidden · `checkbox.svg`

- Row 40 px tall: a 24 px control, a 16 px gap, then the label in Text/M/Regular BlueBlack.
- Box: 20 px, radius/04, 1.5 px border. Unchecked is white with a Neutral/Light `#AAAAAA` border. Hover darkens the border to BlueBlack.
- Checked and Indeterminate: Basis Blue fill with a white check or dash. Hover adds a BlueBlack border.
- Focus: a 3 px Blue/100 `#CCDEFF` ring, 32 px with radius/08, around the control.
- Disabled: the control at 40 percent opacity and the label in `#666666`.
- Use checkboxes to choose several options. A parent "All" option shows Indeterminate when only some children are checked.

## Radio

`Form / Radio` · Selection: Unselected, Selected · State: Default, Hover, Focus, Disabled · Label can be hidden · `radio.svg`

- Same 40 px row and 24 px control as the checkbox.
- Unselected: white circle with a Neutral/Light `#AAAAAA` border. Selected: Basis Blue ring with a Basis Blue center dot.
- Hover: the outer ring turns BlueBlack.
- Focus: the same 3 px Blue/100 `#CCDEFF` rounded-square ring as the checkbox. Disabled: the control at 40 percent opacity and the label in `#666666`.
- Use radios to choose exactly one option.

## Toggle

`Form / Toggle` · Selection: Off, On · State: Default, Hover, Focus, Disabled · Label can be hidden · `toggle.svg`

- Same 40 px row. The track is 40 × 24 px with a white knob.
- Off: Neutral/Light `#AAAAAA` track, knob on the left. On: Basis Blue track, knob on the right.
- Focus: a Blue/100 `#CCDEFF` ring around the track. Disabled: the control at 40 percent opacity and the label in `#666666`.
- Use a toggle for a setting that takes effect immediately, such as notifications.

## Button

`Form / Button` · Appearance: Primary, Secondary · State: Default, Hover, Disabled · Editable label · `button.svg`

| | Primary | Secondary |
|---|---|---|
| Fill | Basis Blue `#0158FF` | White |
| Label | White, Text/M/Medium (Inter Medium 16 px) | Basis Blue, Text/M/Medium |
| Icon | 22 px arrow after the label | 22 px arrow after the label |
| Hover | The diagonal arrow ↗ turns into a right arrow → in a small white rounded square | Looks the same as Default in the Figma master |
| Disabled | 40 percent opacity | 40 percent opacity |

- Padding 8 px top and bottom, 16 px left and right. 4 px gap between label and icon. Corners radius/08 (8 px). No shadow.
- Labels are short actions, for example "Request a Demo".
- The Secondary hover state has no visible change in Figma yet. Ask Lilia (Brand Design) before inventing one.
- The arrow icons are two stacked 22 px frames in Figma so the hover can slide one in. In code, swap or slide the icon on hover.

## Link

`Form / Link` · State: Default, Hover, Disabled · Editable label · `link.svg`

- Text/M/Regular (Inter Regular 16 px) in BlueBlack `#0A0D10`, followed by a 20 px arrow.
- A 1 px BlueBlack line runs under the full width of the link. 8 px padding top and bottom, 4 px gap.
- Hover: the diagonal arrow ↗ becomes a right arrow →.
- Disabled: 40 percent opacity.
- Example label: "Let's Talk".

## Not yet in the file

The Figma file also has a **Missing Components** page. This repo only documents the components on Styles & Components. Ask Lilia (Brand Design) before building a component that is not listed here, such as navigation, cards, or modals.
