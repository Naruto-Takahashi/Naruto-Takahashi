"""The hunt: four companions and the hunter bring down a giant bug. Times are seconds after the scene starts."""
from figures import *

LOOP = 62  # the whole movie
LENGTH = 12.4
ROAR = 1.35  # the roar breaks, and lasts until HUSH
HUSH = 2.55
BEATS = (("Claude", 3.3, "Claudeの 設計斬り！"), ("Codex", 4.6, "Codexの レビュー砲！"), ("Agy", 5.9, "Agyの 反重力陣！"), ("Muse", 7.2, "Museの 閃き電撃！"))
FINISH = 8.5
CHARGE = [FINISH + .62, FINISH + 1.07, FINISH + 1.52]  # sword on her shoulder, strength gathers in three steps
SWING = FINISH + 1.75  # the great sword starts its swing
STRIKE = SWING + .17  # the blade meets the neck; the world freezes for a beat
SLAM = STRIKE + .27  # and is driven on into the ground
DOWN = STRIKE + .95  # the bug hits the ground


def ridge(pts, h, c, k="#20180a"):
    """spines standing out of a curve, h long, on its left-hand side"""
    o = ""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0; n = math.hypot(dx, dy); mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        o += poly([(round(x0, 1), round(y0, 1)), (round(mx + dy / n * h + dx * .25, 1), round(my - dx / n * h + dy * .25, 1)), (round(x1, 1), round(y1, 1))], c, f'stroke="{k}" stroke-width="4" stroke-linejoin="round"')
    return o


