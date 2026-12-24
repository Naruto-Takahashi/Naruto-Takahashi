"""The opening movie, played on a New Nintendo 3DS LL (metallic black) lying on a desk. It lies shut, opens, lights up;
the view closes in until the upper screen fills the frame, and at the end backs out again and the lid is shut.
The console is drawn in its own millimetres (body 160 x 93.5 per half, screens 106.2 x 63.72 and 84.96 x 63.72)."""
import math, re
import draw, opening, world
from pages import *

UP = (26.9, 13.54, 106.2, 63.72)  # upper screen x y w h, mm
LO = (37.52, 97.54, 84.96, 63.72)  # touch screen
LOOP = opening.LOOP
kf = opening.kf
HOLD, ZOOM = 6.65, 1.2  # when the view starts to close in, seconds it takes
LIFT, SWING, ON = .9, 1.2, 2.25  # the lid starts to open, seconds it swings, the screens light up
SHUT = opening.OFF + .5  # the lid starts to close
AXIS, REACH, THICK, EYE = 85.9, 85.9, 6.5, 480  # hinge line, lid length, lid thickness, height of the eye above the desk (mm)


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
            if seg[0] == last and seg[0] not in "zm": seg = ("" if seg[1] == "-" else " ") + seg[1:]
            else: last = seg[0]
            d += seg
        return ' d="' + d + '"'
    return re.sub(r' d="([^"]*)"', one, svg)


GLYPHS = {}  # drawn once per file, placed with <use>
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


def keep():
    return "".join(g.replace("<path ", f'<path id="{i}" ', 1) for i, g in GLYPHS.values())


def tm(s, x, y, size, fill, a="l", w=700):
    """text placed in millimetres"""
    return T(s, x, y, size, fill, a, w)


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
    o += lg("n3Q", ((0, "#8beeff", 1), (.5, "#34c3ea", 1), (1, "#1393c4", 1)))  # the tab that can be pressed
    o += lg("n3E", ((0, "#f3e6da", 1), (.55, "#dccbbd", 1), (1, "#c2b0a2", 1)), 'x1="0" y1="0" x2=".6" y2="1"')  # face of the virtual D-pad
    o += lg("n3X", ((0, "#17181b", 1), (.55, "#26292e", 1), (1, "#363a41", 1)))  # the back of the lid, drawn upside down
    o += lg("n3Z", ((0, "#fff", 0), (.3, "#fff", .03), (.46, "#fff", .13), (.54, "#fff", .04), (.7, "#fff", .08), (1, "#fff", 0)), 'x1="0" y1="1" x2="1" y2=".3"')
    # metallic flake, fine enough to read as texture rather than dots
    rnd = random.Random(4); dots = lambda n: "".join(f"M{rnd.uniform(0, 9):.2f} {rnd.uniform(0, 9):.2f}h{(q := rnd.uniform(.1, .2)):.2f}v{q:.2f}h-{q:.2f}z" for _ in range(n))
    o += f'<pattern id="n3F" width="9" height="9" patternUnits="userSpaceOnUse"><path d="{dots(26)}" fill="#c8d2e6" opacity=".2"/><path d="{dots(18)}" fill="#fff" opacity=".1"/><path d="{dots(22)}" fill="#000" opacity=".3"/></pattern>'
    return o


def btn(x, y, r, label="", col="#fff", fill="url(#n3K)"):
    """round button with its letter, raised from the face"""
    o = f'<circle cx="{x}" cy="{y + .35}" r="{r + .25}" fill="#000" opacity=".6"/><circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#08090a" stroke-width=".22"/>'
    o += P(f"M{x - r * .72:.2f} {y - r * .45:.2f}A{r * .85:.2f} {r * .85:.2f} 0 0 1 {x + r * .5:.2f} {y - r * .74:.2f}", "none", 'stroke="#fff" stroke-width=".22" opacity=".22" stroke-linecap="round"')
    return o + (tm(label, x, y + r * .42, r * 1.05, col, "m", 600) if label else "")


def panel(d, edge):
    """the raised black plate round a screen, glossy on the black model, lit on its upper edge"""
    return P(d, "#111215") + P(d, "url(#n3G)", 'opacity=".75"') + P(d, "none", f'stroke="#000" stroke-width=".45" opacity=".8"') + P(d, "none", f'stroke="{edge}" stroke-width=".2" transform="translate(0 .25)" opacity=".6"')


