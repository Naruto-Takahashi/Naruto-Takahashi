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
import items


def deck():
    """airship deck above a sea of clouds"""
    o = '<linearGradient id="air" x2="0" y2="1"><stop offset="0" stop-color="#5fd0ea"/><stop offset="1" stop-color="#e8fbfb"/></linearGradient>' + R(0, 0, 1280, 720, "url(#air)")
    for y, c, k in ((286, "#d5f1f2", 0), (330, "#b9dfe3", 60), (392, "#e9f8f6", 20), (470, "#a9d2d8", 90), (550, "#d9f0ef", 40)):
        o += P(f"M-20 {y}" + "".join(f"q{40 + (i * 37 + k) % 30} {-26 - (i * 53 + k) % 22} {92 + (i * 29) % 40} 0" for i in range(13)) + "V720H-20Z", c)
    # stern steps with the blue runner
    for k in range(5): o += poly([(150 - k * -14, 330 - k * 20), (510 - k * 14, 330 - k * 20), (510 - k * 14, 312 - k * 20), (150 + k * 14, 312 - k * 20)], ("#6a4a30", "#7a5638")[k % 2]) + R(150 + k * 14, 309 - k * 20, 360 - k * 28, 4, "#a67c4e") + poly([(284 + k * 3, 330 - k * 20), (376 - k * 3, 330 - k * 20), (376 - k * 3, 310 - k * 20), (284 + k * 3, 310 - k * 20)], ("#2f8f97", "#3aa5ab")[k % 2])
    # planks run to one vanishing point
    vx, vy = 330, 120
    at = lambda x, y: (round(vx + (x - vx) * (y - vy) / (720 - vy), 1), y)
    L, Q = -620, 1090
    o += poly([at(L, 330), at(Q, 330), at(Q, 720), at(L, 720)], "#8a6240")
    for i, x in enumerate(range(L, Q, 90)):
        o += poly([at(x, 330), at(x + 86, 330), at(x + 86, 720), at(x, 720)], ("#9a7048", "#8b633f", "#a57a50", "#80593a")[i * 7 % 4])
        for k in range(2):
            y = 350 + (i * 97 + k * 190) % 350; p, q = at(x, y), at(x + 86, y)
            o += P(f"M{p[0]} {y}H{q[0]}", "none", 'stroke="#4c3320" stroke-width="3"')
    o += poly([at(130, 330), at(530, 330), at(530, 720), at(130, 720)], "#2b8a92", 'opacity=".9"') + "".join(P("M{} {}L{} {}".format(*at(x, 330), *at(x, 720)), "none", 'stroke="#e2c06a" stroke-width="4"') for x in (160, 500))
    for y in (372, 440, 540):
        k = (y - vy) / 600; o += poly([(330, y - 26 * k), (330 + 80 * k, y), (330, y + 26 * k), (330 - 80 * k, y)], "none", f'stroke="#e2c06a" stroke-width="{5 * k:.1f}"')
    # rail, bollards and rope on the open side
    a, b = at(Q, 330), at(Q, 720)
    o += poly([a, (a[0] + 16, 322), (b[0] + 60, 700), b], "#5d3f28") + poly([a, (a[0] + 16, 322), (a[0] + 20, 314), (a[0], 318)], "#c9a86a")
    posts = [(at(Q, y)[0] + 8, y, (y - vy) / 600) for y in (340, 400, 490, 610)]
    for (x, y, k), (x2, y2, k2) in zip(posts, posts[1:]): o += P(f"M{x} {y - 60 * k}Q{(x + x2) / 2} {(y + y2) / 2 + 10} {x2} {y2 - 60 * k2}", "none", f'stroke="#d8c8a0" stroke-width="{8 * k:.1f}"')
    for x, y, k in posts: o += R(x - 14 * k, y - 80 * k, 32 * k, 84 * k, "#4b4a50") + R(x - 20 * k, y - 96 * k, 44 * k, 26 * k, "#77767e")
    # rigging and a pennant
    o += "".join(P(d, "none", 'stroke="#c8b78c" stroke-width="6"') + P(d, "none", 'stroke="#8d7b52" stroke-width="6" stroke-dasharray="3 7"') for d in ("M700 0L590 330", "M760 0L640 330", "M40 0L-10 420", "M90 0L130 330"))
    o += "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="20" fill="#a48f60" transform="rotate(18 {x} {y})"/>' for x, y in ((668, 96), (722, 104)))
    o += P("M604 300L686 60L756 84V322L700 296L664 330L640 298Z", "#23808a") + P("M614 292L690 72L752 92V108L698 92L632 288Z", "#e6d8a8") + poly([(716, 150), (744, 190), (716, 230), (688, 190)], "#c4583a", 'stroke="#e6d8a8" stroke-width="5"') + '<circle cx="716" cy="190" r="10" fill="#e6d8a8"/>'
    return o + world.night_sky(672, 40, 26, 50, 260, .5) + R(0, 0, 1280, 720, "url(#weave)") + world.falling(18)


