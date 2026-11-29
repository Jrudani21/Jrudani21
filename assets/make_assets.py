"""Build the two README plates as SVG with real type outlines.

Direction: quiet instrument (newsprint and brass). Text is converted to path
outlines with fontTools, so the dealt typeface renders identically inside
GitHub's <img> context, where web fonts never load and every system font is a
compromise.

Usage: python assets/make_assets.py [output-dir]
Fonts are fetched from Google Fonts at build time into a local cache and are
not committed (OFL, but binaries do not belong in a profile repo).
"""

import os
import sys
import urllib.request

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
from fontTools.ttLib import TTFont

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.environ.get("LOCALAPPDATA", OUT), "Temp", "janak-fonts")

# Newsprint and brass, from the dealt palette.
PAPER = "#E8E8E3"
INK = "#181715"
MUTED = "#63625C"
BRASS = "#BFB21A"
DARK = "#181715"
PAPER_INK = "#E8E8E3"

FACES = {
    "headline": "https://fonts.gstatic.com/s/stacksansheadline/v1/1PtFg9jZXvmMnkLnuURbaukKZJTyrDV326uH6mSinjBIwc4zIgFH.ttf",
    "text": "https://fonts.gstatic.com/s/stacksanstext/v1/kJEkBuAJ-Q0hiGPmzHEu345X1JJNBpRJ3RPan47MNg-KJO0.ttf",
}


def fetch(name, url):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"{name}.ttf")
    if not os.path.exists(path) or os.path.getsize(path) < 1000:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
        with open(path, "wb") as fh:
            fh.write(data)
    return path


class Face:
    """A typeface that emits its own outline paths."""

    def __init__(self, path, size):
        self.font = TTFont(path)
        self.upm = self.font["head"].unitsPerEm
        self.cmap = self.font.getBestCmap()
        self.glyphs = self.font.getGlyphSet()
        self.metrics = self.font["hmtx"]
        self.size = size
        self.scale = size / self.upm

    def measure(self, text, tracking=0.0):
        total = 0.0
        for ch in text:
            gname = self.cmap.get(ord(ch))
            if gname is None:
                total += self.size * 0.28
            else:
                total += self.metrics[gname][0] * self.scale
            total += tracking
        return total

    def draw(self, text, x, baseline, fill=INK, tracking=0.0):
        chunks = []
        cursor = float(x)
        for ch in text:
            gname = self.cmap.get(ord(ch))
            if gname is None:
                cursor += self.size * 0.28 + tracking
                continue
            svg_pen = SVGPathPen(self.glyphs)
            tpen = TransformPen(
                svg_pen, Transform(self.scale, 0, 0, -self.scale, cursor, baseline)
            )
            self.glyphs[gname].draw(tpen)
            commands = svg_pen.getCommands()
            if commands:
                chunks.append(commands)
            cursor += self.metrics[gname][0] * self.scale + tracking
        if not chunks:
            return "", cursor
        return f'<path d="{" ".join(chunks)}" fill="{fill}"/>', cursor


def text_path(face, text, x, baseline, fill, tracking=0.0):
    """Draw a string in a given colour."""
    return face.draw(text, x, baseline, fill=fill, tracking=tracking)


def hero(head, body):
    w, h = 1600, 520
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Janak Rudani, data analyst">',
        f'<rect width="{w}" height="{h}" fill="{PAPER}"/>',
        f'<rect x="0" y="0" width="{w}" height="4" fill="{BRASS}"/>',
    ]

    name = Face(head, 84)
    p, _ = text_path(name, "Data analyst in Winnipeg.", 352, 232, INK, tracking=-1.8)
    parts.append(p)

    lead = Face(body, 27)
    lines = [
        "I build AI agents that run unattended,",
        "then keep the books on them.",
    ]
    y = 300
    for line in lines:
        p, _ = text_path(lead, line, 352, y, INK)
        parts.append(p)
        y += 42

    small = Face(body, 19)
    label = "Available for data work"
    label_x = 1248 - small.measure(label)
    parts.append(f'<rect x="{label_x - 26:.1f}" y="416" width="10" height="10" fill="{BRASS}"/>')
    p, _ = text_path(small, label, label_x, 426, MUTED)
    parts.append(p)

    parts.append("</svg>")
    return "\n".join(parts)


