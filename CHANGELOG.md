# Changelog

## v2026.4 (unreleased)

- **Franklin Gothic is retired** (Lilia, December 2026). Inter, with Inter Tight for H1, is the only brand typeface, including PowerPoint and Word. Removed it from `typography.md`, `website-design-system.md`, the README, `tokens.json` (`font.editable` now points to `font.presentation`), `tokens.css` (`--font-editable` is an alias of `--font-web`), and all skills. `audit_file.py` no longer approves Franklin Gothic.
- Added [Presentations](guidelines/presentations.md): PowerPoint rules taken from the Figma website design system on a 1280 x 720 px frame (0.75 pt per px): fonts as named in PowerPoint, the converted type scale, the 12-column grid, color roles, corner radii, buttons, and layouts.
- Added [`templates/`](templates): the Basis 2026 PowerPoint template (`.potx` and `.pptx`) with 20 layouts, rebuilt from the 2021 template in the new brand. It uses only assets from this repo.
- Updated `basis-deck` with the Figma type scale, grid, and fonts; `basis-brand-foundation` and `basis-brand-review` now apply Inter to editable files.
- Slide type sizes and slide grids are no longer open questions.

## v2026.2 (unreleased)

- Added the website design system from the Figma file "Basis Website Design System" (Styles & Components page), read-only:
  - [`guidelines/website-design-system.md`](guidelines/website-design-system.md): color scales, neutrals, status colors, gradients, type scale, spacing, corner radii and nesting, layout grids, shadows, and glass effects.
  - [`guidelines/website-components.md`](guidelines/website-components.md): specs for text, password, and search inputs, textarea, select, checkbox, radio, toggle, button, and link.
  - [`tokens/website.json`](tokens/website.json) and [`tokens/website.css`](tokens/website.css) with `--web-*` variables.
  - [`figma/`](figma): SVG exports of every component set and PNG screenshots of the reference sheets.
- **Figma is now the source of truth.** Where the Figma file differs from the 2026 guideline PDFs, Figma wins for all materials (Lilia, December 2026):
  - BlueBlack `#0A0D10` replaces Black `#000514` and Dark Anchor `#292521` for all text, nav, and footer. Lightest grey `#EEEEEE` replaces Grey `#F0F0F0` as the alternate background.
  - Marigold, the full 50 to 900 scales, the neutrals, and the status colors are approved.
  - Corners follow the 4, 8, 16, 24 px scale (3, 6, 12, 18pt), stepping down when nested. This replaces 10pt on every box.
  - Buttons follow the Figma component: Basis Blue Primary or white Secondary, 8 px corners, Inter Medium, no shadow. The dark button is gone.
  - H1 is Inter Tight. Inter headings use the Figma weights (Semi Bold to H3, Medium H4 to H6).
  - Two gradients only: Blue to Purple and Red to Purple. Red to Violet to Black is retired.
  - Added Inter Light, Medium, Bold, and ExtraBold and Inter Tight (six weights) to `fonts/` and the foundation skill's `assets/fonts/`, with OFL licenses. The new Inter files are static 24pt instances made from the Google Fonts variable font, to match the existing Inter files.
  - Updated `color.md`, `typography.md`, `design-direction.md`, the open questions, `tokens.json`, and `tokens.css` (old token names kept as aliases).
  - Updated `basis-brand-foundation`, `basis-brand-review`, and `basis-deck`. `audit_file.py` accepts the full Figma palette, flags retired colors as tidy-ups, and approves only the two gradients. `faded_background.py --check-text` now checks BlueBlack text.
- Added [Design Direction (December 2026)](guidelines/design-direction.md): light mode with no dark backgrounds, brand color and gradients to balance the white, no hexagon bullets, 10pt rounded corners on every box, and boxes used sparingly.
- Made the faded imagery background the standard: one image (`soft-gradient-blur` or `glass-ribbons`) fading in from a single corner of a white page, at 45 percent opacity at the corner and faded to white by 42 percent of the width.
- Added `imagery/backgrounds/`, eight ready-made 16:9 faded backgrounds (both images, all four corners) built from the full-size originals.
- Added `scripts/faded_background.py` to `basis-brand-foundation` for other sizes and corners, with a contrast check for small text.
- Added the `--radius-box` token (10pt) and the background and faded-imagery settings to `tokens/`.
- Updated `color.md` (10pt button corners, light backgrounds), `imagery.md`, the README, and the open questions.
- Brand questions, asset requests, and exceptions now go straight to Lilia (Brand Design), not Design Office Hours or GitHub issues. Removed the asset request and brand question issue templates, and the skills now name Lilia wherever they send someone for an answer.
- Updated `basis-brand-foundation`, `basis-deck`, and `basis-brand-review` with the new rules. `basis-deck` now builds light-mode decks with gradient panels and faded imagery, and no longer has a dark and light slide mix.
- Removed the unused `skills/basis-deck/assets/` folder (old dark backgrounds and logo PNGs). The skill already used the foundation skill's assets.

## v2026.1 (December 2026)

- Restructured the repo into `guidelines/`, `tokens/`, `logos/`, `fonts/`, `imagery/`, `skills/`, and `archive/`.
- Wrote every guideline PDF out as Markdown in `guidelines/`. The PDFs moved to `archive/`.
- Added design tokens (`tokens/tokens.json`, `tokens/tokens.css`) with calculated tints for the three main colors.
- Added black and white SVGs of the wordmark, solid B-Hex, and outline B-Hex. Originals kept in `logos/source/`.
- Renamed the inspiration imagery from "Untitled (79/81/82/84)" to descriptive names.
- Added all four Claude skills (`basis-brand-foundation`, `basis-brand-review`, `basis-brand-voice`, `basis-deck`) and a workflow that packages them as `.skill` files on each release.
- Added issue templates for asset requests and brand questions.
- Logged open questions in `guidelines/gaps-and-open-questions.md`.
