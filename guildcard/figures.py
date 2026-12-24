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
def greatsword():
    """the great sword, grip up at (0, -290), tip down at (0, 372)"""
    K, A, G = "#0c0e16", "#212839", "#d3a044"
    o = poly([(-26, -214), (26, -214), (38, -150), (30, 40), (40, 90), (28, 260), (-6, 372), (-30, 300), (-26, 120), (-38, 70), (-28, -100)], K) + poly([(4, -206), (22, -206), (32, -150), (24, 40), (34, 92), (22, 256), (-4, 352), (2, 200)], "#a9b8d6") + poly([(14, -206), (22, -206), (32, -150), (24, 40), (34, 92), (22, 256), (-4, 352), (18, 232)], "#e8eefb") + poly([(-20, -200), (0, -200), (-2, 200), (-10, 330), (-24, 290), (-20, 118), (-32, 68), (-22, -100)], A)
    return o + "".join(poly([(-14, -170 + k * 62), (-4, -156 + k * 62), (-14, -130 + k * 62), (-20, -148 + k * 62)], "#ff5a3c") for k in range(7)) + poly([(-62, -226), (-20, -240), (20, -240), (62, -226), (44, -206), (-44, -206)], G) + R(-9, -334, 18, 96, "#2a1a16") + "".join(P(f"M-9 {-326 + k * 18}l18 10", "none", f'stroke="{G}" stroke-width="4"') for k in range(5)) + poly([(-15, -334), (0, -364), (15, -334), (0, -322)], G)


