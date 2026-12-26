# AGENTS.md

This file provides guidance when working with code in this repository.

## Important

Be direct, ultra-concise, and straight to the point. Skip all pleasantries, introductory remarks, meta-commentary, and unnecessary explanations. Answer using bullet points where applicable.

## What this is

Parametric FreeCAD case for the **Ktemata** handheld: a rugged offline library device — Wikipedia, maps, Gutenberg — that keeps its content when power and networking are gone. The name is Greek κτήματα, "possessions".

**R8 is the default build**: off-the-shelf electronics, charged through the UPS Module 3S's DC5521 input. It keeps Wikipedia, maps and Gutenberg when power and networking are gone.

## Hardware Architecture

### Target Platforms

- **Host Case**: Peli 1200 (rugged, IP67-rated)
- **Computer**: Raspberry Pi 5 (4 GB)
- **Display**: Raspberry Pi Touch Display 2, 7"
- **Keyboard**: Rii K06 Touch Keyboard
- **Storage**: NVMe SSD
- **Power**: Waveshare UPS Module 3S with three 18650 cells in 3S

### Build Strategy

The Git repository tracks R8. Earlier revisions are historical and available in the repo history — no need to maintain older builds separately. GitHub history preserves the evolution from prototyping through production-ready designs.

## Design Philosophy

**KISS principle**. Hardware, design and build stay simple.

- Core: Pi 5, 7" DSI display, K06 keyboard, NVMe SSD, UPS Module 3S
- Charging managed by DC5521
- Everything else is complexity. A nice-to-have is a point of failure.

## Tools

For development phase use:

- **FreeCAD 1.x**: R8 geometry, STL and `.FCStd` export (headless `freecadcmd`)
- **Blender 5.x**: R8 renders and the video reel (headless)
- **OpenSCAD**: legacy R5 only
- **Python 3**: Export scripts and automation

## Commands

```bash
# Export the default R8 set to stl/r8 (tray, deck halves, one-piece deck, lid plate)
python3 cad/tools/export.py

# Export specific parts
python3 cad/tools/export.py r8_tray             # cassette tray, 55 mm rim
python3 cad/tools/export.py r8_deck_lower r8_deck_upper
python3 cad/tools/export.py r8_lid_plate        # host-lid keyboard plate

# Optional decks and the legacy R5 parts are opt-in
python3 cad/tools/export.py r8_deck_td2_5in
python3 cad/tools/export.py r5_tray r5_deck
python3 cad/tools/export.py r8_deck             # full-face deck with panel

# Render and validate
python3 cad/tools/export.py --check              # build every R8 part + guards, write nothing
python3 cad/tools/export.py --check --host 1400  # the same for the larger host
python3 cad/tools/render.py                      # R8 previews -> renders/r8 (export first)
openscad -o out.png --render --imgsize=1400,1100 cad/assembly_r5.scad   # R5 assembly
bash scripts/check_r5.sh                   # R5 interference check (HOST defaults to 1200)
python3 cad/tools/paint.py --rev r8             # paint patterns and masks
python3 cad/tools/stencil_stl.py --rev r8       # rigid stencil masks
```

## Architecture

### Parametric Design

- `cad/r8/params.py` holds all R8 dimensions and guards; plain Python, no FreeCAD import, so paint and
  render tools read the same numbers. `cad/common.scad` holds the R5 parameters only.
- **Coordinate convention**: x = left→right, y = 0 at the hinge end, z = 0 at the part's underside (R5 uses the host back surface). R5 uses `at()` / `r5_at()` for placement.
- Component positions derive from each other through the parameter system.
- **R8 heights are host-relative**: `TRAY_H` 55 + `PAD` 8 puts the deck top at 68.92, under the 74.4 base rim. Keep the pad in every height guard.

### Part Structure

- `cad/r8/parts.py`: one function per R8 part, solids fused, then cut; `PARTS` adds the print rotation. The deck also exports as lower/upper halves.
- `cad/r8/build.py`: the entry point inside FreeCAD, started by `cad/tools/freecad_run.py`.
- `cad/r8/scene.py`: where the parts sit in the host, for `cad/tools/render.py` and the video reel; `cad/tools/blender_scene.py` draws it.
- `cad/freecad/*.FCStd` and `stl/r8/*.stl` are generated; never edit them by hand.

R5 keeps `cad/export.scad`, `assembly_r5.scad` with `EXPLODE`, `SECTION` and `CHECK` stand-ins for the interference script.

### Tooling Usage

- **Parametric**: All dimensions are explicit variables in `params.py`, never hardcoded internals
- **Clean booleans**: cuts pass a face by `OVER` or overlap it; no coincident faces
- **CSG**: Symmetric features programmatic via loops; rotate, then translate
- **Resolution**: solids are exact; `LINEAR` / `ANGULAR` in `build.py` set the STL tessellation

## KISS Principles Applied

- The Pi 5 is the only computer; there is no separate status MCU
- Charging managed cleanly by DC5521 without parallel sources
- I²C carries the UPS gauge
- No unnecessary radios, sensors, or network stacks

## Git Strategy

Commit before large changes. GitHub is the source of truth — no local-only branches without commits. Older revisions (R7, R6, R5) remain in history for archival and debugging.

Releases follow **Gitflow**:

- `main` is released history; only `release/*` and `hotfix/*` merges land there.
- `develop` integrates the next revision; `feature/<slug>` branches from it and merges back with `--no-ff`.
- `release/R<n>` freezes a hardware revision: fixes, documentation and exports only; it merges into **both** `main` and `develop`, then is deleted.
- `hotfix/R<n>.<m>` forks from `main` for a build-blocking fix and merges into both; geometry changes are a new revision, not a patch.
- Tag **only `main`** with production tags, annotated: `R<n>` after a release merge, `R<n>.<m>` after a hotfix. Only an optional `R<n>-rc<k>` may sit on a release branch; never tag a feature branch, and never move or delete a pushed tag.

Full rules, commands and the release checklist: [`docs/RELEASING.md`](docs/RELEASING.md).

## Audible ping

When a task is done, notify with an audible ping (afplay /System/Library/Sounds/Submarine.aiff -v 24)
