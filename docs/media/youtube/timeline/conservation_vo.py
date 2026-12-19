#!/usr/bin/env python3
"""Narrate site/conservation.html as one voice-over clip per plate A..Q.

The page has one figure per plate (img/conservation/a..q.jpg); the paragraphs after a
figure are that plate's narration. The title and opening paragraphs lead into A, "The pattern"
leads into Q, and "Limits of this timeline" is left out. A few spellings are adjusted for
speech (see SPEECH). Clips go to voice_over_conservation/{A..Q}.m4a with the text beside
them as .txt, ready for build_video.py --voice-dir.

    python3 docs/media/youtube/timeline/conservation_vo.py            # synthesise all clips
    python3 docs/media/youtube/timeline/conservation_vo.py --dry-run  # print the slide texts

Needs edge-tts (pip install edge-tts; sends the public page text to Microsoft's TTS
service) and ffmpeg.
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = ROOT.parents[3] / "site" / "conservation.html"
OUT = ROOT / "voice_over_conservation"
VOICE = "en-US-AvaNeural"
RATE = "-6%"

SPEECH = [
    ("κτῆμα ἐς ἀεί", "ktêma es aeí"),
    ("the maintenance job that step P describes", "the maintenance job of the last step"),
    (" See the build for how the case, the power path and the install scripts keep it "
     "running with no network at all.", ""),
]


def clean(fragment: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", "", fragment))
    return re.sub(r"\s+", " ", text).strip()


def slides() -> dict[str, list[str]]:
    src = PAGE.read_text(encoding="utf-8")
    body = src.split("</h1>", 1)[1].split('<h2>Limits of this timeline</h2>', 1)[0]
    tokens = re.finditer(
        r'<img src="img/conservation/([a-q])\.jpg"|<h2>(.*?)</h2>|<p[^>]*>(.*?)</p>',
        body, re.S)
    out: dict[str, list[str]] = {c: [] for c in "ABCDEFGHIJKLMNOPQ"}
    title = clean(re.search(r"<h1>(.*?)</h1>", src, re.S).group(1))
    current, pending = None, [title + "."]   # pending: text waiting for the next figure
    for m in tokens:
        plate, h2, para = m.groups()
        if plate:
            current = plate.upper()
            out[current].extend(pending)
            pending = []
        elif h2 == "The pattern":
            current = None
        elif para is not None:
            text = clean(para)
            (out[current] if current else pending).append(text)
    for key, paras in out.items():
        joined = "\n\n".join(paras)
        for a, b in SPEECH:
            joined = joined.replace(a, b)
        out[key] = joined
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--voice", default=VOICE)
    ap.add_argument("--rate", default=RATE)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    texts = slides()
    empty = [k for k, v in texts.items() if not v]
    if empty:
        sys.exit(f"no narration for plates: {', '.join(empty)}")
    if args.dry_run:
        for k, v in texts.items():
            print(f"--- {k} ({len(v.split())} words)\n{v}\n")
        return 0

    tts = shutil.which("edge-tts")
    if not tts:
        sys.exit("edge-tts not found: pip install edge-tts")
    args.out.mkdir(exist_ok=True)
    for k, text in texts.items():
        txt, mp3, m4a = (args.out / f"{k}{ext}" for ext in (".txt", ".mp3", ".m4a"))
        txt.write_text(text + "\n", encoding="utf-8")
        subprocess.run([tts, "--voice", args.voice, f"--rate={args.rate}",
                        "--file", str(txt), "--write-media", str(mp3)], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-ac", "1",
                        "-ar", "48000", "-c:a", "aac", "-b:a", "128k", str(m4a)],
                       check=True)
        mp3.unlink()
        print(f"  {k}  {len(text.split())} words -> {m4a.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
