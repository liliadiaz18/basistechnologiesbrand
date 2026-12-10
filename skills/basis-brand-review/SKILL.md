---
name: "basis-brand-review"
description: Review any piece of work against the Basis Technologies brand guidelines and report what is on brand, what is off, and how to fix it. Use this skill whenever someone shares a slide, document, image, screenshot, PDF, web page, email, flyer, social post, or draft copy and asks if it is on brand, wants a brand check, brand feedback, a design review, a logo check, a font or color check, or a voice check. Also use it before sharing any Basis-branded file you just created. Trigger even for casual asks like "does this look right for Basis?" or "can you check my deck?".
---

# Basis Brand Review

Audit work against the 2026 Basis Brand Guidelines. Be direct and specific. Give people a clear verdict and exact fixes, not general advice.

If the `basis-brand-foundation` skill is available, read its `references/brand-reference.md` and `references/color-roles-gradients-imagery.md` for full details, hex codes, and the reference images. For a website, web form, or HTML or React UI, also read its `references/website-design-system.md`. The checklist below is enough for most reviews.

## Process

1. Identify what the work is (slide, doc, web, email, social, print) and its audience. This decides the font family and voice. If it is website or product UI, also run the "Website UI" checks below.
2. Look at the actual work. For images and PDFs, view them. For PPTX, DOCX, XLSX, SVG, or HTML source files, also run the audit script (below) so colors and fonts are checked exactly, not by eye.
3. If the work has a logo or text over a photo or gradient image, run the contrast check (below) on that area.
4. Run the checklist. Mark each item Pass, Fail, or Cannot tell.
5. Report using the format below.

## Scripts

`audit_file.py` is in this skill's `scripts/` folder. `check_contrast.py` is in the `basis-brand-foundation` skill's `scripts/` folder. If a script is not available, do the same check by hand and say so.

```bash
python scripts/audit_file.py deck.pptx        # colors, fonts, and gradients found in a source file
python scripts/audit_file.py page.html --web   # website UI: also accepts the Figma website palette
python scripts/check_contrast.py bg.jpg --box 0.05 0.05 0.25 0.1   # from basis-brand-foundation: is the logo readable there?
```

What the audit script tells you:
- **OFF-PALETTE** colors, with the nearest palette color. These are fixes.
- **NEAR-MISS** colors, such as `#0057FF` for Basis Blue or Office's default `#000000` for Black. These are low-priority tidy-ups. Do not treat them as serious failures.
- **NOT APPROVED** fonts, and gradients that are not one of the three approved recipes.
- Fonts and colors from an Office theme are labeled as theme entries. They matter if used on a slide or if they are the template's palette.

The audit script cannot read flattened images or PDFs, and it cannot judge logo color, size, or clear space. For images and PDFs, judge by eye and say that exact hex values could not be checked. A screenshot cannot tell `#0057FF` from `#0158FF`, so never claim a screenshot is an exact match.

## Checklist

**Logo**
- White logo on dark backgrounds, black logo on light backgrounds. No other logo colors.
- Not stretched, skewed, italicized, or otherwise modified.
- Wordmark at least 0.78 inch wide, with at least 0.075 inch clear space around it.
- No capital-letter text such as a tagline paired directly above or below it.
- Uses the real logo file, not retyped text or a lookalike.

**B-Hex (if present)**
- Used sparingly, not as a repeated pattern or decoration.
- All black on light, all white on dark. Never blue, violet, or any other color.
- Not modified or skewed, no added effects.
- Not placed close to the full Basis logo.

**Design team direction (December 2026)**
These are rules, not judgment calls. A miss goes under Fix first. Source: `guidelines/design-direction.md` in the brand repo.
- Light mode: white or Grey `#F0F0F0` backgrounds only. Any Black, Dark Anchor, or other dark page, slide, or section background is a fix.
- Enough color: the white is balanced by approved gradient panels or boxes and Basis Blue accents. A page or slide that is only black text on white is a fix.
- No hexagons used as bullets, list markers, or step markers.
- Every box (filled shape, panel, card, callout, button, image frame) has 10pt rounded corners. Panels that bleed off the page edge are backgrounds and may stay square. In a PPTX source file, a box should be a `roundRect` shape or a rounded image. Check the radius by eye, because the audit script does not measure it.
- Boxes used sparingly: boxes stacked on boxes, or a whole layout built on cards, is a fix.
- Imagery as a background is one faded corner on white (`soft-gradient-blur` or `glass-ribbons`, about 45 percent at the corner, fading to white). Full-strength imagery behind a whole page, or text set directly on unfaded imagery, is a fix.

**Color**
- For website UI, the Figma website palette is also allowed (50 to 900 scales, BlueBlack, Marigold, neutrals, status colors). Run the audit script with `--web`.
- Everything else: only palette colors: Basis Blue `#0158FF`, Ultra Violet `#C700FF`, Crimson Red `#E8341B`, Light Blue `#E6EEFF`, Grey `#F0F0F0`, Dark Anchor `#292521`, Black `#000514`, plus 80, 60, 40, and 20 percent tints of the main colors.
- Check hex values with the audit script when you have a source file. A color that is far from every palette color is a fix. A color within a hair of a palette color (for example `#0057FF`) is a tidy-up to the exact hex. `#0000FF` is a different blue and a fix.