def ledger(head, body):
    w, h = 1600, 640
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="The fleet ledger: bots, agents, tiers, repositories">',
        f'<rect width="{w}" height="{h}" fill="{DARK}"/>',
    ]

    title = Face(head, 44)
    p, _ = text_path(title, "The ledger", 352, 132, PAPER_INK, tracking=-0.9)
    parts.append(p)

    lead = Face(body, 22)
    paragraph = [
        "Every run records its model, tokens, latency and verdict.",
        "A dashboard rebuilds those numbers nightly from the usage table.",
    ]
    y = 200
    for line in paragraph:
        p, _ = text_path(lead, line, 352, y, "#C9C8C1")
        parts.append(p)
        y += 34

    rows = [
        ("Scheduled bots", "34"),
        ("On-demand agents", "17"),
        ("Model tiers", "8"),
        ("Other public repos", "13"),
    ]
    label = Face(body, 24)
    figure = Face(head, 56)
    rule = "#2E2C28"
    parts.append(f'<rect x="352" y="152" width="896" height="2" fill="{BRASS}"/>')
    parts.append(f'<rect x="352" y="286" width="896" height="1" fill="{rule}"/>')
    y = 330
    for index, (name_text, value) in enumerate(rows):
        p, _ = text_path(label, name_text, 352, y, "#C9C8C1")
        parts.append(p)
        width = figure.measure(value)
        p, _ = text_path(figure, value, 1248 - width, y, PAPER_INK)
        parts.append(p)
        y += 74
        if index < len(rows) - 1:
            parts.append(f'<rect x="352" y="{y - 44}" width="896" height="1" fill="{rule}"/>')

    parts.append(f'<rect x="352" y="{y - 74 + 36}" width="896" height="1" fill="{rule}"/>')

    parts.append("</svg>")
    return "\n".join(parts)


def work(head, body):
    """Four selected repos as a 2x2 card grid, sized for a ~880px render width."""
    w, h = 1200, 700
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Selected work: Sure?, escalation-bench, nl-playwright-gen, delivery-gate">',
        f'<rect width="{w}" height="{h}" fill="{PAPER}"/>',
    ]

    cards = [
        ("01", "Sure?", ["Explains a risky command before", "you approve it. MIT licence."], "Claude Code"),
        ("02", "escalation-bench", ["When a free model needs a critic:", "five tasks, hidden-test scoring."], "Python"),
        ("03", "nl-playwright-gen", ["A plain-English requirement becomes", "a real test, with no fake passes."], "TypeScript"),
        ("04", "delivery-gate", ["A manifest that reports itself is", "not evidence. Checks the order."], "Python"),
    ]

    card_w, card_h = 552, 286
    margin_x, margin_y, gap = 48, 40, 48
    number = Face(body, 18)
    name = Face(head, 34)
    line = Face(body, 21)
    tag = Face(body, 16)

    for index, (num, title_text, lines, stack) in enumerate(cards):
        col = index % 2
        row = index // 2
        x = margin_x + col * (card_w + gap)
        y = margin_y + row * (card_h + gap)

        parts.append(
            f'<rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" fill="#FBFBF8" '
            f'stroke="#DCDAD2" stroke-width="1"/>'
        )
        p, _ = text_path(number, num, x + 32, y + 52, BRASS, tracking=1.2)
        parts.append(p)
        p, _ = text_path(name, title_text, x + 32, y + 108, INK, tracking=-0.6)
        parts.append(p)
        ty = y + 152
        for text_line in lines:
            p, _ = text_path(line, text_line, x + 32, ty, MUTED)
            parts.append(p)
            ty += 30
        p, _ = text_path(tag, stack, x + 32, y + card_h - 34, INK)
        parts.append(p)
        parts.append(
            f'<rect x="{x + 32}" y="{y + card_h - 78}" width="{card_w - 64}" height="1" fill="{BRASS}" opacity="0.55"/>'
        )

    parts.append("</svg>")
    return "\n".join(parts)


def main():
    head_path = fetch("headline", FACES["headline"])
    body_path = fetch("text", FACES["text"])
    os.makedirs(OUT, exist_ok=True)

    files = {
        "hero.svg": hero(head_path, body_path),
        "ledger.svg": ledger(head_path, body_path),
        "work.svg": work(head_path, body_path),
    }
    for name, content in files.items():
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content + "\n")
        print(f"wrote {path} ({os.path.getsize(path)} B)")


if __name__ == "__main__":
    main()
