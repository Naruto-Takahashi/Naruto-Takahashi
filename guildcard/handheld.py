"""The opening movie inside an open New Nintendo 3DS LL (metallic black), seen from the front.
Upper screen plays the movie; the touch screen below follows the scene. Measured in the console's own millimetres
(body 160 x 93.5 per half, screens 106.2 x 63.72 and 84.96 x 63.72), drawn at 8 units per millimetre."""
import re
import draw, hunt, items, opening, world
from pages import *

U = 8
UP = (26.9, 13.54, 106.2, 63.72)  # upper screen x y w h, mm
LO = (37.52, 97.54, 84.96, 63.72)  # touch screen
LOOP = opening.LOOP
kf = opening.kf
AI = {"Claude": "#ff9a5c", "Codex": "#8f8bff", "Agy": "#ffd24a", "Muse": "#3fb2ff"}


ARITY = {"M": 2, "L": 2, "H": 1, "V": 1, "Q": 4, "C": 6, "Z": 0}


def lean(svg):
    """rewrite every path as whole-unit relative steps: the same shape at this size, about half the bytes"""
    def one(m):
        out, cx, cy, sx, sy = [], 0, 0, 0, 0
        for c, args in re.findall(r"([MLHVQCZ])([^MLHVQCZ]*)", m.group(1)):
            v = [round(float(x)) for x in re.findall(r"-?\d*\.?\d+", args)]
            if c == "Z": out.append("z"); cx, cy = sx, sy; continue
            for i in range(0, len(v), ARITY[c]):
                g = v[i:i + ARITY[c]]
                if c == "H": out.append(f"h{g[0] - cx}"); cx = g[0]; continue
                if c == "V": out.append(f"v{g[0] - cy}"); cy = g[0]; continue
                if c != "M" and g[-2:] == [cx, cy] and all(q == (cy if k % 2 else cx) for k, q in enumerate(g)): continue  # nothing left after rounding
                out.append(("l" if c == "M" and i else c.lower()) + " ".join(str(q - (cy if k % 2 else cx)) for k, q in enumerate(g)).replace(" -", "-"))
                cx, cy = g[-2], g[-1]
                if c == "M" and not i: sx, sy = cx, cy
        d, last = "", ""
        for seg in out:  # a repeated command letter can go
            if seg[0] == last and seg[0] != "z": seg = ("" if seg[1] == "-" else " ") + seg[1:]
            elif seg[0] != "z": last = seg[0]
            d += seg
        return ' d="' + d + '"'
    return re.sub(r' d="([^"]*)"', one, svg)


GLYPHS, FIGS, NEED = {}, {}, set()  # drawn once per file, placed with <use>
EM = 40


def T(s, x, y, size=25.5, fill="#231815", a="l", w=640, ls=0, maxw=0, extra=""):
    """same lettering as draw.T, but each glyph is kept once and placed by <use>; one weight keeps the set small"""
    w = 600 if w <= 650 else 780
    W = draw.width(s, EM, w, ls * EM / size); q = min(1, maxw / (W * size / EM)) if maxw and W else 1
    x0 = -(W * q if a == "r" else W * q / 2 if a == "m" else 0); o = ""
    for ch in s:
        if ch != " ":
            if (ch, w) not in GLYPHS: GLYPHS[ch, w] = (f"n3c{len(GLYPHS)}", re.sub(r' fill="[^"]*"', "", lean(draw.T(ch, 0, 0, EM, "#000", "l", w)), 1))
            o += f'<use href="#{GLYPHS[ch, w][0]}" x="{x0:.1f}"/>' if q == 1 else f'<use href="#{GLYPHS[ch, w][0]}" transform="translate({x0:.1f} 0) scale({q:.3f} 1)"/>'
        x0 += (draw.width(ch, EM, w) + ls * EM / size) * q
    return f'<g fill="{fill}" transform="translate({x:g} {y:g}) scale({size / EM:.4g})"{" " + extra if extra else ""}>{o}</g>'


def fig(n, x, y, s):
    """a companion, drawn once"""
    if n not in FIGS: FIGS[n] = (f"n3a{len(FIGS)}", ai(n, 0, 0, 1))
    return f'<use href="#{FIGS[n][0]}" transform="translate({x:.1f} {y:.1f}) scale({s:.3f})"/>'


def icon(n, x, y, u=2.7): return fig(n, x + 6 * u, y + 10 * u, u * .118)


def keep():
    o = "".join(g.replace("<path ", f'<path id="{i}" ', 1) for i, g in GLYPHS.values()) + "".join(f'<g id="{i}">{g}</g>' for i, g in FIGS.values())
    return o + "".join(items.symbol(k).replace('id="i', 'id="n3i') for k in sorted(NEED))


