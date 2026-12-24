"""Characters: the four AI companions and the hunter. All drawn here from simple shapes."""
from draw import *

NAMES = ["Claude", "Codex", "Agy", "Muse"]


def _eyes(xs, y, r):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><circle cx="{x + r * .22:.1f}" cy="{y + r * .1:.1f}" r="{r * .55:.1f}" fill="#141a2e"/>' for x in xs)


def ai(n, x, y, s=1, pose=0, mono=None, flip=1):
    """companion standing on (x, y), 100 units wide. pose -1/0/1 swings the legs; mono=(ink, paper) draws a stamp"""
    ink, paper = mono or (None, None)
    c = lambda v: ink or v
    foot = lambda xs, h, w, f: "".join(R(q - w / 2 + pose * (3 if i % 2 else -3), -h, w, h - (4 if pose and (i % 2 == (pose > 0)) else 0), f, f'rx="{w * .3:.1f}"' if n != "Claude" else "") for i, q in enumerate(xs))
    if n == "Codex":
        f = c("url(#gCx)"); o = foot((-13, 13), 20, 11, c("#2f35c8"))
        o += "".join(f'<circle cx="{27 * math.sin(a):.1f}" cy="{-49 - 26 * math.cos(a):.1f}" r="19.5" fill="{f}"/>' for a in (k * math.pi / 3 + .3 for k in range(6))) + f'<circle cx="0" cy="-49" r="27" fill="{f}"/>'
        o += P("M-22 -62L-12 -48L-22 -34M0 -35H21", "none", f'stroke="{paper or "#fff"}" stroke-width="7.6" stroke-linecap="round" stroke-linejoin="round"')
    elif n == "Agy":
        d = "M-43 0Q-53 -1 -51 -7C-29 -13 -27 -88 0 -88C27 -88 29 -13 51 -7Q53 -1 43 0C25 -3 21 -40 0 -40C-21 -40 -25 -3 -43 0Z"
        o = P(d, c("url(#gAh)")) + ("" if mono else P(d, "url(#gAv)")) + (_eyes((-9, 9), -64, 7) if not mono else "".join(f'<circle cx="{q}" cy="-64" r="5.5" fill="{paper}"/>' for q in (-9, 9)))
    elif n == "Muse":
        o = foot((-26, 4), 16, 10, c("#0b4fd0")) + P("M-47 -40L-27 -70L-26 -20L1 -64L4 -20L29 -58L30 -24L47 -42", "none", f'stroke="{c("url(#gMu)")}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"')
        o += _eyes((-27, 0), -68, 9) if not mono else f'<circle cx="-27" cy="-68" r="4.5" fill="{paper}"/><circle cx="0" cy="-62" r="4.5" fill="{paper}"/>'
    else:  # Claude, and the stand-in for anyone without a drawing yet
        f = c("#d97757"); o = foot((-29, -16, 16, 29), 13, 6.6, f) + R(-38, -64, 76, 52, f) + R(-51, -38, 102, 13, f) + "".join(R(q, -51, 6.8, 12.6, paper or "#241410") for q in (-26, 19.2))
    g = '<linearGradient id="gCx" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="-95" y2="-5"><stop offset="0" stop-color="#b3a9ff"/><stop offset=".5" stop-color="#7f8cff"/><stop offset="1" stop-color="#3b42ff"/></linearGradient>' if n == "Codex" else '<linearGradient id="gAh" gradientUnits="userSpaceOnUse" x1="-30" x2="24" y1="-50" y2="-80"><stop offset=".1" stop-color="#22b860"/><stop offset=".45" stop-color="#f6b91a"/><stop offset=".8" stop-color="#ff4b3e"/></linearGradient><linearGradient id="gAv" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="-78" y2="-34"><stop offset="0" stop-color="#3186ff" stop-opacity="0"/><stop offset="1" stop-color="#3186ff"/></linearGradient>' if n == "Agy" else '<linearGradient id="gMu" gradientUnits="userSpaceOnUse" x1="-40" x2="44" y1="0" y2="0"><stop offset="0" stop-color="#0a55f0"/><stop offset="1" stop-color="#16a0ff"/></linearGradient>' if n == "Muse" else ""
    return f'<g transform="translate({x:g} {y:g}) scale({s * flip:g} {s:g})">{"" if mono else g}{o}</g>'