def chest():
    """the item box: lid propped ajar on iron posts, cream bevels, hanging hasp; drawn on a 1200 grid"""
    G, G2, C, C2, I, I2, I3 = "#b98634", "#cf9c49", "#f6e6bd", "#d9c08a", "#4b4c63", "#6d7088", "#2b2b3a"
    # rug
    o = poly([(-170, 900), (420, 560), (1420, 800), (820, 1330)], "#7a2f12") + poly([(-140, 896), (420, 574), (1390, 806), (816, 1300)], "#c65a1e") + "".join(poly([(430 + (x - 430) * k, 900 + (y - 900) * k) for x, y in ((-140, 896), (420, 574), (1390, 806), (816, 1300))], "none", 'stroke="#efb93c" stroke-width="12"') for k in (.93, .8))
    o += "".join(P(f"M{x} {y}l40 22v-34l-22 -12v18", "none", 'stroke="#6e240c" stroke-width="10"') for x, y in ((40, 960), (150, 1016), (260, 1072), (370, 1128), (480, 1184)))
    o += poly([(60, 760), (780, 1160), (1190, 930), (1190, 990), (790, 1215), (50, 800)], "#1c0c06", 'opacity=".45"')
    # inside, back wall and posts
    o += poly([(130, 345), (480, 200), (1190, 440), (1190, 480), (820, 665)], "#23160c") + poly([(270, 300), (480, 215), (1100, 440), (1040, 520)], "#5d4220")
    o += R(222, 236, 44, 150, I) + R(728, 470, 44, 146, I) + R(612, 420, 40, 90, I3) + R(222, 236, 12, 150, I2) + R(728, 470, 12, 146, I2)
    # body
    o += poly([(125, 345), (820, 665), (800, 1066), (112, 702)], G) + poly([(820, 665), (1190, 474), (1160, 876), (800, 1066)], G2)
    o += "".join(P(f"M{122 - k * 3} {345 + k * 88}L{818 - k * 5} {665 + k * 98}", "none", 'stroke="#96682a" stroke-width="6"') + P(f"M{818 - k * 5} {665 + k * 98}L{1186 - k * 7} {476 + k * 98}", "none", 'stroke="#ad7c34" stroke-width="6"') for k in (1, 2, 3))
    # iron: joints at the corners, plaques on the faces
    for k in range(4):
        y = 405 + k * 80; o += poly([(121 - k * 2, y - 14), (190, y + 28), (120 - k * 2, y + 22)], I)
        y = 720 + k * 88; o += poly([(816 - k * 5, y - 26), (730, y - 22), (780, y + 6), (816 - k * 5, y + 34), (846, y + 4), (890, y - 36)], I)
    for p in ([(268, 566), (296, 562), (328, 600), (318, 706), (332, 748), (240, 702), (258, 676)], [(368, 630), (430, 664), (500, 688), (488, 724), (504, 760), (490, 806), (430, 778), (362, 742), (378, 704), (362, 676)], [(366, 780), (490, 836), (466, 880), (392, 846)], [(556, 722), (584, 716), (622, 756), (618, 866), (636, 916), (536, 868), (554, 838)], [(952, 760), (990, 722), (1034, 720), (1022, 836), (1034, 868), (916, 930), (940, 886)], [(590, 596), (640, 634), (700, 650), (660, 684), (650, 716), (614, 672)], [(914, 640), (960, 640), (1000, 600), (986, 660), (944, 724), (934, 676)], [(212, 420), (262, 446), (302, 480), (270, 506), (232, 470)], [(1044, 590), (1086, 570), (1090, 614), (1050, 640)]):
        o += poly(p, I) + poly([(x + 5, y + 7) for x, y in p[:3]], I2)
    # rim
    o += P("M125 345L820 665L1190 474", "none", f'stroke="{C}" stroke-width="30" stroke-linejoin="miter"') + P("M125 361L820 682L1190 491", "none", 'stroke="#8d6c33" stroke-width="6"') + P("M125 345L226 303", "none", f'stroke="{C2}" stroke-width="24"')
    # plinth
    o += poly([(78, 698), (112, 690), (800, 1050), (1160, 862), (1180, 880), (790, 1090)], C) + poly([(78, 698), (790, 1088), (782, 1150), (82, 748)], C2) + poly([(790, 1088), (1180, 880), (1182, 926), (782, 1150)], "#e3cd98")
    o += "".join(poly([(x, y), (x + 34, y + 19), (x + 28, y + 60), (x + 4, y + 46)], I) for x, y in ((160, 744), (268, 803), (376, 862), (490, 924), (610, 990))) + "".join(poly([(x, y), (x + 34, y - 18), (x + 26, y + 26), (x + 2, y + 38)], I) for x, y in ((900, 1032), (1040, 957))) + poly([(748, 1066), (790, 1090), (836, 1066), (830, 1122), (782, 1152), (740, 1126)], I)
    # lid
    o += poly([(146, 208), (204, 214), (860, 486), (1190, 452), (1190, 492), (862, 526), (150, 232)], "#a98a52")
    o += poly([(258, 116), (204, 218), (146, 208)], "#cfd0dc") + poly([(258, 116), (882, 362), (860, 490), (204, 218)], C) + poly([(882, 362), (1190, 342), (1190, 456), (860, 490)], "#fff6da")
    o += poly([(258, 116), (530, 116), (1190, 340), (882, 362)], G2) + "".join(P(f"M{258 + k * 68} 116L{882 + k * 77} {362 - k * 5}", "none", 'stroke="#a87830" stroke-width="6"') for k in (1, 2, 3)) + P("M258 116L882 362L1190 342", "none", 'stroke="#fffbe8" stroke-width="8"')
    o += "".join(poly([(x, y), (x + 92, y - 8), (x + 158, y + 16), (x + 60, y + 26)], I) for x, y in ((506, 168), (640, 218), (782, 270)))
    o += poly([(204, 218), (244, 142), (300, 164), (262, 242)], "#e7d3a2") + poly([(806, 332), (882, 362), (860, 490), (784, 458)], "#cfd0dc") + poly([(882, 362), (960, 357), (940, 482), (860, 490)], "#dcdde6")
    # hasp and staple
    o += poly([(404, 486), (520, 530), (530, 590), (566, 648), (470, 634), (392, 588), (346, 540)], I3) + poly([(460, 442), (576, 490), (520, 528), (402, 484)], "#8a8da2") + poly([(384, 518), (464, 550), (440, 560), (396, 546)], "#c9cbd8")
    o += poly([(484, 200), (598, 248), (474, 402), (384, 366)], I) + poly([(484, 200), (510, 212), (408, 376), (384, 366)], I2) + poly([(384, 374), (468, 408), (402, 506), (326, 510), (302, 470)], "#5f6a78", f'stroke="{I3}" stroke-width="8"') + '<circle cx="362" cy="458" r="17" fill="#15151c"/>' + poly([(484, 200), (560, 206), (640, 244), (598, 250)], I3)
    return f'<g transform="translate(524 352) scale(.202)">{o}</g>'


