"""Shared helpers: everything on the profile is drawn from round dots."""
import json
import math
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "glyphs.json").read_text(encoding="utf-8"))

FONT = "Alexandria,-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

BLUE = "#2438e0"
THEMES = {
    "light": dict(ink="#0a0b14", soft="#4a4f63", faint="#d3d7e0", blue=BLUE, miss="#e0222b"),
    "dark": dict(ink="#f1f3fa", soft="#a3a9bf", faint="#2b313d", blue="#5b6cff", miss="#ff5a60"),
}


def n(value):
    """Shortest useful number for SVG markup."""
    text = f"{value:.1f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _parse(points):
    return [tuple(int(v) for v in p.split(",")) for p in points.split()]


def text_dots(text, x, y, unit):
    """Dot centres for a line of text. `unit` is half the distance between two dots."""
    dots, pen = [], 0
    for char in text:
        advance, points = DATA["glyphs"][char]
        dots += [(x + (pen + px) * unit, y + py * unit) for px, py in _parse(points)]
        pen += advance
    return dots


def text_width(text, unit):
    return sum(DATA["glyphs"][c][0] for c in text) * unit


def arabic_tagline(x, y, unit):
    return [(x + px * unit, y + py * unit) for px, py in _parse(DATA["tagline_ar"][1])]


def dot_path(dots, radius, color=None, **attrs):
    """Many dots as one path: zero-length strokes with round caps."""
    d = "".join(f"M{n(x)} {n(y)}h0" for x, y in dots)
    extra = "".join(f' {k.rstrip("_").replace("_", "-")}="{v}"' for k, v in attrs.items())
    stroke = f' stroke="{color}"' if color else ""
    return f'<path d="{d}" fill="none" stroke-linecap="round" stroke-width="{n(radius * 2)}"{stroke}{extra}/>'


def dot_text(text, x, y, unit, color, weight=0.52, **attrs):
    return dot_path(text_dots(text, x, y, unit), unit * 2 * weight, color, **attrs)


def mix(a, b, t):
    pa, pb = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#" + "".join(f"{round(u + (v - u) * t):02x}" for u, v in zip(pa, pb))


def sunflower(count, radius, cx=0.0, cy=0.0):
    """Evenly packed dots in a disc."""
    out = []
    for i in range(count):
        r, a = radius * math.sqrt((i + 0.5) / count), i * 2.399963
        out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def svg(width, height, title, body, css=""):
    style = f"<style>{css}</style>" if css else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(width)} {n(height)}" '
        f'width="{n(width)}" height="{n(height)}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{style}{body}</svg>\n"
    )
