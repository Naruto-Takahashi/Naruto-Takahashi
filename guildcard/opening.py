"""Opening movie: pick a save -> loading screen -> quest sheet -> clear stamp. Pure SVG + CSS, no script."""
import re
import hunt
from pages import *

LOOP = hunt.LOOP  # seconds
HUNT = 20.3  # when the hunt begins
PICK = 7.0  # the save screen holds this long at the top of every loop


def kf(name, steps):
    """steps: (second, css) -> one looping keyframes rule"""
    if steps[-1][0] < LOOP: steps = [*steps, (LOOP, steps[-1][1])]  # hold the last pose to the end
    return f"@keyframes {name}{{" + "".join(f"{t / LOOP * 100:.2f}%{{{c}}}" for t, c in steps) + f"}}.{name}{{animation:{name} {LOOP}s linear infinite}}"


# ---- landscape, one tile is 1280 wide -------------------------------------
def flake(x, y, r, f="#a9cfe0"):
    arm = lambda a, p, q: (round(p * math.cos(a) - q * math.sin(a), 2), round(p * math.sin(a) + q * math.cos(a), 2))
    d = "".join("M0 0L{0[0]:g} {0[1]:g}M{1[0]:g} {1[1]:g}L{2[0]:g} {2[1]:g}L{3[0]:g} {3[1]:g}".format(arm(a, 0, -1), arm(a, -.3, -.85), arm(a, 0, -.55), arm(a, .3, -.85)) for a in (k * math.pi / 3 for k in range(6)))
    return f'<path d="{d}" stroke="{f}" stroke-width=".13" fill="none" transform="translate({x} {y}) scale({r})"/>'


def stone(x, y, r, a=0):
    p = lambda q: [(x + q * math.cos(a + k * math.pi / 3), y + q * .86 * math.sin(a + k * math.pi / 3)) for k in range(6)]
    q = lambda l: [(round(i, 1), round(j, 1)) for i, j in l]
    return poly(q(p(r)), "#a89a94") + poly(q(p(r * .72)), "#cbbfb6")


def pix(rows, x, y, u, pal, m=False):
    return grid([r[::-1] for r in rows] if m else rows, x, y, u, lambda v, i, j: pal[v], outline=None)


CRAB = ["1.1......1.1", "111......111", ".1..2..2..1.", ".1.111111.1.", "..13111131..", "..11111111..", ".1.1.11.1.1."]
SNAKE = ["......1111", ".....1121p", ".....1111.", "......11..", "11...113..", ".31.113...", "..1113....", "...33....."]
BEAST = ["...1111111...", "..122222221..", ".12222222211.", ".122222222141", ".112222222111", "..111111111..", "..1.1...1.1..", "..3.3...3.3.."]
BIRD = ["1....1", ".1..1.", "..11..", "...1.."]
FISH = ["......33......", ".....3..3.....", "..1111111...11", ".111111111.11.", "11411111111...", "12222222211...", ".222222222...."]


def clouds():
    o = ""
    for x, y, s in ((70, 96, 1), (330, 142, .8), (560, 70, 1.1), (840, 128, .9), (1090, 84, 1)):
        c = lambda dx, dy, f, a: P(f"M{x + dx} {y + dy}h{92 * s:.0f}v{-16 * s:.0f}h{-40 * s:.0f}v{8 * s:.0f}h{22 * s:.0f}M{x + dx - 26 * s:.0f} {y + dy + 13 * s:.0f}h{98 * s:.0f}M{x + dx} {y + dy}v{-24 * s:.0f}h{34 * s:.0f}", "none", f'stroke="{f}" stroke-width="{7.5 * s:.1f}" opacity="{a}"')
        o += c(0, 0, "#f7fbf4", .92)
    return o


def far():
    o = P("M0 330V250H70L96 206H232L262 262H356V330ZM640 330V262L664 150Q668 136 684 136H764Q780 136 784 152L812 330ZM968 330L986 236H1120L1150 286H1280V330Z", "#b98a5e")
    o += P("M70 250L96 206H232L246 232L210 222L186 240L150 220L120 238ZM664 150Q668 136 684 136H764Q780 136 784 152L789 182L760 166L736 188L704 164L660 186ZM986 236H1120L1134 260L1096 250L1060 266L1020 248Z", "#8fa04e")
    for x, y, s in ((120, 262, 1), (196, 250, .8), (712, 206, 1), (748, 256, 1.2), (690, 286, .8), (1030, 286, 1), (1102, 282, .8), (1220, 306, .7), (320, 292, .8)):
        o += R(x - 2 * s, y, 4 * s, 24 * s, "#7a3a2c") + "".join(R(x - w * s, y - h * s, 2 * w * s, 8 * s, "#c64a50" if h != 12 else "#dd6a68") for w, h in ((22, 4), (15, 12), (8, 20)))
    # a far lighthouse, half lost in haze
    o += '<g opacity=".62">' + poly([(444, 330), (456, 96), (496, 96), (508, 330)], "#a9a6b4") + "".join(R(450 + (k % 2) * 6, 120 + k * 26, 44 - (k % 2) * 8, 9, "#8e8a9e") for k in range(8)) + R(446, 80, 60, 18, "#8e8a9e") + R(458, 52, 36, 28, "#f7e6a0") + poly([(450, 52), (502, 52), (476, 28)], "#c65a4c") + "</g>"
    return o


