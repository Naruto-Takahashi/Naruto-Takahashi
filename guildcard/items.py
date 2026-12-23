"""Item box icons: one colour, one shade, black outline. Every pixel here is drawn for this card."""
import math
from draw import P

W_, GR, LB, BL, YE, OR, RE, PK, PU, DP = "#ffffff", "#66bb7d", "#93d6ec", "#9db4ff", "#f4d064", "#f79a5f", "#dc4858", "#f78b99", "#c3a6df", "#8a1a9a"


def _polar(f, n=15):
    c = n // 2
    return ["".join(f(i - c, j - c) for i in range(n)) for j in range(n)]


def _flash(x, y):
    r = math.hypot(x, y); d = abs((math.degrees(math.atan2(y, x)) + 22.5) % 45 - 22.5)
    if r > 7.4: return "."
    return "1" if r < 1.2 or r * math.sin(math.radians(d)) < .55 or (r > 4.4 and d < 12) else "0"


def _scale(x, y):
    if abs(x) + abs(y) > 7: return "."
    a, b = x + y + 7, x - y + 7
    return "0" if a % 5 == 4 or b % 5 == 4 else "1" if a % 5 < 2 or y < -2 else "2"


def _charm(x, y):
    r = math.hypot(x, y); a = max(abs(x), abs(y))
    if a == 7 and min(abs(x), abs(y)) >= 5 or (a == 7 and min(abs(x), abs(y)) < 1): return "1"
    if r > 5.7: return "."
    return "1" if r > 4.6 else "0" if r > 3.7 else "1" if x + y < 0 else "2"


# (minimum contributions, name, colours from few to many, picture)
ITEMS = [
    (1, "コミット草", (GR, LB), (
        "......11......", ".11...11...11.", ".1111.11.1111.", "...11111111...",
        ".....1111.....", "..11..11..11..", "11111111111111", "...11.11.11...",
        ".111..11..111.", ".111111111111.", "...22211222...", "......11..11..",
        "......11..12..", "......122222..", ".......2222...",
    )),
    (3, "眠気ざましの薬", (GR, YE), (
        "111........111", ".100100001001.", ".100110011001.", ".100011110001.",
        ".100001100001.", ".100010010001.", ".100100001001.", ".100000000001.",
        ".101111111101.", ".101111111101.", ".102222222201.", ".102222222201.",
        ".102222222201.", ".100000000001.", ".111111111111.",
    )),
    (5, "プルリク茸", (LB, RE, PU), (
        ".....1111.....", "...11111111...", "..1110011111..", ".111000110011.",
        ".111111110011.", "11001111111111", "10011111111111", "11111111111111",
        "00000222200000", ".....1221.....", ".....1221.....", "....112211....",
        "....222222....", ".....2222.....",
    )),
    (10, "ひらめきの種袋", (W_, OR, RE), (
        ".....1111.....", "....110011....", "....100001....", ".....1001.....",
        ".....1111.....", "....100001....", "....111111....", "...11111111...",
        "..1111111111..", ".111011110111.", ".110001100011.", "11000011000011",
        "11111111111111", ".222222222222.", "..2222222222..",
    )),
    (15, "マージ鉱石", (W_, BL, PU), (
        ".........11...", "...11...1111..", "..1111..11122.", "..2222..22222.",
        "..............", "....11111.....", "...11111111...", "..11111111112.",
        ".111101111222.", ".111011112222.", "11101111122222", "11111112222222",
        ".222222222222.", "..2222222222..",
    )),
    (25, "こんがり夜食", (OR, YE, PK), (
        "....111111....", "...11111111...", "1..11111111..1", "11011101110111",
        "11101110110111", ".110111111011.", "11102222220111", "1..22222222..1",
        "...22222222...", "....222222....",
    )),
    (40, "閃き玉", (W_, YE, RE), _polar(_flash)),
    (60, "大デプロイ樽", (RE, YE), (
        "....1.11.1....", ".....1111.....", "...11111111...", "..1111111111..",
        ".000000000000.", "11101111110111", "11101111110111", "11101111110111",
        "00000000000000", "22202222220222", "22202222220222", ".000000000000.",
        "..2222222222..", "...22222222...",
    )),
    (80, "大物の鱗", (BL, GR, DP), _polar(_scale)),
    (120, "伝説の護石", (YE,), _polar(_charm)),
]


def pick(c):
    """contributions in a day -> (kind, colour), None for a day off"""
    k = max((i for i, it in enumerate(ITEMS) if c >= it[0]), default=None)
    if k is None: return None
    lo, cols = ITEMS[k][0], ITEMS[k][2]
    hi = ITEMS[k + 1][0] if k + 1 < len(ITEMS) else lo + 1
    return k, cols[min(len(cols) - 1, (c - lo) * len(cols) // (hi - lo))]


def symbol(k):
    """16 x 16 box, takes its colour from the fill of <use>"""
    g = ITEMS[k][3]; h, w = len(g), max(map(len, g)); ox, oy = (16 - w) / 2, (16 - h) / 2
    c = {(i, j): v for j, r in enumerate(g) for i, v in enumerate(r) if v != "."}
    dark = {(i + a, j + b) for i, j in c for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0), (0, 0))} - {q for q, v in c.items() if v != "0"}

    def runs(s):
        d = ""
        for i, j in sorted(s, key=lambda q: (q[1], q[0])):
            if (i - 1, j) in s: continue
            n = 1
            while (i + n, j) in s: n += 1
            d += f"M{i + ox:g} {j + oy:g}h{n}v1h-{n}z"
        return d
    two = runs({q for q, v in c.items() if v == "2"})
    return f'<g id="i{k}" shape-rendering="crispEdges">' + P(runs(dark), "#0a0506") + f'<path d="{runs({q for q, v in c.items() if v in "12"})}"/>' + (P(two, "#000000", 'opacity=".33"') if two else "") + "</g>"


def use(k, col, x, y, s):
    return f'<use href="#i{k}" fill="{col}" transform="translate({x:g} {y:g}) scale({s / 16:g})"/>'
