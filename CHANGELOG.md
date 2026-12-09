# Changelog

## v2026.2 (unreleased)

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
