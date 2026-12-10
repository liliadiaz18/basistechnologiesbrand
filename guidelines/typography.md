# Typography

Sources: the Figma file **Basis Website Design System**, plus `archive/05-typography-web-marketing.pdf`. Where they differ, Figma wins (Lilia, December 2026).

Basis uses one type family everywhere: **Inter**, with **Inter Tight** for H1. That covers the website, marketing collateral, PowerPoint, Word, and anything else others will edit. Franklin Gothic is no longer used (Lilia, December 2026).

| Family | Headline | Label | Body |
|---|---|---|---|
| Inter (H1 in Inter Tight) | Semi Bold for Display, H1, H2, H3. Medium for H4, H5, H6 | Tagline: Semi Bold, uppercase, 10% letter spacing | Regular |

## Inter

- Included in [`fonts/`](../fonts): Inter 24pt in Light, Regular, Medium, SemiBold, Bold, and ExtraBold (`Inter_24pt-*.ttf`), and Inter Tight in the same six weights (`InterTight-*.ttf`). Licenses: `OFL-Inter.txt` and `OFL-InterTight.txt`.
- Inter and Inter Tight are free Google Fonts under the SIL Open Font License, so they can be shared and installed freely.
- The Figma type scale uses all six Inter weights, and **Inter Tight** SemiBold for H1.
- Headings are sentence case. The tagline (label) style is the only uppercase text.
- Text color is BlueBlack `#0A0D10`.

```css
@font-face { font-family: "Inter"; font-weight: 300; src: url("fonts/Inter_24pt-Light.ttf"); }
@font-face { font-family: "Inter"; font-weight: 400; src: url("fonts/Inter_24pt-Regular.ttf"); }
@font-face { font-family: "Inter"; font-weight: 500; src: url("fonts/Inter_24pt-Medium.ttf"); }
@font-face { font-family: "Inter"; font-weight: 600; src: url("fonts/Inter_24pt-SemiBold.ttf"); }
@font-face { font-family: "Inter"; font-weight: 700; src: url("fonts/Inter_24pt-Bold.ttf"); }
@font-face { font-family: "Inter"; font-weight: 800; src: url("fonts/Inter_24pt-ExtraBold.ttf"); }
@font-face { font-family: "Inter Tight"; font-weight: 600; src: url("fonts/InterTight-SemiBold.ttf"); }
h1         { font-family: "Inter Tight", "Inter", sans-serif; font-weight: 600; }
h2, h3     { font-family: "Inter", sans-serif; font-weight: 600; }
h4, h5, h6 { font-family: "Inter", sans-serif; font-weight: 500; }
body       { font-family: "Inter", sans-serif; font-weight: 400; }
.label     { font-weight: 600; text-transform: uppercase; letter-spacing: 0.1em; }
```

## In PowerPoint and Word

- Install the files from [`fonts/`](../fonts) first. In font menus they appear as **Inter 24pt** (Regular, plus Light, Medium, SemiBold, Bold, ExtraBold) and **Inter Tight** (same weights).
- Inter is not part of Microsoft Office. Send finished files outside the company as PDF, or embed the fonts when saving.
- If the fonts are missing, do not quietly swap in another font. Ask Lilia (Brand Design).
- Slide rules, with every Figma size converted to points, are in [Presentations](presentations.md).

## Samples from the guidelines

- Headline: "Bold. Robust. Declarative."
- Body: "It doesn't matter what your story is. Your stories are what pushed us to make something better. We're making it to improve how we work, day in and day out. To move this industry forward. For all of us."

## Type sizes

The Figma type scale (Display 96 px down to XS 12 px, with H1 in Inter Tight) is the only type scale. See [Website Design System](website-design-system.md#typography). For slides, convert at 0.75 pt per px on a 1280 x 720 px frame; the converted table is in [Presentations](presentations.md#type-scale-figma-px-to-slide-pt). For Word documents, the same 0.75 factor applies (for example, body Text/M 16 px is 12pt).
