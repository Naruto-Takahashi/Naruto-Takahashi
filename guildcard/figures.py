"""Characters: pixel hunter and companions, plus the felt-and-paper dancers behind the card."""
from draw import *

class Look(dict):
    'a companion without its own drawing borrows the first one'
    def __missing__(s,k):return next(iter(s.values()))
FACE=Look({'Claude':['.1........1.','131......131','133111111331','111111111111','112211112211','112411114211','111113311111','.1111331111.','..11111111..','...111111...'],
'Codex':['11........11','131111111131','111111111111','144444444441','144224422441','144224422441','144444444441','111113311111','111111111111','.1111111111.'],
'Agy':['.....11.....','....1331....','..11111111..','.1111111111.','112211112211','112411114211','111111111111','.1113333111.','..11.11.11..','..1......1..'],
'Muse':['..11....11..','.1331111331.','.1111111111.','111111111111','111111111111','114441144411','111111111111','115113311511','.1111111111.','..11111111..']})
FC=Look({'Claude':'#e0764a','Codex':'#3f8f86','Agy':'#3c74e0','Muse':'#c79a1e'})
def face(n,x,y,u=2.7):
    c=FC[n];p={'1':c,'2':'#fffaf0','3':mix(c,'#ffe9cf',.62),'4':'#17120e','5':'#ff9d8a'}
    return grid(FACE[n],x,y,u,lambda v,i,j:p[v] if v!='1' or j<7 else mix(c,'#1a0f0a',.18))


# ---- little figures -------------------------------------------------------
BODY2 = (["..44....44..", "...111111...", "..11311311..", "..11111111..", "...111111...", "..11....11..", ".11......11."],
         ["..44....44..", "...111111...", "..11311311..", "..11111111..", "...111111...", "....1111....", "....11.11..."])


def otomo(n, x, y, u, step_=None):
    """companion with a body; step_=None stands still, otherwise two running frames"""
    c = FC[n]
    pal = {"1": mix(c, "#1a0f0a", .22), "3": mix(c, "#ffe9cf", .5), "4": "#c8342c"}
    legs = lambda k: grid(BODY2[k], x, y + 9 * u, u, lambda v, i, j: pal[v])
    b = legs(1) if step_ is None else f'<g class="fa">{legs(0)}</g><g class="fb">{legs(1)}</g>'
    return b + face(n, x, y, u)


HUNT = ["......hhhhh......", ".....hhHhhhh.....", "....hhHhhhhhh....", "....hhhdddddh....", "....hhddsssdd....", "....hhdskskd.....", ".....hhsssss.....", "...rrrrrrrrr.....",
        ".rrrraaAaaa......", "rr..aaaAaaaaa....", "r...aaaAaaa.gg...", "....bbbybbb.g....", "....aaaaaaa......", "...aaAaaaaaa....."]
LEGA, LEGB = ["...lll..lll......", "..ll......ll.....", ".oo.......ooo...."], ["....llllll.......", ".....llll........", ".....oo.oo......."]
HP = dict(h="#2f6f73", H="#4f9b99", d="#173a40", s="#f0c39a", k="#1a1210", r="#d2332b", a="#6b4a8f", A="#9a78c0", b="#3a2417", y="#f2c637", g="#c9a06a", l="#33405e", o="#24180f")


def blade(x, y, u):
    """long sword across the back, hilt over the shoulder"""
    o = ""
    for back in (1, 0):
        for k in range(24):
            a, b = x + (17 - k * .92) * u, y + (2 + k * .72) * u
            c = "#0b0a10" if back else "#f2c637" if k in (5, 6) else ("#e9dcae" if k % 2 else "#b8892c") if k < 5 else "#d8b23c" if k == 23 else "#6f8be0" if k % 5 == 0 else "#2a3f8c"
            o += R(a - .5 * u, b - .5 * u, u * 2.6, u * 2.6, c) if back else R(a, b, u * 1.6, u * 1.6, c)
    return o


def hunter(x, y, u, run=True):
    g = lambda l: grid(HUNT + l, x, y, u, lambda v, i, j: HP[v])
    return blade(x, y, u) + (f'<g class="fa">{g(LEGA)}</g><g class="fb">{g(LEGB)}</g>' if run else g(LEGB))


# ---- paper dancers ---------------------------------------------------------
def pom(x, y, r, f, n=9):
    """fluffy ball"""
    return f'<circle cx="{x}" cy="{y}" r="{r * .86:.1f}" fill="{f}"/>' + "".join(f'<circle cx="{x + r * .74 * math.cos(k * 2 * math.pi / n):.1f}" cy="{y + r * .74 * math.sin(k * 2 * math.pi / n):.1f}" r="{r * .36:.1f}" fill="{f}"/>' for k in range(n))


