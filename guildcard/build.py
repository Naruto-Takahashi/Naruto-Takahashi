#!/usr/bin/env python3
"""Fetch public activity, draw the guild card, and refresh the README block.

  build.py                 fetch, then draw (needs GITHUB_TOKEN or GH_TOKEN)
  build.py --offline       redraw from the saved data.json

Nothing is written unless every page was drawn and parsed successfully,
so a failed fetch leaves yesterday's card in place.
"""
from __future__ import annotations
import datetime as dt, hashlib, html, json, os, sys, tomllib, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "assets" / "guildcard"
DATA = HERE / "data.json"
README = ROOT / "README.md"
sys.path.insert(0, str(HERE))

QUERY = """query($u:String!,$from:DateTime!,$to:DateTime!){user(login:$u){
 year:contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
 recent:contributionsCollection(from:$from,to:$to){commitContributionsByRepository(maxRepositories:50){
  repository{name isPrivate owner{login}} contributions(first:100){nodes{occurredAt commitCount}}}}
 repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false){nodes{name description isPrivate createdAt pushedAt
  defaultBranchRef{target{... on Commit{history{totalCount}}}} languages(first:20){edges{size node{name}}}}}}}"""


def get(url: str, body: dict | None = None, token: str | None = None) -> dict:
    head = {"User-Agent": "guildcard-readme", "Accept": "application/json"}
    if token:
        head["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, json.dumps(body).encode() if body else None, head)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(cfg: dict) -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is not set")
    now = dt.datetime.now(dt.timezone.utc)
    res = get("https://api.github.com/graphql", {"query": QUERY, "variables": {
        "u": cfg["user"], "from": (now - dt.timedelta(days=45)).isoformat(), "to": now.isoformat()}}, token)
    if res.get("errors") or not (res.get("data") or {}).get("user"):
        raise RuntimeError(f"GitHub API: {res.get('errors')}")
    u = res["data"]["user"]
    # keep public facts only: private repositories are dropped before anything is saved
    recent: dict[str, dict[str, int]] = {}
    for c in u["recent"]["commitContributionsByRepository"]:
        r = c["repository"]
        if r["isPrivate"] or r["owner"]["login"] != cfg["user"] or r["name"] in cfg["hide"]:
            continue
        for n in c["contributions"]["nodes"]:
            day = recent.setdefault(n["occurredAt"][:10], {})
            day[r["name"]] = day.get(r["name"], 0) + n["commitCount"]
    arts, page = [], 1
    while page:
        z = get(f"https://zenn.dev/api/articles?username={urllib.parse.quote(cfg['zenn'])}&order=latest&count=48&page={page}")
        arts += [{"title": a["title"], "date": a["published_at"][:10]} for a in z["articles"]]
        page = z.get("next_page")
    y = u["year"]
    return {
        "commits": y["totalCommitContributions"], "prs": y["totalPullRequestContributions"],
        "issues": y["totalIssueContributions"], "total": y["contributionCalendar"]["totalContributions"],
        "days": [[d["date"], d["contributionCount"]] for w in y["contributionCalendar"]["weeks"] for d in w["contributionDays"]],
        "recent": recent, "articles": arts,
        "repos": sorted(({"name": n["name"], "desc": n["description"] or "", "created": n["createdAt"][:10], "pushed": n["pushedAt"][:10],
                   "commits": ((n["defaultBranchRef"] or {}).get("target") or {}).get("history", {}).get("totalCount", 0),
                   "langs": {e["node"]["name"]: e["size"] for e in n["languages"]["edges"]}}
                  for n in u["repositories"]["nodes"] if not n["isPrivate"]), key=lambda n: n["name"]),
    }


ABBR = {"Python": "Py", "Rust": "Rs", "JavaScript": "JS", "TypeScript": "TS", "HTML": "HT", "CSS": "CS", "Shell": "Sh",
        "Lua": "Lu", "Nix": "Nx", "AutoHotkey": "AH", "PowerShell": "PS", "Makefile": "Mk", "C++": "C+", "Lean": "Le", "Java": "Jv"}


def diary(raw: dict) -> list[dict]:
    """The two latest days with a public article or public commits."""
    count = dict(raw["days"])
    art = {a["date"]: a["title"] for a in reversed(raw["articles"])}
    out = []
    for day in sorted(set(raw["recent"]) | set(art), reverse=True)[:2]:
        repos = sorted(raw["recent"].get(day, {}).items(), key=lambda t: (-t[1], t[0]))
        if day in art:
            lines = [("g", "【 Zennに記事を納品！】"), ("c", art[day] if len(art[day]) <= 30 else art[day][:29] + "…")]
        else:
            lines = [("g", f"【 '{repos[0][0]}' を攻略！】"), ("c", "、".join(n for n, _ in repos[1:4]) or "ソロで出撃")]
        n = sum(c for _, c in repos)
        lines.append(("w", f"{n}コミットを納品！" if n else "執筆に専念！"))
        if count.get(day):
            lines.append(("y", f"【この日の貢献 … {count[day]}回！！】"))
        out.append({"date": day.replace("-", "/"), "lines": lines})
    return out


