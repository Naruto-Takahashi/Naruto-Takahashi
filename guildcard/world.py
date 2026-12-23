"""Season and time of day. The drawings are made once in summer daylight, then recoloured here."""
import random

SEASON, NIGHT = "summer", False

# summer colour -> colour in that season
MEADOW = ("#2fa32c", "#279428", "#1f8a24", "#48b53a", "#2a9a2a")
HILLS = ("#23603a", "#174a35", "#1c5438")
GRASS = ("#86a62c", "#6d8f22", "#5b7f1e", "#a4bf3e", "#8fae4a")
LEAVES = ("#2f7d4c", "#3f9659", "#57ad68")
PINES = ("#1f6f8b",)
FLOWER = ("#ffe100", "#eab884", "#f3f1e2")
SWAP = {
    "spring": dict(zip(LEAVES + FLOWER + HILLS, ("#dd7fa6", "#f0a3c0", "#f9c9da", "#ff9ec4", "#fff0b8", "#fff6fa", "#3a7a48", "#2a6242", "#336e45"))),
    "autumn": dict(zip(MEADOW + HILLS + GRASS + LEAVES + FLOWER, ("#b59a35", "#a3862c", "#94762a", "#cbb04a", "#ab8d30", "#8a5a2c", "#6b4226", "#7a4d28", "#b8983a", "#987a2a", "#86661f", "#cbae52", "#bb9a44", "#b3482a", "#d9702c", "#efa03c", "#e8622c", "#ffd98a", "#ffe6c0"))),
    "winter": dict(zip(MEADOW + HILLS + GRASS + LEAVES + FLOWER, ("#e6eef3", "#d3e0e9", "#cfdde7", "#f8fcfd", "#dae6ed", "#7fa3ab", "#5f858f", "#6e949d", "#e8f0f4", "#ccdbe3", "#a9bfca", "#ffffff", "#f4f8fa", "#a9c2cd", "#d3e1e8", "#f5fafb", "#d6344c", "#f6d24a", "#9fcbe0"))),
}


def season_of(month):
    return ("winter", "spring", "summer", "autumn")[month % 12 // 3]


def recolour(svg):
    for a, b in SWAP.get(SEASON, {}).items(): svg = svg.replace(a, b)
    return svg


def falling(n=24, h=720):
    """snow, petals, leaves; fireflies on summer nights"""
    rnd = random.Random(12); o = ""
    if SEASON == "summer":
        if not NIGHT: return ""
        o = "".join(f'<circle cx="{rnd.randint(20, 1260)}" cy="{rnd.randint(300, 690)}" r="{rnd.choice((3, 4, 5))}" fill="#e9ff8a" class="ffl" style="animation-delay:-{rnd.random() * 3:.1f}s"/>' for _ in range(n))
        return "<style>@keyframes ffl{0%,100%{opacity:.1;transform:none}50%{opacity:1;transform:translate(9px,-14px)}}.ffl{animation:ffl 3s infinite ease-in-out}@media(prefers-reduced-motion:reduce){.ffl{animation:none}}</style>" + o
    for k in range(n):
        x, s, d = rnd.randint(0, 1280), rnd.choice((.7, 1, 1.4)), rnd.uniform(7, 13)
        shape = {"winter": f'<circle r="{4.4 * s:.1f}" fill="#fff" opacity=".92"/>', "spring": f'<path d="M0 {-6 * s:.1f}Q{7 * s:.1f} 0 0 {7 * s:.1f}Q{-7 * s:.1f} 0 0 {-6 * s:.1f}Z" fill="#ffc4d8" transform="rotate({rnd.randint(0, 180)})"/>',
                 "autumn": f'<path d="M0 {-8 * s:.1f}L{6 * s:.1f} 0L0 {9 * s:.1f}L{-6 * s:.1f} 0Z" fill="{rnd.choice(("#e0702c", "#c2432a", "#f0ae3c"))}" transform="rotate({rnd.randint(0, 180)})"/>'}[SEASON]
        o += f'<g transform="translate({x} -20)"><g class="fal" style="animation-duration:{d:.1f}s;animation-delay:-{rnd.random() * d:.1f}s">{shape}</g></g>'
    return f"<style>@keyframes fal{{50%{{transform:translate(26px,{h * .5:.0f}px)}}100%{{transform:translate(-8px,{h + 50}px)}}}}.fal{{animation:fal 10s infinite linear}}@media(prefers-reduced-motion:reduce){{.fal{{animation:none}}}}</style>" + o


def night_sky(x=980, y=96, r=46, stars=60, low=230, dark=.6):
    """drawn over a finished landscape: dusk wash, stars, moon"""
    if not NIGHT: return ""
    rnd = random.Random(21)
    o = '<rect width="1280" height="720" fill="#0a1246" opacity="' + str(dark) + '"/>'
    o += "".join(f'<circle cx="{rnd.randint(0, 1280)}" cy="{rnd.randint(0, low)}" r="{rnd.choice((1.4, 1.8, 2.6))}" fill="#fff8dc" opacity="{rnd.choice((.5, .8, 1))}"/>' for _ in range(stars))
    return o + f'<circle cx="{x}" cy="{y}" r="{r * 1.9:.0f}" fill="#fff3b8" opacity=".12"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff0b4"/><circle cx="{x - r * .3:.0f}" cy="{y - r * .2:.0f}" r="{r * .2:.0f}" fill="#ecd690"/><circle cx="{x + r * .34:.0f}" cy="{y + r * .3:.0f}" r="{r * .14:.0f}" fill="#ecd690"/>'


def campfire(x, y, s=1):
    if not NIGHT: return ""
    return f'<g transform="translate({x} {y}) scale({s})"><radialGradient id="cf"><stop offset="0" stop-color="#ffb14a" stop-opacity=".75"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient><ellipse cy="-14" rx="190" ry="120" fill="url(#cf)"/><path d="M-34 4L30 -10l4 8L-30 12ZM34 4L-30 -10l-4 8L30 12Z" fill="#4a2a18"/><style>@keyframes cfl{{50%{{transform:scale(.9,1.12)}}}}.cfl{{animation:cfl .5s infinite}}@media(prefers-reduced-motion:reduce){{.cfl{{animation:none}}}}</style><g class="cfl"><path d="M-24 -4Q-30 -34 -8 -56Q-6 -40 4 -72Q30 -40 24 -4Z" fill="#ff6a22"/><path d="M-12 -4Q-14 -24 0 -42Q14 -24 12 -4Z" fill="#ffd24a"/></g></g>'
