# Draws the small pictures of the extension for the website from tools/icons/*.svg
import io
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).parents[1]


ICONS = (
    "ad",
    "browse",
    "live",
    "loop",
    "loop-one",
    "music",
    "pause",
    "play",
    "privacy",
    "search",
    "shorts",
    "shuffle",
    "studio",
)


def main() -> None:
    for name in ICONS:
        svg = (ROOT / f"tools/icons/{name}.svg").read_text("utf-8")
        data = cairosvg.svg2png(svg.encode(), output_width=512, output_height=512)
        Image.open(io.BytesIO(data)).convert("RGBA").save(
            ROOT / f"site/images/{name}.png", optimize=True
        )


if __name__ == "__main__":
    main()