def curlmark(x, y, r, f):
    return P(f"M{x - r} {y}a{r} {r} 0 1 1 {r} {r}a{r * .55:.1f} {r * .55:.1f} 0 1 1 {r * .2:.1f} {-r:.1f}", "none", f'stroke="{f}" stroke-width="2.2" stroke-linecap="round"')


def dancer(x, y, s=1, flip=1, cls=""):
    """black poodle dancing on two legs"""
    K, H = "#302c35", "#57505f"
    o = P("M-14 40L-34 74M12 40L36 66", "none", f'stroke="{K}" stroke-width="15" stroke-linecap="round"') + pom(-35, 78, 13, K, 7) + pom(39, 70, 13, K, 7)
    o += P("M26 24Q44 20 50 2", "none", f'stroke="{K}" stroke-width="7" stroke-linecap="round"') + pom(51, -3, 11, K, 7)
    o += P("M-16 -4L-50 -30M16 -4L48 -34", "none", f'stroke="{K}" stroke-width="12" stroke-linecap="round"') + pom(-54, -34, 11, K, 7) + pom(52, -38, 11, K, 7)
    o += f'<ellipse cx="0" cy="20" rx="25" ry="34" fill="{K}"/>' + curlmark(-8, 26, 7, H) + curlmark(9, 38, 6, H) + curlmark(8, 12, 5, H)
    o += pom(-31, -44, 16, K, 8) + pom(31, -44, 16, K, 8) + f'<ellipse cx="0" cy="-48" rx="29" ry="27" fill="{K}"/>' + pom(0, -74, 20, K, 9) + curlmark(-6, -76, 7, H) + curlmark(9, -70, 5, H) + curlmark(-32, -42, 6, H) + curlmark(32, -42, 6, H)
    o += f'<ellipse cx="0" cy="-36" rx="17" ry="13" fill="#b08a68"/>' + P("M-6 -44h12l-6 7z", "#120f14") + P("M-9 -33q9 13 18 0z", "#d8343c") + '<circle cx="-12" cy="-54" r="5.4" fill="#fffaf0"/><circle cx="12" cy="-54" r="5.4" fill="#fffaf0"/><circle cx="-11" cy="-53" r="2.8" fill="#120f14"/><circle cx="13" cy="-53" r="2.8" fill="#120f14"/>'
    o += P("M-24 -18Q0 -6 24 -18L22 -9Q0 3 -22 -9Z", "#d8202a") + P("M-6 -8L-14 12L2 6Z", "#b0141e") + '<circle cx="4" cy="-4" r="5" fill="#f2b81c"/>'
    return f'<g transform="translate({x} {y})"><g class="{cls}"><g transform="scale({s * flip} {s})" filter="url(#sh)">{o}</g></g></g>'


def cub(x, y, s, n, kind, wave=1, extra=""):
    """round paper companion; kind: cat | box | fin | bear"""
    c = FC[n]; L, K = mix(c, "#fff3dc", .55), mix(c, "#1a0f0a", .3)
    o = P(f"M{-30} 34L{-66} 6M30 34L{70 * wave} -22", "none", f'stroke="{c}" stroke-width="19" stroke-linecap="round"') + f'<circle cx="{74 * wave}" cy="-26" r="15" fill="{K}"/><circle cx="{74 * wave}" cy="-23" r="5.4" fill="#ffd2c0"/>' + "".join(f'<circle cx="{74 * wave + a}" cy="{-33 + abs(a) * .3:.1f}" r="3" fill="#ffd2c0"/>' for a in (-7, 0, 7))
    o += P("M-14 80V104M14 80V104", "none", f'stroke="{K}" stroke-width="17" stroke-linecap="round"') + f'<ellipse cx="0" cy="54" rx="40" ry="42" fill="{c}"/><ellipse cx="0" cy="60" rx="25" ry="29" fill="{L}"/>'
    o += {"cat": P("M-44 -34L-40 -78L-12 -56ZM44 -34L40 -78L12 -56Z", c) + P("M-37 -48L-35 -67L-22 -56ZM37 -48L35 -67L22 -56Z", "#ffc7ae"), "box": P("M-40 -40V-76h16v24ZM40 -40V-76h-16v24Z", K), "fin": P("M-12 -56L0 -92L12 -56Z", K) + P("M-46 -20L-70 -30L-48 -2ZM46 -20L70 -30L48 -2Z", K), "bear": f'<circle cx="-34" cy="-54" r="15" fill="{c}"/><circle cx="34" cy="-54" r="15" fill="{c}"/><circle cx="-34" cy="-54" r="7" fill="{L}"/><circle cx="34" cy="-54" r="7" fill="{L}"/>'}[kind]
    o += (R(-48, -62, 96, 74, c, 'rx="16"') if kind == "box" else f'<ellipse cx="0" cy="-24" rx="50" ry="40" fill="{c}"/>')
    if kind == "box": o += R(-38, -46, 76, 34, "#17120e", 'rx="8"') + R(-24, -37, 13, 16, "#fffaf0") + R(11, -37, 13, 16, "#fffaf0") + P("M-9 -2h18", "none", 'stroke="#17120e" stroke-width="4"')
    elif kind == "bear": o += P("M-30 -28q9 -10 18 0M12 -28q9 -10 18 0", "none", 'stroke="#17120e" stroke-width="4.4" stroke-linecap="round"') + f'<ellipse cx="0" cy="-10" rx="16" ry="12" fill="{L}"/>' + P("M-5 -16h10l-5 6z", "#17120e") + P("M-8 -6q8 12 16 0z", "#c8342c") + '<circle cx="-33" cy="-12" r="7" fill="#ff9d8a"/><circle cx="33" cy="-12" r="7" fill="#ff9d8a"/>'
    else: o += '<circle cx="-20" cy="-28" r="8.4" fill="#fffaf0"/><circle cx="20" cy="-28" r="8.4" fill="#fffaf0"/><circle cx="-18" cy="-27" r="4.4" fill="#17120e"/><circle cx="22" cy="-27" r="4.4" fill="#17120e"/>' + P("M-5 -14h10l-5 6z", "#17120e") + P("M-11 -7q11 15 22 0z", "#c8342c")
    return f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh)">{o}{extra}</g>'


