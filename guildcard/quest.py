"""Quest counter (one sheet per public repository) and item box (one item per day)."""
from opening import *
from crest import framed

STAR = lambda c: 1 + sum(c >= t for t in (30, 60, 120, 250, 500, 1000))
TAGS = {"NEW": ("#e2572c", "#ffd9a0"), "狩猟中": ("#c23fae", "#ffe0f8"), "CLEAR": ("#1690c4", "#e2f7ff")}


def star(x, y, r):
    return P("M" + "L".join(f"{x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5):.1f} {y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5):.1f}" for k in range(10)) + "Z", "#f0b21c", 'stroke="#8a5a06" stroke-width="1.6"')


def flag(x, y, w, h, t):
    c, f = TAGS[t]
    return band(x, y, w, h, c, 3, h * .16, h * .14) + T(t, x + w / 2, y + h * .77, h * .72, f, "m", 880, .8, maxw=w - h * .6)


def wrap(s, size, w, n, wt=720):
    out, cur = [], ""
    for part in re.findall(r"[\x21-\x7e]+\s?|.", s):
        if cur and part not in "、。！？」）…ー" and width(cur + part.rstrip(), size, wt) > w: out.append(cur.rstrip()); cur = ""
        cur += part.lstrip() if not cur else part
    out.append(cur.rstrip())
    if len(out) > n: out = out[:n]; out[-1] = out[-1][:-1].rstrip("、。, ") + "…"
    return out


def frame(o, x, y, w, h):
    """green-edged message window"""
    return o + R(x, y, w, h, "#0b1512", 'opacity=".88"') + R(x, y, w, h, "none", 'stroke="#2f7a52" stroke-width="2.6"') + "".join(curl(a, b, "#58b884", p, q, 2) for a, p in ((x + 2, 1), (x + w - 2, -1)) for b, q in ((y + 2, 1), (y + h - 2, -1)))


def gold(x, y, t):
    """purse in the corner"""
    return tag(x, y, 168, 32, f'<circle cx="{x + 26}" cy="{y + 16}" r="10" fill="#f3b81d" stroke="#fff0a0" stroke-width="2"/>' + T(t, x + 156, y + 24.6, 23.5, "#f6f6f2", "r", 640, .6, maxw=112))


def plate(t):
    pl = "M22 50L50 21H372L400 50L372 80H50Z"
    o = P(pl, "#2a1a12", 'transform="translate(2 4)" opacity=".7"') + P(pl, "url(#wood)", 'stroke="#e2c29c" stroke-width="2.6"') + P("M36 50L56 29H366L386 50L366 72H56Z", "none", 'stroke="#4c2f20" stroke-width="2.4"')
    o += "".join(P(f"M{350 + d} 34l14 16l-14 16", "none", 'stroke="#efe3d2" stroke-width="5"') for d in (0, 11))
    return o + "".join(R(44 + a * 9, 32 + b * 9, 8, 8, "#fff") for a, b in ((1, 0), (2, 0), (0, 1), (3, 1), (0, 2), (3, 2), (1, 3), (2, 3))) + T(t, 206, 62, 30, "#fff", "m", 820, 1.2, extra='stroke="#3b1f14" stroke-width="7" stroke-linejoin="round" paint-order="stroke"', maxw=236)


DEFS = '<linearGradient id="wood" x2="0" y2="1"><stop offset="0" stop-color="#a8775a"/><stop offset="1" stop-color="#6d4632"/></linearGradient><pattern id="weave" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 .6h5M0 3.1h5" stroke="#1c1408" stroke-width=".9" opacity=".16"/><path d="M.6 0v5M3.1 0v5" stroke="#fff" stroke-width=".8" opacity=".09"/></pattern><filter id="shd" x="-.1" y="-.1" width="1.2" height="1.25"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-opacity=".55"/></filter><radialGradient id="lamp" cx=".5" cy=".3" r=".85"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".28"/><stop offset=".55" stop-color="#000" stop-opacity=".06"/><stop offset="1" stop-color="#0a0502" stop-opacity=".62"/></radialGradient>'
svg = lambda alt, body, css="": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" role="img" aria-label=' + quoteattr(alt) + f"><defs>{DEFS}</defs>" + (f"<style>{css}</style>" if css else "") + body + "</svg>"


