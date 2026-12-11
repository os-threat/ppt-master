"""Rasterize slide-04.png: science-editorial chrome with an empty figure band."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "slide-04.png"

W, H = 1280, 720


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def main() -> None:
    canvas = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(canvas)
    segoe = r"C:\Windows\Fonts\segoeui.ttf"
    segoeb = r"C:\Windows\Fonts\segoeuib.ttf"
    georgia = r"C:\Windows\Fonts\georgia.ttf"
    georgiai = r"C:\Windows\Fonts\georgiai.ttf"

    draw.text((44, 18), "NEED", font=font(segoeb, 12), fill="#C8102E")
    draw.line((44, 38, 92, 38), fill="#C8102E", width=2)
    draw.text(
        (44, 48),
        "We need open, standards-based bridges between government and every business silo",
        font=font(georgia, 18),
        fill="#1A1A1A",
    )
    draw.text(
        (44, 76),
        (
            "Authenticated, encrypted links — built on open source and OASIS "
            "cybersecurity standards — to share sightings, incidents, resources, "
            "intelligence, and playbooks at speed."
        ),
        font=font(georgiai, 13),
        fill="#5A5F66",
    )
    draw.line((44, 100, 1236, 100), fill="#8A8F98", width=1)
    draw.line((44, 656, 1236, 656), fill="#8A8F98", width=1)
    draw.text(
        (44, 666),
        "Why Can't Countries Harden their Cybersecurity Defences?",
        font=font(segoe, 10),
        fill="#8A8F98",
    )
    draw.text((1236, 698), "4", font=font(segoe, 10), fill="#8A8F98", anchor="rt")

    canvas.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
