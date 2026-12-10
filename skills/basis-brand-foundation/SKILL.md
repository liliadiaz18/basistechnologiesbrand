---
name: "basis-brand-foundation"
description: Basis Technologies brand rules and approved assets, built on the Figma design system: color scales, gradients, color roles, type scale, spacing, corner radii, grid, shadows, buttons and form components, and imagery direction. Use this skill whenever someone is making, editing, or asking about anything that should look or sound like Basis, including slides, docs, web pages, emails, social posts, flyers, event materials, or HTML/React artifacts, website pages, web forms, and UI components. Covers the color palette and hex codes, Inter and Inter Tight typography, logo and B-Hex usage rules (white vs black, minimum size, clear space, what not to do), Basis voice, mission, vision, and the 11 Founding Principles. Also use it when the user asks for the Basis logo, a logo in white or black, brand colors, brand fonts, "is this on brand", or "what font/color should I use", even if they never say "brand guidelines".
---

# Basis Brand Foundation

This skill is the source of truth for the Basis brand. Everything here comes from the guideline files in the brand repo and the Figma file "Basis Website Design System". Where Figma differs from the 2026 guideline PDFs, Figma wins for all materials (Lilia, December 2026), and this skill already reflects that. Use only the assets bundled in this skill. Do not substitute outside logos, fonts, colors, or imagery.

## How to use this skill

1. Read `references/brand-reference.md` before producing or judging any Basis-branded work. It is short and holds every rule, hex code, and font decision.
2. For anything with gradients, backgrounds, buttons, color roles, or imagery, also read `references/color-roles-gradients-imagery.md`.
3. For a website, landing page, web form, or HTML or React UI, also read `references/website-design-system.md` and use the CSS variables in `assets/tokens/website.css`. See "Website design system" below.
4. For logo files, run `scripts/logo.py` (see below) instead of hand-editing SVGs.
5. For fonts, use the files in `assets/fonts/` or the system font named in the reference. See the font table in the reference.
6. For writing, also follow the `basis-brand-voice` skill if it is available. Otherwise use the voice section of the reference.
7. For a review of finished work, use the `basis-brand-review` skill if it is available.

## The rules that matter most

- **Colors:** Basis Blue `#0158FF`, Ultra Violet `#C700FF`, Crimson Red `#E8341B`, each with a 50 to 900 scale (the 100 to 400 steps are the 20 to 80 percent tints). Supporting: BlueBlack `#0A0D10` (all text), Marigold `#FFBF3D`, Light Blue `#E6EEFF`, Lightest grey `#EEEEEE`. Neutrals and status colors are also approved. Black `#000514`, Dark Anchor `#292521`, and Grey `#F0F0F0` are retired.
- **Fonts:** Inter everywhere (web, marketing, PowerPoint, Word), on the Figma type scale: H1 in Inter Tight SemiBold, Display to H3 Semi Bold, H4 to H6 Medium, body Regular, uppercase Semi Bold tagline with 10% letter spacing. Headings in sentence case. In PowerPoint and Word the repo fonts show as Inter 24pt and Inter Tight; slides convert the scale at 0.75 pt per px (see the `basis-deck` skill). Franklin Gothic is no longer used anywhere.
- **Logo:** All white over dark backgrounds or photos. All black over light backgrounds or photos. Never recolor, skew, stretch, or pair it with capital-letter text such as a tagline.
- **B-Hex:** Sparingly, as an alternate to the full logo. Black on light, white on dark. Never recolored, never modified, never next to the full Basis logo.
- **Roles:** Blue for text accents and CTAs. Violet and Red as highlights and object accents. Lightest grey for alternate backgrounds. BlueBlack for text, nav, and footer. Light Blue selectively. Status colors only for status.
- **Gradients:** Only two, both shape fills: Blue to Purple (`linear-gradient(168.89deg, #0158FF 7.71%, #C700FF 99.26%)`) and Red to Purple (`linear-gradient(90deg, #E8341B, #C700FF)`). Never on text. Red to Violet to Black is retired.
- **Buttons:** Primary is Basis Blue with a white Inter Medium label and an arrow. Secondary is white with a Basis Blue label. 8 px corners (6pt in slides), 8 by 16 px padding, no shadow. No dark button.
- **Imagery:** Abstract 3D glass and light, blue-dominant with coral or pink contrast. Hexagons may appear inside the imagery, but never as bullets or list markers. Four reference images are in `assets/imagery/`. Confirm rights before external use.
- **Voice:** Two voices. Employee Brand for HR, culture, and recruiting. Business Brand for everything about the product, customers, news, and PR.