def face(n, x, y, u=2.7):
    """list icon, 12u x 10u"""
    return ai(n, x + 6 * u, y + 10 * u, u * .118)


def otomo(n, x, y, u, step_=None):
    """companion in a 12u x 16u box; step_ given = running"""
    a = (x + 6 * u, y + 16 * u, u * .15)
    if step_ is None: return ai(n, *a)
    return f'<g class="fa">{ai(n, *a, 1)}</g><g class="fb">{ai(n, *a, -1)}</g>'


# ---- the hunter: seen from behind, face never shown -------------------------
# Both great swords share one frame: pommel at (0, -364), tip at (0, 372), so either can be worn, held or laid out for show.
def axe():
    """the great sword she hunts with: a cleaver on a long iron haft, a smouldering rock for a pick, a spike at the end"""
    K, I, L, H = "#14160f", "#3b3d33", "#6d7060", "#a9ad97"
    o = poly([(-10, 60), (-34, 118), (-62, 128), (-150, 196), (-92, 214), (-58, 236), (-12, 238)], K) + poly([(-14, 84), (-34, 130), (-64, 142), (-128, 190), (-84, 202), (-54, 222), (-14, 224)], "#4a4038") + poly([(-40, 142), (-66, 152), (-104, 180), (-70, 184), (-46, 206), (-30, 176)], "#8e2f1c") + P("M-44 156L-84 176L-56 180L-38 196", "none", 'stroke="#ff8a3c" stroke-width="7" stroke-linejoin="round"')
    # the blade: dark slab, ground edge, two trident marks
    o += poly([(6, -20), (74, -112), (178, 250), (6, 214)], K) + poly([(12, -8), (66, -84), (150, 234), (12, 204)], "#33372d") + poly([(74, -100), (170, 243), (138, 236), (58, -72)], "#8fb3a2") + poly([(74, -100), (170, 243), (158, 240), (68, -88)], "#d8ece0")
    fork = lambda x, y, c: f'<g transform="translate({x} {y}) rotate(14)">' + P("M0 34V-26M-20 -30V-6Q-20 6 0 6Q20 6 20 -6V-30", "none", f'stroke="{c}" stroke-width="8"') + "".join(poly([(a - 9, -24), (a, -42), (a + 9, -24)], c) for a in (-20, 0, 20)) + "</g>"
    o += fork(64, 158, "#aab39c") + fork(48, 62, "#12140e")
    # haft: a bundle of tubes, a thin neck, a heavier housing behind the blade, the spike
    o += R(-13, -160, 26, 168, K) + "".join(R(x, -156, 6, 160, c) for x, c in ((-10, I), (-3, H), (4, L))) + R(-6, 4, 12, 46, K) + R(-3, 4, 4, 46, L)
    o += R(-19, 40, 38, 186, K) + "".join(R(x, 45, 9, 176, c) for x, c in ((-15, L), (-5, H), (6, I))) + R(-21, 72, 42, 9, L) + R(-21, 186, 42, 9, L)
    o += poly([(-13, 226), (13, 226), (17, 262), (0, 372), (-17, 262)], K) + poly([(-9, 230), (0, 230), (0, 356), (-12, 262)], L) + poly([(0, 230), (8, 230), (12, 262), (0, 356)], "#c9ccb4")
    # caged grip with thorns
    o += R(-11, -350, 22, 196, K) + R(-7, -346, 5, 190, L) + R(4, -346, 4, 190, I)
    for y in (-352, -286, -222, -166): o += R(-16, y, 32, 13, K) + R(-13, y + 3, 26, 5, L)
    return o + "".join(poly([(d * 12, y), (d * 27, y + 9), (d * 12, y + 17)], K) for y in (-330, -306, -264, -242, -200) for d in (1, -1)) + poly([(-10, -350), (0, -366), (10, -350)], L)