def cues(svg):
    """scene changes, read back from the movie's own keyframes so both screens stay in step"""
    def at(name):
        m = re.search(r"@keyframes %s\{(.*?)\}\.%s\{" % (name, name), svg)
        if not m: raise RuntimeError(f"handheld: no {name} in the movie")
        return [float(p) * LOOP / 100 for p in re.findall(r"([\d.]+)%\{", m.group(1))]
    a, c, d, r = at("actA"), at("actC"), at("actD"), at("actR")
    if len(a) < 7 or len(c) < 6 or len(d) < 2 or len(r) < 7: raise RuntimeError("handheld: the movie's timing changed shape")
    q = dict(load=a[2], sheet=c[1], go=c[4], stamp=d[1], rec=r[2], end=r[4])
    if not 0 < q["load"] < q["sheet"] < q["go"] <= opening.HUNT < q["stamp"] < q["rec"] < q["end"] < LOOP: raise RuntimeError(f"handheld: scenes out of order {q}")
    return q


def tm(s, x, y, size, fill, a="l", w=700):
    """text placed in millimetres"""
    return T(s, x, y, size, fill, a, w)


def show(name, spans, first=False):
    """visible only inside the given (start, end) seconds; first = the still frame shows it"""
    on = lambda t: any(a <= t < b for a, b in spans)
    st = [(0, on(0))]
    for t in sorted({x for s in spans for x in s if 0 < x < LOOP}): st += [(t - .01, on(t - .02)), (t, on(t))]
    st = [(t, f"visibility:{'visible' if v else 'hidden'}") for t, v in st + [(LOOP, on(LOOP - .02))]]
    return kf(name, st) + f".{name}{{visibility:{'visible' if first else 'hidden'}}}"


def press(name, times, d=.16, move="translateY(.5px)"):
    st = [(0, "transform:none")]
    for t in times: st += [(t - .02, "transform:none"), (t, f"transform:{move}"), (t + d, f"transform:{move}"), (t + d + .05, "transform:none")]
    return kf(name, st)


# ---- the console -----------------------------------------------------------
def defs():
    lg = lambda i, stops, a='x2="0" y2="1"': f'<linearGradient id="{i}" {a}>' + "".join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity={chr(34)}{q}{chr(34)}" if q != 1 else ""}/>' for o, c, q in stops) + "</linearGradient>"
    rg = lambda i, stops, a="": f'<radialGradient id="{i}" {a}>' + "".join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity={chr(34)}{q}{chr(34)}" if q != 1 else ""}/>' for o, c, q in stops) + "</radialGradient>"
    o = lg("n3B", ((0, "#2d3035", 1), (.45, "#212327", 1), (1, "#18191c", 1)))
    o += lg("n3L", ((0, "#26282d", 1), (.5, "#1e2023", 1), (1, "#151619", 1)))
    # a soft sheen across the metallic paint
    o += lg("n3S", ((0, "#fff", 0), (.38, "#fff", .07), (.5, "#fff", .02), (.62, "#fff", .06), (1, "#fff", 0)), 'x1="0" y1="0" x2="1" y2=".55"')
    o += lg("n3G", ((0, "#fff", .1), (.3, "#fff", .03), (.31, "#fff", 0), (1, "#fff", 0)), 'x1="0" y1="0" x2=".7" y2="1"')
    o += lg("n3H", ((0, "#08090a", 1), (.08, "#2a2d32", 1), (.24, "#5a5f67", 1), (.36, "#33363b", 1), (.7, "#16171a", 1), (.88, "#24262a", 1), (1, "#09090b", 1)))
    o += rg("n3K", ((0, "#4a4e55", 1), (.7, "#2c2f34", 1), (1, "#1d1f23", 1)), 'cx=".4" cy=".35" r=".75"')
    o += rg("n3C", ((0, "#6b7078", 1), (.75, "#45494f", 1), (1, "#2c2e33", 1)), 'cx=".4" cy=".35" r=".75"')
    o += rg("n3W", ((0, "#000", .55), (1, "#000", 0)))
    # metallic flake, fine enough to read as texture rather than dots
    rnd = random.Random(4); dots = lambda n: "".join(f"M{rnd.uniform(0, 9):.2f} {rnd.uniform(0, 9):.2f}h{(q := rnd.uniform(.1, .2)):.2f}v{q:.2f}h-{q:.2f}z" for _ in range(n))
    o += f'<pattern id="n3F" width="9" height="9" patternUnits="userSpaceOnUse"><path d="{dots(26)}" fill="#c8d2e6" opacity=".2"/><path d="{dots(18)}" fill="#fff" opacity=".1"/><path d="{dots(22)}" fill="#000" opacity=".3"/></pattern>'
    return o + '<pattern id="n3T" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M0 16L16 0" stroke="#2a201c" stroke-width="2"/></pattern>'


