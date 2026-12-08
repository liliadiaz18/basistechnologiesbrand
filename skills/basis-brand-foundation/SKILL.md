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
- **Imagery:** Abstract 3D glass and light, blue-dominant with coral or pink contrast, hexagon motif welcome. Four reference images are in `assets/imagery/`. Confirm rights before external use.
- **Voice:** Two voices. Employee Brand for HR, culture, and recruiting. Business Brand for everything about the product, customers, news, and PR.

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

If the background is a mid-tone, a gradient, or a photo, do not guess. Run the contrast check on the area under the logo:

```bash
python scripts/check_contrast.py background.jpg --box 0.05 0.05 0.25 0.1   # x y w h as fractions of the image
python scripts/check_contrast.py background.jpg --grid                     # map of safe zones
```

It reports whether the black logo, the white logo, or neither is readable there, using worst-case pixels. If neither works, move the logo to a calmer area or put it on a solid panel. The guidelines only define "dark" and "light", and they set no contrast threshold, so say that the 4.5 target is a practical check, not a brand rule.

## What the guidelines do not cover

Do not invent rules for these. Use sensible defaults, say that the guideline is silent, and suggest the user check with the brand design team:

- Gradient angles and stop positions beyond the three supplied recipes
- Photography of people, illustration style, and the usage rights of the imagery
- Button size, radius, and shadow values
- Grid, layout, margins, and type sizes
- Color proportions and approved color pairings
- Contrast and accessibility thresholds
- Icon style, charts, and data visualization
- Co-branding and partner logos
- Taglines and legal copy rules for the registered mark

The full logo library lives on the company Intranet in the Branding & Design section. This skill only has the three files above.
