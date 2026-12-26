#!/usr/bin/env python3
"""Animated R8 reel for the overview video: turntable, the lid opens, the cassette explodes.

    python3 docs/media/youtube/overview/r8_reel.py 0.6 still.png     # one frame at t = 0..1

build_overview.py calls render() for the whole clip. The parts are the real R8 models, placed by
cad/r8/scene.py; the display glass and the K06 are plain stand-ins. Frames have a transparent
background.
"""
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CAD = Path(__file__).resolve().parents[4] / "cad"
sys.path[:0] = [str(CAD), str(CAD / "tools")]
import blender_run  # noqa: E402
import freecad_run  # noqa: E402
from r8 import scene  # noqa: E402

CAMERA = {"target": (0, 0, 110), "tilt": 62, "turn": 200, "distance": 1000}
WORKERS = 3                            # Blender processes sharing the clip


def ramp(t, a, b):
    c = min(1, max(0, (t - a) / (b - a)))
    return c * c * (3 - 2 * c)         # smoothstep


def pose(t):
    """Part matrices at t = 0..1 over the clip: one turn, lid open, explode, hold, back in."""
    return scene.assembly(spin=360 * t, lid=100 * ramp(t, 0.04, 0.22),
                          explode=ramp(t, 0.30, 0.52) - ramp(t, 0.80, 0.97))


def render_at(times, paths, size):
    """Render the frames at the given times."""
    with tempfile.TemporaryDirectory() as td:
        meshes = {p: str(Path(td) / f"{p}.stl") for p in scene.COLORS}
        freecad_run.build([{"part": p, "stl": path} for p, path in meshes.items()])

        def chunk(k):
            poses = [pose(t) for t in times[k::WORKERS]]
            blender_run.render([{"size": size, "camera": CAMERA, "frames": paths[k::WORKERS],
                                 "objects": [{"stl": meshes[p], "color": scene.COLORS[p],
                                              "matrices": [m[p] for m in poses]} for p in meshes]}])

        with ThreadPoolExecutor(WORKERS) as ex:
            list(ex.map(chunk, range(min(WORKERS, len(times)))))


def render(out_dir, frames, size):
    """The whole clip as out_dir/r00000.png, r00001.png, ..."""
    render_at([i / frames for i in range(frames)],
              [str(Path(out_dir) / f"r{i:05d}.png") for i in range(frames)], size)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    render_at([float(sys.argv[1])], [str(Path(sys.argv[2]).resolve())], (1920, 1080))
