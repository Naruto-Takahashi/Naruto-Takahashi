"""Quest counter (one sheet per public repository) and item box (one item per day)."""
from opening import *
from crest import framed

STAR = lambda c: 1 + sum(c >= t for t in (30, 60, 120, 250, 500, 1000))
TAGS = {"NEW": "#e95c24", "狩猟中": "#c32c94", "CLEAR": "#1a9ad6"}


def star(x, y, r):
    return P("M" + "L".join(f"{x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5):.1f} {y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5):.1f}" for k in range(10)) + "Z", "#f0b21c", 'stroke="#8a5a06" stroke-width="1.6"')


def flag(x, y, w, h, t):
    c = TAGS[t]
    edge = mix(c, "#1d1122", .42)
    o = band(x, y + 2, w, h, "#201519", 2, h * .16, h * .19, 'opacity=".48"')
    o += band(x, y, w, h, c, 2, h * .16, h * .19)
    o += band(x + 2, y + 1, w - 4, h - 2, "url(#stitch)", 2, h * .16, h * .19)
    o += R(x + 7, y + 2, w - 14, 1.6, "#fff", 'opacity=".52"') + R(x + 7, y + h - 3, w - 14, 1.2, edge, 'opacity=".52"')
    return o + T(t, x + w / 2, y + h * .77, h * .77, "#fff", "m", 900, .8, maxw=w - h * .54,
                 extra=f'stroke="{edge}" stroke-width="1.3" stroke-linejoin="round" paint-order="stroke"')


def wrap(s, size, w, n, wt=720):
    out, cur = [], ""
    # a word wider than the column, such as a URL, is broken anywhere
    for part in (c for t in re.findall(r"[\x21-\x7e]+\s?|.", s) for c in (t if width(t.rstrip(), size, wt) > w else [t])):
        if cur and part not in "、。！？」）…ー・" and width(cur + part.rstrip(), size, wt) > w: out.append(cur.rstrip()); cur = ""
        cur += part.lstrip() if not cur else part
    out.append(cur.rstrip())
    if len(out) > n: out = out[:n]; out[-1] = out[-1][:-1].rstrip("、。, ") + "…"
    return out


def fit_label(s, size, w, wt, spacing=0):
    if width(s, size, wt, spacing) <= w:
        return s
    lo, hi = 0, len(s)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if width(s[:mid] + "…", size, wt, spacing) <= w:
            lo = mid
        else:
            hi = mid
    return s[:lo].rstrip() + "…"


def frame(o, x, y, w, h):
    """green-edged message window"""
    return o + R(x, y, w, h, "#0b1512", 'opacity=".88"') + R(x, y, w, h, "none", 'stroke="#2f7a52" stroke-width="2.6"') + "".join(curl(a, b, "#58b884", p, q, 2) for a, p in ((x + 2, 1), (x + w - 2, -1)) for b, q in ((y + 2, 1), (y + h - 2, -1)))


def gold(x, y, t):
    """purse in the corner"""
    return tag(x, y, 168, 32, f'<circle cx="{x + 26}" cy="{y + 16}" r="10" fill="#f3b81d" stroke="#fff0a0" stroke-width="2"/>' + T(t, x + 156, y + 24.6, 23.5, "#f6f6f2", "r", 640, .6, maxw=112))


def plate(t):
    pl = "M22 50L50 21H372L400 50L372 80H50Z"
    o = P(pl, "#2a1a12", 'transform="translate(2 4)" opacity=".7"') + P(pl, "url(#wood)", 'stroke="#e2c29c" stroke-width="2.6"') + P("M36 50L56 29H366L386 50L366 72H56Z", "none", 'stroke="#4c2f20" stroke-width="2.4"')
    o += "".join(P(f"M{350 + d} 34l14 16l-14 16", "none", 'stroke="#efe3d2" stroke-width="5"') for d in (0, 11))
    return o + "".join(R(44 + a * 9, 32 + b * 9, 8, 8, "#fff") for a, b in ((1, 0), (2, 0), (0, 1), (3, 1), (0, 2), (3, 2), (1, 3), (2, 3))) + T(t, 206, 62, 30, "#fff", "m", 820, 1.2, extra='stroke="#3b1f14" stroke-width="7" stroke-linejoin="round" paint-order="stroke"', maxw=236)


DEFS = '<linearGradient id="wood" x2="0" y2="1"><stop offset="0" stop-color="#a8775a"/><stop offset="1" stop-color="#6d4632"/></linearGradient><pattern id="weave" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 .6h5M0 3.1h5" stroke="#1c1408" stroke-width=".9" opacity=".16"/><path d="M.6 0v5M3.1 0v5" stroke="#fff" stroke-width=".8" opacity=".09"/></pattern><filter id="shd" x="-.1" y="-.1" width="1.2" height="1.25"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-opacity=".55"/></filter><radialGradient id="lamp" cx=".5" cy=".3" r=".85"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".28"/><stop offset=".55" stop-color="#000" stop-opacity=".06"/><stop offset="1" stop-color="#0a0502" stop-opacity=".62"/></radialGradient>'
svg = lambda alt, body, css="": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" role="img" aria-label=' + quoteattr(alt) + f"><defs>{DEFS}</defs>" + (f"<style>{css}</style>" if css else "") + body + "</svg>"

ROW_DEFS = """<pattern id="stitch" width="9" height="6" patternUnits="userSpaceOnUse">
<path d="M0 6L6 0M5 6L9 2" fill="none" stroke="#fff4da" stroke-width=".7" opacity=".14"/>
</pattern><linearGradient id="slip" x2="0" y2="1">
<stop stop-color="#d6d4d6"/><stop offset=".83" stop-color="#c9c7cb"/><stop offset="1" stop-color="#a9a7ad"/>
</linearGradient><linearGradient id="selectedSlip" x2="0" y2="1">
<stop stop-color="#fff"/><stop offset=".83" stop-color="#f7f8fc"/><stop offset="1" stop-color="#c7d2e9"/>
</linearGradient>"""


def slip(x, y, w, h, selected):
    fill = "url(#selectedSlip)" if selected else "url(#slip)"
    o = R(x, y, w, h + 2, "#151319")
    o += band(x, y, w, h, fill, 2, 6, 7) + band(x, y, w, h, "url(#stitch)", 2, 6, 7)
    o += R(x + 8, y + 2, w - 16, 1.2, "#fff", 'opacity=".52"')
    o += R(x + 14, y, 5, h, "#0b3cc0" if selected else "#3558a5")
    return o


def parchment(x, y, w, h):
    rnd = random.Random(39)
    d = f"M{x + 4} {y + 4}"
    for k in range(1, 48):
        d += f"L{x + w * k // 48} {y + rnd.randint(0, 3)}"
    d += f"L{x + w - 2} {y + 5}"
    for k in range(1, 30):
        d += f"L{x + w - rnd.randint(0, 3)} {y + h * k // 30}"
    d += f"L{x + w - 5} {y + h - 2}"
    for k in range(47, 0, -1):
        d += f"L{x + w * k // 48} {y + h - rnd.randint(0, 3)}"
    d += f"L{x + 4} {y + h - 5}"
    for k in range(29, 0, -1):
        d += f"L{x + rnd.randint(0, 3)} {y + h * k // 30}"
    d += "Z"
    o = """<defs><linearGradient id="paper" x1="0" y1="0" x2=".83" y2="1">
<stop stop-color="#c9a777"/><stop offset=".12" stop-color="#e6d5ad"/><stop offset=".44" stop-color="#f2e7c9"/>
<stop offset=".81" stop-color="#efdfb7"/><stop offset="1" stop-color="#c7a476"/>
</linearGradient></defs>"""
    shadow = P(d, "#251509", 'filter="url(#shd)" transform="translate(0 2)"')
    o += P(d, "url(#paper)")
    for c in ("#8d663b", "#fff7dd"):
        fibres = "".join(f"M{rnd.randrange(x + 6, x + w - 14)} {rnd.randrange(y + 7, y + h - 8)}"
                         f"l{rnd.randint(2, 9)} {rnd.randint(-2, 2)}" for _ in range(510))
        o += P(fibres, "none", f'stroke="{c}" stroke-width="1.1" opacity=".18"')
    for a, s in ((x + 10, 1), (x + w - 10, -1)):
        for b, v in ((y + 10, 1), (y + h - 10, -1)):
            o += P(f"M{a} {b + v * 25}v{-v * 19}l{s * 6} {-v * 6}h{s * 19}", "none",
                   'stroke="#946846" stroke-width="2" opacity=".57"')
    return shadow, o