def body():
    n = world.NIGHT
    rim = "#7c838e" if n else "#45484e"
    lo = "M0 91.6H160V157A15.6 15.6 0 0 1 144.4 172.6H15.6A15.6 15.6 0 0 1 0 157Z"
    ground = "" if n else P("M0 16A16 16 0 0 1 16 0H144A16 16 0 0 1 160 16V157A15.6 15.6 0 0 1 144.4 172.6H15.6A15.6 15.6 0 0 1 0 157Z", "#000", 'transform="translate(0 1.1)" opacity=".22"') + f'<ellipse cx="80" cy="173" rx="74" ry="2.4" fill="url(#n3W)"/>'
    # lid: paint, flake, sheen and a lit rim
    o = ""  # the lid itself is painted by lid()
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
    inner, o = o, ""
    # lower half, then the hinge barrel across the whole width: two knuckles of the lid, the long one of the base
    o += P(lo, "url(#n3L)") + P(lo, "url(#n3F)") + P(lo, "url(#n3S)", 'opacity=".7"') + P(lo, "none", f'stroke="{rim}" stroke-width=".32"')
    for a, b, rr in ((0, 15.6, 3), (15.9, 144.5, .6), (144.8, 160, 3)):
        l = rr if a == 0 else .6; r_ = rr if b == 160 else .6
        d = f"M{a + l} 80.2H{b - r_}Q{b} 80.2 {b} {80.2 + r_}V{91.6 - r_}Q{b} 91.6 {b - r_} 91.6H{a + l}Q{a} 91.6 {a} {91.6 - l}V{80.2 + l}Q{a} 80.2 {a + l} 80.2Z"
        o += P(d, "url(#n3H)", f'stroke="{rim if a in (0, 144.8) else "#050506"}" stroke-width=".25"') + R(a + 1, 82.6, b - a - 2, .3, "#fff", 'opacity=".16"')
    o += R(0, 80, 160, .35, "#000", 'opacity=".7"')
    o += f'<rect x="151.3" y="85.75" width="1.8" height="1.1" rx=".4" fill="#141518" stroke="#3b3f45" stroke-width=".15"/>'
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
    o += f'<g>{cap}{P("M11.4 105.6A6.2 6.2 0 0 1 19.6 103.3", "none", "stroke=\"#fff\" stroke-width=\".35\" opacity=\".25\" stroke-linecap=\"round\"")}</g>'
    dp = "M13.4 124.7H20.2V131.1H26.6V137.9H20.2V144.3H13.4V137.9H7V131.1H13.4Z"
    o += P(dp, "#000", 'transform="translate(0 .45)" opacity=".7"') + P(dp, "url(#n3K)", 'stroke="#060607" stroke-width=".25" stroke-linejoin="round"')
    o += P("M16.8 126.4v2.6M16.8 140v2.6M8.7 134.5h2.6M22.3 134.5h2.6", "none", 'stroke="#8d939b" stroke-width=".35" opacity=".8"')
    # C-stick, ABXY, START / SELECT
    o += '<circle cx="134.9" cy="100.2" r="3.4" fill="#08090a" stroke="#3d4147" stroke-width=".25"/>' + btn(134.9, 100.2, 2.6, fill="url(#n3C)")
    for l, dx, dy, c in (("X", 0, -8.3, "#4e8cff"), ("Y", -8.6, 0, "#35b858"), ("A", 8.6, 0, "#ff4a4a"), ("B", 0, 8.1, "#f2c230")):
        o += btn(143.5 + dx, 117.9 + dy, 4, l, c)
    for y, l in ((144, "START"), (153.9, "SELECT")): o += btn(134.9, y, 2.5) + tm(l, 138, y + 1, 2.2, "#666b73", w=700)
    return ground, inner, o, P(lo, "#000", 'class="n3q"')


# ---- the lid ---------------------------------------------------------------
def pose(a):
    """the lid seen from above, a degrees from flat open (0) to shut (180): grow at its free edge, drawn length, height of its edge"""
    a = math.radians(a); s = EYE / (EYE - REACH * math.sin(a))
    return s, math.cos(a) * s, THICK * math.sin(a) * s


def swing():
    """(second, angle) through one loop"""
    n = 16; ease = lambda u: (1 - math.cos(math.pi * u)) / 2
    up = [(LIFT + SWING * k / n, 180 * (1 - ease(k / n))) for k in range(n + 1)]
    return up + [(SHUT + SWING * k / n, 180 * ease(k / n)) for k in range(n + 1)]


