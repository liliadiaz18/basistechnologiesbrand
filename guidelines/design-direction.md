# Design Direction (December 2026)

Source: Basis Brand Design. These rules came after the 2026 guideline PDFs and apply to all materials: slides, documents, web pages, emails, social, print, and anything Claude builds. Where an older example or habit conflicts with them, these win.

## 1. Light mode

- Backgrounds are white `#FFFFFF`. Grey `#F0F0F0` is the alternate.
- Do not use Black `#000514`, Dark Anchor `#292521`, or any other dark color as a page, slide, or section background.
- Black stays the headline color. Dark Anchor stays the body text color.

## 2. Balance the white with color

- Every page or slide carries visible brand color, not only black text on white.
- Use the approved [gradients](color.md#gradients) as shape fills: a panel, a callout, a card, or a hero block. Use Basis Blue for text accents, labels, numbers, and bullets.
- Text on a gradient is white, and the logo over a gradient is the white version.

## 3. No hexagon bullets

- Never use hexagons as bullets, list markers, or step markers.
- Use standard round bullets (Basis Blue is fine), numbers such as 01, 02, 03 in Basis Blue, or uppercase labels.
- The [B-Hex logo](logo.md) rules are unchanged, and hexagons inside the [imagery](imagery.md) are fine.

## 4. Boxes have 10pt rounded corners

- Every box has a 10pt corner radius: filled shapes, panels, cards, callouts, buttons, and image frames.
- 10pt is about 0.139 in, 3.5 mm, or 13 px at 96 ppi. In CSS use `border-radius: 10pt` or the `--radius-box` token.
- Panels that bleed off the edge of the page or slide are backgrounds, not boxes, so they keep square edges.
- PowerPoint stores the radius relative to the shape's size. Set it once the shape is at its final size, and check it again after resizing.
- Keep boxes to a minimum. Do not stack boxes on boxes or put the whole layout on cards. Most text sits directly on the white background.

## 5. Imagery as a faded background

Imagery shows up as a subtle background: one brand image fading in from a single corner of a white page. This is the standard background treatment.

| Setting | Standard |
|---|---|
| Images | `soft-gradient-blur` or `glass-ribbons`. The other two are too small for a background. |
| Corner | One corner per page, the one with the least text. Bottom-left by default. |
| Strength | 45 percent opacity at the corner |
| Fade | Smooth fall-off to pure white by 42 percent of the page width |
| Everything else | Pure white |

- Ready-made 16:9 backgrounds for both images and all four corners are in [`imagery/backgrounds/`](../imagery/backgrounds).
- For other sizes, run `skills/basis-brand-foundation/scripts/faded_background.py`. For example: `python faded_background.py imagery/glass-ribbons.png --size 2550 3300 --out letter.jpg` gives US Letter at 300 ppi.
- The fade is part of the background image, so it cannot drift in an editor. In PowerPoint, set it as the layout background.
- Keep headlines, the logo, and key numbers off the strongest part of the fade. Small text such as a page number can sit in the corner only if it passes the script's `--check-text` contrast check.
- Do not put a full-strength image behind the whole page, place text directly on unfaded imagery, or put content on boxes over an image.
- One faded corner per page. Gradient panels and boxes can sit on the same page.
- Imagery rights for external use are still unconfirmed. See [imagery.md](imagery.md).
