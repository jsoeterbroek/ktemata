#!/usr/bin/env python3
"""Export the shipped R7 set with FreeCAD: STLs to stl/r7, FreeCAD documents to cad/freecad.

  python3 cad/tools/export.py                                  # the R7 set (tray, decks, lid)
  python3 cad/tools/export.py r7_tray                          # only some R7 parts
  python3 cad/tools/export.py r7_deck_lower r7_deck_upper      # the two flat-printing halves
  python3 cad/tools/export.py r7_deck_td2_5in                  # R7 deck, Touch Display 2 5"
  python3 cad/tools/export.py r7_deck_td2_5in_lower r7_deck_td2_5in_upper  # its two halves
  python3 cad/tools/export.py r7_deck_waveshare_7in            # the superseded Waveshare 7" deck
  python3 cad/tools/export.py --check --host 1400              # build + guards only, write nothing
  python3 cad/tools/export.py r5_deck                          # legacy R5 parts, needs OpenSCAD

The optional decks and every R5 part are skipped unless named. Every STL is binary, centred on
x/y, dropped to z=0 and checked for directed-edge manifoldness. A FreeCAD document holds the part's
solid in its modelled orientation; the source is cad/r7/, so edit that and re-export.
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import freecad_run
import stl

CAD = Path(__file__).resolve().parent.parent
ROOT = CAD.parent
R7_DEFAULT = ["r7_lid_plate", "r7_tray", "r7_deck", "r7_deck_lower", "r7_deck_upper"]
R7_OPTIONAL = ["r7_deck_td2_5in", "r7_deck_td2_5in_lower", "r7_deck_td2_5in_upper",
               "r7_deck_waveshare_7in"]
R5 = ["r5_tray", "r5_deck", "r5_lid_plate", "r5_lid_cover", "r5_lid_cover_test_dimensions",
      "r5_lid_cover_waveshare_7in"]


def show(name, r):
    x, y, z = r["size"]
    print(f'{name:36s} {x:6.1f} x {y:6.1f} x {z:5.1f} mm  {r["tris"]:6d} tris  '
          f'bad edges: {r["bad_edges"]}')
    return r["bad_edges"] == 0


def export_r7(names, check):
    with tempfile.TemporaryDirectory() as td:
        stl_dir, doc_dir = (Path(td),) * 2 if check else (ROOT / "stl" / "r7", CAD / "freecad")
        stl_dir.mkdir(parents=True, exist_ok=True)
        doc_dir.mkdir(parents=True, exist_ok=True)
        results = freecad_run.build(
            [{"part": n, "title": f"ktemata_{n}", "print": True, "stl": stl_dir / f"ktemata_{n}.stl",
              "fcstd": None if check else doc_dir / f"ktemata_{n}.FCStd"} for n in names])
    return all([show(f'ktemata_{r["name"]}', r) for r in results])


def export_r5(name):
    """The frozen R5 parts are still OpenSCAD."""
    out = ROOT / "stl" / "r5" / f"ktemata_{name}.stl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "p.stl"
        r = subprocess.run(["openscad", "-o", str(tmp), "-D", f'PART="{name}"',
                            str(CAD / "export.scad")], capture_output=True, text=True)
        if r.returncode or not tmp.exists():
            sys.exit(r.stderr)
        verts = [tuple(map(float, line.split()[1:4])) for line in tmp.read_text().splitlines()
                 if line.split()[:1] == ["vertex"]]
    lo, hi = [min(c) for c in zip(*verts)], [max(c) for c in zip(*verts)]
    off = (-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])
    verts = [tuple(p[i] + off[i] for i in range(3)) for p in verts]
    tris = [verts[i:i + 3] for i in range(0, len(verts), 3)]
    stl.write(out, tris, f"ktemata_{name}")
    return show(f"ktemata_{name}", stl.report(tris))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("parts", nargs="*", metavar="part")
    ap.add_argument("--host", choices=("1200", "1400"), default="1200", help="host case (R7)")
    ap.add_argument("--check", action="store_true",
                    help="build R7 parts and run the guards without writing files")
    args = ap.parse_args()
    known = R7_DEFAULT + R7_OPTIONAL + R5
    unknown = [p for p in args.parts if p not in known]
    if unknown:
        ap.error(f"unknown part(s) {unknown}: choose from {sorted(known)}")
    if args.host != "1200" and not args.check:
        ap.error("stl/r7 holds the Peli 1200 set: use --check with another --host")
    os.environ["KTEMATA_HOST"] = args.host

    wanted = args.parts or R7_DEFAULT + (R7_OPTIONAL if args.check else [])
    r7 = [p for p in wanted if p not in R5]
    r5 = [p for p in wanted if p in R5]
    if args.check and r5:
        ap.error("--check covers R7 only; use scripts/check_r5.sh for R5")
    ok = export_r7(r7, args.check) if r7 else True
    ok = all([export_r5(p) for p in r5]) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