def lid(inner):
    """two faces hinged on AXIS. SVG has no perspective, so each face is a pair of plain halves leaning outwards, with the details laid over them"""
    rim = "#7c838e" if world.NIGHT else "#45484e"
    def face(k, fill, y1, detail, over):
        """detail moves with the lid; over is the paint's sheen, which fades as the lid tilts"""
        ends = lambda m, body: f'<g class="n3{k}{"l" if m else "r"}"><g transform="translate(80 0) {"scale(-1 1) " if m else ""}translate(0 {-AXIS})">{body}</g></g>'
        plain = P(f"M-40 0H64A16 16 0 0 1 80 16V{y1}H-40Z", "#2b2e33", f'stroke="{rim}" stroke-width=".15"')
        half = P(f"M-40 0H64A16 16 0 0 1 80 16V{y1}H-40Z", fill) + P(f"M-40 0H64A16 16 0 0 1 80 16V{y1}H-40Z", "#000", f'class="n3{k}k"') + P(f"M0 0H64A16 16 0 0 1 80 16V{y1}", "none", f'stroke="{rim}" stroke-width=".32"') + P("M0 .6H64A15.4 15.4 0 0 1 79.4 16", "none", 'stroke="#fff" stroke-width=".3" opacity=".22"')
        # the edge: the outline repeated through the lid's thickness, under the face that shows
        deep = "".join(f'<g class="n3e{e}">{ends(1, plain)}{ends(0, plain)}</g>' for e in ((3, 2, 1) if k == "i" else (0, 1, 2)))
        o = ends(1, half) + ends(0, half) + f'<g class="n3{k}d"><g transform="translate(0 {-AXIS})"><g class="n3{k}s">{over}</g>{detail}</g></g>'
        return f'<g class="n3{k}">{deep}' + (o if k == "i" else f'<g class="n3e3">{o}</g>') + "</g>"
    # the back: the same metallic paint, a pair of camera lenses near the free edge
    up = "M0 16A16 16 0 0 1 16 0H144A16 16 0 0 1 160 16V80.2H0Z"
    top = "M0 16A16 16 0 0 1 16 0H144A16 16 0 0 1 160 16V83H0Z"
    over = P(top, "url(#n3F)") + P(top, "url(#n3Z)") + P("M3 17A14 14 0 0 1 17 3H143A14 14 0 0 1 157 17V83", "none", 'stroke="#fff" stroke-width=".25" opacity=".1"')
    back = ""
    for x in (62.5, 97.5): back += f'<circle cx="{x}" cy="10.5" r="3.5" fill="#08090a" stroke="#565b63" stroke-width=".35"/><circle cx="{x}" cy="10.5" r="1.9" fill="#1b2230"/><circle cx="{x - .6}" cy="11.2" r=".6" fill="#9fb4d8" opacity=".6"/>'
    o = f'<g transform="translate(0 {AXIS})">' + f'<g class="n3t"><rect x="-80" width="160" height="1" fill="#2b2e33"/></g>'
    o += face("i", "url(#n3B)", 80.2, inner, P(up, "url(#n3F)") + P(up, "url(#n3S)")) + face("x", "url(#n3X)", 83, back, over) + "</g>"
    path = swing(); f = lambda v: f"{v:.3f}".rstrip("0").rstrip(".") if abs(v) >= .0005 else "0"
    def run(name, css, show=None):
        """one keyframes rule from css(angle); show(angle) hides the face while its other side is up"""
        st = []
        for t, a in [(0, 180)] + path:
            c = css(a)
            if show:
                v = "visible" if show(a) else "hidden"
                if st and v not in st[-1][1]: st.append(((st[-1][0] + t) / 2 - .003, st[-1][1])); st.append(((st[-2][0] + t) / 2 + .003, c + ";visibility:" + v))
                c += ";visibility:" + v
            st.append((t, c))
        return kf(name, st)
    lean_ = lambda a: math.degrees(math.atan(80 * (pose(a)[0] - 1) / REACH))
    css = ""
    for k, on, hold in (("i", lambda a: a <= 90, lambda a: min(a, 90)), ("x", lambda a: a >= 90, lambda a: max(a, 90))):  # a hidden face stays edge-on
        for side, sg in (("r", -1), ("l", 1)): css += run(f"n3{k}{side}", lambda a: f"transform:scaleY({f(pose(hold(a))[1])}) skewX({f(sg * lean_(hold(a)))}deg)")
        css += run(f"n3{k}d", lambda a: f"transform:translateX(80px) scale({f(1 + (pose(hold(a))[0] - 1) * .35)},{f(pose(hold(a))[1])}) translateX(-80px)")
        css += run(f"n3{k}", lambda a: "opacity:1", on) + run(f"n3{k}k", lambda a: f"opacity:{f(.5 * math.sin(math.radians(a)))}") + run(f"n3{k}s", lambda a: f"opacity:{f(1 - math.sin(math.radians(a)))}") + f".n3{k}k{{opacity:0}}"
    for e in (1, 2, 3): css += run(f"n3e{e}", lambda a: f"transform:translateY({f(-pose(a)[2] * e / 3)}px)")
    css += ".n3x,.n3t{visibility:hidden}"
    def edge(a):
        """half width of the straight slab that closes the edge: as far into the round corners as the thickness still covers"""
        s, d, t = pose(a); i = next(i / 4 for i in range(65) if (16 - math.sqrt(256 - (16 - i / 4) ** 2)) * abs(d) <= t * .3)
        return s * (1 - i / 80)
    css += run("n3t", lambda a: f"transform:translate(80px,{f(-REACH * pose(a)[1] - pose(a)[2])}px) scale({f(edge(a))},{f(max(.001, pose(a)[2]))})", lambda a: 2 < a < 178)
    # the shadow on the desk follows the lid down; the lower half darkens under it
    css += run("n3g", lambda a: f"transform:scaleY({f(.5 + .5 * max(0, math.cos(math.radians(a))))})") + ".n3g{transform-origin:0 177px}"
    css += run("n3q", lambda a: f"opacity:{f(.6 * max(0, -math.cos(math.radians(a))))}") + ".n3q{opacity:0}"
    return css, o


