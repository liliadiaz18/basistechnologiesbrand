#!/usr/bin/env python3
"""Check whether a white or black Basis logo (or text) is readable over part of an image.

Uses worst-case pixels in the chosen box, not the average, because a dark blob inside a
light-looking area is what makes a logo hard to read.

  black logo passes when the DARKEST 10 percent of pixels still gives contrast >= 4.5 against black
  white logo passes when the LIGHTEST 10 percent of pixels still gives contrast >= 4.5 against white

The 4.5 threshold is the common WCAG text contrast target. The Basis guidelines do not set a
contrast rule, so treat this as a practical check, not a brand requirement.

Examples:
  python check_contrast.py photo.jpg                       # whole image
  python check_contrast.py photo.jpg --box 0.05 0.05 0.3 0.15   # x y w h as fractions of the image
  python check_contrast.py photo.jpg --grid                # 4x4 map of safe zones
"""
import argparse
import sys

import numpy as np
from PIL import Image

THRESHOLD = 4.5


def to_lum(a):
    c = a / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def contrast(l1, l2):
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def judge(lum_region):
    p10 = float(np.percentile(lum_region, 10))
    p90 = float(np.percentile(lum_region, 90))
    black = contrast(p10, 0.0)   # worst case for a black logo: darkest pixels
    white = contrast(1.0, p90)   # worst case for a white logo: lightest pixels
    return black, white


def verdict(black, white):
    if black >= THRESHOLD and white >= THRESHOLD:
        return "either"
    if black >= THRESHOLD:
        return "black"
    if white >= THRESHOLD:
        return "white"
    return "neither"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("image")
    p.add_argument("--box", nargs=4, type=float, metavar=("X", "Y", "W", "H"), help="Region as fractions of the image (0 to 1)")
    p.add_argument("--grid", action="store_true", help="Print a 4x4 map of which logo color is safe in each zone")
    a = p.parse_args()

    img = Image.open(a.image).convert("RGB")
    arr = np.array(img).astype(float)
    lum = to_lum(arr)
    h, w = lum.shape

    if a.grid:
        n = 4
        print(f"{a.image}: B = black logo safe, W = white logo safe, * = either, . = neither (worst-case, contrast >= {THRESHOLD})")
        sym = {"black": "B", "white": "W", "either": "*", "neither": "."}
        for r in range(n):
            row = []
            for c in range(n):
                z = lum[r * h // n:(r + 1) * h // n, c * w // n:(c + 1) * w // n]
                row.append(sym[verdict(*judge(z))])
            print("  " + " ".join(row))
        return

    if a.box:
        x, y, bw, bh = a.box
        x0, y0 = int(x * w), int(y * h)
        x1, y1 = max(x0 + 1, int((x + bw) * w)), max(y0 + 1, int((y + bh) * h))
        lum = lum[y0:y1, x0:x1]
        where = f"box x={x} y={y} w={bw} h={bh}"
    else:
        where = "whole image"

    black, white = judge(lum)
    v = verdict(black, white)
    print(f"{a.image} ({where})")
    print(f"  black logo worst-case contrast: {black:.1f}  {'pass' if black >= THRESHOLD else 'FAIL'}")
    print(f"  white logo worst-case contrast: {white:.1f}  {'pass' if white >= THRESHOLD else 'FAIL'}")
    if v == "neither":
        print("  Neither color is safe here. Move the logo to a calmer area, or use a different image.")
    elif v == "either":
        print("  Both colors are readable. Pick by the dark or light rule in the guidelines.")
    else:
        print(f"  Use the all-{v} logo here.")
    if len(sys.argv) > 1 and min(w, h) < 800:
        print("  Note: this image is low resolution. Use the full-size original for final work.")


if __name__ == "__main__":
    main()