def view(cfg: dict, raw: dict) -> dict:
    counts = [c for _, c in raw["days"]]
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    active = sum(c > 0 for c in counts)
    works = [r for r in raw["repos"] if r["name"] not in cfg["hide"]]
    lang: dict[str, int] = {}
    for r in raw["repos"]:
        for k, v in r["langs"].items():
            lang[k] = lang.get(k, 0) + v
    stat = {"貢献": raw["total"], "連続": best, "執筆": len(raw["articles"]), "作品": len(works), "言語": len(lang), "提案": raw["prs"]}
    medals = [(k, min(100, stat[k] * 100 // t[-1])) for k, t in cfg["medals"].items()]
    got = sum(stat[k] >= x for k, t in cfg["medals"].items() for x in t)
    md = lambda s: s[5:].replace("-", "/")
    return dict(
        alt=f"{cfg['name']} のギルドカード", title=cfg["title"], name=cfg["name"], hr=min(999, raw["total"]),
        rows=[("コミット", raw["commits"], "回"), ("プルリクエスト", raw["prs"], "回"), ("イシュー", raw["issues"], "回"),
              ("Zenn記事", len(raw["articles"]), "本"), ("活動した日", active, "日"), ("最長連続", best, "日"), ("最多の1日", max(counts), "回")],
        equip=[(n, "n" if i in (0, 6) else "r") for i, n in enumerate(cfg["equip"])],
        gauge="貢献度", now=raw["total"], goal=cfg["goal"], days=active, nworks=len(works), team=cfg["team"], save=cfg["save"],
        tabs=["総合", "作品", "研究", "環境"],
        bars=[(k, max(1, round(v / 1024)), ABBR.get(k, k[:2])) for k, v in sorted(lang.items(), key=lambda t: (-t[1], t[0]))][:15],
        works=[(r["name"], md(r["created"]), md(r["pushed"]), r["commits"]) for r in sorted(works, key=lambda r: (-r["commits"], r["name"]))],
        diary=diary(raw), medals=medals, mcount=got, mrate=got * 100 // sum(len(t) for t in cfg["medals"].values()))


MENU = [("ギルドカード", "自己紹介と記録", ("#8fd3dc", "#3d8fa0"), 0, "card"), ("オトモ", "一緒に作るAIたち", ("#8fd3dc", "#3d8fa0"), 0, "team"),
        ("武器使用頻度", "使っている言語", ("#1546b8", "#0a2a78"), 1, "weapon"), ("狩人生活日記", "最近の活動", ("#d9a51a", "#8d6406"), 0, "diary"),
        ("勲章", "続けてきた証", ("#8fd3dc", "#3d8fa0"), 0, "medal"), ("作品狩猟記録", "つくったもの", ("#c23fae", "#741c66"), 1, "works")]


def draw_all(cfg: dict, raw: dict) -> dict[str, str]:
    import draw, pages
    def clean(x):
        if isinstance(x, str): return draw.clean(x)
        if isinstance(x, dict): return {k: clean(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)): return type(x)(clean(v) for v in x)
        return x
    d = clean(view(cfg, raw))
    svg = {"save": pages.save(d), "card": draw.build(d), "team": pages.p3(d), "weapon": pages.p4(d), "diary": pages.p5(d), "medal": pages.p6(d), "works": pages.p7(d)}
    svg |= {f"menu-{f}": pages.row(t, s, c, k) for t, s, c, k, f in MENU}
    for name, s in svg.items():
        ET.fromstring(s)
        if "nan" in s or len(s) < 1000:
            raise RuntimeError(f"{name}: broken drawing")
    return svg


def card_block(svg: dict[str, str]) -> str:
    # <picture> keeps GitHub from wrapping images in links, which would swallow the click on <summary>
    # the query string changes with the content, so GitHub's image cache never serves a stale page
    src = lambda n: f"./assets/guildcard/{n}.svg?v={hashlib.sha256(svg[n].encode()).hexdigest()[:8]}"
    o = [f'<picture><img src="{src("save")}" width="100%" alt="セーブデータの選択画面"></picture>', ""]
    for t, sub, _, _, f in MENU:
        o += [f'<details name="guildcard"{" open" if f == "card" else ""}>', f'<summary><picture><img src="{src("menu-" + f)}" width="91%" alt="{t}: {sub}"></picture></summary>',
              f'<picture><img src="{src(f)}" width="100%" alt="{t}の画面"></picture>', "</details>"]
    return "\n".join(o + ["", "<sub>本作品はカプコンの知的財産を利用した二次創作です。非公式であり、画像はすべて自作です。</sub>"])


def works_block(cfg: dict, raw: dict) -> str:
    esc = lambda t: html.escape(t, quote=False).replace("|", "\\|").replace("@", "&#64;").replace("\n", " ")
    rows = sorted((r for r in raw["repos"] if r["name"] not in cfg["hide"] and r["desc"]), key=lambda r: r["pushed"], reverse=True)[:cfg["recent"]]
    return "\n".join(["| Repository | Overview |", "| :--- | :--- |"] + [
        f"| [{r['name']}](https://github.com/{cfg['user']}/{r['name']}) | {esc(r['desc'])} |" for r in rows])


def put(text: str, key: str, body: str) -> str:
    a, b = f"<!-- {key}:START -->", f"<!-- {key}:END -->"
    if text.count(a) != 1 or text.count(b) != 1 or text.index(a) > text.index(b):
        raise RuntimeError(f"{key} markers are missing or broken in README.md")
    return text[:text.index(a)] + f"{a}\n{body}\n{b}" + text[text.index(b) + len(b):]


def write(path: Path, text: str) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def main() -> None:
    cfg = tomllib.loads((HERE / "config.toml").read_text(encoding="utf-8"))
    raw = json.loads(DATA.read_text(encoding="utf-8")) if "--offline" in sys.argv else fetch(cfg)
    svg = draw_all(cfg, raw)
    text = README.read_text(encoding="utf-8")
    text = put(put(text, "GUILDCARD", card_block(svg)), "WORKS", works_block(cfg, raw))
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in svg.items():
        write(OUT / f"{name}.svg", s)
    write(DATA, json.dumps(raw, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    write(README, text)
    print(f"drew {len(svg)} images, {sum(map(len, svg.values())) // 1024} KB")


if __name__ == "__main__":
    main()