def snow():
    o = P("M0 300L60 250L110 318L150 290L196 330L300 206Q314 186 330 206L420 322L500 196Q518 170 536 198L618 312L676 244Q690 230 704 246L770 330L850 268L900 316L1010 190Q1026 170 1042 190L1140 312L1196 262L1280 300V470H0Z", "#f1f6f3")
    o += P("M0 372Q160 340 320 368T640 366T960 370T1280 372V470H0Z", "#dcebea")
    for a in ((316, 262, 30), (518, 254, 34), (1026, 248, 32), (690, 292, 20), (60, 296, 18), (850, 306, 18), (1196, 300, 20)): o += flake(*a)
    for x, y, r in ((410, 340, 15), (440, 358, 12), (382, 358, 10), (590, 322, 14), (620, 344, 17), (1120, 330, 15), (1150, 352, 12), (900, 346, 14), (150, 330, 12), (180, 352, 15), (1262, 330, 11), (744, 344, 12)): o += stone(x, y, r, x)
    bp = {"1": "#6e4a38", "2": "#8f6248", "3": "#3c2720", "4": "#f3e6c8"}
    o += pix(BEAST, 250, 318, 4.6, bp) + pix(BEAST, 940, 322, 4.6, bp, True) + pix(BEAST, 1002, 336, 3.2, bp, True)
    for x, y in ((476, 350), (820, 352), (70, 350)): o += P(f"M{x} {y}v-38M{x} {y - 14}l-13 -13v-9M{x} {y - 22}l12 -10v-8", "none", 'stroke="#93a3a4" stroke-width="4"')
    return o


def forest():
    o = P("M0 470Q60 440 130 456T300 398Q420 350 560 372T800 452Q900 480 1000 440T1190 432Q1240 440 1280 470V640H0Z", "#23603a")
    o += P("M290 640Q310 420 470 386Q640 372 740 470Q800 540 800 640Z", "#174a35") + P("M900 640Q960 470 1090 452Q1200 452 1250 640Z", "#1c5438")
    rnd = random.Random(7)
    for k in range(34):
        x = rnd.randint(8, 1262); y = rnd.randint(486, 560); s = rnd.choice((.8, 1, 1.2))
        o += P(f"M{x} {y}q{-3 * s:.1f} {-14 * s:.1f} {5 * s:.1f} {-22 * s:.1f}h{9 * s:.1f}v{7 * s:.1f}h{-5 * s:.1f}", "none", f'stroke="{rnd.choice(("#3d8a4c", "#0f3527", "#66a653"))}" stroke-width="4"')
    for x, y, s in ((390, 446, 1), (430, 430, .8), (468, 452, 1.1), (1040, 494, .9), (1078, 484, 1.1)):  # giant pink mushrooms
        o += R(x - 3 * s, y, 6 * s, 30 * s, "#d9c3d2") + P(f"M{x - 19 * s:.1f} {y + 2}Q{x} {y - 34 * s:.1f} {x + 19 * s:.1f} {y + 2}Z", "#b06c9c") + R(x - 8 * s, y - 10 * s, 5 * s, 4 * s, "#ecd0e2") + R(x + 4 * s, y - 7 * s, 4 * s, 4 * s, "#ecd0e2")
    o += P("M560 520L596 458L668 452L716 500L700 556L600 566Z", "#0a1c26") + "".join(P(f"M{x} {y}l5 -13l5 13l-5 6Z", c) for x, y, c in ((598, 520, "#4fc3e8"), (624, 496, "#7f8cf0"), (650, 528, "#4fc3e8"), (676, 502, "#a4e6f0"), (640, 552, "#7f8cf0")))
    o += pix(SNAKE, 500, 470, 5, {"1": "#f0c83c", "2": "#1a1210", "3": "#3f7fc0", "p": "#e0443c"}) + pix(SNAKE, 1160, 474, 4.4, {"1": "#f0c83c", "2": "#1a1210", "3": "#3f7fc0", "p": "#e0443c"}, True)
    for x, y, h in ((60, 520, 92), (104, 530, 70), (240, 520, 84), (850, 530, 96), (892, 540, 66)): o += tree(x, y, h, "#dfe9e4", "#ffffff").replace(' filter="url(#sh)"', "")
    return o


def cliff():
    o = P("M0 566H64V548H170V560H236V590H300V560H352V544H470V556H560V590H640V600H700V566H768V548H884V562H960V590H1040V572H1090V552H1204V566H1280V680H0Z", "#c5bcae")
    o += P("M0 566H64V548H170V560H236V572H170V560H64V578H0ZM300 560H352V544H470V556H560V568H470V556H352V572H300ZM700 566H768V548H884V562H960V574H884V562H768V578H700ZM1040 572H1090V552H1204V566H1280V578H1204V566H1090V584H1040Z", "#8fae4a")
    for k, x in enumerate(range(16, 1280, 27)):
        if not (236 < x < 296 or 560 < x < 700 or 960 < x < 1036): o += poly([(x, 584 + k * 7 % 9), (x + 11, 584 + k * 7 % 9), (x + 6 + k % 3, 624 + k * 5 % 14)], "#8a8078" if k % 3 else "#756b64")
    return o