def goldsword(spread=False):
    """the great sword forged from the bug: gold shell round a violet gem. spread: the plates fanned open, as when it is held"""
    K, D, A, B, E, E2 = "#3a2206", "#7a4a0c", "#c8860f", "#f0b41e", "#f4dc62", "#fff3a4"
    o = ""
    if spread:
        o += poly([(-10, -30), (62, -150), (118, -40), (150, 60), (110, 160), (20, 250), (-14, 200)], "#241a5c") + poly([(0, 40), (120, -20), (140, 60), (100, 150), (24, 220)], "#3d3a9a") + "".join(P(f"M6 10L{x} {y}", "none", 'stroke="#ffb07a" stroke-width="5"') for x, y in ((84, -96), (128, -6), (134, 78), (92, 158), (34, 226)))
        plates = [[(28, -150), (40, -262), (84, -330), (92, -200), (118, -128), (74, -62)], [(62, -70), (128, -138), (170, -76), (178, -8), (92, 0)], [(80, 14), (182, 8), (196, 74), (164, 130), (72, 66)], [(62, 76), (152, 142), (136, 212), (92, 244), (32, 122)], [(20, 118), (84, 250), (52, 318), (0, 372), (-16, 230)]]
        for p in plates:
            cx, cy = sum(a for a, _ in p) / len(p), sum(b for _, b in p) / len(p); q = lambda f: [(round(cx + (a - cx) * f, 1), round(cy + (b - cy) * f, 1)) for a, b in p]
            o += poly(p, K) + poly(q(.93), E) + poly(q(.7), D) + poly(q(.6), B) + poly([q(.6)[0], q(.6)[1], (cx, cy)], A)
        o += poly([(-54, -4), (-20, 60), (-6, 250), (0, 372), (-26, 220), (-58, 60)], K) + poly([(-52, 6), (-22, 60), (-10, 240), (-26, 200), (-54, 58)], E)
    else:
        rim = [(-16, -120), (-54, -6), (-46, 70), (-30, 190), (0, 372), (70, 262), (122, 196), (150, 50), (98, -40), (62, -120), (30, -250)]
        o += poly(rim, K) + poly([(-14, -116), (-49, -4), (-41, 70), (-25, 190), (2, 352), (66, 256), (117, 192), (144, 50), (94, -36), (57, -118), (28, -232)], E)
        o += "".join(P(f"M{a} {b}l{c} {d}", "none", f'stroke="{f}" stroke-width="3" opacity=".6"') for a, b, c, d, f in [(-46 + k * 2.6, 16 + k * 26, 14, 8, A) for k in range(9)] + [(66 + k * 11.5, -104 + k * 23, -18, 6, A) for k in range(7)] + [(138 - k * 8, 66 + k * 30, -18, -4, A) for k in range(5)] + [(88 - k * 15, 226 + k * 22, -8, -18, A) for k in range(5)])
        o += poly([(-10, -112), (-34, -2), (-24, 90), (-8, 196), (12, 292), (60, 226), (98, 176), (120, 52), (76, -28), (40, -112), (22, -190)], D) + poly([(-6, -106), (-28, -2), (-18, 90), (0, 200), (16, 276), (56, 218), (92, 170), (112, 54), (70, -24), (34, -106), (20, -170)], B)
        # rays pressed into the shell, running out from the gem
        o += "".join(poly([(a, b), (c, d), (e, f)], D) for a, b, c, d, e, f in ((26, 40, 104, 40, 104, 62), (24, 54, 98, 92, 92, 128), (18, 64, 82, 160, 60, 186), (8, 70, 44, 204, 24, 240), (-4, 68, 4, 190, -8, 140), (26, 4, 70, -20, 84, 10), (12, -36, 32, -100, 44, -72))) + "".join(P(f"M{a} {b}L{c} {d}", "none", f'stroke="{E2}" stroke-width="3"') for a, b, c, d in ((30, 34, 106, 36), (28, 52, 96, 88), (20, 64, 78, 158), (10, 72, 38, 204), (28, 2, 66, -22)))
    # gem in its square frame
    f = lambda r, c, e="": poly([(4, 16 - r * 1.3), (4 + r, 16), (4, 16 + r * 1.3), (4 - r, 16)], c, e)
    o += f(52, K) + f(47, B) + f(38, D) + f(33, A) + f(23, K) + f(19, "#c02a8c") + poly([(4, -8), (23, 16), (4, 16)], "#ff9ade") + poly([(-15, 16), (4, 16), (4, 40)], "#7a1668")
    # grip runs straight into the shell
    o += poly([(-13, -324), (13, -324), (22, -160), (30, -60), (4, -36), (-34, -30), (-16, -150)], K) + poly([(-9, -320), (2, -320), (6, -60), (-26, -38), (-11, -150)], A) + poly([(2, -320), (9, -320), (17, -160), (24, -62), (6, -48)], D) + "".join(P(f"M-10 {-300 + k * 34}l22 12", "none", f'stroke="{B}" stroke-width="4"') for k in range(6))
    return o + poly([(-17, -318), (-12, -334), (0, -368), (12, -334), (17, -318), (0, -306)], K) + poly([(-11, -320), (0, -356), (0, -312)], E) + poly([(11, -320), (0, -356), (0, -312)], A)


