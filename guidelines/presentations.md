# Presentations (PowerPoint)

Source: the Figma file **Basis Website Design System** (see [Website Design System](website-design-system.md)) and [Design Direction](design-direction.md), applied to slides (Lilia, December 2026). Franklin Gothic is no longer used, in slides or anywhere else.

**Start from the template:** [`templates/Basis_2026_Presentation_Template.potx`](../templates/Basis_2026_Presentation_Template.potx) (or the `.pptx` copy). Every rule on this page is already built into its theme and layouts.

## How the website rules map to a slide

A 16:9 slide (13.33 x 7.5 in) is treated as a **1280 x 720 px** Figma frame at 96 px per inch, so **1 px = 0.75 pt = 1/96 in**. Every Figma value converts with that one factor. Nothing on this page is a new value; each one comes from the Figma file.

## Fonts

Install the fonts in [`fonts/`](../fonts) before opening the template. They are free under the SIL Open Font License, so anyone can install them. They are not part of Microsoft Office, so a deck sent outside the company should go as a PDF, or with fonts embedded (File > Options > Save > Embed fonts in the file, on Windows).

| Role | Font name in PowerPoint | Figma style |
|---|---|---|
| Slide titles (theme heading font) | Inter Tight SemiBold | Text/Heading/H1 |
| Body text (theme body font) | Inter 24pt | Text/XL to XS, Regular |
| Taglines and big numbers | Inter 24pt SemiBold | Tagline, Display |
| Subtitles, names, quotes, button labels | Inter 24pt Medium | H4 to H6, button label |

The repo's Inter files are named **Inter 24pt** in font menus. If someone has Inter from Google Fonts installed instead, it shows as **Inter**; that is the same typeface, but the template expects the repo files.

Headings are sentence case. The tagline is the only uppercase style.

## Type scale (Figma px to slide pt)

| Use on the slide | Figma style | px | pt | Font | Line height |
|---|---|---|---|---|---|
| Section number | Display | 96 | 72 | Inter 24pt SemiBold | 100% |
| Title slide and section titles | H1 | 64 | 48 | Inter Tight SemiBold | 120% |
| Big numbers | H1 size | 64 | 48 | Inter 24pt SemiBold | 100% |
| Slide titles, statement, closing | H2 size | 48 | 36 | Inter Tight SemiBold | 120% |
| Quote | H4 | 32 to 40 | 24 to 30 | Inter 24pt Medium | 130% |
| Subtitles, agenda items | H5 | 24 | 18 | Inter 24pt Medium | 140% |
| Names | H6 | 20 to 22 | 15 to 16.5 | Inter 24pt Medium | 140% |
| Body text | Text/XL | 20 | 15 | Inter 24pt | 150% |
| Column text, captions | Text/L | 18 | 13.5 | Inter 24pt | 150% |
| Descriptions under numbers, button labels | Text/M | 16 | 12 | Inter 24pt | 150% |
| Sources, page numbers, chart labels | Text/S | 14 | 10.5 | Inter 24pt | 150% |
| Tagline (label) | Tagline | 16 | 12 | Inter 24pt SemiBold, uppercase, 10% letter spacing (1.2pt) | 150% |

Slide titles use the H1 font (Inter Tight) because they are the top heading on each slide. Sizes below 10.5pt are not used, so text stays readable when the slide is projected.

## Grid and spacing

| | Figma | Slide |
|---|---|---|
| Grid | 12 Column Desktop | 12 columns |
| Side margins | 64 px | 0.667 in |
| Top margin | 64 px | 0.667 in |
| Gutter | 32 px | 0.333 in |
| Column | (1280 − 128 − 352) ÷ 12 | 0.694 in |
| Spacing steps | 4, then every 8 px | 1/24 in, then every 1/12 in (6pt) |

- Slide titles sit at 64 px from the top. Content starts at 160 px (1.667 in). The footer sits at 664 px (6.917 in).
- Columns: two columns span 6 grid columns each, three span 4, four span 3.
- A side gradient panel is 448 px (4.667 in) wide, bleeds off the slide edge, and holds content on columns 9 to 12 (or 1 to 3 on a left panel).

## Color

- White background on every slide, with one faded imagery corner from [`imagery/backgrounds/`](../imagery/backgrounds) built into each layout. Never a dark background.
- Text is BlueBlack `#0A0D10`. Taglines, bullets, numbers, and key figures are Basis Blue `#0158FF`. Text on a gradient is white.
- Sources and helper text are Neutral Medium `#666666`, the Figma helper-text color.
- Every slide carries one gradient: a side panel, a rounded box, or a full closing card. Use Blue to Purple or Red to Purple only, with the Figma stops (see [Color](color.md#gradients)).
- The theme colors are set, so the PowerPoint color picker offers the palette: Text BlueBlack, Accent 1 Basis Blue, Accent 2 Ultra Violet, Accent 3 Crimson Red, Accent 4 Marigold, Accent 5 Blue/300, Accent 6 Light Blue.
- Charts: Basis Blue first, then Blue/200 `#99BCFF` and Ultra Violet. Gridlines Lightest grey `#EEEEEE`. Labels 10.5pt BlueBlack. (Figma has no chart rules; this is the template's default.)
- Status colors are only for status, such as a red-amber-green indicator.

## Corners, boxes, and buttons

| Figma token | Slide | Use |
|---|---|---|
| radius/24 | 18pt | Cards, gradient boxes, picture frames |
| radius/16 | 12pt | A box inside an 18pt box |
| radius/08 | 6pt | Buttons, chips, small boxes |
| radius/04 | 3pt | The innermost element |

- Panels that bleed off the slide edge keep square corners.
- Picture placeholders in the template already have 18pt corners. A picture dropped into one takes that shape.
- Buttons follow the Figma `Form / Button`: Primary is a Basis Blue fill with a white label; Secondary is white with a Basis Blue label. 6pt corners, 6pt by 12pt padding, Inter 24pt Medium 12pt, an arrow after the label, no shadow. Use Secondary on a gradient (as on the closing slide).
- Figma shadows are for the website. Slides use none, so boxes stay flat.
- One emphasis box per slide. Never stack boxes on boxes.

## Logo, bullets, and imagery

- Wordmark bottom-right on every slide except the title and closing slides, 1.1 in wide: black on white, white on a gradient panel. Page number bottom-left, 10.5pt.
- Bullets are round and Basis Blue. Numbered steps use 01, 02, 03 in Basis Blue. No hexagons as bullets, markers, or decoration.
- Imagery only as the faded corner in the layout background. Photos (people, product screenshots) go in the rounded picture placeholders.

## Template layouts

Title · Agenda · Section divider · Title only · Title and content · Two content · Three columns · Content with stat panel · Chart with stat panel · Chart · Statement · Quote · Big numbers · Team · Picture and content · Three pictures · Timeline · Case study · Blank · Closing

Pick a layout with Home > Layout. Type into the placeholders rather than adding text boxes, so fonts, sizes, and positions stay on the grid. The theme fonts can be changed in one place (Design > Variants > Fonts) if the rules change.