# ---- the touch screen, on the game's own 320 x 240 grid ----------------------
IVORY, LINE = "#efe9d8", "#6e5c3c"


def tile(x, y, w, h, fill=IVORY):
    """one panel: a thin gold-brown edge, an inner rule and small corner marks"""
    o = R(x, y, w, h, fill, f'stroke="{LINE}" stroke-width="1"') + R(x + 2.5, y + 2.5, w - 5, h - 5, "none", 'stroke="#c9bfa6" stroke-width=".7"')
    return o + "".join(P(f"M{a} {b + 4 * v}v{-4 * v}h{4 * u}", "none", 'stroke="#b5aa90" stroke-width=".8"') for a, b, u, v in ((x + 5, y + 5, 1, 1), (x + w - 5, y + 5, -1, 1), (x + 5, y + h - 5, 1, -1), (x + w - 5, y + h - 5, -1, -1)))


def tab(x, w, label, on):
    """the three tabs on top; only the one that can be pressed is bright"""
    if on:
        o = R(x, 1, w, 21, "url(#n3Q)", 'rx="2.5" stroke="#06364a" stroke-width="1.2"') + R(x + 2, 3, w - 4, 17, "none", 'rx="1.5" stroke="#e6fbff" stroke-width=".9"') + R(x + 3, 3.5, w - 6, 7, "#fff", 'rx="1.5" opacity=".28"')
        return o + T(label, x + w / 2, 16.5, 12, "#fff", "m", 800, extra='stroke="#06364a" stroke-width="3" paint-order="stroke" stroke-linejoin="round"')
    o = R(x, 1, w, 21, "#184c5a", 'rx="2.5" stroke="#082a33" stroke-width="1.2"') + R(x + 2, 3, w - 4, 17, "none", 'rx="1.5" stroke="#3f8494" stroke-width=".8"') + P(f"M{x + 4} 9V5H{x + 8}M{x + w - 4} 9V5H{x + w - 8}M{x + 4} 14V18H{x + 8}M{x + w - 4} 14V18H{x + w - 8}", "none", 'stroke="#5fa3b2" stroke-width=".8"')
    return o + T(label, x + w / 2, 16.5, 12, "#83aab2", "m", 800, extra='stroke="#0a2f38" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round"')


def plate(cx, y, label):
    """black name band with a chain of rings and a stud at each end"""
    o = R(cx - 66, y, 132, 15, "#0b0a09") + "".join(f'<ellipse cx="{cx - 60 + k * 10}" cy="{y + 7.5}" rx="4.4" ry="3.6" fill="none" stroke="#2c2924" stroke-width="1.4"/>' for k in range(13))
    o += "".join(R(a, y + b, 2.6, 2.6, "#0b0a09") for a in (cx - 71, cx + 68.4) for b in (1, 6.2, 11.4))
    return o + T(label, cx, y + 12, 11.5, "#fff", "m", 800, maxw=120)


def badge(cx, cy, body, fill="#7a5530", edge="#4c3216"):
    return R(cx - 22, cy - 20, 44, 40, fill, f'rx="6" stroke="{edge}" stroke-width="1.4"') + R(cx - 20, cy - 18, 40, 6, "#fff", 'rx="4" opacity=".12"') + body