def tavern():
    rnd = random.Random(3); o = R(0, 0, 1280, 720, "#4a3020")
    for k in range(13): o += R(k * 100, 0, 98, 470, mix("#5b3b27", "#73503a", rnd.random())) + "".join(P(f"M{k * 100 + 14 + j * 26} 0q{rnd.randint(-8, 8)} 220 0 470", "none", 'stroke="#3c2516" stroke-width="2" opacity=".5"') for j in range(3))
    for y in (128, 330):
        o += R(0, y, 1280, 20, "#8d6240") + R(0, y + 20, 1280, 9, "#2a180d")
        x = 20
        while x < 1260:
            t = rnd.choice("bbbjk"); h = rnd.randint(66, 100); c = rnd.choice(("#3f8f5c", "#4f9fae", "#a9562f", "#8a4a86", "#c9a23c"))
            if t == "b": o += P(f"M{x} {y}V{y - h * .58:.0f}q0 -10 10 -14V{y - h}h12V{y - h * .72:.0f}q10 4 10 14V{y}Z", c) + R(x + 5, y - h * .5, 5, h * .38, "#fff", 'opacity=".35"') + R(x + 8, y - h - 7, 16, 8, "#caa676"); x += 44
            elif t == "j": o += R(x, y - 50, 46, 50, "#c8b48c", 'rx="8"') + R(x - 2, y - 60, 50, 13, "#7a4a2c", 'rx="4"') + R(x + 9, y - 34, 28, 18, "#8c3b2e"); x += 62
            else: o += "".join(R(x + j * 15, y - 58 + j * 5 % 9, 13, 58 - j * 5 % 9, q) + R(x + j * 15 + 3, y - 44, 7, 5, "#f0d9a0") for j, q in enumerate(("#8c3b2e", "#2f6f73", "#5b4a86", "#c9a23c"))); x += 74
    # counter with a woven cloth
    o += R(0, 470, 1280, 26, "#a4754e") + R(0, 496, 1280, 224, "#573623") + "".join(R(k * 160, 500, 154, 220, "#643f2a") for k in range(8))
    o += R(640, 470, 640, 250, "#6b2749") + "".join(P(f"M{640 + k * 80} {546}l40 -34l40 34l-40 34zM{664 + k * 80} 546l16 -14l16 14l-16 14z", "#a8476f", 'fill-rule="evenodd"') + P(f"M{640 + k * 80} {640}h20v-20h20v20h20v20h-20v20h-20v-20h-20z", "#8d365c") for k in range(8)) + R(640, 488, 640, 7, "#c9a23c") + R(640, 598, 640, 5, "#c9a23c")
    return o + R(0, 0, 1280, 720, "url(#lamp)") + R(0, 0, 1280, 720, "url(#weave)")


def tile(x, y, name, abbr, c, s=84):
    o = R(x, y, s, s, "#3d352c", 'rx="7"') + R(x + 3, y + 3, s - 6, s - 6, "#6b5e4c", 'rx="5"')
    o += "".join(R(x + 9 + i * 11, y + 9 + j * 11, 11, 11, mix(c, "#2a2018", .74 if (i + j) % 2 else .66)) for i in range(int((s - 18) / 11)) for j in range(int((s - 18) / 11)))
    return o + P(f"M{x + s / 2} {y + 12}L{x + s - 12} {y + s / 2}L{x + s / 2} {y + s - 12}L{x + 12} {y + s / 2}Z", mix(c, "#000000", .12), 'stroke="#1a130c" stroke-width="3"') + T(abbr, x + s / 2, y + s / 2 + s * .13, s * .37, "#fffaf0", "m", 900, extra='stroke="#1a130c" stroke-width="5" stroke-linejoin="round" paint-order="stroke"', maxw=s * .64) + T(name, x + s / 2, y + s + 19, 17, "#3b2a1a", "m", 780, maxw=s + 22)