def btn(x, y, r, label="", col="#fff", fill="url(#n3K)", cls=""):
    """round button with its letter, raised from the face; only the cap moves when pressed"""
    o = f'<circle cx="{x}" cy="{y + .35}" r="{r + .25}" fill="#000" opacity=".6"/><g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#08090a" stroke-width=".22"/>'
    o += P(f"M{x - r * .72:.2f} {y - r * .45:.2f}A{r * .85:.2f} {r * .85:.2f} 0 0 1 {x + r * .5:.2f} {y - r * .74:.2f}", "none", 'stroke="#fff" stroke-width=".22" opacity=".22" stroke-linecap="round"')
    return o + (tm(label, x, y + r * .42, r * 1.05, col, "m", 600) if label else "") + "</g>"


def panel(d, edge):
    """a raised plate in the body's own paint, lit on its upper edge"""
    return P(d, "url(#n3L)") + P(d, "url(#n3F)") + P(d, "#fff", 'opacity=".035"') + P(d, "none", f'stroke="#000" stroke-width=".45" opacity=".7"') + P(d, "none", f'stroke="{edge}" stroke-width=".2" transform="translate(0 .25)" opacity=".6"')


def body(cue):
    n = world.NIGHT
    rim = "#7c838e" if n else "#45484e"
    up = "M0 16A16 16 0 0 1 16 0H144A16 16 0 0 1 160 16V80.2H0Z"
    lo = "M0 91.6H160V157A15.6 15.6 0 0 1 144.4 172.6H15.6A15.6 15.6 0 0 1 0 157Z"
    o = "" if n else P("M0 16A16 16 0 0 1 16 0H144A16 16 0 0 1 160 16V157A15.6 15.6 0 0 1 144.4 172.6H15.6A15.6 15.6 0 0 1 0 157Z", "#000", 'transform="translate(0 1.1)" opacity=".22"') + f'<ellipse cx="80" cy="173" rx="74" ry="2.4" fill="url(#n3W)"/>'
    # lid: paint, flake, sheen and a lit rim
    o += P(up, "url(#n3B)") + P(up, "url(#n3F)") + P(up, "url(#n3S)") + P(up, "none", f'stroke="{rim}" stroke-width=".32"')
    o += P("M.6 16A15.4 15.4 0 0 1 16 .6H144A15.4 15.4 0 0 1 159.4 16", "none", 'stroke="#fff" stroke-width=".3" opacity=".22"')
    # rubber feet, camera, infrared lamp
    for x in (41.8, 118.2): o += f'<circle cx="{x}" cy="4.6" r="2.1" fill="#111214" stroke="#45494f" stroke-width=".25"/><circle cx="{x - .5}" cy="4.1" r=".8" fill="#fff" opacity=".1"/>'
    o += '<circle cx="80" cy="4.8" r="2.6" fill="#08090a" stroke="#4a4e55" stroke-width=".3"/><circle cx="80" cy="4.8" r="1.3" fill="#1b2230"/><circle cx="79.6" cy="4.4" r=".45" fill="#9fb4d8" opacity=".55"/>'
    o += '<circle cx="83.6" cy="4.8" r=".85" fill="#0b0b0d" stroke="#3a3d42" stroke-width=".2"/><circle cx="83.6" cy="4.8" r=".35" fill="#3a1418"/>'
    for x in (12.1, 147.9):
        for y in (10.4, 76.9): o += R(x - 1.5, y - 1.5, 3, 3, "#141518", 'rx=".9" stroke="#3b3f45" stroke-width=".18"')
        o += "".join(f'<circle cx="{x + a}" cy="{38.5 + b}" r=".62" fill="#050506"/>' for a, b in ((0, -3.8), (-3.8, 0), (0, 0), (3.8, 0), (0, 3.8)))
    # the two sliders on the side edges, with their printed marks
    o += R(-.5, 52, 1.1, 16, "#060607", 'rx=".4"') + R(-.75, 58.6, 1.4, 2.8, "#5b6068", 'rx=".3"')
    o += R(159.4, 52, 1.1, 16, "#060607", 'rx=".4"') + R(159.35, 64.6, 1.4, 2.8, "#8d9299", 'rx=".3"')
    for x, s in ((5.1, 1), (154.9, -1)): o += poly([(x, 54), (x + s * 1.5, 54), (x, 65)], "#4a4e55")
    o += tm("VOL.", 7, 61.6, 2.2, "#5d626a", w=700) + tm("OFF", 5.4, 67.6, 1.8, "#5d626a", w=700) + tm("3D", 153, 61.6, 2.2, "#5d626a", "r", 700) + tm("OFF", 154.6, 67.6, 1.8, "#5d626a", "r", 700)
    # plate round the upper screen, then the glass with its black border
    o += panel("M25.3 9.7H134.7Q136.5 9.7 136.5 11.5V80.2H23.5V11.5Q23.5 9.7 25.3 9.7Z", "#5a5f67")
    o += R(UP[0] - .9, UP[1] - .9, UP[2] + 1.8, UP[3] + 1.8, "#050506", 'rx=".5"') + R(UP[0] - .9, UP[1] - .9, UP[2] + 1.8, UP[3] + 1.8, "url(#n3G)", 'rx=".5"')
    # lower half, then the hinge barrel across the whole width: two knuckles of the lid, the long one of the base
    o += P(lo, "url(#n3L)") + P(lo, "url(#n3F)") + P(lo, "url(#n3S)", 'opacity=".7"') + P(lo, "none", f'stroke="{rim}" stroke-width=".32"')
    for a, b, rr in ((0, 15.6, 3), (15.9, 144.5, .6), (144.8, 160, 3)):
        l = rr if a == 0 else .6; r_ = rr if b == 160 else .6
        d = f"M{a + l} 80.2H{b - r_}Q{b} 80.2 {b} {80.2 + r_}V{91.6 - r_}Q{b} 91.6 {b - r_} 91.6H{a + l}Q{a} 91.6 {a} {91.6 - l}V{80.2 + l}Q{a} 80.2 {a + l} 80.2Z"
        o += P(d, "url(#n3H)", f'stroke="{rim if a in (0, 144.8) else "#050506"}" stroke-width=".25"') + R(a + 1, 82.6, b - a - 2, .3, "#fff", 'opacity=".16"')
    o += R(0, 80, 160, .35, "#000", 'opacity=".7"')
    o += f'<rect x="151.3" y="85.75" width="1.8" height="1.1" rx=".4" fill="#141518" stroke="#3b3f45" stroke-width=".15"/><rect x="151.3" y="85.75" width="1.8" height="1.1" rx=".4" fill="#46b6ff" class="n3N"/>'
    # raised plate round the touch screen, running out to the front edge
    o += panel("M34.1 92.8H125.9Q127.3 92.8 127.3 94.2V172.6H32.7V94.2Q32.7 92.8 34.1 92.8Z", "#5a5f67")
    o += R(LO[0] - .9, LO[1] - .9, LO[2] + 1.8, LO[3] + 1.8, "#050506", 'rx=".5"') + R(LO[0] - .9, LO[1] - .9, LO[2] + 1.8, LO[3] + 1.8, "url(#n3G)", 'rx=".5"')
    o += R(74.65, 165.05, 10.7, 5.1, "#17181b", 'rx="2.5" stroke="#3d4147" stroke-width=".25"') + P("M78.6 168.6V167.2L80 166L81.4 167.2V168.6H80.5V167.8H79.5V168.6Z", "#9aa0a8")
    o += '<circle cx="118.1" cy="167.6" r=".45" fill="#000"/>' + tm("MIC", 118.1, 166.4, 1.4, "#5d626a", "m", 700)
    # power, charge and wireless lamps along the front edge
    for x, c in ((126.5, "#46b6ff"), (134.5, "#2a1d17"), (142.3, "#ffbf3a")):
        o += R(x - 1.2, 171.5, 2.4, .7, c, 'rx=".3"') + (R(x - 2, 171.1, 4, 1.5, c, 'rx=".7" opacity=".25"') if c != "#2a1d17" else "")
    # slide pad and D-pad
    o += '<circle cx="16.8" cy="109.2" r="11.1" fill="#0c0d0f"/><circle cx="16.8" cy="108.9" r="11.1" fill="none" stroke="#3d4147" stroke-width=".3"/><circle cx="16.8" cy="108.9" r="9.6" fill="#121316" stroke="#000" stroke-width=".3"/><circle cx="16.8" cy="109.4" r="7.2" fill="#000" opacity=".7"/>'
    cap = '<circle cx="16.8" cy="108.9" r="7" fill="url(#n3K)" stroke="#060607" stroke-width=".25"/><circle cx="16.8" cy="108.9" r="5.6" fill="url(#n3C)" opacity=".25"/>'
    o += f'<g class="n3P">{cap}{P("M11.4 105.6A6.2 6.2 0 0 1 19.6 103.3", "none", "stroke=\"#fff\" stroke-width=\".35\" opacity=\".25\" stroke-linecap=\"round\"")}</g>'
    dp = "M13.4 124.7H20.2V131.1H26.6V137.9H20.2V144.3H13.4V137.9H7V131.1H13.4Z"
    o += P(dp, "#000", 'transform="translate(0 .45)" opacity=".7"') + P(dp, "url(#n3K)", 'stroke="#060607" stroke-width=".25" stroke-linejoin="round"')
    o += P("M16.8 126.4v2.6M16.8 140v2.6M8.7 134.5h2.6M22.3 134.5h2.6", "none", 'stroke="#8d939b" stroke-width=".35" opacity=".8"')
    # C-stick, ABXY, START / SELECT
    o += '<circle cx="134.9" cy="100.2" r="3.4" fill="#08090a" stroke="#3d4147" stroke-width=".25"/>' + btn(134.9, 100.2, 2.6, fill="url(#n3C)")
    for l, dx, dy, c in (("X", 0, -8.3, "#4e8cff"), ("Y", -8.6, 0, "#35b858"), ("A", 8.6, 0, "#ff4a4a"), ("B", 0, 8.1, "#f2c230")):
        o += btn(143.5 + dx, 117.9 + dy, 4, l, c, cls=f"n3{l}")
    for y, l in ((144, "START"), (153.9, "SELECT")): o += btn(134.9, y, 2.5) + tm(l, 138, y + 1, 2.2, "#666b73", w=700)
    return o


