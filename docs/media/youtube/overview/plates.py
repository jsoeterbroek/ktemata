#!/usr/bin/env python3
"""Write the overview's on-screen plates to plates/: chapter cards and the number plates.

The overview follows a practical, number-led format: every chapter opens on a card, and every
figure the narration quotes is on a plate. Figures come from the repo's own documents; change
them there first, then here:

    bom      docs/COMPARISONS.md "Cost" (BOM lines, December 2026)
    zim      Kiwix English Wikipedia (Aug 2026 build); docs/BOM.md note 6 (833 GiB library)
    ai       Ollama library sizes; docs/COMPARISONS.md "Content and software"
    runtime  docs/POWER.md "States and runtime" (calculated, not a discharge run)
    nomad    docs/COMPARISONS.md "Power and runtime"
    solar    docs/POWER.md 24/7 table (3.5 peak-sun-hours, 0.65 derate, 0.85 DoD)
    recap    the numbers above

    python3 docs/media/youtube/overview/plates.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "plates"
BG, FG, MUTED = "#2F2C28", "#E8DCC0", "#9C9283"
AMBER, KHAKI, DIM = "#D9A441", "#8A7A5A", "#4A453E"
FONT = "Georgia"

# id, chapter title. The order is the video's; build_overview.py reads this list.
CHAPTERS = [
    ("open",    "A library that works with the network off"),
    ("what",    "What Ktemata is"),
    ("parts",   "The hardware, part by part"),
    ("case",    "The printed cassette"),
    ("library", "Offline Wikipedia with Kiwix"),
    ("shelf",   "Maps, books and references"),
    ("ai",      "Optional local AI"),
    ("power",   "Power, battery and runtime"),
    ("solar",   "Charging: mains, solar, crank"),
    ("share",   "Sharing it over its own Wi-Fi"),
    ("install", "Install and keep it current"),
    ("honest",  "What it is not"),
    ("recap",   "Recap"),
]


def canvas(title: str, note: str = ""):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    fig.patch.set_facecolor(BG)
    if title:
        fig.text(0.5, 0.90, title, ha="center", color=FG, fontsize=44, family=FONT)
    if note:
        fig.text(0.5, 0.06, note, ha="center", color=MUTED, fontsize=17, family=FONT)
    return fig


def save(fig, name: str) -> None:
    fig.savefig(OUT / f"{name}.png", facecolor=BG)
    plt.close(fig)
    print(f"plates/{name}.png")


def bars(name, title, rows, xmax, note, unit_fmt=None, groups=(), left=0.30, ref=None):
    """Horizontal bars: rows of (label, value, text, colour) top to bottom; None is a gap."""
    fig = canvas(title, note)
    ax = fig.add_axes([left, 0.14, 0.94 - left, 0.68])
    ax.set_facecolor(BG)
    y = len(rows)
    for row in rows:
        y -= 1
        if row is None:
            continue
        label, v, txt, c = row
        lo, hi = v if isinstance(v, tuple) else (v, v)
        ax.barh(y, hi, height=0.66, color=c, alpha=0.45 if hi > lo else 1.0)
        if hi > lo:
            ax.barh(y, lo, height=0.66, color=c)
        ax.text(hi + xmax * 0.012, y, txt, va="center", ha="left", color=FG, fontsize=28,
                family=FONT, zorder=3, bbox=dict(facecolor=BG, edgecolor="none", pad=2))
        ax.text(-xmax * 0.015, y, label, va="center", ha="right", color=FG, fontsize=25,
                family=FONT)
    for gy, g in groups:
        ax.text(-xmax * 0.015, gy, g.upper(), va="center", ha="right", color=MUTED,
                fontsize=19, family=FONT)
    if ref:
        x, txt = ref
        ax.axvline(x, color=FG, lw=2, ls=(0, (4, 4)), zorder=1)
        ax.text(x, len(rows) - 0.35, txt, ha="center", va="bottom", color=FG, fontsize=21,
                family=FONT)
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(rows) - 0.2)
    ax.axis("off")
    save(fig, name)


def chapter_cards() -> None:
    for i, (cid, title) in enumerate(CHAPTERS):
        fig = canvas("")
        fig.text(0.5, 0.56, f"{i:02d}" if i else "", ha="center", color=AMBER, fontsize=40,
                 family=FONT)
        fig.text(0.5, 0.44, title, ha="center", color=FG, fontsize=58, family=FONT)
        fig.text(0.5, 0.36, "KTEMATA", ha="center", color=MUTED, fontsize=18, family=FONT)
        save(fig, f"card_{cid}")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    chapter_cards()

    bars("bom", "About €550–660 in parts", [
        ("Peli 1200 case", (100, 145), "€100–145", KHAKI),
        ("Raspberry Pi 5, 4 GB", 121, "€121", AMBER),
        ("2 × 512 GB NVMe", (80, 120), "€80–120", AMBER),
        ("Touch Display 2, 7\"", 62, "€62", AMBER),
        ("Rii K06 keyboard", 40, "€40", AMBER),
        ("NVMe Base Duo", 40, "€40", AMBER),
        ("UPS Module 3S + 3 × 18650", 37, "€37", AMBER),
        ("12.6 V supply, filament", (40, 50), "€40–50", KHAKI),
        ("SD card, RTC cell, screws, leads", 28, "€28", KHAKI),
    ], 170, "Indicative December 2026 prices, before tax and shipping. Excludes the printer and "
       "tools. Source: docs/COMPARISONS.md")

    bars("zim", "How much library fits", [
        ("Wikipedia, mini", 13, "13 GB", AMBER),
        ("Wikipedia, no pictures", 49, "49 GB", AMBER),
        ("Wikipedia, with pictures", 119, "119 GB", AMBER),
        None,
        ("One 512 GB drive", 512, "512 GB", KHAKI),
        ("Ktemata's full library", 894, "≈ 890 GB", DIM),
        ("Both drives", 1024, "1,024 GB", KHAKI),
    ], 1250, "English Wikipedia ZIMs, Kiwix August 2026 build. Full library 833 GiB. "
       "Sizes change with every build: check download.kiwix.org")

    bars("ai", "A model needs about its size in memory", [
        ("Llama 3.2, 3B  (Ktemata)", 2.0, "2.0 GB", AMBER),
        ("Gemma 3, 4B", 3.4, "3.4 GB", KHAKI),
        ("Gemma 3, 12B", 8.2, "8.2 GB", DIM),
        ("Gemma 3, 27B", 17, "17 GB", DIM),
    ], 20, "Download sizes from the Ollama library. The Pi's 4 GB is shared with the OS and Kiwix.",
       ref=(4, "Pi 5: 4 GB"))

    bars("runtime", "Three 18650 cells: a session, not a day", [
        ("Screen off, Pi up  ·  4.0 W", (6.2, 7.3), "6.2–7.3 h", AMBER),
        ("Idle, screen on  ·  6.2 W", (4.0, 4.7), "4.0–4.7 h", AMBER),
        ("Reading  ·  7.6 W", (3.3, 3.8), "3.3–3.8 h", AMBER),
        ("Browsing + maps  ·  9.8 W", (2.5, 3.0), "2.5–3.0 h", AMBER),
        ("Heavy CPU / video  ·  13.6 W", (1.8, 2.1), "1.8–2.1 h", AMBER),
    ], 9, "33.3 Wh (3.0 Ah cells) to 38.9 Wh (3.5 Ah). Calculated at the 5 V rail, η 0.88, "
       "85 % usable. Not yet a measured discharge. Source: docs/POWER.md", left=0.36)

    bars("nomad", "Same library, different appetite", [
        ("Ktemata R7, reading", 7.6, "7.6 W", AMBER),
        ("NOMAD Deck, normal use", 28, "28 W", KHAKI),
        None,
        ("Ktemata R7, heavy CPU", 13.6, "13.6 W", AMBER),
        ("NOMAD mini PC, loaded", 85, "80–90 W", KHAKI),
    ], 100, "Watts. Ktemata calculated at the 5 V rail; NOMAD from the project's published "
       "builds. Source: docs/COMPARISONS.md", groups=((5.0, "Normal use"), (2.0, "Under load")))

    bars("solar", "Energy per day, and the panel that keeps up", [
        ("Ktemata R7, 4 h reading", 125, "125 Wh  ·  55 W panel", AMBER),
        ("NOMAD mini PC (UM890)", 192, "192 Wh  ·  84 W panel", KHAKI),
        ("NOMAD budget (refurb SFF)", 348, "348 Wh  ·  153 W panel", KHAKI),
        ("NOMAD with RTX 3060", 840, "840 Wh  ·  369 W panel", KHAKI),
    ], 1300, "24/7, AI off. 3.5 peak-sun-hours, 0.65 derate. Ktemata at the pack, NOMAD at the "
       "wall. Source: docs/POWER.md")

    fig = canvas("Recap")
    lines = [
        ("Raspberry Pi 5 in a Peli 1200", "≈ €550–660 in parts, open CAD and scripts"),
        ("Wikipedia 13–119 GB", "two 512 GB drives hold the 833 GiB library"),
        ("Reading on 7.6 W", "3–4 h on three 18650 cells, 6+ h screen off"),
        ("One 12.6 V input", "mains, a 3S solar controller or a crank"),
        ("Its own Wi-Fi", "any phone in the room reads the same library"),
        ("Optional 3B AI", "slow, a librarian, not an oracle"),
    ]
    for i, (a, b) in enumerate(lines):
        y = 0.74 - i * 0.105
        fig.text(0.12, y, a, color=AMBER, fontsize=32, family=FONT)
        fig.text(0.50, y, b, color=FG, fontsize=28, family=FONT)
    fig.text(0.5, 0.07, "ktemata.org  ·  github.com/jsoeterbroek/ktemata", ha="center",
             color=MUTED, fontsize=22, family=FONT)
    save(fig, "recap")


if __name__ == "__main__":
    main()
