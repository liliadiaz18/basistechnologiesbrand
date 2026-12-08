#!/usr/bin/env python3
"""Generate an on-brand Basis logo variant from the bundled SVG assets.

Rules applied (from the 2026 Basis Brand Guidelines):
  - Over dark backgrounds the logo is all white.
  - Over light backgrounds the logo is all black.
  - Wordmark minimum width is 0.78 inch.
  - Minimum clear space around the logo is 0.075 inch.

Examples:
  python logo.py --logo wordmark --on dark --out basis-white.svg
  python logo.py --logo wordmark --on light --out basis-black.png --width-in 2 --clear-space
  python logo.py --logo bhex-solid --on dark --out bhex-white.png --width-in 0.5
"""
import argparse
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets" / "logos"
FILES = {
    "wordmark": ASSETS / "basis-wordmark-dark.svg",
    "bhex-solid": ASSETS / "b-hex-solid.svg",
    "bhex-outline": ASSETS / "b-hex-outline.svg",
}
COLORS = {"dark": "#FFFFFF", "light": "#000000"}  # keyed by background
MIN_WORDMARK_IN = 0.78
CLEAR_SPACE_IN = 0.075


def recolor(svg: str, color: str) -> str:
    """Force every fill to one color, including class-based and unset fills."""
    svg = re.sub(r'fill="#[0-9A-Fa-f]{3,8}"', f'fill="{color}"', svg)
    svg = re.sub(r"fill:\s*#[0-9A-Fa-f]{3,8}", f"fill:{color}", svg)
    if 'fill="' not in svg and "fill:" not in svg:
        svg = re.sub(r"<svg\b", f'<svg fill="{color}"', svg, count=1)
    return svg


def viewbox(svg: str):
    m = re.search(r'viewBox="([\d.\-\s]+)"', svg)
    if not m:
        sys.exit("Could not read viewBox from the SVG.")
    x, y, w, h = [float(v) for v in m.group(1).split()]
    return x, y, w, h


def add_clear_space(svg: str, pad_units: float) -> str:
    x, y, w, h = viewbox(svg)
    new_vb = f"{x - pad_units} {y - pad_units} {w + 2 * pad_units} {h + 2 * pad_units}"
    svg = re.sub(r'viewBox="[\d.\-\s]+"', f'viewBox="{new_vb}"', svg, count=1)
    # Drop fixed width/height on the root so the new viewBox scales cleanly.
    svg = re.sub(r'(<svg\b[^>]*?)\swidth="[^"]*"', r"\1", svg, count=1)
    svg = re.sub(r'(<svg\b[^>]*?)\sheight="[^"]*"', r"\1", svg, count=1)
    return svg


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--logo", choices=FILES, default="wordmark")
    p.add_argument("--on", choices=COLORS, required=True, help="Background it will sit on: dark -> white logo, light -> black logo")
    p.add_argument("--out", required=True, help="Output path ending in .svg or .png")
    p.add_argument("--width-in", type=float, help="Intended printed width of the LOGO in inches (PNG sizing and minimum-size check)")
    p.add_argument("--dpi", type=int, default=300, help="PNG resolution (default 300)")
    p.add_argument("--clear-space", action="store_true", help="Add the 0.075 inch minimum clear space as transparent padding")
    a = p.parse_args()

    svg = FILES[a.logo].read_text(encoding="utf-8")
    svg = recolor(svg, COLORS[a.on])

    if a.width_in is not None and a.logo == "wordmark" and a.width_in < MIN_WORDMARK_IN:
        print(f"WARNING: {a.width_in} in is below the {MIN_WORDMARK_IN} in minimum width for the Basis wordmark.", file=sys.stderr)

    _, _, w, _ = viewbox(svg)
    if a.clear_space:
        # Convert 0.075 in into SVG units using the logo's intended width.
        logo_width_in = a.width_in if a.width_in else MIN_WORDMARK_IN
        pad_units = CLEAR_SPACE_IN * (w / logo_width_in)
        svg = add_clear_space(svg, pad_units)
        total_w_in = logo_width_in + 2 * CLEAR_SPACE_IN
    else:
        total_w_in = a.width_in

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() == ".svg":
        out.write_text(svg, encoding="utf-8")
    elif out.suffix.lower() == ".png":
        try:
            import cairosvg
        except ImportError:
            sys.exit("PNG output needs cairosvg: pip install cairosvg")
        kwargs = {}
        if total_w_in:
            kwargs["output_width"] = int(round(total_w_in * a.dpi))
        cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=str(out), **kwargs)
    else:
        sys.exit("Output must end in .svg or .png")
    print(f"Wrote {out} ({a.logo}, {'white' if a.on == 'dark' else 'black'} for {a.on} backgrounds)")


if __name__ == "__main__":
    main()
