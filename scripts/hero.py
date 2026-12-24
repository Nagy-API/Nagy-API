"""The banner: the full stop of the headline pours out into four characters and back."""
import math
import random

from dots import THEMES, arabic_tagline, dot_path, dot_text, mix, n, sunflower, svg, text_width

COUNT = 400
SECONDS = 24
R = 5.4


def planet():
    dots = []
    for x, y in sunflower(290, 108):
        light = max(0.0, min(1.0, 0.5 - (x * 0.55 + y * 0.75) / 200))
        color = mix("#8e0a12", "#ee1c25", light * 2) if light < 0.5 else mix("#ee1c25", "#ff8a86", light * 2 - 1)
        dots.append((x, y, 1, color))
    tilt = math.radians(-16)

    def orbit(a):
        ex, ey = 196 * math.cos(a), 50 * math.sin(a)
        return ex * math.cos(tilt) - ey * math.sin(tilt), ex * math.sin(tilt) + ey * math.cos(tilt)

    def hidden(a):
        x, y = orbit(a)
        return math.sin(a) < 0 and math.hypot(x, y) < 116

    ring = [i / 1000 * math.tau for i in range(1000) if not hidden(i / 1000 * math.tau)]
    moon_colors = ["#f3d9d4", "#c9d6e6", "#f0b9c8", "#ee1c25", "#e9e4d6", "#8f93b8"]
    for i in range(11):
        x, y = orbit(ring[int((i + 0.5) * len(ring) / 11)])
        dots.append((x, y, 2.3 if i % 3 else 1.8, moon_colors[i % 6]))
    for i in range(COUNT - len(dots)):
        x, y = orbit(ring[int(i * len(ring) / 99)])
        dots.append((x, y, 0.36, "#8f93b8"))
    return dots


def star(theme):
    body, shade, eye = ("#0b1a40", "#2c4691", "#ffffff") if theme == "light" else ("#ffffff", "#9db2ea", "#0b1a40")
    dots = []
    step = 11
    grid = [((i + (j % 2) / 2) * step, j * step * 0.866) for j in range(-9, 10) for i in range(-9, 10)]
    grid = sorted(grid, key=lambda p: math.hypot(*p))[:280]
    eyes = [(side * (28 if j % 2 else 27.5) + dx, j * step * 0.866) for side in (-1, 1) for j in range(-2, 2)
            for dx in ((-5.5, 5.5) if j % 2 == 0 else (-5.5, 5.5))]
    for x, y in grid:
        is_eye = any(math.hypot(x - ex, y - ey) < 6.2 for ex, ey in eyes)
        shaded = max(0.0, min(1.0, (x * 0.6 + y * 0.8) / 92))
        dots.append((x, y, 1, eye if is_eye else mix(body, shade, shaded)))
    for k in range(12):
        a = k * math.tau / 12 - math.pi / 2
        for row, wide in enumerate((4, 3, 2, 1)):
            for j in range(wide):
                along, across = 104 + row * 13, (j - (wide - 1) / 2) * 11.5
                dots.append((along * math.cos(a) - across * math.sin(a),
                             along * math.sin(a) + across * math.cos(a), 0.95 - row * 0.1, mix(body, shade, 0.35)))
    return dots


def smile_eyes(row, left_cols):
    """Two little arches, each five dots wide and two and a half tall."""
    arch = [(0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 3), (1, 4), (2, 0), (2, 4)]
    return {(row + r, c0 + c) for c0 in left_cols for r, c in arch}


BROWS = smile_eyes(5, (3, 12))
ROBOT_EYES = smile_eyes(6, (5, 14))


def cube():
    dots = []
    for row in range(20):
        for col in range(20):
            u, v = 2.5 + (col + 0.5) * 0.95, 2.5 + (row + 0.5) * 0.95
            brow = (row, col) in BROWS
            mouth = v >= 12.9 and math.hypot(u - 12, v - 12.9) <= 5
            corner = min(col, 19 - col) + min(row, 19 - row)
            x, y = (col - 9.5) * 11.3, (row - 9.5) * 11.3
            if corner == 0:
                x, y = x * 0.955, y * 0.955
            dots.append((x, y, 1, "#1f1a4e" if brow or mouth else mix("#ffd23c", "#f5b400", row / 19)))
    return dots