def window(x, y, w, h, fill, c1, c2):
    """menu window: coloured rules above and below, gold scrolls on the corners"""
    o = R(x, y, w, h, fill, 'opacity=".94"') + "".join(R(a, y, 5, h, "#0b0606") for a in (x - 3, x + w - 2))
    for q in (y - 6, y + h - 6): o += R(x - 3, q, w + 6, 13, "#0b0606") + R(x, q + 3, w, 5, c1) + R(x, q + 8, w, 2.4, c2)
    for a in (x - 1, x + w + 1):
        for b in (y, y + h):
            o += R(a - 13, b - 13, 26, 26, "#0b0606")
            f = 1 if a < x + w / 2 else -1
            o += P(f"M{a + 9 * f} {b + 8}H{a - 8 * f}V{b - 8}H{a + 8 * f}V{b + 2}H{a - 1 * f}V{b - 2}", "none", 'stroke="#f7e27a" stroke-width="3.6"')
    return o


def held(c):
    """a stack stops at 99 and turns red there; the little chest shows the full number"""
    if c < 99: return T(str(c), 416, 152, 27, "#fff", w=760)
    o = T("99", 416, 152, 27, "#ff2a20", w=800)
    if c == 99: return o
    g = ["..11111111..", ".1222222221.", "122222222221", "111113311111", "122213312221", "122211112221", "122222222221", "111111111111"]
    return o + grid(g, 462, 132, 2.4, lambda v, i, j: {"1": "#7a1712", "2": "#d8402f", "3": "#ffd9a0"}[v]) + T(str(c), 498, 152, 27, "#fff", w=760)


