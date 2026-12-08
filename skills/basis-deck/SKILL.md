---
name: "basis-deck"
description: Create PowerPoint decks that follow the 2026 Basis Technologies brand guidelines (Basis Blue, Ultra Violet, Crimson Red, Franklin Gothic, white or black logo, hexagon motif). Use this skill whenever the user asks for a Basis-branded deck, a "Basis deck", a presentation "in Basis brand", "on-brand" slides, or any PowerPoint for Basis Technologies, even if they don't say the word "brand". Also use it when updating or adding slides to an existing Basis-branded presentation.
---

# Basis-Branded PowerPoint Decks

Build .pptx decks that follow the 2026 Basis brand guidelines. This skill defines how those rules apply to slides. The rules themselves live in `basis-brand-foundation`, which is the source of truth. Read its `references/brand-reference.md` first, and `references/color-roles-gradients-imagery.md` if the deck uses gradients or imagery. For the mechanics of generating .pptx files (pptxgenjs gotchas, validation, rendering to images), follow the general `pptx` skill.

This skill bundles no assets. Use the foundation skill's logos, imagery, and scripts so there is one copy of each.

## Palette (2026)

| Name | Hex | Slide role |
|---|---|---|
| Basis Blue | `0158FF` | Text accents, key numbers, chart color, object accents |
| Ultra Violet | `C700FF` | Highlight and object accent. Shapes only, never body text |
| Crimson Red | `E8341B` | Highlight and object accent. Shapes only, never body text |
| Light Blue | `E6EEFF` | Selective accent surface |
| Grey | `F0F0F0` | Alternate background, body text on dark slides |
| Dark Anchor | `292521` | Body text on light slides, footers |
| Black | `000514` | Dark slide background, headlines on light slides |

Tints of the three main colors are allowed at 80, 60, 40, and 20 percent (mix with white). Basis Blue at 60 percent (`679BFF`) is the practical choice for small labels on dark slides, because full Basis Blue is low contrast on Black at small sizes. The guidelines set no contrast threshold, so state that this is a practical check, not a brand rule.

Gradients: only Blue to Violet, Red to Violet, and Red to Violet to Black, with the exact stops from the foundation skill. Shape fills only, never on text. pptxgenjs has no gradient fills, so place a gradient image or build the shape from a gradient PNG.

Charts: the guidelines are silent on charts. Default to Basis Blue as the primary series color, stay inside the palette and its tints, and say that this is a default.

## Typography

Decks are editable collateral, so use Franklin Gothic: Medium for headlines and labels, Book for body. Labels are uppercase. In pptxgenjs, set the theme fonts to `Franklin Gothic Medium` (heading) and `Franklin Gothic Book` (body) and let placeholders inherit them.

Franklin Gothic ships with Microsoft Office but is not installed in the sandbox, so previews use a substitute with different widths. Leave about 10 percent slack in text boxes and tell the user to open the file in PowerPoint to confirm fit. If the user is on Inter (web or non-editable collateral), use the foundation skill's Inter rules instead.

The guidelines give no type sizes. Working defaults: titles 36pt, body 16 to 20pt, labels 14pt with `charSpacing` 3, captions and sources 10 to 11pt, hero numbers 60 to 66pt. Say these are defaults.

## Slide anatomy

Use `LAYOUT_WIDE` (13.33 x 7.5 in) and a structured deck: a theme, one layout per frame (title, content dark, content light), title placeholders, sections, and footer elements on the layout rather than on each slide.

- **Dark slides:** Black `000514` background. Headlines white, body Grey `F0F0F0`, labels in Basis Blue 60 percent tint.
- **Light slides:** White background (Grey `F0F0F0` for an alternate). Headlines Black `000514`, body Dark Anchor `292521`, labels Basis Blue.
- **Mix:** roughly half the content slides dark and half light, alternating or grouped.
- **Footer:** page number bottom-left (x 0.7, y 7.05, 10pt). Wordmark bottom-right at about 1.1 in wide (never under the 0.78 in minimum), white on dark and black on light.
- **Title slide:** logo may be larger. Keep any uppercase kicker well away from the logo, because the guidelines show capital-letter text paired with the logo as wrong. Text sits on the solid dark area, never over imagery.

## Logo and B-Hex

Generate logos with the foundation skill's `scripts/logo.py` (`--on dark` for white, `--on light` for black). Never recolor, skew, or stretch. Keep 0.075 in clear space. The B-Hex is an occasional alternate, never next to the full logo. Over imagery or gradients, run `scripts/check_contrast.py` on the area under the logo.

## Imagery and motif

Use the foundation skill's imagery (abstract glass and light) as a hero panel on the title slide, with text on a solid panel beside it. Some bundled images are only 592 px wide and look soft full-bleed, so use the larger ones or ask the brand design team for originals. Usage rights for external publication are not stated, so tell the user to confirm clearance before a deck leaves the company. The hexagon motif is welcome as bullets, markers, or a single gradient-filled emphasis shape.

## Signature patterns

Minimize boxes behind text. Set text directly on the background and build hierarchy with uppercase labels, size, and tint. Reserve filled shapes for one point of emphasis per slide.

- **Title (dark):** headline in white, one supporting line, a hero image panel, small uppercase kicker.
- **Stat columns (dark or light):** 3 to 4 open columns, each with an uppercase label, a large number, and a one-line description.
- **Chart plus stats:** hero numbers on the left, a native chart on the right in Basis Blue.
- **Marker grid (light):** hexagon markers with plain text labels, no row backgrounds.
- **Rows plus emphasis (dark):** labeled open rows on the left, one gradient hexagon callout on the right.

## Build workflow

1. Read `basis-brand-foundation` and the general `pptx` skill.
2. Plan the slide list, one message per slide, and assign dark or light so the mix is about 50/50.
3. Generate the logos and any imagery with the foundation skill's tools.
4. Build with pptxgenjs, then run the pptx skill's validator and render every slide to an image.
5. Fix overflow and spacing, then re-render.

For copy, use `basis-brand-voice` (Business Brand voice for product and customer decks, Employee Brand for HR and culture). Never invent statistics, rankings, or quotes. Cite the source of every number on the slide.

## Brand QA checklist

- [ ] Only 2026 palette colors and their tints, with no colors from earlier palettes
- [ ] Violet and Red used as shape accents, never as body text
- [ ] Gradients use only the three approved recipes, as shape fills
- [ ] Franklin Gothic Medium and Book throughout
- [ ] Wordmark bottom-right on every content slide, white on dark and black on light, at least 0.78 in wide
- [ ] No capital-letter text next to the logo
- [ ] Page number bottom-left on every content slide
- [ ] Roughly half the slides dark, half light
- [ ] Charts use Basis Blue as the primary color
- [ ] Every statistic has a source on the slide
- [ ] Gaps flagged to the user: type sizes, layout, chart styling, imagery rights