def ground():
    o = P("M0 628Q80 610 170 622T360 616T560 626T760 614T960 624T1140 614T1280 628V720H0Z", "#86a62c") + P("M0 640Q160 628 330 640T660 638T980 642T1280 640V720H0Z", "#6d8f22")
    for k in range(30): x = 14 + k * 43; o += poly([(x, 632), (x + 5, 612 - k * 7 % 11), (x + 10, 632)], "#5b7f1e" if k % 2 else "#a4bf3e")
    for x, s, c in ((96, 1, 0), (268, 1.25, 1), (452, .9, 0), (610, 1.2, 1), (790, 1, 0), (962, 1.3, 1), (1150, 1, 0)):  # two kinds of paper trees
        o += P(f"M{x - 7 * s:.0f} 640V{640 - 38 * s:.0f}h{-9 * s:.0f}v{-7 * s:.0f}h{32 * s:.0f}v{7 * s:.0f}h{-9 * s:.0f}V640Z", "#54301c")
        if c: o += "".join(P(f"M{x - w * s:.0f} {640 - y * s:.0f}L{x} {640 - (y + 34) * s:.0f}L{x + w * s:.0f} {640 - y * s:.0f}Z", f) for w, y, f in ((38, 40, "#2f7d4c"), (30, 58, "#3f9659"), (20, 76, "#57ad68")))
        else: o += R(x - 32 * s, 640 - 82 * s, 64 * s, 40 * s, "#3f9659", f'rx="{12 * s:.0f}"') + R(x - 20 * s, 640 - 100 * s, 42 * s, 34 * s, "#57ad68", f'rx="{12 * s:.0f}"') + "".join(R(x + a * s, 640 - b * s, 6 * s, 6 * s, "#e8624c") for a, b in ((-18, 62), (6, 80), (16, 60)))
    cp = {"1": "#d8532c", "2": "#1a1210", "3": "#ffd9b0"}
    o += pix(CRAB, 350, 622, 3.4, cp) + pix(CRAB, 1048, 624, 3, cp)
    for x in (30, 196, 540, 706, 880, 1226): o += daisy(x, 646, 9, x).replace(' filter="url(#sh)"', "")
    return o + R(0, 650, 1280, 70, "#7a5a2c") + R(0, 650, 1280, 5, "#5c421e") + "".join(P(f"M{20 + k * 67} {672 + k * 13 % 34}h{16 + k % 3 * 8}v4h{-10 - k % 3 * 8}v4h-6z", "#96743c" if k % 2 else "#64491f") for k in range(19))


def ship():
    """paper airship with a terminal prompt on its balloon"""
    o = P("M96 92Q104 54 150 50Q160 36 184 36Q208 36 218 50Q264 54 272 92Q240 112 184 112T96 92Z", "#79c3d8") + P("M150 50Q136 82 158 111L184 112V36Q160 36 150 50Z", "#a4dceb") + P("M96 92Q184 116 272 92L268 100Q184 124 100 100Z", "#4a93ab")
    o += P("M166 64l14 11l-14 11M188 88h18", "none", 'stroke="#fff" stroke-width="7"') + P("M140 110L152 140M228 110L216 140M184 114V138", "none", 'stroke="#d8c07a" stroke-width="3.4"')
    return o + P("M136 138H234L222 160H150Z", "#3c2417") + R(136, 134, 98, 6, "#c98f3a") + '<g class="pr">' + P("M124 136h7v26h-7zM121 146h12v6h-12z", "#1c1210") + "</g>"


def loading():
    lay = lambda f, sec: f'<g class="sc" style="animation-duration:{int(sec)}s"><g id="t{sec}">{f}</g><use href="#t{sec}" x="1280"/></g>'
    w = world.recolour
    o = R(0, 0, 1280, 720, "url(#sky2)") + lay(far(), 90) + lay(clouds(), 64) + lay(w(snow()), 46) + f'<g class="fl">{ship()}</g>'
    o += lay(w(forest()), 26) + lay(w(cliff()), 15) + lay(w(ground()), 8) + world.night_sky(1010, 100, 50, 70, 190) + world.falling(20)
    if world.NIGHT:  # things that keep glowing after dark
        glow = lambda x, y, q, c: f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c}" opacity=".25"/><circle cx="{x}" cy="{y}" r="{q * .4:.0f}" fill="{c}" opacity=".9"/>'
        o += lay(glow(476, 66, 46, "#ffe07a") + poly([(490, 60), (900, 6), (900, 110), (490, 72)], "#ffe9a0", 'opacity=".16"'), 90.5) + '<g class="fl">' + glow(184, 146, 26, "#ffc04a") + "</g>"
        o += lay("".join(glow(x, y, 20, "#ff9adf") for x, y in ((390, 436), (430, 420), (468, 440), (1040, 484), (1078, 474))) + "".join(glow(x, y, 16, "#7fe6ff") for x, y in ((603, 518), (629, 494), (655, 526), (681, 500))), 26.5) + lay("".join(glow(x, 662, 12, "#ffd24a") for x in (182, 540, 880, 1226)), 8.5)
    o += '<ellipse cx="322" cy="706" rx="290" ry="9" fill="#2c1c0a" opacity=".45"/>'
    for k, n in enumerate(NAMES): o += f'<g class="bo" style="animation-delay:-{k * .13:.2f}s">{otomo(n, 70 + k * 142, 606 + (k % 2) * 6, 6.2, 1)}</g>'
    # hand-made lettering, bobbing one letter at a time
    x = 818; o += '<g>'
    for k, c in enumerate("Now Loading"):
        if c != " ":
            col = ("#ffe9a0" if k in (0, 4) else "#cfe6ff") if world.NIGHT else "#0d1c5c" if k in (0, 4) else "#0f4a78"
            o += f'<g class="lt" style="animation-delay:{k * .09:.2f}s">' + T(c, x, 704, 58, col, w=900, extra=f'stroke="{col}" stroke-width="3" stroke-linejoin="round"') + f'<path d="M{x + 9} 708h14a7 7 0 0 1-14 0Z" fill="#49bdf0"/></g>'
        x += width(c, 58, 900) + 9 if c != " " else 24
    return o + "</g>" + R(0, 0, 1280, 720, "url(#weave)")