# ---- the touch screen, 640 x 480 -------------------------------------------
INK, GOLD, BLUE, CREAM = "#fbf6ea", "#a8884e", "#5cb4ff", "#f4e6c8"


def frame_(x, y, w, h, title=None, tw=150):
    """panel cut like the game's menus: dark red-brown, a gold rule and a red title tab"""
    o = R(x, y, w, h, "#2b1f1b", 'rx="5" stroke="#0a0605" stroke-width="3"') + R(x + 4, y + 4, w - 8, h - 8, "none", f'rx="3" stroke="{GOLD}" stroke-width="1.6" opacity=".85"')
    if title: o += R(x + 4, y + 4, tw, 34, "#7c1e17", 'rx="3"') + R(x + 4, y + 37, w - 8, 1.6, GOLD) + T(title, x + 14, y + 30, 23, CREAM, w=820, maxw=tw - 18)
    return o


def ground():
    return R(0, 0, 640, 480, "#120d0c") + R(0, 0, 640, 480, "url(#n3T)")


def s_save(D):
    """touch screen at the save select: the card being chosen, with its party"""
    o = ground() + frame_(16, 16, 608, 300, "ギルドカード", 170)
    o += R(36, 68, 568, 232, "#f3dfa0", 'rx="8" stroke="#fba81a" stroke-width="4" class="n3t"') + R(44, 76, 552, 216, "none", 'rx="4" stroke="#c08a1c" stroke-width="1.6"')
    o += band(56, 88, 250, 40, "#2d8a5f", 2, 6, 7) + T(D["name"], 181, 118, 28, "#f2fbf5", "m", 700, maxw=200) + T(D["title"], 330, 118, 26, "#3b2a14", w=760, maxw=250)
    o += T("HR", 60, 170, 26, "#1f7a4e", w=800) + T(str(D["hr"]), 300, 170, 30, "#231815", "r", 760) + R(56, 178, 248, 2, "#6d5a2c")
    o += T("プレイ日数", 330, 170, 24, "#1f7a4e", w=800) + T(f"{D['days']}日", 584, 170, 28, "#231815", "r", 760, maxw=110) + R(326, 178, 262, 2, "#6d5a2c")
    t = D["team"][:5]; w = 520 / len(t)
    for k, m in enumerate(t):
        x = 60 + w * k + w / 2
        o += f'<ellipse cx="{x:.1f}" cy="284" rx="{min(40, w * .4):.1f}" ry="6" fill="#6d5a2c" opacity=".35"/>' + fig(m["name"], x, 284, min(.82, w / 130))
    o += f'<circle cx="320" cy="184" r="20" fill="none" stroke="#fff" stroke-width="5" class="n3r"/>'
    for x, k, l in ((16, "A", "決定"), (328, "B", "もどる")):
        o += frame_(x, 330, 296, 132) + f'<circle cx="{x + 84}" cy="396" r="25" fill="#f4f4f4"/>' + T(k, x + 84, 407, 32, "#111", "m", 800) + T(l, x + 122, 408, 32, INK, w=800)
    return o


