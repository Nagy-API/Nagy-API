"""A blue ball crosses the contribution calendar, one bounce per month.

Usage: GITHUB_TOKEN=... python contributions.py <login> [output folder]
Standard library only, so the daily workflow has nothing to install.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

from dots import FONT, THEMES, dot_path, dot_text, n, svg, text_width

QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"""
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
SHADES = {"light": ["#d3d7e0", "#a9b2f5", "#7381ee", "#4557e6", "#2438e0"],
          "dark": ["#2b313d", "#35409a", "#4857cf", "#6a7aff", "#a3adff"]}
RADII = [2.4, 5.6, 7.0, 8.4, 9.8]
SECONDS, CROSSING = 26, 0.72  # the ball crosses during the first 72% of the loop


def fetch(login, token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-readme"})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors") or not (payload.get("data") or {}).get("user"):
        raise SystemExit(f"GitHub did not return a calendar: {payload.get('errors') or payload}")
    return payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def month_landings(weeks):
    """(column, month name) for every column where a new month starts, skipping cramped edges."""
    out, seen = [], None
    for col, week in enumerate(weeks):
        date = dt.date.fromisoformat(week["contributionDays"][0]["date"])
        if date.month != seen:
            seen = date.month
            if out and col - out[-1][0] < 3:
                out.pop()
            out.append((col, date.strftime("%b")))
    return out


def render(calendar, theme, layout="wide"):
    wide = layout == "wide"
    t, shades = THEMES[theme], SHADES[theme]
    weeks = calendar["weeks"]
    width, height, pitch, left, top = (1200, 330, 22.2, 14, 150) if wide else (640, 236, 11.9, 8, 124)
    size = pitch / 22.2
    radii, small = [r * size for r in RADII], n(4.8 * size)
    ball, label, highest = (13, 19, 52) if wide else (9, 21, 40)
    x_of = lambda col: left + col * pitch
    last = len(weeks) - 1

    landings = month_landings(weeks)
    stops = [col for col, _ in landings]
    if stops[0] != 0:
        stops.insert(0, 0)
    if last - stops[-1] >= 2:
        stops.append(last)
    if len(stops) == 1:
        stops.append(max(last, 1))
    hops = len(stops) - 1

    def arrival(col):
        """Share of the loop at which the ball is above this column."""
        for i in range(hops):
            if col <= stops[i + 1]:
                return CROSSING * (i + (col - stops[i]) / (stops[i + 1] - stops[i])) / hops
        return CROSSING

    body, css, columns = "", "", ""
    for col, week in enumerate(weeks):
        by_level = {}
        for day in week["contributionDays"]:
            row = (dt.date.fromisoformat(day["date"]).weekday() + 1) % 7
            by_level.setdefault(LEVELS.index(day["contributionLevel"]), []).append((x_of(col), top + row * pitch))
        for level, spots in sorted(by_level.items()):
            if level == 0:
                body += dot_path(spots, radii[0], shades[0])
            else:
                columns += dot_path(spots, radii[level], shades[level], class_=f"k k{level}",
                                    style=f"animation-delay:{arrival(col) * SECONDS:.2f}s")
    body += columns
    for level in range(1, 5):
        full = radii[level] * 2
        css += (f".k{level}{{animation-name:k{level}}}@keyframes k{level}{{0%{{stroke-width:{small}px;stroke:{shades[0]}}}"
                f"1.2%{{stroke-width:{n(full * 1.35)}px;stroke:{t['blue']}}}3.2%,99%{{stroke-width:{n(full)}px;stroke:{shades[level]}}}"
                f"100%{{stroke-width:{small}px;stroke:{shades[0]}}}}}")

    xs, ys, floor = "", "", top - 2 * ball
    for i, col in enumerate(stops):
        at = 100 * CROSSING * i / hops
        xs += f"{at:.2f}%{{transform:translateX({n(x_of(col))}px)}}"
        ys += f"{at:.2f}%{{transform:translateY(0) scale(1.16,.82);animation-timing-function:cubic-bezier(.1,.6,.4,1)}}"
        if i < hops:
            middle = 100 * CROSSING * (i + 0.5) / hops
            lift = min(highest, 20 + (stops[i + 1] - col) * 8)
            ys += f"{middle:.2f}%{{transform:translateY(-{n(lift)}px) scale(1);animation-timing-function:cubic-bezier(.6,0,.9,.4)}}"
    end = 100 * CROSSING
    xs += f"100%{{transform:translateX({n(x_of(last if stops[-1] == last else stops[-1]))}px)}}"
    ys += f"{end + 1.2:.2f}%,97%{{transform:translateY(0) scale(1)}}100%{{transform:translateY(0) scale(0)}}"
    css += (f".k{{animation-duration:{SECONDS}s;animation-iteration-count:infinite;animation-fill-mode:backwards}}"
            f".bx{{animation:bx {SECONDS}s linear infinite}}@keyframes bx{{{xs}}}"
            f".by{{animation:by {SECONDS}s infinite}}@keyframes by{{{ys}}}"
            "@media (prefers-reduced-motion:reduce){.k,.bx,.by{animation:none}}")
    body += (f'<g transform="translate(0 {floor})"><g class="bx" style="transform:translateX({n(x_of(stops[-1]))}px)">'
             f'<g class="by"><circle cy="0" r="{ball}" fill="{t["blue"]}"/></g></g></g>')
    for col, name in landings if wide else landings[::-2]:
        body += (f'<text x="{n(x_of(col) - 7)}" y="{n(top + 6.4 * pitch + label + 8)}" font-family="{FONT}" font-size="{label}" '
                 f'fill="{t["soft"]}">{name}</text>')

    total = f'{calendar["totalContributions"]:,}'
    unit = 1.9
    body += dot_text(total, 0, 44, unit, t["ink"], 0.6)
    body += (f'<text x="{n(text_width(total, unit) + 14)}" y="42" font-family="{FONT}" font-size="22" fill="{t["soft"]}">'
             "contributions in the last year</text>")
    return svg(width, height, f"{total} contributions in the last year", body, css)


def main():
    login = sys.argv[1]
    out = Path(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).parent.parent / "assets")
    calendar = fetch(login, os.environ["GITHUB_TOKEN"])
    for theme in THEMES:
        for layout in ("wide", "narrow"):
            (out / f"contributions-{layout}-{theme}.svg").write_text(
                render(calendar, theme, layout), encoding="utf-8", newline="\n")
    print(f"{calendar['totalContributions']} contributions drawn")


if __name__ == "__main__":
    main()
