---
name: "basis-deck"
description: Create PowerPoint decks that follow the 2026 Basis Technologies brand guidelines (Basis Blue, Ultra Violet, Crimson Red, Inter Tight and Inter on the Figma type scale and grid, white or black logo, light mode with gradient accents, rounded boxes on the Figma radius scale, faded imagery backgrounds). Use this skill whenever the user asks for a Basis-branded deck, a "Basis deck", a presentation "in Basis brand", "on-brand" slides, or any PowerPoint for Basis Technologies, even if they don't say the word "brand". Also use it when updating or adding slides to an existing Basis-branded presentation.
---

# Basis-Branded PowerPoint Decks

Build .pptx decks that follow the Basis brand guidelines and the Figma design system (Figma wins where they differ). This skill defines how those rules apply to slides. The rules themselves live in `basis-brand-foundation`, which is the source of truth. Read its `references/brand-reference.md` first, and `references/color-roles-gradients-imagery.md` if the deck uses gradients or imagery. For the mechanics of generating .pptx files (pptxgenjs gotchas, validation, rendering to images), follow the general `pptx` skill.

This skill bundles no assets. Use the foundation skill's logos, imagery, and scripts so there is one copy of each.

## Palette

| Name | Hex | Slide role |
|---|---|---|
| Basis Blue | `0158FF` | Text accents, key numbers, chart color, object accents |
| Ultra Violet | `C700FF` | Highlight and object accent. Shapes only, never body text |
| Crimson Red | `E8341B` | Highlight and object accent. Shapes only, never body text |
| BlueBlack | `0A0D10` | Headlines, body text, footers. Never a background |
| Marigold | `FFBF3D` | Supporting accent, sparingly |
| Light Blue | `E6EEFF` | Selective accent surface |
| Lightest grey | `EEEEEE` | Alternate background, thin rules |

Black `000514`, Dark Anchor `292521`, and Grey `F0F0F0` are retired. Replace them with BlueBlack and Lightest grey.

