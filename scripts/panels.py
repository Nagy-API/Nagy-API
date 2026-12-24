"""Quieter pieces: model results, the toolbox and the link buttons."""
import random

from dots import FONT, THEMES, dot_path, dot_text, n, svg, text_width


def result_card(theme, title, lines, total, wrong, columns, label, seed=1):
    """A field with one dot per test case. Wrong answers are red and pulse."""
    t = THEMES[theme]
    w, h, left, field_w, field_h = 600, 372, 10, 580, 218
    rows = -(-total // columns)
    pitch = min(field_w / columns, field_h / rows)
    r = pitch * (0.40 if total > 20 else 0.36)
    ox, oy = left + pitch / 2 - (pitch / 2 - r), 66 + pitch / 2 + (field_h - rows * pitch) / 2
    spots = [(ox + (i % columns) * pitch, oy + (i // columns) * pitch) for i in range(total)]
    missed = set(random.Random(seed).sample(range(total), wrong))
    good = [p for i, p in enumerate(spots) if i not in missed]
    bad = [p for i, p in enumerate(spots) if i in missed]
    body = dot_text(title, left - 4, 42, 1.55, t["ink"], 0.6) + dot_path(good, r, t["blue"])
    if bad:
        body += dot_path(bad, r, t["miss"], class_="bad")
    body += "".join(f'<text x="{left}" y="{320 + i * 28}" font-family="{FONT}" font-size="20.5" fill="{t["soft"]}">{line}</text>'
                    for i, line in enumerate(lines))
    css = (f".bad{{animation:b 2.4s ease-in-out infinite alternate}}@keyframes b{{from{{stroke-width:{n(r * 2)}px}}to{{stroke-width:{n(r * 0.9)}px}}}}"
           "@media (prefers-reduced-motion:reduce){.bad{animation:none}}")
    return svg(w, h, label, body, css)


RESULTS = {
    "finsight": dict(
        title="FinSight RAG", lines=["12 questions on four companies’ filings. The right", "page came back in the top five for all 12."],
        total=12, wrong=0, columns=6,
        label="FinSight RAG: 12 test questions, the right page was in the top five results for all 12."),
    "typography": dict(
        title="Typography", lines=["Of every 100 test characters, about 90 are read", "right. Most misses are twins like O and 0."],
        total=100, wrong=10, columns=20, seed=4,
        label="Typography classifier: about 90 of every 100 test characters read right, 94 classes."),
    "titanic": dict(
        title="Titanic", lines=["179 passengers held back for testing:", "148 called right, 31 called wrong."],
        total=179, wrong=31, columns=22, seed=9,
        label="Titanic survival: 179 held-out passengers, 148 predicted right and 31 wrong."),
    "sms-spam": dict(
        title="SMS Spam", lines=["1,031 messages held back for testing:", "5 spam missed, no false alarms."],
        total=1031, wrong=5, columns=52, seed=12,
        label="SMS spam: 1,031 held-out messages, 5 spam missed and no false alarms."),
}

USING = ["Python", "scikit-learn", "pandas", "NumPy", "TensorFlow", "NLTK", "RAG", "ChromaDB", "BM25", "FastAPI",
         "TypeScript", "Next.js", "React", "Tailwind", "GSAP", "NestJS", "Laravel", "PostgreSQL", "MySQL", "Prisma",
         "SQLite", "pytest", "Vercel"]
LEARNING = ["CNNs", "OCR", "Ragas", "Docker"]


def toolbox(theme, layout):
    t = THEMES[theme]
    width, unit, line = (1200, 1.75, 66) if layout == "wide" else (640, 1.7, 62)
    x, y, body, gap = 0, 44, "", 17 * unit
    words = [(w, True) for w in USING] + [(w, False) for w in LEARNING]
    for i, (word, known) in enumerate(words):
        w = text_width(word, unit)
        if x + w > width:
            x, y = 0, y + line
        attrs = dict(class_="w", style=f"animation-delay:{i * 0.45:.2f}s") if known else {}
        body += dot_text(word, x - 2 * unit, y, unit, t["ink"] if known else t["soft"], 0.62 if known else 0.27, **attrs)
        x += w + gap
    cycle = len(USING) * 0.45 + 3
    css = (f".w{{animation:w {cycle:.1f}s infinite}}@keyframes w{{0%{{stroke:{t['ink']}}}4%,7%{{stroke:{t['blue']}}}16%,100%{{stroke:{t['ink']}}}}}"
           "@media (prefers-reduced-motion:reduce){.w{animation:none}}")
    label = "I work with " + ", ".join(USING) + ". Learning next: " + ", ".join(LEARNING) + "."
    return svg(width, y + 16, label, body, css)


def button(theme, name, solid):
    t = THEMES[theme]
    unit, h = 1.12, 52
    w = text_width(name, unit) + 56
    fill, ink = ("#2438e0", "#ffffff") if solid else ("none", t["ink"])
    edge = "" if solid else f' stroke="{t["soft"]}" stroke-opacity=".5" stroke-width="1.5"'
    body = f'<rect x="1" y="1" width="{n(w - 2)}" height="{h - 2}" rx="25" fill="{fill}"{edge}/>' + dot_text(name, 27, 37, unit, ink, 0.66)
    return svg(w, h, name, body)


BUTTONS = {"website": ("youssefnagy.cc", True), "linkedin": ("LinkedIn", False), "kaggle": ("Kaggle", False), "email": ("Email", False)}