def s_load():
    return R(0, 0, 640, 480, "#000") + T("Now Loading", 610, 456, 26, "#6c7480", "r", 700, 1)


def s_quest(D):
    """quest check, the page the game keeps on the touch screen before you set out"""
    op = D["opening"]; o = ground() + frame_(16, 16, 608, 448, "クエスト確認", 196)
    o += T("1 / 1", 590, 46, 24, CREAM, "r", 700)
    rows = [("メインターゲット", None), (op["monster"] + "の討伐", "v"), ("依頼主", op["client"]), ("報酬金", f"{D['now']}z"), ("契約金", "0z"), ("制限時間", "50分")]
    y = 98
    for a, b in rows:
        if b is None: o += T(a, 36, y, 24, BLUE, w=800)
        elif b == "v": o += T(a, 52, y, 26, INK, w=720, maxw=540)
        else: o += T(a, 36, y, 24, BLUE, w=800) + T(b, 600, y, 26, INK, "r", 720, maxw=360)
        o += R(28, y + 12, 584, 1.6, "#5a3a2a"); y += 50
    o += R(196, 410, 248, 46, "#7c1e17", 'rx="6" stroke="#e8c25c" stroke-width="2.4" class="n3g"') + T("出発", 320, 443, 28, CREAM, "m", 820)
    return o


