"""Draws a stats card (dark and light SVGs) from GitHub's API.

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
    tiles = [("Day streak", d["streak"], "#f97316", "#ef4444"), ("Longest streak", d["best"], "#ec4899", "#a855f7"),
             ("Contributions, last year", d["year"], "#8b5cf6", "#3b82f6"), ("Commits in my repos", d["commits"], "#0ea5e9", "#06b6d4"),
             ("Pull requests", d["prs"], "#10b981", "#84cc16"), ("Stars earned", d["stars"], "#eab308", "#f59e0b")]
    defs, out = [], []
    for i, (label, n, a, b) in enumerate(tiles):
        x, y = (i % 3) * 336, (i // 3) * 112
        defs.append(f'<linearGradient id="g{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')
        out.append(f'<g class="t" style="animation-delay:{i*.12:.2f}s"><rect x="{x}" y="{y}" width="328" height="104" rx="18" fill="url(#g{i})"/>'
                   f'<text x="{x+164}" y="{y+58}" font-size="42" font-weight="800" fill="#fff" text-anchor="middle">{n:,}</text>'
                   f'<text x="{x+164}" y="{y+86}" font-size="15" font-weight="600" fill="#fff" text-anchor="middle">{label}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="216" viewBox="0 0 1000 216" font-family="Segoe UI, Inter, Helvetica Neue, Arial, sans-serif" role="img" aria-labelledby="t">
<title id="t">{d["streak"]} day streak, longest {d["best"]}, {d["year"]:,} contributions in the last year, {d["commits"]:,} commits, {d["prs"]:,} pull requests, {d["stars"]:,} stars</title>
<style></style>
<defs>{"".join(defs)}</defs>{"".join(out)}
</svg>'''


if __name__ == "__main__":
    d = json.loads(os.environ["SAMPLE"]) if os.environ.get("SAMPLE") else gather()
    print(d)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    open(OUT, "w").write(draw(d, False))
    open(OUT.replace(".svg", "-light.svg"), "w").write(draw(d, True))
