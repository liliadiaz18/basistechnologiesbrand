# Basis Technologies Brand Guidelines (2026)

The single source of truth for the Basis brand: rules, assets, design tokens, and the Claude skills that apply them.

**Questions, asset requests, or exceptions?** Go straight to Lilia (Brand Design).

## Quick reference

| | |
|---|---|
| **Source of truth** | The Figma file Basis Website Design System. Where it differs from older material, Figma wins. |
| **Main colors** | Basis Blue `#0158FF` · Ultra Violet `#C700FF` · Crimson Red `#E8341B`, each with a 50 to 900 scale |
| **Supporting** | BlueBlack `#0A0D10` (text) · Marigold `#FFBF3D` · Light Blue `#E6EEFF` · Lightest grey `#EEEEEE` · neutrals and status colors |
| **Type (everything, including PowerPoint and Word)** | Inter (H1 in Inter Tight): Semi Bold Display to H3, Medium H4 to H6, Regular body, uppercase Semi Bold tagline |
| **PowerPoint** | Start from the [template](templates). Figma type scale and 12-column grid at 0.75 pt per px. See [Presentations](guidelines/presentations.md). |
| **Logo** | White on dark, black on light. Min width 0.78 in. Clear space 0.075 in. |
| **Look** | Light mode with gradient accents. Corners on the 4/8/16/24 px scale (24 for cards, 8 for buttons), stepping down when nested. No hexagon bullets. |
| **Imagery** | A faded corner on white, not a full-bleed photo. Ready-made files in `imagery/backgrounds/`. |
| **Voice** | Employee Brand for HR, culture, recruiting. Business Brand for everything else. |
| **Spacing and grid** | 8 px spacing steps. 12-column desktop grid, 4-column mobile grid. See [Website Design System](guidelines/website-design-system.md). |

## What's in this repo

| Folder | What it holds |
|---|---|
| [`guidelines/`](guidelines) | The written rules, one file per topic. Start here. |
| [`tokens/`](tokens) | Core brand tokens in `tokens.json` and `tokens.css`. Every Figma value (scales, type, spacing, radii, shadows) in `website.json` and `website.css`. |
| [`logos/`](logos) | Wordmark and B-Hex in black and white SVG. Originals in `logos/source/`. |
| [`fonts/`](fonts) | Inter (Light to ExtraBold) and Inter Tight (Light to ExtraBold), with licenses |
| [`templates/`](templates) | The PowerPoint template (`.potx` and `.pptx`), built from the Figma design system |
| [`figma/`](figma) | SVG exports of the website components and screenshots of the Figma reference sheets |
| [`imagery/`](imagery) | Inspiration imagery, the color roles and gradients sheet, and ready-made faded backgrounds in `imagery/backgrounds/` |
| [`skills/`](skills) | Claude skills that apply these guidelines |
| [`archive/`](archive) | The original guideline PDFs |

## Guidelines

1. [Mission and Vision](guidelines/mission-vision.md)
2. [11 Founding Principles](guidelines/founding-principles.md)
3. [Voice](guidelines/voice.md)
4. [Color](guidelines/color.md): palette, tints, roles, gradients, buttons
5. [Typography](guidelines/typography.md)
6. [Logo and B-Hex](guidelines/logo.md)
7. [Imagery](guidelines/imagery.md)
8. [Design Direction (December 2026)](guidelines/design-direction.md): light mode, color balance, rounded corners on the Figma scale, faded imagery backgrounds
9. [Website Design System](guidelines/website-design-system.md): the Figma source of truth for color scales, type scale, spacing, radii, grid, shadows
10. [Website Components](guidelines/website-components.md): inputs, select, checkbox, radio, toggle, button, link (from Figma)
11. [Presentations](guidelines/presentations.md): PowerPoint rules from the Figma design system, and the template
12. [Gaps and Open Questions](guidelines/gaps-and-open-questions.md)

## Using the Claude skills

Four skills let Claude make and check Basis work on brand:

| Skill | What it does |
|---|---|
| `basis-brand-foundation` | Brand rules and assets. Other skills build on it. |
| `basis-brand-review` | Checks a file, screenshot, or draft against the guidelines |
| `basis-brand-voice` | Writes or rewrites copy in the right Basis voice |
| `basis-deck` | Builds on-brand PowerPoint decks |

**To install:** go to the [Releases](../../releases) page, download the `.skill` files, and upload them in Claude's Skills settings. Install `basis-brand-foundation` first. Details in [`skills/README.md`](skills/README.md).

## Using the tokens in code

```html
<link rel="stylesheet" href="tokens/tokens.css">
<style>
  .cta { background: var(--basis-blue); color: #fff; font-family: var(--font-web); }
  .hero { background: var(--gradient-blue-purple); border-radius: var(--radius-24); }
</style>
```

For website builds, use the Figma-based tokens:

```html
<link rel="stylesheet" href="tokens/website.css">
<style>
  .btn-primary { background: var(--web-color-primary-blue); color: #fff; border-radius: var(--web-radius-08);
                 padding: var(--web-spacing-8) var(--web-spacing-16); font: 500 16px/1.5 var(--web-font); }
  .card { border-radius: var(--web-radius-24); box-shadow: var(--web-shadow-medium); }
</style>
```

## Fonts and licensing

Inter and Inter Tight are free Google Fonts (SIL Open Font License) and are included in six weights each. They are the only brand fonts, for every medium. Install them before using the PowerPoint template; in PowerPoint they show as Inter 24pt and Inter Tight.

Imagery rights for external use are not confirmed. See [imagery.md](guidelines/imagery.md).

## Making changes

1. Update the relevant file in `guidelines/`.
2. If a color, gradient, or font changed, update `tokens/tokens.json` and `tokens/tokens.css`. For website design system changes, update the Figma file first, then `guidelines/website-*.md`, `tokens/website.json`, `tokens/website.css`, and the exports in `figma/`.
3. If a skill depends on the change, update it in `skills/`.
4. Add an entry to [CHANGELOG.md](CHANGELOG.md) and open a pull request.

Publishing a new release (for example `v2026.2`) rebuilds the `.skill` files automatically.
