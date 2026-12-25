#!/usr/bin/env python3
"""Fetch public activity, draw the guild card, and refresh the README block.

  build.py                 fetch, then draw (needs GITHUB_TOKEN or GH_TOKEN)
  build.py --offline       redraw from the saved data.json

Nothing is written unless every page was drawn and parsed successfully,
so a failed fetch leaves yesterday's card in place.
"""
from __future__ import annotations
import datetime as dt, hashlib, html, json, os, re, sys, tomllib, unicodedata, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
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


COMMITS = """query($u:String!,$n:String!,$c:String){repository(owner:$u,name:$n){defaultBranchRef{target{... on Commit{
 history(first:100,after:$c){pageInfo{hasNextPage endCursor} nodes{message}}}}}}}"""


def together(cfg: dict, name: str, token: str) -> dict[str, int]:
    """how many commits in a public repository credit each companion as co-author"""
    n, cur = {m["name"]: 0 for m in cfg["team"]}, None
    while True:
        res = get("https://api.github.com/graphql", {"query": COMMITS, "variables": {"u": cfg["user"], "n": name, "c": cur}}, token)
        if res.get("errors"):
            raise RuntimeError(f"GitHub API: {res['errors']}")
        ref = res["data"]["repository"]["defaultBranchRef"]
        if not ref:
            return n
        for c in ref["target"]["history"]["nodes"]:
            who = " ".join(re.findall(r"(?im)^co-authored-by:(.*)$", c["message"]))
            for m in cfg["team"]:
                n[m["name"]] += bool(m.get("match") and re.search(rf"\b({m['match']})\b", who, re.I))
        page = ref["target"]["history"]["pageInfo"]
        if not page["hasNextPage"]:
            return n
        cur = page["endCursor"]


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
    with ThreadPoolExecutor(6) as pool:
        per = list(pool.map(lambda r: together(cfg, r["name"], token), (r for r in u["repositories"]["nodes"] if not r["isPrivate"])))
    return {
        "together": {m["name"]: sum(p[m["name"]] for p in per) for m in cfg["team"]},
        "commits": y["totalCommitContributions"], "prs": y["totalPullRequestContributions"],
        "issues": y["totalIssueContributions"], "total": y["contributionCalendar"]["totalContributions"],
        "days": [[d["date"], d["contributionCount"]] for w in y["contributionCalendar"]["weeks"] for d in w["contributionDays"]],
        "recent": recent, "articles": arts,
        "repos": sorted(({"name": n["name"], "desc": n["description"] or "", "created": n["createdAt"][:10], "pushed": (n["pushedAt"] or n["createdAt"])[:10],
                   "commits": ((n["defaultBranchRef"] or {}).get("target") or {}).get("history", {}).get("totalCount", 0),
                   "langs": {e["node"]["name"]: e["size"] for e in n["languages"]["edges"]}}
                  for n in u["repositories"]["nodes"] if not n["isPrivate"]), key=lambda n: n["name"]),
    }


ABBR = {"Python": "Py", "Rust": "Rs", "JavaScript": "JS", "TypeScript": "TS", "HTML": "HT", "CSS": "CS", "Shell": "Sh",
        "Lua": "Lu", "Nix": "Nx", "AutoHotkey": "AH", "PowerShell": "PS", "Makefile": "Mk", "C++": "C+", "Lean": "Le", "Java": "Jv"}

COLOR = {"Python": "#4b8bd0", "Rust": "#d8643a", "JavaScript": "#d9b72c", "TypeScript": "#3f7fd6", "HTML": "#e2572c", "CSS": "#8a56c8", "Shell": "#5fae4a", "Lua": "#3a4fc0", "Nix": "#62a8e0",
         "Swift": "#f0653a", "Java": "#b8742c", "C++": "#d0508a", "C": "#7d8796", "Lean": "#5b6b8c", "Makefile": "#4f8a3a", "AutoHotkey": "#5a9a78", "PowerShell": "#2f5fa8", "Just": "#7a6a4c"}