## Design team direction (December 2026)

The Basis brand design team set these rules after the guidelines were published. They apply to all materials (slides, docs, web pages, emails, social, print, and HTML or React artifacts) and override any older habit or example that conflicts with them.

1. **Light mode.** Backgrounds are white `#FFFFFF`, with Lightest grey `#EEEEEE` as the alternate. Do not use BlueBlack `#0A0D10` or any other dark color as a page, slide, or section background. BlueBlack is the text color.
2. **Balance the white with color.** Every page or slide should carry visible brand color, not only black text on white. Use the approved gradients as shape fills (a panel, a callout, a card, a hero block) and Basis Blue for text accents, so the gradients and color balance the white. Text on a gradient is white, and the logo over a gradient is the white version.
3. **No hexagon bullets.** Never use hexagons as bullets, list markers, or step markers. Use standard round bullets (Basis Blue is fine), numbers such as 01, 02, 03 in Basis Blue, or plain uppercase labels. The B-Hex logo rules are unchanged.
4. **Rounded boxes, used sparingly.** Every box has rounded corners from the Figma scale: radius/24 (24 px, 18pt) for cards, panels, callouts, and image frames; radius/08 (8 px, 6pt) for buttons, inputs, and small boxes. A container nested inside another steps down one size: 24, 16, 08, 04 px (18, 12, 6, 3pt). In CSS use `--radius-24` and friends. Panels that bleed off the edge of the page or slide are backgrounds, not boxes, and keep square edges. In PowerPoint the corner radius scales with the shape's size, so set it after the shape has its final size and check it again after resizing. Keep boxes to a minimum: never stack boxes on boxes or put a whole layout on cards.
5. **Imagery as a faded background.** Use imagery only as one image fading in from a single corner of a white page: `soft-gradient-blur` or `glass-ribbons`, 45 percent opacity at the corner, smoothly faded to pure white by 42 percent of the width, bottom-left by default (pick the corner with the least text). Make it with `scripts/faded_background.py` (below). Do not put full-strength imagery behind a whole page, or text directly on unfaded imagery.

## Website design system (from Figma)

The Figma file "Basis Website Design System" is the source of truth for the whole brand. Full rules and component specs are in `references/website-design-system.md`.

**When it applies:** everywhere. The px values are built for screens. For slides, documents, and print, convert at 0.75 pt per px. That includes type: there is no separate font for editable files.

**Key values:**
- **Color:** the three brand colors at 500 in full 50 to 900 scales (Blue, Red, Purple, BlueBlack, Marigold). BlueBlack `#0A0D10` is the dark text and UI color. Neutrals from White to Darkest. Status colors: Success `#12A150`, Warning `#FFBF3D`, Error `#E8341B`, Info `#0158FF`, each with Subtle and Strong versions. Gradients: BluePurple and RedPurple only.
- **Type:** Inter, with H1 in Inter Tight. Display 96, H1 64, H2 48, H3 40 (Semi Bold), H4 32, H5 24, H6 20 (Medium). Tagline 16 Semi Bold, uppercase, 10% tracking. Body XL 20, L 18, M 16, S 14, XS 12 at 150% line height. Headings in sentence case.
- **Spacing:** 0, 4, then steps of 8 up to 200.
- **Radius:** 4, 8, 16, 24 px. Nested containers step down one size each level (24 > 16 > 08 > 04). Buttons and inputs use 8.
- **Grid:** desktop 12 columns, 32 px gutters, 64 px margins. Mobile 4 columns, 20 px gutters, 20 px margins.
- **Shadows:** xxsmall to xxlarge, plus Fan Cards for fanned card stacks.
- **Components:** text, password, and search inputs, textarea, select, checkbox, radio, toggle, button (Primary blue, Secondary white), and link. Inputs are 48 px tall with an 8 px radius, a `#AAAAAA` border, a BlueBlack border on hover, a 2 px Basis Blue border on focus, and a Red border with a red message on error.

