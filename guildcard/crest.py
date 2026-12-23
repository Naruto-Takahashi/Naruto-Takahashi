"""Monster crests. Every repository gets its own, built from its name and languages."""
import hashlib
from draw import *


def crest(name, colours, x, y, u):
    """20x20 mirrored pixel beast; the same name always gives the same beast"""
    h = list(hashlib.sha256(name.encode()).digest()); pick = lambda i, n: h[i] % n
    cs = (list(colours) + ["#c9a23c", "#8a5a34", "#5b4a86"])[:3]
    c = {}
    def put(i, j, v):  # i counts outward from the centre line
        if 0 <= i < 10 and 0 <= j < 20: c[9 - i, j] = c[10 + i, j] = v
    # wings, fins, legs or a spiny frill
    k = pick(0, 4)
    for j in range(5, 18):
        for i in range(4, 10):
            if (k == 0 and i - 4 <= (17 - j) * .55 and j > 4 + (9 - i) * .5 and (i * 2 + j) % 7 < 5) or (k == 1 and abs(j - 11) <= (i - 3) * .75 and i % 3) or (k == 2 and (j - 6) % 4 == (i // 3) % 2 and i < 10) or (k == 3 and i - 4 < 3 + (j % 3 == 0) * 2.5 and 6 < j < 17): put(i, j, "3" if (i + j) % 4 == 0 else "2")
    # horns
    k = pick(1, 5)
    for t in range(6):
        if k == 0: put(3 + t - (t > 3), 6 - t, "4"); put(4 + t - (t > 3), 6 - t, "4")
        if k == 1: put(2 + (t > 2), 6 - t, "4"); put(3 + (t > 3), 6 - t, "5")
        if k == 2 and t < 5: put(0, 6 - t, "4"); put(1 if t < 3 else 0, 6 - t, "5")
        if k == 3: put(5 + min(t, 3), 7 - t, "4"); put(5 + min(t, 3), 6 - t, "4")
        if k == 4: put(1 + t // 2, 5 - t, "5"); put(4 + t // 3, 7 - t, "4")
    # head
    k = pick(2, 4)
    for j in range(5, 18):
        t = (j - 5) / 12; w = (5.6 * (1 - (2 * t - 1) ** 2) ** .5 + .6, 6 - 4.6 * t, 5.8 if t < .55 else 3.4, 3 + 3.4 * t if t < .6 else 5.4 - (t - .6) * 8)[k]
        for i in range(10):
            if i < w: put(i, j, "2" if i > w - 1.6 else "1")
    # markings
    k = pick(3, 4)
    for j in range(6, 17):
        for i in range(6):
            if (9 - i, j) in c and c[9 - i, j] == "1" and ((k == 0 and i == 0) or (k == 1 and (i + j) % 4 == 0) or (k == 2 and j in (7, 14)) or (k == 3 and i == 3 and j % 2)): put(i, j, "3")
    # eyes
    k = pick(4, 4); y0 = 9
    if k == 0: put(2, y0, "6"); put(3, y0 - 1, "6"); put(2, y0 + 1, "0"); put(3, y0, "0")
    elif k == 1: [put(a, y0 + b, "6") for a in (2, 3) for b in (0, 1)]; put(2, y0 + 1, "0")
    elif k == 2: [put(a, y0 + b, "6") for a in (0, 1) for b in (-1, 0, 1)]; put(0, y0, "0"); put(2, y0, "0")
    else: put(2, y0 - 1, "6"); put(3, y0 + 1, "6"); put(4, y0 - 1, "6"); put(2, y0, "0")
    # jaw
    k = pick(5, 4)
    for i in range(4): put(i, 14, "0")
    if k == 0: put(1, 15, "5"); put(3, 15, "5"); put(3, 16, "5")
    elif k == 1: put(0, 13, "4"); put(0, 14, "4"); put(1, 14, "4"); put(0, 15, "5")
    elif k == 2: [put(3 + a, 15 + b, "5") for a, b in ((0, 0), (1, 1), (0, 2), (-1, 3))]
    else: [put(i, 14, "5") for i in (0, 2)]; [put(i, 15, "0") for i in range(3)]
    pal = {"0": "#120c0a", "1": cs[0], "2": mix(cs[0], "#1a100c", .42), "3": cs[1], "4": "#e8d9b0", "5": "#fff8e4", "6": "#ffdf3a"}
    return grid(["".join(c.get((i, j), ".") for i in range(20)) for j in range(20)], x, y, u, lambda v, i, j: pal[v], outline="#120c0a")


def framed(name, colours, x, y, s):
    """crest on the brown tile used for monster icons"""
    o = R(x, y, s, s, "#3d352c", f'rx="{s * .07:.1f}"') + R(x + s * .035, y + s * .035, s * .93, s * .93, "#6b5e4c", f'rx="{s * .05:.1f}"')
    q = s * .11
    o += "".join(R(x + s * .06 + i * q, y + s * .06 + j * q, q, q, "#5c503f") for i in range(8) for j in range(8) if (i + j) % 2)
    return o + crest(name, colours, x + s * .1, y + s * .1, round(s * .04, 2))
