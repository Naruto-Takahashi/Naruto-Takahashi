"""The hunt: four companions and the hunter bring down a giant bug. Times are seconds after the scene starts."""
from figures import *

LOOP = 36  # the whole movie
LENGTH = 10.2
BEATS = (("Claude", 2.3, "Claudeの 設計斬り！"), ("Codex", 3.6, "Codexの レビュー砲！"), ("Agy", 4.9, "Agyの 反重力！"), ("Muse", 6.2, "Museの 段取り波！"))
FINISH = 7.5


def bug():
    """giant stag beetle facing left, origin under its middle, about 700 x 450"""
    K, A, L, G, M = "#130f1c", "#2a2140", "#46356a", "#8fd14a", "#ff3fa4"
    ed = lambda pts, c=G, w=3.4: P("M" + "L".join(f"{a} {b}" for a, b in pts), "none", f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"')
    leg = lambda x, d, f, h=0: poly([(x, -170), (x + 44 * d, -236 + h), (x + 104 * d, -226 + h), (x + 128 * d, -196 + h), (x + 150 * d, -40), (x + 188 * d, 0), (x + 136 * d, -6), (x + 116 * d, -44), (x + 92 * d, -178 + h), (x + 54 * d, -190 + h), (x + 26 * d, -140)], f) + ed([(x + 44 * d, -236 + h), (x + 104 * d, -226 + h), (x + 128 * d, -196 + h), (x + 150 * d, -40), (x + 188 * d, 0)], "#6f9e46", 2.6)
    o = leg(-60, -1, "#0c0913", -20) + leg(70, 1, "#0c0913", -30) + leg(170, 1, "#0c0913", 6)
    # wings, half open
    o += '<g opacity=".6">' + poly([(20, -330), (120, -470), (300, -520), (400, -440), (330, -340), (180, -290)], "#7fd6c8") + ed([(20, -330), (300, -520)], "#d8fff4", 2.4) + ed([(60, -330), (400, -440)], "#d8fff4", 2.4) + ed([(180, -430), (230, -330)], "#d8fff4", 2) + "</g>"
    # shell in plates
    o += poly([(-70, -310), (10, -384), (130, -412), (244, -372), (318, -276), (330, -190), (268, -128), (70, -118), (-50, -160)], K)
    o += poly([(-40, -300), (20, -362), (124, -388), (108, -262), (-44, -226)], L) + poly([(140, -388), (232, -354), (270, -304), (126, -258)], A) + poly([(280, -290), (304, -258), (314, -196), (258, -146), (124, -238)], A) + poly([(-44, -212), (106, -246), (236, -144), (70, -134), (-40, -172)], "#1f1830")
    o += ed([(-70, -310), (10, -384), (130, -412), (244, -372), (318, -276), (330, -190)]) + ed([(124, -388), (108, -254), (250, -146)], "#6f9e46") + ed([(-44, -222), (108, -254), (274, -304)], "#6f9e46")
    for pts in ([(-10, -290), (20, -290), (34, -310), (70, -310)], [(0, -262), (50, -268), (64, -286), (88, -288)], [(156, -300), (182, -318), (216, -318)], [(170, -240), (208, -226), (250, -236)]):
        o += ed(pts, M, 4) + f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="6" fill="{M}"/>'
    o += "".join(poly([(x, y), (x + 12, y - 44), (x + 30, y + 4)], L) + ed([(x, y), (x + 12, y - 44), (x + 30, y + 4)], G, 2.4) for x, y in ((40, -386), (108, -406), (178, -396), (240, -366)))
    # neck and head
    o += poly([(-174, -300), (-110, -352), (-44, -326), (-30, -186), (-104, -150), (-172, -194)], A) + ed([(-174, -300), (-110, -352), (-44, -326)]) + leg(-120, -1, K, 10)
    o += poly([(-276, -286), (-214, -324), (-154, -300), (-146, -204), (-210, -176), (-270, -206)], K) + poly([(-262, -280), (-214, -310), (-170, -292), (-176, -250), (-240, -240)], L)
    o += poly([(-262, -268), (-206, -262), (-222, -238), (-256, -244)], "#ff2a2a") + poly([(-250, -262), (-226, -259), (-236, -248)], "#ffe66a")
    # stag horns and jaws
    o += poly([(-250, -296), (-300, -372), (-296, -452), (-360, -520), (-346, -440), (-398, -444), (-340, -392), (-326, -330), (-274, -268)], K) + ed([(-250, -296), (-300, -372), (-296, -452), (-360, -520), (-346, -440), (-398, -444), (-340, -392), (-326, -330), (-274, -268)])
    o += poly([(-262, -214), (-330, -232), (-402, -296), (-394, -226), (-420, -196), (-352, -180), (-262, -184)], K) + ed([(-262, -214), (-330, -232), (-402, -296), (-394, -226), (-420, -196), (-352, -180), (-262, -184)])
    return o + "".join(poly([(-270 + k * 24, -192), (-262 + k * 24, -168), (-252 + k * 24, -190)], "#efe6cc") for k in range(4))


def arena():
    """canyon floor at dusk, cut from paper"""
    n = world.NIGHT
    s = ("#0b1030", "#1c2558", "#39407c") if n else ("#5b3a6e", "#d0705a", "#f4b66a")
    o = f'<linearGradient id="dusk" x2="0" y2="1"><stop offset="0" stop-color="{s[0]}"/><stop offset=".36" stop-color="{s[1]}"/><stop offset=".62" stop-color="{s[2]}"/></linearGradient>' + R(0, 0, 1280, 720, "url(#dusk)")
    o += f'<circle cx="430" cy="232" r="70" fill="{"#fff0b4" if n else "#ffe0a0"}"/><circle cx="430" cy="232" r="112" fill="{"#fff0b4" if n else "#ffe0a0"}" opacity=".18"/>'
    c = ("#2a2f60", "#20244c", "#171a3a", "#2c2f58", "#3a3d6c") if n else ("#a8605c", "#8a4650", "#64323f", "#b98a5a", "#cfa26c")
    o += P("M0 360V190H60L84 150H190L214 230H290L320 300H470L500 344H700L740 280H820L850 180H980L1000 130H1120L1150 210H1280V420H0Z", c[0]) + P("M0 430V270H40L70 230H130L160 330H230L262 390H620L660 410H900L930 330H1010L1040 250H1160L1190 200H1280V470H0Z", c[1])
    o += "".join(R(x, y, w, 6, c[2], 'opacity=".45"') for x, y, w in ((80, 180, 100), (90, 206, 80), (860, 214, 110), (1010, 166, 100), (76, 262, 50), (1050, 286, 100), (1200, 240, 80)))
    o += P("M0 440Q320 408 640 430T1280 424V720H0Z", c[3]) + P("M0 520Q360 486 760 520T1280 506V720H0Z", c[4]) + "".join(P(f"M{x} {y}q40 -14 90 0", "none", f'stroke="{c[1]}" stroke-width="4" opacity=".45"') for x, y in ((60, 480), (300, 560), (520, 500), (760, 600), (1020, 480), (1130, 640), (420, 660), (120, 610)))
    for x, y, k in ((40, 700, 1.5), (1210, 712, 1.3), (640, 470, .5), (1190, 480, .6)): o += poly([(x - 60 * k, y), (x - 40 * k, y - 50 * k), (x + 4 * k, y - 72 * k), (x + 48 * k, y - 34 * k), (x + 66 * k, y)], c[2]) + poly([(x - 40 * k, y - 50 * k), (x + 4 * k, y - 72 * k), (x + 6 * k, y - 30 * k)], c[1])
    return o


def hud(name):
    """clock, health, stamina, sharpness, item slot"""
    o = '<circle cx="64" cy="58" r="46" fill="#0c0a18"/><circle cx="64" cy="58" r="40" fill="#2f2aa8" stroke="#d8483c" stroke-width="4" stroke-dasharray="6 6"/><circle cx="64" cy="58" r="31" fill="#1c1970"/>' + P("M64 58V28M64 58L42 48", "none", 'stroke="#fff" stroke-width="5" stroke-linecap="round"') + '<circle cx="64" cy="58" r="5" fill="#ffd84a"/>'
    o += "".join(curl(x, y, "#4a63d8", a, b, 3) for x, y, a, b in ((10, 8, 1, 1), (10, 110, 1, -1)))
    o += R(112, 16, 600, 26, "#0a0812", 'opacity=".9"') + R(116, 20, 588, 8, "#7a1c1c") + '<rect x="116" y="20" width="588" height="8" fill="#58d04a" class="hp"/>' + R(116, 32, 588, 6, "#f0dc3a") + "".join(R(150 + k * 50, 10, 14, 5, "#0a0812") for k in range(11)) + poly([(706, 10), (738, 29), (706, 48), (714, 29)], "#4a63d8", 'stroke="#0a0812" stroke-width="3"')
    o += poly([(116, 54), (206, 54), (190, 74), (128, 74)], "#8a4ae0", 'stroke="#0a0812" stroke-width="3"') + "".join(poly([(214 + k * 20, 58), (228 + k * 20, 58), (234 + k * 20, 66), (228 + k * 20, 74), (214 + k * 20, 74)], "#3f7fff", 'stroke="#0a0812" stroke-width="2"') for k in range(5))
    o += tag(20, 118, 190, 34, T(name, 118, 143, 24, "#fff", "m", 680, .6, maxw=150))
    o += R(1062, 566, 104, 88, "#14323a", 'rx="6" stroke="#e8b93a" stroke-width="4" stroke-dasharray="30 12"') + R(1086, 594, 44, 42, "#f6efe2", 'rx="7"') + P("M1130 602h8a9 9 0 0 1 0 22h-8", "none", 'stroke="#f6efe2" stroke-width="6"') + '<ellipse cx="1108" cy="596" rx="20" ry="5" fill="#5a3018"/>' + "".join(P(f"M{q} 586q-6 -7 0 -13", "none", 'stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"') for q in (1100, 1112))
    return o + tag(1000, 662, 236, 36, T("コーヒー", 1118, 688, 24, "#fff", "m", 740)) + '<circle cx="1164" cy="650" r="17" fill="#140a0c"/>' + T("5", 1164, 659, 25, "#ff4a40", "m", 800)


def burst(x, y, r, c):
    pts = [(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 9), y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 9)) for k in range(18)]
    q = lambda f: [(round(x + (a - x) * f, 1), round(y + (b - y) * f, 1)) for a, b in pts]
    return poly(q(1), c) + poly(q(.6), "#fff")


