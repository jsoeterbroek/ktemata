#!/usr/bin/env python3
"""Build the 17-slide narrated Ktemata video from the plates and the voice-over clips.

The 21 clips in voice_over/ are grouped into 17 runs, one per plate A..Q, by a DP that
minimises the spread of slide lengths against the mean. Each slide is a slow Ken Burns
push on its plate, dipped to the background colour at both ends, and the master audio is
loudness-normalised to YouTube's -14 LUFS. Slides change inside the silence between
narration runs, so no sentence is cut.

    python3 docs/media/youtube/timeline/build_video.py            # build ktemata_17_slides.mp4
    python3 docs/media/youtube/timeline/build_video.py --dry-run  # print the plan only

    # conservation narration, one clip per plate (see conservation_vo.py)
    python3 docs/media/youtube/timeline/build_video.py --voice-dir voice_over_conservation \
        --out ktemata_timeline_knowledge.mp4

Needs ffmpeg with libx264. Intermediate wavs and segments go to build/ and are removed.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "build"
OUT = ROOT / "ktemata_17_slides.mp4"

PLATES = "ABCDEFGHIJKLMNOPQ"
CLIPS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11a", "11b",
         "12", "13", "14", "15", "16", "17", "18", "19a", "19b"]
SLIDES = len(PLATES)

LEAD = 0.50          # silence before the first word
CLIP_GAP = 0.30      # between clips of the same slide
GROUP_GAP = 0.90     # between slides; the slide change sits in the middle of it
TAIL = 2.00          # after the last word
FADE = 0.35          # dip in/out per slide
FPS = 30
W, H = 1920, 1080
BG = "0x2F2C28"      # plate background, so the dip is invisible against the card field
ZOOM = 0.045         # Ken Burns travel


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def duration(path: Path) -> float:
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "csv=p=0", str(path)]).stdout.strip()
    return float(out)


def decode(path: Path) -> wave.Wave_read:
    """AAC -> 48 kHz 16-bit mono wav, cached beside the source."""
    wav = WORK / (path.stem + ".wav")
    if not wav.exists():
        run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-ac", "1",
             "-ar", "48000", "-c:a", "pcm_s16le", str(wav)])
    return wave.open(str(wav), "rb")


def group_clips(clips: list[str], durs: list[float]) -> list[tuple[int, int]]:
    """Partition the clip order into SLIDES contiguous runs, minimising squared spread."""
    target = sum(durs) / SLIDES
    n = len(durs)
    dp = [[math.inf] * (SLIDES + 1) for _ in range(n + 1)]
    back = [[0] * (SLIDES + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    for i in range(1, n + 1):
        for g in range(1, SLIDES + 1):
            s = 0.0
            for j in range(i - 1, -1, -1):
                s += durs[j]
                cost = dp[j][g - 1] + (s - target) ** 2
                if cost < dp[i][g]:
                    dp[i][g], back[i][g] = cost, j
    groups, i, g = [], n, SLIDES
    while g:
        j = back[i][g]
        groups.append((j, i))
        i, g = j, g - 1
    groups.reverse()
    return groups


def render_video(plates: list[Path], lengths: list[float]) -> Path:
    """One Ken Burns segment per slide, dipped to the background colour, then concatenated."""
    scaled = []
    for i, plate in enumerate(plates):
        frame = WORK / f"plate{i:02d}.png"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(plate), "-frames:v", "1",
             "-vf", f"scale={round(W * 1.25)}:{round(H * 1.25)}:flags=lanczos",
             str(frame)])
        scaled.append(frame)

    segments = []
    for i, length in enumerate(lengths):
        seg = WORK / f"seg{i:02d}.mp4"
        frames = max(1, round(length * FPS))
        zoom = (f"1+{ZOOM}*on/{frames}" if i % 2 == 0
                else f"{1 + ZOOM:.3f}-{ZOOM}*on/{frames}")
        vf = (
            f"zoompan=z='{zoom}':x='iw/2-(iw/zoom)/2':y='ih/2-(ih/zoom)/2'"
            f":d=1:s={W}x{H}:fps={FPS},"
            f"fade=t=in:st=0:d={FADE}:color={BG},"
            f"fade=t=out:st={length - FADE:.3f}:d={FADE}:color={BG},"
            "format=yuv420p"
        )
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(FPS),
             "-t", f"{length:.3f}", "-i", str(scaled[i]), "-vf", vf,
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
             "-profile:v", "high", "-level", "4.1", "-r", str(FPS),
             "-pix_fmt", "yuv420p", str(seg)])
        segments.append(seg)
        print(f"  segment {i + 1}/{len(lengths)}  {PLATES[i]}  {length:.1f}s")

    concat_list = WORK / "segments.txt"
    concat_list.write_text("".join(f"file '{seg}'\n" for seg in segments))
    silent = WORK / "video.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(concat_list), "-c", "copy", str(silent)])
    return silent


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--voice-dir", type=Path,
                    help="one clip per plate, named A.m4a..Q.m4a (e.g. voice_over_conservation)")
    ap.add_argument("--video", type=Path,
                    help="reuse an existing picture track instead of re-rendering")
    args = ap.parse_args()

    plates = [ROOT / f"{name}.png" for name in PLATES]
    names = list(PLATES) if args.voice_dir else CLIPS
    vo_dir = args.voice_dir or ROOT / "voice_over"
    clips = [vo_dir / f"{name}.m4a" for name in names]
    missing = [p.name for p in plates + clips if not p.exists()]
    if missing:
        sys.exit(f"missing sources: {', '.join(missing)}")

    WORK.mkdir(exist_ok=True)
    durs = [duration(c) for c in clips]
    for clip in clips:
        decode(clip)
    groups = ([(i, i + 1) for i in range(SLIDES)] if args.voice_dir
              else group_clips(names, durs))

    # --- audio timeline: lead, clips with gaps, run gap between slides, tail -----------
    events: list[tuple[float, float, Path]] = []   # start, length, source wav
    cursor = LEAD
    starts, ends = [], []
    for gi, (a, b) in enumerate(groups):
        starts.append(cursor)
        for k, ci in enumerate(range(a, b)):
            if k:
                cursor += CLIP_GAP
            events.append((cursor, durs[ci], WORK / (names[ci] + ".wav")))
            cursor += durs[ci]
        ends.append(cursor)
        if gi < len(groups) - 1:
            cursor += GROUP_GAP
    audio_total = cursor + TAIL

    # slide i is on screen from bound[i] to bound[i+1]
    bounds = [0.0]
    for i in range(len(groups) - 1):
        bounds.append((ends[i] + starts[i + 1]) / 2)
    bounds.append(audio_total)
    lengths = [b - a for a, b in zip(bounds, bounds[1:])]

    print(f"{len(groups)} slides, {cursor - TAIL:.1f}s of narration, "
          f"{audio_total:.1f}s total")
    for i, ((a, b), length) in enumerate(zip(groups, lengths)):
        print(f"  {PLATES[i]}  {length:5.1f}s  {names[a:b]}")
    if args.dry_run:
        return 0

    # --- master audio -----------------------------------------------------------------
    narration = WORK / "narration.wav"
    rate = 48000
    written = 0                       # frames, tracked here: wave.tell() is unreliable
    with wave.open(str(narration), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(rate)
        for start, length, src in events:
            want = round(start * rate)
            if want > written:
                out.writeframes(b"\x00\x00" * (want - written))
                written = want
            with wave.open(str(src), "rb") as s:
                assert s.getframerate() == rate, src
                out.writeframes(s.readframes(s.getnframes()))
                written += s.getnframes()
        want = round(audio_total * rate)
        if want > written:
            out.writeframes(b"\x00\x00" * (want - written))

    # Normalise as stereo: the mono source is duplicated at mux, which is +3 LU.
    norm = WORK / "narration_norm.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(narration), "-ac", "2", "-af",
         "loudnorm=I=-14:TP=-1.5:LRA=11", str(norm)])

    # --- picture -----------------------------------------------------------------------
    silent = args.video if args.video else render_video(plates, lengths)

    # --- mux --------------------------------------------------------------------------
    run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(norm),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", "-shortest", str(args.out)])

    shutil.rmtree(WORK, ignore_errors=True)
    info = run(["ffprobe", "-v", "error", "-show_entries",
                "format=duration,size:stream=codec_name,width,height,r_frame_rate",
                "-of", "json", str(args.out)]).stdout
    print(json.dumps(json.loads(info), indent=1))
    print(f"wrote {args.out} ({args.out.stat().st_size / 1e6:.0f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
