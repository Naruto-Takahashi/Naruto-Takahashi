"""The smithy: what the bug left behind becomes a golden great sword. Times are seconds after the scene starts."""
import re
from figures import *

ASK, YES = 1.9, 2.95  # the smith asks; the answer
BLOWS = (3.35, 3.8, 4.25)  # the hammer
DONE = BLOWS[-1] + .06
WEAR = 6.35  # the new sword goes on her back
PARTS = (("閣螳螂の金殻", 5, "#e8b424"), ("閣螳螂の紫藍殻", 4, "#8a5ad8"), ("閣螳螂の香液", 3, "#9cc83c"), ("コーヒー", 3, "#8a5630"))


def shop():
    """back wall of planks with tools on it, a furnace, an anvil on the bench"""
    rnd = random.Random(12); n = world.NIGHT
    o = R(0, 0, 1280, 720, "#1b2226" if n else "#2a3234")
    for k in range(17):
        x = k * 78 - 10; o += R(x, 0, 74, 500, mix("#2b3133" if n else "#39413f", "#4a4338", rnd.random() * .6)) + "".join(P(f"M{x + rnd.randint(8, 66)} {rnd.randint(0, 300)}v{rnd.randint(60, 190)}", "none", 'stroke="#171c1e" stroke-width="2" opacity=".5"') for _ in range(3))
    o += R(0, 96, 1280, 20, "#1a1512") + R(0, 96, 1280, 5, "#6b5038")
    # blades, a shield and tongs hung from the beam
    for x, h in ((486, 190), (534, 230), (812, 200)): o += R(x - 3, 112, 6, 30, "#3a2a1c") + poly([(x - 14, 142), (x + 14, 142), (x + 11, 112 + h - 40), (x, 112 + h), (x - 11, 112 + h - 40)], "#59666c") + poly([(x, 142), (x + 14, 142), (x + 11, 112 + h - 40), (x, 112 + h)], "#7f8f95")
    o += '<circle cx="1180" cy="210" r="66" fill="#241a14"/><circle cx="1180" cy="210" r="58" fill="#5d4a36"/><circle cx="1180" cy="210" r="40" fill="none" stroke="#3a2c20" stroke-width="7"/><circle cx="1180" cy="210" r="14" fill="#a08c6c"/>' + P("M892 112v60l-16 74M892 172l16 74", "none", 'stroke="#15191b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"')
    # furnace mouth
    o += '<radialGradient id="fgH"><stop offset="0" stop-color="#ffb648" stop-opacity=".75"/><stop offset=".45" stop-color="#f06a1c" stop-opacity=".3"/><stop offset="1" stop-color="#f06a1c" stop-opacity="0"/></radialGradient>'
    o += P("M150 500V270Q150 170 260 170Q370 170 370 270V500Z", "#171310") + "".join(R(150 + 0 * k, 190 + k * 52, 220, 3, "#2c241d") for k in range(6)) + P("M190 500V300Q190 218 260 218Q330 218 330 300V500Z", "#5a1a08") + P("M206 500Q196 400 226 340Q234 390 250 300Q276 350 280 390Q300 350 306 380Q322 440 312 500Z", "#f0761c") + P("M228 500Q222 430 246 390Q256 430 266 400Q290 440 288 500Z", "#ffd65a")
    o += '<ellipse cx="260" cy="400" rx="420" ry="330" fill="url(#fgH)" class="fgH"/>'
    # bench
    o += R(0, 478, 1280, 250, "#3a2719") + poly([(0, 470), (1280, 470), (1280, 516), (0, 516)], "#8a6342") + R(0, 470, 1280, 5, "#c49a6a") + R(0, 512, 1280, 7, "#24170e") + "".join(R(k * 160 + 4, 522, 152, 200, ("#4a3322", "#432d1d")[k % 2]) for k in range(8)) + "".join(P(f"M{rnd.randint(0, 1200)} {rnd.randint(482, 506)}h{rnd.randint(40, 160)}", "none", 'stroke="#5f4028" stroke-width="2.4" opacity=".7"') for _ in range(16))
    return o + poly([(452, 470), (470, 436), (556, 440), (548, 414), (446, 404), (404, 388), (642, 388), (642, 408), (604, 424), (598, 440), (628, 470)], "#15191c") + poly([(404, 388), (642, 388), (642, 396), (430, 396)], "#8b989e")