def scene_hunt(D, kf, t0):
    """returns (css, svg); kf builds keyframes on the movie's clock"""
    t = lambda s: t0 + s
    css, o = "", ""
    # the bug: roar, five hits, collapse
    hits = [b[1] + .45 for b in BEATS]
    st = [(0, "transform:translateX(420px)"), (t(.2), "transform:translateX(420px)"), (t(.75), "transform:none"), (t(.95), "transform:rotate(4deg)")] + [(t(1.05 + k * .08), f"transform:rotate(4deg) translate({6 if k % 2 else -6}px,0)") for k in range(9)] + [(t(1.95), "transform:none")]
    for i, h in enumerate(hits):
        up = -120 if i == 2 else 0
        st += [(t(h - .04), "transform:none"), (t(h + .06), f"transform:translate(34px,{up}px) rotate(5deg)"), (t(h + .2), f"transform:translate(-10px,{up}px)"), (t(h + (.55 if up else .34)), "transform:none")]
    st += [(t(FINISH + .3), "transform:none;opacity:1"), (t(FINISH + .45), "transform:translate(46px,0) rotate(8deg);opacity:1"), (t(FINISH + 1.1), "transform:translate(70px,60px) rotate(24deg);opacity:1"), (t(FINISH + 1.7), "transform:translate(80px,90px) rotate(28deg);opacity:0")]
    css += kf("hBug", st) + ".hBug{transform-box:view-box;transform-origin:890px 600px}"
    css += kf("hHp", [(0, "transform:none"), (t(1.1), "transform:none"), (t(1.3), "transform:scaleX(.62)"), (t(LENGTH), "transform:scaleX(.62)")]) + ".hp{animation:hHp " + str(LOOP) + "s linear infinite;transform-box:fill-box;transform-origin:0 0}"
    o += arena() + f'<ellipse cx="900" cy="604" rx="330" ry="26" fill="#120a18" opacity=".45"/><g class="hBug"><g transform="translate(890 604)">{bug()}</g></g>'
    # companions leap, strike and return; each has its own move
    home = {"Claude": (110, 560), "Codex": (232, 520), "Agy": (560, 640), "Muse": (690, 690)}
    leap = {"Claude": (470, -250), "Codex": (40, -30), "Agy": (60, -90), "Muse": (20, -40)}
    spot = {"Claude": (690, 330), "Codex": (700, 300), "Agy": (900, 250), "Muse": (860, 420)}
    col = {"Claude": "#ff9a5c", "Codex": "#8f8bff", "Agy": "#ffd24a", "Muse": "#3fb2ff"}
    fx = ""
    for i, (n, at, say) in enumerate(BEATS):
        (x, y), (dx, dy), (sx, sy) = home[n], leap[n], spot[n]
        spin = " rotate(-360deg)" if n == "Claude" else ""
        css += kf(f"hA{i}", [(0, "transform:none"), (t(at), "transform:none"), (t(at + .12), "transform:translateY(8px) scaleY(.86)"), (t(at + .42), f"transform:translate({dx}px,{dy}px){spin}"), (t(at + .6), f"transform:translate({dx}px,{dy}px){spin}"), (t(at + .95), f"transform:none")]) + f".hA{i}{{transform-box:fill-box;transform-origin:50% 100%}}"
        o += f'<ellipse cx="{x}" cy="{y}" rx="62" ry="9" fill="#120a18" opacity=".4"/><g class="hA{i}">{ai(n, x, y, 1.25)}</g>'
        ex, ey = x + dx + 50, y + dy - 60
        beam = {"Claude": "".join(P(f"M{620 + k * 34} {250 + k * 6}Q{720 + k * 22} {330 + k * 8} {700 + k * 26} {440 + k * 4}", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') for k, c, w in ((0, "#ff9a5c", 16), (1, "#fff", 9), (2, "#d97757", 13))),
                "Codex": poly([(ex, ey - 9), (sx + 40, sy - 34), (sx + 40, sy + 34), (ex, ey + 9)], "#7f8cff", 'opacity=".85"') + poly([(ex, ey - 4), (sx + 40, sy - 14), (sx + 40, sy + 14), (ex, ey + 4)], "#fff") + "".join(T(c, 400 + k * 92, 330 - k * 34, 40, "#fff", "m", 900) for k, c in enumerate((">_", "OK", ">_"))),
                "Agy": "".join(P(f"M{690 - k * 0} 620Q{900} {-40 + k * 60} 1110 620", "none", f'stroke="{c}" stroke-width="22" opacity=".85"') for k, c in enumerate(("#ff4b3e", "#f6b91a", "#22b860", "#3186ff"))) + "".join(P(f"M{780 + k * 60} {600 - k % 2 * 40}v-70m-14 16l14 -16l14 16", "none", 'stroke="#fff" stroke-width="7" stroke-linecap="round"') for k in range(5)),
                "Muse": P(f"M{ex} {ey}L770 520L760 400L850 470L850 330L930 420L950 290L1010 380", "none", 'stroke="#0a55f0" stroke-width="26" stroke-linejoin="round" stroke-linecap="round"') + P(f"M{ex} {ey}L770 520L760 400L850 470L850 330L930 420L950 290L1010 380", "none", 'stroke="#c8ecff" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"')}[n]
        css += kf(f"hF{i}", [(0, "opacity:0"), (t(at + .38), "opacity:0"), (t(at + .42), "opacity:1"), (t(at + .72), "opacity:1"), (t(at + .86), "opacity:0")]) + f".hF{i}{{opacity:0}}"
        css += kf(f"hS{i}", [(0, "opacity:0"), (t(at - .02), "opacity:0"), (t(at + .06), "opacity:1"), (t(at + 1.12), "opacity:1"), (t(at + 1.2), "opacity:0")]) + f".hS{i}{{opacity:0}}"
        fx += f'<g class="hF{i}">{beam}{burst(sx, sy, 92, col[n])}</g><g class="hS{i}">{line_of(say, n)}</g>'
    # the hunter, seen from behind, ends it with one cut
    css += kf("hH", [(0, "transform:none"), (t(FINISH - .1), "transform:none"), (t(FINISH + .1), "transform:translateY(16px)"), (t(FINISH + .3), "transform:translate(210px,-110px) rotate(9deg)"), (t(FINISH + .75), "transform:translate(210px,-110px) rotate(9deg)"), (t(FINISH + 1.2), "transform:none")]) + ".hH{transform-box:fill-box;transform-origin:50% 100%}"
    o += f'<ellipse cx="400" cy="706" rx="150" ry="14" fill="#120a18" opacity=".5"/><g class="hH"><g class="hX">{hunter(400, 712, .56, "#c0a0e8")}</g><g class="hY">{hunter(400, 712, .56, "#c0a0e8", True)}</g></g>' + fx
    for c, on in (("hX", 0), ("hY", 1)):
        a, b = ("visible", "hidden") if on else ("hidden", "visible")
        css += kf(c, [(0, f"visibility:{b}"), (t(FINISH - .1), f"visibility:{b}"), (t(FINISH - .09), f"visibility:{a}"), (t(FINISH + 1.6), f"visibility:{a}"), (t(FINISH + 1.61), f"visibility:{b}")])
    css += ".hY{visibility:hidden}"
    cut = poly([(470, 640), (820, 330), (1190, 90), (860, 372)], "#fff") + poly([(500, 660), (840, 366), (1200, 96), (880, 420)], "#ff4a5c", 'opacity=".8"')
    css += kf("hC", [(0, "opacity:0;transform:scale(.2)"), (t(FINISH + .22), "opacity:0;transform:scale(.2)"), (t(FINISH + .34), "opacity:1;transform:none"), (t(FINISH + .7), "opacity:1;transform:none"), (t(FINISH + .95), "opacity:0;transform:none")]) + ".hC{opacity:0;transform-box:fill-box;transform-origin:0 100%}"
    css += kf("hW", [(0, "opacity:0"), (t(FINISH + .28), "opacity:0"), (t(FINISH + .33), "opacity:.55"), (t(FINISH + .6), "opacity:0")]) + ".hW{opacity:0}"
    css += kf("hE", [(0, "opacity:0"), (t(FINISH + 1), "opacity:0"), (t(FINISH + 1.15), "opacity:1"), (t(LENGTH), "opacity:1"), (t(LENGTH + .1), "opacity:0")]) + ".hE{opacity:0}"
    css += kf("hN", [(0, "opacity:0;transform:translateX(-60px)"), (t(.5), "opacity:0;transform:translateX(-60px)"), (t(.75), "opacity:1;transform:none"), (t(1.95), "opacity:1;transform:none"), (t(2.15), "opacity:0;transform:none")]) + ".hN{opacity:0}"
    o += R(0, 0, 1280, 720, "#fff", 'class="hW"') + f'<g class="hC">{cut}</g>' + hud(D["name"])
    name = D["opening"]["monster"]
    o += '<g class="hN">' + band(330, 176, 620, 84, "#7a0f14", 4, 9, 9) + R(350, 186, 580, 2.4, "#f2c23c") + R(350, 247, 580, 2.4, "#f2c23c") + T(name, 640, 234, 44, "#fff6e0", "m", 900, 3, maxw=540) + "</g>"
    return css, o + f'<g class="hE">{line_of("目的を達成しました！", None)}</g>'


def line_of(s, n):
    """battle caption"""
    w = 440
    return R(640 - w / 2, 82, w, 50, "#0a0812", 'opacity=".86" rx="4"') + R(640 - w / 2 + 8, 126, w - 16, 2, "#e8b93a") + (ai(n, 640 - w / 2 + 40, 122, .42) if n else "") + T(s, 640 + (22 if n else 0), 117, 27, "#fff", "m", 800, 1, maxw=w - 110)