def seal(x, y):
    ink = "#e8231e"
    o = f'<g transform="translate({x:g} {y:g})"><g class="quest-stamp" opacity="0">'
    # Broken double ring with three directional points.
    o += P("M-70 -91A124 124 0 1 0 70 -91", "none",
           f'stroke="{ink}" stroke-width="16.3" stroke-dasharray="148 1.1 183 1.5 84 .9 232"')
    o += P("M-86 -61A105 105 0 0 0-15 103M15 103A105 105 0 0 0 86 -61", "none",
           f'stroke="{ink}" stroke-width="6.3" stroke-dasharray="194 1.2 174 1 118 1.2"')
    point = P("M-118 -8h-29l-13 11 1 2-4 1-16 12 32 26h29l-11-15h-13l-12-11 12-11h13z", ink)
    o += point + f'<g transform="scale(-1 1)">{point}</g>'
    o += P("M-20 132v35l9 12 2-1 1 5 8 12 20-28v-35H6v30l-6 9-6-9v-30z", ink)
    # Cutouts evoke code brackets and the five medal tiles.
    panel = P("M-118 -125l12-13 2 1 2-6 10-10 26 28v63l-26 24-26-24z"
              "M-85 -124l-20 20 20 20 6-6-14-14 14-14zM-101 -76h17v7h-17zM-114-120h2v5h-2z",
              ink, 'fill-rule="evenodd"')
    o += panel + f'<g transform="scale(-1 1)">{panel}</g>'
    crown = "M-41 -158l15-16 2 1 2-5L0 -200l41 42v47h25v25H41L14 -77v8h-28v-8l-27-9h-25v-25h25z"
    braces = ("M-5 -156h-9q-7 0-7 8v7q0 5-6 6v7q6 1 6 6v7q0 8 7 8h9v-7h-6q-3 0-3-4v-8q-1-5-4-6 3-1 4-6v-8q0-4 3-4h6z"
              "M5 -156h9q7 0 7 8v7q0 5 6 6v7q-6 1-6 6v7q0 8-7 8H5v-7h6q3 0 3-4v-8q1-5 4-6-3-1-4-6v-8q0-4-3-4H5z")
    o += P(crown + braces + "M-38 -132h2v5h-2zM34 -112h2v4h-2zM17 -168h3v2h-3z",
           ink, 'fill-rule="evenodd"')
    for cx, cy, r in ((0, 23, 33), (-62, 23, 24), (62, 23, 24), (0, -39, 24), (0, 85, 24)):
        o += P(f"M{cx} {cy-r}l{r//2} {r//2}-1 2 4 1L{cx+r} {cy} {cx} {cy+r} {cx-r} {cy}z", ink)
    return o + "</g></g>"


QUEST_CSS = """@keyframes quest-imprint {
  0%,58.33% {opacity:0;transform:scale(1.33)}
  59.2% {opacity:.64;transform:scale(1.13)}
  60% {opacity:.92;transform:scale(.98)}
  62%,86% {opacity:.90;transform:scale(1)}
  88.5%,100% {opacity:0;transform:scale(1)}
}
@keyframes quest-impact {
  0%,59.2%,64%,100% {transform:none}
  60% {transform:translate(2px,5px)}
  61% {transform:translate(-2px,2px)}
  62% {transform:translate(1px,1px)}
}
@keyframes quest-confirm {
  0%,88.5%,100% {visibility:hidden}
  60% {visibility:visible}
}
@keyframes quest-instruct {
  0%,88.5%,100% {visibility:visible}
  60% {visibility:hidden}
}
@keyframes hop {
  0%,49% {transform:none}
  50%,100% {transform:translateY(-5px)}
}
.quest-stamp {animation:quest-imprint 12s linear infinite}
.quest-paper {animation:quest-impact 12s ease-out infinite}
.quest-accepted,.quest-dim {animation:quest-confirm 12s step-end infinite}
.quest-instructions {animation:quest-instruct 12s step-end infinite}
.hop {animation:hop .8s infinite}
@media (prefers-reduced-motion:reduce) {
  .quest-stamp,.quest-paper,.quest-accepted,.quest-dim,.quest-instructions,.hop {animation:none}
}"""


def chart(x, y):
    ink = "#338f85"
    o = P("M2 111l23-25h12l19-25 21-7 21-31h13l22 33h13l36 55z", ink)
    o += P("M22 110l37-22 24-11 17-27V29m13 0 6 35 21 24 17 23M47 100h11l20-13h13l13-14",
           "none", 'stroke="#f8e9c6" stroke-width="4" stroke-linejoin="bevel"')
    o += P("M8 55h38v-9H32v-5H12v4H1v7h7zM144 59h35v-7h-12v-6h-15v5h-8zM3 116h167v5H3z", ink)
    o += P("M178 24h6V11h-6zm0 21h6v13h-6zm-18-13h12v6h-12zm30 0h12v6h-12zm-23-12 4-4 8 10-5 4zm24 7 9-11 4 4-9 11z",
           ink)
    o += '<circle cx="181" cy="35" r="8.5" fill="none" stroke="#338f85" stroke-width="4"/>'
    o += P("M177 82l13 5 24 26-4 5-26-23zm25 35 13-12 4 4-14 13zm10 0 10 11-5 4-10-11z", ink)
    return f'<g transform="translate({x} {y})" opacity=".30">{o}</g>'


