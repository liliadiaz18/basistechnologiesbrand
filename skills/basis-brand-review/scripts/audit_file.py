#!/usr/bin/env python3
"""Audit a source file for Basis palette colors and fonts.

Works on HTML, CSS, SVG, and Office files (.pptx, .docx, .xlsx), which are zip files of XML.
It cannot read colors or fonts from a flattened image or PDF. For those, review by eye and say so.

Reports:
  - every hex color found, labeled as palette, tint, white, or OFF-PALETTE (with the nearest palette color)
  - every font family found, labeled as approved or NOT APPROVED
  - gradients found, so a person can compare them with the two approved recipes

Usage:
  python audit_file.py deck.pptx
  python audit_file.py page.html
"""
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

PALETTE = {
    "Basis Blue": "0158FF",
    "Ultra Violet": "C700FF",
    "Crimson Red": "E8341B",
    "BlueBlack": "0A0D10",
    "Marigold": "FFBF3D",
    "Light Blue": "E6EEFF",
    "Lightest grey": "EEEEEE",
}
# Retired colors: flagged as tidy-ups to the replacement.
RETIRED = {"000514": "BlueBlack #0A0D10", "292521": "BlueBlack #0A0D10", "F0F0F0": "Lightest grey #EEEEEE"}
# Full Figma palette (Figma "Basis Website Design System"). Always accepted.
_SCALES = {
    "Blue": ["E6EEFF", "CCDEFF", "99BCFF", "679BFF", "3479FF", "0158FF", "0146CC", "013599", "002366", "001233"],
    "Red": ["FDEBE8", "FAD6D1", "F6AEA4", "F18576", "ED5D49", "E8341B", "BA2A16", "8B1F10", "5D150B", "2E0A05"],
    "Purple": ["F9E5FF", "F4CCFF", "E999FF", "DD66FF", "D233FF", "C700FF", "9F00CC", "770099", "500066", "280033"],
    "BlueBlack": ["E7E7E7", "CECFCF", "9D9E9F", "6C6E70", "3B3D40", "0A0D10", "080A0D", "06080A", "040506", "020303"],
    "Marigold": ["FFF9EC", "FFF2D8", "FFE5B1", "FFD98B", "FFCC64", "FFBF3D", "CC9931", "997325", "664C18", "33260C"],
}
WEB_PALETTE = {f"{fam}/{step}": hexv for fam, vals in _SCALES.items() for step, hexv in zip([50, 100, 200, 300, 400, 500, 600, 700, 800, 900], vals)}
WEB_PALETTE.update({
    "Neutral/Lightest": "EEEEEE", "Neutral/Lighter": "CCCCCC", "Neutral/Light": "AAAAAA", "Neutral/Medium": "666666",
    "Neutral/Dark": "444444", "Neutral/Darker": "222222", "Neutral/Darkest": "000000",
    "Status/Success/Subtle": "E8F7EF", "Status/Success/Default": "12A150", "Status/Success/Strong": "0B6B36",
})
WEB = True  # kept for compatibility; the Figma palette is always accepted now
MAIN = ["Basis Blue", "Ultra Violet", "Crimson Red"]
TINTS = [0.8, 0.6, 0.4, 0.2]
APPROVED_FONT_PREFIXES = ("inter", "franklin gothic", "libre franklin")
GENERIC_FONTS = {"sans-serif", "serif", "monospace", "system-ui", "ui-sans-serif", "inherit", "initial", "cursive", "fantasy", "-apple-system", "blinkmacsystemfont", "+mn-lt", "+mj-lt", "+mn-ea", "+mj-ea", "+mn-cs", "+mj-cs", "symbol"}
APPROVED_GRADIENTS = [
    ("Blue to Purple", ["0158FF", "C700FF"]),
    ("Red to Purple", ["E8341B", "C700FF"]),
]


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix_white(h, p):
    return tuple(round(255 + (c - 255) * p) for c in rgb(h))


