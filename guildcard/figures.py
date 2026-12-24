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


def sleeve(d, pts, w, c, e=""):
    return P("M" + "L".join(f"{d * a:g} {b:g}" for a, b in pts), "none", f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{e}')


def hunter(x, y, s=1, rim="#b9c4e6", blade=None, arm=None, brace=None):
    """the hunter, origin between the feet, 640 tall. blade: svg worn in place of the golden sword; arm: wraps both arms as they hang;
    brace: two class names, for the arms as they hang and for arms raised to cover the ears"""
    SK, SD, RD, RK, RL, CL, CD, HR, HK, HL, GO = "#eebf9b", "#c98d6c", "#8e1f28", "#4d0f18", "#c23a3c", "#ece6d2", "#b9b39c", "#4a3a4a", "#2a202e", "#85708a", "#e2a52e"
    both = lambda f: f(-1) + f(1)
    pl = lambda d, pts, f, e="": poly([(round(d * a, 1), b) for a, b in pts], f, e)
    pa = lambda d, body: body if d > 0 else f'<g transform="scale(-1 1)">{body}</g>'
    # legs apart, long dark socks, red sandals
    leg = P("M8 -300H66C70 -250 70 -214 68 -178L36 -178C24 -214 12 -250 8 -300Z", SK) + P("M8 -300H30C30 -250 40 -214 46 -178L36 -178C24 -214 12 -250 8 -300Z", SD)
    leg += P("M34 -192L70 -192C84 -148 82 -104 76 -34L54 -34C52 -92 38 -138 34 -192Z", "#2c2630") + P("M58 -190L70 -192C84 -148 82 -104 76 -34L68 -34C74 -104 72 -148 58 -190Z", "#4d4452") + P("M34 -192L70 -192L71 -183L36 -183Z", "#57495a")
    leg += P("M54 -36H76L79 -18H52Z", SK) + P("M50 -20Q64 -28 80 -20L100 -5V2H48Z", RK) + P("M51 -18Q64 -25 79 -18L82 -10H51Z", RL) + P("M53 -31L77 -27", "none", f'stroke="{RD}" stroke-width="6"')
    o = both(lambda d: pa(d, leg))
    # skirt: lace, pleats, a scalloped hem with a row of diamonds
    n = 9; hem = lambda k, r=1: (round(-116 * r + 232 * r * k / n, 1), round(-262 + 20 * math.sin(math.pi * k / n), 1)); top = lambda k: round(-45 + 90 * k / n, 1)
    o += poly([(-106, -262), (106, -262)] + [(106 - k * 11.8, -238 + (0 if k % 2 else 9) + 14 * math.sin(math.pi * k / 18)) for k in range(19)], "#d9d4c6")
    for k in range(n):
        (a, b), (c, d) = hem(k), hem(k + 1); m = (a + c) / 2; h = (b + d) / 2
        o += P(f"M{top(k)} -396L{top(k + 1)} -396L{c} {d}Q{c - 3:g} {d + 14:g} {m:g} {h + 22:g}Q{a + 3:g} {b + 14:g} {a} {b}Z", (RD, "#7a1822")[k % 2]) + poly([(top(k), -396), (top(k) + 3, -396), (a + 9, b + 8), (a, b)], RK)
        o += poly([(m, h - 26), (m + 6, h - 14), (m, h - 2), (m - 6, h - 14)], "#f0a040") + P(f"M{a + 4:g} {b + 8:g}Q{m:g} {h + 26:g} {c - 4:g} {d + 8:g}", "none", f'stroke="{RL}" stroke-width="3"')
    # blouse, corset, crossed braces, golden belt with its pouch
    o += P("M-60 -512Q0 -530 60 -512L52 -458L43 -410H-43L-52 -458Z", CL) + P("M60 -512L52 -458L43 -410H20L30 -458L34 -518Z", CD) + poly([(-46, -436), (46, -436), (45, -394), (-45, -394)], RD) + poly([(20, -436), (46, -436), (45, -394), (20, -394)], RK)
    o += both(lambda d: sleeve(d, [(40, -514), (-26, -436)], 7, RD)) + poly([(-47, -412), (47, -412), (51, -384), (-51, -384)], GO) + "".join(R(q, -409, 4, 22, "#9a5f12") for q in (-38, -22, 20, 36)) + P("M-46 -409H46", "none", 'stroke="#ffe08a" stroke-width="3"') + R(-15, -414, 30, 36, "#a86a18", 'rx="4"') + R(-11, -410, 22, 14, "#d9952a", 'rx="3"')
    # arms: puffed sleeve to the elbow, bare forearm, red band
    limb = lambda d: sleeve(d, [(84, -404), (98, -322)], 19, SD if d > 0 else SK) + pl(d, [(88, -326), (108, -330), (114, -296), (106, -276), (94, -282)], SK) + sleeve(d, [(90, -336), (107, -340)], 10, RD) + P(f"M{d * 46} -514Q{d * 76} -518 {d * 80} -484L{d * 100} -404Q{d * 86} -392 {d * 70} -398L{d * 54} -462Z", CL if d < 0 else "#d8d2bc") + sleeve(d, [(74, -402), (97, -408)], 5, CD) + sleeve(d, [(66, -512), (79, -486), (98, -412)], 2.6, rim)
    arms = both(limb); o += arms if arm is None else (f'<g class="{brace[0]}">' if brace else "") + arm(arms) + ("</g>" if brace else "")
    # leaf-edged collar
    o += poly([(-50, -518), (-24, -540), (24, -540), (50, -518)] + [(50 - k * 10, -506 + (8 if k % 2 else -2)) for k in range(11)], "#7f9a3c") + poly([(-46, -520), (-22, -540), (22, -540), (46, -520), (0, -506)], "#f6f2e4")
    # long straight hair, a red flower with two leaves and a tassel on the left
    o += P("M0 -642C36 -644 48 -612 47 -580C47 -540 56 -500 54 -446L42 -452L34 -432L20 -444L6 -426L-10 -442L-24 -430L-36 -448L-52 -442C-55 -500 -47 -540 -47 -580C-48 -612 -36 -644 0 -642Z", HR)
    o += P("M47 -580C47 -540 56 -500 54 -446L42 -452L34 -432L22 -443C32 -500 30 -560 22 -630C42 -624 48 -604 47 -580Z", HK) + "".join(P(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') for d, c, w in (("M-14 -630C-28 -590 -22 -520 -30 -452", HK, 4), ("M4 -632C2 -580 8 -510 4 -444", HK, 4), ("M-30 -614C-38 -580 -32 -530 -42 -462", HL, 4), ("M-6 -626C-14 -580 -8 -540 -14 -474", HL, 3)))
    o += P("M-34 -606Q-6 -624 28 -608", "none", f'stroke="{HL}" stroke-width="7" opacity=".7" stroke-linecap="round"') + P("M20 -638C42 -632 48 -606 47 -580C47 -540 56 -500 54 -450", "none", f'stroke="{rim}" stroke-width="3"')
    o += poly([(-50, -580), (-72, -574), (-58, -560)], "#2f8f86") + poly([(-46, -602), (-70, -622), (-52, -584)], "#d8482f") + poly([(-44, -606), (-54, -634), (-34, -612)], "#f07a3a") + '<circle cx="-48" cy="-592" r="11" fill="#b81f2a"/><circle cx="-50" cy="-594" r="5" fill="#ffc04a"/>' + sleeve(1, [(-52, -578), (-56, -540)], 6, RD) + poly([(-61, -544), (-51, -544), (-50, -520), (-64, -520)], RL)
    o += (WORN + goldsword() + "</g>") if blade is None else blade
    if brace:
        up = lambda d: sleeve(d, [(46, -492), (112, -556)], 34, CD) + sleeve(d, [(46, -494), (110, -558)], 28, CL) + sleeve(d, [(112, -566), (62, -594)], 19, SK) + sleeve(d, [(84, -590), (77, -578)], 10, RD) + pl(d, [(66, -608), (44, -614), (28, -600), (30, -578), (48, -572), (64, -582)], SK) + "".join(sleeve(d, [(50, -606 + k * 9), (32, -602 + k * 9)], 2.4, SD) for k in range(4)) + sleeve(d, [(70, -486), (126, -552)], 2.6, rim)
        o += f'<g class="{brace[1]}">{both(up)}</g>'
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
