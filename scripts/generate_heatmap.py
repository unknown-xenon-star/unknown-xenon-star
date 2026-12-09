#!/usr/bin/env python3
"""Render a terminal-style GitHub contribution heatmap as an SVG.

Usage:
  GITHUB_TOKEN=... python scripts/generate_heatmap.py            # real data
  python scripts/generate_heatmap.py --demo                      # fake data
"""
import json, os, random, sys, urllib.request
from datetime import date, datetime

USER = os.environ.get("GH_USER", "unknown-xenon-star")
OUT = os.environ.get("OUT", "contrib-heatmap.svg")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""

def fetch(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        sys.exit(f"GraphQL error: {data['errors']}")
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return cal["totalContributions"], [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]]

def demo():
    random.seed(7)
    weeks, total = [], 0
    from datetime import timedelta
    start = date.today() - timedelta(days=52 * 7 + date.today().weekday() + 1)
    for w in range(53):
        days = []
        for d in range(7):
            n = max(0, int(random.gauss(3, 4))) if random.random() > 0.35 else 0
            total += n
            days.append(((start + timedelta(days=w * 7 + d)).isoformat(), n))
        weeks.append(days)
    return total, weeks

def level(n, mx):
    if n == 0: return 0
    q = n / mx
    return 1 if q <= .25 else 2 if q <= .5 else 3 if q <= .75 else 4

def render(total, weeks):
    colors = ["#161b22", "#0e3a5f", "#1f6feb", "#58a6ff", "#a5d6ff"]
    cell, gap, left, top = 12, 3, 40, 78
    mx = max((n for w in weeks for _, n in w), default=1) or 1
    width = left + len(weeks) * (cell + gap) + 24
    height = top + 7 * (cell + gap) + 56
    # streaks
    flat = [n for w in weeks for _, n in w]
    longest = cur = 0
    for n in flat:
        cur = cur + 1 if n else 0
        longest = max(longest, cur)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">',
         f'<rect width="{width}" height="{height}" rx="10" fill="#0d1117" stroke="#30363d"/>',
         '<circle cx="20" cy="18" r="5" fill="#ff5f56"/><circle cx="38" cy="18" r="5" fill="#ffbd2e"/><circle cx="56" cy="18" r="5" fill="#27c93f"/>',
         f'<text x="{width/2}" y="22" fill="#8b949e" font-size="11" text-anchor="middle">{USER}@github: ~</text>',
         f'<text x="20" y="52" fill="#58a6ff" font-size="13">xenon@github ~ $ <tspan fill="#c9d1d9">./contributions.sh</tspan></text>',
         f'<text x="20" y="68" fill="#8b949e" font-size="11">{total:,} contributions in the last year · longest streak {longest} days</text>']
    # month labels
    last = -1
    for i, w in enumerate(weeks):
        m = datetime.fromisoformat(w[0][0]).month
        if m != last and i < len(weeks) - 2:
            s.append(f'<text x="{left + i*(cell+gap)}" y="{top-6}" fill="#8b949e" font-size="9">{datetime.fromisoformat(w[0][0]).strftime("%b")}</text>')
            last = m
    for r, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        s.append(f'<text x="8" y="{top + r*(cell+gap) + 10}" fill="#8b949e" font-size="9">{lab}</text>')
    for i, w in enumerate(weeks):
        for j, (d, n) in enumerate(w):
            x, y = left + i * (cell + gap), top + j * (cell + gap)
            s.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{colors[level(n, mx)]}"><title>{d}: {n}</title></rect>')
    ly = height - 18
    s.append(f'<text x="{width-190}" y="{ly+9}" fill="#8b949e" font-size="9">less</text>')
    for k, c in enumerate(colors):
        s.append(f'<rect x="{width-165+k*16}" y="{ly}" width="12" height="12" rx="2" fill="{c}"/>')
    s.append(f'<text x="{width-80+0}" y="{ly+9}" fill="#8b949e" font-size="9">more</text>')
    s.append('</svg>')
    return "\n".join(s)

if __name__ == "__main__":
    if "--demo" in sys.argv:
        total, weeks = demo()
    else:
        token = os.environ.get("GH_PAT") or os.environ.get("GITHUB_TOKEN")
        if not token: sys.exit("Set GITHUB_TOKEN or GH_PAT")
        total, weeks = fetch(token)
    open(OUT, "w").write(render(total, weeks))
    print(f"wrote {OUT} ({total} contributions)")
