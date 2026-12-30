"""Draws the last 31 days of contributions as dark and light SVGs, using the workflow's own token."""
import json, os, sys, urllib.request
from datetime import date

USER = os.environ["GH_USER"]
OUT = sys.argv[1]
DAYS = 31

def fetch():
    q = ("query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{"
         "weeks{contributionDays{date contributionCount}}}}}}")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": {"l": USER}}).encode(),
        headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        weeks = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    today = date.today().isoformat()
    return [d for d in days if d[0] <= today][-DAYS:]

def draw(days):
    W, H, L, R, T, B = 1000, 260, 56, 24, 56, 44
    pw, ph = W - L - R, H - T - B
    top = max(4, -(-max(c for _, c in days) // 4) * 4)
    step = pw / (len(days) - 1)
    pts = [(L + i * step, T + ph - c / top * ph) for i, (_, c) in enumerate(days)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"M{L},{T+ph} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" L{L+pw},{T+ph} Z"
    total = sum(c for _, c in days)
    grid = "".join(
        f'<line x1="{L}" x2="{L+pw}" y1="{T+ph*k/4:.1f}" y2="{T+ph*k/4:.1f}" stroke="#8b949e" stroke-opacity=".15"/>'
        f'<text x="{L-10}" y="{T+ph*k/4+4:.1f}" text-anchor="end">{round(top*(1-k/4))}</text>' for k in range(5))
    labels = "".join(
        f'<text x="{L+i*step:.1f}" y="{H-16}" text-anchor="middle">{d[5:].replace("-", "/")}</text>'
        for i, (d, _) in enumerate(days) if i % 5 == 0 or i == len(days) - 1)
    dots = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 if c else 2.5}" fill="{"#facc15" if c else "#8b949e"}" fill-opacity="{1 if c else .5}"/>'
        for (x, y), (_, c) in zip(pts, days))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Contributions over the last {len(days)} days: {total}</title>
<style>.ln{{stroke-dasharray:4000;animation:d 2.2s ease-out backwards}}@keyframes d{{from{{stroke-dashoffset:4000}}}}
@media (prefers-reduced-motion:reduce){{.ln{{animation:none;stroke-dashoffset:0}}}}</style>
<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ec4899" stop-opacity=".45"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></linearGradient>
<linearGradient id="s" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee"/><stop offset=".35" stop-color="#a855f7"/><stop offset=".65" stop-color="#ec4899"/><stop offset="1" stop-color="#facc15"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="18" fill="#160f30"/>
<g font-family="Segoe UI, Inter, Helvetica Neue, Arial, sans-serif" font-size="12" fill="#c4b5fd">
<text x="{L}" y="28" font-size="17" font-weight="600" fill="#f9a8d4">Contribution activity</text>
<text x="{L+pw}" y="28" font-size="13" text-anchor="end">last {len(days)} days · {total} contributions</text>
{grid}{labels}</g>
<path d="{area}" fill="url(#a)"/>
<polyline class="ln" points="{line}" fill="none" stroke="url(#s)" stroke-width="2.5" stroke-linejoin="round"/>
{dots}
</svg>'''

if __name__ == "__main__":
    if os.environ.get("SAMPLE"):
        import random
        random.seed(3)
        days = [(f"2026-11-{i+1:02d}" if i < 30 else "2026-12-01", random.choice([0, 0, 1, 2, 3, 5, 8])) for i in range(DAYS)]
    else:
        days = fetch()
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    svg = draw(days)
    with open(OUT, "w") as f:
        f.write(svg)
    # light-mode twin: same drawing in GitHub's light palette
    light = {"#4ea1ff": "#0969da", "#b48cff": "#8250df", "#8b949e": "#57606a"}
    for k, v in light.items():
        svg = svg.replace(k, v)
    with open(OUT.replace(".svg", "-light.svg"), "w") as f:
        f.write(svg)