def hmap(D):
    """area map of the ruined fort: player arrow, companions and the painted target"""
    o = frame_(8, 8, 384, 316, "マップ", 104)
    zones = [("M40 268L64 196L128 186L150 252L112 296Z", "1"), ("M128 186L170 120L238 116L258 178L150 252Z", "2"), ("M238 116L300 74L366 92L370 170L258 178Z", "3"),
             ("M150 252L258 178L370 170L362 262L276 302L176 298Z", "4"), ("M64 196L84 120L170 120L128 186Z", "5")]
    for d, l in zones: o += P(d, "#c8b48a", 'stroke="#3a2a1a" stroke-width="3" stroke-linejoin="round"')
    o += P("M44 270L66 200L126 190L146 252L112 292Z", "none", 'stroke="#e8dcc0" stroke-width="1.6" opacity=".6"')
    for (d, l), (x, y) in zip(zones, ((96, 248), (194, 186), (318, 130), (196, 272), (114, 156))): o += f'<circle cx="{x}" cy="{y}" r="15" fill="#3a2a1a"/>' + T(l, x, y + 9, 24, "#f6ecd6", "m", 800)
    o += R(46, 286, 46, 26, "#2a6aa0", 'rx="3"') + T("BC", 69, 306, 20, "#fff", "m", 800)
    # target in area 4, companions around it, the hunter's arrow behind
    o += '<g class="n3m"><circle cx="300" cy="226" r="19" fill="#d8c43a" stroke="#2a1a08" stroke-width="3"/>' + P("M288 220l-8 -12M312 220l8 -12", "none", 'stroke="#2a1a08" stroke-width="3.4" stroke-linecap="round"') + '<circle cx="293" cy="226" r="3.6" fill="#ff4fc8"/><circle cx="307" cy="226" r="3.6" fill="#ff4fc8"/></g>'
    for k, m in enumerate(D["team"][:5]):
        x, y = 228 + k * 22, 272 - (k % 2) * 16
        o += f'<g class="n3d{k}"><circle cx="{x}" cy="{y}" r="8" fill="{AI.get(m["name"], "#d97757")}" stroke="#111" stroke-width="2.4"/></g>'
    o += '<g class="n3u">' + poly([(236, 226), (256, 238), (236, 250), (241, 238)], "#ffe24a", 'stroke="#2a1a08" stroke-width="2.4" stroke-linejoin="round"') + "</g>"
    return o


def hteam(D):
    t = D["team"][:5]; n = len(t); h = (264 - 6 * (n - 1)) / n; o = frame_(400, 8, 232, 316, "オトモ", 100)
    for k, m in enumerate(t):
        y = 50 + k * (h + 6)
        o += R(410, y, 212, h, "#1d1412", 'rx="4"') + icon(m["name"], 418, y + h / 2 - 15, 2.9) + T(m["name"], 462, y + h / 2 - 1, 22, INK, w=760, maxw=108) + T(f"Lv{m['lv']}", 612, y + h / 2 - 1, 22, CREAM, "r", 700)
        o += R(462, y + h / 2 + 7, 150, 9, "#080605") + R(463.5, y + h / 2 + 8.5, 147, 6, "#4cd236", f'class="n3h{k}"') + R(410, y, 212, h, "none", f'rx="4" stroke="#ffe24a" stroke-width="4" class="n3o{k}"')
    return o


def iuse(k, col, x, y, s):
    NEED.add(k); return items.use(k, col, x, y, s).replace('href="#i', 'href="#n3i')


def hitems(D):
    """the pouch holds this year's finds: one stack per kind, 99 at most and red when full"""
    cnt = {}
    for _, c in D["calendar"]:
        p = items.pick(c)
        if p: cnt[p[0]] = cnt.get(p[0], 0) + 1
    top = sorted(cnt, key=lambda k: (-cnt[k], k))[:4]
    o = frame_(8, 332, 384, 140, "アイテム", 120)
    for i, k in enumerate(top):
        x = 22 + i * 92; o += R(x, 378, 80, 80, "#120d0c", 'rx="4" stroke="#5a3a2a" stroke-width="2"') + iuse(k, items.ITEMS[k][2][-1], x + 10, 382, 60)
        c = min(99, cnt[k]); o += T(str(c), x + 76, 452, 24, "#ff2a20" if c == 99 else "#fff", "r", 800, extra='stroke="#000" stroke-width="5" paint-order="stroke"')
    return o


def harts():
    o = frame_(400, 332, 232, 140, "狩技", 82) + T("地衝斬 III", 416, 412, 26, INK, w=800, maxw=200)
    return o + R(416, 428, 200, 18, "#080605", 'rx="3"') + R(419, 431, 194, 12, "#f4c22a", 'class="n3a"') + R(416, 428, 200, 18, "none", 'rx="3" stroke="#fff6a0" stroke-width="3" class="n3f"')