def robot(theme):
    body, visor = ("#2438e0", "#0c0e1a") if theme == "light" else ("#4a5cff", "#1b2036")
    dark = "#23263a" if theme == "light" else "#a3a9bf"
    dots = []
    for row in range(15):
        for col in range(24):
            corner = min(col, 23 - col) + min(row, 14 - row)
            x, y = (col - 11.5) * 11.3, (row - 7) * 11.3 + 22
            color = mix(body, "#16229a" if theme == "light" else "#2f3fd6", row / 14 * 0.7)
            if 4 <= col <= 19 and 3 <= row <= 11 and min(col - 4, 19 - col) + min(row - 3, 11 - row) > 0:
                color = visor
                if (row, col) in ROBOT_EYES:
                    color = "#e9f3ff"
            if corner < 2:
                x, y = x * 0.95, 22 + (y - 22) * 0.93
            dots.append((x, y, 1, color))
    for i in range(6):
        dots.append((0, -68 - i * 7, 0.8, dark))
    dots += [(x, y - 122, 1, dark) for x, y in sunflower(14, 11.5)]
    for side in (-1, 1):
        dots += [(side * (142 + (i // 5) * 9), 22 + (i % 5 - 2) * 11, 0.9, dark) for i in range(10)]
    return dots


def pair_up(before, after, rng):
    """Order `after` so each dot has a short trip: cheap swap descent, no dependencies."""
    after = after[:]
    rng.shuffle(after)
    cost = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    for _ in range(160_000):
        i, j = rng.randrange(COUNT), rng.randrange(COUNT)
        if cost(before[i], after[j]) + cost(before[j], after[i]) < cost(before[i], after[i]) + cost(before[j], after[j]):
            after[i], after[j] = after[j], after[i]
    return after


CSS = """
.d{animation:m %(t)ss infinite both}
@keyframes m{
0%%,3%%{transform:var(--o);fill:%(blue)s;animation-timing-function:cubic-bezier(.2,.8,.2,1)}
9%%,23%%{transform:var(--p);fill:var(--P);animation-timing-function:cubic-bezier(.65,0,.25,1)}
29%%,43%%{transform:var(--s);fill:var(--S);animation-timing-function:cubic-bezier(.65,0,.25,1)}
49%%,63%%{transform:var(--c);fill:var(--C);animation-timing-function:cubic-bezier(.65,0,.25,1)}
69%%,88%%{transform:var(--r);fill:var(--R);animation-timing-function:cubic-bezier(.7,0,.6,1)}
95%%,100%%{transform:var(--o);fill:%(blue)s}}
.l{opacity:0;animation:l %(t)ss infinite both}
@keyframes l{0%%,7%%{opacity:0}10%%,22%%{opacity:1}25%%,100%%{opacity:0}}
.float{animation:f 6s ease-in-out infinite alternate}
@keyframes f{from{transform:translateY(-5px)}to{transform:translateY(5px)}}
@media (prefers-reduced-motion:reduce){.d{animation:none;transform:var(--r);fill:var(--R)}.float{animation:none}.l{animation:none}.l4{opacity:1}}
"""


def hero(theme, layout):
    t = THEMES[theme]
    rng = random.Random(7)
    if layout == "wide":
        width, height, unit, x0, y1, cx, cy, zoom = 1200, 440, 4.9, -4, 136, 965, 200, 1.0
    else:
        width, height, unit, x0, y1, cx, cy, zoom = 640, 850, 4.75, 16, 130, 320, 590, 1.12
    y2 = y1 + 30 * unit
    line1, line2 = "One idea,", "all the way"
    stop = (x0 + text_width(line2, unit) + 4 * unit, y2 - 2 * unit)

    body = dot_text(line1, x0, y1, unit, t["ink"]) + dot_text(line2, x0, y2, unit, t["ink"])
    body += dot_path(arabic_tagline(x0 + 4, y2 + 82, 2.0), 2.05, t["soft"])
    body += f'<circle cx="{n(stop[0])}" cy="{n(stop[1])}" r="{n(unit * 2.1)}" fill="{t["blue"]}"/>'

    p = planet()
    s = pair_up(p, star(theme), rng)
    c = pair_up(s, cube(), rng)
    r = pair_up(c, robot(theme), rng)
    assert len(p) == len(s) == len(c) == len(r) == COUNT

    def place(dot):
        scale = f" scale({n(dot[2] * zoom) if dot[2] * zoom >= 1 else f'{dot[2] * zoom:.2f}'.lstrip('0')})" if dot[2] * zoom != 1 else ""
        return f"translate({n(cx + dot[0] * zoom)}px,{n(cy + dot[1] * zoom)}px){scale}"

    cloud = []
    for i in range(COUNT):
        a, q = rng.random() * math.tau, rng.random() * 3
        home = f"translate({n(stop[0] + q * math.cos(a))}px,{n(stop[1] + q * math.sin(a))}px)"
        delay = rng.random() * 0.75
        cloud.append(
            f'<circle class="d" r="{R}" style="--o:{home};--p:{place(p[i])};--P:{p[i][3]};--s:{place(s[i])};--S:{s[i][3]};'
            f'--c:{place(c[i])};--C:{c[i][3]};--r:{place(r[i])};--R:{r[i][3]};animation-delay:{delay:.2f}s"/>'
        )
    # Planet dots last to be drawn would hide the moons, so keep the original order.
    body += f'<g class="float">{"".join(cloud)}</g>'

    label_y = cy + 208 * zoom
    for k, name in enumerate(("Euro", "NEXORA", "Blissify", "My AI")):
        w = text_width(name, 1.55)
        body += (f'<g class="l l{k + 1}" style="animation-delay:{k * 0.2 * SECONDS:.1f}s">'
                 + dot_text(name, cx - w / 2, label_y, 1.55, t["ink"], 0.6) + "</g>")

    css = CSS % dict(t=SECONDS, blue=t["blue"])
    return svg(width, height, "One idea, all the way. Dots turn into a planet, a star, a cube and a robot.", body,
               css.replace("\n", ""))