def bug():
    """golden mantis facing left, after the last boss of XX; origin on the ground under its middle"""
    K, D, L, V, E = "#20180a", "#4f3c0c", "#ffe58a", "#7c4f98", "#ff2fd0"
    G, S, O, Q = "url(#bgG)", "url(#bgS)", "url(#bgO)", "url(#bgP)"
    ln = lambda d, c=K, w=6, e="": P(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}')
    sc = lambda d: P(d, "url(#bSc)")  # scale texture laid over a plate
    sh = lambda d, f, t=0: P(d, f, f'stroke="{K}" stroke-width="5.5" stroke-linejoin="round"') + (sc(d) if t else "")
    rim = lambda d, w=4: ln(d, L, w, 'stroke-dasharray="26 7" opacity=".85"')  # broken highlight on a lit edge
    petal = lambda d, f, veins: sh(d, f) + P(d, Q) + ln(veins, V, 10, 'opacity=".75"') + ln(veins, L, 3)
    grad = lambda i, *c: f'<linearGradient id="{i}" x2="0" y2="1">' + "".join(f'<stop offset="{k / (len(c) - 1):g}" stop-color="{v}"/>' for k, v in enumerate(c)) + "</linearGradient>"
    o = "<defs>" + grad("bgG", "#ffd858", "#e0a823", "#b07a12", "#6e4a08") + grad("bgS", "#d29d22", "#a06f12", "#583a06") + grad("bgO", "#6f7130", "#4a4c1e", "#262810")
    o += '<linearGradient id="bgP" x2=".4" y2="1"><stop offset=".3" stop-color="#e4d0ff" stop-opacity="0"/><stop offset="1" stop-color="#cfb0f4" stop-opacity=".34"/></linearGradient>'
    o += '<pattern id="bSc" width="40" height="26" patternUnits="userSpaceOnUse"><path d="M0 26a20 15 0 0 1 40 0M-20 13a20 15 0 0 1 40 0M20 13a20 15 0 0 1 40 0" fill="none" stroke="#3c2a06" stroke-width="3" opacity=".34"/><path d="M6 21a14 9 0 0 1 22 -2M-14 8a14 9 0 0 1 22 -2M26 8a14 9 0 0 1 22 -2" fill="none" stroke="#fff4b8" stroke-width="2" opacity=".3"/></pattern></defs>'
    # silk, holding the beast up
    silk = "M1180 385L1620 196M410 575L-900 272M1000 424L1500 -120M760 446L700 -700M1250 300L1330 -700M590 525L645 510"
    o += ln(silk, "#fffdf2", 14, 'opacity=".16"') + ln(silk, "#fffdf2", 4.5) + ln("M1012 410L1494 -110M772 430L716 -640", "#c8f0ff", 2)
    # far legs
    o += '<g class="qLf">' + sh("M690 540L760 560L745 650L790 735L765 745L715 660Z", O) + sh("M775 555L850 640L930 548L950 590L862 668L828 655L750 590Z", S) + petal("M868 646L944 580L960 740L916 752L872 738Z", S, "M940 600L890 735M948 650L920 742")
    o += sh("M560 545C600 560 640 610 640 690L590 720L548 680Z", S) + sh("M470 740L520 690L540 720L505 785L460 790Z", O) + "</g>"
    # abdomen and its hooks, breathing on its own pivot
    o += '<g class="qAb"><g class="iAb">' + sh("M1035 270L1185 345L1170 460L1105 440Z", O) + sh("M1235 205C1190 155 1130 148 1078 175L1092 238C1112 205 1150 205 1185 222Z", O)
    ab = "M930 430C1010 425 1110 470 1172 486C1250 450 1280 380 1262 300L1362 226C1430 340 1384 490 1290 592C1230 640 1120 634 1050 612C990 580 940 520 930 430Z"
    o += sh(ab, S, 1) + P("M1172 490C1250 455 1290 380 1275 305L1350 250C1400 350 1340 480 1250 550C1160 580 1060 560 1000 510Z", G) + sc("M1172 490C1250 455 1290 380 1275 305L1350 250C1400 350 1340 480 1250 550C1160 580 1060 560 1000 510Z")
    o += ln("M1060 470C1050 520 1070 580 1110 620M1140 490C1140 530 1170 590 1210 620M1210 462C1230 500 1270 540 1310 560M1262 400C1300 420 1350 440 1386 440M1275 330C1320 330 1370 330 1396 326", D, 6) + ln("M1066 478C1058 520 1076 570 1110 606M1148 494C1150 530 1176 580 1206 606M1218 470C1240 504 1270 532 1300 548", L, 2.6, 'opacity=".7"')
    o += ridge([(1262, 300), (1290, 278), (1318, 258), (1346, 238)], 26, "#8a6a12") + rim("M1366 236C1420 330 1388 470 1300 584", 5)
    o += sh("M1372 310C1376 205 1262 168 1160 204L1152 274C1190 240 1240 246 1262 304C1286 350 1290 392 1262 440C1320 420 1366 370 1372 310Z", O) + ln("M1180 214C1260 196 1330 230 1348 300", "#8d9240", 6)
    o += sh("M1185 328C1256 306 1312 384 1250 474L1168 486C1206 440 1212 392 1185 328Z", "#4e5222") + "</g></g>"
    # trunk with lit plates
    tr = "M640 430C700 486 760 474 820 428C880 404 950 410 1010 432L1110 456L1150 512L1070 590C980 520 860 530 760 562C690 562 620 540 596 480Z"
    o += sh(tr, G, 1) + P("M700 474C760 480 800 450 830 436C890 416 960 422 1090 460L1110 486C1000 460 880 470 800 500C750 512 710 500 700 474Z", L, 'opacity=".9"') + ln("M820 432L842 484M880 416L900 470M950 416L962 466M1020 436L1022 474", "#8a6410", 5) + ln("M700 520C800 520 900 500 1060 540", D, 5) + P("M760 562C860 530 980 520 1070 590L1110 552C1000 500 860 510 740 540Z", "#3a2806", 'opacity=".35"')
    o += "".join(sh(f"M{x} {y}L{x + 6} {y - 44}L{x + 34} {y + 2}Z", O) for x, y in ((706, 454), (1040, 440), (1085, 452)))
    # neck and head ride on their own pivots, so they can look around, rear up and droop
    o += '<g class="qNk"><g class="iNk">'
    nk = "M538 112C612 180 664 246 658 332C652 400 680 440 724 446L704 524C640 528 566 516 542 482C520 430 494 404 500 380L566 200Z"
    o += sh(nk, G, 1) + P("M552 140C610 200 650 260 642 334C634 404 660 440 690 462L690 505C640 480 604 420 606 340C606 260 590 200 552 140Z", S) + ln("M560 350L604 336M558 396L608 390M566 440L622 442M590 490L650 484", D, 6) + ln("M556 160C596 230 604 290 598 340", L, 6)
    o += ridge([(566, 140), (596, 170), (622, 204), (642, 242), (655, 284), (658, 326)], -24, "#c08a18") + rim("M540 482C566 516 640 528 704 524", 3)
    o += '<g class="qHd"><g class="iHd">'
    # throat and jaws, opened by the roar
    o += '<g class="qMo">' + P("M446 420L380 500L392 566L452 590L512 548L524 430Z", "#2a0716", f'stroke="{K}" stroke-width="6" stroke-linejoin="round"') + P("M456 440L412 506L420 550L454 566L492 534L502 446Z", "#c21c74") + P("M462 456L436 510L452 544L478 518L486 458Z", "#ff9ad8") + "".join(poly(q, "#f8ecc0", f'stroke="{K}" stroke-width="3"') for q in ([(392, 500), (418, 508), (400, 530)], [(410, 566), (424, 540), (436, 572)], [(462, 580), (462, 552), (484, 562)], [(508, 530), (486, 520), (512, 506)])) + "</g>"
    o += '<g class="qJa">' + sh("M452 420L404 462L414 496L440 470L466 446Z", O) + "</g>" + '<g class="qJb">' + sh("M480 410L470 470L490 500L496 458L500 418Z", O) + "</g>"
    hd = "M285 25C330 100 420 140 500 165C552 185 590 226 588 292C578 350 530 402 492 412L450 458L430 404L438 292C430 254 404 232 386 206L424 216C370 150 300 92 285 25Z"
    o += sh(hd, G) + P("M285 25C330 100 420 140 500 165C540 180 566 204 576 236C500 214 400 190 340 120Z", L) + P("M424 218C470 240 520 250 572 246C580 330 530 396 492 408L452 450L438 404L444 296Z", S) + sc("M424 218C470 240 520 250 572 246C580 330 530 396 492 408L452 450L438 404L444 296Z")
    o += ln("M470 250L462 300M508 262L512 296M540 262L548 330M330 92C390 150 450 176 520 196", V, 8) + ln("M300 50C340 110 420 150 500 172C548 190 576 222 582 270", "#fff6c8", 3, 'opacity=".8"')
    o += P("M510 284C516 340 486 402 456 408C438 382 470 308 510 284Z", "#4a1a3c", f'stroke="{K}" stroke-width="5"') + '<g class="qEy">' + f'<path d="M510 284C516 340 486 402 456 408C438 382 470 308 510 284Z" fill="{E}" opacity=".3" transform="translate(482 346) scale(1.12) translate(-482 -346)"/>' + P("M510 284C516 340 486 402 456 408C438 382 470 308 510 284Z", E, f'stroke="{K}" stroke-width="5"') + P("M498 312C496 346 480 376 464 386C462 362 478 330 498 312Z", "#ffb0f4") + P("M440 322L424 352L430 396L438 380Z", E) + '<circle cx="492" cy="320" r="5" fill="#fff"/></g>'
    o += "</g></g></g></g>"
    # near walking legs, petals veined in violet
    o += '<g class="iLg">' + sh("M1052 776L1114 792L1190 832L1276 862L1296 900L1180 888L1088 832Z", O)
    o += petal("M902 412C926 378 972 386 978 430C1044 500 1074 560 1090 640L1116 794L1058 802C1036 758 960 742 940 662C928 580 944 480 934 440Z", G, "M960 470C1000 540 1030 620 1040 740M950 540C970 610 1000 670 1020 730M1000 500C1050 580 1070 660 1084 770") + ln("M930 410C950 396 962 410 966 440", L, 9) + rim("M980 432C1046 502 1076 562 1092 640", 4)
    o += sh("M530 728L580 746L548 806L494 894L450 908L442 868L476 818Z", O) + ln("M470 850L520 770", "#8d9240", 6)
    o += petal("M760 430L738 528L704 640C694 744 640 784 572 764L532 742C556 620 640 560 700 496Z", G, "M700 540C650 600 610 660 584 750M720 560C690 640 670 700 630 760M672 540C610 600 570 670 556 738") + P("M760 430L700 496C680 520 660 534 640 552L694 536L738 500Z", L) + "</g>"
    # knuckled joints
    o += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8:.0f}" fill="url(#bgO)" stroke="{K}" stroke-width="5"/><ellipse cx="{x - r * .3:.0f}" cy="{y - r * .35:.0f}" rx="{r * .35:.0f}" ry="{r * .2:.0f}" fill="#b8b860" opacity=".7"/>' for x, y, r in ((728, 652, 16), (860, 662, 15), (1086, 828, 18), (548, 804, 16), (500, 890, 14)))
    # folded sickle arm, big as a shield, serrated along its cutting edge
    o += '<g class="qSk"><g class="iSk">' + sh("M468 600L560 474L614 512L548 650Z", S) + sh("M120 640L14 590L44 650L-4 668L70 690L60 716L160 724Z", O) + sh("M200 730L250 790L320 830L310 770L370 826L388 770L340 736Z", O)
    sk = "M106 594C128 540 200 512 276 518L292 526C344 518 392 540 424 572C474 592 524 602 552 600C546 684 482 744 402 754C300 768 200 752 158 720C120 690 98 642 106 594Z"
    o += sh(sk, G, 1) + P("M124 606C180 566 300 560 380 590C430 610 500 622 540 616C520 580 440 590 416 574C380 540 330 530 290 540C210 520 130 550 124 606Z", L) + P("M150 700C240 740 400 730 520 660C480 720 440 742 400 746C300 760 200 744 150 700Z", S)
    o += "".join(poly([(x, y), (x + 14, y + 26), (x + 28, y)], "#f4e2a0", f'stroke="{K}" stroke-width="3.5" stroke-linejoin="round"') for x, y in ((190, 744), (232, 752), (276, 756), (322, 756), (368, 750), (410, 742)))
    o += ln("M140 640C230 590 330 590 420 620M160 676C250 630 350 630 450 652M290 536C250 560 190 580 150 612", D, 6) + ln("M222 616L230 700M290 604L300 716M356 606L370 716M420 622L432 694", V, 7, 'opacity=".8"') + rim("M112 590C134 542 200 518 276 522L292 530C344 522 392 544 424 576C474 596 520 604 548 604", 4.5) + "</g></g>"
    return f'<g transform="scale(.6) translate(-750 -890)">{o}</g>'


def idle(a, b, per, t1, t2):
    """sways between two poses from t1 to t2, then settles"""
    e = ";animation-timing-function:ease-in-out"; st = [(0, "transform:none"), (t1, "transform:none" + e)]; x, k = t1 + per / 4, 0
    while x < t2 - per / 4: st.append((x, f"transform:{(a, b)[k % 2]}{e}")); x += per / 2; k += 1
    return st + [(t2, "transform:none")]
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
    o += "".join(f'<circle cx="{ring(a, 19)[0]}" cy="{ring(a, 19)[1]}" r="8.6" fill="#4038e0"/><circle cx="{ring(a, 21)[0]}" cy="{ring(a, 21)[1]}" r="3.4" fill="#5a52f0"/>' for a in range(30, 330, 60)) + '<circle cx="63" cy="54" r="10" fill="#1e1494"/>'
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
    c, d = "#e6ebee", "#8f9aa2"  # her first blade is honed to white
    o += poly([(112, 41.5), (117.6, 47), (117.6, 50.4), (112, 56)], K) + R(119.6, 46, 5, 6, K)
    o += P("M121 40H199L184.500 56.500L179 58H124V44H121Z", "none", f'stroke="{c}" stroke-width="4.500" stroke-linejoin="round" opacity=".38"') + P("M121 40H198L184 56L179 57.600H124V44H121Z", c) + P("M121 40H198L194.600 44H124V44H121Z", d) + P("M124 55.800H181L184 56L179 57.600H124Z", d) + R(124, 44, 1.6, 13, d)
    o += "".join(poly([(x, 47.4), (x + 6, 47.4), (x + 6, 51.6)], d, 'opacity=".62"') for x in (144.6, 154.6, 164.6, 174.6)) + ln("M130 55H136.400V49H130.400V52.600H133.400", d, 1.5)
    # name plate with the great sword mark, under a red gauge that fills as the party fights
    o += P("M30 104L34 101H134L138 104L134 107H34Z", K) + R(36, 102.6, 96, 2.8, "#3a1416") + R(36, 102.6, 96, 2.8, "#e0525a", 'class="qHa"')
    o += R(24, 109, 116, 24, "#2b2a2c", 'opacity=".88"') + "".join(R(141, 110 + k * 8.6, 3, 3, K) for k in range(3)) + '<circle cx="24" cy="121" r="14" fill="#1c1b1d" opacity=".9"/><circle cx="24" cy="121" r="13" fill="none" stroke="#8a8682" stroke-width="1.2" stroke-dasharray="9 3"/>'
    slab = ("........1111", ".......11111", "......111112", ".....1111122", "....11111222", "...11111222.", "..11111222..", ".11111222...", ".1111222....", "..12222.....", ".2.22.2.....", "22..........")
    o += "".join(R(12.6 + i * 1.9, 109.4 + j * 1.9, 2, 2, "#f42a14" if v == "1" else "#ae1a0a") for j, row in enumerate(slab) for i, v in enumerate(row) if v != ".")
    o = f'<g transform="scale(1.5)">{o}{T(name, 88, 127.6, 19, "#fff", "m", 720, .4, maxw=92)}</g>'
    # item slot
    o += "".join(P(f"M{1114 + f * 50} 594h{f * 32}l{f * 28} 26l{f * -28} 26h{f * -32}v-11h{f * 25}l{f * 15} -15l{f * -15} -15h{f * -25}z", "#0b0a0c", 'opacity=".9"') + poly([(1114 + f * 70, 612), (1114 + f * 78, 620), (1114 + f * 70, 628), (1114 + f * 62, 620)], "#0b0a0c", 'opacity=".9"') for f in (1, -1))
    o += R(1066, 572, 96, 96, "#14323a", 'rx="5" stroke="#0b0a0c" stroke-width="10"') + R(1066, 572, 96, 96, "none", 'rx="5"') + "".join(P(f"M{1114 + a * 8} {620 + b * 48}h{a * 40}v{b * -38}", "none", 'stroke="#ffcf2e" stroke-width="6"') + P(f"M{1114 + a * 44} {620 + b * 44}h{a * -14}l{a * 14} {b * -14}z", "#ffcf2e") for a in (1, -1) for b in (1, -1))
    o += R(1090, 608, 46, 40, "#f6efe2", 'rx="7"') + P("M1136 615h7a9 9 0 0 1 0 21h-7", "none", 'stroke="#f6efe2" stroke-width="6"') + '<ellipse cx="1113" cy="610" rx="20" ry="5" fill="#5a3018"/>' + "".join(P(f"M{q} 600q-6 -7 0 -13", "none", 'stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"') for q in (1105, 1117))
    o += R(1022, 608, 24, 21, "#f4f4f2", 'rx="4" stroke="#0b0a0c" stroke-width="2.4"') + T("L", 1034, 624.4, 14, "#111", "m", 800) + '<circle cx="1068" cy="664" r="14" fill="#fff" stroke="#0b0a0c" stroke-width="3"/>' + T("Y", 1068, 671, 19, "#111", "m", 800)
    lab = '<pattern id="qLt" width="22" height="22" patternUnits="userSpaceOnUse" x="4" y="5"><path d="M11 1L21 11L11 21L1 11ZM11 6L16 11L11 16L6 11Z" fill="none" stroke="#2c2c30" stroke-width="2"/></pattern>' + R(1004, 676, 220, 36, "#0b0a0c", 'opacity=".92"') + R(1004, 676, 220, 36, "url(#qLt)")
    lab += "".join(R(x, 678 + k * 13, 5, 5, "#0b0a0c") for x in (996, 1227) for k in range(3))
    return o + lab + T("コーヒー", 1114, 703, 25, "#fff", "m", 760, 1) + '<circle cx="1158" cy="662" r="17" fill="#30060a"/>' + T("5", 1158, 671, 25, "#ff2f26", "m", 800)


def burst(x, y, r, c):
    pts = [(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 9), y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 9)) for k in range(18)]
    q = lambda f: [(round(x + (a - x) * f, 1), round(y + (b - y) * f, 1)) for a, b in pts]
    return poly(q(1), c) + poly(q(.6), "#fff")


