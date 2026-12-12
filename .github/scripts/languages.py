"""Counts lines of code per language across your repos and draws dark and light SVG bars.

Public repos are counted every run. Private repos are counted too when the repo has a
LOC_TOKEN secret (a read-only token); until then their numbers come from
.github/languages-private.json, a snapshot.
"""
import json, os, subprocess, sys, tempfile, urllib.request

OUT = sys.argv[1]
USER = os.environ.get("GH_USER", "")
SELF = os.environ.get("SELF_REPO", USER)
SKIP_DIRS = {".git", "node_modules", "vendor", "third_party", "target", "dist", "build", "venv", ".venv", "__pycache__"}
LANGS = {  # name: (extensions, dark color, light color)
    "Python": ({"py", "pyw"}, "#4ea1ff", "#0969da"),
    "Rust": ({"rs"}, "#dea584", "#bc4c00"),
    "HLSL": ({"hlsl", "hlsli", "fx"}, "#b48cff", "#8250df"),
    "C/C++": ({"c", "h", "cpp", "hpp", "cc", "cxx"}, "#f778ba", "#bf3989"),
    "JavaScript": ({"js", "mjs", "ts", "jsx", "tsx"}, "#e3b341", "#9a6700"),
    "C#": ({"cs"}, "#56d364", "#116329"),
    "Go": ({"go"}, "#39c5cf", "#1b7c83"),
    "Shell": ({"sh", "ps1", "bat", "cmd"}, "#3fb950", "#1a7f37"),
}
EXT = {e: n for n, (exts, _, _) in LANGS.items() for e in exts}


def api(path, token):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Authorization": "bearer " + token, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def repos():
    pat = os.environ.get("LOC_TOKEN")
    if pat:
        found = api("/user/repos?affiliation=owner&per_page=100", pat)
        return [(r["name"], r["private"]) for r in found if not r["fork"] and r["name"] != SELF], pat
    found = api(f"/users/{USER}/repos?per_page=100", os.environ["GITHUB_TOKEN"])
    return [(r["name"], False) for r in found if not r["fork"] and r["name"] != SELF], None


def count(path):
    out = {}
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            lang = EXT.get(f.rsplit(".", 1)[-1].lower()) if "." in f else None
            if lang:
                with open(os.path.join(root, f), "rb") as fh:
                    out[lang] = out.get(lang, 0) + sum(1 for _ in fh)
    return out


def tally():
    totals, counted = {}, set()
    names, pat = repos()
    with tempfile.TemporaryDirectory() as tmp:
        for name, private in names:
            auth = f"x-access-token:{pat}@" if (pat and private) else ""
            dest = os.path.join(tmp, name)
            ok = subprocess.run(["git", "clone", "--depth", "1", "--quiet",
                                 f"https://{auth}github.com/{USER}/{name}.git", dest],
                                capture_output=True).returncode == 0
            if not ok:
                print(f"skipped {name}")
                continue
            counted.add(name.lower())
            for k, v in count(dest).items():
                totals[k] = totals.get(k, 0) + v
    snap = os.path.join(os.path.dirname(__file__), "..", "languages-private.json")
    if os.path.exists(snap):
        for name, langs in json.load(open(snap)).items():
            if name.lower() not in counted:
                for k, v in langs.items():
                    totals[k] = totals.get(k, 0) + v
    return totals


def draw(totals, light):
    top = sorted(totals.items(), key=lambda kv: -kv[1])[:5]
    tot = sum(totals.values()) or 1
    title, mut = ("#0969da", "#57606a") if light else ("#4ea1ff", "#8b949e")
    x, segs, leg = 40, [], []
    col_w = 920 / max(1, len(top))
    for i, (name, n) in enumerate(top):
        c = LANGS[name][2 if light else 1]
        w = max(10, 920 * n / tot)
        segs.append(f'<rect class="g" style="animation-delay:{i*.25:.2f}s" x="{x:.1f}" y="70" width="{w:.1f}" height="22" fill="{c}"/>')
        x += w
        lx = 40 + i * col_w
        leg.append(f'<circle cx="{lx+8:.1f}" cy="136" r="7" fill="{c}"/>'
                   f'<text x="{lx+24:.1f}" y="142" font-size="17" font-weight="700" fill="{c}">{name}</text>'
                   f'<text x="{lx+24:.1f}" y="166" font-size="14" fill="{mut}">{n:,} lines · {100*n/tot:.1f}%</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="200" viewBox="0 0 1000 200" font-family="Segoe UI, Inter, Helvetica Neue, Arial, sans-serif" role="img" aria-labelledby="t">
<title id="t">Lines of code by language: {", ".join(f"{k} {v:,}" for k, v in top)}</title>
<style>.g{{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:g .9s ease-out forwards}}@keyframes g{{to{{transform:scaleX(1)}}}}
@media (prefers-reduced-motion:reduce){{.g{{animation:none;transform:none}}}}</style>
<text x="40" y="42" font-size="20" font-weight="700" fill="{title}">Lines of code by language</text>
<text x="960" y="42" font-size="14" fill="{mut}" text-anchor="end">{tot:,} lines · counted daily</text>
<clipPath id="c"><rect x="40" y="70" width="920" height="22" rx="11"/></clipPath>
<rect x="40" y="70" width="920" height="22" rx="11" fill="{mut}" fill-opacity=".15"/>
<g clip-path="url(#c)">{"".join(segs)}</g>
{"".join(leg)}
</svg>'''


if __name__ == "__main__":
    totals = json.loads(os.environ["SAMPLE"]) if os.environ.get("SAMPLE") else tally()
    print(totals)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    open(OUT, "w").write(draw(totals, False))
    open(OUT.replace(".svg", "-light.svg"), "w").write(draw(totals, True))
