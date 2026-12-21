#!/usr/bin/env python3
"""YouTube thumbnail for the timeline video: the Ktemata device from plate Q, with the title.

    python3 docs/media/youtube/timeline/thumbnail.py   # writes thumbnail.jpg, 1280x720

Needs Pillow and the macOS DIN Condensed / Georgia fonts.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "thumbnail.jpg"
W, H = 1280, 720
BG = (47, 44, 40)          # plate background, 0x2F2C28
AMBER = (232, 168, 48)
SAND = (236, 222, 196)
FONTS = Path("/System/Library/Fonts/Supplemental")

# illustration panel of Q.png, as fractions of the plate
CROP = (0.462, 0.125, 0.928, 1.0)
PANEL_X = 600              # left edge of the illustration on the thumbnail
FADE = 170                 # width of the fade from background into the illustration


def main() -> None:
    plate = Image.open(ROOT / "Q.png").convert("RGB")
    pw, ph = plate.size
    box = tuple(round(f * s) for f, s in zip(CROP, (pw, ph, pw, ph)))
    art = plate.crop(box)
    art = art.resize((round(art.width * H / art.height), H), Image.LANCZOS)

    img = Image.new("RGB", (W, H), BG)
    x0 = W - art.width if PANEL_X + art.width < W else PANEL_X
    img.paste(art, (x0, 0))

    # fade the illustration's left edge into the background
    fade = Image.new("L", (FADE, H))
    for x in range(FADE):
        fade.paste(round(255 * (1 - x / FADE) ** 1.6), (x, 0, x + 1, H))
    img.paste(Image.new("RGB", (FADE, H), BG), (x0, 0), fade)
    ImageDraw.Draw(img).rectangle((0, 0, x0, H), fill=BG)

    d = ImageDraw.Draw(img)
    din = lambda size: ImageFont.truetype(str(FONTS / "DIN Condensed Bold.ttf"), size)
    georgia = ImageFont.truetype(str(FONTS / "Georgia Italic.ttf"), 34)
    left = 64

    d.text((left, 96), "THE CONSERVATION OF", font=din(58), fill=SAND)
    big = 170                      # largest size that keeps KNOWLEDGE clear of the device
    while d.textlength("KNOWLEDGE", font=din(big)) > x0 + FADE // 3 - left:
        big -= 2
    d.text((left, 158), "HUMAN", font=din(big), fill=AMBER)
    d.text((left, 158 + round(big * 0.93)), "KNOWLEDGE", font=din(big), fill=AMBER)
    d.line((left, 520, left + 120, 520), fill=AMBER, width=4)
    d.text((left, 546), "5,000 years of copies —", font=georgia, fill=SAND)
    d.text((left, 590), "and a library in a case", font=georgia, fill=SAND)

    img.save(OUT, quality=92, optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size / 1e3:.0f} kB)")


if __name__ == "__main__":
    main()