HAT = P("M-30 -56Q-52 -84 -26 -96Q-20 -120 0 -112Q22 -120 28 -96Q52 -84 30 -56Z", "#fbf6ea") + P("M-30 -60h60v12h-60z", "#e6dcc6")
SCARF = P("M-34 8Q0 26 34 8L30 20Q0 34 -30 20Z", "#8c2a1c") + P("M0 22L-16 48L0 40L16 48Z", "#a8382a")


def paper_hunter(x, y, s=1):
    """the pixel hunter again, cut from felt; origin at the feet, about 640 tall"""
    T1, T2, T3, V1, V2, V3, N, BR, G, SK = "#2f6f73", "#4f9b99", "#173a40", "#6b4a8f", "#8f6db3", "#4d3270", "#33405e", "#3a2417", "#e8b93a", "#f0c39a"
    g = lambda b: f'<g filter="url(#sh)">{b}</g>'
    line = lambda d, c, w: P(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
    # long sword across the back
    o = '<g transform="translate(0 -330) rotate(41)">' + g(P("M-15 -96H15V330Q14 372 -8 402Q-16 372 -15 330Z", "#26397f") + P("M6 -96H15V330Q14 372 -8 402Q6 366 6 330Z", "#d8b23c") + "".join(P(f"M-9 {-70 + k * 52}l9 13l-9 13", "none", 'stroke="#6f8be0" stroke-width="4"') for k in range(8))) + g(R(-34, -112, 68, 18, G, 'rx="7"')) + g(R(-13, -268, 26, 158, "#e9dcae", 'rx="8"') + "".join(P(f"M-13 {-256 + k * 24}L13 {-240 + k * 24}V{-230 + k * 24}L-13 {-246 + k * 24}Z", "#b8892c") for k in range(6)) + R(-16, -280, 32, 16, G, 'rx="6"')) + "</g>"
    # legs and boots
    for d in (-1, 1): o += g(P(f"M{d * 8} -262H{d * 84}L{d * 90} -92H{d * 26}Z", N)) + g(P(f"M{d * 20} -124H{d * 98}V-34Q{d * 122} -30 {d * 124} 0H{d * 20}Z", BR) + R(min(d * 20, d * 98), -132, 78, 20, "#8a5a34", 'rx="6"') + "".join(R(min(d * 20, d * 98), -88 + k * 30, 78, 8, "#6b4426") for k in range(2)) + f'<circle cx="{d * 60}" cy="-84" r="7" fill="{G}"/>' + R(min(d * 20, d * 124), -10, 104, 10, "#1c110a", 'rx="4"'))
    # tunic
    o += g(P("M-70 -330H70L122 -208L84 -220L62 -196L30 -214L0 -188L-30 -214L-62 -196L-84 -220L-122 -208Z", V3)) + g(P("M-66 -340H66L98 -236Q0 -206 -98 -236Z", V1) + P("M-24 -340H24L34 -221Q0 -217 -34 -221Z", V2) + line("M-94 -246Q0 -218 94 -246", G, 5))
    o += g(P("M-78 -458Q0 -486 78 -458L72 -322H-72Z", V1) + P("M-20 -470H20V-322H-20Z", V2) + line("M-52 -380h20v-20h-12v10M52 -380h-20v-20h12v10", G, 4))
    # arms: one on the hip, one raised
    o += g(line("M-80 -438L-138 -374L-88 -318", V1, 40) + line("M-124 -358L-92 -322", BR, 34) + f'<circle cx="-82" cy="-314" r="20" fill="{SK}"/>') + g(line("M80 -438L144 -404L160 -476", V1, 40) + line("M155 -448L161 -484", BR, 36) + f'<circle cx="165" cy="-512" r="22" fill="{SK}"/>' + "".join(line(f"M{165 + a} -524L{165 + b} {-548 + abs(a) * .5:.0f}", SK, 11) for a, b in ((-14, -20), (-5, -7), (5, 6), (14, 19))))
    o += g(f'<circle cx="-76" cy="-440" r="30" fill="{T1}"/><circle cx="76" cy="-440" r="30" fill="{T1}"/>' + curlmark(-76, -442, 13, T2) + curlmark(76, -442, 13, T2))
    o += g(R(-76, -346, 152, 28, BR, 'rx="5"') + R(-19, -352, 38, 40, G, 'rx="6"') + R(-9, -342, 18, 20, BR, 'rx="3"') + R(-70, -330, 34, 36, "#8a5a34", 'rx="6"') + R(38, -330, 34, 36, "#8a5a34", 'rx="6"'))
    # hood, face, goggles
    o += g(P("M0 -668Q112 -664 112 -552Q112 -486 74 -456H-74Q-112 -486 -112 -552Q-112 -664 0 -668Z", T1) + line("M-88 -590Q-74 -644 -22 -654", T2, 11)) + P("M0 -612Q78 -606 78 -540Q78 -482 44 -462H-44Q-78 -482 -78 -540Q-78 -606 0 -612Z", T3)
    o += f'<ellipse cx="0" cy="-530" rx="62" ry="58" fill="{SK}"/>' + P("M-66 -544Q-62 -604 0 -602Q62 -604 66 -544L48 -566L34 -540L14 -568L-6 -538L-24 -566L-46 -536Z", "#2a2026")
    o += '<ellipse cx="-24" cy="-522" rx="7" ry="11" fill="#1a1210"/><ellipse cx="24" cy="-522" rx="7" ry="11" fill="#1a1210"/><circle cx="-22" cy="-526" r="2.6" fill="#fff"/><circle cx="26" cy="-526" r="2.6" fill="#fff"/>' + line("M-11 -498Q0 -487 11 -498", "#a8483a", 4.4) + '<circle cx="-40" cy="-505" r="8" fill="#ee9a80"/><circle cx="40" cy="-505" r="8" fill="#ee9a80"/>'
    o += g(R(-106, -624, 212, 15, BR, 'rx="6"') + "".join(f'<circle cx="{d * 34}" cy="-616" r="28" fill="{G}"/><circle cx="{d * 34}" cy="-616" r="20" fill="#8fdcea"/>' for d in (-1, 1)) + line("M-30 -626l-11 10l11 10M30 -626l11 10l-11 10", "#17404c", 5))
    o += g(P("M-60 -478L-196 -432L-250 -462L-234 -410L-270 -384L-180 -386L-58 -440Z", "#b0221e")) + g(P("M-86 -486Q0 -448 86 -486L82 -444Q0 -404 -82 -444Z", "#d2332b") + line("M-66 -462Q0 -432 60 -460", "#ee6a58", 5))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def backdrop(cover=False):
    """friends behind the card; most of it is hidden until the cover page"""
    o = '<style>@keyframes dn{0%,49%{transform:rotate(-5deg)}50%,100%{transform:rotate(6deg)}}.dn{animation:dn .9s infinite}.dm{animation-delay:-.45s}@media(prefers-reduced-motion:reduce){.dn{animation:none}}</style>'
    # a hill-sized paper beast, painted with spirals
    o += '<g filter="url(#sh)">' + P("M66 188L82 128L70 92L104 104L122 78L146 100L182 80L188 112L226 104L214 140L236 190Q150 204 66 188Z", "#d9ac22") + "".join(P(f"M{x} {y}h{w}v{-h}h{-w + 9}v{h - 9}h{w - 20}", "none", 'stroke="#b0821a" stroke-width="5"') for x, y, w, h in ((96, 164, 34, 26), (176, 164, 34, 26), (134, 142, 32, 24))) + "</g>"
    o += cub(214, 236, .74, "Codex", "box", -1) + cub(926, 196, 1.5, "Muse", "bear", 1, HAT + SCARF)
    o += dancer(118, 316, .98, 1, "dn") + dancer(1160, 318, .98, -1, "dn dm")
    if cover: o += cub(286, 474, 1.2, "Claude", "cat", -1, SCARF) + cub(980, 506, 1.2, "Agy", "fin", 1)
    return o + '<ellipse cx="640" cy="704" rx="210" ry="16" fill="#0c3a10" opacity=".5"/>' + paper_hunter(640, 706, 1.0 if cover else 1.03)