def sheet(op):
    """torn quest paper with the introduction"""
    rnd = random.Random(5); a, b, c, d_ = 420, 176, 860, 586; e = []
    n = 26
    for k in range(n): e.append((a + (c - a) * k / n, b + rnd.choice((0, 0, 0, 7, 3))))
    for k in range(n): e.append((c - rnd.choice((0, 0, 0, 7, 3)), b + (d_ - b) * k / n))
    for k in range(n): e.append((c - (c - a) * k / n, d_ - rnd.choice((0, 0, 0, 7, 3))))
    for k in range(n): e.append((a + rnd.choice((0, 0, 0, 7, 3)), d_ - (d_ - b) * k / n))
    title = T(op["title"], 640, 118, 37, "#3b130c", "m", 860, 1, maxw=560, extra='stroke="#f6eed6" stroke-width="7" stroke-linejoin="round" paint-order="stroke"')
    title += R(396, 138, 488, 3.4, "#6d5840") + hook(393, 124, "#6d5840", 1) + hook(887, 124, "#6d5840", -1)
    # thin paper: the land shows through, the rim is browned, the fibres are blotchy
    d = "M" + "L".join(f"{x:g} {y:g}" for x, y in e) + "Z"
    o = poly([(x + 4, y + 6) for x, y in e], "#000", 'opacity=".2"') + f'<clipPath id="pq"><path d="{d}"/></clipPath><g clip-path="url(#pq)">' + P(d, "#b8aa7e", 'opacity=".9"')
    o += "".join(f'<circle cx="{rnd.randint(a + 10, c - 10)}" cy="{rnd.randint(b + 10, d_ - 10)}" r="{rnd.randint(14, 46)}" fill="{rnd.choice(("#8a7a52", "#d2c59c", "#9c8c62"))}" opacity="{rnd.choice((.1, .14, .2))}"/>' for _ in range(46))
    o += P("".join(f"M{rnd.randint(a, c)} {rnd.randint(b, d_)}l{rnd.randint(8, 26)} {rnd.randint(-5, 5)}" for _ in range(60)), "none", 'stroke="#e6dcb8" stroke-width="1.6" opacity=".35"')
    o += P(d, "none", 'stroke="#6a5a36" stroke-width="40" opacity=".22"') + P(d, "none", 'stroke="#5d4c2c" stroke-width="14" opacity=".3"') + "</g>" + P(d, "none", 'stroke="#5d5136" stroke-width="2.6"')
    def lab(t, y): return T(t, 640, y, 25, "#1c4a78", "m", 860) + R(562, y + 8, 156, 2, "#1c4a78") + hook(562, y - 19, "#4c8a92", 1) + hook(718, y - 19, "#4c8a92", -1)
    o += '<g class="qTx">' + title + lab("依頼主", 222) + T(op["client"], 640, 261, 25, "#4a3216", "m", 800, maxw=380) + lab("依頼内容", 300)
    for k, t in enumerate(op["text"][:7]): o += T(t, 458, 341 + k * 34.4, 25.4, "#fffdf4", w=760, maxw=370, extra='stroke="#4a4028" stroke-width="3.4" stroke-linejoin="round" paint-order="stroke"')
    return o + "</g>"


