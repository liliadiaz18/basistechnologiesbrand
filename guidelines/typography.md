# Typography

Sources: `archive/05-typography-web-marketing.pdf`, `archive/06-typography-editable.pdf`, and the Figma file **Basis Website Design System**. Where they differ, Figma wins (Lilia, December 2026).

Basis uses two type families. Pick by where the work will live.

| Where it lives | Family | Headline | Label | Body |
|---|---|---|---|---|
| Website and marketing collateral | Inter (H1 in Inter Tight) | Semi Bold for Display, H1, H2, H3. Medium for H4, H5, H6 | Tagline: Semi Bold, uppercase, 10% letter spacing | Regular |
| Editable collateral (Word, PowerPoint, anything others will edit) | Franklin Gothic | Medium | Medium, uppercase | Book |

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

## Franklin Gothic

- Not included in this repo. It is a licensed font that ships with Microsoft Office.
- Use Franklin Gothic Medium for headlines and labels and Franklin Gothic Book for body copy.
- If it is not installed, do not quietly swap in another font. Ask Lilia (Brand Design).

## Samples from the guidelines

- Headline: "Bold. Robust. Declarative."
- Body: "It doesn't matter what your story is. Your stories are what pushed us to make something better. We're making it to improve how we work, day in and day out. To move this industry forward. For all of us."

## Type sizes

The 2026 guideline PDFs give no type sizes, line heights, or letter spacing. The website has a full type scale from Figma (Display 96 px down to XS 12 px, with H1 in Inter Tight). See [Website Design System](website-design-system.md#typography). For slides and documents, sizes are still not specified.