def diary(raw: dict) -> list[dict]:
    """The six latest days with a public article or public commits."""
    def cut(s, room=60):  # room in half-width letters
        for i, c in enumerate(s):
            room -= 1 + (unicodedata.east_asian_width(c) in "WFA")
            if room < 0:
                return s[:i - 1] + "…"
        return s
    count = dict(raw["days"])
    art = {a["date"]: a["title"] for a in reversed(raw["articles"])}
    out = []
    for day in sorted(set(raw["recent"]) | set(art), reverse=True)[:6]:
        repos = sorted(raw["recent"].get(day, {}).items(), key=lambda t: (-t[1], t[0]))
        if day in art:
            lines = [("g", "【 Zennに記事を納品！】"), ("c", cut(art[day]))]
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
    top = max(counts); at = counts.index(top)
    record = dict(day=raw["days"][at][0], count=top, prev=max(counts[:at], default=0))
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
    today = dt.date.fromisoformat(raw["days"][-1][0])
    age = lambda s: (today - dt.date.fromisoformat(s)).days
    def bars(repos):
        n: dict[str, int] = {}
        for r in repos:
            for k, v in r["langs"].items():
                n[k] = n.get(k, 0) + v
        return [(k, max(1, round(v / 1024)), ABBR.get(k, k[:2])) for k, v in sorted(n.items(), key=lambda t: (-t[1], t[0]))][:15]
    nice = lambda b: next(x for x in (100, 200, 300, 500, 1000, 2000, 5000, 10**4, 10**5, 10**9) if not b or b[0][1] <= x * 1.1)
    whole, fresh = bars(raw["repos"]), bars([r for r in raw["repos"] if age(r["pushed"]) <= 30])
    charts = [("総合", whole, nice(whole)), ("総合・拡大", whole, 100), ("直近30日", fresh, nice(fresh))]
    team = []
    for m in cfg["team"]:
        n = raw.get("together", {}).get(m["name"], 0)
        # level 99 at about 1000 shared commits; no record means nobody knows
        team.append({**m, "lv": str(min(99, max(1, round(n ** .5 * 3.13)))) if n else "??",
                     "rows": [[a, (f"{n}コミット" if n else "記録を残さない主義") if b == "auto" else b] for a, b in m["rows"]]})
    quests = []
    for r in sorted((r for r in works if r["desc"]), key=lambda r: (r["pushed"], r["commits"], r["name"]), reverse=True)[:12]:
        q = cfg.get("quests", {}).get(r["name"], {})
        top = sorted(r["langs"].items(), key=lambda t: (t[0] in ("HTML", "CSS"), -t[1], t[0]))[:3]  # markup last
        quests.append(dict(name=r["name"], title=q.get("title", r["name"]), text=q.get("text", r["desc"]), client=q.get("client", "名もなき依頼人"), letter=q.get("letter", "くわしい依頼文は、まだギルドに届いていない。続報を待たれよ。"),
            place=q.get("place", "GitHub"), sub=q.get("sub", "動かして確かめる"), commits=r["commits"],
            created=r["created"].replace("-", "/"), pushed=r["pushed"].replace("-", "/"), kind=f"{top[0][0]}狩猟クエスト" if top else "執筆クエスト",
            state="CLEAR" if q.get("clear") else "NEW" if age(r["created"]) <= 30 else "狩猟中", mark=q.get("mark", "狩猟" if top else "執筆"),
            langs=[(k, ABBR.get(k, k[:2]), COLOR.get(k, "#8a8f98")) for k, _ in top]))
    quests.sort(key=lambda q: q["state"] == "CLEAR")  # stable: newest first within each part
    return dict(
        alt=f"{cfg['name']} のギルドカード", title=cfg["title"], name=cfg["name"], hr=min(999, raw["total"]),
        rows=[("コミット", raw["commits"], "回"), ("プルリクエスト", raw["prs"], "回"), ("イシュー", raw["issues"], "回"),
              ("Zenn記事", len(raw["articles"]), "本"), ("活動日数", active, "日"), ("最長連続", best, "日"), ("1日最多", max(counts), "回")],
        equip=[(n, "n" if i in (0, 6) else "r") for i, n in enumerate(cfg["equip"])],
        quests=quests, calendar=raw["days"],
        gauge="貢献度", now=raw["total"], goal=cfg["goal"], days=active, nworks=len(works), team=team, opening=cfg["opening"],
        greet=cfg["greet"], charts=charts,
        works=[(r["name"], md(r["created"]), md(r["pushed"]), r["commits"]) for r in sorted(works, key=lambda r: (-r["commits"], r["name"]))],
        diary=diary(raw), medals=medals, record=record, mcount=got, mrate=got * 100 // sum(len(t) for t in cfg["medals"].values()))


# the chapters of the README: name, one line about it ({n} = number of quests), cloth colours, file name
MENU = [("ギルドカード", "#2f8f9c", "#17505a", "card"),
        ("クエストカウンター", "#2f8f66", "#154a33", "counter"),
        ("アイテムボックス", "#b9492f", "#64200f", "box"),
        ("ハンターノート", "#3f72b5", "#1c3868", "zenn"),
        ("集会所", "#87589e", "#43264f", "links")]

# phones get a second file cropped to the part that matters
ZOOM = {"box": "746 44 520 662"}
# pages of the card are laid out two by two, so only the sheet of paper is kept
SHEET = "242 72 796 574"
SHEETS = {"card": "クエスト回数と装備", "team": "オトモ", "weapon": "武器使用頻度", "diary": "狩人生活日記", "medal": "勲章", "works": "作品狩猟記録"}


WORDS = {"aria-label", "id", "class", "role", "href", "{http://www.w3.org/1999/xlink}href"}
BROKEN = re.compile(r"nan(?!t)|(?<![a-z])inf(?!inite|[a-z])", re.I)  # numbers that went wrong


def broken(svg: str) -> bool:
    """words such as "Maintenance" hold "nan" too, so attributes made of words are left out"""
    return any(BROKEN.search(v) for e in ET.fromstring(svg).iter() for k, v in [*e.attrib.items(), ("style", (e.text or "") if e.tag.endswith("style") else "")] if k not in WORDS)


def draw_all(cfg: dict, raw: dict) -> dict[str, str]:
    import draw, handheld, opening, pages, quest, world
    def clean(x):
        if isinstance(x, str): return draw.clean(x)
        if isinstance(x, dict): return {k: clean(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)): return type(x)(clean(v) for v in x)
        return x
    d = clean(view(cfg, raw))
    world.SEASON = world.season_of(int(raw["days"][-1][0][5:7])) if cfg["season"] == "auto" else cfg["season"]
    scenery = {"cover": pages.cover, "cover-m": lambda d: pages.cover(d, True), "box": quest.box}
    svg = {}
    # the movie plays full frame, or inside the console it was played on
    movie = (lambda z, m: handheld.handheld(d, m)) if cfg["opening"].get("frame") == "handheld" else (lambda z, m: opening.opening(d, z))
    for night in (False, True):
        world.NIGHT = night
        n = "-night" if night else ""
        svg |= {k + n: f(d) for k, f in scenery.items()} | {"opening" + n: movie(1, False), "opening-m" + n: movie(1.38, True)}
    world.NIGHT = False
    for i, q in enumerate(d["quests"]):
        svg |= {f"quest-{i + 1}": quest.quest(d, i), f"quest-{i + 1}-m": quest.quest(d, i, True), f"quest-{i + 1}-row": quest.qrow(q), f"quest-{i + 1}-row-m": quest.qrow(q, True)}
    sheets = {"card": draw.build, "team": pages.p3, "weapon": pages.p4, "diary": pages.p5, "medal": pages.p6, "works": pages.p7}
    svg |= {k: f(d).replace('viewBox="0 0 1280 720"', f'viewBox="{SHEET}"', 1) for k, f in sheets.items()}
    svg |= {"counter": quest.desk_scene(d), "counter-m": quest.desk_scene(d, True)}
    svg |= {k + v: quest.qhead(t, n, k == "quests-done", bool(v)) for k, t, n in parts(d["quests"]) for v in ("", "-m")}
    svg |= {f"menu-{f}": pages.sign(t, a, b) for t, a, b, f in MENU}
    for n in list(svg):
        base = n.removesuffix("-night")
        z = ZOOM.get(base.rstrip("0123456789-"))
        if z:
            svg[f"{base}-m{n[len(base):]}"] = svg[n].replace('viewBox="0 0 1280 720"', f'viewBox="{z}"', 1)
    for name, s in svg.items():
        if broken(s) or len(s) < 1000:
            raise RuntimeError(f"{name}: broken drawing")
    return svg


def parts(quests: list[dict]) -> list[tuple[str, str, int]]:
    """the counter's list in two: still being worked on, and finished"""
    done = sum(q["state"] == "CLEAR" for q in quests)
    return [p for p in (("quests-open", "狩猟中のクエスト", len(quests) - done), ("quests-done", "達成したクエスト", done)) if p[2]]


def card_block(cfg: dict, svg: dict[str, str], quests: list[dict]) -> tuple[str, str]:
    # <picture> keeps GitHub from wrapping images in links, which would swallow the click on <summary>
    # the query string changes with the content, so GitHub's image cache never serves a stale page
    src = lambda n: f"./assets/guildcard/{n}.svg?v={hashlib.sha256(svg[n].encode()).hexdigest()[:8]}"
    def img(n, w, alt, *, align="", wide=()):  # w: percent, or pixels when written as a string; wide: (window width, percent) pairs
        s = "".join(f'<source media="(min-width: {a}px)" srcset="{src(n)}" width="{b}%">' for a, b in wide)
        for v, q in (("-m-night", "(max-width: 600px) and (prefers-color-scheme: dark)"), ("-m", "(max-width: 600px)"), ("-night", "(prefers-color-scheme: dark)")):
            if n + v in svg:
                s += f'<source media="{q}" srcset="{src(n + v)}">'
        return f'<picture>{s}<img src="{src(n)}" width="{w if isinstance(w, str) else f'{w}%'}" alt="{html.escape(alt)}"{f" align={align}" if align else ""}></picture>'
    # say it is fan work before anything else; the fuller notice about rights closes the page
    o = ["<sub>本作品はカプコンの知的財産を利用した二次創作です（非公式）。画像はすべて自作です。</sub>", "", img("opening", 100, cfg["opening"]["title"] + "。" + "".join(cfg["opening"]["text"])), ""]
    inner = []
    # The disclosure marker takes 15px of the row whatever the window, so the row's share grows with it. The letter gets the
    # same share and sits on the right, which puts both of its edges exactly under the row's
    fit = {"w": 94, "wide": ((1280, 98), (1012, 97), (800, 96))}
    heads = {k: (t, n) for k, t, n in parts(quests)}
    for i, q in enumerate(quests):  # newest first, so the finished ones come last
        k = "quests-done" if q["state"] == "CLEAR" else "quests-open"
        if k in heads: inner += ["", img(k, 100, "{}: {}件".format(*heads.pop(k))), ""]
        inner += ['<details name="quest">', f'<summary>{img(f"quest-{i + 1}-row", alt=q["title"], align="absmiddle", **fit)}</summary>',
                  f'<div align="right"><a href="https://github.com/{cfg["user"]}/{q["name"]}">{img(f"quest-{i + 1}", alt=q["title"] + "の依頼書", **fit)}</a></div>', "</details>"]
    # Each chapter sits in a one-cell table, the only frame GitHub allows. The sign's width in pixels sets the width of the
    # frame (percentages alone would let it shrink), and align=top closes the gap to the picture right below it.
    # two pages of 400px fit side by side inside the frame; phones stack them
    top = {f: "<table><tr><td>\n\n" + img("menu-" + f, "820", t, align="top") for t, _, _, f in MENU}
    end = "\n</td></tr></table>\n\n<br>\n"
    o += [top["card"] + img("cover", 100, "ギルドカードの表紙。" + "".join(cfg["greet"]).replace("|", ""), align="top"), "", '<p align="center">', *(img(k, "400", f"{t}の画面") for k, t in SHEETS.items()), "</p>", end,
          top["counter"] + img("counter", 100, "クエストカウンターの受付", align="top"), *inner, end,
          top["box"] + img("box", 100, "アイテムボックスの画面", align="top"), end, top["zenn"]]
    # what follows the pictures stays plain Markdown, easy to read and to click; the articles are filled in between the two blocks
    tail = [end, top["links"], "", f"- Zenn: [zenn.dev/{cfg['zenn']}](https://zenn.dev/{cfg['zenn']})", f"- X: [@{cfg['x']}](https://x.com/{cfg['x']})", end, "<sub>カプコン、任天堂、各AIの提供元、Obsidianとは関係がなく、承認や後援も受けていません。名称や意匠の権利は、それぞれの権利者に帰属します。</sub>"]
    return "\n".join(o), "\n".join(tail)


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
    card, tail = card_block(cfg, svg, view(cfg, raw)["quests"])
    text = put(put(text, "GUILDCARD", card), "GUILDCARD-END", tail)
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"):
        if old.stem not in svg:
            old.unlink()
    for name, s in svg.items():
        write(OUT / f"{name}.svg", s)
    write(DATA, json.dumps(raw, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    write(README, text)
    print(f"drew {len(svg)} images, {sum(map(len, svg.values())) // 1024} KB")


if __name__ == "__main__":
    main()
