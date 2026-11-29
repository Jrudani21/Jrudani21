"""Build the README plates as SVG with real type outlines.

Three plates, all generated from this file so the repo stays reproducible:

  hero.svg   the one-line pitch and a 7x24 grid of when the fleet actually ran
  fleet.svg  the request path through the shared client, with a readout row
  work.svg   four projects as an asymmetric mosaic, not four equal cards

Text is converted to path outlines with fontTools, because GitHub strips
@font-face and every system font is a compromise inside an <img>. Fonts are
pulled from Google Fonts at build time into a local cache and are not
committed (OFL, but binaries do not belong in a profile repo).

Sizes assume the plate renders at roughly 880-950 CSS pixels wide, so body
copy is set at 22px and up on a 1600px canvas. Anything smaller turns to mush.

Usage: python assets/make_assets.py [output-dir]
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

# Newsprint and brass.
PAPER = "#E8E8E3"
INK = "#181715"
MUTED = "#5F5E58"
BRASS = "#BFB21A"
STEP = "#F1F0EB"
BLOCK = "#232220"
GHOST = "#B9B7AF"

# DEEPSEEK_WEB: GitHub sanitizes <style>/<script> in Markdown, so the type has to
# travel inside the image. Outlines cost bytes and never depend on a font being
# installed. VERIFY: grep -c font-family assets/*.svg -> 0
FACES = {
    "headline": "https://fonts.gstatic.com/s/stacksansheadline/v1/1PtFg9jZXvmMnkLnuURbaukKZJTyrDV326uH6mSinjBIwc4zIgFH.ttf",
    "text": "https://fonts.gstatic.com/stacksanstext/v1/kJEkBuAJ-Q0hiGPmzHEu345X1JJNBpRJ3RPan47MNg-KJO0.ttf",
}

# Provenance: data/cost_ledger.jsonl in Jurandani/jurassic-park, 5,790 calls
# from 2026-08-13 to 2026-11-29, bucketed by weekday (Mon first) and local hour
# (UTC-6). Regenerate the counts with scripts/cost_report.py before re-running
# if the ledger has moved on, then update the caption numbers to match.
MATRIX = [
    [6, 40, 0, 0, 0, 0, 1, 0, 0, 19, 157, 46, 38, 46, 34, 14, 30, 20, 4, 18, 6, 7, 22, 2],
    [12, 31, 0, 0, 0, 0, 1, 3, 18, 22, 13, 23, 40, 19, 14, 9, 14, 22, 28, 10, 14, 11, 2, 1],
    [19, 18, 0, 0, 0, 0, 1, 142, 185, 145, 40, 13, 28, 45, 35, 18, 18, 31, 19, 35, 13, 15, 54, 4],
    [17, 16, 0, 0, 0, 0, 0, 0, 16, 51, 54, 22, 28, 28, 18, 20, 334, 490, 377, 52, 151, 32, 44, 18],
    [22, 34, 0, 1, 0, 0, 5, 2, 30, 15, 13, 30, 69, 158, 35, 72, 120, 8, 6, 0, 7, 17, 23, 35],
    [21, 40, 0, 0, 0, 0, 4, 0, 10, 6, 24, 19, 44, 16, 25, 90, 49, 66, 23, 17, 63, 27, 30, 105],
    [13, 43, 1, 3, 5, 1, 2, 1, 0, 15, 33, 291, 91, 19, 30, 65, 23, 27, 28, 20, 140, 69, 12, 14],
]

TIERS = ["local", "colibri", "free", "openrouter", "groq", "nvidia", "deepseek flash", "deepseek pro", "claude"]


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
    return face.draw(text, x, baseline, fill=fill, tracking=tracking)


def rect(x, y, w, h, fill, opacity=None):
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{op}/>'


def check(face, text, max_w, where):
    """Fail the build instead of shipping text that runs past its block."""
    width = face.measure(text)
    if width > max_w:
        raise ValueError(f"{where}: {width:.0f}px > {max_w:.0f}px: {text!r}")
    return width


def chevron(x, y, w, h, fill):
    """A solid arrow head, because hairlines read as decoration."""
    mid = y + h / 2
    return (
        f'<path d="M{x:.1f} {y:.1f} L{x + w * 0.62:.1f} {y:.1f} '
        f'L{x + w:.1f} {mid:.1f} L{x + w * 0.62:.1f} {y + h:.1f} '
        f'L{x:.1f} {y + h:.1f} L{x + w * 0.38:.1f} {mid:.1f} Z" fill="{fill}"/>'
    )


def tone(value):
    """Six steps, no gradient. Zero is the ground, not a shade of it."""
    if value <= 0:
        return PAPER
    if value < 10:
        return "#D5D3CA"
    if value < 50:
        return "#A9A79D"
    if value < 150:
        return MUTED
    if value < 300:
        return INK
    return BRASS


def hero(head, body):
    w, h = 1600, 560
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="Data analyst in Winnipeg. I build AI agents that run unattended, then keep the books on them. '
        f'A grid of 5,790 logged fleet calls, by weekday and hour.">',
        rect(0, 0, w, h, PAPER),
        rect(0, 0, w, 5, BRASS),
    ]

    big = Face(head, 64)
    for line, y in (("Data analyst", 196), ("in Winnipeg.", 262)):
        p, _ = text_path(big, line, 96, y, INK, tracking=-1.6)
        parts.append(p)

    lead = Face(body, 27)
    for line, y in (("I build AI agents that run", 336), ("unattended, then keep the", 370), ("books on them.", 404)):
        p, _ = text_path(lead, line, 96, y, MUTED)
        parts.append(p)

    small = Face(body, 19)
    parts.append(rect(96, 450, 12, 12, BRASS))
    p, _ = text_path(small, "Available for data work", 122, 463, MUTED)
    parts.append(p)

    # The grid: 7 weekdays by 24 hours, each cell one real call count.
    cell, gap = 28, 5
    pitch = cell + gap
    gx = 1600 - 96 - (24 * pitch - gap)
    gy = 164
    for row, values in enumerate(MATRIX):
        for col, value in enumerate(values):
            if value <= 0:
                continue
            parts.append(rect(gx + col * pitch, gy + row * pitch, cell, cell, tone(value)))

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    tiny = Face(body, 22)
    for row, label in enumerate(days):
        p, _ = text_path(tiny, label, gx - 52, gy + row * pitch + 20, MUTED)
        parts.append(p)
    for col in range(0, 24, 3):
        p, _ = text_path(tiny, f"{col:02d}", gx + col * pitch, gy + 7 * pitch + 22, MUTED)
        parts.append(p)

    caption = Face(body, 26)
    check(caption, "Every call the fleet logged: 5,790 in 109 days,", 24 * pitch - gap, "hero caption")
    p, _ = text_path(caption, "Every call the fleet logged: 5,790 in 109 days,", gx, gy + 7 * pitch + 62, INK)
    parts.append(p)
    check(caption, "counted by weekday and hour. Brass is the busiest hour.", 24 * pitch - gap, "hero caption 2")
    p, _ = text_path(caption, "counted by weekday and hour. Brass is the busiest hour.", gx, gy + 7 * pitch + 96, MUTED)
    parts.append(p)

    parts.append("</svg>")
    return "\n".join(parts)


def fleet(head, body):
    w, h = 1600, 900
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="The request path: agents call the shared client, which checks the cache, walks a fallback '
        f'chain of nine model tiers behind circuit breakers, runs a supervisor, and appends every call to a '
        f'ledger the dashboard rebuilds nightly. Readout: 34 bots, 8 model tiers, 5,790 logged calls, 109 days.">',
        rect(0, 0, w, h, INK),
    ]

    title = Face(head, 50)
    p, _ = text_path(title, "One request, end to end", 96, 116, PAPER, tracking=-1.1)
    parts.append(p)
    sub = Face(body, 25)
    p, _ = text_path(sub, "What happens when one of the agents calls the shared client.", 96, 162, GHOST)
    parts.append(p)

    stages = [
        ("Agents", ["22 in the repo, all", "behind one client."]),
        ("Cache and tier", ["Task kind picks a tier.", "L1 exact, then L2", "semantic."]),
        ("Fallback", ["Walk the chain. An", "open breaker is", "skipped, not retried."]),
        ("Supervisor", ["Rules read the weak", "output. Escalate only", "when asked."]),
    ]
    x0, y0, bw, bh, gap = 96, 226, 320, 206, 43
    label = Face(head, 34)
    note = Face(body, 25)
    for index, (name_text, lines) in enumerate(stages):
        x = x0 + index * (bw + gap)
        parts.append(rect(x, y0, bw, bh, BLOCK))
        p, _ = text_path(label, name_text, x + 28, y0 + 62, PAPER, tracking=-0.5)
        parts.append(p)
        y = y0 + 112
        for line in lines:
            check(note, line, bw - 56, f"fleet block {name_text}")
            p, _ = text_path(note, line, x + 28, y, GHOST)
            parts.append(p)
            y += 32
        if index < len(stages) - 1:
            parts.append(chevron(x + bw + 7, y0 + bh / 2 - 22, 29, 44, BRASS))

    chain = Face(body, 25)
    chain_text = "The chain, in order: " + ", ".join(TIERS) + "."
    check(chain, chain_text, 1408, "tier chain")
    p, _ = text_path(chain, chain_text, 96, 500, GHOST)
    parts.append(p)

    by = 552
    parts.append(rect(96, by, 600, 154, BLOCK))
    p, _ = text_path(label, "Ledger", 124, by + 60, PAPER, tracking=-0.5)
    parts.append(p)
    for line, y in (("Model, tokens, latency, verdict.", by + 106), ("One line per call, appended.", by + 136)):
        check(note, line, 544, "ledger block")
        p, _ = text_path(note, line, 124, y, GHOST)
        parts.append(p)

    parts.append(chevron(708, by + 55, 36, 44, BRASS))

    parts.append(rect(766, by, 738, 154, BLOCK))
    p, _ = text_path(label, "Dashboard", 794, by + 60, PAPER, tracking=-0.5)
    parts.append(p)
    for line, y in (("Rebuilt nightly from the usage table, so", by + 106), ("the numbers can be audited, not admired.", by + 136)):
        check(note, line, 682, "dashboard block")
        p, _ = text_path(note, line, 794, y, GHOST)
        parts.append(p)

    # The readout: four figures, all traceable.
    figures = [("34", "bots on a schedule"), ("8", "model tiers"), ("5,790", "logged calls"), ("109", "days of ledger")]
    fx = 96
    big = Face(head, 62)
    cap = Face(body, 22)
    for value, name_text in figures:
        p, _ = text_path(big, value, fx, 810, PAPER, tracking=-1.3)
        parts.append(p)
        p, _ = text_path(cap, name_text, fx, 848, GHOST)
        parts.append(p)
        fx += 372

    parts.append("</svg>")
    return "\n".join(parts)


def work(head, body):
    """Four projects, four sizes and two grounds. Equal cards read as a template."""
    w, h = 1600, 740
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="Selected work: Sure? explains a risky command before you approve it. escalation-bench asks '
        f'when a free model needs a critic. nl-playwright-gen turns a plain-English requirement into a real test. '
        f'delivery-gate checks a delivery against the order that was paid for.">',
        rect(0, 0, w, h, PAPER),
    ]

    heavy = Face(head, 54)
    body26 = Face(body, 30)
    head36 = Face(head, 38)
    body24 = Face(body, 26)
    tagface = Face(body, 21)

    # The one that carries weight: inverted field, largest type.
    parts.append(rect(96, 96, 760, 390, INK))
    p, _ = text_path(heavy, "Sure?", 136, 210, PAPER, tracking=-1.3)
    parts.append(p)
    for line, y in (
        ("Explains a risky command in plain", 276),
        ("language before you approve it.", 312),
        ("Safety cards for Claude Code.", 348),
    ):
        check(body26, line, 680, "work: Sure?")
        p, _ = text_path(body26, line, 136, y, "#D9D7CF")
        parts.append(p)
    p, _ = text_path(tagface, "MIT licence", 136, 442, BRASS)
    parts.append(p)

    # Two stacked, smaller, on a tone step rather than a border.
    parts.append(rect(888, 96, 616, 186, STEP))
    check(head36, "escalation-bench", 480, "work: escalation heading")
    p, _ = text_path(head36, "escalation-bench", 920, 158, INK, tracking=-0.6)
    parts.append(p)
    for line, y in (("When a free model needs a critic.", 200), ("Five tasks, hidden-test scoring.", 232)):
        check(body24, line, 552, "work: escalation note")
        p, _ = text_path(body24, line, 920, y, MUTED)
        parts.append(p)
    tag_w = tagface.measure("Python")
    p, _ = text_path(tagface, "Python", 1472 - tag_w, 158, MUTED)
    parts.append(p)

    parts.append(rect(888, 314, 616, 172, STEP))
    check(head36, "nl-playwright-gen", 480, "work: playwright heading")
    p, _ = text_path(head36, "nl-playwright-gen", 920, 376, INK, tracking=-0.6)
    parts.append(p)
    for line, y in (("A plain-English requirement becomes", 418), ("a real test. No fake passes.", 450)):
        check(body24, line, 552, "work: playwright note")
        p, _ = text_path(body24, line, 920, y, MUTED)
        parts.append(p)
    tag_w = tagface.measure("TypeScript")
    p, _ = text_path(tagface, "TypeScript", 1472 - tag_w, 376, MUTED)
    parts.append(p)

    # A wide band closes the block, so the plate does not read as a card grid.
    parts.append(rect(96, 518, 1408, 182, STEP))
    p, _ = text_path(head36, "delivery-gate", 136, 580, INK, tracking=-0.6)
    parts.append(p)
    check(body24, "A manifest that reports itself is not evidence.", 800, "work: delivery note")
    p, _ = text_path(body24, "A manifest that reports itself is not evidence.", 136, 638, MUTED)
    parts.append(p)
    p, _ = text_path(tagface, "Python", 136, 674, MUTED)
    parts.append(p)
    for line, y in (("Checks a data delivery against", 586), ("the order that was paid for.", 618)):
        check(body24, line, 500, "work: delivery right")
        p, _ = text_path(body24, line, 980, y, MUTED)
        parts.append(p)

    parts.append("</svg>")
    return "\n".join(parts)


def main():
    head_path = fetch("headline", FACES["headline"])
    body_path = fetch("text", FACES["text"])
    os.makedirs(OUT, exist_ok=True)

    files = {
        "hero.svg": hero(head_path, body_path),
        "fleet.svg": fleet(head_path, body_path),
        "work.svg": work(head_path, body_path),
    }
    for name, content in files.items():
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content + "\n")
        print(f"wrote {path} ({os.path.getsize(path)} B)")


if __name__ == "__main__":
    main()