def quest(D, i):
    Q = D["quests"]; q = Q[i]
    o = tavern() + plate("クエストカウンター") + gold(1094, 18, f"{q['commits']}回")
    # sheet
    x0, y0, w, h = 24, 104, 716, 474
    o += '<g filter="url(#shd)">' + R(x0, y0, w, h, "#e9dfc0", 'rx="7"') + "</g>" + "".join(R(x0 + 6 + (k * 83) % 700, y0 + 6 + (k * 57) % 460, 3 + k % 3, 2, "#cdbf98") for k in range(120))
    for k in range(15):
        if not 2 < k < 12: X = x0 + 26 + k * 46; o += (P(f"M{X} {y0 + 80}l12 -26l12 26h-8l-4 -10l-4 10z", "#eeb6bf") if k % 2 else P(f"M{X} {y0 + 56}h7v12h10v-12h7v24h-24z", "#eeb6bf"))
    o += T(q["kind"], x0 + w / 2, y0 + 53, 25, "#d23f9c", "m", 840, maxw=300) + T(q["title"], x0 + w / 2, y0 + 97, 31, "#2c1c0e", "m", 860, .6, maxw=620)
    o += R(x0 + 24, y0 + 109, w - 48, 3, "#6d5840") + hook(x0 + 22, y0 + 95, "#6d5840", 1) + hook(x0 + w - 22, y0 + 95, "#6d5840", -1)
    ls = q["langs"] or [("文章", "文", "#c9a23c")]; n = len(ls); X = x0 + w / 2 - (124 + n * 96) / 2
    o += framed(q["name"], [c for _, _, c in ls], X, y0 + 120, 112)
    for k, (nm, ab, c) in enumerate(ls): o += tile(X + 134 + k * 96, y0 + 132, nm, ab, c, 72)
    o += R(x0 + 28, y0 + 246, 196, 206, "#f7efe6", 'rx="4" stroke="#8a7752" stroke-width="1.6"')
    for k, (a, b) in enumerate((("受注日", q["created"]), ("最終更新", q["pushed"]), ("記録", f"{q['commits']}コミット"))): o += T(a, x0 + 38, y0 + 270 + k * 66, 20, "#2b4a63", w=840) + R(x0 + 36, y0 + 276 + k * 66, 180, 1.6, "#3c2415") + T(b, x0 + 38, y0 + 301 + k * 66, 23, "#5a3a14", w=780, maxw=178)
    o += T("メインターゲット", x0 + 242, y0 + 270, 23.5, "#2c1c0e", w=840) + "".join(star(x0 + w - 36 - k * 25, y0 + 262, 12) for k in range(STAR(q["commits"]))) + R(x0 + 240, y0 + 279, w - 266, 2, "#6d5840")
    for k, t in enumerate(wrap(q["text"], 24, w - 272, 3)): o += T(t, x0 + 242, y0 + 311 + k * 33, 24, "#a3161c", w=780, maxw=w - 266)
    o += T("リポジトリ", x0 + 242, y0 + 414, 21, "#2b4a63", w=840) + R(x0 + 240, y0 + 421, w - 266, 1.6, "#6d5840") + T(q["name"], x0 + 242, y0 + 447, 24, "#2c1c0e", w=780, maxw=w - 270)
    o += flag(x0 + 6, y0 - 8, 140, 40, q["state"]) + tag(x0 + w - 152, y0 + 4, 146, 32, T(f"{i + 1} / {len(Q)}", x0 + w - 79, y0 + 28, 23, "#f4f4f4", "m", 660, 2))
    # list
    o += band(770, 104, 520, 44, "#0a37a8", 3, 6, 7) + R(790, 104, 5, 44, "#7f9ff0") + T("公開中のクエスト", 812, 135, 26, "#dfe9ff", w=780)
    a = max(0, min(i - 4, len(Q) - 9))
    for k, r in enumerate(Q[a:a + 9]):
        y = 162 + k * 46; on = a + k == i; x = 776 if on else 806
        o += band(x, y, 520, 38, "#ffffff" if on else "#c3c1be", 2, 5, 7) + R(x + 16, y, 5, 38, "#0a37a8" if on else "#5a6b94") + T(r["title"], x + 34, y + 28, 24, "#0a37a8" if on else "#2b2a30", w=800, maxw=1158 - x - 34) + flag(1172, y + 2, 98, 34, r["state"])
    return svg(f"{q['title']}（{q['name']}）: {q['text']}", frame(o, 24, 604, 716, 92) + T(f"「{q['title']}」", 42, 640, 24, "#f6f6f2", w=720, maxw=670) + T("この依頼書を押すと、リポジトリが開きます。", 42, 676, 24, "#f6f6f2", w=720) + f'<g class="hop">{otomo(D["team"][i % len(D["team"])]["name"], 1150, 610, 6)}</g>',
               "@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-5px)}}.hop{animation:hop .8s infinite}@media(prefers-reduced-motion:reduce){.hop{animation:none}}")


def qrow(q):
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 48" role="img" aria-label={quoteattr(q["title"])}>' + band(10, 3, 836, 42, "#d3d0cb", 2, 6, 8) + R(30, 3, 6, 42, "#0a37a8")
    return o + framed(q["name"], [c for _, _, c in q["langs"]] or ["#c9a23c"], 46, 4, 40) + T(q["title"], 98, 33.4, 26, "#17254f", w=820, maxw=366) + T(q["name"], 716, 32.4, 20, "#5b5a60", "r", 720, maxw=235) + flag(728, 7, 104, 34, q["state"]) + "</svg>"