**Color roles**
- Basis Blue for text accents, links, and CTAs. Violet and Red as highlights and object accents, not body text.
- Grey `#F0F0F0` for alternate backgrounds. Light Blue `#E6EEFF` used selectively, not as the default page color.
- Dark Anchor `#292521` for nav and footer anchors.

**Gradients**
- Only the three approved gradients, with exact stops: Blue to Violet (`#0158FF`, `#C700FF`), Red to Violet (`#E8341B`, `#C700FF`), Red to Violet to Black (`#E8341B`, `#C700FF`, `#000514`).
- Used as shape fills, not as text color.
- No extra colors, rainbow or off-palette blends, or tints stacked into a new gradient.
- Direction may be reversed or rotated. That is a pass. Angle and stop position are not specified in the guidelines.
- Logo over a gradient follows its darkness: white on the blue, violet, red, and dark gradients.

**Buttons**
- Website UI: use the Figma button (see Website UI above).
- Everything else: blue button (`#0158FF`) or dark button with white text. 10pt rounded corners and a soft shadow. Inter Regular, sentence case.
- Size and shadow values are not specified. Do not fail them.

**Website UI (Figma design system)**
Only for websites, landing pages, web forms, and HTML or React UI. Source: `guidelines/website-design-system.md` and `guidelines/website-components.md` in the brand repo, from the Figma file "Basis Website Design System".
- Colors come from the website palette. Dark text and UI use BlueBlack `#0A0D10`. Status messages use the matching status color (Subtle background, Default icon, Strong text).
- Type follows the scale: Display 96, H1 64 (Inter Tight), H2 48, H3 40, H4 32, H5 24, H6 20, body 20, 18, 16, 14, 12. Headings in sentence case. Tagline is the only uppercase style.
- Spacing uses the 4 and 8 px steps. Odd values such as 13 px or 22 px gaps are a tidy-up.
- Corner radius is 4, 8, 16, or 24 px, and nested containers step down one size. A web UI box at 10pt is not a fix here, but note that web work follows the Figma scale.
- Layout fits the 12-column desktop grid (32 px gutters, 64 px margins) or the 4-column mobile grid (20 px gutters and margins).
- Form fields: 48 px tall, 8 px radius, `#AAAAAA` border, label above in Inter Medium 16, helper text below in `#666666`. Focus is a 2 px Basis Blue border. Errors are a Red border plus a red message that says what to do.
- Buttons: Primary is Basis Blue with white Inter Medium 16 and an arrow, Secondary is white with Basis Blue text, both 8 px radius with 8 by 16 px padding. Disabled is 40 percent opacity.
- Components not in the Figma file (navigation, cards, modals) are judgment calls, not failures. Suggest checking with Lilia (Brand Design).

**Imagery**
- Fits the visual direction: abstract 3D glass and light, blue-dominant with warm coral or pink contrast. Hexagons are welcome inside imagery, never as bullets or markers.
- Logo sits over a calm area and is readable. Run the contrast check on that area. Do not judge by how the image looks overall, because these images mix dark blue blobs with light areas.
- Correct white or black version for the area beneath it.
- No stretched, recolored, or heavily filtered versions of the reference images.
- Not a stock-style scene or off-direction image. Mark this a judgment call, because the imagery direction is inferred from reference images, not a written rule.
- If the work is going outside the company, note that the usage rights for the reference images have not been confirmed, and that Lilia (Brand Design) can clear them.

**Typography**
- Website, marketing, and social collateral: Inter. Semibold for headlines and labels, Regular for body, labels in uppercase.
- Editable collateral (Word, PowerPoint, files others edit): Franklin Gothic. Medium for headlines and labels, Book for body, labels in uppercase.
- No other typefaces, including fallbacks that appear because a font was missing.

**Voice (for copy)**
- Right voice for the topic. Employee Brand for HR, culture, benefits, recruiting, development. Business Brand for product, services, courses, customer marketing, news, PR.
- Employee Brand: friendly, impactful, dynamic, modern. Not informal, lazy, stagnant, or corporate.
- Business Brand: intelligent, confident, pioneering, experienced. Not pretentious, ordinary, reactive, or arrogant.
- Claims about mission, vision, or Founding Principles match the source wording.

## Report format

Open with one line: **On brand**, **Mostly on brand**, or **Off brand**, plus the single biggest issue.

Then:

**Fix first** (must change before sharing): numbered list. Each item says what is wrong, where it is, and the exact fix (for example "Slide 4 logo is Basis Blue on a dark photo. Replace with the all-white logo.").

**Worth a look** (judgment calls): short list.

**Passing**: one line listing what checked out.

**Not covered by the guidelines**: only if relevant. Note where you made a judgment call because the guidelines are silent (gradient angles, layout, photography of people, type sizes, color pairings, contrast, icons, charts, button dimensions, co-branding, taglines). Suggest confirming those with Lilia (Brand Design).

## Rules for the reviewer

- Do not flag things the guidelines do not address as failures. Mark them as judgment calls.
- Do not rewrite the whole piece unless asked. Offer to apply the fixes.
- If you cannot verify an item (for example the font is outlined in a flattened PDF), say "Cannot tell" and say what would settle it.
- If asked to fix the work, use the `basis-brand-foundation` skill for logos, fonts, and tokens.
