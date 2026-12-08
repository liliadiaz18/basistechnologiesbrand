# Basis Technologies Brand Guidelines (2026)

The single source of truth for the Basis brand: rules, assets, design tokens, and the Claude skills that apply them.

**Questions?** Ask Lilia (Brand Design) or bring it to monthly Design Office Hours. You can also [open an issue](../../issues/new/choose).

## Quick reference

| | |
|---|---|
| **Main colors** | Basis Blue `#0158FF` · Ultra Violet `#C700FF` · Crimson Red `#E8341B` |
| **Supporting** | Light Blue `#E6EEFF` · Grey `#F0F0F0` · Dark Anchor `#292521` · Black `#000514` |
| **Web and marketing type** | Inter: Semibold headlines and labels, Regular body |
| **Editable files (Word, PowerPoint)** | Franklin Gothic: Medium headlines and labels, Book body |
| **Logo** | White on dark, black on light. Min width 0.78 in. Clear space 0.075 in. |
| **Look** | Light mode with gradient accents. Boxes have 10pt rounded corners. No hexagon bullets. |
| **Imagery** | A faded corner on white, not a full-bleed photo. Ready-made files in `imagery/backgrounds/`. |
| **Voice** | Employee Brand for HR, culture, recruiting. Business Brand for everything else. |

## What's in this repo

| Folder | What it holds |
|---|---|
| [`guidelines/`](guidelines) | The written rules, one file per topic. Start here. |
| [`tokens/`](tokens) | Colors, tints, gradients, and fonts as `tokens.json` and `tokens.css` for code |
| [`logos/`](logos) | Wordmark and B-Hex in black and white SVG. Originals in `logos/source/`. |
| [`fonts/`](fonts) | Inter Regular and SemiBold |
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
8. [Design Direction (December 2026)](guidelines/design-direction.md): light mode, color balance, 10pt corners, faded imagery backgrounds
9. [Gaps and Open Questions](guidelines/gaps-and-open-questions.md)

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
  .hero { background: var(--gradient-blue-violet); }
</style>
```

## Fonts and licensing

Inter is a free Google Font and is included. Franklin Gothic is licensed and ships with Microsoft Office, so it is not included here.

Imagery rights for external use are not confirmed. See [imagery.md](guidelines/imagery.md).

## Making changes

1. Update the relevant file in `guidelines/`.
2. If a color, gradient, or font changed, update `tokens/tokens.json` and `tokens/tokens.css`.
3. If a skill depends on the change, update it in `skills/`.
4. Add an entry to [CHANGELOG.md](CHANGELOG.md) and open a pull request.

Publishing a new release (for example `v2026.2`) rebuilds the `.skill` files automatically.