def lower():
    """touch screen during a hunt, laid out as the owner had it: kick on the tab, sign, the target, crafting, the D-pad and a hunter art"""
    o = R(0, 0, 320, 240, "#2f281d") + tab(1, 89, "ヘルプ", 0) + tab(92, 135, "ハンターサーチ 一人", 0) + f'<g class="n3k">{tab(229, 90, "キック", 1)}<rect x="229" y="1" width="90" height="21" rx="2.5" fill="#fff" class="n3f"/></g>'
    for y in (24, 96, 168): o += tile(1, y, 157, 71)
    o += tile(161, 24, 158, 143) + tile(161, 168, 158, 71, "#6b6347")
    o += "".join(poly([(x, y - 2.4), (x + 2.4, y), (x, y + 2.4), (x - 2.4, y)], "#b8913a") for x, y in ((159.5, 95.5), (159.5, 167.5), (1, 95.5), (1, 167.5), (319, 167.5), (159.5, 23.5)))
    # sign: a ring with a pointer
    o += badge(80, 52, '<circle cx="80" cy="52" r="14" fill="none" stroke="#f4efe6" stroke-width="2.2"/><circle cx="80" cy="52" r="8.6" fill="none" stroke="#f4efe6" stroke-width="2.2"/>' + poly([(84, 54), (93, 60), (89, 61), (91.5, 66), (89.5, 67), (87, 62), (84.4, 64.6)], "#fff", 'stroke="#3a2a18" stroke-width=".8"')) + plate(80, 74, "サイン")
    # the target, not yet found: a mantis head in shadow
    sil = P("M60 150V122H66V114H76V120H82V110H90V116H98V126H92V132H86V140H94V150H86V146H76V150Z", "#cfccc5", 'stroke="#46433e" stroke-width="1.6" stroke-linejoin="round"') + P("M66 126h8v4M70 138h8v-4M84 120h6", "none", 'stroke="#46433e" stroke-width="2.2"')
    o += R(55, 103, 50, 56, "#8a8274", 'rx="6" stroke="#5e584c" stroke-width="1.2"') + sil + T("?", 80, 141, 22, "#fff", "m", 800, extra='stroke="#1d1b18" stroke-width="3.4" paint-order="stroke"') + T("未発見", 80, 155, 11, "#fff", "m", 800, extra='stroke="#3a3630" stroke-width="2.6" paint-order="stroke"')
    # crafting from the list: a pot with its curl of steam
    pot = P("M71 196Q66 200 66 205Q66 212 80 212Q94 212 94 205Q94 200 89 196Z", "#f4f1ea", 'stroke="#3a2a18" stroke-width="1"') + R(72, 192.5, 16, 4, "#e2ddd2", 'rx="1.5" stroke="#3a2a18" stroke-width=".9"') + "".join(f'<circle cx="{x}" cy="205" r="1.7" fill="#3a2a18"/>' for x in (74, 80, 86)) + P("M80 192Q73 188 78 184Q85 181 82 177Q79 175 77 178", "none", 'stroke="#c8a070" stroke-width="2" stroke-linecap="round"')
    o += badge(80, 196, pot) + plate(80, 218, "リストから調合")
    # the virtual D-pad in its square form: a bevelled cross inside four strokes of a circle, each curling in at its ends
    cx, cy, L, w, r = 240, 95.5, 42, 15.5, 56
    ring = ""
    for k in range(4):
        a, b = (-r * math.sin(math.radians(33)), -r * math.cos(math.radians(33)))
        curl_ = f"M{a:.1f} {b:.1f}A{r} {r} 0 0 1 {-a:.1f} {b:.1f}q6 4.4 2.4 9q-4.6 3.4 -7 -.6q-.6 -4.4 3.4 -4.2M{a:.1f} {b:.1f}q-6 4.4 -2.4 9q4.6 3.4 7 -.6q.6 -4.4 -3.4 -4.2"
        ring += f'<g transform="translate({cx} {cy}) rotate({k * 90})">{P(curl_, "none", 'stroke="#a99c84" stroke-width="3.6" stroke-linecap="round"')}{P(curl_, "none", 'stroke="#fffdf6" stroke-width="1.7" stroke-linecap="round"')}</g>'
    cross = lambda d: f"M{cx - w + d} {cy - L + d}H{cx + w - d}V{cy - w + d}H{cx + L - d}V{cy + w - d}H{cx + w - d}V{cy + L - d}H{cx - w + d}V{cy + w - d}H{cx - L + d}V{cy - w + d}H{cx - w + d}Z"
    o += ring + P(cross(0), "#2e2119", 'transform="translate(1.4 2)" opacity=".5"') + P(cross(0), "#6d5650", 'stroke="#1d120e" stroke-width="2.6" stroke-linejoin="round"') + P(cross(3.4), "url(#n3E)")
    o += P(f"M{cx - w + 4.4} {cy - w}V{cy - L + 4.4}H{cx + w - 5}M{cx - L + 4.4} {cy + w - 5}V{cy - w + 4.4}H{cx - w}", "none", 'stroke="#fff" stroke-width="1.6" opacity=".6"')
    o += "".join(f'<rect x="{cx + x - a / 2:g}" y="{cy + y - b / 2:g}" width="{a}" height="{b}" fill="none" stroke="#4d3a32" stroke-width="2"/>' for x, y, a, b in ((0, -26, 5, 9), (0, 26, 5, 9), (-26, 0, 9, 5), (26, 0, 9, 5)))
    # a hunter art: its gauge in a studded black frame, the name on a navy plate, an arrow to the next
    fr = "M176 178h10l4 4h52l4 -4h10v8h-4v10h4v8h-10l-4 -4h-52l-4 4h-10v-8h4v-10h-4Z"
    o += P(fr, "#0e0c0a") + R(190, 185, 60, 12, "#77756f") + "".join(R(a, b, 3, 3, "#0e0c0a") for a in (179, 255) for b in (174, 205))
    o += P("M180 210l4 4l-4 4l4 4l-4 4h80l-4 -4l4 -4l-4 -4l4 -4Z", "#18253a", 'stroke="#5d7a7a" stroke-width="1"') + T("地衝斬", 220, 224, 13, "#fff", "m", 800)
    o += P("M286 178l14 26l-14 26M296 178l14 26l-14 26", "none", 'stroke="#4b4431" stroke-width="3" stroke-linejoin="round"')
    return o


