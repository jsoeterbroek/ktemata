"""Run a build job in headless FreeCAD (see cad/r8/build.py for the job format).

FreeCAD is found through $FREECADCMD, the PATH or the macOS app bundle.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BUILD = Path(__file__).resolve().parent.parent / "r8" / "build.py"
MAC_APP = "/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd"


def find():
    for c in (os.environ.get("FREECADCMD"), "freecadcmd", "FreeCADCmd", MAC_APP):
        if c and shutil.which(c):
            return shutil.which(c)
    sys.exit("freecadcmd not found: install FreeCAD 1.x or set FREECADCMD")


def build(items):
    """Build every item and return one result dict per item; exits on any failure."""
    with tempfile.TemporaryDirectory() as td:
        job, result = Path(td) / "job.json", Path(td) / "result.json"
        job.write_text(json.dumps({"items": items, "result": str(result)}, default=str))
        r = subprocess.run([find(), str(BUILD)], capture_output=True, text=True,
                           stdin=subprocess.DEVNULL, env={**os.environ, "KTEMATA_JOB": str(job)})
        # freecadcmd can exit 0 after a script error: the result file is the success signal
        if not result.exists():
            sys.exit(f"FreeCAD build failed:\n{(r.stdout + r.stderr)[-4000:]}")
        return json.loads(result.read_text())
