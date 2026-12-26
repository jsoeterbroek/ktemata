"""Render shots in headless Blender (see blender_scene.py for the shot format).

Blender is found through $BLENDER, the PATH or the macOS app bundle.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCENE = Path(__file__).resolve().parent / "blender_scene.py"
MAC_APP = "/Applications/Blender.app/Contents/MacOS/Blender"


def find():
    for c in (os.environ.get("BLENDER"), "blender", MAC_APP):
        if c and shutil.which(c):
            return shutil.which(c)
    sys.exit("blender not found: install Blender 5.x or set BLENDER")


def render(shots):
    with tempfile.TemporaryDirectory() as td:
        job, result = Path(td) / "job.json", Path(td) / "result"
        job.write_text(json.dumps({"shots": shots, "result": str(result)}, default=str))
        r = subprocess.run([find(), "--background", "--factory-startup", "--python-exit-code", "1",
                            "--python", str(SCENE), "--", str(job)], capture_output=True, text=True)
        missing = [f for s in shots for f in s["frames"] if not Path(f).exists()]
        if r.returncode or not result.exists() or missing:
            sys.exit(f"Blender render failed {missing[:3]}:\n{(r.stdout + r.stderr)[-4000:]}")