def grain(w, h, seed, count):
    rnd = random.Random(seed)
    dark, light = [], []
    for k in range(count):
        x, y = rnd.randrange(2, w - 12), rnd.randrange(4, h - 4)
        run = rnd.randint(5, min(w - x - 1, max(12, w // 2)))
        rise = rnd.choice((-2, -1, 0, 1, 2))
        dark.append(f"M{x} {y}q{run // 3} {rise} {run} 0")
        if k % 3 == 0:
            light.append(f"M{x + 2} {y + 2}q{run // 3} {rise} {run - 2} 0")
    if w >= 65 and h >= 28:
        x, y = rnd.randrange(w // 4, 3 * w // 4), rnd.randrange(10, h - 10)
        dark.extend(f"M{x - r} {y}q{r} {-r // 2} {2 * r} 0q{-r} {r // 2} {-2 * r} 0" for r in (5, 10, 16))
    return P("".join(dark), "none", 'stroke="#291909" stroke-width="1.15" opacity=".33"') + P(
        "".join(light), "none", 'stroke="#ffe1a2" stroke-width="1" opacity=".3"')


def tavern_cask(x, y, scale):
    o = P("M0 0q35-10 78 0v101q-38 13-78 0z", "url(#oak)", 'stroke="#291c17" stroke-width="4"')
    o += P("M5 0l5 97M20-3l3 103M40-5v109M58-3l-3 105M72 0l-6 100", "none", 'stroke="#513426" stroke-width="2.5"')
    o += P("M1 19q37 9 77 0v12q-40 10-77 0zM1 76q37 10 77 0v13q-40 10-77 0z", "#474042")
    o += P("M4 20q36 8 71 1M4 77q38 9 71 1", "none", 'stroke="#8c8580" stroke-width="2"')
    o += P("M0 0q41-18 78 0-35 16-78 0z", "#72503a", 'stroke="#36251b" stroke-width="3"')
    o += P("M12 1l52-4M21 6l46-5M18-4l36-4", "none", 'stroke="#aa7b50" stroke-width="1.5"')
    return f'<g transform="translate({x} {y}) scale({scale})">{o}</g>'


def tavern(behind=""):
    rnd = random.Random(3)
    o = """<defs><linearGradient id="oak" x2=".25" y2="1">
<stop stop-color="#a7784d"/><stop offset=".45" stop-color="#745033"/><stop offset="1" stop-color="#3c271d"/>
</linearGradient><linearGradient id="glass" x2="1" y2="0">
<stop stop-color="#171e1c" stop-opacity=".82"/><stop offset=".26" stop-color="#112015" stop-opacity=".15"/>
<stop offset=".43" stop-color="#ffffdc" stop-opacity=".31"/><stop offset=".72" stop-color="#26382c" stop-opacity=".16"/>
<stop offset="1" stop-color="#151b16" stop-opacity=".64"/>
</linearGradient><pattern id="runner" width="88" height="110" patternUnits="userSpaceOnUse">
<path d="M0 55l44-44 44 44-44 44zM11 55l33-33 33 33-33 33zM22 55l22-22 22 22-22 22z" fill="none" stroke="#dc987b" stroke-width="3" opacity=".42"/>
<path d="M40 55v-9h8v9h8v8h-8v9h-8v-9h-8v-8z" fill="#e1b590" opacity=".4"/>
</pattern></defs>"""
    o += R(0, 0, 1280, 720, "#302820")
    for k in range(13):
        x = 98 * k
        o += R(x, 0, 95, 484, mix("#393731", "#604c3a", rnd.random()))
        o += f'<g transform="translate({x + 95} 0) rotate(90)">{grain(474, 95, k + 42, 19)}</g>'
    for x, y, scale in ((475, -58, 1.1), (565, -46, 1.05), (652, -60, 1.18), (768, -78, 1.48), (909, -62, 1.2), (1012, -51, 1.12), (1138, -59, 1.2)):
        o += tavern_cask(x, y, scale)
    for x in (438, 751, 1160):
        o += P(f"M{x - 19} 0h24l45 478h-37z", "#34261c")
        o += P(f"M{x - 14} 0h10l40 478h-14z", "#726049", 'opacity=".7"')
    for y in (90, 300):
        x = 16
        while x < 1260:
            h, w = rnd.randint(38, 84), rnd.randint(23, 42)
            c = rnd.choice(("#646b37", "#3e6551", "#935139", "#465f6a", "#88623b"))
            if rnd.randrange(5):
                n = w // 3
                d = f"M{x} {y}v{-h * .65:.0f}q0-9 {n}-14V{y - h}h{n}v{h * .35 - 14:.0f}q{n} 5 {w - 2 * n} 14V{y}z"
                o += P(d, c, 'stroke="#241e18" stroke-width="2"') + P(d, "url(#glass)")
                o += R(x + n - 1, y - h - 5, n + 2, 8, "#af8d62", 'rx="1.4"')
                o += P(f"M{x + n + 2} {y - h + 5}v9M{x + 5} {y - 9}v{-h * .32:.0f}", "none", 'stroke="#f0edd2" stroke-width="2" opacity=".45"')
                if rnd.randrange(3):
                    o += R(x + 2, y - 24, w - 4, 15, "#c7b986", 'opacity=".72"')
                    o += R(x + 5, y - 18, w - 10, 3, "#655a42", 'opacity=".62"')
            else:
                o += tavern_cask(x, y - 38, .37)
            x += w + rnd.randint(2, 10)
        o += R(0, y, 1280, 25, "url(#oak)") + R(0, y, 1280, 3, "#c2a279", 'opacity=".7"')
        o += f'<g transform="translate(0 {y})">{grain(1280, 25, y, 29)}</g>'
        o += R(0, y + 24, 1280, 8, "#231914")
    # Planked floor and a wide counter apron.
    o += R(0, 534, 1280, 186, "#3e3128")
    for x in range(-300, 1450, 148):
        o += poly([(600 + (x - 600) * .51, 534), (600 + (x + 143 - 600) * .51, 534), (x + 143, 720), (x, 720)],
                  mix("#45372a", "#72543e", rnd.random()))
    o += behind  # whoever stands on the far side of the counter
    o += P("M0 439l1280-49v75L0 506z", "url(#oak)") + P("M0 506l1280-41v27L0 538z", "#795338")
    o += P("M0 506l1280-41", "none", 'stroke="#bf935d" stroke-width="4" opacity=".7"')
    o += P("M0 538l1280-46v61L0 598z", "#3e291d")
    o += P("M640 423l397-15 1 231-72 17-69-7-72 17-78-6-94 9z", "#662938")
    o += P("M640 423l397-15 1 231-72 17-69-7-72 17-78-6-94 9z", "url(#runner)")
    o += P("M649 431l387-14M656 630l91-10 78 5 72-17 69 8 71-18M656 638l91-10 78 5 72-17 69 8 71-18",
           "none", 'stroke="#d6a65f" stroke-width="3.4" opacity=".71"')
    o += P("M648 424l19 7 12 232-24 6zM767 418l22-1 9 245-20 4zM926 412l19-1 15 246-20 2z",
           "#321722", 'opacity=".31"')
    o += tavern_cask(704, 604, 1.08) + tavern_cask(982, 583, .83)
    return o + R(0, 0, 1280, 720, "url(#lamp)") + R(0, 0, 1280, 720, "url(#weave)", 'opacity=".46"')

def tile(x, y, name, abbr, c, s=84):
    o = R(x, y, s, s, "#3d352c", 'rx="7"') + R(x + 3, y + 3, s - 6, s - 6, "#6b5e4c", 'rx="5"')
    o += "".join(R(x + 9 + i * 11, y + 9 + j * 11, 11, 11, mix(c, "#2a2018", .74 if (i + j) % 2 else .66)) for i in range(int((s - 18) / 11)) for j in range(int((s - 18) / 11)))
    return o + P(f"M{x + s / 2} {y + 12}L{x + s - 12} {y + s / 2}L{x + s / 2} {y + s - 12}L{x + 12} {y + s / 2}Z", mix(c, "#000000", .12), 'stroke="#1a130c" stroke-width="3"') + T(abbr, x + s / 2, y + s / 2 + s * .13, s * .37, "#fffaf0", "m", 900, extra='stroke="#1a130c" stroke-width="5" stroke-linejoin="round" paint-order="stroke"', maxw=s * .64) + T(name, x + s / 2, y + s + 19, 17, "#3b2a1a", "m", 780, maxw=s + 22)


def letter(q, x, y, w, h):
    """the client's page of the sheet: who asks, and why"""
    shadow, paper = parchment(x, y, w, h)
    o = shadow + paper + tag(x + w - 112, y + 4, 106, 32, T("2 / 2", x + w - 59, y + 28, 23, "#f4f4f4", "m", 660, 2))
    o += T("依頼主", x + 28, y + 76, 24, "#284450", w=840) + T(q["client"], x + 118, y + 76, 27, "#2c1c0e", w=840, maxw=w - 146) + R(x + 24, y + 88, w - 48, 2, "#6d5840")
    bx, by, bw, bh = x + 24, y + 106, w - 48, h - 130; step_ = 41; n = int((bh - 62) / step_)
    o += R(bx, by, bw, bh, "#7d6753", 'rx="2"') + R(bx, by, bw, 40, "#5f4c3c") + R(bx, by, bw, bh, "none", 'rx="2" stroke="#4b3a2c" stroke-width="2"')
    o += T("依頼内容", bx + 48, by + 30, 25, "#fff3d6", w=820) + hook(bx + 14, by + 12, "#cdb793", 1) + hook(bx + 172, by + 12, "#cdb793", -1)
    for k, t in enumerate(wrap(q["letter"], 28, bw - 34, n, 740)):
        yy = by + 74 + k * step_
        o += T(t, bx + 17, yy, 28, "#fffaf0", w=740, maxw=bw - 32) + R(bx + 14, yy + 8, bw - 28, 1.2, "#b9a184", 'opacity=".7"')
    return o


def quest(D, i, phone=False):
    Q = D["quests"]; q = Q[i]
    o = f"<defs>{ROW_DEFS}</defs>" + tavern() + plate("クエストカウンター") + gold(1094, 18, f"{q['commits']}回")
    # sheet
    x0, y0, w, h = 24, 104, 716, 474
    o += f'<defs><clipPath id="quest-paper-edge">{R(x0 + 4, y0 + 4, w - 8, h - 8, "#fff")}</clipPath></defs>'
    shadow, paper = parchment(x0, y0, w, h)
    o += shadow + '<g class="quest-paper">' + paper
    clear = min(620, width(q["title"], 34, 860, .6)) / 2 + 12  # the row of marks gives way to a long title
    for k, x in enumerate((45, 89, 133, 177, 561, 605, 649, 693)):
        if abs(x + 9 - x0 - w / 2) < clear + 10: continue
        d = ("M1 1h5v15l3 3h6l3-3V1h5v17l-5 6H6l-5-6z" if k % 2 == 0
             else "M0 24L8 0h7l9 24h-5l-2-6H7l-2 6zm9-10h6l-3-9z")
        o += P(d, "#d57c9c", f'transform="translate({x} {y0 + 54})" opacity=".46" fill-rule="evenodd"')
    title = fit_label(q["title"], 34, 620, 860, .6)
    o += T(q["kind"], x0 + w / 2, y0 + 53, 26, "#e7439c", "m", 840, maxw=350) + T(title, x0 + w / 2, y0 + 98, 34, "#2c1c0e", "m", 860, .6)
    o += R(x0 + 24, y0 + 109, w - 48, 2.6, "#6d5840") + R(x0 + 26, y0 + 114, w - 52, 1, "#a98d64")
    o += hook(x0 + 22, y0 + 95, "#6d5840", 1) + hook(x0 + w - 22, y0 + 95, "#6d5840", -1)
    ls = q["langs"] or [("文章", "文", "#c9a23c")]; n = len(ls); X = x0 + w / 2 - (124 + n * 96) / 2
    o += framed(q["name"], [c for _, _, c in ls], X, y0 + 120, 112)
    for k, (nm, ab, c) in enumerate(ls): o += tile(X + 134 + k * 96, y0 + 132, nm, ab, c, 72)
    o += chart(x0 + w - 241, y0 + 330)
    o += R(x0 + 28, y0 + 246, 196, 206, "#f7efe6", 'rx="2" stroke="#9d825c" stroke-width="1.6" opacity=".86"')
    for k, (a, b) in enumerate((("目的地", q["place"]), ("受注日", q["created"]), ("最終更新", q["pushed"]))):
        yy = y0 + 246 + k * 66
        o += R(x0 + 29, yy + 1, 194, 29, "#aa8a5e", 'opacity=".17"')
        o += T(a, x0 + 38, yy + 25, 22, "#284450", w=840)
        o += R(x0 + 36, yy + 30, 180, 1.6, "#80674a") + T(b, x0 + 38, yy + 58, 26, "#38271b", w=780, maxw=178)
    o += P(f"M{x0 + 243} {y0 + 253}l10 8-10 8-10-8z", "#795c39") + T("メインターゲット", x0 + 262, y0 + 270, 24, "#2c1c0e", w=840)
    o += "".join(star(x0 + w - 36 - k * 25, y0 + 262, 12) for k in range(STAR(q["commits"]))) + R(x0 + 234, y0 + 279, w - 260, 2, "#6d5840")
    for k, t in enumerate(wrap(q["text"], 25, w - 269, 3, 780)):
        o += T(t, x0 + 242, y0 + 311 + k * 33, 25, "#881e22", w=780, maxw=w - 267)
    o += P(f"M{x0 + 243} {y0 + 397}l10 8-10 8-10-8z", "#795c39") + T("サブターゲット", x0 + 262, y0 + 414, 24, "#2c1c0e", w=840) + R(x0 + 234, y0 + 421, w - 260, 2, "#6d5840")
    o += T(q["sub"], x0 + 242, y0 + 450, 25, "#881e22", w=780, maxw=w - 267)
    o += flag(x0 + 6, y0 - 8, 140, 40, q["state"]) + tag(x0 + w - 152, y0 + 4, 146, 32, T("1 / 2", x0 + w - 79, y0 + 28, 23, "#f4f4f4", "m", 660, 2))
    o += '<g clip-path="url(#quest-paper-edge)">' + seal(x0 + w / 2, y0 + h / 2) + "</g></g>"
    o += letter(q, 24, 598, 716, 420) if phone else letter(q, 764, 104, 492, 474)
    fy = 1038 if phone else 604
    o = frame(o, 24, fy, 716, 92)
    o += '<g class="quest-instructions">' + T(fit_label(q["name"], 26, 670, 780), 42, fy + 36, 26, "#ffe27a", w=780)
    o += T("依頼書を選択すると、リポジトリを開きます。", 42, fy + 72, 24, "#f6f6f2", w=720, maxw=670) + "</g>"
    o += '<g class="quest-accepted" visibility="hidden">' + T("クエストを受注しました。", 42, fy + 36, 24, "#f6f6f2", w=720) + "</g>"
    if phone: return svg(f"{q['title']}（{q['name']}）: {q['text']}", R(0, 700, 1280, 500, "#2b1a12") + o, QUEST_CSS).replace('viewBox="0 0 1280 720"', 'viewBox="16 92 732 1046"', 1)
    if D["team"]: o += f'<g class="hop">{otomo(D["team"][i % len(D["team"])]["name"], 1150, 610, 6)}</g>'
    return svg(f"{q['title']}（{q['name']}）: {q['text']}", o, QUEST_CSS)


def desk_scene(D, phone=False):
    """the counter seen from the hall, above the list: a companion takes the orders"""
    team = [m["name"] for m in D["team"]]; hop = lambda s: f'<g class="hop">{s}</g>'
    clerk = hop(ai(team[0], 420, 446, 1.7)) if team else ""
    o = f"<defs>{ROW_DEFS}</defs>" + tavern(clerk)
    # the open order book on the counter
    o += P("M330 452l78-15 12 4 14-7 80 9-8 32-82-6-10 5-14-2-80 14z", "#3a2417") + P("M338 449l70-13q8 1 11 7l-3 26q-6-4-12-3l-72 12z", "#f3e8cc") + P("M422 443q5-7 13-6l71 8-7 25-68-5q-8 0-12 4z", "#e9dab6")
    o += "".join(P(f"M{350 - k * 1.5} {456 + k * 7}l50-9M{438 - k} {447 + k * 6}l54 6", "none", 'stroke="#8d7350" stroke-width="2"') for k in range(3))
    hx, spots = (896, ((712, 604),)) if phone else (1100, ((746, 604), (876, 616)))  # the first one stands on the cask
    o += f'<ellipse cx="{hx}" cy="640" rx="120" ry="14" fill="#120b08" opacity=".5"/>' + hunter(hx, 652, .56 if phone else .6)
    for k, (n, p) in enumerate(zip(team[2:4], spots)): o += hop(ai(n, *p, 1.05)) if k else ai(n, *p, 1.05)
    if len(team) > 1 and not phone: o += ai(team[1], 1218, 612, .95)
    x, w, size = (262, 370, 25) if phone else (24, 600, 29)
    o = frame(o, x, 520, w, 96) + T("クエストカウンターへようこそ！", x + 18, 558, size, "#f6f6f2", w=720, maxw=w - 34) + T("気になる依頼を選んでください。", x + 18, 598, size, "#f6f6f2", w=720, maxw=w - 34)
    css = "@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-5px)}}.hop{animation:hop .8s infinite}@media(prefers-reduced-motion:reduce){.hop{animation:none}}"
    return svg("クエストカウンターの受付", o, css).replace('viewBox="0 0 1280 720"', f'viewBox="{"250 190 780 440" if phone else "0 200 1280 430"}"', 1)


# the counter marks each line with its kind of quest, in one colour; the face of the quarry is kept for the sheet
MARKS = {"狩猟": ("#1f3f78", ["..........111", ".........1111", "........1111.", ".......1111..", "......1111...", ".....1111....", ".1..1111.....", ".11.111......", "..1111.......", "...111.......", "..11.11......", "111...1......", "11..........."]),
         "研究": ("#15756f", ["1...11111...1", "11.1111111.11", ".11.......11.", ".1..11111..1.", "11.11...11.11", "11.1..1..1.11", "11.1.111.1.11", "11.1..1..1.11", "11.11...11.11", ".1..11111..1.", ".11.......11.", "..111...111..", "....11111...."]),
         "執筆": ("#96530f", ["..........11.", "........1111.", "......11111..", ".....11.111..", "....11.1111..", "...11.1111...", "...1.1111....", "..11.111.....", "..1.11.......", "..11.........", ".1...........", ".1..11111111.", "1............"])}


def qrow(q):
    """one line of the counter's list; tall enough that GitHub's gap between rows stays small beside it"""
    H = 62
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 {H + 6}" role="img" aria-label={quoteattr(q["title"])}><defs>{ROW_DEFS}</defs>'
    o += slip(5, 2, 836, H, False)
    ink, mark = MARKS[q["mark"]]; o += grid(mark, 38, 13, 3.1, lambda v, i, j: ink, outline=None)
    room = 582 - min(400, width(q["title"], 32, 840))  # what the title leaves
    o += T(fit_label(q["title"], 32, 400, 840), 100, 45, 32, "#182b3b", w=840, maxw=400)
    o += T(fit_label(q["name"], 20, room, 740), 702, 28, 20, "#474550", "r", 740, maxw=room)
    o += "".join(star(692 - k * 20, 46, 9) for k in range(STAR(q["commits"])))
    return o + flag(714, 14, 118, 38, q["state"]) + "</svg>"


def qhead(t, n, done):
    """heading of one part of the list, like the counter's rank bar"""
    c = "#5b6170" if done else "#0b3cc0"
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 46" role="img" aria-label={quoteattr(t)}><defs>{ROW_DEFS}</defs>' + band(0, 1, 900, 44, c, 3, 6, 7) + band(0, 1, 900, 44, "url(#stitch)", 3, 6, 7)
    return o + R(20, 1, 5, 44, "#fff", 'opacity=".55"') + R(26, 3, 850, 1.4, "#fff", 'opacity=".4"') + T(t, 44, 34, 29, "#f4f8ff", w=820) + T(f"{n}件", 872, 34, 27, "#f4f8ff", "r", 780) + "</svg>"


# ---- item box ---------------------------------------------------------------
import items


def cloudbank():
    rnd = random.Random(58)
    o = """<defs><linearGradient id="air" x2="0" y2="1">
<stop stop-color="#5ab6cf"/><stop offset=".42" stop-color="#d5f4f3"/><stop offset="1" stop-color="#c1dfdf"/>
</linearGradient><linearGradient id="mist" x2="0" y2="1">
<stop stop-color="#fffcf3"/><stop offset=".42" stop-color="#e3f2ed"/><stop offset="1" stop-color="#90bec8"/>
</linearGradient></defs>"""
    o += R(0, 0, 1280, 720, "url(#air)")
    for k in range(8):
        y, w = 228 + 18 * k + 6 * k * k, 76 + k * 19
        x = -rnd.randrange(w // 2, w)
        while x < 1280:
            ww = w + rnd.randrange(-20, 50)
            h = rnd.randrange(7 + 2 * k, 14 + 5 * k)
            o += f'<g transform="translate({x} {y + rnd.randint(-8, 8)}) scale({ww / 100:g} {h / 20:g})">'
            o += P("M0 12C4 7 10 7 21 6C27-2 42-3 53 3C67-4 75 2 81 5C93 4 99 8 100 11C94 18 75 20 62 17C45 21 22 20 15 16C6 17 2 15 0 12Z", "url(#mist)")
            o += P("M13 11Q25 8 31 4Q41 1 50 5M55 7Q69 3 77 7Q85 6 92 9", "none",
                   'stroke="#fffdf1" stroke-width="1.8" opacity=".58"') + "</g>"
            x += ww - rnd.randrange(11, 29)
    return o


def deck_cannon(x, y, scale):
    o = '<ellipse cx="39" cy="4" rx="50" ry="16" fill="#251d18" opacity=".48"/>'
    o += P("M-11-2l21-21 62-2L93-6 78 9 13 12z", "#554539")
    o += P("M1-6l15-14 50-2 18 12L64 2 19 4z", "#887154")
    o += P("M11-11l10-38 13-5 8 9-8 34zM61-13l8-43 13-3 4 16-6 31z", "#3b453e")
    o += P("M12-11l10-36 7-4M66-15l8-37 6-2", "none", 'stroke="#ab9c71" stroke-width="3"')
    o += '<g transform="translate(12 -48) rotate(-19)">'
    o += P("M2-9l19-6 73-5 44-5 11 5V18l-11 6-44-7-72-3L2 8z", "url(#cast)", 'stroke="#2c332c" stroke-width="2.5"')
    for a, h in ((20, 15), (47, 16), (94, 20), (132, 23)):
        o += P(f"M{a} {-h}l7 -1q5 {h} 0 {h * 2}l-7 -1q5 {-h} 0 {-h * 2 + 2}z", "#414940")
        o += P(f"M{a + 1} {-h + 2}l5 -1v6l-5 1z", "#aca688")
    o += '<ellipse cx="148" rx="11" ry="21" fill="#8a8c75" stroke="#3d4238" stroke-width="3"/><ellipse cx="150" rx="7" ry="14" fill="#222921"/>'
    o += P("M22-8l4 1m36-3l13-2m31 22l10 2m-103-8l6 2", "none", 'stroke="#ddd4a7" stroke-width="1.6" opacity=".42"')
    return f'<g transform="translate({x} {y}) scale({scale})">{o}</g></g>'


def deck():
    """Airship deck above a sea of clouds."""
    o = cloudbank() + """<defs><linearGradient id="cast" x2="0" y2="1">
<stop stop-color="#a4a48a"/><stop offset=".35" stop-color="#697567"/><stop offset="1" stop-color="#303a32"/>
</linearGradient></defs>"""
    for k in range(4, -1, -1):
        x, y, w = 138 + k * 21, 337 - k * 22, 409 - k * 32
        o += P(f"M{x} {y}l11 -23h{w - 10}l1 23z", "#947956")
        o += R(x, y - 11, w + 2, 14, ("#4e4230", "#62503b")[k % 2])
        o += R(x + 1, y - 13, w, 2.5, "#ba9c64")
        o += R(286 + k * 6, y - 22, 104 - k * 5, 11, "#35777a") + R(286 + k * 6, y - 11, 104 - k * 5, 14, "#2d6269")
    # Planks share a vanishing point; their short ends are staggered.
    vx, vy = 330, 120
    at = lambda x, y: (round(vx + (x - vx) * (y - vy) / (720 - vy), 1), y)
    left, right = -620, 1090
    o += poly([at(left, 337), at(right, 337), at(right, 720), at(left, 720)], "#56412e")
    rnd = random.Random(36)
    for k, x in enumerate(range(left, right, 90)):
        xx = x + 86
        plank = [at(x, 337), at(xx, 337), at(xx, 720), at(x, 720)]
        o += poly(plank, mix("#936b46", "#b38e60", rnd.random()))
        d = ""
        for _ in range(12):
            gx = rnd.randint(x + 7, xx - 9)
            y = rnd.randint(346, 708); y2 = min(720, y + rnd.randint(18, 147))
            xx1, yy1 = at(gx, y); xx2, yy2 = at(gx, y2)
            bend, mid = at(gx + rnd.randint(-5, 5), (y + y2) // 2)
            d += f"M{xx1:g} {yy1}Q{bend:g} {mid} {xx2:g} {yy2}"
        o += P(d, "none", 'stroke="#463421" stroke-width="1.4" opacity=".39"')
        o += P("M{} {}L{} {}".format(*at(x + 2, 337), *at(x + 2, 720)), "none",
               'stroke="#d1ae76" stroke-width="2" opacity=".6"')
        for j in range(2):
            y = 353 + (k * 109 + j * 193) % 337
            o += P(f"M{at(x, y)[0]} {y}H{at(xx, y)[0]}", "none", 'stroke="#4c3624" stroke-width="2.8"')
            o += P(f"M{at(x, y + 2)[0]} {y + 2}H{at(xx, y + 2)[0]}", "none", 'stroke="#c49c67" stroke-width="1.4"')
            for a in (x + 9, xx - 9):
                cx, cy = at(a, y + 7); r = (y - vy) / 220
                o += f'<ellipse cx="{cx}" cy="{cy}" rx="{r:.1f}" ry="{r * .65:.1f}" fill="#3e392f"/>'
                o += P(f"M{cx - r * .45:.1f} {cy - .5:g}h{r * .9:.1f}", "none", 'stroke="#beaf86" stroke-width=".9"')
    o += poly([at(145, 337), at(511, 337), at(511, 720), at(145, 720)], "#2f7173", 'opacity=".96"')
    o += "".join(P("M{} {}L{} {}".format(*at(x, 337), *at(x, 720)), "none",
                   'stroke="#c8a65e" stroke-width="3"') for x in (168, 488))
    for y in (378, 449, 555):
        k = (y - vy) / 600
        o += P(f"M330 {y - 27 * k:.1f}l{80 * k:.1f} {27 * k:.1f}l{-80 * k:.1f} {27 * k:.1f}l{-80 * k:.1f} {-27 * k:.1f}z",
               "none", f'stroke="#bfa364" stroke-width="{4.5 * k:.1f}"')
    # Broad rail cap, rope shadows and lashings.
    a, b = at(right, 337), at(right, 720)
    o += poly([a, (a[0] + 17, 326), (b[0] + 68, 702), b], "#9c8054")
    o += poly([(a[0] + 17, 326), (a[0] + 20, 337), (b[0] + 71, 720), (b[0] + 68, 702)], "#4e4435")
    o += P(f"M{a[0] + 9} 333L{b[0] + 36} 707", "none", 'stroke="#d6bc80" stroke-width="3"')
    posts = [(at(right, y)[0] + 8, y, (y - vy) / 600) for y in (346, 408, 500, 623)]
    for (x, y, k), (x2, y2, k2) in zip(posts, posts[1:]):
        d = f"M{x} {y - 60 * k:.1f}Q{(x + x2) / 2:.1f} {(y + y2) / 2 + 8:.1f} {x2} {y2 - 60 * k2:.1f}"
        o += P(d, "none", f'stroke="#544635" stroke-width="{13 * k:.1f}"')
        o += P(d, "none", f'stroke="#c4ad7d" stroke-width="{9 * k:.1f}"')
        o += P(d, "none", f'stroke="#78694a" stroke-width="{8 * k:.1f}" stroke-dasharray="2 3"')
    for x, y, k in posts:
        o += R(x - 14 * k, y - 80 * k, 30 * k, 84 * k, "#4a4e44") + R(x - 13 * k, y - 79 * k, 9 * k, 78 * k, "#777965")
        o += R(x - 20 * k, y - 94 * k, 42 * k, 23 * k, "url(#cast)")
        for j in range(3):
            o += R(x - 15 * k, y - (55 + j * 5) * k, 33 * k, 2.4 * k, "#cbaf79")
    # Rigging and a pennant.
    for d in ("M700 0L590 334", "M760 0L640 339", "M40 0L-10 420", "M90 0L130 330"):
        o += P(d, "none", 'stroke="#655e44" stroke-width="7"') + P(d, "none", 'stroke="#cbb28a" stroke-width="4"')
        o += P(d, "none", 'stroke="#7d6d4e" stroke-width="4" stroke-dasharray="3 5"')
    for x, y in ((668, 96), (722, 104)):
        o += f'<g transform="translate({x} {y}) rotate(18)"><rect x="-10" y="-17" width="20" height="34" rx="8" fill="#8d7550" stroke="#4d4537" stroke-width="3"/><path d="M-6-5h12M-6 2h12M-6 8h12" stroke="#d0ba8f" stroke-width="1.7"/></g>'
    o += P("M651 263L711 58l118 28-49 206-47-31-42 21z", "#2c6873", 'stroke="#4b5550" stroke-width="3"')
    o += P("M661 260L717 69l102 23M707 257l37-112 25 39-19 46-27-37", "none",
           'stroke="#d4bc86" stroke-width="5" opacity=".8"')
    o += deck_cannon(113, 374, .94) + deck_cannon(578, 365, 1.02)
    for a in range(3):
        d = f"M{539 + a * 4} {584 + a * 4}c-59 -11 -20 -53 38 -31c72 25 32 62 -15 38c-44 -22 -11 -37 17 -28"
        o += P(d, "none", 'stroke="#463529" stroke-width="7"') + P(d, "none", 'stroke="#a98e62" stroke-width="4"')
        o += P(d, "none", 'stroke="#dbbd87" stroke-width="1.2" stroke-dasharray="3 5"')
    return o + world.night_sky(646, 41, 25, 46, 220, .48) + world.falling(18)

def chest():
    """A propped lid, cream bevels and a hanging hasp on a 1200 grid."""
    G, G2, C, C2, I, I2, I3 = "#b98634", "#cf9c49", "#f6e6bd", "#d9c08a", "#4b4c63", "#6d7088", "#2b2b3a"
    if world.NIGHT:
        G, G2, C, C2, I, I2 = (mix(c, "#3d4668", .34) for c in (G, G2, C, C2, I, I2))
    # rug
    o = poly([(-170, 900), (420, 560), (1420, 800), (820, 1330)], "#7a2f12") + poly([(-140, 896), (420, 574), (1390, 806), (816, 1300)], "#c65a1e") + "".join(poly([(430 + (x - 430) * k, 900 + (y - 900) * k) for x, y in ((-140, 896), (420, 574), (1390, 806), (816, 1300))], "none", 'stroke="#efb93c" stroke-width="12"') for k in (.93, .8))
    o += "".join(P(f"M{x} {y}l40 22v-34l-22 -12v18", "none", 'stroke="#6e240c" stroke-width="10"') for x, y in ((40, 960), (150, 1016), (260, 1072), (370, 1128), (480, 1184)))
    o += poly([(60, 760), (780, 1160), (1190, 930), (1190, 990), (790, 1215), (50, 800)], "#1c0c06", 'opacity=".45"')
    # inside, back wall and posts
    o += poly([(130, 345), (480, 200), (1190, 440), (1190, 480), (820, 665)], "#23160c") + poly([(270, 300), (480, 215), (1100, 440), (1040, 520)], "#5d4220")
    o += R(222, 236, 44, 150, I) + R(728, 470, 44, 146, I) + R(612, 420, 40, 90, I3) + R(222, 236, 12, 150, I2) + R(728, 470, 12, 146, I2)
    # body
    o += poly([(125, 345), (820, 665), (800, 1066), (112, 702)], G) + poly([(820, 665), (1190, 474), (1160, 876), (800, 1066)], G2)
    o += f'<g transform="matrix(6.8 3.2 -.15 3.5 130 352)">{grain(100, 100, 72, 69)}</g>'
    o += f'<g transform="matrix(3.55 -1.82 -.23 3.92 822 674)">{grain(100, 100, 21, 47)}</g>'
    for k in (1, 2, 3):
        d = f"M{122 - k * 3} {345 + k * 88}L{818 - k * 5} {665 + k * 98}L{1186 - k * 7} {476 + k * 98}"
        o += P(d, "none", 'stroke="#604025" stroke-width="7.5" opacity=".58"')
        o += P(d, "none", 'stroke="#f1c780" stroke-width="4.6" opacity=".65" transform="translate(0 6)"')
    # iron: joints at the corners, plaques on the faces
    for k in range(4):
        y = 405 + k * 80; o += poly([(121 - k * 2, y - 14), (190, y + 28), (120 - k * 2, y + 22)], I)
        y = 720 + k * 88; o += poly([(816 - k * 5, y - 26), (730, y - 22), (780, y + 6), (816 - k * 5, y + 34), (846, y + 4), (890, y - 36)], I)
    for p in ([(268, 566), (296, 562), (328, 600), (318, 706), (332, 748), (240, 702), (258, 676)], [(368, 630), (430, 664), (500, 688), (488, 724), (504, 760), (490, 806), (430, 778), (362, 742), (378, 704), (362, 676)], [(366, 780), (490, 836), (466, 880), (392, 846)], [(556, 722), (584, 716), (622, 756), (618, 866), (636, 916), (536, 868), (554, 838)], [(952, 760), (990, 722), (1034, 720), (1022, 836), (1034, 868), (916, 930), (940, 886)], [(590, 596), (640, 634), (700, 650), (660, 684), (650, 716), (614, 672)], [(914, 640), (960, 640), (1000, 600), (986, 660), (944, 724), (934, 676)], [(212, 420), (262, 446), (302, 480), (270, 506), (232, 470)], [(1044, 590), (1086, 570), (1090, 614), (1050, 640)]):
        o += poly(p, I, f'stroke="{I3}" stroke-width="4" stroke-linejoin="round"')
        o += P("M" + "L".join(f"{x + 5} {y + 7}" for x, y in p[:3]), "none", f'stroke="{I2}" stroke-width="8"')
        x, y = p[1]
        o += f'<circle cx="{x}" cy="{y + 23}" r="7" fill="{I3}"/><circle cx="{x - 2}" cy="{y + 21}" r="3" fill="#bfbcc0"/>'
    # rim
    o += P("M125 345L820 665L1190 474", "none", f'stroke="{C}" stroke-width="30" stroke-linejoin="miter"') + P("M125 361L820 682L1190 491", "none", 'stroke="#8d6c33" stroke-width="6"') + P("M125 345L226 303", "none", f'stroke="{C2}" stroke-width="24"')
    o += P("M148 353l56 25m78 37l21 13m47 20l54 23m154 71l20 6m112 54l53 22m59 27l19 9 44-23m23-11l44-22m93-48l50-26",
           "none", 'stroke="#94764d" stroke-width="5.8" opacity=".56" stroke-linecap="round"')
    # plinth
    o += poly([(78, 698), (112, 690), (800, 1050), (1160, 862), (1180, 880), (790, 1090)], C) + poly([(78, 698), (790, 1088), (782, 1150), (82, 748)], C2) + poly([(790, 1088), (1180, 880), (1182, 926), (782, 1150)], "#e3cd98")
    o += "".join(poly([(x, y), (x + 34, y + 19), (x + 28, y + 60), (x + 4, y + 46)], I) for x, y in ((160, 744), (268, 803), (376, 862), (490, 924), (610, 990))) + "".join(poly([(x, y), (x + 34, y - 18), (x + 26, y + 26), (x + 2, y + 38)], I) for x, y in ((900, 1032), (1040, 957))) + poly([(748, 1066), (790, 1090), (836, 1066), (830, 1122), (782, 1152), (740, 1126)], I)
    o += P("M89 711l44 26m65 40l47 28m80 45l41 14m73 43l32 20m79 48l35 13m82 46l53 23m81 52l68-42m57-30l43-21m105-59l48-28",
           "none", 'stroke="#8b724d" stroke-width="8" opacity=".36" stroke-linecap="round"')
    # lid
    o += poly([(146, 208), (204, 214), (860, 486), (1190, 452), (1190, 492), (862, 526), (150, 232)], "#a98a52")
    o += poly([(258, 116), (204, 218), (146, 208)], "#cfd0dc") + poly([(258, 116), (882, 362), (860, 490), (204, 218)], C) + poly([(882, 362), (1190, 342), (1190, 456), (860, 490)], "#fff6da")
    o += poly([(258, 116), (530, 116), (1190, 340), (882, 362)], G2) + "".join(P(f"M{258 + k * 68} 116L{882 + k * 77} {362 - k * 5}", "none", 'stroke="#a87830" stroke-width="6"') for k in (1, 2, 3))
    o += f'<g transform="matrix(6.26 2.4 2.65 -.10 271 120)">{grain(100, 100, 33, 52)}</g>'
    o += P("M258 116L882 362L1190 342", "none", 'stroke="#fffbe8" stroke-width="8" opacity=".83"')
    o += P("M271 129l31 17m40 15l77 33m57 24l28 16m72 24l62 25m111 50l41 20m126 26l68-9m49 0l50-11",
           "none", 'stroke="#967d52" stroke-width="7.6" opacity=".48" stroke-linecap="round"')
    o += "".join(poly([(x, y), (x + 92, y - 8), (x + 158, y + 16), (x + 60, y + 26)], I) for x, y in ((506, 168), (640, 218), (782, 270)))
    o += poly([(204, 218), (244, 142), (300, 164), (262, 242)], "#e7d3a2") + poly([(806, 332), (882, 362), (860, 490), (784, 458)], "#cfd0dc") + poly([(882, 362), (960, 357), (940, 482), (860, 490)], "#dcdde6")
    # hasp and staple
    o += poly([(404, 486), (520, 530), (530, 590), (566, 648), (470, 634), (392, 588), (346, 540)], I3) + poly([(460, 442), (576, 490), (520, 528), (402, 484)], "#8a8da2") + poly([(384, 518), (464, 550), (440, 560), (396, 546)], "#c9cbd8")
    o += poly([(484, 200), (598, 248), (474, 402), (384, 366)], I) + poly([(484, 200), (510, 212), (408, 376), (384, 366)], I2) + poly([(384, 374), (468, 408), (402, 506), (326, 510), (302, 470)], "#5f6a78", f'stroke="{I3}" stroke-width="8"') + '<circle cx="362" cy="458" r="17" fill="#15151c"/>' + poly([(484, 200), (560, 206), (640, 244), (598, 250)], I3)
    return f'<g transform="translate(524 352) scale(.202)">{o}</g>'


def window(x, y, w, h, fill, c1, c2):
    """menu window: coloured rules above and below, gold scrolls on the corners"""
    o = R(x, y, w, h, fill, 'opacity=".94"') + "".join(R(a, y, 5, h, "#0b0606") for a in (x - 3, x + w - 2))
    for q in (y - 6, y + h - 6): o += R(x - 3, q, w + 6, 13, "#0b0606") + R(x, q + 3, w, 5, c1) + R(x, q + 8, w, 2.4, c2)
    for a in (x - 1, x + w + 1):
        for b in (y, y + h):
            o += R(a - 13, b - 13, 26, 26, "#0b0606")
            f = 1 if a < x + w / 2 else -1
            o += P(f"M{a + 9 * f} {b + 8}H{a - 8 * f}V{b - 8}H{a + 8 * f}V{b + 2}H{a - 1 * f}V{b - 2}", "none", 'stroke="#f7e27a" stroke-width="3.6"')
    return o


def held(c):
    """a stack stops at 99 and turns red there; the little chest shows the full number"""
    if c < 99: return T(str(c), 416, 152, 27, "#fff", w=760)
    o = T("99", 416, 152, 27, "#ff2a20", w=800)
    if c == 99: return o
    g = ["..11111111..", ".1222222221.", "122222222221", "111113311111", "122213312221", "122211112221", "122222222221", "111111111111"]
    return o + grid(g, 462, 132, 2.4, lambda v, i, j: {"1": "#7a1712", "2": "#d8402f", "3": "#ffd9a0"}[v]) + T(str(c), 498, 152, 27, "#fff", w=760, maxw=70)


def box(D):
    days = D["calendar"]; per = 92; pages_ = [days[max(0, e - per):e] for e in range(len(days), 0, -per)][:4]; n = len(pages_); sec = 5
    css = f"@keyframes pg{{0%{{visibility:visible}}{100 / n:.3f}%,100%{{visibility:hidden}}}}.pg{{visibility:hidden;animation:pg {n * sec}s step-end infinite}}" + "".join(f".d{i}{{animation-delay:{(i - n) * sec if i else 0}s}}" for i in range(n)) + "@keyframes hop{0%,49%{transform:none}50%,100%{transform:translateY(-5px)}}.hop{animation:hop .8s infinite}@media(prefers-reduced-motion:reduce){*{animation:none!important}.d0{visibility:visible}}"
    kinds = range(len(items.ITEMS))
    o = "<defs>" + "".join(map(items.symbol, kinds)) + "</defs>" + deck() + gold(1094, 8, f"{D['now']}pt") + chest()
    o += '<ellipse cx="462" cy="592" rx="70" ry="10" fill="#24140a" opacity=".5"/>' + hunter(462, 594, .36)
    o += f'<g class="hop">{ai("Claude", 330, 584, 1)}</g>' + ai("Codex", 234, 566, .95) + ai("Agy", 146, 586, 1) + f'<g class="hop">{ai("Muse", 58, 572, .9)}</g>'
    X, Y, W, H = 764, 62, 492, 630
    o += window(X, Y, W, H, "#352020", "#c22a22", "#5d8a1c") + R(X + 3, Y + 8, W - 6, 46, "#70343a")
    o += T("アイテムボックス", X + 14, Y + 41, 28, "#ecc62e", w=820, maxw=196) + T("1マス＝1日", X + 222, Y + 40, 20, "#f6e9d0", w=740, maxw=96) + key(X + 332, Y + 22, "L") + key(X + W - 32, Y + 22, "R")
    gx, gy, u = X + 11, Y + 62, 47
    cell = lambda x, y: f"M{x + 8} {y}h31l7 7v31l-7 7h-31l-7-7v-31z"
    o += P("".join(cell(gx + i * u, gy + j * u) for j in range(10) for i in range(10)), "#54272c")
    fmt = lambda d: f"{int(d[5:7])}/{int(d[8:])}"
    for k, pg in enumerate(pages_):
        best = max(range(len(pg)), key=lambda i: (pg[i][1], i)); tot = sum(c for _, c in pg)
        cx, cy = gx + best % 10 * u, gy + best // 10 * u
        g = T(f"{k + 1} / {n}", X + 404, Y + 41, 27, "#fff", "m", 680, 2)
        if tot:
            g += P(cell(cx, cy), "#f0bd28")
        for i, (d, c) in enumerate(pg):
            if c: g += items.use(*items.pick(c), gx + i % 10 * u + 3.5, gy + i // 10 * u + 2.5, 40)
        g += R(X + 12, Y + 539, W - 24, 1.6, "#8c5945")
        g += T(f"{fmt(pg[0][0])}〜{fmt(pg[-1][0])}", X + 16, Y + 567, 25, "#f6f0e4", w=720)
        g += T("この期間の貢献", X + 237, Y + 567, 22, "#67b9fa", w=840)
        g += T(f"{tot}回", X + W - 14, Y + 567, 26, "#f6f0e4", "r", 740, maxw=101)
        d, c = pg[best]
        p = window(28, 62, 552, 226, "#1d3c42", "#3f8fa8", "#173a48")
        p += R(48, 84, 76, 76, "#050505", 'stroke="#6d6558" stroke-width="2.4"')
        if c:
            r, col = items.pick(c)
            p += items.use(r, col, 54, 90, 64) + T(items.ITEMS[r][1], 140, 114, 30, "#fff", w=780)
            p += T(f"RARE {r + 1}", 140, 152, 26, "#ecdf3a" if r > 1 else "#fff", w=760)
            lines = (f"{int(d[:4])}年{int(d[5:7])}月{int(d[8:])}日の記録。", "この3か月で最大の収穫となった品。")
        else:
            p += T("この3か月は、まだ空っぽ。", 140, 114, 27, "#fff", w=780)
            lines = ("次の狩りを待っている。",)
        p += T("所持数", 284, 152, 24, "#67b9fa", w=840) + T("×", 392, 152, 26, "#fff", w=700) + held(c)
        for q, t in enumerate((*lines, "活動が多い日ほど、希少な品になる。")):
            p += T(t, 48, 200 + q * 34, 24.4, "#f6f6f2", w=720, maxw=510)
        o += f'<g class="pg d{k}">{g}{p}</g>'
    # legend: few to many
    o += T("1回", X + 16, Y + 604, 20, "#e8dcc8", w=740) + T(f"{items.ITEMS[-1][0]}回〜", X + W - 14, Y + 604, 20, "#e8dcc8", "r", 740)
    o += "".join(items.use(k, items.ITEMS[k][2][0], X + 56 + k * 34, Y + 581, 31) for k in kinds)
    return svg("1年分の活動をアイテムにしたボックス", frame(o, 24, 604, 700, 92) + T("この1年で集めたアイテムです。", 42, 640, 24, "#f6f6f2", w=720) + T(f"3か月ずつ、{n}ページに分かれています。", 42, 676, 24, "#f6f6f2", w=720), css)
