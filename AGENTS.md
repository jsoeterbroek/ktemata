# AGENTS.md

This file provides guidance when working with code in this repository.

## Important

Be direct, ultra-concise, and straight to the point. Skip all pleasantries, introductory remarks, meta-commentary, and unnecessary explanations. Answer using bullet points where applicable.

## What this is

Parametric OpenSCAD case for the **Ktemata** handheld: a rugged offline library device — Wikipedia, maps, Gutenberg — that keeps its content when power and networking are gone. The name is Greek κτήματα, "possessions".

**R7 is the default build.** Two variants:
- **R7**: perfboard variant with DC5521 charge management
- **R7 PCH**: custom power/charge carrier board

Both keep Wikipedia, maps and Gutenberg when power and networking are gone. Github repository history tracks both variants.

## Hardware Architecture

### Target Platforms

- **Host Case**: Peli 1200 (rugged, IP67-rated)
- **Computer**: Raspberry Pi 5 (4 GB)
- **Display**: Raspberry Pi Touch Display 2, 7"
- **Keyboard**: Rii K06 Touch Keyboard
- **Storage**: NVMe SSD
- **Power**: Waveshare UPS Module 3S with three 18650 cells in 3S

### Build Strategy

Git repository tracks both variants. Earlier revisions are historical and available in the repo history — no need to maintain older builds separately. GitHub history preserves the evolution from prototyping through production-ready designs.

## Design Philosophy

**KISS principle**. Hardware, design and build stay simple.

- Core: Pi 5, 7" DSI display, K06 keyboard, NVMe SSD, UPS Module 3S
- R7 variant uses simple perfboard for cost-effectiveness and rapid iteration
- R7 PCH variant provides a power/charge carrier
- Charging managed by DC5521 (R7) or the PCH carrier
- Everything else is complexity. A nice-to-have is a point of failure.

## Tools

For development phase use:

- **FreeCAD / OpenSCAD**: CAD tools
- **Python 3**: Export scripts and automation

## Commands

```bash
# Export the default R7 set to stl/r7 (tray, deck halves, one-piece deck, lid plate)
python3 cad/tools/export.py

# Export specific parts
python3 cad/tools/export.py r7_tray             # cassette tray, 55 mm rim
python3 cad/tools/export.py r7_deck_lower r7_deck_upper
python3 cad/tools/export.py r7_lid_plate        # host-lid keyboard plate

# Optional decks and the legacy R5 parts are opt-in
python3 cad/tools/export.py r7_deck_td2_5in
python3 cad/tools/export.py r5_tray r5_deck
python3 cad/tools/export.py r7_deck             # full-face deck with panel

# Render and validate
openscad -o out.png --render --imgsize=1400,1100 cad/assembly_r5.scad   # R5 assembly
bash scripts/check_r5.sh                   # R5 interference check (HOST defaults to 1200)
python3 cad/tools/paint.py --rev r7             # paint patterns and masks
python3 cad/tools/stencil_stl.py --rev r7       # rigid stencil masks
```

## Architecture

### Parametric Design

- `cad/common.scad` holds all shared parameters. No switches or hardcoded values.
- **Coordinate convention**: x = left→right, y = 0 at the hinge end, z = 0 at the part's underside (R5 uses the host back surface). Use `at()` / `r5_at()` for placement.
- Component positions derive from each other through the parameter system.
- **R7 heights are host-relative**: `R7_TRAY_H` 55 + `R7_PAD` 8 puts the deck top at 68.92, under the 74.4 base rim. Keep the pad in every height guard.

### Part Structure

Each part file models itself with `difference() { union() { solids } difference() { cuts } }`. R7 parts are rendered by `cad/export.scad` through `-D PART=…`; the deck also exports as lower/upper halves. R5 keeps `assembly_r5.scad` with `EXPLODE`, `SECTION` and `CHECK` stand-ins for the interference script.

### Tooling Usage

- **Parametric**: All dimensions are explicit variables at script top, never hardcoded internals
- **Z-fighting**: `difference()` uses `+0.02` offset or overlapping positions for clean booleans
- **CSG**: Symmetric features programmatic via loops; transformations respect `translate()` then `rotate()` order
- **Resolution**: `$fn = 60` globally for production parts; `$fn = 100` for precision curves only

## KISS Principles Applied

- The Pi 5 is the only computer; there is no separate status MCU
- Charging managed cleanly by DC5521 or PCH without parallel sources
- I²C carries the UPS gauge
- Both variants share the same rugged case envelope
- Neither variant adds unnecessary radios, sensors, or network stacks

## Git Strategy

Commit before large changes. GitHub is the source of truth — no local-only branches without commits. Older revisions (R6, R5) remain in history for archival and debugging.

Releases follow **Gitflow**:

- `main` is released history; only `release/*` and `hotfix/*` merges land there.
- `develop` integrates the next revision; `feature/<slug>` branches from it and merges back with `--no-ff`.
- `release/R<n>` freezes a hardware revision: fixes, documentation and exports only; it merges into **both** `main` and `develop`, then is deleted.
- `hotfix/R<n>.<m>` forks from `main` for a build-blocking fix and merges into both; geometry changes are a new revision, not a patch.
- Tag **only `main`** with production tags, annotated: `R<n>` after a release merge, `R<n>.<m>` after a hotfix. Only an optional `R<n>-rc<k>` may sit on a release branch; never tag a feature branch, and never move or delete a pushed tag.

Full rules, commands and the release checklist: [`docs/RELEASING.md`](docs/RELEASING.md).

## Audible ping

When a task is done, notify with an audible ping (afplay /System/Library/Sounds/Submarine.aiff -v 24)