def hunter(x, y, s=1, rim="#7d93c8", blade=None, arm=None, brace=None):
    """armoured hunter, origin between the feet, about 700 tall with the horns. blade: svg drawn in place of the sword; arm: wraps the right arm;
    brace: two class names, for the arms as they hang and for arms raised to cover the ears"""
    K, A, L, G, CR, CD = "#12141d", "#212839", "#36425e", "#d3a044", "#7a1a26", "#4a0d18"
    both = lambda f: f(1) + f(-1)
    pl = lambda d, pts, f, e="": poly([(d * a, b) for a, b in pts], f, e)
    ed = lambda d, pts, c=rim, w=3: P("M" + "L".join(f"{d * a:g} {b:g}" for a, b in pts), "none", f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"')
    # boots planted wide
    o = both(lambda d: pl(d, [(26, -190), (76, -196), (92, -96), (86, -34), (118, -8), (122, 0), (44, 0), (46, -60)], K) + pl(d, [(48, -178), (80, -184), (92, -104), (68, -84)], A) + pl(d, [(52, -80), (88, -92), (84, -40), (56, -30)], A) + ed(d, [(77, -190), (92, -96), (86, -34), (118, -8)]) + ed(d, [(50, -84), (90, -98)], G) + ed(d, [(54, -28), (88, -38)], G))
    # torn cape
    cape = [(-74, -520), (74, -520), (104, -400), (138, -230), (176, -84), (142, -120), (134, -52), (104, -108), (84, -30), (52, -98), (26, -36), (-4, -100), (-34, -30), (-62, -104), (-92, -44), (-112, -112), (-150, -60), (-150, -128), (-196, -96), (-144, -236), (-104, -400)]
    o += poly(cape, CR) + poly([(-20, -500), (20, -500), (30, -300), (26, -36), (-4, -100), (-34, -30), (-28, -300)], "#8f2230") + poly([(54, -500), (74, -520), (104, -400), (138, -230), (176, -84), (142, -120), (110, -260)], CD) + poly([(-54, -500), (-74, -520), (-104, -400), (-144, -236), (-196, -96), (-150, -128), (-108, -260)], CD) + poly([(-44, -480), (-34, -480), (-52, -250), (-62, -104), (-80, -74)], CD) + poly([(40, -480), (48, -480), (68, -250), (84, -30), (64, -78)], CD)
    o += ed(1, [(-104, -400), (-144, -236), (-196, -96)], "#d0505a", 3) + ed(1, [(104, -400), (138, -230), (176, -84)], "#d0505a", 3)
    # arms: gauntlets hang clear of the cape
    limb = lambda d: pl(d, [(96, -500), (134, -506), (152, -404), (136, -384), (108, -396)], K) + pl(d, [(108, -400), (150, -412), (182, -372), (166, -354), (170, -282), (150, -256), (122, -268)], A) + pl(d, [(150, -412), (182, -372), (156, -374)], L) + pl(d, [(124, -272), (152, -262), (154, -226), (138, -206), (122, -226)], K) + ed(d, [(134, -506), (152, -412), (182, -372), (166, -354), (170, -282), (150, -256)]) + ed(d, [(116, -338), (166, -346)], G) + ed(d, [(120, -300), (168, -306)], G)
    o += limb(1) + limb(-1) if arm is None else (f'<g class="{brace[0]}">' if brace else "") + limb(-1) + arm(limb(1)) + ("</g>" if brace else "")
    # shoulder plates, three layers of blades
    o += both(lambda d: "".join(pl(d, [(44, -556 + k * 26), (98 + k * 8, -578 + k * 30), (190 - k * 22, -616 + k * 52), (160 - k * 12, -540 + k * 34), (112, -494 + k * 20), (60, -508 + k * 20)], f) + ed(d, [(98 + k * 8, -578 + k * 30), (190 - k * 22, -616 + k * 52), (160 - k * 12, -540 + k * 34), (112, -494 + k * 20)], rim if k == 2 else "#55648c", 2.6) for k, f in ((2, K), (1, A), (0, L))) + ed(d, [(62, -540), (104, -556), (160, -580)], G))
    # great blade across the back, over its harness
    o += ed(1, [(-84, -500), (104, -286)], "#0c0e16", 13) + ed(1, [(-84, -500), (104, -286)], G, 2.4)
    o += f'<g transform="translate(-6 -372) rotate(38)">{greatsword()}</g>' if blade is None else blade
    # fur collar
    fur = lambda r, h, f, off: poly([p for k in range(19) for p in ((-r + k * r / 9, -528 - 16 * math.sin(k * math.pi / 18) + (h if k % 2 else 0) + off), )] + [(r * .8, -560), (0, -574), (-r * .8, -560)], f)
    o += fur(96, 30, "#6f6a70", 8) + fur(86, 24, "#b9b2b0", 0) + fur(66, 16, "#e3ddd6", -10)
    # helm, horns, mane
    o += both(lambda d: pl(d, [(24, -640), (58, -664), (84, -704), (92, -760), (112, -700), (100, -650), (66, -616), (36, -604)], "#c9bda4") + pl(d, [(84, -704), (92, -760), (112, -700), (100, -650), (66, -616), (88, -664)], "#8d7f68"))
    o += poly([(-38, -556), (38, -556), (48, -600), (40, -642), (14, -664), (-14, -664), (-40, -642), (-48, -600)], K) + both(lambda d: pl(d, [(6, -660), (14, -664), (40, -642), (48, -600), (38, -558), (18, -566), (24, -610)], A) + ed(d, [(14, -664), (40, -642), (48, -600), (38, -558)]))
    o += P("M-8 -668Q22 -704 70 -690Q36 -676 40 -640Q46 -580 96 -540Q60 -540 50 -556Q62 -500 118 -470Q40 -480 14 -548Q-6 -606 -8 -668Z", "#b3202c") + P("M0 -664Q22 -688 46 -686Q20 -668 22 -630Q26 -570 72 -520Q30 -536 14 -572Q-2 -620 0 -664Z", "#e2413f")
    if brace:
        up = lambda d: pl(d, [(104, -524), (146, -512), (208, -624), (200, -668), (160, -650)], K) + pl(d, [(118, -528), (142, -522), (194, -626), (176, -640)], A) + pl(d, [(210, -628), (206, -676), (128, -700), (76, -676), (78, -610), (122, -604)], A) + pl(d, [(206, -676), (128, -700), (76, -676), (120, -668), (192, -650)], L)
        up2 = lambda d: pl(d, [(92, -684), (56, -680), (30, -650), (32, -604), (60, -584), (94, -604)], K) + ed(d, [(56, -676), (34, -648), (36, -608), (60, -590)]) + "".join(ed(d, [(84, -668 + k * 20), (40, -652 + k * 16)], "#4a5a86", 3) for k in range(4)) + ed(d, [(104, -690), (100, -608)], G, 4) + ed(d, [(118, -694), (114, -606)], G) + ed(d, [(146, -512), (208, -624), (206, -676), (128, -700)])
        o += f'<g class="{brace[1]}">{both(up)}{both(up2)}</g>'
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