# ---- item box ---------------------------------------------------------------
ITEM = [
    ("コミット草", ["....1.....", "...111.1..", ".1..1.111.", "111.1..1..", ".1..11....", "....1..1..", "..1.1.111.", ".1111..1..", "..1.1.....", "....11...."], "#6fd06a"),
    ("プルリク茸", ["..........", "...1111...", "..122111..", ".11221121.", "1111111221", "1211111111", "...3333...", "...3333...", "..33333...", ".........."], "#5fc4ea"),
    ("マージ鉱石", ["..........", "....111...", "..112211..", ".11222111.", ".12211121.", "1122111221", "1111221111", ".11121111.", "..111111..", ".........."], "#c79af0"),
    ("夜ふかしの玉", ["...1111...", ".11222211.", ".12211121.", "1221111111", "1211111111", "1111111121", "1111111221", ".11111221.", ".11122211.", "...1111..."], "#ff8a4a"),
    ("伝説の護石", ["....11....", "...1221...", "3.112211.3", "3312222133", ".31222213.", ".31122113.", "3331221333", "3..1221..3", "....11....", "....33...."], "#ffe04a")]
TH = (1, 5, 15, 40, 80)
rank = lambda c: sum(c >= t for t in TH)


def item(r, x, y, u):
    n, g, c = ITEM[r - 1]
    return grid(g, x, y, u, lambda v, i, j: {"1": c, "2": mix(c, "#ffffff", .62), "3": mix(c, "#3a1a10", .42)}[v], outline="#140a08")


def deck():
    o = R(0, 0, 1280, 720, "#8fdcee") + P("M0 210Q200 150 420 196T900 170T1280 206V420H0Z", "#c9f0f4") + P("M0 290Q240 240 520 280T1280 262V460H0Z", "#eefaf6")
    o += R(150, 0, 22, 430, "#6d4a30") + R(560, 0, 18, 430, "#6d4a30") + P("M172 40Q400 120 560 40V200Q380 280 172 210Z", "#efe4c6") + P("M172 90Q400 170 560 90V120Q400 200 172 122Z", "#c4483c") + "".join(P(f"M161 0L{x} 430", "none", 'stroke="#8a6a44" stroke-width="4"') for x in (20, 330)) + P("M569 0L740 430", "none", 'stroke="#8a6a44" stroke-width="4"')
    o += R(0, 424, 1280, 296, "#7d5636") + "".join(R(0, 430 + k * 38, 1280, 34, ("#8d6340", "#96704a", "#865c3a")[k % 3]) + "".join(R((k * 173 + j * 260) % 1280, 430 + k * 38, 3, 34, "#4f331d") for j in range(5)) for k in range(8))
    o += R(0, 396, 1280, 34, "#5c3b23") + "".join(R(30 + k * 118, 366, 24, 64, "#6d4a30") + R(26 + k * 118, 358, 32, 12, "#c9a23c") for k in range(11))
    return o + world.night_sky(672, 96, 40, 50, 260) + R(0, 0, 1280, 720, "url(#weave)") + world.falling(18)


CHEST = ["...111111111111...", "..12222222222221..", ".1222222222222221.", ".1333333333333331.", ".1222222442222221.", "111111114411111111", "122222214412222221", "122222211112222221", "133333333333333331", "122222222222222221", "122222222222222221", "111111111111111111"]