def box(D):
    days = D["calendar"]; per = 92; pages_ = [days[max(0, e - per):e] for e in range(len(days), 0, -per)][:4]; n = len(pages_); sec = 5
    css = f"@keyframes pg{{0%{{visibility:visible}}{100 / n:.3f}%,100%{{visibility:hidden}}}}.pg{{visibility:hidden;animation:pg {n * sec}s step-end infinite}}" + "".join(f".d{i}{{animation-delay:{(i - n) * sec if i else 0}s}}" for i in range(n)) + "@keyframes cur{50%{opacity:.45}}.cur{animation:cur .9s infinite}@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-5px)}}.hop{animation:hop .8s infinite}@media(prefers-reduced-motion:reduce){*{animation:none!important}.d0{visibility:visible}}"
    kinds = range(len(items.ITEMS))
    o = "<defs>" + "".join(map(items.symbol, kinds)) + "</defs>" + deck() + gold(1094, 8, f"{D['now']}pt") + chest()
    o += '<ellipse cx="462" cy="592" rx="70" ry="10" fill="#24140a" opacity=".5"/>' + hunter(462, 594, .36)
    o += f'<g class="hop">{ai("Claude", 330, 584, 1)}</g>' + ai("Codex", 234, 566, .95) + ai("Agy", 146, 586, 1) + f'<g class="hop">{ai("Muse", 58, 572, .9)}</g>'
    X, Y, W, H = 764, 62, 492, 630
    o += window(X, Y, W, H, "#352020", "#c22a22", "#5d8a1c") + R(X + 3, Y + 8, W - 6, 46, "#70343a")
    o += T("アイテムボックス", X + 14, Y + 41, 28, "#ecc62e", w=820, maxw=196) + T("1マス＝1日", X + 222, Y + 40, 20, "#f6e9d0", w=740, maxw=96) + key(X + 332, Y + 22, "L") + key(X + W - 32, Y + 22, "R")
    gx, gy, u = X + 11, Y + 62, 47
    oct_ = "".join(f"M{gx + i * u + 10} {gy + j * u}h27l9 9v27l-9 9h-27l-9 -9v-27z" for j in range(10) for i in range(10))
    o += P(oct_, "#542429")
    fmt = lambda d: f"{int(d[5:7])}/{int(d[8:])}"
    for k, pg in enumerate(pages_):
        best = max(range(len(pg)), key=lambda i: (pg[i][1], i)); tot = sum(c for _, c in pg)
        cx, cy = gx + best % 10 * u, gy + best // 10 * u
        g = T(f"{k + 1} / {n}", X + 404, Y + 41, 27, "#fff", "m", 680, 2)
        g += P(f"M{cx + 8} {cy - 2}h31l9 9v31l-9 9h-31l-9 -9v-31z", "#542429", 'stroke="#f5b312" stroke-width="6" class="cur"')
        for i, (d, c) in enumerate(pg):
            if c: g += items.use(*items.pick(c), gx + i % 10 * u + 2.5, gy + i // 10 * u + 1.5, 42)
        g += T(f"{fmt(pg[0][0])}〜{fmt(pg[-1][0])}", X + 16, Y + 562, 24, "#f6f0e4", w=720) + T("この期間の貢献", X + 254, Y + 561, 21, "#1f8cff", w=840) + T(f"{tot}回", X + W - 14, Y + 562, 25, "#f6f0e4", "r", 740)
        d, c = pg[best]; r, col = items.pick(c) or (0, items.ITEMS[0][2][0])
        p = window(28, 62, 552, 226, "#1d3c42", "#3f8fa8", "#173a48")
        p += R(48, 84, 76, 76, "#050505", 'stroke="#6d6558" stroke-width="2.4"') + items.use(r, col, 54, 90, 64) + T(items.ITEMS[r][1], 140, 114, 30, "#fff", w=780) + T(f"RARE {r + 1}", 140, 152, 26, "#ecdf3a" if r > 1 else "#fff", w=760) + T("所持数", 284, 152, 24, "#1f8cff", w=840) + T("×", 392, 152, 26, "#fff", w=700) + held(c)
        for q, t in enumerate((f"{int(d[:4])}年{int(d[5:7])}月{int(d[8:])}日に手に入れた、" if c else "この3か月は、まだ空っぽ。", "この3か月でいちばんの大物。" if c else "次の狩りを待っている。", "働いた日ほど、珍しいアイテムになる。")): p += T(t, 48, 200 + q * 34, 24.4, "#f6f6f2", w=720, maxw=510)
        o += f'<g class="pg d{k}">{g}{p}</g>'
    # legend: few to many
    o += T("1回", X + 16, Y + 604, 20, "#e8dcc8", w=740) + T(f"{items.ITEMS[-1][0]}回〜", X + W - 14, Y + 604, 20, "#e8dcc8", "r", 740)
    o += "".join(items.use(k, items.ITEMS[k][2][0], X + 56 + k * 34, Y + 581, 31) for k in kinds)
    return svg("1年分の活動をアイテムにしたボックス", frame(o, 24, 604, 700, 92) + T("この1年で集めたアイテムです。", 42, 640, 24, "#f6f6f2", w=720) + T("3か月ずつ、4ページに分かれています。", 42, 676, 24, "#f6f6f2", w=720), css)
