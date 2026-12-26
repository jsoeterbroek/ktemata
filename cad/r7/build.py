"""FreeCAD entry point, started by tools/freecad_run.py with a JSON job in $KTEMATA_JOB.

The job is {"items": [...], "result": path}. Each item names a "part" (or carries a "mask" spec) and
where to write it: "stl" and/or "fcstd". An STL is written as modelled, or with "print": true rotated
for the bed, centred on x/y and dropped to z = 0. The result file is only written when every item
succeeded, so the caller never mistakes a half-finished run for a good one.
"""
import json
import os
import sys
from pathlib import Path

CAD = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(CAD), str(CAD / "tools")]

import FreeCAD  # noqa: E402
import MeshPart  # noqa: E402
import stl  # noqa: E402
from r7 import parts  # noqa: E402

# Chord error and angle between facets: finer than a 0.4 mm nozzle resolves.
LINEAR, ANGULAR = 0.02, 0.15


def write_stl(shape, path, name, for_print):
    if for_print:
        b = shape.optimalBoundingBox(False)
        shape = shape.translated(FreeCAD.Vector(-b.Center.x, -b.Center.y, -b.ZMin))
    mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=LINEAR, AngularDeflection=ANGULAR)
    points, facets = mesh.Topology
    stl.write(path, [[tuple(points[i]) for i in f] for f in facets], name)
    return stl.report(stl.read(path))


def write_fcstd(shape, path, name):
    path.unlink(missing_ok=True)       # no .FCBak next to it
    doc = FreeCAD.newDocument(name)
    doc.addObject("Part::Feature", name).Shape = shape
    doc.recompute()
    doc.saveAs(str(path))
    FreeCAD.closeDocument(doc.Name)


def run(item):
    if "mask" in item:
        name, shape, turn = item["name"], parts.mask(item["mask"]), 0
    else:
        name = item["part"]
        shape, turn = parts.build(name), (parts.PARTS.get(name) or parts.STANDINS[name])[1]
    out = {"name": name, "solids": len(shape.Solids), "volume": shape.Volume}
    if item.get("fcstd"):
        write_fcstd(shape, Path(item["fcstd"]), name)
    if item.get("stl"):
        if item.get("print") and turn:
            shape = shape.rotated(FreeCAD.Vector(), parts.X, turn)
        out.update(write_stl(shape, item["stl"], item.get("title", name), item.get("print")))
    return out


job = json.loads(Path(os.environ["KTEMATA_JOB"]).read_text())
results = [run(item) for item in job["items"]]
Path(job["result"]).write_text(json.dumps(results))
