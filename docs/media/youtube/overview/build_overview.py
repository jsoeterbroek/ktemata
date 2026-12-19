#!/usr/bin/env python3
"""Build the ~10 minute Ktemata overview video (see OVERVIEW.md for the script and shot list).

Sections run in order, one per chapter in plates.CHAPTERS; all but the cold open start on a
chapter card. Each has a planned length and a list of weighted shots: a still (slow
Ken Burns push, letterboxed on the plates' background), the R7 CAD reel, or a video clip. Two
optional drop-ins per section id:

    voice_over/<id>.m4a   narration; the section grows to fit it (plus a short pad)
    footage/<id>.mp4      filmed footage; it replaces the section's shots
    screens/*.mov         screen captures, cut into sections as Cap excerpts (see SECTIONS)

    python3 docs/media/youtube/overview/build_overview.py            # ktemata_overview.mp4
    python3 docs/media/youtube/overview/build_overview.py --dry-run  # timeline only
    python3 docs/media/youtube/overview/build_overview.py --reel     # force a reel re-render

The R7 reel is rendered once from r7_reel.scad (OpenSCAD --animate) to r7_reel.mp4 and reused.
Needs openscad and ffmpeg with libx264. Intermediates go to build/ and are removed.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plates import CHAPTERS  # noqa: E402

HERE = Path(__file__).resolve().parent
TL = HERE.parent / "timeline"         # docs/media/youtube/timeline: plates A..Q
SCREENS = HERE / "screens"            # screen captures and screenshots
MEDIA = HERE.parents[1]               # docs/media: admin and bench photos
REPO = HERE.parents[3]
SITE = REPO / "site" / "img"
WORK = HERE / "build"
OUT = HERE / "ktemata_overview.mp4"
REEL = HERE / "r7_reel.mp4"

W, H, FPS = 1920, 1080, 30
BG = "0x2F2C28"                       # plate background
REEL_BG = "0x1D1F21"                  # OpenSCAD "Tomorrow Night" background, keyed to BG
REEL_S = 20.0                         # reel clip length
REEL_CAMERA = "0,0,110,62,0,200,1000"
FADE = 0.35                           # dip to BG at both ends of every shot
ZOOM = 0.045                          # Ken Burns travel
NARR_PAD = 1.0                        # silence added around a section's narration
TAIL = 2.0

REEL_SHOT = "reel"
CARD_S = 2.5                          # chapter card at the head of each section but the first
PL = HERE / "plates"                  # written by plates.py; regenerated when any is missing
AI_SCREENS = sorted(SCREENS.glob("ktemata_admin_ai_*.png"))
BROWSER_BAR = 86                      # px of tabs and address bar atop every screen grab: cut,
PAGE_CROP = f"1035:872:0:{BROWSER_BAR}"  # as they show private tabs; w:h:x:y of the page


@dataclass(frozen=True)
class Cap:
    """An excerpt of a screen capture, cropped to the page. It plays at its own length."""
    name: str
    start: float
    end: float

    @property
    def path(self) -> Path:
        return SCREENS / self.name

    @property
    def length(self) -> float:
        return self.end - self.start


READER, ADMIN = "ktemata_reader.mov", "ktemata_admin.mov"

# id, planned seconds, [(source, weight)]. Ids and order follow plates.CHAPTERS.
# A Cap takes its own length first (trimmed in proportion if the section is short); stills
# share the rest by weight. Capture timings (s):
#   reader  0 home · 3 "Heming" → Hemingway · 15 "Niet" → Nietzsche, scroll · 31 MIT OCW
#           course · 39 back · 43 The Antichrist · 54 "History" · 64 scroll · 71 De Bello
#           Gallico, contents · 75 Book VI · 79 back · 91 "Jane Aus" → Austen · 107 all volumes
#   admin   0 dashboard · 5 stop Kiwix, confirm · 9 stopped · 13 started · 22 filter "sun"
#           · 30 cleared · 34 scroll the archive list
SECTIONS: list[tuple[str, float, list[tuple[object, float]]]] = [
    ("open",    35, [(TL / "ktemata_proto_r6.png", 1), (SITE / "site_r5_showcase_realistic.png", 1)]),
    ("what",    40, [(TL / "Q.png", 1), (SITE / "site_r5_showcase_rendered.png", 1)]),
    ("parts",   70, [(PL / "bom.png", 25), (REEL_SHOT, REEL_S), (MEDIA / "ups.jpg", 10),
                     (MEDIA / "step3.jpg", 10)]),
    ("case",    45, [(REEL_SHOT, REEL_S), (SITE / "site_r5_exploded.png", 10),
                     (MEDIA / "fan_temp_pcb.png", 10)]),
    ("library", 50, [(PL / "zim.png", 1), (Cap(READER, 0, 34), 0)]),
    ("shelf",   35, [(Cap(READER, 54, 79), 0), (Cap(READER, 91, 104), 0)]),
    ("ai",      45, [(PL / "ai.png", 2)] + [(p, 1) for p in AI_SCREENS[:3]]),
    ("power",   75, [(PL / "runtime.png", 2), (PL / "nomad.png", 2), (SITE / "site_profile.png", 1)]),
    ("solar",   45, [(PL / "solar.png", 2), (SITE / "site_energy.png", 1)]),
    ("share",   40, [(Cap(READER, 106, 117.5), 0), (SITE / "site_readers.png", 1)]),
    ("install", 45, [(Cap(ADMIN, 0, 45.3), 0)]),
    ("honest",  25, [(SITE / "site_r5_showcase_realistic.png", 1)]),
    ("recap",   30, [(PL / "recap.png", 1)]),
]
assert [s[0] for s in SECTIONS] == [c[0] for c in CHAPTERS], "sections must follow plates.CHAPTERS"


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-3000:]}")
    return r


def duration(path: Path) -> float:
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                      "-of", "csv=p=0", str(path)]).stdout.strip())


X264 = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-profile:v", "high",
        "-level", "4.1", "-r", str(FPS), "-pix_fmt", "yuv420p", "-an"]


def fades(length: float) -> str:
    return (f"fade=t=in:st=0:d={FADE}:color={BG},"
            f"fade=t=out:st={length - FADE:.3f}:d={FADE}:color={BG},format=yuv420p")


# ---------------------------------------------------------------- reel
def render_reel() -> None:
    frames = round(REEL_S * FPS)
    fdir = WORK / "reel"
    shutil.rmtree(fdir, ignore_errors=True)
    fdir.mkdir(parents=True)
    print(f"rendering the R7 reel: {frames} frames")
    run(["openscad", "-o", str(fdir / "f.png"), f"--animate={frames}",
         f"--imgsize={W},{H}", "--colorscheme=Tomorrow Night", f"--camera={REEL_CAMERA}",
         str(HERE / "r7_reel.scad")])
    pngs = sorted(fdir.glob("f*.png"))
    if len(pngs) != frames:
        sys.exit(f"reel: expected {frames} frames, got {len(pngs)}")
    for i, p in enumerate(pngs):                         # normalise the numbering
        p.rename(fdir / f"r{i:05d}.png")
    run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", str(fdir / "r%05d.png"),
         "-f", "lavfi", "-i", f"color=c={BG}:s={W}x{H}:r={FPS}",
         "-filter_complex",
         f"[0]colorkey={REEL_BG}:0.02:0.0[k];[1][k]overlay=shortest=1,format=yuv420p",
         *X264, str(REEL)])
    shutil.rmtree(fdir, ignore_errors=True)


# ---------------------------------------------------------------- shots
def still(src: Path, length: float, idx: int) -> Path:
    """Fit inside the frame (with a margin unless it is already 16:9), pad on BG, push in/out."""
    frame = WORK / f"still{idx:03d}.png"
    if not frame.exists():
        w, h = map(int, run(["ffprobe", "-v", "error", "-select_streams", "v",
                             "-show_entries", "stream=width,height", "-of", "csv=p=0",
                             str(src)]).stdout.strip().split(","))
        wide = abs(w / h - W / H) < 0.05
        bw, bh = (W, H) if wide else (round(W * 0.86), round(H * 0.86))
        chrome = f"crop=iw:ih-{BROWSER_BAR}:0:{BROWSER_BAR}," if src.parent == SCREENS else ""
        run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-frames:v", "1", "-vf",
             f"{chrome}scale={bw}:{bh}:force_original_aspect_ratio=decrease:flags=lanczos,"
             f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color={BG},"
             f"scale={round(W * 1.25)}:{round(H * 1.25)}:flags=lanczos", str(frame)])
    seg = WORK / f"seg{idx:03d}.mp4"
    n = max(1, round(length * FPS))
    zoom = f"1+{ZOOM}*on/{n}" if idx % 2 == 0 else f"{1 + ZOOM:.3f}-{ZOOM}*on/{n}"
    vf = (f"zoompan=z='{zoom}':x='iw/2-(iw/zoom)/2':y='ih/2-(ih/zoom)/2'"
          f":d=1:s={W}x{H}:fps={FPS}," + fades(length))
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(FPS),
         "-t", f"{length:.3f}", "-i", str(frame), "-vf", vf, *X264, str(seg)])
    return seg


def clip(src: Path, length: float, idx: int) -> Path:
    """Scale and pad any clip to the frame, looped or trimmed to the shot length."""
    seg = WORK / f"seg{idx:03d}.mp4"
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
          f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color={BG},fps={FPS}," + fades(length))
    run(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", str(src),
         "-t", f"{length:.3f}", "-vf", vf, *X264, str(seg)])
    return seg


def capture(cap: Cap, length: float, idx: int) -> Path:
    """A capture excerpt cropped to the page and fitted to the frame; holds its last frame
    if the shot is longer than the excerpt."""
    seg = WORK / f"seg{idx:03d}.mp4"
    hold = max(0.0, length - cap.length)
    vf = (f"crop={PAGE_CROP},scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
          f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color={BG},fps={FPS},"
          f"tpad=stop_mode=clone:stop_duration={hold:.3f}," + fades(length))
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{cap.start:.3f}", "-i", str(cap.path),
         "-t", f"{length:.3f}", "-vf", vf, *X264, str(seg)])
    return seg


def share(shots: list[tuple[object, float]], body: float) -> list[tuple[object, float]]:
    """Captures take their own length (scaled down to fit); stills share the rest by weight."""
    fixed = sum(s.length for s, _ in shots if isinstance(s, Cap))
    scale = min(1.0, body / fixed) if fixed else 1.0
    rest = body - fixed * scale
    weights = sum(w for s, w in shots if not isinstance(s, Cap))
    if not weights:                                      # captures only: the last one holds
        out = [(s, s.length * scale) for s, _ in shots]
        return out[:-1] + [(out[-1][0], out[-1][1] + rest)]
    return [(s, s.length * scale) if isinstance(s, Cap) else (s, rest * w / weights)
            for s, w in shots]


# ---------------------------------------------------------------- plan
def plan() -> list[dict]:
    """Section lengths (planned, or grown to the narration) and their shots."""
    if not all((PL / f"{n}.png").exists() for n in
               ["bom", "zim", "ai", "runtime", "nomad", "solar", "recap"]
               + [f"card_{c}" for c, _ in CHAPTERS]):
        run([sys.executable, str(HERE / "plates.py")])
    out, t = [], 0.0
    for sid, planned, shots in SECTIONS:
        vo = HERE / "voice_over" / f"{sid}.m4a"
        film = HERE / "footage" / f"{sid}.mp4"
        vo_len = duration(vo) if vo.exists() else 0.0
        length = max(planned, vo_len + 2 * NARR_PAD) if vo_len else planned
        if film.exists():
            shots = [(film, 1.0)]
        missing = [s for s, _ in shots
                   if s != REEL_SHOT and not (s.path if isinstance(s, Cap) else Path(s)).exists()]
        if missing:
            sys.exit(f"{sid}: missing {', '.join(map(str, missing))}")
        card = PL / f"card_{sid}.png"
        head = [(card, CARD_S)] if out else []           # the cold open has no card
        body = length - sum(d for _, d in head)
        out.append(dict(id=sid, start=t, length=length,
                        vo=vo if vo_len else None, vo_len=vo_len,
                        shots=head + share(shots, body)))
        t += length
    return out


def stamp(s: float) -> str:
    return f"{int(s // 60)}:{int(s % 60):02d}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--reel", action="store_true", help="re-render r7_reel.mp4")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    sections = plan()
    total = sum(s["length"] for s in sections) + TAIL
    for s in sections:
        vo = f"vo {s['vo_len']:5.1f}s" if s["vo"] else "no vo   "
        print(f"  {stamp(s['start'])}  {s['id']:<9} {s['length']:5.1f}s  {vo}  "
              f"{len(s['shots'])} shot(s)")
    print(f"  total {stamp(total)}")
    if args.dry_run:
        return 0

    WORK.mkdir(exist_ok=True)
    if args.reel or not REEL.exists():
        render_reel()

    # ---- picture: one segment per shot; the last shot carries the tail
    segs, idx = [], 0
    for si, s in enumerate(sections):
        for k, (src, length) in enumerate(s["shots"]):
            if si == len(sections) - 1 and k == len(s["shots"]) - 1:
                length += TAIL
            if isinstance(src, Cap):
                segs.append(capture(src, length, idx))
            elif src == REEL_SHOT:
                segs.append(clip(REEL, length, idx))
            elif Path(src).suffix.lower() in (".mp4", ".mov", ".mkv"):
                segs.append(clip(Path(src), length, idx))
            else:
                segs.append(still(Path(src), length, idx))
            idx += 1
        print(f"  {s['id']}: {len(s['shots'])} shot(s)")
    lst = WORK / "segments.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in segs))
    picture = WORK / "picture.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c", "copy", str(picture)])

    # ---- sound: each narration clip placed NARR_PAD into its section, normalised to -14 LUFS
    vos = [s for s in sections if s["vo"]]
    audio = WORK / "audio.wav"
    if vos:
        inputs, chains = [], []
        for i, s in enumerate(vos):
            inputs += ["-i", str(s["vo"])]
            ms = round((s["start"] + NARR_PAD) * 1000)
            chains.append(f"[{i}]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay={ms}|{ms}[a{i}]")
        mix = "".join(f"[a{i}]" for i in range(len(vos)))
        run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex",
             ";".join(chains) + f";{mix}amix=inputs={len(vos)}:normalize=0,"
             f"apad=whole_dur={total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[out]",
             "-map", "[out]", "-ar", "48000", "-t", f"{total:.3f}", str(audio)])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
             "anullsrc=r=48000:cl=stereo", "-t", f"{total:.3f}", str(audio)])

    run(["ffmpeg", "-y", "-v", "error", "-i", str(picture), "-i", str(audio),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", "-shortest", str(args.out)])
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"wrote {args.out.relative_to(REPO)}  {stamp(duration(args.out))}  "
          f"{args.out.stat().st_size / 1e6:.0f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