def desk(phone, ground):
    """a tidy desk in the console's own manner: smooth shading, thin lit edges, clean seams. No filters, so the zoom stays light"""
    n = world.NIGHT; rnd = random.Random(12)
    base, dark, lite, seam, edge = ("#3b2a20", "#2a1c15", "#4a3528", "#140c08", "#6b4c37") if n else ("#6d4e39", "#573b2a", "#805d45", "#2e1d13", "#a47c5e")
    grad = lambda k, i, stops, a: f'<{k}Gradient id="{i}" {a}>' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{q}"/>' for o, c, q in stops) + f"</{k}Gradient>"
    o = R(-90, -12, 340, 212, base)
    # boards: a few broad bands of figure that bend together around one or two eyes, and a seam with a lit lip
    ys = (-12, 33, 92, 151, 200)
    for b, (y0, y1) in enumerate(zip(ys, ys[1:])):
        tone = (dark, lite, dark, lite)[b]; o += R(-90, y0, 340, y1 - y0, tone, f'opacity="{(.35, .3, .2, .35)[b]}"')
        ex, ey, ph = rnd.uniform(-60, 230), rnd.uniform(.3, .7), rnd.uniform(0, 6)
        def line(t):
            pts = []
            for k in range(12):
                x = -92 + k * 31.2; y = y0 + (y1 - y0) * t
                bend = 9 * math.exp(-((x - ex) / 58) ** 2) * (1 if t > ey else -1) * math.exp(-abs(t - ey) * 3.2)
                pts.append((x, min(y1 - .6, max(y0 + .6, y + bend + 1.5 * math.sin(x / 47 + ph + t * 2)))))
            d = f"M{pts[0][0]:.0f} {pts[0][1]:.1f}"
            for k in range(1, len(pts) - 1): d += f"Q{pts[k][0]:.0f} {pts[k][1]:.1f} {(pts[k][0] + pts[k + 1][0]) / 2:.0f} {(pts[k][1] + pts[k + 1][1]) / 2:.1f}"
            return d + f"L{pts[-1][0]:.0f} {pts[-1][1]:.1f}"
        t = .06
        while t < .96:
            w = rnd.choice((.35, .5, .8, 1.6, 3.4)); o += P(line(t), "none", f'stroke="{rnd.choice((dark, dark, lite))}" stroke-width="{w}" opacity="{.5 if w < 1 else .32}"'); t += rnd.uniform(.05, .12)
        if b: o += R(-90, y0 - .45, 340, .9, seam) + R(-90, y0 + .45, 340, .3, edge, 'opacity=".55"')
    # the lamp's pool and the falloff towards the corners
    o += grad("radial", "n3J", ((0, "#ffc98a" if n else "#fff0d8", .3 if n else .26), (1, "#ffc98a" if n else "#fff0d8", 0)), 'gradientUnits="userSpaceOnUse" cx="10" cy="20" r="170"') + R(-90, -12, 340, 212, "url(#n3J)")
    o += grad("radial", "n3V", ((.45, "#000", 0), (1, "#000", .55 if n else .32)), 'gradientUnits="userSpaceOnUse" cx="80" cy="80" r="200"') + R(-90, -12, 340, 212, "url(#n3V)")
    # the console's shadow, built of stacked rounded plates
    o += '<g class="n3g">' + "".join(f'<rect x="{2.5 - k:g}" y="{5 - k:g}" width="{160 + 2 * k:g}" height="{172 + 2 * k:g}" rx="{15 + k:g}" fill="#000" opacity="{.13 if n else .1}"/>' for k in (0, 1, 2, 3.2, 4.6, 6.2)) + ground + "</g>"
    return o if phone else o + mug(n, grad)