def stamp():
    oct_ = lambda w, h, k: f"M{-w + k} {-h}H{w - k}L{w} {-h + k}V{h - k}L{w - k} {h}H{-w + k}L{-w} {h - k}V{-h + k}Z"
    m = P(oct_(486, 276, 150), "#fff") + P(oct_(468, 258, 142), "#000") + P(oct_(458, 248, 138), "#fff") + P(oct_(262, 116, 34), "#000") + P(oct_(440, 230, 130), "none", 'stroke="#000" stroke-width="4"')
    # top: a horned helm over crossed blades
    m += R(-88, -250, 176, 138, "#000")
    for d in (-1, 1):
        q = lambda *a: poly([(d * x, y) for x, y in a], "#fff")
        m += q((-70, -124), (-58, -118), (74, -226), (82, -246), (62, -238)) + poly([(d * x, y) for x, y in ((4, -122), (54, -140), (62, -196), (44, -226), (4, -236))], "#000")
    for d in (-1, 1):
        q = lambda f, *a: poly([(d * x, y) for x, y in a], f)
        m += q("#fff", (0, -230), (22, -226), (40, -204), (42, -168), (26, -138), (0, -124)) + q("#fff", (30, -212), (58, -218), (74, -246), (80, -212), (62, -188), (42, -190)) + q("#000", (8, -186), (34, -194), (30, -176), (10, -172)) + q("#000", (3, -164), (8, -164), (8, -134), (3, -130)) + q("#000", (16, -162), (21, -162), (19, -142), (16, -140))
    for s in (-1, 1):
        for k in range(4): m += poly([(s * (112 + k * 44), -236), (s * (148 + k * 44), -236), (s * (130 + k * 44), -198)], "#000") + poly([(s * (112 + k * 44), -130), (s * (148 + k * 44), -130), (s * (130 + k * 44), -168)], "#000")
        m += R(s * 190 - 88, -186, 176, 5, "#000")
        # sides: nested code brackets
        for k in range(4): m += P(f"M{s * (292 + k * 40)} {-104 + k * 6}L{s * (330 + k * 34)} 0L{s * (292 + k * 40)} {104 - k * 6}", "none", 'stroke="#000" stroke-width="11"')
        for y in (-1, 1): m += P(f"M{s * 300} {y * 134}L{s * 396} {y * 134}L{s * 350} {y * 196}L{s * 312} {y * 220}Z", "#000") + P(f"M{s * 314} {y * 146}L{s * 372} {y * 146}L{s * 326} {y * 200}Z", "#fff") + P(f"M{s * 412} {y * 126}l{s * 20} {y * -14}v{y * -22}h{-s * 20}Z", "#000")
    # bottom: four companions
    for k, n in enumerate(NAMES):
        x = -219 + k * 116; m += R(x, 128, 90, 108, "#000", 'rx="8"') + ai(n, x + 45, 218, .74, mono=("#fff", "#000")) + R(x + 12, 136, 66, 5, "#fff") + R(x + 12, 224, 66, 5, "#fff")
    # the letters are cut into the same block, with ink running off their feet
    rnd = random.Random(31)
    for t, y in (("QUEST", -12), ("CLEAR", 88)):
        m += T(t, 0, y, 84, "#fff", "m", 900, 10, ak=.98, extra='stroke="#fff" stroke-width="6" stroke-linejoin="miter"')
        x = -width(t, 84, 900, 10, ak=.98) / 2
        for k, c in enumerate(t):  # a small half-disc of ink under most letters
            q = width(c, 84, 900, ak=.98)
            if k % 4 != 2: m += P(f"M{x + q / 2 - 8:.1f} {y + 7}h16a8 8 0 0 1-16 0Z", "#fff")
            x += q + 10
    # worn print: the outer ring breaks, the edges chip, the ink skips in streaks and specks
    ring = [(-486 + 150, -276), (486 - 150, -276), (486, -126), (486, 126), (486 - 150, 276), (-486 + 150, 276), (-486, 126), (-486, -126)]
    for k in range(44):
        a, b = ring[k % 8], ring[(k + 1) % 8]; f = rnd.random(); x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        L = math.hypot(b[0] - a[0], b[1] - a[1]); tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L; z = rnd.choice((5, 8, 12, 16, 22)); dep = z * rnd.uniform(.7, 2.2)
        if k % 11 == 5: z, dep = 26, 46  # a clean break through the outer ring
        m += poly([(round(x - tx * z, 1), round(y - ty * z, 1)), (round(x + tx * z * rnd.uniform(.5, 1.2), 1), round(y + ty * z, 1)), (round(x - ty * dep + tx * rnd.uniform(-z, z), 1), round(y + tx * dep, 1))], "#000")
    streak = lambda n, w, l: P("".join(f"M{rnd.uniform(-480, 480):.0f} {rnd.uniform(-270, 270):.0f}l{rnd.uniform(l * .4, l):.0f} {rnd.uniform(-l * .25, 0):.0f}" for _ in range(n)), "none", f'stroke="#000" stroke-width="{w}" stroke-linecap="round"')
    m += streak(70, 2.2, 46) + streak(36, 4, 22) + streak(160, 3.4, .6) + streak(60, 6, .6)
    G = '<linearGradient id="stI" x1="0" y1="0" x2="1" y2=".6"><stop offset="0" stop-color="#ea2a22"/><stop offset=".35" stop-color="#d4140f"/><stop offset=".62" stop-color="#f0362c"/><stop offset="1" stop-color="#cf1610"/></linearGradient>'
    return G + f'<mask id="st" maskUnits="userSpaceOnUse" x="-500" y="-290" width="1000" height="580">{m}</mask>' + R(-490, -280, 980, 560, "url(#stI)", 'mask="url(#st)"')


def plate():
    """pale ground under the stamp's letters and faces, so they read over a busy scene"""
    return P("M-228 -116H228L262 -82V82L228 116H-228L-262 82V-82Z", "#fff6e0", 'opacity=".4"') + "".join(R(-219 + k * 116, 128, 90, 108, "#fff6e0", 'rx="8" opacity=".4"') for k in range(len(NAMES)))


