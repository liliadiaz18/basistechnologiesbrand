# Color Roles, Gradients, Buttons, and Imagery

Contents: Color roles, Gradients, Buttons, Logo over gradients and imagery, Imagery direction, Open questions

Source: `imagery/color-roles-and-gradients-sheet.jpg` in the brand repo (also saved here as `color-roles-and-gradients-reference.jpg`) and the four imagery files in `assets/imagery/`. Items marked **(inferred)** are patterns read from the images, not written rules. Present them as guidance, not as official policy.

## Color roles

From the brand's color sheet:

| Color | Hex | Role on the sheet |
|---|---|---|
| Basis Blue | `#0158FF` | Text accent color, CTA, object accent color |
| Ultra Violet | `#C700FF` | Visual highlight, object accent color |
| Crimson Red | `#E8341B` | Visual highlight, object accent color |
| Light Blue | `#E6EEFF` | Object accent color (selective use) |
| Grey | `#F0F0F0` | Alternate background color |
| Dark Anchor | `#292521` | Nav, footer anchor, CTA button |
| Black | `#000514` | Labeled "Blacker-Black" |

Practical reading:
- Blue carries text accents, links, and calls to action.
- Violet and Red are highlights and decorative objects. Use them for emphasis shapes, not for body text.
- Light Blue is for selective accent surfaces, not a default background. Use Grey for an alternate page background.
- Dark Anchor anchors navigation and footers.
- The sheet gives no role for Black beyond its name. Use it for headline text. Per the design team's December 2026 direction (light mode), never use Black or any dark color as a background; see `SKILL.md`.

## Gradients

All three are labeled "Shape Fill" on the sheet. They run left to right in the sheet.

| Name | Stops | CSS |
|---|---|---|
| Blue to Violet | `#0158FF` to `#C700FF` | `linear-gradient(90deg, #0158FF, #C700FF)` |
| Red to Violet | `#E8341B` to `#C700FF` | `linear-gradient(90deg, #E8341B, #C700FF)` |
| Red to Violet to Black | `#E8341B`, `#C700FF`, `#000514` | `linear-gradient(90deg, #E8341B, #C700FF, #000514)` |

CSS tokens:

```css
:root {
  --gradient-blue-violet: linear-gradient(90deg, #0158FF, #C700FF);
  --gradient-red-violet: linear-gradient(90deg, #E8341B, #C700FF);
  --gradient-red-violet-black: linear-gradient(90deg, #E8341B, #C700FF, #000514);
}
```

Rules and guidance:
- Use only these three, with these exact stops. Do not add other colors to a gradient, and do not invent new pairings.
- They are shape fills. Do not use them as text color. **(inferred from the "Shape Fill" label)**
- The Logo Usage page shows a violet to red gradient behind a white logo. That is the Red to Violet gradient reversed. Direction can change to suit the layout. **(inferred)**
- Equal stop spacing is assumed. The sheet does not give positions or angles other than a horizontal run.
- For PowerPoint, use a linear gradient with the same stops at 0, 50, 100 percent (two-stop gradients at 0 and 100 percent).

## Buttons

The sheet shows two "Contact Us" buttons:
- **Dark button:** dark fill, white text.
- **Blue button:** Basis Blue `#0158FF` fill, white text.
- Both have 10pt rounded corners (design team direction, December 2026), a soft shadow, and sentence-case Inter Regular text. **(size and shadow are not specified)**

Discrepancy to be aware of: the sheet says Dark Anchor `#292521` is used for CTA buttons, but the dark button in the mock measures about `#0A0E11`, which is closer to the logo's charcoal fill. Default to the written palette (`#292521`) and mention the discrepancy if someone asks. Ask the brand design team which is intended before codifying it.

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
- Their usage rights and approval for external or published use are not stated. Before anything goes outside the company, tell the person to confirm with the brand design team that the images are cleared.
- Place type and logo over calm areas. Do not crop, recolor, stretch, or overlay another gradient on them without a reason.
- Do not generate or source other imagery and present it as official. If someone needs more, point them to the brand design team.
- Files are compressed for the skill. For print or full-size use, point people to the originals in the brand repo's `imagery/` folder.

## Open questions for the brand design team

- Which dark is the official CTA button color, `#292521` or about `#0A0E11`?
- Are the three gradients limited to shape fills, and are there angle or stop-position rules?
- Is the glass and light imagery cleared for external use, or inspiration only?
- Are there approved overlays or scrims for text over imagery?
