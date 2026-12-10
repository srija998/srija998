"""Generates the live GitHub cards (stats + languages), light and dark.

Run by .github/workflows/profile-assets.yml every day:
    python .github/scripts/generate_stats.py <username> <out_dir>
Needs GITHUB_TOKEN in the environment. `--sample` renders with made-up numbers (no API).
"""
import json
import os
import sys
import urllib.request
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).parent))
from build_cards import MONO, SANS, SERIF, THEMES  # noqa: E402

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    contributionsCollection {
      contributionCalendar { totalContributions }
      totalCommitContributions
      restrictedContributionsCount
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""

# Languages that are mostly generated or vendored, left out of the bar.
SKIP_LANGS = {"Dockerfile", "Makefile", "Shell", "Procfile", "Mako", "PLpgSQL", "Batchfile", "PowerShell"}
PALETTE = ["#5eead4", "#fcd9a8", "#a5b4fc", "#f9a8d4", "#86efac", "#93c5fd"]
PALETTE_LIGHT = ["#0d9488", "#d97706", "#6366f1", "#db2777", "#16a34a", "#2563eb"]


def fetch(login):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(body["errors"])
    u = body["data"]["user"]
    cc = u["contributionsCollection"]
    langs = Counter()
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            if e["node"]["name"] not in SKIP_LANGS:
                langs[e["node"]["name"]] += e["size"]
    return {
        "repos": u["repositories"]["totalCount"],
        "contributions": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "since": u["createdAt"][:4],
        "langs": langs,
    }


def card(t, title, body, h=300):
    w = 600
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="36" y="54" font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="2.6" fill="{t['accent']}">{escape(title.upper())}</text>
  {body}
</svg>
"""


def stats_svg(t, s):
    cells = [
        (s["repos"], "Public projects"),
        (s["contributions"], "Contributions, last 12 months"),
        (s["commits"], "Commits, last 12 months"),
        (s["since"], "Building on GitHub since"),
    ]
    out = []
    for i, (num, label) in enumerate(cells):
        x = 36 + (i % 2) * 290
        y = 128 + (i // 2) * 104
        out.append(
            f'<text x="{x}" y="{y}" font-family="{SERIF}" font-size="44" font-weight="700" fill="{t["text"]}">{num}</text>'
            f'<text x="{x}" y="{y + 30}" font-family="{SANS}" font-size="14.5" fill="{t["muted"]}">{escape(label)}</text>'
        )
    return card(t, "At a glance", "".join(out))


def langs_svg(t, s, palette):
    total = sum(s["langs"].values()) or 1
    top = s["langs"].most_common(6)
    bar_w, x = 528, 36.0
    segs, legend = [], []
    for i, (name, size) in enumerate(top):
        pct = size / total
        seg = bar_w * pct if i < len(top) - 1 else 36 + bar_w - x
        segs.append(f'<rect x="{x:.1f}" y="86" width="{max(seg, 2):.1f}" height="12" fill="{palette[i]}"/>')
        x += seg
        lx = 36 + (i % 2) * 290
        ly = 150 + (i // 2) * 42
        legend.append(
            f'<circle cx="{lx + 6}" cy="{ly - 5}" r="6" fill="{palette[i]}"/>'
            f'<text x="{lx + 22}" y="{ly}" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["text"]}">{escape(name)}</text>'
            f'<text x="{lx + 250}" y="{ly}" text-anchor="end" font-family="{MONO}" font-size="13.5" fill="{t["muted"]}">{pct * 100:.1f}%</text>'
        )
    body = (
        f'<clipPath id="bar"><rect x="36" y="86" width="{bar_w}" height="12" rx="6"/></clipPath>'
        f'<rect x="36" y="86" width="{bar_w}" height="12" rx="6" fill="{t["rule"]}"/>'
        f'<g clip-path="url(#bar)">{"".join(segs)}</g>' + "".join(legend)
    )
    return card(t, "Languages across public repos", body)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sys.argv.remove("--sample")
        data = {"repos": 9, "contributions": 214, "commits": 198, "since": "2024",
                "langs": Counter(Python=620, TypeScript=310, JavaScript=60, CSS=25, HTML=12)}
    else:
        data = fetch(sys.argv[1])
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "dist")
    out.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        pal = PALETTE if mode == "dark" else PALETTE_LIGHT
        (out / f"stats-{mode}.svg").write_text(stats_svg(t, data), encoding="utf-8")
        (out / f"languages-{mode}.svg").write_text(langs_svg(t, data, pal), encoding="utf-8")
    print("wrote", sorted(p.name for p in out.glob("*.svg")))