def s_clear(D):
    op = D["opening"]; o = ground() + frame_(16, 16, 608, 448, "クエストクリア", 220)
    o += T("メインターゲット", 40, 100, 24, BLUE, w=800) + T(op["monster"] + "の討伐", 56, 146, 28, INK, w=740, maxw=440) + R(500, 112, 40, 40, "#1d1412", 'stroke="#e8c25c" stroke-width="2.4"') + P("M506 132l10 10l20 -24", "none", 'stroke="#4cd236" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"')
    o += R(28, 166, 584, 1.6, "#5a3a2a") + T("依頼主", 40, 210, 24, BLUE, w=800) + T(op["client"], 600, 210, 26, INK, "r", 720, maxw=360) + R(28, 222, 584, 1.6, "#5a3a2a")
    o += T("報酬金", 40, 266, 24, BLUE, w=800) + T(f"{D['now']}z", 600, 266, 28, "#ffe14a", "r", 760, maxw=300) + R(28, 278, 584, 1.6, "#5a3a2a")
    t = D["team"][:5]; w = 560 / len(t)
    for k, m in enumerate(t):
        x = 40 + w * k + w / 2; o += f'<ellipse cx="{x:.1f}" cy="420" rx="{min(48, w * .4):.1f}" ry="8" fill="#000" opacity=".5"/><g class="n3b" style="animation-delay:-{k * .13:.2f}s">{fig(m["name"], x, 420, min(1.1, w / 120))}</g>'
    return o


def s_record(D):
    """the month of the busiest day, each day showing what it brought in"""
    import datetime as dt
    r = D["record"]; day = dt.date.fromisoformat(r["day"]); cal = dict(D["calendar"])
    o = ground() + frame_(16, 16, 608, 448, f"{day.month}月の狩猟記録", 230)
    first = day.replace(day=1); lead = (first.weekday() + 1) % 7; last = ((first.replace(day=28) + dt.timedelta(days=4)).replace(day=1) - first).days
    rows = (lead + last + 6) // 7; ch = min(72, 364 / rows)
    for i, l in enumerate("日月火水木金土"): o += T(l, 66 + i * 84, 84, 22, "#ff8a7a" if i == 0 else BLUE if i == 6 else CREAM, "m", 800)
    for d in range(last):
        q = first + dt.timedelta(days=d); c = cal.get(q.isoformat(), 0); i = lead + d; x, y = 28 + i % 7 * 84, 96 + i // 7 * ch
        o += R(x, y, 80, ch - 4, "#1d1412", 'rx="3"') + T(str(d + 1), x + 5, y + 23, 22, "#b8a88e", w=700)
        p = items.pick(c)
        if p: o += iuse(*p, x + 76 - min(44, ch - 18), y + (ch - 4 - min(44, ch - 18)) / 2, min(44, ch - 18))
        if q == day: o += R(x - 2, y - 2, 84, ch, "none", 'rx="4" stroke="#ffe14a" stroke-width="4" class="n3g"')
    return o