def box(D):
    days = D["calendar"]; per = 92; pages_ = [days[max(0, e - per):e] for e in range(len(days), 0, -per)][:4]; n = len(pages_); sec = 5
    css = f"@keyframes pg{{0%{{visibility:visible}}{100 / n:.3f}%,100%{{visibility:hidden}}}}.pg{{visibility:hidden;animation:pg {n * sec}s step-end infinite}}" + "".join(f".d{i}{{animation-delay:{(i - n) * sec if i else 0}s}}" for i in range(n)) + "@keyframes cur{50%{opacity:.35}}.cur{animation:cur .9s infinite}@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-5px)}}.hop{animation:hop .8s infinite}@media(prefers-reduced-motion:reduce){*{animation:none!important}.d0{visibility:visible}}"
    o = "<defs>" + "".join(f'<g id="i{r}">{item(r, 0, 0, 3.6)}</g>' for r in range(1, 6)) + "</defs>" + deck() + gold(1094, 14, f"{D['now']}pt")
    o += '<ellipse cx="560" cy="566" rx="150" ry="18" fill="#2c1808" opacity=".5"/>' + grid(CHEST, 470, 432, 10.5, lambda v, i, j: {"1": "#4a2c18", "2": "#a8703c", "3": "#d9b04a", "4": "#f7e08a"}[v]) + f'<g class="hop">{ai("Claude", 398, 560, 1.2)}</g>' + ai("Codex", 288, 548, 1.1) + ai("Agy", 180, 566, 1.15) + f'<g class="hop">{ai("Muse", 74, 556, 1.05)}</g>'
    X, Y, W, H = 756, 56, 500, 640
    o += R(X, Y, W, H, "#3a1516", 'opacity=".95" stroke="#1a0808" stroke-width="5"') + R(X + 5, Y + 5, W - 10, H - 10, "none", 'stroke="#a5302a" stroke-width="3"') + R(X + 7, Y + 7, W - 14, 46, "#6d1d1c") + "".join(curl(a, b, "#f2d23c", p, q, 3.4) for a, p in ((X - 4, 1), (X + W + 4, -1)) for b, q in ((Y - 4, 1), (Y + H + 4, -1)))
    o += T("アイテムボックス", X + 20, Y + 40, 27, "#f2c93c", w=820, maxw=190) + T("1マス＝1日", X + 222, Y + 39, 21, "#f6e9d0", w=740, maxw=100) + key(X + 330, Y + 21, "L") + key(X + W - 38, Y + 21, "R")
    for j in range(10):
        for i in range(10): o += R(X + 16 + i * 47, Y + 64 + j * 47, 44, 44, "#54211f", 'rx="4"')
    for k, pg in enumerate(pages_):
        g = T(f"{k + 1} / {n}", X + 407, Y + 40, 25, "#fff", "m", 680, 2); best = max(range(len(pg)), key=lambda i: (pg[i][1], i)); tot = sum(c for _, c in pg)
        for i, (d, c) in enumerate(pg):
            if c: g += f'<use href="#i{rank(c)}" x="{X + 20 + i % 10 * 47}" y="{Y + 68 + i // 10 * 47}"/>'
        cx, cy = X + 16 + best % 10 * 47, Y + 64 + best // 10 * 47
        g += f'<rect x="{cx}" y="{cy}" width="44" height="44" rx="6" fill="none" stroke="#ffd83a" stroke-width="5" class="cur"/>'
        fmt = lambda d: f"{int(d[5:7])}/{int(d[8:])}"
        g += T(f"{fmt(pg[0][0])}〜{fmt(pg[-1][0])}", X + 20, Y + 584, 24, "#f6f0e4", w=720) + T("この期間の貢献", X + 262, Y + 584, 21, "#5fb0f0", w=800) + T(f"{tot}回", X + W - 20, Y + 584, 24, "#f6f0e4", "r", 740)
        d, c = pg[best]; r = rank(c) or 1
        p = R(24, 56, 560, 232, "#10292c", 'opacity=".93" stroke="#0a1416" stroke-width="5"') + R(29, 61, 550, 222, "none", 'stroke="#3f8f9b" stroke-width="3"') + "".join(curl(a, b, "#f2d23c", s, q, 3) for a, s in ((20, 1), (588, -1)) for b, q in ((52, 1), (292, -1)))
        p += R(46, 78, 76, 76, "#080808", 'stroke="#6d6558" stroke-width="2"') + item(r, 54, 86, 6) + T(ITEM[r - 1][0], 142, 108, 29, "#fff", w=780) + T(f"RARE {r * 2 - 1}", 142, 146, 25, "#d9c62f", w=760) + T("所持数", 300, 146, 23, "#3f9cf0", w=840) + T(f"×{c}", 390, 146, 26, "#ff5148", w=780)
        for q, t in enumerate((f"{int(d[:4])}年{int(d[5:7])}月{int(d[8:])}日に手に入れた、" if c else "この3か月は、まだ空っぽ。", "この3か月でいちばんの大物。" if c else "次の狩りを待っている。", "1マスが1日分。働いた日ほどレアになる。")): p += T(t, 48, 192 + q * 35, 24.4, "#f6f6f2", w=720, maxw=520)
        o += f'<g class="pg d{k}">{g}{p}</g>'
    o += R(X + 14, Y + 548, W - 28, 2, "#a5302a")
    leg = "".join(item(r, X + 20 + (r - 1) * 93, Y + 600, 2.5) + T(f"{TH[r - 1]}回〜", X + 50 + (r - 1) * 93, Y + 621, 18.5, "#e8dcc8", w=720) for r in range(1, 6))
    return svg("1年分の活動をアイテムにしたボックス", frame(o + leg, 24, 604, 700, 92) + T("この1年で集めたアイテムです。", 42, 640, 24, "#f6f6f2", w=720) + T("3か月ずつ、4ページに分かれています。", 42, 676, 24, "#f6f6f2", w=720), css)
