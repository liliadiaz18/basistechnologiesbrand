# Color Roles, Gradients, Buttons, and Imagery

Contents: Color roles, Gradients, Buttons, Logo over gradients and imagery, Imagery direction, Open questions

Source: `imagery/color-roles-and-gradients-sheet.jpg` in the brand repo (also saved here as `color-roles-and-gradients-reference.jpg`) and the four imagery files in `assets/imagery/`. Items marked **(inferred)** are patterns read from the images, not written rules. Present them as guidance, not as official policy.

## Color roles

The Figma file "Basis Website Design System" is the source of truth and wins where it differs from the color sheet (Lilia, December 2026).

| Color | Hex | Role |
|---|---|---|
| Basis Blue | `#0158FF` | Text accent color, CTA, object accent color |
| Ultra Violet | `#C700FF` | Visual highlight, object accent color |
| Crimson Red | `#E8341B` | Visual highlight, object accent color |
| BlueBlack | `#0A0D10` | Headlines, body text, nav, footer, dark UI |
| Marigold | `#FFBF3D` | Supporting accent, warning color |
| Light Blue | `#E6EEFF` | Object accent color (selective use), info background |
| Lightest grey | `#EEEEEE` | Alternate background color, dividers |

Practical reading:
- Blue carries text accents, links, and calls to action.
- Violet and Red are highlights and decorative objects. Use them for emphasis shapes, not for body text.
- Light Blue is for selective accent surfaces, not a default background. Use Lightest grey for an alternate page background.
- BlueBlack is the text color and anchors navigation and footers. Per the design direction (light mode), never use it or any dark color as a background.
- Status colors (success, warning, error, info) are only for status messages. Values are in `website-design-system.md`.
- Retired: Black `#000514`, Dark Anchor `#292521`, Grey `#F0F0F0`. Replace them with BlueBlack and Lightest grey.

## Gradients

Two gradients, both Figma paint styles. The older Red to Violet to Black gradient is retired because it is not in the Figma file.

| Name | Figma style | Stops | CSS |
|---|---|---|---|
| Blue to Purple | Gradient/BluePurple | `#0158FF` to `#C700FF` | `linear-gradient(168.89deg, #0158FF 7.71%, #C700FF 99.26%)` |
| Red to Purple | Gradient/RedPurple | `#E8341B` to `#C700FF` | `linear-gradient(90deg, #E8341B, #C700FF)` |

CSS tokens:

```css
:root {
  --gradient-blue-purple: linear-gradient(168.89deg, #0158FF 7.71%, #C700FF 99.26%);
  --gradient-red-purple: linear-gradient(90deg, #E8341B, #C700FF);
}
```

Rules and guidance:
- Use only these two, with these exact stops. Do not add other colors to a gradient, and do not invent new pairings.
- They are shape fills. Do not use them as text color.
- Blue to Purple runs at about 169 degrees with stops at 8 and 99 percent. Red to Purple runs left to right. Direction can be flipped or rotated to suit the layout.
- For PowerPoint, use a linear gradient with the same stops. For Blue to Purple, set the angle to about 79 degrees in PowerPoint terms (near-vertical, top-left to bottom-right) or render the CSS as a PNG.

## Buttons

Buttons follow the Figma `Form / Button` component (details in `website-design-system.md`, Part 2):
- **Primary:** Basis Blue `#0158FF` fill, white Inter Medium 16 px label, arrow icon after the label.
- **Secondary:** white fill, Basis Blue Inter Medium 16 px label, arrow icon.
- Corners 8 px (6pt in slides and print), padding 8 by 16 px, no shadow. Disabled is 40 percent opacity.
- There is no dark button. The older dark "Contact Us" button and its color question are settled by Figma.

## Logo over gradients and imagery

- Blue, violet, red, and dark gradients, and dark imagery: use the all-white logo.
- Light gradients, light tints, and light imagery: use the all-black logo.
- For any photo or image, check the exact area under the logo with `scripts/check_contrast.py` instead of judging by eye.
- Mixed or mid-tone imagery: pick the version with better contrast, and say which you chose. Keep the logo over a calm, low-detail area of the image. **(inferred)**
- Never place the logo over busy detail where its edges get lost.

