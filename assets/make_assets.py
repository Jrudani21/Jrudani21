"""Generate the profile README graphics as plain SVG (GitHub-safe: shapes + text).

Usage: python assets/make_assets.py [output-dir]
Every number written here is either measured (language counts, from the GitHub
languages API) or the owner's own published fleet figures; nothing is invented.
"""

import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

BG = "#0B0B10"
PANEL = "#14141C"
BORDER = "#2A2A38"
RED = "#FF3131"
CYAN = "#22D3EE"
VIOLET = "#A78BFA"
TEXT = "#E9E9F2"
MUTED = "#8B8B9E"

SANS = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, 'Courier New', monospace"


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=16, fill=TEXT, weight="normal", family=SANS, spacing=None, anchor=None):
    extra = f' letter-spacing="{spacing}"' if spacing is not None else ""
    anchor_attr = f' text-anchor="{anchor}"' if anchor else ""
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}"'
        f' font-weight="{weight}" fill="{fill}"{extra}{anchor_attr}>{esc(s)}</text>'
    )


def rect(x, y, w, h, fill, stroke=None, rx=10, sw=1, opacity=None):
    stroke_attr = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{stroke_attr}{op}/>'


def line(x1, y1, x2, y2, stroke=BORDER, sw=1):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"/>'


# ---------------------------------------------------------------- banner
def banner():
    w, h = 1200, 320
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Janak Rudani, data analyst and AI agent tooling">',
        f'<defs><linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{RED}" stop-opacity="0.85"/>'
        f'<stop offset="1" stop-color="{VIOLET}" stop-opacity="0.55"/></linearGradient></defs>',
        rect(0, 0, w, h, BG, rx=0),
    ]
    # hairline grid, low contrast
    for gx in range(0, w, 40):
        parts.append(line(gx, 0, gx, h, "#15151E", 1))
    for gy in range(0, h, 40):
        parts.append(line(0, gy, w, gy, "#15151E", 1))

    parts += [
        rect(0, 0, w, 6, "url(#fade)", rx=0),
        text(64, 108, "JANAK RUDANI", size=56, weight="bold", spacing=2),
        text(66, 152, "DATA ANALYST  /  AI AGENT TOOLING", size=17, fill=RED, family=MONO, spacing=3),
        text(66, 196, "I build AI agents that run 24/7, and log every run they make.", size=17, fill=MUTED),
    ]

    stats = [("34", "scheduled bots"), ("17", "on-demand agents"), ("8", "model tiers"), ("13", "public repos")]
    x = 66
    for i, (big, small) in enumerate(stats):
        parts.append(rect(x, 226, 158, 64, PANEL, BORDER, rx=8))
        parts.append(text(x + 14, 258, big, size=22, weight="bold", fill=CYAN if i % 2 == 0 else TEXT))
        parts.append(text(x + 14, 278, small, size=11, fill=MUTED, family=MONO))
        x += 172

    parts.append(text(920, 250, "Winnipeg", size=13, fill=MUTED, family=MONO))
    parts.append(text(920, 270, "B.Sc. Statistics", size=13, fill=MUTED, family=MONO))
    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------- fleet
def fleet():
    w, h = 1200, 520
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Fleet architecture: triggers to gateway to model tiers to evidence">',
        rect(0, 0, w, h, BG, rx=0),
        text(56, 62, "THE FLEET", size=26, weight="bold", spacing=2),
        text(56, 88, "one request path, four stages, and a ledger nobody can edit by hand", size=14, fill=MUTED),
    ]

    cols = [
        ("01  TRIGGERS", RED, ["34 cron bots", "17 on-demand agents", "CLI + watchdogs", "nightly jobs"]),
        ("02  GATEWAY", CYAN, ["one zero-token client", "8 model tiers", "semantic cache L1-L3", "supervisor, breakers"]),
        ("03  WORKERS", VIOLET, ["Docker-sandboxed tools", "scoped allowlists", "human gate on exploit", "results persisted"]),
        ("04  EVIDENCE", "#34D399", ["run ledger", "usage table (source)", "dashboard nightly", "report per run"]),
    ]

    box_w, box_h, top = 250, 210, 130
    gap = 40
    xs = [56 + i * (box_w + gap) for i in range(4)]

    for (title, colour, bullets), x in zip(cols, xs):
        parts.append(rect(x, top, box_w, box_h, PANEL, BORDER, rx=12))
        parts.append(rect(x, top, box_w, 4, colour, rx=0))
        parts.append(text(x + 20, top + 40, title, size=14, weight="bold", fill=colour, family=MONO, spacing=1))
        y = top + 78
        for b in bullets:
            parts.append(f'<circle cx="{x + 24}" cy="{y - 5}" r="2.5" fill="{colour}"/>')
            parts.append(text(x + 36, y, b, size=13, fill=TEXT))
            y += 34

    for i in range(3):
        ax = xs[i] + box_w + 6
        ay = top + box_h // 2
        parts.append(line(ax, ay, ax + gap - 12, ay, "#3A3A4A", 2))
        parts.append(
            f'<path d="M {ax + gap - 12} {ay - 5} l 8 5 l -8 5 z" fill="#3A3A4A"/>'
        )

    rail_y = 378
    parts.append(rect(56, rail_y, w - 112, 118, "#101018", BORDER, rx=12))
    parts.append(text(80, rail_y + 36, "EVIDENCE", size=13, weight="bold", fill=RED, family=MONO, spacing=2))
    parts.append(
        text(80, rail_y + 66, "Every run records its model, tokens, latency and verdict. Nothing is estimated after the fact.", size=14)
    )
    parts.append(
        text(80, rail_y + 92, "34 cron jobs, 17 on-demand agents, 8 model tiers, 13 public repos, one ledger rebuilt nightly.", size=13, fill=MUTED)
    )
    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------- stack
def stack():
    counts = [("Python", 9, CYAN), ("HTML", 2, VIOLET), ("TypeScript", 1, RED), ("R", 1, "#34D399")]
    total = sum(c for _, c, _ in counts)
    w, h = 1200, 340
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Public projects by primary language">',
        rect(0, 0, w, h, BG, rx=0),
        text(56, 58, "PUBLIC WORK", size=24, weight="bold", spacing=2),
        text(56, 84, f"{total} public repositories, counted by primary language", size=13, fill=MUTED, family=MONO),
    ]

    max_w = 720
    y = 130
    for name, count, colour in counts:
        bar_w = max(6, int(max_w * count / total))
        parts.append(text(56, y + 16, name, size=14, fill=TEXT, family=MONO))
        parts.append(rect(210, y, bar_w, 22, colour, rx=4, opacity="0.85"))
        parts.append(text(210 + bar_w + 12, y + 17, str(count), size=14, fill=MUTED, family=MONO))
        y += 42

    parts.append(text(56, y + 24, "Python carries the fleet, the tools and the stats work. R shows up where the stats course did.", size=12, fill=MUTED))
    parts.append("</svg>")
    return "\n".join(parts)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, content in (("banner.svg", banner()), ("fleet.svg", fleet()), ("stack.svg", stack())):
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content + "\n")
        print(f"wrote {path} ({os.path.getsize(path)} B)")


if __name__ == "__main__":
    main()