def forge(D, kf, t0, end):
    import quest
    from pages import tag
    t = lambda s: t0 + s
    vis = lambda on: f"visibility:{'visible' if on else 'hidden'}"
    def show(c, a, b=None, frm="none"):
        """fade in at a (from the offset frm), out at b"""
        st = [(0, f"opacity:0;transform:{frm}"), (t(a), f"opacity:0;transform:{frm}"), (t(a + .18), "opacity:1;transform:none")]
        return kf(c, st + ([(t(b), "opacity:1;transform:none"), (t(b + .14), "opacity:0;transform:none")] if b else [])) + f".{c}{{opacity:0}}"
    css = kf("fgS", [(0, "opacity:0;" + vis(0)), (t0 - .01, "opacity:0;" + vis(0)), (t0, "opacity:0;" + vis(1)), (t(.35), "opacity:1;" + vis(1)), (end + 3, "opacity:1;" + vis(1)), (end + 3.3, "opacity:0;" + vis(1)), (end + 3.31, "opacity:0;" + vis(0))]) + ".fgS{opacity:0;visibility:hidden}"
    css += "@keyframes fgH{0%,100%{opacity:1}40%{opacity:.72}70%{opacity:.9}}.fgH{animation:fgH 1.3s infinite}"
    o = shop()
    # the smith and the hammer
    up, dn = "transform:rotate(62deg)", "transform:rotate(-9deg)"
    st = [(0, "transform:none"), (t(YES + .05), "transform:none")]
    for b in BLOWS: st += [(t(b - .16), up + ";animation-timing-function:cubic-bezier(.6,0,1,.6)"), (t(b), dn), (t(b + .1), "transform:rotate(3deg)")]
    css += kf("fgM", st + [(t(BLOWS[-1] + .4), "transform:none")]) + ".fgM{transform-box:view-box;transform-origin:668px 418px}"
    smith = (D["team"] or [{"name": "Claude"}])[0]["name"]
    o += ai(smith, 742, 474, 1.75) + '<g class="fgM"><g transform="translate(-54 44) rotate(6 716 372)">' + R(596, 362, 142, 15, "#5e3b20", 'rx="6"') + R(596, 362, 142, 5, "#96683c", 'rx="2"') + R(570, 330, 46, 72, "#2a3136", 'rx="5"') + R(570, 330, 14, 72, "#7e8c93", 'rx="4"') + "</g></g>"
    # the blank on the anvil: red hot, then gold
    css += show("fgK", YES + .1, DONE + .1) + kf("fgX", [(0, "opacity:0;transform:scale(.2)")] + [q for b in BLOWS for q in ((t(b - .01), "opacity:0;transform:scale(.2)"), (t(b), "opacity:1;transform:scale(.5)"), (t(b + .24), "opacity:0;transform:scale(1.25)"), (t(b + .25), "opacity:0;transform:scale(.2)"))]) + ".fgX{opacity:0;transform-box:view-box;transform-origin:540px 380px}"
    o += '<g class="fgK">' + poly([(410, 388), (430, 372), (630, 374), (640, 388)], "#ff8a2a") + poly([(430, 382), (440, 376), (620, 378), (624, 383)], "#ffe28a") + "</g>"
    rnd = random.Random(3); sp = ""
    for k in range(22):
        a = math.pi * (1.02 + .96 * k / 21); r0, r1 = rnd.uniform(50, 90), rnd.uniform(140, 300); sp += f"M{540 + r0 * math.cos(a):.0f} {380 + r0 * math.sin(a):.0f}L{540 + r1 * math.cos(a):.0f} {380 + r1 * math.sin(a):.0f}"
    o += '<g class="fgX">' + P(sp, "none", 'stroke="#ffb03c" stroke-width="7" stroke-linecap="round"') + P(sp, "none", 'stroke="#fff6cc" stroke-width="2.6" stroke-linecap="round"') + '<circle cx="540" cy="380" r="46" fill="#fff2b8" opacity=".9"/></g>'
    css += kf("fgW", [(0, "opacity:0"), (t(DONE - .06), "opacity:0"), (t(DONE), "opacity:.9"), (t(DONE + .5), "opacity:0"), (t(WEAR - .02), "opacity:0"), (t(WEAR), "opacity:.5"), (t(WEAR + .35), "opacity:0")]) + ".fgW{opacity:0}"
    # the hunter at the bench; the axe on her back gives way to gold
    for c, on in (("fgA", 0), ("fgB", 1)): css += kf(c, [(0, vis(1 - on)), (t(WEAR), vis(1 - on)), (t(WEAR + .01), vis(on))])
    css += ".fgB{visibility:hidden}" + kf("fgG", [(0, "opacity:0;transform:scale(.4)"), (t(WEAR), "opacity:0;transform:scale(.4)"), (t(WEAR + .3), "opacity:1;transform:scale(1.05)"), (t(WEAR + .9), "opacity:.6;transform:none")]) + ".fgG{opacity:0;transform-box:fill-box;transform-origin:50% 50%}"
    css += kf("fgP", [(0, "transform:none"), (t(WEAR), "transform:none;animation-timing-function:cubic-bezier(.3,0,.2,1)"), (t(WEAR + .8), "transform:translateX(-128px)")])
    o += '<radialGradient id="fgR"><stop offset="0" stop-color="#ffe88a" stop-opacity=".95"/><stop offset=".5" stop-color="#ffc83c" stop-opacity=".35"/><stop offset="1" stop-color="#ffc83c" stop-opacity="0"/></radialGradient>'
    star = lambda x, y, r, w: f'<g transform="translate({x} {y})"><g class="fgT" style="animation-delay:{t(w):.2f}s">' + P(f"M0 {-r}L{r * .14:.1f} {-r * .14:.1f}L{r} 0L{r * .14:.1f} {r * .14:.1f}L0 {r}L{-r * .14:.1f} {r * .14:.1f}L{-r} 0L{-r * .14:.1f} {-r * .14:.1f}Z", "#fffbe0") + "</g></g>"
    T_ = 100 / hunt_loop()
    css += f"@keyframes fgT{{0%{{opacity:0;transform:scale(.1)}}{.15 * T_:.2f}%{{opacity:1;transform:scale(1) rotate(20deg)}}{.5 * T_:.2f}%{{opacity:0;transform:scale(.3) rotate(60deg)}}100%{{opacity:0}}}}.fgT{{opacity:0;animation:fgT {hunt_loop()}s linear infinite}}"
    worn = f'<g class="fgA">{WORN}<use href="#wAx"/></g></g><g class="fgB">{WORN}{goldsword()}</g></g>'
    o += '<g class="fgP"><ellipse cx="1058" cy="430" rx="330" ry="330" fill="url(#fgR)" class="fgG"/><ellipse cx="1062" cy="706" rx="170" ry="15" fill="#0c0705" opacity=".6"/>' + hunter(1062, 708, .92, "#ffc98a", blade=worn)
    o += "".join(star(*q) for q in ((1048, 376, 80, WEAR + .1), (896, 590, 56, WEAR + .35), (1222, 150, 60, WEAR + .6), (992, 480, 46, WEAR + 1.3), (1142, 260, 50, WEAR + 1.9))) + "</g>"
    # the drawing on parchment, lit up once the sword is real
    _, sheet_ = quest.parchment(20, 98, 400, 460)
    css += show("fgD", .25, YES + .05) + show("fgE", DONE + .12, WEAR - .1, "scale(1.12)") + ".fgE{transform-box:fill-box;transform-origin:50% 50%}"
    o += '<symbol id="fgO" overflow="visible">' + goldsword(True) + '</symbol>'
    art = '<g transform="translate(218 322) rotate(40) scale(.56)"><use href="#fgO"/></g>'
    sheet_ = re.sub(r'<path[^>]*opacity=".18"[^>]*/>', '', sheet_)  # its fibres are too fine to see here, and heavy
    sheet_ = f'<g id="fgQ">{sheet_}{art}</g>'
    # name, figures and what it takes
    I = quest.window(452, 104, 392, 176, "#101c20", "#3f8fa8", "#173a48") + R(470, 122, 50, 50, "#050505", 'stroke="#6d6558" stroke-width="2"') + grid(sword(), 479, 131, 2, pink, outline=None) + T(D["equip"][0][0], 534, 146, 29, "#fff", w=780, maxw=296) + T("RARE 10", 534, 176, 23, "#ff5fc4", w=780)
    I += T("攻撃力", 470, 214, 25, "#67b9fa", w=820) + T("310", 640, 214, 27, "#fff", "r", w=740) + T("会心率", 664, 214, 25, "#67b9fa", w=820) + T("20%", 828, 214, 27, "#58e03c", "r", w=740) + T("斬れ味", 470, 256, 25, "#67b9fa", w=820)
    x = 580
    for w, c in ((34, "#d8281c"), (30, "#ee7a1c"), (70, "#f2e02c"), (22, "#4cc83c"), (18, "#3c6cf0"), (14, "#f2f4f6"), (30, "#9a4cff")): I += R(x, 240, w, 14, c); x += w
    I += R(578, 238, x - 576, 18, "none", 'stroke="#c8c2b4" stroke-width="2"')
    M = quest.window(452, 312, 392, 208, "#101c20", "#3f8fa8", "#173a48") + T("必要素材", 470, 348, 25, "#67b9fa", w=820) + T("所持／必要", 828, 348, 23, "#67b9fa", "r", w=820)
    for k, (n, q, c) in enumerate(PARTS):
        y = 386 + k * 37; own = q if k < 3 else 5
        M += poly([(484, y - 23), (497, y - 10), (484, y + 3), (471, y - 10)], c, 'stroke="#0b0606" stroke-width="2"') + poly([(484, y - 23), (497, y - 10), (484, y - 10)], "#fff", 'opacity=".45"') + T(n, 508, y, 25, "#f6f6f2", w=720, maxw=220) + f'<g class="fgN{k}">{T(f"{own} / {q}", 828, y, 26, "#ffe14a", "r", 760)}</g>'
        css += show(f"fgN{k}", .55 + k * .28, None, "translateX(24px)")
    o += f'<g class="fgD">{sheet_}{I}{M}</g><g class="fgE"><ellipse cx="220" cy="328" rx="330" ry="330" fill="url(#fgR)"/><use href="#fgQ"/>{star(250, 300, 90, DONE + .35)}{star(120, 440, 60, DONE + .7)}{star(330, 200, 56, DONE + 1)}</g>'
    # title and messages
    o += f"<defs>{quest.DEFS[:quest.DEFS.index('<pattern')]}</defs>" + quest.plate("武具の加工")
    box = quest.frame("", 20, 588, 640, 112); say = lambda s, y=632: T(s, 44, y, 30, "#f6f6f2", w=720, maxw=596)
    def ask(c, at, press):
        nonlocal css
        css += kf(c, [(0, "opacity:.9"), (t(press), "opacity:.9"), (t(press + .05), "opacity:.3"), (t(press + .12), "opacity:1")])
        return f'<g class="{c}">' + R(330, 648, 110, 42, "#c9971c", 'rx="4"') + R(334, 652, 102, 34, "#5c3f0a", 'rx="3"') + "</g>" + T("はい", 385, 679, 28, "#fff2a8", "m", 800) + T("いいえ", 530, 679, 28, "#a9b0aa", "m", 720)
    name = D["equip"][0][0]
    lines = [(.3, ASK, say("集めた素材で、大剣を作れます。", 654)), (ASK, YES + .1, say("素材を使って生産します。よろしいですか？") + ask("fgJ", ASK, YES - .1)), (DONE + .15, WEAR - .1, say(f"{name}が完成！ すぐに装備しますか？") + ask("fgL", DONE, WEAR - .25)), (WEAR + .1, None, say(f"{name}を装備しました。", 654))]
    css += show("fgZ", .2, YES + .1) + show("fgY", DONE + .15)
    o += f'<g class="fgZ">{box}</g><g class="fgY">{box}</g>'
    for k, (a, b, s) in enumerate(lines): css += show(f"fgC{k}", a, b); o += f'<g class="fgC{k}">{s}</g>'
    return css, f'<g class="fgS">{o}{R(0, 0, 1280, 720, "#fff6d8", "class=" + chr(34) + "fgW" + chr(34))}{R(0, 0, 1280, 720, "url(#weave)")}</g>'


def hunt_loop():
    import hunt
    return hunt.LOOP
