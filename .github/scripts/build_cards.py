"""Builds the static profile cards in assets/ (header, about, code), light and dark.

Edit the text below and run:  python .github/scripts/build_cards.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[2] / "assets"

# ---------------------------------------------------------------- content
NAME = "Srija Chittaluru"
KICKER = "BACKEND ENGINEER  ·  PYTHON  ·  POSTGRESQL"
SUBTITLE = "B.Tech CSE (Data Science)  ·  R.V.R. & J.C. College of Engineering"
PILL = "Open to backend engineering roles"

ABOUT_TITLE = "Backend engineer, Python first"
ABOUT_ROWS = [
    ("Now", "Building FastAPI services backed by PostgreSQL"),
    ("Strengths", "API design, async Python, durable workflows"),
    ("Data", "SQL, schema design, SQLAlchemy, Alembic"),
    ("Also", "LLM features inside real backends (RAG)"),
    ("Education", "B.Tech CSE (Data Science), CGPA 9.28 / 10"),
    ("Open to", "Backend engineering roles, happy to relocate"),
]

CODE_FILE = "SRIJA.PY"
# (indent, [(token, kind), ...]) kinds: kw, cls, fn, str, op, txt, com
CODE = [
    (0, [("class", "kw"), (" ", "txt"), ("Srija", "cls"), (":", "op")]),
    (1, [("role", "txt"), ("   = ", "op"), ('"Backend Engineer"', "str")]),
    (1, [("lang", "txt"), ("   = ", "op"), ('["Python", "SQL", "TypeScript"]', "str")]),
    (1, [("stack", "txt"), ("  = ", "op"), ('["FastAPI", "PostgreSQL",', "str")]),
    (1, [("          ", "txt"), ('"Temporal", "Docker"]', "str")]),
    (1, [("extras", "txt"), (" = ", "op"), ('["asyncio", "WebSockets", "RAG"]', "str")]),
    (0, []),
    (1, [("def", "kw"), (" ", "txt"), ("handle", "fn"), ("(self, request):", "op")]),
    (2, [("return", "kw"), (" self.validate(request).persist()", "txt")]),
]

# Header diagram: a small backend architecture. name: (x, y, label)
NODES = {
    "client": (742, 84, "Client"),
    "api": (896, 84, "FastAPI"),
    "queue": (1050, 84, "Temporal"),
    "db": (896, 214, "PostgreSQL"),
    "work": (1050, 214, "Workers"),
}
EDGES = [("client", "api"), ("api", "queue"), ("queue", "work"), ("api", "db"), ("work", "db")]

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


BOX_W, BOX_H = 112, 46


def diagram(t):
    """Service boxes joined by edges, with a request dot travelling along each edge."""
    def centre(n):
        x, y, _ = NODES[n]
        return x + BOX_W / 2, y + BOX_H / 2

    def endpoints(a, b):
        (ax, ay), (bx, by) = centre(a), centre(b)
        if ay == by:  # horizontal: leave from the side facing the other box
            s = 1 if bx > ax else -1
            return ax + s * BOX_W / 2, ay, bx - s * BOX_W / 2, by
        s = 1 if by > ay else -1
        return ax, ay + s * BOX_H / 2, bx, by - s * BOX_H / 2

    out = [
        f'<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["faint"]}"/></marker></defs>'
    ]
    for i, (a, b) in enumerate(EDGES):
        x1, y1, x2, y2 = endpoints(a, b)
        path = f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}"
        out.append(f'<path d="{path}" stroke="{t["faint"]}" stroke-width="1.6" fill="none" marker-end="url(#arr)"/>')
        out.append(
            f'<circle r="3.6" fill="{t["accent"]}"><animateMotion dur="2.4s" begin="{i * 0.45:.2f}s" '
            f'repeatCount="indefinite" path="{path}"/></circle>'
        )
    for key, (x, y, label) in NODES.items():
        hot = key == "api"
        out.append(
            f'<rect x="{x}" y="{y}" width="{BOX_W}" height="{BOX_H}" rx="10" '
            f'fill="{t["pillbg"] if hot else t["card"]}" stroke="{t["accent"] if hot else t["border"]}" stroke-width="1.4"/>'
            f'<text x="{x + BOX_W / 2}" y="{y + BOX_H / 2 + 5}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="14" font-weight="600" fill="{t["text"]}">{escape(label)}</text>'
        )
    return "\n  ".join(out)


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
  {diagram(t)}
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
        y += 43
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