WORN = '<g transform="translate(-6 -372) rotate(38)">'  # slung across the back, grip over the right shoulder


INK = "#2a1a22"  # one outline for the hunter, as dark as the one round the weapons and the prey
SKIN, SKIN2, CLOTH, CLOTH2, RED, RED2, RED3, GOLD, GOLD2 = "#f2c4a0", "#cf9474", "#f1ead6", "#c2bba6", "#a5222c", "#5e121c", "#d8483f", "#eab03a", "#9a6416"
HAIR, HAIR2, HAIR3 = "#564355", "#33263a", "#a48db0"


def sh(d, fill, w=3.4, e=""): return P(d, fill, f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {e}')


def ln(d, c, w, e=""): return P(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}')


def _low():
    """legs, skirt, back of the blouse"""
    foot = sh("M-61 -40L-34 -40L-31 -14Q-30 2 -46 2Q-68 3 -80 -3Q-80 -12 -68 -18Z", SKIN, 3) + sh("M-62 -20Q-48 -28 -32 -18L-30 -4Q-30 3 -46 3Q-70 4 -82 -2Q-80 -12 -68 -17Z", RED3, 3) + P("M-82 -2Q-60 -5 -30 -5Q-30 3 -46 3Q-70 4 -82 -2Z", RED2) + ln("M-61 -34L-34 -28M-35 -36L-60 -24", RED, 5)
    o = foot + f'<g transform="translate(29 -1) scale(-1 1)">{foot}</g>'
    # she stands on the left leg; the right one is set out to the side
    o += sh("M-70 -300C-73 -252 -70 -214 -64 -180L-26 -180C-22 -216 -10 -256 -7 -300Z", SKIN) + P("M-24 -300C-24 -256 -34 -216 -38 -182L-27 -182C-23 -216 -11 -256 -8 -300Z", SKIN2)
    o += sh("M6 -300C16 -254 30 -216 38 -184L77 -192C80 -226 76 -264 66 -300Z", SKIN) + P("M48 -300C62 -262 66 -226 63 -190L75 -192C78 -226 74 -264 64 -300Z", SKIN2)
    o += sh("M-66 -192C-76 -156 -78 -116 -65 -80C-61 -64 -61 -50 -61 -35L-34 -35C-33 -62 -26 -92 -24 -122C-22 -152 -24 -174 -24 -192Z", "#3d3442") + P("M-36 -190C-34 -150 -36 -110 -44 -76L-46 -37L-36 -37C-35 -62 -28 -92 -26 -122C-24 -152 -26 -174 -26 -190Z", "#251e2b") + ln("M-66 -150C-70 -124 -66 -100 -60 -82", "#7a6c80", 4) + sh("M-69 -198Q-46 -190 -22 -198L-23 -182Q-46 -174 -67 -182Z", "#5a4d60", 2.6)
    o += sh("M36 -196C38 -158 48 -122 58 -86C63 -66 64 -50 64 -35L91 -38C95 -70 100 -100 97 -128C94 -158 84 -182 78 -204Z", "#3d3442") + P("M66 -198C80 -164 84 -124 80 -84L80 -38L89 -39C93 -70 98 -100 95 -128C92 -158 82 -182 76 -200Z", "#251e2b") + ln("M46 -160C50 -132 56 -110 62 -92", "#7a6c80", 4) + sh("M33 -200Q56 -196 79 -208L82 -193Q60 -181 36 -184Z", "#5a4d60", 2.6)
    # skirt: lace underneath, then pleats lit from the left, each ending in a pointed petal
    n = 11; hem = lambda k: (-126 + 252 * k / n, -276 + 26 * math.sin(math.pi * k / n) - 5 * k / n); top = lambda k: -47 + 94 * k / n
    lace = [(-112 + 224 * k / 22, -252 + 26 * math.sin(math.pi * k / 22) + (8 if k % 2 else -3)) for k in range(23)]
    o += sh("M-108 -292L" + "L".join(f"{a:.0f} {b:.0f}" for a, b in lace) + "L108 -296Z", "#f4eee0", 2.6) + "".join(f'<circle cx="{a:.0f}" cy="{b - 8:.0f}" r="2" fill="#b9ae9c"/>' for a, b in lace[1::2])
    for k in [0, 10, 1, 9, 2, 8, 3, 7, 4, 6, 5]:
        (a, b), (c, d) = hem(k), hem(k + 1); m = (a + c) / 2; h = (b + d) / 2; t0, t1 = top(k), top(k + 1); lit = mix("#c42f36", "#6d1520", k / (n - 1))
        o += sh(f"M{t0:.0f} -392Q{t0 + (a - t0) * .42:.0f} -350 {a:.0f} {b:.0f}Q{a + 2:.0f} {b + 14:.0f} {m:.0f} {h + 27:.0f}Q{c - 2:.0f} {d + 14:.0f} {c:.0f} {d:.0f}Q{t1 + (c - t1) * .42:.0f} -350 {t1:.0f} -392Z", lit, 2.6)
        o += P(f"M{t1:.0f} -390Q{t1 + (c - t1) * .42:.0f} -350 {c:.0f} {d:.0f}L{c - 9:.0f} {d + 8:.0f}Q{t1 + (c - t1) * .3:.0f} -340 {t1:.0f} -390Z", "#000", 'opacity=".3"')
        o += P(f"M{m:.0f} {h - 24:.0f}l6 11l-6 12l-6 -12Z", "#ffb648", 'stroke="#5e2a10" stroke-width="1.6"') + ln(f"M{a + 5:.0f} {b + 9:.0f}Q{m - 4:.0f} {h + 16:.0f} {m:.0f} {h + 21:.0f}Q{m + 4:.0f} {h + 16:.0f} {c - 5:.0f} {d + 9:.0f}", "#f0785a", 2.4)
    o += P("M-50 -392Q0 -378 50 -392L62 -368Q0 -352 -62 -368Z", "#2a0810", 'opacity=".45"')
    # blouse: shoulder blades and folds, not a flat sheet
    o += sh("M-60 -520C-66 -486 -56 -458 -46 -436L-46 -400H46L46 -436C56 -458 66 -486 60 -520C30 -532 -30 -532 -60 -520Z", CLOTH) + P("M26 -526C40 -480 30 -450 24 -400H44L44 -436C54 -458 64 -486 58 -519C46 -524 36 -526 26 -526Z", CLOTH2)
    o += ln("M-44 -492C-36 -474 -34 -458 -38 -442M-18 -468C-14 -456 -14 -448 -18 -440M20 -488C26 -470 24 -456 18 -442", "#a79f8b", 3.4)
    # crossed braces, corset with lacing, golden belt, pouch
    o += "".join(ln(d, INK, 13) + ln(d, RED, 8) + ln(d, RED3, 2.4, 'transform="translate(-1.6 -1.2)"') for d in ("M44 -522Q18 -480 -34 -434", "M-44 -522Q-18 -480 34 -434"))
    o += sh("M-49 -444Q0 -430 49 -444L48 -396Q0 -384 -48 -396Z", RED) + P("M16 -437Q34 -438 47 -442L46 -397Q32 -392 16 -391Z", RED2) + ln("M-30 -438L-29 -394M30 -438L29 -394", RED2, 3) + ln("M-9 -434L9 -424M9 -434L-9 -424M-9 -422L9 -412M9 -422L-9 -412", "#f4e2b8", 2.6)
    o += sh("M-52 -410Q0 -396 52 -410L57 -380Q0 -364 -57 -380Z", GOLD) + P("M18 -401Q36 -404 50 -408L55 -381Q38 -375 18 -373Z", GOLD2, 'opacity=".7"') + ln("M-50 -404Q0 -390 50 -404", "#ffe9a0", 3) + "".join(P(f"M{x} {-394 + abs(x) * -.12:.0f}l6 7l-6 7l-6 -7Z", "#7a4a10") for x in (-42, -26, 26, 42))
    return o + sh("M-15 -412H16L18 -376Q2 -368 -16 -376Z", "#b8741f", 3) + sh("M-16 -412H17L15 -396Q2 -388 -13 -396Z", "#dc9a34", 2.6) + '<circle cx="1" cy="-394" r="3.600" fill="#ffe9a0"/>'


def _collar():
    leaf = "".join(sh(f"M{x} {y}q{-7 + k} 8 {k * .8:.0f} 17q9 -6 {8 - k * .8:.0f} -17Z", "#8fae45" if k < 1 else "#5f7d30", 2) for k, x, y in [(q, q * 11 - 4, -520 + abs(q) * 1.5) for q in range(-5, 6)])
    return leaf + sh("M-52 -520Q-26 -544 0 -544Q26 -544 52 -520Q26 -508 0 -508Q-26 -508 -52 -520Z", "#fbf7ea", 2.8)


def _arm(d):
    """an arm that hangs: gathered shoulder, sleeve to the elbow with a turned cuff, bare forearm, red band"""
    A, B, S = (CLOTH, CLOTH2, SKIN) if d < 0 else ("#dcd5c0", "#a79f8b", "#e0a987")
    o = sh("M74 -412C80 -384 90 -352 96 -324L115 -328C116 -356 110 -386 102 -414Z", S, 3) + P("M92 -412C102 -384 107 -354 106 -328L114 -329C115 -356 109 -386 101 -412Z", SKIN2)
    o += sh("M96 -324C90 -308 92 -294 97 -286C96 -272 104 -262 112 -266C122 -272 124 -300 115 -326Z", S, 3) + ln("M104 -290L105 -272M112 -296L113 -276", SKIN2, 2.4)
    o += sh("M92 -340L116 -346L119 -330L95 -323Z", RED, 2.8) + ln("M96 -335L115 -340", RED3, 3)
    o += sh("M46 -522C76 -532 96 -512 98 -484C102 -458 108 -434 108 -412C96 -400 78 -400 68 -408C66 -434 58 -456 52 -470Z", A) + P("M84 -518C94 -508 96 -496 97 -484C101 -458 106 -434 106 -413C100 -407 94 -405 88 -404C90 -440 88 -480 84 -518Z", B) + ln("M58 -514Q66 -500 64 -484M72 -520Q80 -504 78 -488M74 -446Q82 -440 92 -444M72 -430Q82 -424 98 -430", "#a79f8b", 3)
    o += sh("M65 -416Q86 -404 110 -420L112 -402Q88 -386 66 -398Z", "#fbf7ea" if d < 0 else "#e6dfca", 2.8)
    return o if d > 0 else f'<g transform="scale(-1 1)">{o}</g>'


def _head():
    """hair to the shoulder blades in tapering locks, with a flower and tassels on the left"""
    lock = lambda x0, y0, x1, y1, b, w, c, e="": P(f"M{x0} {y0}Q{(x0 + x1) / 2 + b - w / 2:g} {(y0 + y1) / 2:g} {x1} {y1}Q{(x0 + x1) / 2 + b + w / 2:g} {(y0 + y1) / 2:g} {x0} {y0}Z", c, e)
    o = sh("M2 -646C-28 -648 -44 -624 -44 -594C-44 -566 -50 -540 -54 -516C-58 -498 -58 -484 -52 -470C-48 -476 -44 -480 -40 -486C-40 -474 -36 -462 -28 -454C-24 -462 -22 -470 -20 -478C-14 -464 -6 -454 4 -448C6 -458 8 -468 9 -478C16 -466 26 -458 38 -456C37 -466 37 -474 37 -484C44 -476 52 -472 62 -474C57 -488 57 -500 55 -516C51 -540 47 -566 47 -594C46 -624 32 -646 2 -646Z", HAIR, 3.8)
    o += P("M14 -644C30 -610 26 -560 32 -520C34 -500 36 -480 37 -462C28 -464 18 -470 10 -480C9 -472 8 -466 5 -456C8 -500 22 -560 14 -644Z", HAIR2) + P("M34 -628C42 -600 40 -560 46 -530C50 -510 50 -494 56 -478C48 -478 42 -482 38 -488C34 -530 40 -580 34 -628Z", HAIR2)
    o += lock(-4, -636, -28, -462, -12, 9, HAIR2) + lock(-10, -632, -50, -480, -4, 8, HAIR2) + lock(2, -634, -2, -462, -3, 8, HAIR2) + lock(-18, -622, -42, -492, -10, 5, HAIR3) + lock(-2, -626, -16, -482, -12, 5, HAIR3) + lock(8, -620, 14, -486, 4, 4, "#7d6a84") + lock(24, -616, 44, -490, 6, 4, "#7d6a84")
    # the ring of light on the crown
    o += P("M-40 -590L-34 -604L-31 -588L-24 -608L-20 -586L-12 -611L-7 -585L1 -612L6 -586L13 -610L18 -588L25 -605L28 -590L34 -600L37 -588Q34 -606 24 -612Q0 -624 -24 -614Q-38 -606 -40 -590Z", HAIR3, 'opacity=".85"')
    o += ln("M40 -622Q46 -606 46 -590M-52 -474Q-62 -466 -64 -454M60 -476Q68 -470 72 -460", HAIR, 3)
    # ornament
    o += sh("M-44 -590Q-76 -584 -82 -562Q-60 -560 -42 -578Z", "#2f9a90", 2.6) + sh("M-42 -580Q-66 -562 -62 -540Q-46 -546 -36 -570Z", "#1f6f74", 2.6) + sh("M-46 -604Q-74 -616 -72 -640Q-50 -634 -38 -612Z", "#ef7a34", 2.6) + sh("M-40 -608Q-52 -634 -38 -654Q-24 -638 -30 -610Z", "#f7a640", 2.6)
    o += ln("M-46 -584Q-60 -556 -54 -528M-42 -584Q-46 -552 -42 -520", RED, 4) + sh("M-60 -530h12l3 26h-18Z", RED3, 2.4) + sh("M-48 -522h12l3 24h-18Z", RED, 2.4) + '<circle cx="-54" cy="-532" r="4.500" fill="#ffd05a"/><circle cx="-42" cy="-524" r="4.500" fill="#ffd05a"/>'
    return o + "".join(f'<circle cx="{-46 + 9 * math.cos(a):.1f}" cy="{-594 + 9 * math.sin(a):.1f}" r="7.500" fill="{RED3}" stroke="{INK}" stroke-width="2"/>' for a in (.3, 1.56, 2.8, 4.07, 5.3)) + '<circle cx="-46" cy="-594" r="5.500" fill="#ffd05a"/>'


def _ears(d):
    """an arm raised to cover the ear"""
    A = CLOTH if d < 0 else "#dcd5c0"
    o = sh("M108 -546L126 -566C128 -576 120 -584 112 -584L64 -606L56 -590L100 -564Z", SKIN, 3) + sh("M56 -500C76 -508 92 -526 100 -548L124 -560C134 -540 118 -504 84 -482C70 -474 56 -478 52 -488Z", A) + ln("M74 -492Q92 -504 104 -524", "#a79f8b", 3)
    o += sh("M80 -602L70 -583L82 -577L92 -596Z", RED, 2.6) + sh("M68 -606C54 -618 38 -616 32 -602C28 -588 34 -574 48 -572C58 -572 64 -580 66 -588Z", SKIN, 3) + ln("M36 -606L50 -601M32 -597L48 -593M33 -587L48 -585", SKIN2, 2.6)
    return o if d > 0 else f'<g transform="scale(-1 1)">{o}</g>'


# the arms that swing a sword: upper arm and forearm each hang down from their joint, so hunt.py can bend them
REACH_ = 84
def upper(far=False):
    A, B = ("#dcd5c0", "#a79f8b") if far else (CLOTH, CLOTH2)
    return sh("M-19 -10Q0 -24 19 -10L16 78Q0 90 -16 78Z", A) + P("M6 -17Q14 -14 17 -9L14 78Q10 82 4 83Z", B) + ln("M-10 0Q-6 12 -8 26M-8 58Q0 64 10 58", "#a79f8b", 3) + sh("M-18 70Q0 80 18 70L18 86Q0 96 -18 86Z", "#fbf7ea", 2.8)


def fore(): return sh(f"M-11 -6Q0 -14 11 -6L9 {REACH_}H-9Z", SKIN, 3) + P(f"M3 -8L10 -5L8 {REACH_ - 2}H3Z", SKIN2) + sh(f"M-12 {REACH_ - 26}H12V{REACH_ - 12}H-12Z", RED, 2.8) + ln(f"M-7 {REACH_ - 21}H7", RED3, 3)


def fist(y): return sh(f"M-17 {y - 13}Q0 {y - 19} 17 {y - 13}Q22 {y} 17 {y + 13}Q0 {y + 19} -17 {y + 13}Q-22 {y} -17 {y - 13}Z", SKIN, 3) + ln("".join(f"M-13 {y - 7 + k * 7}H9" for k in range(3)), SKIN2, 2.6)


PARTS = {"hzL": _low, "hzA": lambda: _arm(-1) + _arm(1), "hzH": lambda: _collar() + _head(), "hzE": lambda: _ears(-1) + _ears(1)}
def hunter_defs(): return "".join(f'<g id="{k}">{f()}</g>' for k, f in PARTS.items())


def hunter(x, y, s=1, blade=None, arm=None, brace=None, lib=False):
    """the hunter, origin between the feet, 645 tall. blade: svg worn in place of the golden sword; arm: wraps both arms as they hang;
    brace: two class names, for the arms as they hang and for arms raised to cover the ears; lib: use the parts kept by hunter_defs()"""
    part = lambda k: f'<use href="#{k}"/>' if lib else PARTS[k]()
    a = part("hzA"); a = a if arm is None else (f'<g class="{brace[0]}">' if brace else "") + arm(a) + ("</g>" if brace else "")
    o = part("hzL") + a + part("hzH") + (WORN + goldsword() + "</g>" if blade is None else blade) + (f'<g class="{brace[1]}">{part("hzE")}</g>' if brace else "")
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def backdrop(cover=False):
    return _backdrop(cover).replace("#0c3a10", "#3d5a70" if world.SEASON == "winter" else "#0c3a10")


def _backdrop(cover):
    """companions around the card; the cover shows everyone in full"""
    o = "<style>@keyframes dn{0%,49%{transform:rotate(-5deg)}50%,100%{transform:rotate(6deg)}}.dn{animation:dn .9s infinite}.dm{animation-delay:-.45s}@media(prefers-reduced-motion:reduce){.dn{animation:none}}</style>"
    at = (("Codex", 356, 330, 1.5), ("Muse", 940, 330, 1.6), ("Claude", 216, 560, 2.1), ("Agy", 1066, 566, 2.1)) if cover else (("Codex", 182, 226, 1.15), ("Muse", 1106, 236, 1.2), ("Claude", 112, 400, 1.6), ("Agy", 1162, 402, 1.6))
    for i, (n, x, y, s) in enumerate(at): o += f'<ellipse cx="{x}" cy="{y}" rx="{52 * s:.0f}" ry="{7 * s:.0f}" fill="#0c3a10" opacity=".4"/><g transform="translate({x} {y})"><g class="dn{" dm" if i % 2 else ""}"><g filter="url(#sh)">{ai(n, 0, 0, s, flip=-1 if x > 640 else 1)}</g></g></g>'
    if cover: o += world.campfire(868, 664, 1.1)
    return o + world.falling() + '<ellipse cx="640" cy="702" rx="230" ry="17" fill="#0c3a10" opacity=".55"/><g filter="url(#sh)">' + hunter(640, 704, .87 if cover else .9) + "</g>"