def border():
    C = "#e01f1b"; o = ""
    for k in range(32):
        x = k * 40
        if 14 <= k <= 17: continue
        o += P(f"M{x} 4h40v5h-13v14h-14v-14h-13zM{x + 13} 28h14l-7 9z", C)
    o += R(566, 4, 148, 6, C) + "".join(f'<path d="M636 12h8v34h-8z" fill="{C}" transform="rotate({a} 640 10)"/>' for a in (-60, -30, 0, 30, 60))
    return o + f'<g transform="translate(0 720) scale(1 -1)">{o}</g>'


def back():
    """dark rubble wall behind the record sheet, with the clear stamp worn into it"""
    rnd = random.Random(8); o = R(0, 0, 1280, 720, "#06090b"); y = 0; hi = ""
    while y < 720:
        h = rnd.choice((30, 36, 42, 48)); x = -rnd.randint(0, 60)
        while x < 1280:
            w = rnd.choice((48, 64, 80, 96, 120)); dy = rnd.randint(-2, 2)
            o += f'<rect x="{x + 2}" y="{y + 2 + dy}" width="{w - 4}" height="{h - 4}" rx="{rnd.choice((3, 6, 9))}" fill="{rnd.choice(("#1b2429", "#202a2f", "#182024", "#232d30", "#151c20", "#262f33"))}"/>'
            hi += f"M{x + 5} {y + 4 + dy}h{w - 12}"; x += w
        y += h
    o += P(hi, "none", 'stroke="#3a484e" stroke-width="2" opacity=".45"')
    o += '<radialGradient id="vgR" r=".75"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>'
    o += '<g transform="translate(640 372) scale(.9)" opacity=".62"><use href="#stp"/></g>' + R(0, 0, 1280, 720, "#070b0d", 'opacity=".3"') + R(0, 0, 1280, 720, "url(#vgR)")
    o += band(-10, 0, 590, 56, "#c40d0a", 4, 6, 8) + R(0, 49, 566, 2.6, "#f0a020") + R(0, 4, 566, 2.6, "#f0a020") + "".join(poly([(x, 19), (x + 9, 28), (x, 37)], "#f0a020") for x in (548, 560))
    return o + T("更新情報", 22, 40, 31, "#fff", w=720, ls=1)


def foot(N, E):
    o = R(56, 654, 1168, 2.6, "#c9cfcf") + curl(22, 640, "#e8ecec", 1, 1, 4) + curl(1258, 640, "#e8ecec", -1, 1, 4) + T("残り時間", 60, 697, 29, "#f4f6f6", w=700)
    n = int(E - N)
    o += "".join(f'<g class="ck{k}">{T(str(n - k), 316, 697, 30, "#f4f6f6", "m", 700)}</g>' for k in range(n))
    return o + '<circle cx="1112" cy="687" r="15" fill="none" stroke="#e8ecec" stroke-width="3"/>' + T("A", 1112, 695, 21, "#f4f6f6", "m", 800) + T("終了", 1142, 697, 29, "#f4f6f6", w=700)


def result(D, N, E):
    """the busiest day of the year, set against the record it broke"""
    import items
    r = D["record"]; n = int(E - N); vis = lambda on: f"visibility:{'visible' if on else 'hidden'}"
    css = kf("actR", [(0, "opacity:0;" + vis(0)), (N - .01, "opacity:0;" + vis(0)), (N, "opacity:0;" + vis(1)), (N + .35, "opacity:1;" + vis(1)), (E, "opacity:1;" + vis(1)), (E + .4, "opacity:0;" + vis(1)), (E + .41, "opacity:0;" + vis(0))]) + ".actR{opacity:0;visibility:hidden}"
    for k in range(n): css += kf(f"ck{k}", [(0, "opacity:0")] + ([(N + k - .01, "opacity:0")]) + [(N + k, "opacity:1"), (N + k + .99, "opacity:1"), (N + k + 1, "opacity:0" if k < n - 1 else "opacity:1")]) + f".ck{k}{{opacity:0}}"
    slide = lambda c, at, frm: kf(c, [(0, f"opacity:0;transform:{frm}"), (N + at, f"opacity:0;transform:{frm}"), (N + at + .25, "opacity:1;transform:none")])
    css += slide("rA", .5, "translateX(-40px)") + slide("rB", 1.3, "translateY(-26px)") + slide("rC", 1.7, "scale(1.5)") + slide("rD", 2.2, "scale(2.4)") + ".rA,.rB,.rC,.rD{transform-box:fill-box;transform-origin:50% 50%}@keyframes dn{50%{transform:translateY(7px)}}.dn{animation:dn .8s ease-in-out infinite}"
    kind, col = items.pick(r["count"]) or (0, items.ITEMS[0][2][0])
    ids = iter(range(99))
    def sh(t, x, y, s, a="l", w=720, f="#fff"):  # drawn once, shadow cast with <use>
        i = f"rt{next(ids)}"; return f'<use href="#{i}" x="2" y="3" fill="#000"/><g fill="{f}">' + T(t, x, y, s, "inherit", a, w, 1, extra=f'id="{i}"') + "</g>"
    o = "<defs>" + items.symbol(kind) + "</defs>" + sh("狩人生活記録", 640, 166, 33, "m") + sh("1日の最多貢献", 640, 276, 44, "m", 820)
    o += R(574, 316, 132, 132, "#4c4842", 'rx="8" stroke="#2a2724" stroke-width="4"') + items.use(kind, col, 588, 330, 104)
    o += f'<g class="rA">{sh("これまで", 424, 506, 33)}{sh(str(r["prev"]) + "回", 880, 506, 34, "r")}</g>'
    o += '<g class="rB"><g class="dn">' + poly([(598, 532), (682, 532), (640, 580)], "#f0561c") + poly([(616, 541), (664, 541), (640, 568)], "none", 'stroke="#2a0d04" stroke-width="4"') + "</g></g>"
    crown = grid([".....11.....", ".1...11...1.", "11..1111..11", ".1.114411.1.", ".1111331111.", ".1141331411.", ".1111111111.", "..22222222..", "..23222232.."], 372, 598, 3.2, lambda v, i, j: {"1": "#f9cf1c", "2": "#c98a06", "3": "#e0301e", "4": "#fff3a0"}[v])
    o += f'<g class="rC">{crown}{sh(f"{int(r['day'][5:7])}月{int(r['day'][8:])}日", 424, 626, 33)}{sh(str(r["count"]) + "回", 880, 626, 37, "r", 820, "#ffe14a")}</g>'
    rib = band(-142, -30, 284, 60, "#e02312", 4, 7, 12) + R(-126, -25, 252, 2.4, "#ff8a5a") + R(-126, 23, 252, 2.4, "#ff8a5a") + T("記録更新", 0, 15, 41, "#ffe32e", "m", 900, 4, extra='stroke="#5a0a04" stroke-width="7" stroke-linejoin="round" paint-order="stroke"')
    return css, o + f'<g transform="translate(932 136) rotate(20)"><g class="rD">{rib}</g></g>'


