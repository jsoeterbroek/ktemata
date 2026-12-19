#!/usr/bin/env python3
"""Write nomad_plate.png: Ktemata R7 vs Project NOMAD power draw, for the overview's `nomad` section.

Figures are the ones docs/COMPARISONS.md ("Power and runtime") and docs/POWER.md publish:
Ktemata's are calculated at the 5 V rail; NOMAD's Deck figure is measured, its server range is
the project's own. Change them there first, then here.

    python3 docs/media/youtube/overview/nomad_plate.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "nomad_plate.png"
BG, FG, MUTED = "#2F2C28", "#E8DCC0", "#9C9283"
AMBER, KHAKI = "#D9A441", "#8A7A5A"

# (group, label, watts, text, colour)
ROWS = [
    ("Normal use", "Ktemata R7, reading", 7.6, "7.6 W", AMBER),
    ("Normal use", "NOMAD Deck", 28, "28 W", KHAKI),
    ("Under load", "Ktemata R7, heavy CPU", 13.6, "13.6 W", AMBER),
    ("Under load", "NOMAD server", 85, "80–90 W", KHAKI),
]

fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=100)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ys = [5, 4, 1.8, 0.8]
for y, (_, label, w, txt, c) in zip(ys, ROWS):
    ax.barh(y, w, height=0.72, color=c)
    ax.text(w + 1.2, y, txt, va="center", ha="left", color=FG, fontsize=30, family="Georgia")
    ax.text(-1.5, y, label, va="center", ha="right", color=FG, fontsize=26, family="Georgia")
for y, g in ((5.85, "Normal use"), (2.65, "Under load")):
    ax.text(-1.5, y, g.upper(), va="center", ha="right", color=MUTED, fontsize=20,
            family="Georgia")
ax.set_xlim(0, 100)
ax.set_ylim(0, 6.6)
ax.axis("off")
fig.suptitle("Same library, different appetite", color=FG, fontsize=44, family="Georgia",
             y=0.93)
fig.text(0.5, 0.07, "Watts. Ktemata calculated at the 5 V rail; NOMAD from the project's "
         "published builds. Sources: docs/COMPARISONS.md", ha="center", color=MUTED,
         fontsize=17, family="Georgia")
fig.subplots_adjust(left=0.30, right=0.94, top=0.82, bottom=0.14)
fig.savefig(OUT, facecolor=BG)
print(OUT.name)
