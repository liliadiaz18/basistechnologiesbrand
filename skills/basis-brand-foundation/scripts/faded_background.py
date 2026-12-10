#!/usr/bin/env python3
"""Make a Basis faded-imagery background: white, with one brand image fading in from a corner.

This is the standard way to use imagery as a background (design team direction, December 2026).
The image shows at up to 45 percent opacity in one corner and fades smoothly to pure white,
so most of the page stays white and text sits on white.

Defaults match the standard: 45 percent at the corner, fully faded at 42 percent of the width,
bottom-left corner, 16:9 at 2400 x 1350 px.

Examples:
  python faded_background.py ../assets/imagery/soft-gradient-blur.jpg --out bg.jpg
  python faded_background.py ribbons.png --corner top-right --out bg-tr.jpg
  python faded_background.py ribbons.png --size 2550 3300 --out letter-portrait.jpg   # US Letter at 300 ppi
  python faded_background.py blur.png --out bg.jpg --check-text 0.05 0.9 0.2 0.05     # x y w h fractions

--check-text reports the contrast of BlueBlack (#0A0D10) text over the darkest pixels in that box.
The 4.5 target is the common WCAG text contrast level. The brand guidelines do not set a
threshold, so treat it as a practical check.
"""
import argparse
import sys

import numpy as np
from PIL import Image

CORNERS = {"top-left": (0, 0), "top-right": (1, 0), "bottom-left": (0, 1), "bottom-right": (1, 1)}
DARK_ANCHOR = (0x0A, 0x0D, 0x10)  # BlueBlack, the text color


def lum(rgb):
    c = np.asarray(rgb, dtype=float) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return c[..., 0] * 0.2126 + c[..., 1] * 0.7152 + c[..., 2] * 0.0722


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    left, top = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((left, top, left + w, top + h))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("image", help="Brand image. Use soft-gradient-blur or glass-ribbons; the other two are too small.")
    p.add_argument("--out", required=True, help="Output .jpg or .png")
    p.add_argument("--corner", choices=CORNERS, default="bottom-left")
    p.add_argument("--size", nargs=2, type=int, default=[2400, 1350], metavar=("W", "H"), help="Pixels (default 2400 1350, 16:9)")
    p.add_argument("--opacity", type=float, default=0.45, help="Image opacity at the corner, 0 to 1 (default 0.45)")
    p.add_argument("--reach", type=float, default=0.42, help="Fade distance as a fraction of the width (default 0.42)")
    p.add_argument("--check-text", nargs=4, type=float, metavar=("X", "Y", "W", "H"), help="Box to check text contrast in, as fractions")
    a = p.parse_args()

    if not 0 < a.opacity <= 0.6:
        sys.exit("Opacity should stay between 0 and 0.6 so the background stays subtle.")
    W, H = a.size
    img = Image.open(a.image).convert("RGB")
    if img.width < W * 0.6:
        print(f"Warning: source is {img.width} px wide, output is {W} px. It will look soft.", file=sys.stderr)

    src = np.asarray(cover(img, W, H), dtype=float)
    cx, cy = CORNERS[a.corner]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.hypot(xx - cx * W, yy - cy * H) / (a.reach * W)
    t = np.clip(1 - d, 0, 1)
    alpha = (t * t * (3 - 2 * t) * a.opacity)[..., None]  # smoothstep falloff
    out = src * alpha + 255 * (1 - alpha)
    Image.fromarray(out.round().astype("uint8")).save(a.out, quality=90)
    print(f"Wrote {a.out} ({W}x{H}, {a.corner}, {round(a.opacity * 100)}% at the corner)")

    if a.check_text:
        x, y, w, h = a.check_text
        box = out[int(y * H):int((y + h) * H), int(x * W):int((x + w) * W)]
        darkest = float(np.percentile(lum(box), 10))
        ratio = (darkest + 0.05) / (float(lum(DARK_ANCHOR)) + 0.05)
        verdict = "passes" if ratio >= 4.5 else "too low, move the text or the corner"
        print(f"BlueBlack text contrast in box: {ratio:.1f} ({verdict})")


if __name__ == "__main__":
    main()
