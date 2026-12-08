---
name: "basis-brand-foundation"
description: Basis Technologies brand rules and approved assets, including gradients, color roles, buttons, and imagery direction. Use this skill whenever someone is making, editing, or asking about anything that should look or sound like Basis, including slides, docs, web pages, emails, social posts, flyers, event materials, or HTML/React artifacts. Covers the color palette and hex codes, Inter and Franklin Gothic typography, logo and B-Hex usage rules (white vs black, minimum size, clear space, what not to do), Basis voice, mission, vision, and the 11 Founding Principles. Also use it when the user asks for the Basis logo, a logo in white or black, brand colors, brand fonts, "is this on brand", or "what font/color should I use", even if they never say "brand guidelines".
---

# Basis Brand Foundation

This skill is the source of truth for the 2026 Basis Brand Guidelines. Everything here comes from the guideline files in the brand repo. Use only the assets bundled in this skill. Do not substitute outside logos, fonts, colors, or imagery.

## How to use this skill

1. Read `references/brand-reference.md` before producing or judging any Basis-branded work. It is short and holds every rule, hex code, and font decision.
2. For anything with gradients, backgrounds, buttons, color roles, or imagery, also read `references/color-roles-gradients-imagery.md`.
3. For logo files, run `scripts/logo.py` (see below) instead of hand-editing SVGs.
4. For fonts, use the files in `assets/fonts/` or the system font named in the reference. See the font table in the reference.
5. For writing, also follow the `basis-brand-voice` skill if it is available. Otherwise use the voice section of the reference.
6. For a review of finished work, use the `basis-brand-review` skill if it is available.

## The rules that matter most

- **Colors:** Basis Blue `#0158FF`, Ultra Violet `#C700FF`, Crimson Red `#E8341B`. Supporting: Light Blue `#E6EEFF`, Grey `#F0F0F0`, Dark Anchor `#292521`, Black `#000514`. Tints of the main colors are allowed at 80, 60, 40, and 20 percent.
- **Fonts:** Inter (Regular body, Semibold headlines and labels) for web and marketing collateral. Franklin Gothic (Book body, Medium headlines and labels) for editable collateral such as Word and PowerPoint files others will edit.
- **Logo:** All white over dark backgrounds or photos. All black over light backgrounds or photos. Never recolor, skew, stretch, or pair it with capital-letter text such as a tagline.
- **B-Hex:** Sparingly, as an alternate to the full logo. Black on light, white on dark. Never recolored, never modified, never next to the full Basis logo.
- **Roles:** Blue for text accents and CTAs. Violet and Red as highlights and object accents. Grey for alternate backgrounds. Dark Anchor for nav and footer. Light Blue selectively.
- **Gradients:** Only three, all shape fills: Blue to Violet, Red to Violet, Red to Violet to Black, using the exact palette stops. Never on text.
- **Imagery:** Abstract 3D glass and light, blue-dominant with coral or pink contrast. Hexagons may appear inside the imagery, but never as bullets or list markers. Four reference images are in `assets/imagery/`. Confirm rights before external use.
- **Voice:** Two voices. Employee Brand for HR, culture, and recruiting. Business Brand for everything about the product, customers, news, and PR.

## Design team direction (December 2026)

The Basis brand design team set these rules after the guidelines were published. They apply to all materials (slides, docs, web pages, emails, social, print, and HTML or React artifacts) and override any older habit or example that conflicts with them.

1. **Light mode.** Backgrounds are white `#FFFFFF`, with Grey `#F0F0F0` as the alternate. Do not use Black `#000514`, Dark Anchor `#292521`, or any other dark color as a page, slide, or section background. Black stays in use for headline text, and Dark Anchor for body text.
2. **Balance the white with color.** Every page or slide should carry visible brand color, not only black text on white. Use the approved gradients as shape fills (a panel, a callout, a card, a hero block) and Basis Blue for text accents, so the gradients and color balance the white. Text on a gradient is white, and the logo over a gradient is the white version.
3. **No hexagon bullets.** Never use hexagons as bullets, list markers, or step markers. Use standard round bullets (Basis Blue is fine), numbers such as 01, 02, 03 in Basis Blue, or plain uppercase labels. The B-Hex logo rules are unchanged.
4. **Rounded boxes, used sparingly.** Every box has 10pt rounded corners: filled shapes, panels, cards, callouts, buttons, and image frames (10pt is about 0.139 inch, 3.5 mm, or 13 px at 96 ppi, and `border-radius: 10pt` in CSS). Panels that bleed off the edge of the page or slide are backgrounds, not boxes, and keep square edges. In PowerPoint the corner radius scales with the shape's size, so set it after the shape has its final size and check it again after resizing. Keep boxes to a minimum: never stack boxes on boxes or put a whole layout on cards.
5. **Imagery as a faded background.** Use imagery only as one image fading in from a single corner of a white page: `soft-gradient-blur` or `glass-ribbons`, 45 percent opacity at the corner, smoothly faded to pure white by 42 percent of the width, bottom-left by default (pick the corner with the least text). Make it with `scripts/faded_background.py` (below). Do not put full-strength imagery behind a whole page, or text directly on unfaded imagery.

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

- Gradient angles and stop positions beyond the three supplied recipes
- Photography of people, illustration style, and the usage rights of the imagery
- Button size and shadow values (the corner radius is 10pt, see Design team direction)
- Grid, layout, margins, and type sizes
- Color proportions and approved color pairings
- Contrast and accessibility thresholds
- Icon style, charts, and data visualization
- Co-branding and partner logos
- Taglines and legal copy rules for the registered mark

The full logo library lives on the company Intranet in the Branding & Design section. This skill only has the three files above.

Brand questions, asset requests, and exceptions go straight to Lilia (Brand Design), not Design Office Hours or GitHub issues. When you point someone to a person, name Lilia.