def squeeze(svg):
    """rewrite long absolute paths (mostly lettering) as relative ones in tenths; draws the same, a fifth smaller"""
    def rel(d):
        tok = re.findall(r"[MLHVQCZ]|-?\d*\.?\d+", d); out, i, prev = [], 0, ""; cx = cy = sx = sy = 0
        def emit(c, vals):
            nonlocal prev
            s = "" if c == prev and c != "m" else c; first = not s
            for v in vals:
                t = f"{v / 10:.1f}".rstrip("0").rstrip("."); t = t.replace("0.", ".", 1) if abs(v) < 10 else t
                s += t if ((not s and not first) or (s and s[-1].isalpha()) or t[0] == "-") else " " + t
            out.append(s); prev = c
        while i < len(tok):
            c = tok[i]; i += 1
            if c == "Z": out.append("z"); prev = "z"; cx, cy = sx, sy; continue
            n = {"M": 2, "L": 2, "Q": 4, "C": 6, "H": 1, "V": 1}[c]
            while i < len(tok) and tok[i] not in "MLHVQCZ":
                a = [round(float(x) * 10) for x in tok[i:i + n]]; i += n
                if c in "HV": emit(c.lower(), [a[0] - (cx if c == "H" else cy)]); cx, cy = (a[0], cy) if c == "H" else (cx, a[0]); continue
                emit(c.lower(), [a[k] - (cy if k % 2 else cx) for k in range(n)]); cx, cy = a[-2], a[-1]
                if c == "M": sx, sy, c = cx, cy, "L"
        return "".join(out)
    fine = re.compile(r"\.\d\d")  # finer than tenths: leave alone
    return re.sub(r'd="(M[MLHVQCZ0-9 .\-]{200,})"', lambda m: f'd="{m[1] if fine.search(m[1]) else rel(m[1])}"', svg)