Every step of the Figma 50 to 900 scales is allowed (see the foundation skill's `references/website-design-system.md`). The 400 to 100 steps are the 80 to 20 percent tints. Status colors are only for status, such as a red-amber-green indicator. Text and labels on a gradient panel are white.

Gradients: only Blue to Purple (`0158FF` to `C700FF` at about 169 degrees, stops at 8 and 99 percent) and Red to Purple (`E8341B` to `C700FF`, left to right). Red to Violet to Black is retired. Shape fills only, never on text. pptxgenjs has no gradient fills, so render the gradient as a PNG at the panel's exact size and place it as an image. For a gradient box, give the PNG 18pt rounded corners with a transparent mask (PIL `rounded_rectangle`, radius = 18/72 x dpi, drawn at 4x and downsampled for smooth edges). A panel that bleeds off the slide edge keeps square corners.

Charts: the guidelines are silent on charts. Default to Basis Blue as the primary series color, stay inside the palette and its tints, and say that this is a default.

A deck about the website may show website screenshots or the component SVGs from the brand repo's `figma/` folder as images.

## Typography and grid (from the Figma design system)

Slides use the website design system, converted on a **1280 x 720 px frame**: 1 px = 0.75 pt = 1/96 in. The full table is in the brand repo's `guidelines/presentations.md`, and the repo's `templates/Basis_2026_Presentation_Template.potx` already has it built in. Franklin Gothic is no longer used.

**Fonts.** Set the theme fonts to `Inter Tight SemiBold` (heading) and `Inter 24pt` (body), the names the repo's font files register in PowerPoint. Use `Inter 24pt SemiBold` for taglines and big numbers and `Inter 24pt Medium` for subtitles, names, quotes, and button labels. The fonts are in the foundation skill's `assets/fonts/`. Tell the user to install them from the repo's `fonts/` folder, because they do not ship with Office, and to share decks outside the company as PDF or with fonts embedded. For previews, install the same files in the sandbox (`cp assets/fonts/*.ttf ~/.fonts && fc-cache -f`) so the render matches PowerPoint.

**Type scale (pt).** Section number 72 (Display). Title slide and section titles 48 (H1, Inter Tight). Slide titles 36 (H2 size, Inter Tight). Big numbers 48, Inter SemiBold. Quote 24 to 30, Inter Medium. Subtitles and agenda items 18 (H5, Medium). Body 15 (Text/XL). Column text and captions 13.5 (Text/L). Descriptions 12 (Text/M). Sources, page numbers, chart labels 10.5 (Text/S). Tagline 12, SemiBold, uppercase, letter spacing 1.2pt (10%). Line height 120% for titles, 150% for body, 100% for big numbers. Headings in sentence case; the tagline is the only uppercase text. Nothing smaller than 10.5pt.

**Grid.** 12 columns, 0.667 in (64 px) side and top margins, 0.333 in (32 px) gutters, 0.694 in columns. Column `c` starts at `0.667 + (c - 1) * 1.0278` in; `n` columns span `n * 0.694 + (n - 1) * 0.333` in. Spacing in 8 px steps (1/12 in). Titles at y 0.667 in, content from y 1.667 in, footer at y 6.917 in. Side gradient panels are 4.667 in wide, bleed off the edge, and hold content on columns 9 to 12.

**Buttons** (when a slide needs a call to action): Figma `Form / Button`. Primary Basis Blue fill with a white label, Secondary white with a Basis Blue label (use Secondary on a gradient). 6pt corners, 6 by 12pt padding, Inter 24pt Medium 12pt, arrow after the label, no shadow.

## Design team direction (December 2026)

These rules come from the Basis brand design team (see `guidelines/design-direction.md` in the brand repo) and override anything older in this skill or in existing decks:

- **Light mode.** Every slide has a white background (Lightest grey `EEEEEE` as an alternate). Never use BlueBlack or any dark color as a slide background.
- **Balance the white with color.** Every slide carries visible brand color: at least one gradient panel or box, plus Basis Blue text accents. Do not ship a slide that is only black text on white.
- **No hexagon bullets.** Never use hexagons as bullets, list markers, or step markers. Use native round bullets (Basis Blue is fine), Basis Blue numbers such as 01, 02, 03, or uppercase labels.
- **Rounded boxes on the Figma scale, used sparingly.** Cards, panels, callouts, and image frames have 18pt corners (radius/24). Buttons, chips, and small boxes have 6pt corners (radius/08). A box nested inside another steps down one size: 18, 12, 6, 3pt. In pptxgenjs use `pres.shapes.ROUNDED_RECTANGLE` with `rectRadius: 18 / 72` (inches) for a card. PowerPoint stores the radius relative to the shape's shorter side, so set it at the final size and check it again after resizing. Panels that bleed off the slide edge are backgrounds, not boxes, and keep square edges. Never stack boxes on boxes or put the whole slide on cards.
- **Faded imagery background.** Imagery appears only as one image fading in from a single corner of the white background (see Imagery below).

## Slide anatomy

Use `LAYOUT_WIDE` (13.33 x 7.5 in) and a structured deck: a theme, one layout per frame (title, content, content with gradient panel), title placeholders, sections, and footer elements on the layout rather than on each slide.

- **All slides:** white background with a faded imagery corner as the layout background. Headlines and body BlueBlack `0A0D10`, labels Basis Blue. Color comes from gradient panels and Basis Blue accents, not from dark backgrounds.
- **Gradient panels:** a full-height gradient panel on one side of the slide (square edges where it bleeds off the slide), or one rounded gradient box inside the content area. Text on it is white. A panel is a layout object, placed above the background image.
- **Footer:** page number bottom-left (x 0.667, y 6.917, 10.5pt Inter 24pt). Wordmark bottom-right at about 1.1 in wide (never under the 0.78 in minimum): black on white, white when it sits on a gradient panel.
- **Title slide:** logo may be larger. Keep any uppercase kicker well away from the logo, because the guidelines show capital-letter text paired with the logo as wrong. Text sits on white or on a gradient panel, never over imagery.

## Logo and B-Hex

Generate logos with the foundation skill's `scripts/logo.py` (`--on dark` for white, `--on light` for black). Never recolor, skew, or stretch. Keep 0.075 in clear space. The B-Hex is an occasional alternate, never next to the full logo. Over imagery or gradients, run `scripts/check_contrast.py` on the area under the logo.

## Imagery and motif

Imagery is a faded corner on the white background, never a full-bleed photo and never under text.

- Use `soft-gradient-blur` or `glass-ribbons`. The other two images are too small.
- Prefer the ready-made 16:9 files in the brand repo's `imagery/backgrounds/` (named `<image>-<corner>-16x9.jpg`). Otherwise run the foundation skill's `scripts/faded_background.py <image> --corner bottom-left --out bg.jpg` at its default settings (45 percent at the corner, faded to white by 42 percent of the width).
- Pick the corner with the least text, bottom-left by default. A gradient panel on one side can cover the opposite side of the image, which is fine.
- Set the faded image as the layout background (`background: { path }` in `defineSlideMaster`) so it cannot drift. Use one image per layout, and vary the image or corner between layouts for variety.
- Keep the headline, logo, and key numbers off the strongest part of the fade. A 10.5pt page number may sit in the corner if `--check-text` passes. Usage rights for external publication are not stated, so tell the user to confirm clearance with Lilia (Brand Design) before a deck leaves the company. Hexagons may appear inside the imagery, but never as bullets, markers, or decorative shapes on the slide.

## Signature patterns

Set text directly on the white background and build hierarchy with uppercase labels, size, and Basis Blue accents. Give every slide one gradient panel or one rounded gradient box so the color balances the white, and keep boxes to that one point of emphasis. Boxes use the Figma radius scale (18pt for a card or panel).

- **Title:** headline in BlueBlack on white, one supporting line, small uppercase kicker in Basis Blue, a full-height gradient panel on one side, and the faded imagery corner.
- **Split with gradient panel:** content on white on the left; a full-height Blue to Purple panel on the right holding stats or a key message in white, with thin white rules between rows.
- **Stat columns:** 3 to 4 open columns, each with an uppercase label, a large number, and a one-line description, set on white or inside a gradient panel.
- **Chart plus stats:** hero numbers on the left, a native chart on the right in Basis Blue.
- **Numbered grid:** large Basis Blue numbers (01, 02, 03) with an uppercase label and plain text, no row backgrounds.
- **Quote or callout box:** one rounded (18pt) Red to Purple or Blue to Purple box with white text, for a testimonial or one key point.

## Build workflow

1. Read `basis-brand-foundation` and the general `pptx` skill.
2. Plan the slide list, one message per slide. For each slide, decide where its gradient panel or box goes and which corner has the least text for the faded imagery.
3. Generate the logos and any imagery with the foundation skill's tools.
4. Build with pptxgenjs, then run the pptx skill's validator and render every slide to an image.
5. Fix overflow and spacing, then re-render.

For copy, use `basis-brand-voice` (Business Brand voice for product and customer decks, Employee Brand for HR and culture). Never invent statistics, rankings, or quotes. Cite the source of every number on the slide.

## Brand QA checklist

- [ ] Only palette colors and Figma scale steps, with no retired colors (`000514`, `292521`, `F0F0F0`)
- [ ] Violet and Red used as shape accents, never as body text
- [ ] Gradients use only Blue to Purple and Red to Purple, as shape fills
- [ ] Inter Tight SemiBold titles and Inter 24pt body on the Figma type scale (converted at 0.75 pt per px); no Franklin Gothic
- [ ] Content on the 12-column grid with 0.667 in margins and 0.333 in gutters
- [ ] Wordmark bottom-right on every content slide, black on white and white on a gradient panel, at least 0.78 in wide
- [ ] No capital-letter text next to the logo
- [ ] Page number bottom-left on every content slide
- [ ] Every slide has a white or Lightest grey background, with no dark backgrounds
- [ ] Every slide carries a gradient panel or box and Basis Blue accents to balance the white
- [ ] Imagery appears only as a faded corner (standard settings), with no headline, logo, or key number on its strongest part
- [ ] No boxes stacked on boxes, and no slide built entirely on cards
- [ ] No hexagons used as bullets, markers, or decorative shapes
- [ ] Every box has corners from the Figma scale: 18pt cards and panels, 6pt buttons, one step down when nested (edge-bleed panels excepted)
- [ ] Charts use Basis Blue as the primary color
- [ ] Every statistic has a source on the slide
- [ ] Gaps flagged to the user: fonts to install, chart styling (a default, not a Figma rule), imagery rights