def dist(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def expand(h):
    h = h.upper()
    return "".join(c * 2 for c in h) if len(h) == 3 else h


def classify(h):
    c = rgb(h)
    if h == "FFFFFF":
        return "white (ok for logo and text on dark)", None
    for name, hexv in PALETTE.items():
        if h == hexv:
            return f"palette: {name}", None
    if h in RETIRED:
        return "NEAR-MISS", f"retired color, swap to {RETIRED[h]}"
    for name in MAIN:
        for p in TINTS:
            if dist(c, mix_white(PALETTE[name], p)) <= 3:
                return f"tint: {int(p * 100)}% {name}", None
    if WEB:
        for name, hexv in WEB_PALETTE.items():
            if h == hexv:
                return f"palette: {name}", None
    best = min(PALETTE.items(), key=lambda kv: dist(c, rgb(kv[1])))
    d = dist(c, rgb(best[1]))
    if d <= 25:
        return "NEAR-MISS", f"swap to {best[0]} #{best[1]} (distance {d:.0f})"
    return "OFF-PALETTE", f"nearest {best[0]} #{best[1]} (distance {d:.0f})"


THEME = {"minor": None, "major": None}
THEME_COLORS = set()
FONT_PARTS = {}   # font name -> set of file parts it appears in (Office files only)


def theme_summary(xml):
    """Pull only what a theme really sets: the color scheme and the main Latin fonts."""
    out = []
    m = re.search(r"<a:clrScheme.*?</a:clrScheme>", xml, re.S)
    if m:
        out.append(m.group(0))
        THEME_COLORS.update(h.upper() for h in re.findall(r'srgbClr val="([0-9A-Fa-f]{6})"', m.group(0)))
    for kind in ("major", "minor"):
        f = re.search(rf"<a:{kind}Font>\s*<a:latin typeface=\"([^\"]*)\"", xml)
        if f and f.group(1):
            THEME[kind] = f.group(1)
            out.append(f'<a:latin typeface="{f.group(1)}"/>')
    return "\n".join(out)


def read_text(path: Path):
    ext = path.suffix.lower()
    if ext in {".pptx", ".docx", ".xlsx", ".potx", ".dotx"}:
        chunks = []
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if not (n.endswith(".xml") or n.endswith(".rels")):
                    continue
                xml = z.read(n).decode("utf-8", "ignore")
                for fname in find_fonts(xml):
                    FONT_PARTS.setdefault(fname, set()).add(n)
                if "/theme/" in n:
                    chunks.append(theme_summary(xml))   # skip per-script fonts and theme effect gradients
                else:
                    chunks.append(xml)
        return "\n".join(chunks)
    if ext in {".html", ".htm", ".css", ".svg", ".xml", ".jsx", ".tsx", ".js"}:
        return path.read_text(encoding="utf-8", errors="ignore")
    sys.exit(f"Cannot audit {ext} files. Use an HTML, SVG, PPTX, DOCX, or XLSX source file, or review by eye.")


def find_colors(text):
    found = Counter()
    for m in re.finditer(r'srgbClr val="([0-9A-Fa-f]{6})"', text):
        found[m.group(1).upper()] += 1
    for m in re.finditer(r'w:(?:color|fill)[^>]*?w:val="([0-9A-Fa-f]{6})"|w:val="([0-9A-Fa-f]{6})"[^>]*?w:(?:color|fill)', text):
        h = (m.group(1) or m.group(2)).upper()
        found[h] += 1
    for m in re.finditer(r"#([0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b", text):
        h = m.group(1)
        if len(h) == 8:
            h = h[:6]
        found[expand(h)] += 1
    return found


def find_fonts(text):
    fonts = Counter()
    for m in re.finditer(r'typeface="([^"]+)"', text):
        name = m.group(1)
        if name == "+mn-lt":
            name = THEME["minor"] or name
        elif name == "+mj-lt":
            name = THEME["major"] or name
        elif name.startswith("+") or name == "":
            continue   # east asian / complex script slots
        fonts[name] += 1
    for m in re.finditer(r'w:(?:ascii|hAnsi)="([^"]+)"', text):
        fonts[m.group(1)] += 1
    for m in re.finditer(r"font-family\s*:\s*([^;}]+)", text, re.I):
        for part in m.group(1).split(","):
            name = part.strip().strip("'\" ").strip()
            if name and "var(" not in name:
                fonts[name] += 1
    for m in re.finditer(r'font-family="([^"]+)"', text):
        for part in m.group(1).split(","):
            name = part.strip().strip("'\"")
            if name:
                fonts[name] += 1
    return fonts


def find_gradients(text):
    grads = []
    for m in re.finditer(r"(?:repeating-)?(?:linear|radial|conic)-gradient\(([^;{}]*?)\)(?=[;}\s\"'])", text, re.I):
        stops = [expand(h) for h in re.findall(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b", m.group(1))]
        grads.append(stops)
    for g in re.finditer(r"<a:gradFill.*?</a:gradFill>", text, re.S):
        stops = [h.upper() for h in re.findall(r'srgbClr val="([0-9A-Fa-f]{6})"', g.group(0))]
        grads.append(stops if stops else ["THEME"])
    return grads


def main():
    global WEB
    args = [a for a in sys.argv[1:] if a != "--web"]
    WEB = True
    if len(args) != 1:
        sys.exit(__doc__)
    path = Path(args[0])
    text = read_text(path)

    colors = find_colors(text)
    # CSS variable definitions repeat colors; counts are only a rough guide.
    print(f"== Colors in {path.name}")
    off = 0
    near = 0
    for h, n in colors.most_common():
        label, extra = classify(h)
        if h in THEME_COLORS:
            label += " [theme color: matters only if used or if this is the template's palette]"
        flag = "  <-- FIX" if label.startswith("OFF-PALETTE") else ("  <-- tidy up" if label.startswith("NEAR-MISS") else "")
        off += label.startswith("OFF-PALETTE")
        near += label.startswith("NEAR-MISS")
        print(f"  #{h}  x{n}  {label}" + (f"  ({extra})" if extra else "") + flag)
    if not colors:
        print("  none found (colors may be theme-based or inherited; check the theme file)")

    fonts = find_fonts(text)
    print("\n== Fonts")
    bad_fonts = 0
    for name, n in fonts.most_common():
        low = name.lower()
        if low in GENERIC_FONTS:
            print(f"  {name}  x{n}  generic fallback (ok only as a fallback after Inter or Franklin Gothic)")
        elif low.startswith(APPROVED_FONT_PREFIXES):
            print(f"  {name}  x{n}  approved")
        else:
            bad_fonts += 1
            where = ""
            parts = sorted(FONT_PARTS.get(name, []))
            if parts:
                only_defaults = all(("slideMaster" in q or "/theme/" in q or "notesMaster" in q or "presProps" in q or "styles.xml" in q or "fontTable" in q) for q in parts)
                where = "  in: " + ", ".join(parts[:3]) + (" ..." if len(parts) > 3 else "")
                if only_defaults:
                    where += "  [only in master, theme, or default styles: likely a default nobody typed. Confirm no visible text uses it]"
            print(f"  {name}  x{n}  NOT APPROVED  <-- FIX (use Inter, or Franklin Gothic for editable files){where}")
    if not fonts:
        print("  none found")

    grads = find_gradients(text)
    print("\n== Gradients")
    bad_grad = 0
    for stops in grads:
        match = next((n for n, s in APPROVED_GRADIENTS if [x.upper() for x in stops] == s or [x.upper() for x in stops] == s[::-1]), None)
        desc = " -> ".join("#" + s for s in stops) or "no hex stops found"
        if stops == ["THEME"]:
            print("  gradient uses theme colors, not hex values. Check it by eye against the two approved recipes.")
            continue
        if match:
            print(f"  {desc}  matches approved: {match}")
        else:
            bad_grad += 1
            print(f"  {desc}  NOT an approved gradient  <-- FIX")
    if not grads:
        print("  none found")

    print(f"\nSummary: {off} off-palette color(s), {near} near-miss color(s), {bad_fonts} unapproved font(s), {bad_grad} unapproved gradient(s).")
    print("Near-miss means within a small distance of a palette color. Retired colors (#000514, #292521, #F0F0F0) show as near-misses: swap them for the replacement shown.")
    print("Not checked here: logo color and size, clear space, voice, imagery. Check those by eye.")


if __name__ == "__main__":
    main()
