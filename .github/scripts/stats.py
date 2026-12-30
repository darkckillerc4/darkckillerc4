"""Draws a stats card and a streak card (dark and light SVGs) from GitHub's API.

Commits are every commit on the default branch of each repo you own, whoever wrote them.
Private repos are counted when the repo has a LOC_TOKEN secret; until then their commits
come from .github/private-snapshot.json.
"""
import json, os, re, sys, urllib.error, urllib.request

OUT = sys.argv[1]
USER = os.environ.get("GH_USER", "")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
PAT = os.environ.get("LOC_TOKEN", "")


def get(path, token, raw=False):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Authorization": "bearer " + token, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r if raw else json.load(r)


def commits(repo, token):
    try:
        r = get(f"/repos/{USER}/{repo}/commits?per_page=1", token, raw=True)
    except urllib.error.HTTPError:  # empty repo
        return 0
    last = re.search(r'[?&]page=(\d+)>; rel="last"', r.headers.get("Link", ""))
    return int(last.group(1)) if last else len(json.load(r))


def gather():
    if PAT:
        repos = [r for r in get("/user/repos?affiliation=owner&per_page=100", PAT) if not r["fork"]]
        tok = PAT
    else:
        repos = [r for r in get(f"/users/{USER}/repos?per_page=100", TOKEN) if not r["fork"]]
        tok = TOKEN
    total = sum(commits(r["name"], tok) for r in repos)
    if not PAT:
        snap = os.path.join(os.path.dirname(__file__), "..", "private-snapshot.json")
        if os.path.exists(snap):
            total += json.load(open(snap))["commits"]
    prs = get(f"/search/issues?q=author:{USER}+type:pr", TOKEN)["total_count"]
    stars = sum(r["stargazers_count"] for r in repos if not r["private"])
    q = '{"query":"query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}","variables":{"l":"%s"}}' % USER
    req = urllib.request.Request("https://api.github.com/graphql", data=q.encode(), headers={
        "Authorization": "bearer " + TOKEN, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    counts = [d["contributionCount"] for w in cal["weeks"] for d in w["contributionDays"]]
    now, best = streaks(counts)
    return {"commits": total, "prs": prs, "stars": stars, "year": cal["totalContributions"],
            "streak": now, "best": best}


def streaks(counts):
    """(current, longest) run of days with a contribution. A quiet today does not end a run."""
    best = run = 0
    for n in counts:
        run = run + 1 if n else 0
        best = max(best, run)
    tail = counts[:-1] if counts and not counts[-1] else counts
    now = 0
    for n in reversed(tail):
        if not n:
            break
        now += 1
    return now, best


def draw(d, light):
    title, mut, line, a, b = (("#0969da", "#57606a", "#d0d7de", "#0969da", "#8250df") if light
                              else ("#4ea1ff", "#8b949e", "#30363d", "#4ea1ff", "#b48cff"))
    tiles = [("Commits in my repos", d["commits"], a), ("Pull requests", d["prs"], b),
             ("Stars earned", d["stars"], b), ("Contributions, last year", d["year"], a)]
    out = []
    for i, (label, n, c) in enumerate(tiles):
        x, y = 24 + (i % 2) * 236, 64 + (i // 2) * 64
        out.append(f'<g>'
                   f'<rect x="{x}" y="{y}" width="4" height="46" rx="2" fill="{c}"/>'
                   f'<text x="{x+16}" y="{y+26}" font-size="26" font-weight="800" fill="{c}">{n:,}</text>'
                   f'<text x="{x+16}" y="{y+44}" font-size="13" fill="{mut}">{label}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" font-family="Segoe UI, Inter, Helvetica Neue, Arial, sans-serif" role="img" aria-labelledby="t">
<title id="t">{d["commits"]:,} commits in my repos, {d["prs"]:,} pull requests, {d["stars"]:,} stars, {d["year"]:,} contributions in the last year</title>
<text x="24" y="38" font-size="18" font-weight="700" fill="{title}">Stats</text>
<line x1="24" x2="471" y1="50" y2="50" stroke="{line}"/>
{"".join(out)}
</svg>'''


def draw_streak(d, light):
    title, mut, line, a, b = (("#0969da", "#57606a", "#d0d7de", "#0969da", "#8250df") if light
                              else ("#4ea1ff", "#8b949e", "#30363d", "#4ea1ff", "#b48cff"))
    flame = "#bc4c00" if light else "#f0883e"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" font-family="Segoe UI, Inter, Helvetica Neue, Arial, sans-serif" text-anchor="middle" role="img" aria-labelledby="t">
<title id="t">Current streak {d["streak"]} days, longest streak {d["best"]} days, {d["year"]:,} contributions in the last year</title>
<style>.r{{transform-box:fill-box;transform-origin:center;animation:r 9s linear infinite}}@keyframes r{{to{{transform:rotate(360deg)}}}}@media (prefers-reduced-motion:reduce){{.r{{animation:none}}}}</style>
<text x="24" y="38" font-size="18" font-weight="700" fill="{title}" text-anchor="start">Streak</text>
<line x1="24" x2="471" y1="50" y2="50" stroke="{line}"/>
<path d="M166 72V176M329 72V176" stroke="{line}"/>
<text x="90" y="116" font-size="26" font-weight="800" fill="{b}">{d["year"]:,}</text>
<text x="90" y="140" font-size="13" fill="{mut}">Contributions</text><text x="90" y="157" font-size="12" fill="{mut}">last year</text>
<circle cx="247.5" cy="110" r="38" fill="none" stroke="{line}" stroke-width="5"/>
<circle class="r" cx="247.5" cy="110" r="38" fill="none" stroke="{a}" stroke-width="5" stroke-linecap="round" stroke-dasharray="170 69"/>
<text x="247.5" y="120" font-size="28" font-weight="800" fill="{flame}">{d["streak"]:,}</text>
<text x="247.5" y="174" font-size="13" font-weight="700" fill="{a}">Current streak</text>
<text x="405" y="116" font-size="26" font-weight="800" fill="{b}">{d["best"]:,}</text>
<text x="405" y="140" font-size="13" fill="{mut}">Longest streak</text><text x="405" y="157" font-size="12" fill="{mut}">days</text>
</svg>'''


if __name__ == "__main__":
    d = json.loads(os.environ["SAMPLE"]) if os.environ.get("SAMPLE") else gather()
    print(d)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    open(OUT, "w").write(draw(d, False))
    open(OUT.replace(".svg", "-light.svg"), "w").write(draw(d, True))
    streak = os.path.join(os.path.dirname(OUT), "streak.svg")
    open(streak, "w").write(draw_streak(d, False))
    open(streak.replace(".svg", "-light.svg"), "w").write(draw_streak(d, True))