def mug(n, grad):
    """glazed mug from above, shaded like the console's sticks and buttons"""
    cx, cy = 206, 43
    lt, md, dk = ("#c4b8a9", "#8f8375", "#4b433c") if n else ("#f4eee4", "#d3cabd", "#8f857a")
    U = 'gradientUnits="userSpaceOnUse"'
    o = grad("linear", "n3m", ((0, lt, 1), (.5, md, 1), (1, dk, 1)), f'{U} x1="{cx - 24}" y1="{cy - 26}" x2="{cx + 24}" y2="{cy + 26}"')
    o += grad("linear", "n3i", ((0, dk, 1), (.55, md, 1), (1, lt, 1)), f'{U} x1="{cx - 22}" y1="{cy - 24}" x2="{cx + 22}" y2="{cy + 24}"')
    o += grad("radial", "n3c", ((0, "#4a2c1b", 1), (.62, "#331c10", 1), (.9, "#22110a", 1), (1, "#5d3820", 1)), f'{U} cx="{cx}" cy="{cy}" r="26.4" fx="{cx + 8}" fy="{cy + 10}"')
    o += grad("linear", "n3h", ((0, dk, 1), (.3, lt, 1), (.6, md, 1), (1, dk, 1)), f'{U} x1="0" y1="-5" x2="0" y2="5"')
    o += "".join(f'<circle cx="{cx + 3.5}" cy="{cy + 4.5}" r="{32 + k}" fill="#000" opacity="{.12 if n else .09}"/>' for k in (0, 1.2, 2.6, 4.2, 6))
    # handle, a short rounded bar turned towards the lower right
    o += f'<g transform="translate({cx} {cy}) rotate(57)"><rect x="28" y="-3.4" width="25" height="13" rx="6" fill="#000" opacity=".22"/><rect x="26" y="-5" width="25" height="10" rx="5" fill="url(#n3h)" stroke="{dk}" stroke-width=".5"/><path d="M33 -2.6H46.5" stroke="#fff" stroke-width=".8" stroke-linecap="round" opacity="{.45 if n else .8}"/></g>'
    ring = lambda r, f, e="": f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" {e}/>'
    o += ring(32, "url(#n3m)", f'stroke="{dk}" stroke-width=".5"') + ring(29, "url(#n3i)") + ring(26.6, "#1a0c06") + ring(26.2, "url(#n3c)")
    arc = lambda r, a, b: f"M{cx + r * math.cos(math.radians(a)):.1f} {cy + r * math.sin(math.radians(a)):.1f}A{r} {r} 0 0 1 {cx + r * math.cos(math.radians(b)):.1f} {cy + r * math.sin(math.radians(b)):.1f}"
    # lit lip, the shade the near wall throws on the coffee, a thin bright meniscus
    o += P(arc(30.6, 178, 276), "none", f'stroke="#fff" stroke-width="1.1" stroke-linecap="round" opacity="{.6 if n else .95}"') + P(arc(24.6, 165, 290), "none", 'stroke="#000" stroke-width="3.2" opacity=".28"') + P(arc(25.7, 15, 95), "none", 'stroke="#c88f5a" stroke-width=".7" stroke-linecap="round" opacity=".8"')
    # soft light on the surface
    return o + f'<ellipse cx="{cx - 8}" cy="{cy - 9}" rx="9" ry="4.6" transform="rotate(-42 {cx - 8} {cy - 9})" fill="{"#ffd9a6" if n else "#fff"}" opacity="{.2 if n else .24}"/><ellipse cx="{cx - 9.5}" cy="{cy - 10.5}" rx="4.6" ry="1.7" transform="rotate(-42 {cx - 9.5} {cy - 10.5})" fill="#fff" opacity="{.28 if n else .42}"/>'


# ---- putting it together ---------------------------------------------------
def view(s, cx, cy):
    """transform that shows the mm point (cx, cy) at the frame centre, s px per mm"""
    return f"translate({640 - cx * s:.2f}px,{360 - cy * s:.2f}px) scale({s:.4f})"


