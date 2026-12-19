"""Export the seventeen conservation plates for the site.

The plates are the 16:9 frames in docs/media/youtube/timeline/A..Q.png, used by
site/conservation.html. A..P are the timeline steps; Q is the closing device
plate, placed at the end of the page in "Where Ktemata sits". site/img is
generated and untracked, so this runs from site/build.sh before deploy. Plate L
carries a stray prompt fragment ("~64 px") in its left margin; scrub_l()
rebuilds that margin from sampled paper grain.
"""
from pathlib import Path
import random
import statistics

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs/media/youtube/timeline"
OUT = ROOT / "site/img/conservation"
WIDTH = 1400
QUALITY = 82
PLATES = "ABCDEFGHIJKLMNOPQ"


def scrub_l(im):
    px = im.load()
    sample = [px[x, y] for x in range(0, 205, 3) for y in range(600, 1000, 3)]
    mean = [sum(c[i] for c in sample) / len(sample) for i in range(3)]
    sd = [statistics.pstdev(c[i] for c in sample) for i in range(3)]

    w, h = 212, 240
    random.seed(11)
    fill = Image.new("RGB", (w, h))
    pix = fill.load()
    for y in range(h):
        for x in range(w):
            pix[x, y] = tuple(max(0, min(255, int(mean[i] + random.gauss(0, sd[i]))))
                              for i in range(3))
    fill = fill.filter(ImageFilter.GaussianBlur(0.6))

    # feather every edge except the left one, so the patch dies into the frame border
    mask = Image.new("L", (w, h), 0)
    mp = mask.load()
    for y in range(h):
        for x in range(w):
            edge = min(1, (w - 1 - x) / 8, y / 8, (h - 1 - y) / 8)
            mp[x, y] = 255 if x < 8 and 6 < y < h - 6 else int(255 * max(0, edge))

    im.paste(fill, (0, 340), mask)
    return im


OUT.mkdir(parents=True, exist_ok=True)
for name in PLATES:
    im = Image.open(SRC / f"{name}.png").convert("RGB")
    if name == "L":
        im = scrub_l(im)
    im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
    im.save(OUT / f"{name.lower()}.jpg", quality=QUALITY, progressive=True, optimize=True)

print(f"{len(PLATES)} plates exported to {OUT.relative_to(ROOT)}")