def dust(x0, x1, y, at, n, s, c, seed=0):
    """a row of sand clouds kicked up at second `at`; every cloud shares the qD keyframes"""
    rnd = random.Random(seed); o = ""
    for k in range(n):
        x = x0 + (x1 - x0) * (k + .5) / n + rnd.uniform(-14, 14); q = s * rnd.uniform(.75, 1.2); f = -1 if x < (x0 + x1) / 2 else 1
        o += f'<g transform="translate({x:.0f} {y + rnd.randint(-6, 6)}) scale({q * f:.2f} {q:.2f})"><g class="qD" style="animation-delay:{at + rnd.uniform(0, .08):.2f}s">'
        o += f'<circle cx="0" cy="-24" r="28" fill="{c[0]}"/><circle cx="26" cy="-14" r="20" fill="{c[0]}"/><circle cx="-24" cy="-12" r="18" fill="{c[1]}"/><circle cx="6" cy="-34" r="15" fill="{c[2]}"/></g></g>'
    return o


def shots(cls, at, svg):
    """a one-off effect on the shared keyframes `cls`, starting at second `at`"""
    return f'<g class="{cls}" style="animation-delay:{at:.2f}s">{svg}</g>'


def scene_hunt(D, kf, t0):
    """returns (css, svg); kf builds keyframes on the movie's clock"""
    t = lambda s: t0 + s
    e = lambda f: f";animation-timing-function:{f}"
    EI, EO, IO = e("cubic-bezier(.55,0,1,.45)"), e("cubic-bezier(0,.55,.45,1)"), e("ease-in-out")
    css, o = "", ""
    n = world.NIGHT
    sand = ("#4a4c78", "#3c3e68", "#5c5e8a") if n else ("#e9cfa6", "#d6b48a", "#f6e4c4")
    # shared one-off effects: dust, roar rings, charge glints. Each starts at its own animation-delay and repeats with the movie
    one = lambda name, frames, extra="": f"@keyframes {name}{{{frames}}}.{name}{{opacity:0;animation:{name} {LOOP}s linear infinite;transform-box:fill-box;transform-origin:50% 100%{extra}}}"
    css += one("qD", f"0%{{opacity:.95;transform:scale(.3)}}{.9 / LOOP * 100:.2f}%{{opacity:.6;transform:translate(-26px,-22px) scale(1.2)}}{1.5 / LOOP * 100:.2f}%{{opacity:0;transform:translate(-40px,-30px) scale(1.5)}}100%{{opacity:0}}", ";animation-timing-function:cubic-bezier(.2,.7,.3,1)")
    css += one("qG", f"0%{{opacity:1;transform:scale(.2) rotate(0)}}{.12 / LOOP * 100:.2f}%{{opacity:1;transform:scale(1.15) rotate(20deg)}}{.3 / LOOP * 100:.2f}%{{opacity:0;transform:scale(.6) rotate(45deg)}}100%{{opacity:0}}", ";transform-origin:50% 50%")
    # ---- the bug: drops in on its silk, roars, takes five hits, falls ----------
    hits = [b[1] + .45 for b in BEATS]
    st = [(0, "transform:translateY(-820px)"), (t(.2), "transform:translateY(-820px)" + EI), (t(.62), "transform:translateY(14px) scale(1.03,.94)" + EO), (t(.76), "transform:translateY(-6px)" + IO), (t(.88), "transform:none")]
    # it leans back and draws breath, then throws its head at the hunter and screams
    st += [(t(.92), "transform:none" + IO), (t(ROAR - .06), "transform:translate(34px,4px) rotate(6deg) scale(1,.97)" + EI), (t(ROAR + .06), "transform:translate(-52px,4px) rotate(-3deg) scale(1.07)")]
    st += [(t(ROAR + .1 + k * .05), f"transform:translate({-50 + (4 if k % 2 else -4)}px,{4 if k % 2 else 0}px) rotate({-3 + (.5 if k % 2 else -.5)}deg) scale(1.07)") for k in range(22)] + [(t(HUSH), "transform:translate(-46px,3px) rotate(-2deg) scale(1.05)" + IO), (t(2.9), "transform:none")]
    nk = [(0, "transform:none"), (t(.92), "transform:none" + IO), (t(ROAR - .06), "transform:rotate(19deg)" + EI), (t(ROAR + .06), "transform:rotate(-1deg)")] + [(t(ROAR + .15 + k * .13), f"transform:rotate({-1 + (3 if k % 2 else -1)}deg)") for k in range(8)] + [(t(HUSH), "transform:rotate(0deg)" + IO), (t(2.9), "transform:none")]
    cam = [(0, "transform:none"), (t(.62), "transform:none"), (t(.64), "transform:translate(0,12px) scale(1.03)"), (t(.7), "transform:translate(0,-8px) scale(1.03)"), (t(.76), "transform:translate(0,6px) scale(1.03)"), (t(.82), "transform:translate(0,-3px) scale(1.02)"), (t(.9), "transform:none" + EO)]
    cam += [(t(ROAR - .06), "transform:translate(-6px,6px) scale(1.05)" + EI), (t(ROAR + .05), "transform:translate(-6px,-14px) scale(1.21)")]
    for k in range(23):  # the shake dies away with the breath
        a = 20 * (1 - k / 26) ** 1.3
        cam.append((t(ROAR + .09 + k * .048), f"transform:translate({-6 + a * (1 if k % 2 else -1):.1f}px,{-14 + a * (.7, -.9, .3)[k % 3]:.1f}px) scale({1.21 - k * .002:.3f}) rotate({a * (.045, -.05)[k % 2]:.2f}deg)"))
    cam += [(t(HUSH), "transform:translate(-6px,-10px) scale(1.15)" + IO), (t(2.95), "transform:none")]
    fx2 = dust(620, 1180, 612, t(.62), 9, 1.25, sand, 1) + dust(560, 1200, 618, t(ROAR), 10, 1.5, sand, 5) + dust(180, 520, 690, t(ROAR + .12), 5, 1.1, sand, 6)
    # rings of air driven out of its mouth, from a point to past the edge of the frame
    css += one("qR", f"0%{{opacity:.9;transform:scale(.06);animation-timing-function:cubic-bezier(.2,.6,.5,1)}}{.6 / LOOP * 100:.2f}%{{opacity:0;transform:scale(1)}}100%{{opacity:0}}", ";transform-origin:50% 50%")
    fx2 += "".join(f'<ellipse cx="672" cy="392" rx="820" ry="640" fill="none" stroke="#fff6e8" stroke-width="{w}" class="qR" style="animation-delay:{t(ROAR + k * .15):.2f}s"/>' for k, w in enumerate((90, 36, 60, 30, 50, 26, 40)))
    for i, h in enumerate(hits):
        up = -120 if i == 2 else 0
        if up:  # lifted by the anti-gravity, then slammed into the sand
            st += [(t(h - .04), "transform:none"), (t(h + .04), "transform:translate(24px,-30px) rotate(3deg)" + EO), (t(h + .35), "transform:translate(34px,-120px) rotate(6deg)"), (t(h + .75), "transform:translate(34px,-128px) rotate(7deg)" + EI), (t(h + .95), "transform:translate(8px,10px) scale(1.02,.95)" + EO), (t(h + 1.1), "transform:none")]
            fx2 += dust(640, 1160, 612, t(h + .95), 7, 1.05, sand, 7)
            cam += [(t(h + .94), "transform:none"), (t(h + .97), "transform:translate(0,11px) scale(1.03)"), (t(h + 1.03), "transform:translate(0,-7px) scale(1.03)"), (t(h + 1.09), "transform:translate(0,4px) scale(1.02)"), (t(h + 1.18), "transform:none")]
        else:
            st += [(t(h - .04), "transform:none"), (t(h + .04), "transform:translate(30px,0) rotate(4deg)"), (t(h + .16), "transform:translate(33px,0) rotate(4.5deg)" + EO), (t(h + .34), "transform:translate(-8px,0)" + IO), (t(h + .55), "transform:none")]
        nk += [(t(h - .04), "transform:none"), (t(h + .04), "transform:rotate(9deg)"), (t(h + .16), "transform:rotate(10deg)" + IO), (t(h + .45), "transform:none")]
        cam.append((t(h - .01), "transform:none"))
        cam += [(t(h + .04), "transform:translate(9px,-6px) scale(1.025)"), (t(h + .1), "transform:translate(-7px,5px) scale(1.025)"), (t(h + .16), "transform:translate(4px,-3px) scale(1.02)"), (t(h + .24), "transform:none")]
    cam.sort(key=lambda s: s[0])
    # the finishing cut: hit-stop, rear up, then the long fall
    st += [(t(STRIKE), "transform:none"), (t(STRIKE + .03), "transform:translate(30px,-6px) rotate(4deg)"), (t(STRIKE + .15), "transform:translate(32px,-6px) rotate(4.5deg)" + EO), (t(STRIKE + .5), "transform:translate(44px,-18px) rotate(-4deg)" + EI), (t(DOWN), "transform:translate(40px,34px) rotate(-8deg) scale(1.03,.78)" + EO), (t(DOWN + .12), "transform:translate(40px,26px) rotate(-7deg) scale(1.03,.8)" + IO), (t(DOWN + .3), "transform:translate(40px,34px) rotate(-8deg) scale(1.03,.78)")]
    nk += [(t(STRIKE), "transform:none"), (t(STRIKE + .03), "transform:rotate(12deg)"), (t(STRIKE + .15), "transform:rotate(13deg)" + EO), (t(STRIKE + .5), "transform:rotate(17deg)" + EI), (t(DOWN), "transform:rotate(-34deg)" + EO), (t(DOWN + .12), "transform:rotate(-30deg)" + IO), (t(DOWN + .3), "transform:rotate(-34deg)")]
    cam += [(t(FINISH - .05), "transform:none" + IO), (t(SWING), "transform:translate(-19px,2px) scale(1.08)" + EI), (t(STRIKE), "transform:translate(-29px,4px) scale(1.12)")]
    cam += [(t(STRIKE + .03 + k * .03), f"transform:translate({-29 + (12 if k % 2 else -12)}px,{4 + (8 if k % 2 else -6)}px) scale(1.12)") for k in range(4)] + [(t(STRIKE + .16), "transform:translate(-29px,4px) scale(1.12)")] + [(t(SLAM + d), f"transform:translate(-29px,{y}px) scale(1.12)") for d, y in ((-.01, 4), (.03, 30), (.08, -14), (.14, 18), (.2, -4), (.27, 6))] + [(t(SLAM + .3), "transform:translate(-29px,4px) scale(1.12)" + EO), (t(DOWN - .2), "transform:translate(-10px,0) scale(1.05)")]
    cam += [(t(DOWN), "transform:translate(-10px,0) scale(1.05)"), (t(DOWN + .04), "transform:translate(-10px,14px) scale(1.05)"), (t(DOWN + .1), "transform:translate(-10px,-10px) scale(1.05)"), (t(DOWN + .17), "transform:translate(-10px,7px) scale(1.05)"), (t(DOWN + .25), "transform:translate(-10px,-4px) scale(1.05)"), (t(DOWN + .34), "transform:translate(-10px,0) scale(1.05)" + IO), (t(DOWN + .8), "transform:none")]
    fx2 += dust(560, 1220, 616, t(DOWN), 12, 1.45, sand, 3)
    fx2 += dust(330, 470, 706, t(FINISH + .36), 3, .7, sand, 8)
    ab = [(0, "transform:none"), (t(STRIKE + .5), "transform:none" + EI), (t(DOWN), "transform:rotate(10deg)")]
    sk = [(0, "transform:none"), (t(.92), "transform:none" + IO), (t(ROAR - .06), "transform:rotate(9deg)" + EI), (t(ROAR + .08), "transform:rotate(-17deg)"), (t(HUSH), "transform:rotate(-14deg)" + IO), (t(2.9), "transform:none"), (t(STRIKE + .03), "transform:none"), (t(STRIKE + .5), "transform:rotate(12deg)" + EI), (t(DOWN), "transform:rotate(-7deg)")]
    ja = lambda a: [(0, "transform:none"), (t(ROAR - .04), "transform:none"), (t(ROAR + .06), f"transform:rotate({a}deg)"), (t(HUSH - .1), f"transform:rotate({a}deg)"), (t(HUSH + .15), "transform:none"), (t(STRIKE), "transform:none"), (t(STRIKE + .1), f"transform:rotate({a * .7}deg)")]
    css += kf("hBug", st) + kf("qNk", nk) + kf("qCam", cam) + kf("qAb", ab) + kf("qSk", sk) + kf("qJa", ja(34)) + kf("qJb", ja(-30)) + kf("qMo", [(0, "transform:scale(0)"), (t(ROAR - .04), "transform:scale(0)"), (t(ROAR + .06), "transform:scale(1.15)"), (t(HUSH - .1), "transform:none"), (t(HUSH + .15), "transform:scale(0)")]) + ".qMo{transform:scale(0)}"
    css += kf("qEy", [(0, "opacity:1"), (t(DOWN + .1), "opacity:1"), (t(DOWN + .7), "opacity:0")]) + kf("qBs", [(0, "transform:scale(.25);opacity:.1"), (t(.2), "transform:scale(.25);opacity:.1" + EI), (t(.62), "transform:none;opacity:.35"), (t(DOWN - .3), "transform:none;opacity:.35"), (t(DOWN), "transform:scale(1.12,1.3);opacity:.42")])
    alive = t(2.95), t(STRIKE)
    css += kf("iNk", idle("rotate(2.6deg)", "rotate(-2deg)", 2.6, *alive)) + kf("iHd", idle("rotate(-5deg)", "rotate(3deg)", 1.9, *alive)) + kf("iAb", idle("rotate(2deg)", "rotate(-1.6deg)", 3.1, *alive)) + kf("iSk", idle("rotate(-8deg)", "rotate(1deg)", 1.4, *alive)) + kf("iLg", idle("translateX(-4px)", "translateX(3px)", 2.2, *alive))
    vb = lambda c, x, y: f".{c}{{transform-box:view-box;transform-origin:{x}px {y}px}}"
    css += vb("hBug", 890, 600) + vb("qCam", 640, 360) + vb("qNk", 690, 480) + vb("iNk", 690, 480) + vb("iHd", 540, 250) + vb("qAb", 1040, 480) + vb("iAb", 1040, 480) + vb("qSk", 570, 500) + vb("iSk", 570, 500) + vb("qMo", 480, 424) + vb("qJa", 466, 440) + vb("qJb", 496, 420) + vb("iLg", 900, 720) + vb("qBs", 900, 604)
    css += kf("qHa", [(0, "transform:scaleX(.2)")] + [q for k, h in enumerate(hits) for q in ((t(h), f"transform:scaleX({.2 + k * .2:.1f})"), (t(h + .3), f"transform:scaleX({.4 + k * .2:.1f})"))]) + ".qHa{transform-box:fill-box;transform-origin:0 0}"
    css += kf("hHp", [(0, "transform:none"), (t(.62), "transform:none"), (t(.8), "transform:scaleX(.62)"), (t(LENGTH), "transform:scaleX(.62)")]) + ".hp{animation:hHp " + str(LOOP) + "s linear infinite;transform-box:fill-box;transform-origin:0 0}"
    o += f'<g class="qCam">{arena()}<ellipse cx="900" cy="604" rx="330" ry="26" fill="#2a1420" opacity=".3" class="qBs"/><g class="hBug"><g transform="translate(890 604)">{bug()}</g></g>'
    # ---- companions leap, strike and return; each has its own move -------------
    home = {"Claude": (110, 560), "Codex": (232, 520), "Agy": (560, 640), "Muse": (690, 690)}
    leap = {"Claude": (470, -250), "Codex": (40, -30), "Agy": (60, -90), "Muse": (20, -40)}
    spot = {"Claude": (690, 330), "Codex": (700, 300), "Agy": (900, 250), "Muse": (860, 420)}
    col = {"Claude": "#ff9a5c", "Codex": "#8f8bff", "Agy": "#ffd24a", "Muse": "#3fb2ff"}
    fx, says = "", ""
    for i, (n_, at, say) in enumerate(BEATS):
        (x, y), (dx, dy), (sx, sy) = home[n_], leap[n_], spot[n_]
        spin = " rotate(-360deg)" if n_ == "Claude" else ""
        bx, br = ((-6, -16), (-34, -24), (-84, -22), (-96, -28))[i]
        blown = [(t(ROAR + .02), "transform:none" + EO), (t(ROAR + .22), f"transform:translate({bx}px,-46px) rotate({br * 1.5:g}deg)" + EI), (t(ROAR + .44), f"transform:translate({bx * 1.25:g}px,0) rotate({br}deg)")] + [(t(ROAR + .5 + k * .07), f"transform:translate({bx * 1.25 + (2.5 if k % 2 else -2.5):g}px,0) rotate({br + (3 if k % 2 else -3)}deg) scaleY(.93)") for k in range(9)] + [(t(HUSH + .1), f"transform:translate({bx * 1.25:g}px,0) rotate({br // 2}deg)" + IO), (t(2.95), "transform:none")]
        css += kf(f"hA{i}", [(0, "transform:none"), *blown, (t(at), "transform:none"), (t(at + .12), "transform:translateY(8px) scaleY(.86)" + EO), (t(at + .42), f"transform:translate({dx}px,{dy}px){spin}"), (t(at + .6), f"transform:translate({dx}px,{dy}px){spin}" + EI), (t(at + .92), "transform:translateY(4px) scaleY(.9)"), (t(at + 1.02), "transform:none")]) + f".hA{i}{{transform-box:fill-box;transform-origin:50% 100%}}"
        o += f'<ellipse cx="{x}" cy="{y}" rx="62" ry="9" fill="#120a18" opacity=".4"/><g class="hA{i}">{ai(n_, x, y, 1.25)}</g>'
        fx2 += dust(x - 50, x + 50, y + 4, t(at + .92), 2, .55, sand, 20 + i)
        ex, ey = x + dx + 50, y + dy - 60
        beam = {"Claude": "".join(P(f"M{620 + k * 34} {250 + k * 6}Q{720 + k * 22} {330 + k * 8} {700 + k * 26} {440 + k * 4}", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') for k, c, w in ((0, "#ff9a5c", 16), (1, "#fff", 9), (2, "#d97757", 13))),
                "Codex": poly([(ex, ey - 9), (sx + 40, sy - 34), (sx + 40, sy + 34), (ex, ey + 9)], "#7f8cff", 'opacity=".85"') + poly([(ex, ey - 4), (sx + 40, sy - 14), (sx + 40, sy + 14), (ex, ey + 4)], "#fff") + "".join(T(c, 400 + k * 92, 330 - k * 34, 40, "#fff", "m", 900) for k, c in enumerate((">_", "OK", ">_"))),
                "Agy": "".join(P(f"M{690 - k * 0} 620Q{900} {-40 + k * 60} 1110 620", "none", f'stroke="{c}" stroke-width="22" opacity=".85"') for k, c in enumerate(("#ff4b3e", "#f6b91a", "#22b860", "#3186ff"))) + "".join(P(f"M{780 + k * 60} {600 - k % 2 * 40}v-70m-14 16l14 -16l14 16", "none", 'stroke="#fff" stroke-width="7" stroke-linecap="round"') for k in range(5)),
                "Muse": P(f"M{ex} {ey}L770 520L760 400L850 470L850 330L930 420L950 290L1010 380", "none", 'stroke="#0a55f0" stroke-width="26" stroke-linejoin="round" stroke-linecap="round"') + P(f"M{ex} {ey}L770 520L760 400L850 470L850 330L930 420L950 290L1010 380", "none", 'stroke="#c8ecff" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"')}[n_]
        css += kf(f"hF{i}", [(0, "opacity:0"), (t(at + .38), "opacity:0"), (t(at + .42), "opacity:1"), (t(at + .72), "opacity:1"), (t(at + .86), "opacity:0")]) + f".hF{i}{{opacity:0}}"
        css += kf(f"hS{i}", [(0, "opacity:0"), (t(at - .02), "opacity:0"), (t(at + .06), "opacity:1"), (t(at + 1.12), "opacity:1"), (t(at + 1.2), "opacity:0")]) + f".hS{i}{{opacity:0}}"
        fx += f'<g class="hF{i}">{beam}{burst(sx, sy, 92, col[n_])}</g>'
        says += f'<g class="hS{i}">{line_of(say, n_)}</g>'
    o += fx2 + fx
    # ---- the hunter, seen from behind: step in, charge, one swing, freeze ------
    hx, hy, hs = 400, 712, .6
    body = [(0, "transform:none"), (t(ROAR), "transform:none" + EO), (t(ROAR + .14), "transform:translate(-26px,14px) scaleY(.93) rotate(-3deg)")] + [(t(ROAR + .2 + k * .06), f"transform:translate({-30 - k * .8 + (2 if k % 2 else -2):.1f}px,14px) scaleY(.925) rotate(-3deg)") for k in range(18)] + [(t(HUSH + .1), "transform:translate(-42px,10px) scaleY(.95) rotate(-2deg)" + IO), (t(2.95), "transform:none")]
    # heave it up, sink under the weight as it lands on the shoulder, tremble through the charge, then throw everything forward
    body += [(t(FINISH), "transform:none" + IO), (t(FINISH + .08), "transform:translateY(8px) scaleY(.96)" + EO), (t(FINISH + .24), "transform:translate(-4px,-6px) scaleY(1.01)" + EI), (t(FINISH + .36), "transform:translate(-12px,16px) scaleY(.92) rotate(-2deg)" + EO), (t(FINISH + .5), "transform:translate(-12px,8px) scaleY(.955) rotate(-2deg)")]
    body += [(t(FINISH + .56 + k * .05), f"transform:translate({-12 - k * .5 + (1 + k * .06) * (1 if k % 2 else -1):.1f}px,{8 + k * .3:.1f}px) scaleY({.955 - k * .001:.3f}) rotate({-2 - k * .12:.2f}deg)") for k in range(21)]
    body += [(t(SWING - .08), "transform:translate(-30px,18px) scaleY(.92) rotate(-6deg)"), (t(SWING), "transform:translate(-30px,18px) scaleY(.92) rotate(-6deg)" + EI), (t(STRIKE), "transform:translate(66px,-34px) rotate(4deg)"), (t(STRIKE + .14), "transform:translate(70px,-36px) rotate(4deg)" + EI), (t(SLAM), "transform:translate(84px,10px) scaleY(.91) rotate(4deg)"), (t(SLAM + .07), "transform:translate(84px,2px) scaleY(.96) rotate(2.4deg)"), (t(SLAM + .18), "transform:translate(84px,7px) scaleY(.94) rotate(3deg)")]
    css += kf("hH", body) + kf("qSd", [(0, "transform:none"), (t(SWING), "transform:none"), (t(STRIKE), "transform:translateX(66px)"), (t(SLAM), "transform:translateX(84px)")])
    css += f".hH{{transform-box:view-box;transform-origin:{hx}px {hy}px}}"
    # The great sword is out from the start. Two rigs share the work: "a" holds it upright before her, so her back hides the hands;
    # "b" carries it on the shoulder and brings it down, on our side of her. They swap while the sword passes over her head.
    # In both the right hand leads along a path and the left holds the haft 54 further back; the arms are solved from shoulder to
    # elbow to hand, so neither hand can ever leave the haft. Angles: 0 points down, 90 left, 180 up, 270 right
    BACK, SR, SL, SWAP = 54, (56, -500), (-56, -500), FINISH + .2
    held = [(0, 172, 20, -410), (.62, 172, 20, -410), (.7, 176, 12, -406), (.9, 172, 20, -410), (ROAR - .06, 169, 20, -412), (ROAR + .08, 190, 34, -428)]
    held += [(ROAR + .14 + k * .06, 189 + (.9 if k % 2 else -.9), 34, -428) for k in range(18)] + [(HUSH, 189, 34, -428), (2.95, 172, 20, -410)]
    held += [(3.3 + k * .8, 173.4 if k % 2 else 171, 14, -411 + (3 if k % 2 else -1)) for k in range(6)] + [(FINISH, 172, 20, -410), (FINISH + .08, 175, 12, -406), (SWAP, 135, 40, -540)]
    swung = [(SWAP, 135, 40, -540), (FINISH + .36, 50, 36, -546), (FINISH + .44, 61, 36, -556), (FINISH + .52, 58, 36, -551)] + [(FINISH + .56 + k * .05, 58 - k * .2 + (.5 if k % 2 else -.5), 36, -551 + k * .3) for k in range(21)]
    swung += [(SWING - .08, 44, 30, -540), (SWING, 44, 30, -540), (SWING + .05, 84, 34, -562), (SWING + .09, 146, 60, -594), (SWING + .13, 206, 112, -590), (STRIKE, 256, 150, -512), (STRIKE + .14, 259, 150, -506), (STRIKE + .2, 274, 146, -460), (SLAM, 294, 122, -385), (SLAM + .06, 289, 126, -396), (SLAM + .16, 292, 123, -388)]
    def rig(k, path, side):
        """keyframes for the sword and both arms along a path; side: which way each elbow bends, 1 is clockwise"""
        fine, sw, arms_ = [], [], {q: [] for q in "RrLl"}
        for (a0, *p0), (a1, *p1) in zip(path, path[1:]):  # short steps, since joints do not move in straight lines between keys
            n_ = max(1, min(6, math.ceil(max(abs(p1[0] - p0[0]) / 9, math.dist(p0[1:], p1[1:]) / 16)))); fine += [(a0 + (a1 - a0) * q / n_, *(u + (v - u) * q / n_ for u, v in zip(p0, p1))) for q in range(n_)]
        for s_, a, x, y in fine + [path[-1]]:
            c = math.radians(a); sw.append((t(s_), f"transform:translate({x:.1f}px,{y:.1f}px) rotate({a:.1f}deg)"))
            for q, S, hx_, hy_ in (("R", SR, x, y), ("L", SL, x + BACK * math.sin(c), y - BACK * math.cos(c))):
                dx, dy = hx_ - S[0], hy_ - S[1]; d = math.hypot(dx, dy)
                assert d <= 2 * REACH_, (k, q, s_, d)
                e_ = side[q] * math.degrees(math.acos(d / (2 * REACH_))); u = math.degrees(math.atan2(-dx, dy)) + e_
                if arms_[q]: u += 360 * round((arms_[q][-1][1] - u) / 360)
                arms_[q].append((t(s_), u)); arms_[q.lower()].append((t(s_), -2 * e_))
        turn = lambda v: [(0, f"transform:rotate({v[0][1]:.1f}deg)")] * (v[0][0] > 0) + [(a, f"transform:rotate({b:.1f}deg)") for a, b in v]
        names = [f"q{k}S"] + [f"q{k}{q}" for q in ("Ru", "Rf", "Lu", "Lf")]
        out = kf(names[0], [(0, sw[0][1])] * (sw[0][0] > 0) + sw) + "".join(kf(n_, turn(arms_[q])) for n_, q in zip(names[1:], "RrLl")) + ",".join("." + n_ for n_ in names) + "{transform-box:view-box;transform-origin:0 0}"
        limb = lambda q, S: f'<g transform="translate({S[0]} {S[1]})"><g class="q{k}{q}u"><g transform="translate(0 {REACH_})"><g class="q{k}{q}f">{fore()}</g></g>{upper(q == "R")}</g></g>'
        sword = f'<g class="q{k}S"><g transform="translate(0 {364 - BACK - 22}) scale(-1 1)"><use href="#wAx"/></g>{fist(0)}{fist(-BACK)}</g>'
        return out, limb("L", SL), limb("R", SR), sword
    ca, la, ra, sa = rig("a", held, {"R": -1, "L": 1}); cb, lb, rb, sb = rig("b", swung, {"R": 1, "L": 1}); css += ca + cb
    for c, on in (("hX", 0), ("hY", 1)):
        a, b = ("visible", "hidden") if on else ("hidden", "visible")
        css += kf(c, [(0, f"visibility:{b}"), (t(SWAP), f"visibility:{b}"), (t(SWAP + .01), f"visibility:{a}")])
    css += ".hY{visibility:hidden}"
    # strength gathering: a glow that deepens from yellow to red, sparks drawn upward, a flash at each step
    glow = "".join(f'<radialGradient id="qC{k}"><stop offset="0" stop-color="{c}" stop-opacity=".95"/><stop offset=".45" stop-color="{c}" stop-opacity=".5"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><ellipse cx="0" cy="-400" rx="{300 + k * 45}" ry="{420 + k * 45}" fill="url(#qC{k})" class="qC{k}"/>' for k, c in enumerate(("#ffe27a", "#ff9a34", "#ff3a1e")))
    for k, c in enumerate(CHARGE):
        end_ = CHARGE[k + 1] if k < 2 else STRIKE
        css += kf(f"qC{k}", [(0, "opacity:0"), (t(c - .02), "opacity:0"), (t(c + .04), "opacity:1"), (t(c + .2), "opacity:.6"), (t(end_), "opacity:.6"), (t(end_ + .06), "opacity:0")]) + f".qC{k}{{opacity:0}}"
    css += kf("qCs", [(0, "opacity:0"), (t(CHARGE[0]), "opacity:0"), (t(CHARGE[0] + .05), "opacity:1"), (t(SWING), "opacity:1"), (t(SWING + .08), "opacity:0")]) + ".qCs{opacity:0}@keyframes qCu{0%{opacity:0;transform:translateY(90px)}30%{opacity:1}100%{opacity:0;transform:translateY(-190px)}}.qCs path{animation:qCu .6s linear infinite}"
    glow += '<g class="qCs">' + "".join(P(f"M{x} {y}v-{h}", "none", f'stroke="{c}" stroke-width="7" stroke-linecap="round" style="animation-delay:-{d}s"') for x, y, h, c, d in ((-190, -200, 70, "#ffd25a", .1), (-130, -90, 50, "#ff8a3c", .34), (-96, -330, 60, "#fff0b0", .5), (112, -110, 70, "#ffd25a", .22), (150, -300, 54, "#ff8a3c", .42), (196, -170, 64, "#fff0b0", .04), (-214, -420, 48, "#ff8a3c", .27), (206, -430, 50, "#ffd25a", .55))) + "</g>"
    # the trail the blade tip leaves, drawn in the shoulder's frame
    arc = lambda a0, a1, r0, r1: [(round(-r * math.sin(math.radians(a)), 1), round(r * math.cos(math.radians(a)), 1)) for a, r in [(a0 + (a1 - a0) * k / 16, r0) for k in range(17)] + [(a1 - (a1 - a0) * k / 16, r1 - (r1 - r0 * .99) * (k / 16) ** 1.6) for k in range(17)]]
    blade = lambda a0, a1: poly(arc(a0, a1, 668, 420 + (a1 - a0) * 2), "#fff", 'opacity=".92"') + poly(arc(a0 + 14, a1, 644, 490 + (a1 - a0) * 1.4), "#ffd0a0", 'opacity=".9"') + P("M" + "L".join(f"{x:g} {y:g}" for x, y in arc(a0, a1, 668, 668)[:17]), "none", 'stroke="#9fd8c4" stroke-width="10" stroke-linecap="round"')
    css += kf("qT", [(0, "opacity:0"), (t(STRIKE - .015), "opacity:0"), (t(STRIKE), "opacity:1"), (t(STRIKE + .14), "opacity:1"), (t(SLAM), "opacity:0")]) + kf("qT3", [(0, "opacity:0"), (t(SLAM - .03), "opacity:0"), (t(SLAM), "opacity:1"), (t(SLAM + .3), "opacity:0")]) + kf("qT2", [(0, "opacity:0"), (t(SWING + .11), "opacity:0"), (t(SWING + .12), "opacity:1"), (t(STRIKE - .015), "opacity:1"), (t(STRIKE), "opacity:0")]) + ".qT,.qT2,.qT3{opacity:0}"
    trail = f'<g class="qT2">{blade(118, 208)}</g><g class="qT">{blade(174, 256)}</g><g class="qT3">{blade(248, 290)}</g>'
    glint = lambda r: P(f"M0 {-r}L{r * .18:.1f} {-r * .18:.1f}L{r} 0L{r * .18:.1f} {r * .18:.1f}L0 {r}L{-r * .18:.1f} {r * .18:.1f}L{-r} 0L{-r * .18:.1f} {-r * .18:.1f}Z", "#fff6c0") + f'<circle r="{r * .3:.0f}" fill="#ffb03c" opacity=".8"/>'
    gl = "".join(f'<g transform="translate({x} {y})">{shots("qG", t(w), glint(z))}</g>' for x, y, w, z in ((70, -560, CHARGE[0], 90), (70, -560, CHARGE[1], 130), (70, -560, CHARGE[2], 190), (-290, -330, CHARGE[2] + .06, 120)))
    at = lambda body: f'<g transform="translate({hx} {hy}) scale({hs})">{body}</g>'
    behind = at(glow + f'<g class="hX">{sa}{la}{ra}</g><g class="hY">{lb}</g>')
    drawn = at(f'<g class="hY"><g transform="translate(130 -500)">{trail}</g>{rb}{sb}</g>{gl}')
    css += kf("hW", [(0, "opacity:0"), (t(STRIKE - .01), "opacity:0"), (t(STRIKE), "opacity:.42"), (t(STRIKE + .14), "opacity:.3"), (t(STRIKE + .3), "opacity:0")]) + ".hW{opacity:0}"
    css += kf("hC", [(0, "opacity:0;transform:scale(.3)"), (t(STRIKE - .01), "opacity:0;transform:scale(.3)"), (t(STRIKE + .03), "opacity:1;transform:none"), (t(STRIKE + .15), "opacity:1;transform:scale(1.08)"), (t(STRIKE + .4), "opacity:0;transform:scale(1.3)")]) + ".hC{opacity:0;transform-box:fill-box;transform-origin:50% 50%}"
    spark = burst(880, 330, 150, "#ff5a3c") + "".join(P(f"M{880 + 60 * math.cos(a):.0f} {330 + 60 * math.sin(a):.0f}L{880 + 210 * math.cos(a):.0f} {330 + 210 * math.sin(a):.0f}", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') for a, c, w in ((-.5, "#fff", 12), (.4, "#ffd24a", 9), (2.4, "#fff", 10), (3.6, "#ffd24a", 8), (1.3, "#fff", 7), (4.5, "#fff", 9)))
    # the ground gives way where the blade lands
    css += kf("qK", [(0, "opacity:0;transform:scale(.3)"), (t(SLAM - .01), "opacity:0;transform:scale(.3)" + EO), (t(SLAM + .07), "opacity:1;transform:none"), (t(LENGTH), "opacity:1;transform:none")]) + ".qK{opacity:0;transform-box:view-box;transform-origin:806px 694px}"
    quake = '<g class="qK">' + "".join(P(f"M806 694L{806 + a} {694 + b}L{806 + c} {694 + d}L{806 + a + 8} {694 + b + 7}Z", "#2a1420", 'opacity=".7"') for a, b, c, d in ((-60, -8, -140, 4), (-44, 12, -104, 26), (58, -12, 150, -16), (64, 6, 170, 14), (20, 14, 52, 28), (-16, -14, -40, -26))) + "</g>" + dust(660, 960, 704, t(SLAM), 7, 1.35, sand, 9)
    o += R(-40, -40, 1360, 800, "#fff", 'class="hW"') + f'<ellipse cx="{hx}" cy="706" rx="150" ry="14" fill="#120a18" opacity=".5" class="qSd"/><g class="hC">{spark}</g><g class="hH">{behind}{hunter(hx, hy, hs, lib=True, blade="", arm=lambda a: "")}{drawn}</g>{quake}</g>'
    css += kf("hE", [(0, "opacity:0"), (t(STRIKE + .5), "opacity:0"), (t(STRIKE + .65), "opacity:1"), (t(LENGTH), "opacity:1"), (t(LENGTH + .1), "opacity:0")]) + ".hE{opacity:0}"
    css += kf("hN", [(0, "opacity:0;transform:translateX(-60px)"), (t(ROAR + .1), "opacity:0;transform:translateX(-60px)" + EO), (t(ROAR + .3), "opacity:1;transform:none"), (t(2.95), "opacity:1;transform:none"), (t(3.15), "opacity:0;transform:none")]) + ".hN{opacity:0}"
    # lines that rush in on the mouth, two drawings swapped fast, over a darkened frame
    css += kf("qRo", [(0, "visibility:hidden;opacity:0"), (t(ROAR + .02), "visibility:hidden;opacity:0"), (t(ROAR + .03), "visibility:visible;opacity:1"), (t(HUSH - .35), "visibility:visible;opacity:1"), (t(HUSH), "visibility:visible;opacity:0"), (t(HUSH + .01), "visibility:hidden;opacity:0")]) + ".qRo{visibility:hidden}@keyframes qLa{0%,49.9%{opacity:1}50%,100%{opacity:0}}.qLa,.qLb{animation:qLa .24s infinite}.qLb{animation-delay:-.12s}"
    rush = ""
    for v in (0, 1):
        rnd = random.Random(40 + v); g = {"#160510": "", "#fff4dc": ""}
        for k in range(54):
            a = (k + rnd.uniform(.1, .9)) * math.pi / 27; h = rnd.uniform(.007, .026); q = rnd.uniform(.78, 1.12)
            tip = (640 + 400 * q * math.cos(a), 372 + 285 * q * math.sin(a)); g["#fff4dc" if k % 3 == 0 else "#160510"] += f"M{tip[0]:.0f} {tip[1]:.0f}L" + "L".join(f"{640 + 900 * math.cos(a + e):.0f} {372 + 900 * math.sin(a + e):.0f}" for e in (-h, h)) + "Z"
        rush += f'<g class="qL{"ab"[v]}">' + "".join(P(d, c, 'opacity=".6"') for c, d in g.items()) + "</g>"
    o += '<radialGradient id="qRg" cx=".5" cy=".5" r=".72"><stop offset=".45" stop-color="#1c0410" stop-opacity="0"/><stop offset="1" stop-color="#1c0410" stop-opacity=".8"/></radialGradient><g class="qRo">' + R(0, 0, 1280, 720, "url(#qRg)") + rush + "</g>"
    css += kf("qRf", [(0, "opacity:0"), (t(ROAR + .02), "opacity:0"), (t(ROAR + .04), "opacity:.75"), (t(ROAR + .2), "opacity:0")]) + ".qRf{opacity:0}"
    o += R(0, 0, 1280, 720, "#fff2e0", 'class="qRf"')
    o += says + hud(D["name"])
    name = D["opening"]["monster"]
    o += '<g class="hN">' + band(232, 104, 372, 76, "#7a0f14", 4, 9, 9) + R(250, 113, 336, 2.4, "#f2c23c") + R(250, 169, 336, 2.4, "#f2c23c") + T(name, 418, 157, 44, "#fff6e0", "m", 900, 3, maxw=316) + "</g>"
    return css, o + f'<g class="hE">{line_of("目的を達成しました！", None)}</g>'


def line_of(s, n):
    """battle caption"""
    w = 440
    return R(640 - w / 2, 82, w, 50, "#0a0812", 'opacity=".86" rx="4"') + R(640 - w / 2 + 8, 126, w - 16, 2, "#e8b93a") + (ai(n, 640 - w / 2 + 40, 122, .42) if n else "") + T(s, 640 + (22 if n else 0), 117, 27, "#fff", "m", 800, 1, maxw=w - 110)
