"""Cut card: every backdrop indoors is built from sheets with a pale cut edge, a shadow on the sheet behind, and paper grain on top."""
import base64, struct, zlib
from draw import *


def _tile(n=176, seed=5):
    """paper grain as a small seamless picture: bumps lit from the upper left. A picture, because filters are slow in Safari"""
    rnd = random.Random(seed); h = [[rnd.random() for _ in range(n)] for _ in range(n)]
    blur = lambda g: [[(4 * g[y][x] + 2 * (g[y][x - 1] + g[y][(x + 1) % n] + g[y - 1][x] + g[(y + 1) % n][x]) + g[y - 1][x - 1] + g[y - 1][(x + 1) % n] + g[(y + 1) % n][x - 1] + g[(y + 1) % n][(x + 1) % n]) / 16 for x in range(n)] for y in range(n)]
    h = blur(blur(h)); rows = b""
    for y in range(n):
        v = [max(-3, min(4, round((h[y][x] - h[y - 1][x - 1]) * 17))) + 3 for x in range(n)]
        rows += b"\0" + bytes(v[x] << 4 | v[x + 1] for x in range(0, n, 2))
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    plte = b"\0\0\0" * 4 + b"\xff\xff\xff" * 4; trns = bytes((56, 36, 18, 0, 15, 30, 46, 60))
    return base64.b64encode(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 4, 3, 0, 0, 0)) + chunk(b"PLTE", plte) + chunk(b"tRNS", trns) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b"")).decode()


DEFS = f'<pattern id="ppG" width="176" height="176" patternUnits="userSpaceOnUse"><image width="176" height="176" href="data:image/png;base64,{_tile()}"/></pattern>'
DEFS += '<pattern id="ppC" width="13" height="16" patternUnits="userSpaceOnUse"><rect width="13" height="16" fill="#5d3d22"/><path d="M0 2.5C3.500 2.500 3 13.500 6.500 13.500S9.500 2.500 13 2.500" fill="none" stroke="#d3a670" stroke-width="2.600"/></pattern>'
GRAIN = R(0, 0, 1280, 720, "url(#ppG)")


def cut(pts, seed=1, j=1.3, step_=38):
    """polygon as scissors leave it: long edges wander a little"""
    rnd = random.Random(seed); o = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step_))
        o += [(x0 + (x1 - x0) * k / n + (rnd.uniform(-j, j) if k else 0), y0 + (y1 - y0) * k / n + (rnd.uniform(-j, j) if k else 0)) for k in range(n)]
    return "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in o) + "Z"


def card(d, fill, lift=4, edge=None):
    """one sheet lying lift units above the one behind"""
    e = edge or mix(fill, "#fff4de", .5)
    far = P(d, "#000", f'transform="translate({lift * 1.1:g} {lift * 1.9:g})" opacity=".13"') if lift > 3 else ""
    return far + P(d, "#000", f'transform="translate({lift * .5:g} {lift * .8:g})" opacity=".32"') + P(d, e, 'transform="translate(-.7 -1.7)"') + P(d, fill)


