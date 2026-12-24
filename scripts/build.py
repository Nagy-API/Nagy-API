"""Draw every fixed picture. The contribution calendar has its own script."""
from pathlib import Path

import panels
import worlds
from dots import THEMES
from hero import hero

OUT = Path(__file__).parent.parent / "assets"


def pictures():
    for name, draw in worlds.ALL.items():
        yield f"world-{name}", draw()
    for theme in THEMES:
        for layout in ("wide", "narrow"):
            yield f"hero-{layout}-{theme}", hero(theme, layout)
            yield f"toolbox-{layout}-{theme}", panels.toolbox(theme, layout)
        for name, spec in panels.RESULTS.items():
            yield f"result-{name}-{theme}", panels.result_card(theme, **spec)
        for name, (text, solid) in panels.BUTTONS.items():
            yield f"button-{name}-{theme}", panels.button(theme, text, solid)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, markup in pictures():
        (OUT / f"{name}.svg").write_text(markup, encoding="utf-8", newline="\n")
        print(f"{len(markup) / 1024:7.1f} KB  {name}.svg")