Use the `--web-*` variables in `assets/tokens/website.css` instead of typing values. Do not invent components that are not in the reference. Say so and suggest asking Lilia (Brand Design). Where Figma and older material differ, Figma wins. The changes are listed at the end of Part 1 of the reference.

## Logo assets and the logo script

Bundled files in `assets/logos/`:

| File | What it is |
|---|---|
| `basis-wordmark-dark.svg` | Full Basis wordmark with registered mark, dark fill |
| `b-hex-solid.svg` | Solid hexagon B |
| `b-hex-outline.svg` | Outline hexagon B |

Generate the correct variant for a background:

```bash
python scripts/logo.py --logo wordmark --on dark  --out basis-logo-white.svg
python scripts/logo.py --logo wordmark --on light --out basis-logo-black.png --width-in 2
python scripts/logo.py --logo bhex-solid --on dark --out bhex-white.png --width-in 0.5
```

- `--logo` is one of `wordmark`, `bhex-solid`, `bhex-outline`.
- `--on dark` produces the all-white version. `--on light` produces the all-black version.
- Output type follows the file extension (`.svg` or `.png`). PNG needs `cairosvg` (`pip install cairosvg`).
- `--width-in` sets the PNG width in inches (at `--dpi`, default 300) and warns if the wordmark is under the 0.78 inch minimum.
- `--clear-space` adds the 0.075 inch minimum clear space around the logo as transparent padding.

## Faded imagery backgrounds

```bash
python scripts/faded_background.py assets/imagery/soft-gradient-blur.jpg --out bg.jpg                  # 16:9, bottom-left, standard settings
python scripts/faded_background.py assets/imagery/glass-ribbons.jpg --corner top-right --out bg.jpg
python scripts/faded_background.py assets/imagery/glass-ribbons.jpg --size 2550 3300 --out letter.jpg  # US Letter at 300 ppi
python scripts/faded_background.py bg-source.jpg --out bg.jpg --check-text 0.05 0.92 0.05 0.04         # contrast for small text in that box
```

Defaults are the standard (45 percent at the corner, fade by 42 percent of the width). Change them only if the user asks. Ready-made 16:9 files built from the full-size originals are in the brand repo's `imagery/backgrounds/`. Use those when you have them. In PowerPoint, set the result as the layout background so it cannot drift. On the web, use it as the page `background-image` on white.

If the background is a mid-tone, a gradient, or a photo, do not guess. Run the contrast check on the area under the logo:

```bash
python scripts/check_contrast.py background.jpg --box 0.05 0.05 0.25 0.1   # x y w h as fractions of the image
python scripts/check_contrast.py background.jpg --grid                     # map of safe zones
```

It reports whether the black logo, the white logo, or neither is readable there, using worst-case pixels. If neither works, move the logo to a calmer area or put it on a solid panel. The guidelines only define "dark" and "light", and they set no contrast threshold, so say that the 4.5 target is a practical check, not a brand rule.

## What the guidelines do not cover

Do not invent rules for these. Use sensible defaults, say that the guideline is silent, and suggest the user check with Lilia (Brand Design):

- Gradient angles beyond the two Figma recipes
- Photography of people, illustration style, and the usage rights of the imagery
- Grids and type sizes for slides and print (the web values are in `references/website-design-system.md`)
- Components that are not in the Figma file yet, such as navigation, cards, and modals
- Color proportions and approved color pairings
- Contrast and accessibility thresholds
- Icon style, charts, and data visualization
- Co-branding and partner logos
- Taglines and legal copy rules for the registered mark

The full logo library lives on the company Intranet in the Branding & Design section. This skill only has the three files above.

Brand questions, asset requests, and exceptions go straight to Lilia (Brand Design), not Design Office Hours or GitHub issues. When you point someone to a person, name Lilia.