box_ = lambda x, y, w, h: [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def crease(x, y, w, h, seed, n, up=False):
    """wood grain pressed into card: a dark line with a light one beside it"""
    rnd = random.Random(seed); d = ""
    for _ in range(n):
        if up: a = rnd.randint(8, max(9, w - 8)); b = rnd.randint(0, h // 2); d += f"M{x + a} {y + b}q{rnd.randint(-5, 5)} {rnd.randint(30, 60)} 0 {rnd.randint(70, max(71, h // 2))}"
        else: a = rnd.randint(0, w * 3 // 4); d += f"M{x + a} {y + rnd.randint(5, max(6, h - 5))}q{rnd.randint(30, 60)} {rnd.randint(-4, 4)} {rnd.randint(70, max(71, w // 5))} 0"
    return P(d, "none", 'stroke="#000" stroke-width="2" opacity=".2"') + P(d, "none", f'stroke="#fff" stroke-width="1.4" opacity=".15" transform="translate({"1.6 0" if up else "0 1.7"})"')


def edge(pts, seed=0):
    """cut end of corrugated board: a quadrilateral, long sides first"""
    d = "M" + "L".join(f"{x:g} {y:g}" for x, y in pts) + "Z"; (a, b), (c, e), (f, g), (h, i) = pts
    return P(d, "url(#ppC)") + P(f"M{a:g} {b:g}L{c:g} {e:g}", "none", 'stroke="#ecc792" stroke-width="3"') + P(f"M{h:g} {i:g}L{f:g} {g:g}", "none", 'stroke="#b98650" stroke-width="3"')


def cask(x, y, w, h, seed=0):
    b = w * .1; d = f"M{x} {y}Q{x - b:g} {y + h / 2:g} {x} {y + h}H{x + w}Q{x + w + b:g} {y + h / 2:g} {x + w} {y}Z"
    o = card(d, "#94663f", max(2, w * .06))
    o += "".join(P(f"M{x + w * k / 4:g} {y + 2}V{y + h - 2}", "none", 'stroke="#5e3c22" stroke-width="2" opacity=".6"') for k in (1, 2, 3))
    for q in (.16, .74): o += card(f"M{x - b * .55:g} {y + h * q:g}H{x + w + b * .55:g}V{y + h * (q + .11):g}H{x - b * .55:g}Z", "#5b5a5c", 1.6)
    return o + card(f"M{x - 1} {y}Q{x + w / 2:g} {y - w * .16:g} {x + w + 1} {y}Q{x + w / 2:g} {y + w * .16:g} {x - 1} {y}Z", "#bb8a59", 1.4)


def bottle(x, y, w, h, c, label=True):
    n = w / 3; d = f"M{x} {y}V{y - h * .62:.0f}Q{x} {y - h * .74:.0f} {x + n:.0f} {y - h * .78:.0f}V{y - h}H{x + w - n:.0f}V{y - h * .78:.0f}Q{x + w} {y - h * .74:.0f} {x + w} {y - h * .62:.0f}V{y}Z"
    o = card(d, c, 3) + P(f"M{x + 5} {y - 6}V{y - h * .6:.0f}l4 -4V{y - 6}Z", "#fff", 'opacity=".3"') + card(f"M{x + n - 1:.0f} {y - h - 8}h{n + 2:.0f}v9h{-n - 2:.0f}Z", "#c99d68", 1.2)
    return o + (card(f"M{x + 2} {y - 27}H{x + w - 2}V{y - 10}H{x + 2}Z", "#eadfbd", 1) + R(x + 6, y - 20, w - 12, 3, "#8c7452") if label else "")


def tavern(behind=""):
    """the quest counter; whoever stands behind it is passed in"""
    rnd = random.Random(3); o = f"<defs>{DEFS}</defs>" + R(0, 0, 1280, 720, "#2c1f18")
    for k in range(13):
        o += card(cut(box_(98 * k + 1, -6, 95, 500), k), mix("#5a4636", "#80603f", rnd.random()), 3) + crease(98 * k, 0, 95, 470, k + 40, 5, True)
    for x in (438, 751, 1160): o += card(cut([(x - 17, -5), (x + 14, -5), (x + 44, 480), (x + 10, 480)], x), "#9b7148", 6) + crease(x + 4, 20, 26, 420, x, 2, True)
    for y in (90, 300):
        x = 16
        while x < 1260:
            h, w = rnd.randint(40, 82), rnd.randint(26, 42)
            if rnd.randrange(5): o += bottle(x, y, w, h, rnd.choice(("#87934a", "#4c8a74", "#b8644a", "#5b8199", "#b98d54", "#d2a748", "#7a5c86")), rnd.randrange(4))
            else: o += cask(x + 2, y - 36, w - 4, 36)
            x += w + rnd.randint(5, 14)
        o += R(0, y + 26, 1280, 16, "#000", 'opacity=".2"') + R(0, y + 26, 1280, 8, "#000", 'opacity=".28"') + card(cut(box_(-6, y - 2, 1292, 14), y), "#b9834f", 3) + edge([(0, y + 10), (1280, y + 10), (1280, y + 27), (0, y + 27)])
    # between shelf and counter: mugs on hooks, slips pinned to the wall, drying herbs, a lantern
    for k, c in enumerate(("#d9c7a0", "#7b9aa3", "#c9785a")):
        x = 70 + k * 74; o += P(f"M{x + 18} 326v16", "none", 'stroke="#2a1a10" stroke-width="4"') + P(f"M{x + 34} 356q20 0 18 16t-20 14", "none", f'stroke="{mix(c, "#000000", .15)}" stroke-width="7"') + card(cut(box_(x, 344, 38, 50), k, .6), c, 4) + R(x + 4, 352, 30, 4, "#fff", 'opacity=".3"')
    for x, y, a, c in ((560, 344, -5, "#efe2bf"), (628, 352, 4, "#e6d3a6"), (806, 340, -3, "#efe2bf"), (872, 350, 6, "#dcc79a")):
        o += f'<g transform="rotate({a} {x + 26} {y})">' + card(cut(box_(x, y, 52, 64), x, .8), c, 4) + "".join(R(x + 8, y + 16 + q * 9, 36 - q % 2 * 9, 3, "#8c7350") for q in range(3)) + P(f"M{x + 32} {y + 46}l9 6l-9 6l-9 -6Z", "#c43b2c") + f'<circle cx="{x + 26}" cy="{y + 5}" r="4.500" fill="#c43b2c"/><circle cx="{x + 25}" cy="{y + 4}" r="1.500" fill="#fff" opacity=".7"/></g>'
    for x, c in ((712, "#6f8d45"), (742, "#8a9b52")): o += P(f"M{x} 326v14", "none", 'stroke="#c9a86a" stroke-width="3"') + "".join(card(f"M{x} 340q{a} 24 {a * 1.3:g} 52q{-a * 1.1 - 6:g} -20 {-a * 1.3:g} -52Z", c, 2) for a in (-13, 13, 1))
    o += R(0, 534, 1280, 186, "#241812") + "".join(card(cut([(600 + (x - 600) * .51, 534), (600 + (x + 143 - 600) * .51, 534), (x + 143, 726), (x, 726)], x), mix("#5a4130", "#805c3e", rnd.random()), 2) for x in range(-448, 2000, 148))
    o += behind
    # the counter: a sloping top, its corrugated edge, a panelled front
    o += P("M0 598L1280 553V590L0 640Z", "#000", 'opacity=".3"') + card(cut([(-6, 526), (1286, 484), (1286, 556), (-6, 602)], 9), "#6b4630", 4)
    o += "".join(P(f"M{x} {526 - x * .0328:.0f}v{74 - x * .002:.0f}", "none", 'stroke="#000" stroke-width="3" opacity=".25"') + P(f"M{x + 2} {526 - x * .0328:.0f}v{74 - x * .002:.0f}", "none", 'stroke="#fff" stroke-width="1.500" opacity=".16"') for x in range(80, 1280, 118))
    o += card(cut([(-6, 439), (1286, 390), (1286, 468), (-6, 509)], 4), "#b07a4b", 7) + f'<g transform="rotate(-2 640 450)">{crease(0, 432, 1280, 52, 77, 26)}</g>'
    o += edge([(0, 508), (1280, 467), (1280, 486), (0, 528)])
    # runner: crimson paper, a border strip, raised diamonds, a pennant hem
    o += card(cut([(640, 420), (1037, 405), (1040, 612), (644, 628)], 5), "#8d2b3c", 6)
    for k in range(9):
        x = 645 + k * 44; y = 627 - k * 1.8; o += card(f"M{x} {y:.0f}h44l-22 30Z", ("#d6a24c", "#a83a48")[k % 2], 3)
    for j in range(2):
        for k in range(4):
            x, y = 693 + k * 99 + j * 0, 478 + j * 92 - k * 4
            for r, c in ((42, "#a73c4b"), (28, "#d99a5a"), (15, "#8d2b3c")): o += card(f"M{x} {y - r}l{r} {r}l{-r} {r}l{-r} {-r}Z", c, 2.4)
    o += card(cut([(640, 418), (1037, 403), (1037, 415), (640, 430)], 6), "#d6a24c", 2) + cask(704, 606, 84, 116) + cask(982, 586, 66, 92)
    return o + R(0, 0, 1280, 720, "url(#lamp)", 'opacity=".8"') + GRAIN


def smithy(night=False):
    """the forge, in the same card"""
    rnd = random.Random(12); o = R(0, 0, 1280, 720, "#151a1b")
    a, b = ("#333f41", "#4b4a42") if night else ("#4b5a5a", "#6d6754")
    for k in range(14): o += card(cut(box_(94 * k - 14, -6, 91, 500), k, 1.3, 90), mix(a, b, rnd.random()), 3) + crease(94 * k - 14, 90, 91, 380, k + 7, 3, True)
    # rail with tools on hooks
    for x, h in ((468, 196), (520, 236), (842, 190)):
        o += card(f"M{x - 15} 150H{x + 15}L{x + 12} {h + 60}L{x} {h + 104}L{x - 12} {h + 60}Z", "#9fb0b4", 5) + P(f"M{x} 150H{x + 15}L{x + 12} {h + 60}L{x} {h + 104}Z", "#71848a") + card(f"M{x - 24} 142h48v10h-48Z", "#c8963e", 2) + card(f"M{x - 5} 112h10v31h-10Z", "#6d4527", 2)
    o += card("M888 118h12v58l22 82l-11 4l-17 -64l-17 64l-11 -4l22 -82Z", "#3c4447", 4) + '<circle cx="894" cy="180" r="4" fill="#a8b4b6"/>'
    for r, c in ((66, "#7d5433"), (52, "#b9854e"), (32, "#7d5433"), (14, "#d9b56a")):
        o += card(f"M{1196 - r} 214a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z", c, 4)
    o += R(0, 126, 1280, 12, "#000", 'opacity=".25"') + card(cut(box_(-6, 94, 1292, 14), 2), "#a77749", 4) + edge([(0, 106), (1280, 106), (1280, 122), (0, 122)])
    # barrel of shafts, then the furnace: a stone arch, fire in three sheets
    for x, t, c in ((52, 262, "#8a6038"), (84, 226, "#b18a55"), (110, 284, "#77502f")): o += card(f"M{x} {t}h9l-3 170h-9Z", c, 3) + card(f"M{x - 8} {t + 4}l12 -40l13 40Z", "#9fb0b4", 2)
    o += cask(36, 396, 100, 90)
    o += card(cut([(160, 480), (160, 300), (182, 226), (224, 182), (290, 164), (356, 182), (398, 226), (420, 300), (420, 480)], 3), "#4d4a47", 8)
    for k in range(9):
        t = math.pi * (1 + (k + .5) / 9); q = lambda r, e: (290 + r * math.cos(t + e), 296 + r * 1.02 * math.sin(t + e))
        o += card(cut([q(124, -.155), q(124, .155), q(86, .15), q(86, -.15)], k, 1.5, 20), rnd.choice(("#8a857c", "#777a78", "#9a9183")), 3)
    for j in range(4):
        for x in (166, 378): o += card(cut(box_(x, 306 + j * 43, 38, 38), j + x, 1.5, 20), rnd.choice(("#8a857c", "#777a78", "#9a9183")), 3)
    o += P("M206 480V300Q208 212 290 210Q372 212 374 300V480Z", "#2a0f08") + P("M206 480V300Q208 212 290 210Q372 212 374 300V312Q366 232 290 228Q214 232 214 312V480Z", "#000", 'opacity=".5"')
    o += card("M216 480Q204 400 238 338Q246 384 262 300Q290 340 298 384Q318 340 326 372Q352 420 362 480Z", "#e2541e", 4, "#ffb27a") + card("M234 480Q228 420 254 376Q262 420 280 372Q300 420 304 430Q318 406 324 428Q340 450 342 480Z", "#f59a2c", 3, "#ffe0a0") + card("M256 480Q254 446 276 416Q290 440 294 450Q306 440 316 480Z", "#ffdc62", 2, "#fff6cc")
    o += card("M214 480l70 -22l5 13l-52 16Z", "#6d4527", 3) + card("M364 480l-66 -24l-5 12l50 19Z", "#825634", 3)
    # books and a quill on the far end of the bench
    for x, w, h, c in ((1134, 24, 96, "#3f6b58"), (1160, 20, 84, "#4d7c66"), (1182, 26, 104, "#a33a36"), (1210, 22, 90, "#b98a4e"), (1234, 28, 108, "#6b4a7a")): o += card(cut(box_(x, 472 - h, w, h), x, .7), c, 4) + R(x + 3, 472 - h + 12, w - 6, 4, "#f0d48a", 'opacity=".8"') + R(x + 3, 472 - 20, w - 6, 4, "#f0d48a", 'opacity=".8"')
    # bench, with a banner over its front
    o += card(cut([(-6, 520), (1286, 520), (1286, 730), (-6, 730)], 8), "#5d3d28", 2) + "".join(card(cut(box_(k * 160 + 4, 536, 150, 200), k), ("#74502f", "#6a4629")[k % 2], 3) + crease(k * 160 + 4, 540, 150, 170, k, 3, True) for k in range(8))
    o += card(cut([(-6, 470), (1286, 470), (1286, 508), (-6, 508)], 6), "#ba8553", 7) + crease(0, 474, 1280, 30, 31, 22) + edge([(0, 507), (1280, 507), (1280, 526), (0, 526)])
    o += card(cut([(690, 500), (842, 500), (846, 700), (766, 672), (686, 700)], 4), "#3f86a8", 6) + "".join(card(f"M{694 + k * 24.5:.0f} 512h24l-12 20Z", "#e4eef0", 1.6) for k in range(6))
    o += '<g transform="rotate(38 766 604)">' + card("M728 562h58l16 12v14h-74Z", "#e4eef0", 3) + card("M757 588h16v74h-16Z", "#e4eef0", 3) + "</g>"
    # anvil
    o += card("M452 472L474 436L552 440L546 414L446 406L398 388H642V410L602 424L596 440L630 472Z", "#4b565b", 6) + card("M398 388H642V398H424Z", "#a9b8bc", 2)
    return o + GRAIN
