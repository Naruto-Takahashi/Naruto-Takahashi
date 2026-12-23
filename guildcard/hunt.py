"""The hunt: four companions and the hunter bring down a giant bug. Times are seconds after the scene starts."""
from figures import *

LOOP = 43  # the whole movie
LENGTH = 10.2
BEATS = (("Claude", 2.3, "Claudeの 設計斬り！"), ("Codex", 3.6, "Codexの レビュー砲！"), ("Agy", 4.9, "Agyの 反重力！"), ("Muse", 6.2, "Museの 段取り波！"))
FINISH = 7.5


def bug():
    """golden mantis facing left, after the last boss of XX; origin on the ground under its middle"""
    K, D, S, G, L, O, V, E = "#1a1408", "#5d4710", "#a57a16", "#dba91f", "#ffe06a", "#3f421c", "#80509a", "#ff2fd0"
    ln = lambda d, c=K, w=6: P(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
    sh = lambda d, f: P(d, f, f'stroke="{K}" stroke-width="7" stroke-linejoin="round"')
    petal = lambda d, f, veins: sh(d, f) + ln(veins, V, 11) + ln(veins, L, 3.4)
    # silk, holding the beast up
    o = ln("M1180 385L1620 196M410 575L-260 420M1000 424L1500 -120M590 525L645 510", "#fffdf2", 5)
    # far legs
    o += sh("M690 540L760 560L745 650L790 735L765 745L715 660Z", D) + sh("M775 555L850 640L930 548L950 590L862 668L828 655L750 590Z", S) + petal("M868 646L944 580L960 740L916 752L872 738Z", S, "M940 600L890 735M948 650L920 742")
    o += sh("M560 545C600 560 640 610 640 690L590 720L548 680Z", S) + sh("M470 740L520 690L540 720L505 785L460 790Z", O)
    # abdomen and its hooks
    o += sh("M1035 270L1185 345L1170 460L1105 440Z", O) + sh("M1235 205C1190 155 1130 148 1078 175L1092 238C1112 205 1150 205 1185 222Z", O)
    o += sh("M930 430C1010 425 1110 470 1172 486C1250 450 1280 380 1262 300L1362 226C1430 340 1384 490 1290 592C1230 640 1120 634 1050 612C990 580 940 520 930 430Z", S)
    o += P("M1172 490C1250 455 1290 380 1275 305L1350 250C1400 350 1340 480 1250 550C1160 580 1060 560 1000 510Z", G) + ln("M1060 470C1050 520 1070 580 1110 620M1140 490C1140 530 1170 590 1210 620M1210 462C1230 500 1270 540 1310 560M1262 400C1300 420 1350 440 1386 440M1275 330C1320 330 1370 330 1396 326", D, 6)
    o += sh("M1372 310C1376 205 1262 168 1160 204L1152 274C1190 240 1240 246 1262 304C1286 350 1290 392 1262 440C1320 420 1366 370 1372 310Z", O) + ln("M1180 214C1260 196 1330 230 1348 300", "#7d8238", 7)
    o += sh("M1185 328C1256 306 1312 384 1250 474L1168 486C1206 440 1212 392 1185 328Z", "#565a26")
    # trunk with lit plates
    o += sh("M640 430C700 486 760 474 820 428C880 404 950 410 1010 432L1110 456L1150 512L1070 590C980 520 860 530 760 562C690 562 620 540 596 480Z", G)
    o += P("M700 474C760 480 800 450 830 436C890 416 960 422 1090 460L1110 486C1000 460 880 470 800 500C750 512 710 500 700 474Z", L) + ln("M820 432L842 484M880 416L900 470M950 416L962 466M1020 436L1022 474", S, 5) + ln("M700 520C800 520 900 500 1060 540", D, 5)
    o += "".join(sh(f"M{x} {y}L{x + 6} {y - 44}L{x + 34} {y + 2}Z", O) for x, y in ((706, 454), (1040, 440), (1085, 452)))
    # neck
    o += sh("M538 112C612 180 664 246 658 332C652 400 680 440 724 446L704 524C640 528 566 516 542 482C520 430 494 404 500 380L566 200Z", G) + P("M552 140C610 200 650 260 642 334C634 404 660 440 690 462L690 505C640 480 604 420 606 340C606 260 590 200 552 140Z", S) + ln("M560 350L604 336M558 396L608 390M566 440L622 442M590 490L650 484", D, 6) + ln("M556 160C596 230 604 290 598 340", L, 6)
    # head: long crest, narrow face, violet eyes
    o += sh("M285 25C330 100 420 140 500 165C552 185 590 226 588 292C578 350 530 402 492 412L450 458L430 404L438 292C430 254 404 232 386 206L424 216C370 150 300 92 285 25Z", G)
    o += P("M285 25C330 100 420 140 500 165C540 180 566 204 576 236C500 214 400 190 340 120Z", L) + P("M424 218C470 240 520 250 572 246C580 330 530 396 492 408L452 450L438 404L444 296Z", S) + ln("M470 250L462 300M508 262L512 296M540 262L548 330M330 92C390 150 450 176 520 196", V, 8)
    o += P("M510 284C516 340 486 402 456 408C438 382 470 308 510 284Z", E, f'stroke="{K}" stroke-width="6"') + P("M498 312C496 346 480 376 464 386C462 362 478 330 498 312Z", "#ffb0f4") + P("M440 322L424 352L430 396L438 380Z", E)
    # near walking legs, petals veined in violet
    o += sh("M1052 776L1114 792L1190 832L1276 862L1296 900L1180 888L1088 832Z", O)
    o += petal("M902 412C926 378 972 386 978 430C1044 500 1074 560 1090 640L1116 794L1058 802C1036 758 960 742 940 662C928 580 944 480 934 440Z", G, "M960 470C1000 540 1030 620 1040 740M950 540C970 610 1000 670 1020 730M1000 500C1050 580 1070 660 1084 770") + ln("M930 410C950 396 962 410 966 440", L, 9)
    o += sh("M530 728L580 746L548 806L494 894L450 908L442 868L476 818Z", O) + ln("M470 850L520 770", "#7d8238", 6)
    o += petal("M760 430L738 528L704 640C694 744 640 784 572 764L532 742C556 620 640 560 700 496Z", G, "M700 540C650 600 610 660 584 750M720 560C690 640 670 700 630 760M672 540C610 600 570 670 556 738") + P("M760 430L700 496C680 520 660 534 640 552L694 536L738 500Z", L)
    # folded sickle arm, big as a shield
    o += '<g class="mA">' + sh("M468 600L560 474L614 512L548 650Z", S) + sh("M120 640L14 590L44 650L-4 668L70 690L60 716L160 724Z", O) + sh("M200 730L250 790L320 830L310 770L370 826L388 770L340 736Z", O)
    o += sh("M106 594C128 540 200 512 276 518L292 526C344 518 392 540 424 572C474 592 524 602 552 600C546 684 482 744 402 754C300 768 200 752 158 720C120 690 98 642 106 594Z", G)
    o += P("M124 606C180 566 300 560 380 590C430 610 500 622 540 616C520 580 440 590 416 574C380 540 330 530 290 540C210 520 130 550 124 606Z", L) + P("M150 700C240 740 400 730 520 660C480 720 440 742 400 746C300 760 200 744 150 700Z", S)
    o += ln("M140 640C230 590 330 590 420 620M160 676C250 630 350 630 450 652M290 536C250 560 190 580 150 612", D, 6) + ln("M222 616L230 700M290 604L300 716M356 606L370 716M420 622L432 694", V, 7) + "</g>"
    return f'<g transform="scale(.6) translate(-750 -890)">{o}</g>'


def arena():
    """ruined fortress in the desert at dusk, cut from paper"""
    n = world.NIGHT
    s = ("#0b1030", "#1c2558", "#39407c") if n else ("#6a4a80", "#dc8468", "#ffcf86")
    o = f'<linearGradient id="dusk" x2="0" y2="1"><stop offset="0" stop-color="{s[0]}"/><stop offset=".36" stop-color="{s[1]}"/><stop offset=".62" stop-color="{s[2]}"/></linearGradient>' + R(0, 0, 1280, 720, "url(#dusk)")
    m = "#fff0b4" if n else "#ffe9b4"
    o += f'<circle cx="430" cy="262" r="66" fill="{m}"/><circle cx="430" cy="262" r="106" fill="{m}" opacity=".18"/>'
    far, wall, lit, dk, sand, sand2 = ("#2a2f60", "#2b2c55", "#3b3d6c", "#191b3c", "#35365f", "#42446f") if n else ("#b0707a", "#a57c78", "#c49c8c", "#6e4a56", "#c39a76", "#d8b48c")
    o += P("M0 470V250H70V220H110V250H150V300H260V340H330V360H520V330H600V350H700V470Z", far)
    # two broken walls
    tops = ("M0 490V196H36V168H92V190H128V232H176V262H214V318H262V366H318V410H372V490Z", "M640 490V404H688V340H730V282H764V226H806V176H870V150H930V128H1010V96H1100V120H1160V84H1280V490Z")
    o += "".join(P(d, wall) for d in tops)
    spots = [(8 + (r % 2) * 22 + k * 52, 180 + r * 26) for r in range(11) for k in range(7)] + [(660 + (r % 2) * 24 + k * 54, 112 + r * 26) for r in range(14) for k in range(12)]
    top = lambda x: next((y for a, y in ((36, 196), (92, 168), (128, 190), (176, 232), (214, 262), (262, 318), (318, 366), (372, 410)) if x + 44 < a), 999) if x < 400 else max([y for a, b, y in ((640, 688, 404), (688, 730, 340), (730, 764, 282), (764, 806, 226), (806, 870, 176), (870, 930, 150), (930, 1010, 128), (1010, 1100, 96), (1100, 1160, 120), (1160, 1280, 84)) if a < x + 44 and b > x] or [999])
    for i, (x, y) in enumerate(spots):
        if y < top(x) + 6 or y > 452 or i * 7 % 5 < 2: continue
        o += R(x, y, 44, 19, lit if i * 11 % 7 < 4 else dk, f'opacity="{.55 if i * 11 % 7 < 4 else .28}"')
    # frieze, arch and an old cannon mouth
    for x, w in ((0, 330), (700, 580)): o += R(x, 372, w, 40, lit) + R(x, 372, w, 5, dk, 'opacity=".5"') + R(x, 408, w, 5, dk, 'opacity=".5"') + "".join(poly([(q, 392), (q + 12, 380), (q + 24, 392), (q + 12, 404)], dk, 'opacity=".55"') for q in range(x + 10, x + w - 20, 34))
    o += P("M1150 490V440a34 40 0 0 1 68 0V490Z", dk) + f'<ellipse cx="300" cy="446" rx="26" ry="32" fill="#8a4a30"/><ellipse cx="292" cy="446" rx="17" ry="23" fill="#2a1512"/>' + R(300, 415, 40, 62, "#8a4a30") + R(330, 411, 12, 70, "#b06a40")
    o += P("M0 478Q320 446 640 468T1280 462V720H0Z", sand) + P("M0 548Q360 510 760 546T1280 532V720H0Z", sand2)
    o += "".join(P(f"M{x} {y}q{w // 3} -12 {w // 2} 0t{w // 2} 0", "none", f'stroke="{dk}" stroke-width="4" opacity=".28" stroke-linecap="round"') for x, y, w in ((40, 516, 150), (280, 590, 190), (500, 510, 120), (700, 640, 180), (1010, 500, 160), (1080, 610, 170), (420, 676, 150), (60, 630, 180), (860, 690, 200)))
    for x, y, k in ((40, 712, 1.3), (1226, 716, 1.1), (610, 486, .5), (1206, 506, .6)): o += poly([(x - 60 * k, y), (x - 52 * k, y - 46 * k), (x + 10 * k, y - 62 * k), (x + 60 * k, y - 40 * k), (x + 66 * k, y)], wall) + poly([(x - 52 * k, y - 46 * k), (x + 10 * k, y - 62 * k), (x + 60 * k, y - 40 * k), (x, y - 28 * k)], lit)
    return o


def hud(name):
    """clock, health, stamina, sharpness, item slot; drawn on the game's own 1280 x 720 grid, then enlarged"""
    B, K = "#5560e6", "#060408"
    ln = lambda d, c, w: P(d, "none", f'stroke="{c}" stroke-width="{w}"')
    ring = lambda a, r: (round(63 + r * math.sin(math.radians(a)), 1), round(54 - r * math.cos(math.radians(a)), 1))
    # clock
    o = P("M10 17H98V24H101V92H92L86 95H20L10 103V80L14 74V68H10V46L14 42V40H10Z", K) + ln("M18 20L24 26H36V21H28", B, 2.2) + ln("M24 37H16V46H23V41H20", B, 2.2) + poly([(19, 56), (24, 61), (19, 66), (14, 61)], B) + ln("M13 97V92H46", B, 2) + ln("M12 72H15V77M23 80L27 84V80M91 85L95 89V85M97 91H101", B, 2) + ln("M88 20H94V29", "#8a7468", 1.6)
    o += '<circle cx="63" cy="54" r="32" fill="none" stroke="#c8323c" stroke-width="6" stroke-dasharray="9 2.17"/><circle cx="63" cy="54" r="28" fill="#1e1494"/>'
    for a in range(30, 330, 60): p, q, r_ = ring(a - 13, 27), ring(a + 13, 27), ring(a, 13); o += poly([p, ring(a, 28), q, r_], "#4038e0")
    p, q = ring(300, 29), ring(0, 29); o += P(f"M63 54L{p[0]} {p[1]}A29 29 0 0 1 {q[0]} {q[1]}Z", K) + ln("M51 54L63 66L75 54", "#4038e0", 3)
    for a in range(30, 360, 30):
        x, y = ring(a, 32); o += (poly([(x, y - 4), (x + 4, y), (x, y + 4), (x - 4, y)], "#fff27a") if a % 90 == 0 else R(x - 2, y - 2, 4, 4, "#fff"))
    x, y = ring(300, 32); o += ln(f"M63 54L{x} {y}", "#e8964a", 1.6) + f'<circle cx="{x}" cy="{y}" r="3" fill="#f2a024"/>' + ln("M63 54V24", "#fff", 2.2) + poly([(63, 16), (69, 29), (65, 27), (61, 27), (57, 29)], "#fff") + poly([(63, 49), (68, 54), (63, 59), (58, 54)], "#fff") + poly([(63, 52), (65, 54), (63, 56), (61, 54)], "#777")
    # health and stamina
    end = 440
    o += R(100, 17.5, end - 98, 16.5, K) + R(102, 20, end - 102, 4.4, "#a32414") + f'<rect x="102" y="20" width="{end - 102}" height="4.4" fill="#58d82c" class="hp"/>' + R(102, 28.4, end - 102, 4.4, "#fbf032")
    o += "".join(R(110 + k * 32, 14.4, 9, 2, K) + R(113 + k * 32, 16, 9, 2, K) + R(115.4 + k * 32, 16, 2.4, 1.8, B) for k in range((end - 110) // 32))
    o += P(f"M{end} 14H{end + 12}L{end + 20} 26L{end + 12} 38H{end}V32H{end + 6}V20H{end}Z", K) + ln(f"M{end + 2} 17H{end + 11}L{end + 16} 26L{end + 11} 35H{end + 2}M{end + 5} 26H{end + 12}", B, 2)
    # sharpness: the little cleaver
    c, d = "#9a4cff", "#54249c"
    o += poly([(112, 41.5), (117.6, 47), (117.6, 50.4), (112, 56)], K) + R(119.6, 46, 5, 6, K)
    o += P("M121 40H199L184.500 56.500L179 58H124V44H121Z", "none", f'stroke="{c}" stroke-width="4.500" stroke-linejoin="round" opacity=".38"') + P("M121 40H198L184 56L179 57.600H124V44H121Z", c) + P("M121 40H198L194.600 44H124V44H121Z", d) + P("M124 55.800H181L184 56L179 57.600H124Z", d) + R(124, 44, 1.6, 13, d)
    o += "".join(poly([(x, 47.4), (x + 6, 47.4), (x + 6, 51.6)], d, 'opacity=".62"') for x in (144.6, 154.6, 164.6, 174.6)) + ln("M130 55H136.400V49H130.400V52.600H133.400", d, 1.5)
    # name plate with the great sword mark
    o += R(24, 104, 116, 25, "#2b2a2c", 'opacity=".9"') + P("M140 104h3v4h3v4h-3v6h3v4h-3v7h-3z", K) + '<circle cx="24" cy="116.500" r="15" fill="#1c1b1d" stroke="#6d6a66" stroke-width="1.400"/>' + poly([(31, 105), (34, 108), (24, 123), (17, 122), (18, 117)], "#e2261c", 'stroke="#4a0806" stroke-width="1.200"') + ln("M20 127L15 120M17.500 124L13 128", "#e2261c", 2.4)
    o = f'<g transform="scale(1.5)">{o}{T(name, 88, 123.4, 19, "#fff", "m", 720, .4, maxw=92)}</g>'
    # item slot
    o += "".join(P(f"M{1114 + f * 60} 598h{f * 52}l{f * -12} 12h{f * -16}v10h{f * 16}v8h{f * -16}v10h{f * 16}l{f * 12} 12h{f * -52}z", "#0b0a0c", 'opacity=".9"') for f in (1, -1))
    o += R(1066, 572, 96, 96, "#14323a", 'rx="5" stroke="#0b0a0c" stroke-width="10"') + R(1066, 572, 96, 96, "none", 'rx="5"') + "".join(P(f"M{1114 + a * 8} {620 + b * 48}h{a * 40}v{b * -38}", "none", 'stroke="#ffcf2e" stroke-width="6"') + P(f"M{1114 + a * 44} {620 + b * 44}h{a * -14}l{a * 14} {b * -14}z", "#ffcf2e") for a in (1, -1) for b in (1, -1))
    o += R(1090, 608, 46, 40, "#f6efe2", 'rx="7"') + P("M1136 615h7a9 9 0 0 1 0 21h-7", "none", 'stroke="#f6efe2" stroke-width="6"') + '<ellipse cx="1113" cy="610" rx="20" ry="5" fill="#5a3018"/>' + "".join(P(f"M{q} 600q-6 -7 0 -13", "none", 'stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"') for q in (1105, 1117))
    o += key(1024, 610, "L") + '<circle cx="1068" cy="664" r="14" fill="#fff" stroke="#0b0a0c" stroke-width="3"/>' + T("Y", 1068, 671, 19, "#111", "m", 800)
    return o + tag(996, 676, 236, 36, T("コーヒー", 1114, 702, 24, "#fff", "m", 740)) + '<circle cx="1158" cy="662" r="17" fill="#30060a"/>' + T("5", 1158, 671, 25, "#ff2f26", "m", 800)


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
    css += kf("hBug", st) + ".hBug{transform-box:view-box;transform-origin:890px 600px}@keyframes mA{50%{transform:rotate(-7deg)}}.mA{animation:mA 1.4s ease-in-out infinite;transform-box:view-box;transform-origin:570px 500px}"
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
    o += '<g class="hN">' + band(232, 104, 450, 76, "#7a0f14", 4, 9, 9) + R(250, 113, 414, 2.4, "#f2c23c") + R(250, 169, 414, 2.4, "#f2c23c") + T(name, 457, 157, 44, "#fff6e0", "m", 900, 3, maxw=390) + "</g>"
    return css, o + f'<g class="hE">{line_of("目的を達成しました！", None)}</g>'


def line_of(s, n):
    """battle caption"""
    w = 440
    return R(640 - w / 2, 82, w, 50, "#0a0812", 'opacity=".86" rx="4"') + R(640 - w / 2 + 8, 126, w - 16, 2, "#e8b93a") + (ai(n, 640 - w / 2 + 40, 122, .42) if n else "") + T(s, 640 + (22 if n else 0), 117, 27, "#fff", "m", 800, 1, maxw=w - 110)