def screen_lo(D, c):
    H = opening.HUNT
    css = show("n3s0", [(0, c["load"]), (c["end"] + .41, LOOP)], True) + show("n3s1", [(c["load"], c["sheet"])]) + show("n3s2", [(c["sheet"], H)])
    css += show("n3s3", [(H, c["stamp"] + .4)]) + show("n3s4", [(c["stamp"] + .4, c["rec"])]) + show("n3s5", [(c["rec"], c["end"] + .41)])
    t = lambda s: H + s
    # the save card is tapped as the choice blinks
    css += press("n3t", [2.95], .2, "translateY(3px)") + kf("n3r", [(0, "opacity:0;transform:scale(.4)"), (2.95, "opacity:0;transform:scale(.4)"), (3, "opacity:1;transform:scale(.4)"), (3.45, "opacity:0;transform:scale(3)")]) + ".n3r{opacity:0;transform-box:fill-box;transform-origin:50% 50%}"
    css += "@keyframes n3g{50%{opacity:.35}}.n3g{animation:n3g 1.2s ease-in-out infinite}@keyframes n3b{50%{transform:translateY(-6px)}}.n3b{animation:n3b .36s ease-in-out infinite}"
    # hunt: each companion's row lights while it strikes, its marker jumps onto the target
    for i, (n, at, _) in enumerate(hunt.BEATS):
        k = next((j for j, m in enumerate(D["team"][:5]) if m["name"] == n), None)
        if k is None: continue
        css += kf(f"n3o{k}", [(0, "opacity:0"), (t(at - .02), "opacity:0"), (t(at + .06), "opacity:1"), (t(at + 1.12), "opacity:1"), (t(at + 1.2), "opacity:0")]) + f".n3o{k}{{opacity:0}}"
        css += kf(f"n3d{k}", [(0, "transform:none"), (t(at + .1), "transform:none"), (t(at + .42), f"transform:translate({300 - 228 - k * 22}px,{226 - 272 + (k % 2) * 16 + 14}px)"), (t(at + .7), f"transform:translate({300 - 228 - k * 22}px,{226 - 272 + (k % 2) * 16 + 14}px)"), (t(at + .95), "transform:none")])
    F = hunt.FINISH
    css += "".join(kf(f"n3h{k}", [(0, "transform:none"), (t(1.1), "transform:none"), (t(1.3), f"transform:scaleX({.78 + k * .05:.2f})"), (t(hunt.LENGTH), f"transform:scaleX({.78 + k * .05:.2f})"), (t(hunt.LENGTH + .1), "transform:none")]) for k in range(len(D["team"][:5])))
    css += "[class^=n3h]{transform-box:fill-box;transform-origin:0 0}"
    css += kf("n3u", [(0, "transform:none"), (t(F + .05), "transform:none"), (t(F + .3), "transform:translate(46px,-2px)"), (t(F + 1.2), "transform:translate(46px,-2px)"), (t(F + 1.6), "transform:none")])
    css += kf("n3m", [(0, "opacity:1"), (t(F + 1.1), "opacity:1"), (t(F + 1.6), "opacity:0"), (c["stamp"] + .4, "opacity:0"), (c["stamp"] + .41, "opacity:1")])
    css += kf("n3a", [(0, "transform:scaleX(.08)"), (t(.2), "transform:scaleX(.08)"), (t(F - .3), "transform:none"), (t(F + .1), "transform:none"), (t(F + .4), "transform:scaleX(0)"), (t(hunt.LENGTH), "transform:scaleX(.12)")]) + ".n3a{transform-box:fill-box;transform-origin:0 0}"
    css += kf("n3f", [(0, "opacity:0"), (t(F - .4), "opacity:0"), (t(F - .3), "opacity:1"), (t(F + .1), "opacity:1"), (t(F + .3), "opacity:0")]) + ".n3f{opacity:0}"
    o = f'<g class="n3s0">{s_save(D)}</g><g class="n3s1">{s_load()}</g><g class="n3s2">{s_quest(D)}</g>'
    o += f'<g class="n3s3">{ground()}{hmap(D)}{hteam(D)}{hitems(D)}{harts()}</g><g class="n3s4">{s_clear(D)}</g><g class="n3s5">{s_record(D)}</g>'
    return css, o


def body_css(c):
    H = opening.HUNT; F = H + hunt.FINISH
    # A on the menus, X+A for the hunter art, the slide pad as the hunter steps in and leaps
    css = press("n3A", [2.95, c["go"] - .25, F - .12, c["end"] - .2]) + press("n3X", [F - .12])
    css += kf("n3P", [(0, "transform:none"), (H + .2, "transform:none"), (H + .3, "transform:translate(.7px,-.8px)"), (H + .9, "transform:translate(.7px,-.8px)"), (H + 1, "transform:none"), (F - .15, "transform:none"), (F - .05, "transform:translate(.9px,-1.1px)"), (F + .35, "transform:translate(.9px,-1.1px)"), (F + .5, "transform:none")])
    blink = [(0, "opacity:0"), (c["rec"] + 2.1, "opacity:0")] + [(c["rec"] + 2.2 + k * .8 + e, f"opacity:{v}") for k in range(4) for e, v in ((0, 0), (.2, 1), (.5, 1), (.7, 0))]
    return css + kf("n3N", blink) + ".n3N{opacity:0}"


# ---- putting it together ---------------------------------------------------
FRAMES = {False: (-24, -12, 1328, 1405), True: (166, 16, 948, 1292)}  # whole console on PCs, the two screens on phones


def handheld(D, phone=False):
    GLYPHS.clear(); FIGS.clear(); NEED.clear()
    mv = opening.opening(D, 1.38 if phone else 1.15); c = cues(mv)  # the quest sheet enlarged to suit the smaller screen
    head = mv[:mv.index(">") + 1]; label = re.search(r'aria-label=("[^"]*")', head).group(1)
    X, Y, W, Hh = UP[0] * U, UP[1] * U, UP[2] * U, UP[3] * U; mh = W * 9 / 16
    movie = f'<svg x="{X:g}" y="{Y + (Hh - mh) / 2:.2f}" width="{W:g}" height="{mh:.2f}" viewBox="0 0 1280 720">' + mv[len(head):]
    lcss, lo = screen_lo(D, c)
    lx, ly, lw, lh = (v * U for v in LO)
    vb = " ".join(f"{v:g}" for v in FRAMES[phone])
    con = f'<g transform="scale({U})">{body(c)}</g>'
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label={label}><defs>{defs()}{keep()}</defs><style>{lcss}{body_css(c)}</style>'
    o += con + movie + f'<svg x="{lx:g}" y="{ly:g}" width="{lw:g}" height="{lh:g}" viewBox="0 0 640 480">{lo}</svg>'
    return o + "</svg>"
