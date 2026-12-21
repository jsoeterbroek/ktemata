#!/usr/bin/env python3
"""Narrate the overview: one voice-over clip per section, from the quotes in OVERVIEW.md.

Each "### `<id>`" section's "> " blockquote is that section's narration. A few spellings are
adjusted for speech (see SPEECH). Clips go to voice_over/<id>.m4a with the text beside them as
.txt; build_overview.py picks them up. Same voice as the timeline video
(timeline/conservation_vo.py).

    python3 docs/media/youtube/overview/voice_over.py            # synthesise all clips
    python3 docs/media/youtube/overview/voice_over.py what ai    # only these sections
    python3 docs/media/youtube/overview/voice_over.py --dry-run  # print the texts

Needs edge-tts (pip install edge-tts; sends the script text to Microsoft's TTS service) and
ffmpeg.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "OVERVIEW.md"
OUT = HERE / "voice_over"
VOICE = "en-US-AvaNeural"
RATE = "-6%"

SPEECH = [
    ("Peli 1200", "Peli twelve hundred"),
    ("CC BY-SA", "Creative Commons share-alike"),
    ("UPS Module 3S", "UPS Module three S"),
    ("3S lithium", "three-S lithium"),
    ("R7", "R seven"),
    ("R5", "R five"),
    ("IP67", "I P sixty-seven"),
    ("720 by 1280", "seven twenty by twelve eighty"),
    ("ktemata-kiwix", "Ktemata Kiwix"),
    ("ktemata.org", "ktemata dot org"),
    ("x86", "x eighty-six"),
]


def sections() -> dict[str, str]:
    out: dict[str, str] = {}
    for m in re.finditer(r"^### `(\w+)`.*?\n(.*?)(?=^### |^---|\Z)", SCRIPT.read_text(),
                         re.S | re.M):
        quote = [ln[1:].strip() for ln in m.group(2).splitlines() if ln.startswith(">")]
        text = re.sub(r"\n{3,}", "\n\n", "\n".join(quote)).strip()
        text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)        # unwrap lines, keep paragraphs
        for a, b in SPEECH:
            text = text.replace(a, b)
        out[m.group(1)] = text
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*", help="section ids (default: all)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--voice", default=VOICE)
    ap.add_argument("--rate", default=RATE)
    args = ap.parse_args()

    texts = sections()
    unknown = set(args.ids) - set(texts)
    if unknown:
        sys.exit(f"unknown section ids: {', '.join(sorted(unknown))}")
    todo = {k: v for k, v in texts.items() if not args.ids or k in args.ids}
    if args.dry_run:
        for k, v in todo.items():
            print(f"--- {k} ({len(v.split())} words)\n{v}\n")
        return 0

    tts = shutil.which("edge-tts")
    if not tts:
        sys.exit("edge-tts not found: pip install edge-tts")
    OUT.mkdir(exist_ok=True)
    for k, text in todo.items():
        txt, mp3, m4a = (OUT / f"{k}{ext}" for ext in (".txt", ".mp3", ".m4a"))
        txt.write_text(text + "\n", encoding="utf-8")
        subprocess.run([tts, "--voice", args.voice, f"--rate={args.rate}",
                        "--file", str(txt), "--write-media", str(mp3)], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-ac", "1",
                        "-ar", "48000", "-c:a", "aac", "-b:a", "128k", str(m4a)], check=True)
        mp3.unlink()
        print(f"  {k:<8} {len(text.split()):3d} words -> {m4a.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
