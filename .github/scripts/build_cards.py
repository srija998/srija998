"""Builds the static profile cards in assets/ (header, about, code), light and dark.

Edit the text below and run:  python .github/scripts/build_cards.py
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[2] / "assets"

# ---------------------------------------------------------------- content
NAME = "Srija Chittaluru"
KICKER = "PYTHON  ·  BACKEND  ·  GENERATIVE AI"
SUBTITLE = "B.Tech CSE (Data Science)  ·  R.V.R. & J.C. College of Engineering"
PILL = "Building LLM apps, RAG and AI-agent testing"

ABOUT_TITLE = "Python developer, backend + GenAI"
ABOUT_ROWS = [
    ("Now", "Testing chat and voice AI agents before release"),
    ("Builds", "FastAPI + PostgreSQL backends, LLM pipelines, RAG"),
    ("Cares about", "Evaluation, citations and tests that catch regressions"),
    ("Education", "B.Tech CSE (Data Science), CGPA 9.28 / 10"),
    ("Open to", "Backend and GenAI roles, happy to relocate"),
]

CODE_FILE = "SRIJA.PY"
# (indent, [(token, kind), ...]) kinds: kw, cls, fn, str, op, txt, com
CODE = [
    (0, [("class", "kw"), (" ", "txt"), ("Srija", "cls"), (":", "op")]),
    (1, [("role", "txt"), ("    = ", "op"), ('"Python Developer"', "str")]),
    (1, [("backend", "txt"), (" = ", "op"), ('["FastAPI", "PostgreSQL",', "str")]),
    (1, [("           ", "txt"), ('"Temporal", "asyncio"]', "str")]),
    (1, [("genai", "txt"), ("   = ", "op"), ('["RAG", "LLM-as-a-Judge",', "str")]),
    (1, [("           ", "txt"), ('"Structured Outputs"]', "str")]),
    (0, []),
    (1, [("def", "kw"), (" ", "txt"), ("ship", "fn"), ("(self, feature):", "op")]),
    (2, [("return", "kw"), (" feature.tested().cited().deployed()", "txt")]),
]

# ---------------------------------------------------------------- themes
THEMES = {
    "dark": dict(
        bg="#0d1414", card="#0f1919", border="#1f3533", text="#e6f2ef", muted="#8fa8a3",
        faint="#5d7571", accent="#5eead4", accent2="#2dd4bf", pillbg="#123330",
        kw="#5eead4", cls="#a7f3d0", fn="#99f6e4", str="#fcd9a8", op="#cfe3df", com="#5d7571",
        rule="#1c2e2c",
    ),
    "light": dict(
        bg="#f6fbfa", card="#ffffff", border="#cfe5e0", text="#0f2321", muted="#4b6662",
        faint="#8aa39e", accent="#0f766e", accent2="#14b8a6", pillbg="#e0f5f1",
        kw="#0f766e", cls="#047857", fn="#0d9488", str="#b45309", op="#334b48", com="#8aa39e",
        rule="#e3efec",
    ),
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def wave(t, x0, y0, w, h, n=46):
    """A voice-waveform motif: rounded bars whose height follows two sines."""
    gap = w / n
    bars = []
    for i in range(n):
        a = 0.55 * math.sin(i * 0.33) + 0.35 * math.sin(i * 0.91 + 1.3) + 0.1 * math.sin(i * 2.1)
        env = math.sin(math.pi * (i + 0.5) / n) ** 0.7
        bh = max(6, abs(a) * env * h)
        x = x0 + i * gap
        op = 0.35 + 0.65 * env
        col = t["accent"] if i % 7 else t["accent2"]
        bars.append(
            f'<rect x="{x:.1f}" y="{y0 - bh / 2:.1f}" width="{gap * 0.46:.1f}" height="{bh:.1f}" '
            f'rx="{gap * 0.23:.1f}" fill="{col}" opacity="{op:.2f}"/>'
        )
    return "\n  ".join(bars)


def header(t):
    w, h = 1200, 320
    pill_w = 26 + len(PILL) * 8.3 + 26
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(NAME)}">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="64" y="92" font-family="{SANS}" font-size="15" font-weight="700" letter-spacing="3" fill="{t['accent']}">{escape(KICKER)}</text>
  <text x="62" y="168" font-family="{SERIF}" font-size="68" font-weight="700" fill="{t['text']}">{escape(NAME)}</text>
  <text x="64" y="212" font-family="{SANS}" font-size="19" fill="{t['muted']}">{escape(SUBTITLE)}</text>
  <rect x="64" y="236" width="{pill_w:.0f}" height="40" rx="20" fill="{t['pillbg']}" stroke="{t['border']}"/>
  <circle cx="86" cy="256" r="5" fill="{t['accent']}"><animate attributeName="opacity" values="1;0.3;1" dur="2.4s" repeatCount="indefinite"/></circle>
  <text x="102" y="261.5" font-family="{SANS}" font-size="15" font-weight="600" fill="{t['text']}">{escape(PILL)}</text>
  {wave(t, 760, 160, 390, 190)}
</svg>
"""


def about(t):
    w, h = 600, 400
    rows = []
    y = 150
    for label, value in ABOUT_ROWS:
        rows.append(
            f'<line x1="36" x2="{w - 36}" y1="{y - 26}" y2="{y - 26}" stroke="{t["rule"]}"/>'
            f'<text x="36" y="{y}" font-family="{SANS}" font-size="14" font-weight="600" fill="{t["muted"]}">{escape(label)}</text>'
            f'<text x="160" y="{y}" font-family="{SANS}" font-size="14.5" fill="{t["text"]}">{escape(value)}</text>'
        )
        y += 48
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="About">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="36" y="54" font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="2.6" fill="{t['accent']}">ABOUT</text>
  <text x="36" y="94" font-family="{SERIF}" font-size="25" font-weight="700" fill="{t['text']}">{escape(ABOUT_TITLE)}</text>
  {''.join(rows)}
</svg>
"""


def code(t):
    w, h = 600, 400
    lines = []
    y = 104
    for n, (indent, toks) in enumerate(CODE, 1):
        spans = "".join(
            f'<tspan fill="{t[kind] if kind != "txt" else t["text"]}">{escape(tok)}</tspan>' for tok, kind in toks
        )
        lines.append(
            f'<text x="36" y="{y}" font-family="{MONO}" font-size="14" fill="{t["faint"]}">{n}</text>'
            f'<text x="{70 + indent * 34}" y="{y}" font-family="{MONO}" font-size="14" xml:space="preserve">{spans}</text>'
        )
        y += 29
    cursor_y = y - 15
    lines.append(
        f'<text x="36" y="{y}" font-family="{MONO}" font-size="14" fill="{t["faint"]}">{len(CODE) + 1}</text>'
        f'<rect x="70" y="{cursor_y}" width="9" height="19" fill="{t["accent"]}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></rect>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="srija.py">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="36" y="54" font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="2.6" fill="{t['accent']}">{escape(CODE_FILE)}</text>
  <circle cx="{w - 84}" cy="49" r="6" fill="{t['rule']}"/><circle cx="{w - 62}" cy="49" r="6" fill="{t['rule']}"/><circle cx="{w - 40}" cy="49" r="6" fill="{t['accent']}" opacity="0.8"/>
  {''.join(lines)}
</svg>
"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        for name, fn in (("header", header), ("about", about), ("code", code)):
            (OUT / f"{name}-{mode}.svg").write_text(fn(t), encoding="utf-8")
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
