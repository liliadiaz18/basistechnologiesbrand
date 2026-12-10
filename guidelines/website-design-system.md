# Website Design System

Source: the Figma file **Basis Website Design System**, page **Styles & Components** ([open in Figma](https://www.figma.com/design/5XPddVzqFYLvzwF4MfwTfR/Basis-Website-Design-System?node-id=9-4756)). Read on 2026-12-10. Figma is the source of truth. This file and [`tokens/website.json`](../tokens/website.json) are copies of it, so when the Figma file changes, update them to match.

Machine-readable values: [`tokens/website.json`](../tokens/website.json) and [`tokens/website.css`](../tokens/website.css). Component specs: [Website Components](website-components.md). Screenshots of each Figma reference sheet: [`figma/reference-sheets/`](../figma/reference-sheets).

## Where these rules apply

These are the rules for the **website and digital product UI**: web pages, landing pages, forms, and HTML or React builds. Slides, documents, print, and event graphics keep following [Color](color.md), [Typography](typography.md), and [Design Direction](design-direction.md). The main colors, the gradients, Inter, and light mode are the same in both. Where the two differ, see [How this fits the rest of the brand](#how-this-fits-the-rest-of-the-brand).

## Color

76 color variables in one collection, plus paint styles for the gradients. Full list in [`tokens/website.json`](../tokens/website.json). Screenshot: [`color.png`](../figma/reference-sheets/color.png).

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

These are the same pairings as the brand's [gradients](color.md#gradients). The Figma file gives Blue to Purple a near-vertical angle (about 169 degrees) with stops at 8 and 99 percent.

## Typography

43 text styles, all Inter except H1, which is **Inter Tight**. Screenshot: [`typography.png`](../figma/reference-sheets/typography.png).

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

The repo only ships Inter Regular and SemiBold. The other weights and Inter Tight are free on Google Fonts.

## Spacing

27 spacing variables on an 8 px rhythm: `0`, `4`, then every 8 from `8` to `200` (`spacing/8`, `spacing/16` ... `spacing/200`). Use them for padding, gaps, and margins. `4` is the only step under 8. Screenshot: [`spacing.png`](../figma/reference-sheets/spacing.png).

## Corner radius

Four radii, applied to all four corners. Screenshot: [`corner-radii.png`](../figma/reference-sheets/corner-radii.png).

| Token | Value | Used on |
|---|---|---|
| radius/04 | 4 px | Checkboxes, menu options, innermost elements |
| radius/08 | 8 px | Buttons, inputs, selects, swatches |
| radius/16 | 16 px | Nested containers |
| radius/24 | 24 px | Outer containers, cards, sheets |

**Nesting rule:** when containers sit inside each other, the radius steps down one size per level: 24, then 16, then 08, then 04. This keeps the hierarchy clear while every shape stays rounded.

## Layout grid

Screenshot: [`layout-grid.png`](../figma/reference-sheets/layout-grid.png).

| Grid | Columns | Gutter | Side margins | Alignment |
|---|---|---|---|---|
| 12 Column Desktop | 12 | 32 px | 64 px each | Stretch |
| 4 Column Mobile | 4 | 20 px | 20 px each | Stretch |

Margins and gutters are fixed. Columns stretch to fill the frame:

- Desktop column width = (frame width − 2 × 64 − 11 × 32) ÷ 12. At 1552 px that is 89⅓ px.
- Mobile column width = (frame width − 2 × 20 − 3 × 20) ÷ 4. At 390 px that is 72.5 px.

In Figma the guides are `#FF0000` at 10 percent.

## Shadows

Eight effect styles. Screenshot: [`effects.png`](../figma/reference-sheets/effects.png).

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

Three Figma glass treatments, all with Refraction 80, Depth 20, Dispersion 50, Frost 0, Splay 0. Screenshot: [`glass-effects.png`](../figma/reference-sheets/glass-effects.png).

| Effect | Fill |
|---|---|
| A | `#FFFFFF` at 0 percent |
| B | `#FFFFFF` at 6 percent |
| C | `#9F9F9F` at 6 percent |

These are Figma glass effect settings. CSS has no exact match. A close web stand-in is a translucent fill with `backdrop-filter: blur()`, but say it is an approximation.

## How this fits the rest of the brand

The Figma file agrees with the brand guidelines on the main colors, the tints, the two gradients it includes, Inter, and light backgrounds. These points differ. Until Lilia (Brand Design) settles them, use the Figma value for website work and the guideline value for everything else.

| Topic | Website (Figma) | Brand guidelines |
|---|---|---|
| Corner radius | 4, 8, 16, 24 px scale with nesting | 10pt (about 13 px) on every box |
| Dark text and dark UI | BlueBlack `#0A0D10` | Black `#000514` for headlines, Dark Anchor `#292521` for body, nav, footer |
| Extra colors | Marigold, full 50 to 900 scales, neutrals, status colors | Three main colors, four supporting colors, 80 to 20 percent tints |
| Primary button | Basis Blue, 8 px corners, no shadow | Blue or dark, 10pt corners, soft shadow, Inter Regular |
| Headline font | Inter Tight for H1, Inter for the rest | Inter Semibold for web |
| Third gradient | Not in Figma | Red to Violet to Black |

These are logged in [Gaps and Open Questions](gaps-and-open-questions.md).
