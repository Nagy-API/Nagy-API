"""Four small scenes, one per world on youssefnagy.cc."""
import math
import random

from dots import FONT, dot_path, dot_text, n, sunflower, svg

W, H = 600, 400


def frame(name, lines, title_color, text_color, background, scene, css, label):
    body = (
        f'<defs><clipPath id="card"><rect width="{W}" height="{H}" rx="30"/></clipPath></defs>'
        f'<g clip-path="url(#card)">{background}{scene}'
        + dot_text(name, 27, 318, 2.35, title_color, 0.56)
        + "".join(f'<text x="34" y="{353 + i * 27}" font-family="{FONT}" font-size="20.5" font-weight="500" '
                  f'fill="{text_color}">{line}</text>' for i, line in enumerate(lines))
        + "</g>"
    )
    css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    return svg(W, H, label, body, " ".join(css.split()))


def stars(rng, count, height, color):
    out = ""
    for k in range(3):
        pts = [(rng.uniform(10, W - 10), rng.uniform(10, height)) for _ in range(count // 3)]
        out += dot_path(pts, 0.8 + k * 0.45, color, class_="tw", style=f"animation-delay:-{k * 1.7}s")
    return out


TWINKLE = ".tw{animation:tw 5s ease-in-out infinite alternate}@keyframes tw{from{opacity:.9}to{opacity:.25}}"


def euro():
    rng = random.Random(3)
    cx, cy, radius = 400, 142, 84
    spin = []
    for row in range(-8, 9):
        lat = row / 9 * math.pi / 2
        half, y = radius * 0.985 * math.cos(lat), radius * 0.985 * math.sin(lat)
        around = max(4, round(30 * math.cos(lat)))
        for k in range(around):
            phase = (k + (row % 2) / 2) / around
            spin.append(f'<circle class="s" cy="{n(y)}" r="2.5" style="--a:{n(half)}px;--z:-{n(half)}px;'
                        f'animation-delay:-{phase * 16:.2f}s"/>')
    colors = ["#ffffff", "#f3d9d4", "#c9d6e6", "#f0b9c8", "#ff5a60", "#e9e4d6", "#8f93b8", "#ffffff", "#f0b9c8", "#c9d6e6", "#e9e4d6"]
    sizes = [11, 9, 13, 8, 10, 12, 8, 9, 12, 10, 11]
    orbit_x, flat = 172, 0.3

    def moons(layer):
        out = ""
        for i in range(11):
            a = i * 360 / 11
            out += (f'<g transform="rotate({n(a)}) translate({orbit_x} 0) rotate({n(-a)})"><g class="un">'
                    f'<circle transform="scale(1 {1 / flat:.4f})" r="{sizes[i]}" fill="{colors[i]}"/></g></g>')
        return (f'<g clip-path="url(#{layer})"><g transform="rotate(-16) scale(1 {flat})"><g class="orb">{out}</g></g></g>')

    ring = [(orbit_x * math.cos(a), orbit_x * flat * math.sin(a)) for a in (i / 90 * math.tau for i in range(90))]
    back = dot_path([p for p in ring if p[1] < 0], 1.1, "#c9cbe0", opacity=".7", transform="rotate(-16)")
    front = dot_path([p for p in ring if p[1] >= 0], 1.1, "#c9cbe0", opacity=".7", transform="rotate(-16)")
    scene = (
        '<defs><radialGradient id="g" cx=".34" cy=".28" r=".8"><stop stop-color="#ff4d50"/><stop offset=".55" stop-color="#e01620"/>'
        '<stop offset="1" stop-color="#7d0810"/></radialGradient>'
        '<radialGradient id="v" cx=".34" cy=".28" r=".85"><stop offset=".5" stop-color="#3a0208" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#3a0208" stop-opacity=".75"/></radialGradient>'
        '<clipPath id="bk"><rect x="-260" y="-260" width="520" height="261" transform="rotate(-16)"/></clipPath>'
        '<clipPath id="fr"><rect x="-260" y="-1" width="520" height="261" transform="rotate(-16)"/></clipPath></defs>'
        f'<g transform="translate({cx} {cy})">{back}{moons("bk")}<circle r="{radius}" fill="url(#g)"/>'
        f'<g fill="#ff9a94">{"".join(spin)}</g><circle r="{radius + 1}" fill="url(#v)"/>{front}{moons("fr")}</g>'
    )
    css = TWINKLE + """
    .s{animation:sp 16s infinite;opacity:0}
    @keyframes sp{0%{transform:translateX(var(--z));opacity:.75;animation-timing-function:cubic-bezier(.36,0,.64,1)}
    50%{transform:translateX(var(--a));opacity:.75;animation-timing-function:step-end}50.01%,100%{transform:translateX(var(--z));opacity:0}}
    .orb{animation:o 30s linear infinite}.un{animation:o 30s linear infinite reverse}@keyframes o{to{transform:rotate(360deg)}}
    """
    background = f'<rect width="{W}" height="{H}" fill="#10101d"/>' + stars(rng, 60, 380, "#ffffff")
    return frame("Euro", ["Seven websites, two systems, an app and", "an AI layer for one group of companies."],
                 "#ffffff", "#b9bcd3", background, scene, css,
                 "Euro: seven websites, two systems, an app and an AI layer for one group of companies.")


def nexora():
    rng = random.Random(5)
    cx, cy = 410, 138
    disc, step = [], 7.6
    for j in range(-10, 11):
        for i in range(-10, 11):
            x, y = (i + (j % 2) / 2) * step, j * step * 0.866
            if math.hypot(x, y) <= 66 and not any(((x - ex) / 9) ** 2 + ((y + 3) / 15) ** 2 <= 1 for ex in (-21, 21)):
                disc.append((x, y))
    spikes = []
    for k in range(12):
        a = k * math.tau / 12
        for row, wide in enumerate((5, 4, 4, 3, 2, 2, 1)):
            for j in range(wide):
                along, across = 76 + row * 6.6, (j - (wide - 1) / 2) * 7.2
                spikes.append((along * math.cos(a) - across * math.sin(a), along * math.sin(a) + across * math.cos(a)))
    sea = ""
    for row in range(9):
        y, gap = 266 + row * 15, 11 + row * 1.6
        pts = [(x + rng.uniform(-3, 3), y) for x in [i * gap for i in range(int(W / gap) + 2)] if rng.random() < 0.72]
        sea += dot_path(pts, 1.2 + row * 0.14, "#5b7be0", opacity=f"{0.6 - row * 0.05:.2f}", class_="wv", style=f"animation-delay:-{row * 0.6:.1f}s")
    glint = [(cx + rng.gauss(0, 16 + row * 7), 266 + row * 15) for row in range(4) for _ in range(9)]
    scene = (
        '<defs><linearGradient id="nt" x2="0" y2="1"><stop stop-color="#071230"/><stop offset="1" stop-color="#12306f"/></linearGradient>'
        '<linearGradient id="dw" x2="0" y2="1"><stop stop-color="#30408f"/><stop offset=".36" stop-color="#c9608a"/>'
        '<stop offset=".64" stop-color="#ff9a5c"/></linearGradient>'
        '<radialGradient id="gl"><stop stop-color="#fff" stop-opacity=".32"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>'
        f'<rect width="{W}" height="{H}" fill="url(#nt)"/><g class="nite">{stars(rng, 54, 240, "#ffffff")}</g>'
        f'<rect class="dawn" width="{W}" height="{H}" fill="url(#dw)"/>'
        f'<g transform="translate({cx} {cy})"><circle r="170" fill="url(#gl)"/>'
        f'<g class="sun"><g class="rot">{dot_path(spikes, 2.9)}</g>{dot_path(disc, 3.4)}</g>'
        f'<g class="eyes"><ellipse cx="-21" cy="-3" rx="7" ry="12"/><ellipse cx="21" cy="-3" rx="7" ry="12"/></g></g>'
        f'<rect y="256" width="{W}" height="150" fill="#050c22"/>{sea}'
        f'<g class="glint">{dot_path(glint, 1.7)}</g>'
    )
    css = TWINKLE + """
    .dawn{opacity:0;animation:dawn 18s ease-in-out infinite}@keyframes dawn{0%,30%{opacity:0}52%,82%{opacity:1}100%{opacity:0}}
    .nite{animation:nite 18s ease-in-out infinite}@keyframes nite{0%,30%{opacity:1}50%,84%{opacity:0}100%{opacity:1}}
    .sun,.glint{stroke:#eef3ff;animation:sun 18s ease-in-out infinite}@keyframes sun{0%,30%{stroke:#eef3ff}52%,82%{stroke:#ffd35c}100%{stroke:#eef3ff}}
    .rot{animation:rot 40s linear infinite}@keyframes rot{to{transform:rotate(360deg)}}
    .eyes{fill:#0b1a40;animation:bl 4.5s infinite;transform-origin:0 -3px}@keyframes bl{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.08)}}
    .wv{animation:wv 6s ease-in-out infinite alternate}@keyframes wv{from{transform:translateX(-7px)}to{transform:translateX(7px)}}
    """
    return frame("NEXORA", ["The agency’s own site, the system its team", "works in, and REDAHAB, a retreat by the sea."],
                 "#ffffff", "#c5d1f2", "", scene, css,
                 "NEXORA: the agency’s own site, the system its team works in, and REDAHAB, a retreat by the sea.")


FACES = {
    "smile": ["............", "............", "..##....##..", ".#..#..#..#.", "............", "............",
              "..########..", "..########..", "...######...", "....####....", "............", "............"],
    "play": ["............", "..##....##..", ".#..#..#..#.", "............", "....##......", "....####....",
             "....######..", "....######..", "....####....", "....##......", "............", "............"],
    "check": ["............", "..##....##..", ".#..#..#..#.", "............", ".........##.", "........###.",
              ".##....###..", ".###..###...", "..######....", "...####.....", "....##......", "............"],
    "ticket": ["............", "..##....##..", ".#..#..#..#.", "............", ".####.#####.", ".####.#####.",
               "..###.####..", "..###.####..", ".####.#####.", ".####.#####.", "............", "............"],
}


def blissify():
    pitch, r = 9.6, 4.75
    half = 5.5 * pitch
    grid = lambda keep: [((c - 5.5) * pitch, (q - 5.5) * pitch) for q in range(12) for c in range(12) if keep(q, c)]
    corner = lambda q, c: min(q, 11 - q) + min(c, 11 - c) == 0
    base = (f'<rect x="{n(-half - 3)}" y="{n(-half - 3)}" width="{n(2 * half + 6)}" height="{n(2 * half + 6)}" rx="16" fill="#eeb100"/>'
            + dot_path(grid(lambda q, c: not corner(q, c)), r, "#ffcf2b"))
    faces = "".join(
        f'<g class="fc" style="animation-delay:{(i * 2.5 - 1.4) - (10 if i else 0):.1f}s"{"" if i == 0 else " opacity=" + chr(34) + "0" + chr(34)}>'
        + dot_path(grid(lambda q, c, rows=rows: rows[q][c] == "#"), r, "#1f1a4e") + "</g>"
        for i, rows in enumerate(FACES.values()))
    floor = 238
    scene = (
        f'<rect y="{floor - 14}" width="{W}" height="{H}" fill="#cdc6ea"/>'
        f'<g class="hx"><g transform="translate(262 {floor + 4})"><ellipse class="sh" rx="58" ry="8" fill="#1f1a4e" opacity=".22"/></g>'
        f'<g transform="translate(262 {n(floor - half - 3)})"><g class="hy"><g class="sq"><g class="rt">{base}{faces}</g></g></g></g></g>'
    )
    # One hop every 2.5s, two to the right and two back, a new face each time.
    css = f"""
    .hx{{animation:hx 10s infinite}}
    @keyframes hx{{0%,6%{{transform:translateX(0);animation-timing-function:linear}}16%,31%{{transform:translateX(105px);animation-timing-function:linear}}
    41%,56%{{transform:translateX(210px);animation-timing-function:linear}}66%,81%{{transform:translateX(105px);animation-timing-function:linear}}91%,100%{{transform:translateX(0)}}}}
    .hy{{animation:hy 2.5s infinite}}
    @keyframes hy{{0%,24%{{transform:translateY(0);animation-timing-function:cubic-bezier(.15,.6,.4,1)}}44%{{transform:translateY(-92px);animation-timing-function:cubic-bezier(.6,0,.85,.4)}}64%,100%{{transform:translateY(0)}}}}
    .sq{{transform-origin:0 {n(half + 3)}px;animation:sq 2.5s infinite}}
    @keyframes sq{{0%,8%{{transform:scale(1)}}20%{{transform:scale(1.1,.86)}}30%{{transform:scale(.95,1.07)}}44%,62%{{transform:scale(1)}}69%{{transform:scale(1.12,.84)}}79%{{transform:scale(.97,1.04)}}88%,100%{{transform:scale(1)}}}}
    .rt{{animation:rt 10s infinite}}
    @keyframes rt{{0%,6%{{transform:rotate(0)}}16%,31%{{transform:rotate(360deg)}}41%,56%{{transform:rotate(720deg)}}66%,81%{{transform:rotate(360deg)}}91%,100%{{transform:rotate(0)}}}}
    .sh{{animation:sh 2.5s infinite}}@keyframes sh{{0%,24%{{transform:scale(1)}}44%{{transform:scale(.55)}}64%,100%{{transform:scale(1)}}}}
    .fc{{animation:fc 10s infinite both}}@keyframes fc{{0%,24.9%{{opacity:1}}25%,100%{{opacity:0}}}}
    """
    background = f'<rect width="{W}" height="{H}" fill="#e4deff"/>'
    return frame("Blissify", ["A learning platform and a seminar,", "each with a whole system behind it."],
                 "#1f1a4e", "#413b75", background, scene, css,
                 "Blissify: a learning platform and a seminar, each with a whole system behind it.")


SCREENS = {
    "ship": ["..........#.........", "..........##........", ".......#..###.......", ".......#..####......", "....#######.........",
             "....#.#.#.#.........", ".################...", "..##############....", "...############.....", "....................", ".##..##..##..##..##."],
    "report": ["....###########.....", "....#.........##....", "....#..........#....", "....#.......#..#....", "....#.......#..#....",
               "....#....#..#..#....", "....#....#..#..#....", "....#.#..#..#..#....", "....#.#..#..#..#....", "....#..........#....", "....############...."],
    "letter": ["....................", ".........##.........", "........####........", ".......##..##.......", ".......##..##.......",
               "......##....##......", "......########......", ".....##########.....", ".....##......##.....", "....##........##....", "...................."],
    "message": ["...##############...", "...##..........##...", "...#.##......##.#...", "...#...##..##...#...", "...#.....##.....#...",
                "...#............#...", "...#............#...", "...#............#...", "...##############...", "....................", "...................."],
    "eyes": ["....................", "....................", "....................", "....###......###....", "...#...#....#...#...",
             "...#...#....#...#...", "....................", "....................", "....................", "....................", "...................."],
}


def my_ai():
    cx, cy, pitch = 400, 142, 9.4
    body = [((c - 11.5) * pitch, (q - 7.5) * pitch) for q in range(16) for c in range(24)
            if min(c, 23 - c) + min(q, 15 - q) > 1]
    sx, sy = 7.7, 7.7
    pixels = lambda rows: [((c - 9.5) * sx, (q - 5) * sy) for q, row in enumerate(rows) for c, v in enumerate(row) if v == "#"]
    every = [((c - 9.5) * sx, (q - 5) * sy) for q in range(11) for c in range(20)]
    balls = [("#ee1c25", 262), ("#1aa36f", 336), ("#ffc70a", 474), ("#7a4dff", 548)]
    beat, total = 4, 16
    screens, throws = "", ""
    for i, key in enumerate(("ship", "report", "letter", "message")):
        color, bx = balls[i]
        wait = i * beat
        screens += f'<g class="pic" opacity="0" style="animation-delay:{wait}s">{dot_path(pixels(SCREENS[key]), 3.1, "#e9f3ff")}</g>'
        dx = cx - bx
        throws += (f'<g transform="translate({bx} 246)"><ellipse cy="15" rx="15" ry="3" fill="#0a0b14" opacity=".16"/>'
                   f'<g class="bx" style="--x:{dx}px;animation-delay:{wait}s"><g class="by" style="animation-delay:{wait}s">'
                   f'<circle r="14" fill="{color}"/>{dot_path(sunflower(12, 11), 1.3, "#ffffff", opacity=".55")}</g></g></g>')
    scene = (
        f'<rect y="232" width="{W}" height="{H}" fill="#d9dbe1"/>'
        f'<ellipse cx="{cx}" cy="236" rx="104" ry="8" fill="#0a0b14" opacity=".14"/>'
        f'<g transform="translate({cx} {cy})"><g class="bob"><path d="M0 -76V-100" stroke="#23263a" stroke-width="6"/>'
        f'<circle class="ant" cy="-106" r="11" fill="#23263a"/>'
        f'<rect x="-128" y="-18" width="14" height="46" rx="7" fill="#23263a"/><rect x="114" y="-18" width="14" height="46" rx="7" fill="#23263a"/>'
        f'<rect x="-113" y="-76" width="226" height="152" rx="40" fill="#1b2bc0"/>{dot_path(body, 4.3, "#3448f5")}'
        f'<rect x="-86" y="-51" width="172" height="102" rx="24" fill="#0c0e1a"/>{dot_path(every, 1.3, "#2a2f49")}'
        f'<g class="eye"><g class="wink">{dot_path(pixels(SCREENS["eyes"]), 3.3, "#e9f3ff")}</g></g>{screens}</g></g>{throws}'
    )
    css = f"""
    .bx{{animation:bx {total}s infinite both}}.by{{animation:by {total}s infinite both}}
    @keyframes bx{{0%{{transform:translateX(0);animation-timing-function:linear}}5%,17%{{transform:translateX(var(--x));animation-timing-function:linear}}22%,100%{{transform:translateX(0)}}}}
    @keyframes by{{0%{{transform:translateY(0) scale(1);animation-timing-function:cubic-bezier(.2,.7,.4,1)}}3.4%{{transform:translateY(-168px) scale(1);animation-timing-function:cubic-bezier(.6,0,.9,.5)}}
    5%{{transform:translateY(-104px) scale(.2);opacity:1}}5.1%,16.9%{{transform:translateY(-104px) scale(.2);opacity:0}}17%{{transform:translateY(-104px) scale(.2);opacity:1;animation-timing-function:cubic-bezier(.2,.7,.4,1)}}
    18.4%{{transform:translateY(-150px) scale(1);animation-timing-function:cubic-bezier(.6,0,.9,.5)}}22%{{transform:translateY(0) scale(1);animation-timing-function:ease-out}}23%{{transform:translateY(-14px)}}24%,100%{{transform:translateY(0) scale(1)}}}}
    .pic{{animation:pic {total}s infinite both}}@keyframes pic{{0%,5.4%{{opacity:0}}6%,16%{{opacity:1}}16.6%,100%{{opacity:0}}}}
    .eye{{animation:eye {beat}s infinite both}}@keyframes eye{{0%,20%{{opacity:1}}21.6%,66%{{opacity:0}}67%,100%{{opacity:1}}}}
    .wink{{transform-origin:0 -8px;animation:wk {beat}s infinite}}@keyframes wk{{0%,84%,94%,100%{{transform:scaleY(1)}}89%{{transform:scaleY(.1)}}}}
    .bob{{transform-origin:0 76px;animation:bob {beat}s infinite both}}@keyframes bob{{0%,19%{{transform:scale(1)}}22%{{transform:scale(1.05,.93)}}28%{{transform:scale(.98,1.03)}}34%,100%{{transform:scale(1)}}}}
    .ant{{animation:ant {beat}s infinite}}@keyframes ant{{0%,20%{{fill:#23263a}}23%,64%{{fill:#ff5a60}}68%,100%{{fill:#23263a}}}}
    """
    background = f'<rect width="{W}" height="{H}" fill="#edeff2"/>'
    return frame("My AI", ["Four machine learning projects", "I built because I wanted to know."],
                 "#0a0b14", "#4a4f63", background, scene, css,
                 "My AI: four machine learning projects I built because I wanted to know.")


ALL = {"euro": euro, "nexora": nexora, "blissify": blissify, "my-ai": my_ai}