def flat_wall(mv):
    """WebKit redraws the lit stone wall of the save screen on every frame of the zoom and drops to ~20fps,
    so the zoom runs over the bare stones and the lit wall fades in once the frame holds still"""
    i = mv.find('<g filter="url(#wall)">')
    if i < 0: return mv
    j, depth = i, 0
    for m in re.finditer(r"<g(?:\s[^>]*)?>|</g>", mv[i:]):
        depth += -1 if m.group() == "</g>" else 0 if m.group().endswith("/>") else 1
        if not depth: j = i + m.end(); break
    else: return mv
    inner = mv[i + 23:j - 4]
    return mv[:i] + f'<g id="n3s">{inner}</g><g class="n3w"><use href="#n3s"/></g>' + mv[j:]


def handheld(D, phone=False):
    GLYPHS.clear()
    mv = opening.opening(D, 1.38 if phone else 1, ON)
    head = mv[:mv.index(">") + 1]
    mx, mw = UP[0], UP[2]; mh = mw * 9 / 16; my = UP[1] + (UP[3] - mh) / 2
    movie = f'<svg x="{mx:g}" y="{my:.3f}" width="{mw:g}" height="{mh:.3f}" viewBox="0 0 1280 720">' + flat_wall(mv[len(head):])
    far = view(6.4, 80, 56) if phone else view(4, 80, 86.3)  # phones start closer: the upper half, hinge and pads
    shut = view(6.4, 80, 118) if phone else view(4, 80, 100)  # the closed console sits lower on the desk
    near = view(1280 / mw * 1.002, mx + mw / 2, my + mh / 2)  # a hair over, so no edge of the bezel shows
    # in from the whole console, and back out to it at the end, so whoever missed the start still gets to see it
    soft = ";animation-timing-function:cubic-bezier(.45,0,.55,1)"
    out, ease = opening.END, ";animation-timing-function:cubic-bezier(.6,0,.3,1)"
    css = kf("n3z", [(0, f"transform:{shut}"), (LIFT, f"transform:{shut}{soft}"), (LIFT + SWING, f"transform:{far}"), (HOLD, f"transform:{far}{ease}"), (HOLD + ZOOM, f"transform:{near}"), (out, f"transform:{near}{ease}"), (out + ZOOM, f"transform:{far}"), (SHUT, f"transform:{far}{soft}"), (SHUT + SWING, f"transform:{shut}")]) + f".n3z{{transform:{near}}}"
    css += kf("n3o", [(0, "visibility:visible"), (HOLD + ZOOM + .05, "visibility:visible"), (HOLD + ZOOM + .06, "visibility:hidden"), (out - .06, "visibility:hidden"), (out - .05, "visibility:visible")]) + ".n3o{visibility:hidden}"
    t = HOLD + ZOOM
    css += kf("n3w", [(0, "filter:none;opacity:0"), (t + .24, "filter:none;opacity:0"), (t + .25, "filter:url(#wall);opacity:0"), (t + .6, "filter:url(#wall);opacity:1"), (opening.PICK + 1, "filter:url(#wall);opacity:1"), (opening.PICK + 1.01, "filter:none;opacity:0")]) + ".n3w{filter:url(#wall)}"
    # the screens go dark and the lid comes down; the loop starts over on that same shut console, so there is no seam to hide
    css += kf("n3v", [(0, "opacity:1"), (ON, "opacity:1"), (ON + .25, "opacity:0"), (opening.OFF, "opacity:0"), (opening.OFF + .3, "opacity:1")]) + ".n3v{opacity:0}"
    css += kf("n3m", [(0, "opacity:0"), (LIFT + SWING + .02, "opacity:0"), (LIFT + SWING + .1, "opacity:1"), (SHUT - .1, "opacity:1"), (SHUT - .02, "opacity:0")])
    # the kick tab is tapped once while the console is in view
    css += kf("n3f", [(0, "opacity:0"), (4.25, "opacity:0"), (4.3, "opacity:.55"), (4.65, "opacity:0")]) + ".n3f{opacity:0}" + press("n3k", [4.25], .2, "translateY(1px)") + "@media(prefers-reduced-motion:reduce){.n3z,.n3o,.n3w,.n3m,.n3f,.n3k,.n3v{animation:none}}"
    ground, inner, base, shade = body(); lcss, cover = lid(inner); css += lcss
    con = desk(phone, ground) + base + f'<svg x="{LO[0]:g}" y="{LO[1]:g}" width="{LO[2]:g}" height="{LO[3]:g}" viewBox="0 0 320 240">{lower()}{R(0, 0, 320, 240, "#06070a", 'class="n3v"')}</svg>' + shade + cover
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720"{head[head.index(" role"):]}<defs>{defs()}{keep()}</defs><style>{css}</style>'
    return o + R(0, 0, 1280, 720, "#000") + f'<g class="n3z"><g class="n3o">{con}</g><g class="n3m">{movie}</g></g></svg>'