def opening(D, zoom=1):
    s = save(D); a = s.index("<defs>") + 6; b = s.index("</defs>"); defs, body = s[a:b], s[b + 7:-6]
    op = D["opening"]
    vis = lambda on: f"visibility:{'visible' if on else 'hidden'}"
    E = 42.8  # fade back to the save screen
    N = 35.4  # the record sheet takes over from the stamp
    S = HUNT + hunt.LENGTH + .2  # the stamp lands
    css = kf("actA", [(0, "opacity:1;" + vis(1)), (PICK, "opacity:1;" + vis(1)), (PICK + .4, "opacity:0;" + vis(1)), (PICK + .41, "opacity:0;" + vis(0)), (E + .4, "opacity:0;" + vis(0)), (E + .41, "opacity:0;" + vis(1)), (E + 1, "opacity:1;" + vis(1)), (LOOP, "opacity:1;" + vis(1))])
    css += kf("actB", [(0, "opacity:0;" + vis(0)), (PICK + .4, "opacity:0;" + vis(0)), (PICK + .41, "opacity:0;" + vis(1)), (PICK + .9, "opacity:1;" + vis(1)), (E - .1, "opacity:1;" + vis(1)), (E + .4, "opacity:0;" + vis(1)), (E + .41, "opacity:0;" + vis(0)), (LOOP, "opacity:0;" + vis(0))])
    css += kf("actC", [(0, "opacity:0;transform:scaleY(.1)"), (PICK + 3.2, "opacity:0;transform:scaleY(.1)"), (PICK + 3.45, "opacity:1;transform:scaleY(1.03)"), (PICK + 3.55, "opacity:1;transform:none"), (HUNT - .6, "opacity:1;transform:none"), (HUNT - .3, "opacity:0;transform:none"), (LOOP, "opacity:0;transform:none")])
    css += kf("actL", [(0, vis(1)), (HUNT + .3, vis(1)), (HUNT + .31, vis(0)), (E + .42, vis(0)), (E + .43, vis(1)), (LOOP, vis(1))])
    css += kf("actH", [(0, "opacity:0;" + vis(0)), (HUNT - .01, "opacity:0;" + vis(0)), (HUNT, "opacity:0;" + vis(1)), (HUNT + .3, "opacity:1;" + vis(1)), (N + .4, "opacity:1;" + vis(1)), (N + .41, "opacity:0;" + vis(0)), (LOOP, "opacity:0;" + vis(0))])  # gone once the record sheet covers it
    css += kf("actD", [(0, "opacity:0;transform:scale(2.1)"), (S, "opacity:0;transform:scale(2.1)"), (S + .18, "opacity:.9;transform:scale(.95)"), (S + .28, "opacity:.9;transform:scale(1.025)"), (S + .4, "opacity:.92;transform:none"), (N, "opacity:.92;transform:none"), (N + .3, "opacity:0;transform:none")])
    css += kf("actE", [(0, "opacity:0"), (S + .5, "opacity:0"), (S + .7, "opacity:1"), (N, "opacity:1"), (N + .3, "opacity:0")])
    rcss, sheet2 = result(D, N, E)
    css += rcss
    css += kf("actF", [(0, "opacity:0")] + [(PICK - 1.2 + k * .14 + e, f"opacity:{v}") for k in range(8) for e, v in ((0, .75 * (k % 2)), (.13, .75 * (k % 2)))] + [(PICK + .05, "opacity:0"), (LOOP, "opacity:0")])
    hcss, battle = hunt.scene_hunt(D, kf, HUNT)
    css += hcss + ".actH{visibility:hidden}" + kf("qTx", [(0, "opacity:0"), (PICK + 3.75, "opacity:0"), (PICK + 4.1, "opacity:1")]) + ".qTx{opacity:0}"
    css += ".actC{transform-origin:640px 381px}.actB{visibility:hidden}.actD,.actC,.actE,.actF{opacity:0}@keyframes sc{to{transform:translateX(-1280px)}}.sc{animation:sc linear infinite}@keyframes fa{0%,49.9%{visibility:inherit}50%,100%{visibility:hidden}}.fa,.fb{animation:fa .36s infinite}.fb{animation-delay:-.18s}@keyframes bo{0%,100%{transform:none}50%{transform:translateY(-6px)}}.bo{animation:bo .36s infinite ease-in-out}@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(12px)}}.fl{animation:fl 4s infinite ease-in-out}@keyframes lt{0%,30%,100%{transform:none}15%{transform:translateY(-12px)}}.lt{animation:lt 1.8s infinite ease-in-out}@keyframes pr{0%,49.9%{opacity:1}50%,100%{opacity:.25}}.pr{animation:pr .16s infinite}"
    css += "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    defs += '<linearGradient id="sky2" x2="0" y2="1"><stop offset="0" stop-color="#23224f"/><stop offset=".05" stop-color="#46699c"/><stop offset=".16" stop-color="#8fb8cb"/><stop offset=".3" stop-color="#cfe5d6"/><stop offset=".5" stop-color="#eef1da"/></linearGradient><pattern id="weave" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 .6h5M0 3.1h5" stroke="#1c2a20" stroke-width=".9" opacity=".13"/><path d="M.6 0v5M3.1 0v5" stroke="#fff" stroke-width=".8" opacity=".12"/></pattern>'
    win = R(300, 634, 680, 62, "#0b1512", 'opacity=".9"') + R(300, 634, 680, 62, "none", 'stroke="#2f7a52" stroke-width="2.6"') + "".join(curl(x, y, "#58b884", p, q, 2) for x, p in ((302, 1), (978, -1)) for y, q in ((636, 1), (694, -1))) + T(op["clear"], 640, 674, 25, "#f6f6f2", "m", 740, maxw=640)
    o = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" role="img" aria-label=' + quoteattr(op["title"] + "。" + "".join(op["text"])) + f"><defs>{defs}</defs><style>{css}</style>" + R(0, 0, 1280, 720, "#000")
    o += f'<g class="actA">{body}' + R(54, 146, 564, 98, "#fffbe0", 'rx="10" class="actF"') + "</g>"
    return squeeze(o + f'<g class="actB"><g class="actL">{loading()}</g><g transform="translate(640 {332 if zoom == 1 else 356}) scale({zoom}) translate(-640 -332)"><g class="actC">{sheet(op)}</g></g><g class="actH">{battle}{R(0, 0, 1280, 720, "url(#weave)")}</g><g class="actE">{border()}</g><g transform="translate(640 340)"><g class="actD">{plate()}<g id="stp">{stamp()}</g></g></g><g class="actE">{win}</g><g class="actR">{back()}<g transform="{"translate(640 74) scale(1.12) translate(-640 -140)" if zoom > 1 else "translate(0 0)"}">{sheet2}</g>{foot(N, E)}</g></g></svg>')