## Imagery direction

Bundled in `assets/imagery/`:

| File | What it shows | Where a logo or text is readable (measured, 4x4 grid, top to bottom) |
|---|---|---|
| `glass-hexagon-grid.jpg` | Translucent glass hexagon grid over soft blue, pink, and peach color fields. Echoes the B-Hex. | Black only, right side and bottom. Left and center are unsafe. Grid: `B . . B / . . B B / . . B B / . B B B` |
| `glass-ribbons.jpg` | Flowing translucent glass ribbons over blue with coral and orange light. | Black almost everywhere except the four corners. Grid: `. B B . / B B B B / B B B B / . B B .` |
| `glass-sphere.jpg` | Concentric glass spheres in blue with a warm coral glow. | White on the left middle rows, black on the right. Center is unsafe. Grid: `. . . B / W . B B / W . B B / . . . B` |
| `soft-gradient-blur.jpg` | Soft blurred blue, cyan, and pink color fields, no objects. | Mostly unsafe for either color. Use it as a text-free background, or put the logo on a solid panel. Grid: `B . . B / . B . . / . . . . / . . . .` |

`B` = black logo or text passes, `W` = white passes, `.` = neither passes (worst-case contrast of at least 4.5, measured on the darkest or lightest 10 percent of pixels in that zone). These maps were measured on the compressed copies in this skill. Run the check again on the originals if exact placement matters.

Do not decide logo color from how an image looks overall. These images mix dark blue blobs with light areas, so an image that looks light can still fail where the logo sits. Run the contrast check:

```bash
python scripts/check_contrast.py assets/imagery/glass-hexagon-grid.jpg --grid
python scripts/check_contrast.py photo.jpg --box 0.05 0.05 0.3 0.12   # x y w h as fractions
```

The contrast threshold (4.5) is a common text readability target. The brand guidelines do not set one, so treat the result as a practical check and not a brand rule.

Resolution: `glass-hexagon-grid.jpg` and `glass-sphere.jpg` are only 592 px wide in the repo. They look soft when stretched across a full slide or web hero. Ask for larger originals before using them full-bleed.

Shared direction **(inferred, not an official rule)**:
- Abstract, 3D-rendered glass and light. Translucent, refractive surfaces rather than flat vector art.
- Blue-dominant, with warm coral, pink, or orange as the contrast. Cyan appears as a glow.
- Soft focus and gradient blur in the background, a crisp glass subject in front.
- Hexagons are a recurring motif inside the imagery and echo the B-Hex. They are never used as bullets or list markers (design team direction, December 2026).
- No people, no stock-style scenes, and no text inside the imagery.

Notes on color:
- The imagery contains colors outside the palette (cyan, pink, coral, orange). That is acceptable inside these images. Do not pull those colors into UI, text, charts, or shape fills. Stay with the palette hex codes.

How to use:
- As a background, use the faded-corner treatment in `SKILL.md` (design team direction, December 2026), made with `scripts/faded_background.py`. Full-bleed imagery behind a whole page is no longer the default.
- These were supplied as inspiration imagery. Treat them first as the visual direction to match, and use them as backgrounds, hero images, or slide and cover art for internal and draft work.
- Their usage rights and approval for external or published use are not stated. Before anything goes outside the company, tell the person to confirm with Lilia (Brand Design) that the images are cleared.
- Place type and logo over calm areas. Do not crop, recolor, stretch, or overlay another gradient on them without a reason.
- Do not generate or source other imagery and present it as official. If someone needs more, point them to Lilia (Brand Design).
- Files are compressed for the skill. For print or full-size use, point people to the originals in the brand repo's `imagery/` folder.

## Open questions for Lilia (Brand Design)

- Is the glass and light imagery cleared for external use, or inspiration only?
- Are there approved overlays or scrims for text over imagery?
