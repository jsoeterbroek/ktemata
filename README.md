## Ktemata (R8 — Default Build)

Parametric FreeCAD case for a rugged offline library: a Peli 1200 holding a Raspberry Pi 5, a 7"
Touch Display 2, a Rii K06 keyboard, an NVMe Base Duo and a Waveshare UPS Module 3S with three
18650 cells. Wikipedia, maps and Gutenberg stay available when power and networking are gone.

**Website:** [ktemata.org](https://ktemata.org/)

**R8 is the current revision.** It is R7 with a corrected cassette tray: the R7 tray was mirrored
against the deck, so two of the six deck screws missed their inserts by 6 mm and the floor vents
missed the Pi. **An R7 tray does not fit; the deck and lid plate are unchanged.** The electronics,
display, keyboard and power architecture are the same as R7. Earlier revisions remain in the Git
history; R5 is still in the tree as the last bench-verified build.

---

### Target Hardware

- **Host Case:** Peli 1200 (rugged, IP67-rated)
- **Computer:** Raspberry Pi 5 (4 GB)
- **Display:** Raspberry Pi Touch Display 2, 7"
- **Keyboard:** Rii K06 Touch Keyboard
- **Storage:** Pimoroni NVMe Base Duo + NVMe SSD
- **Power:** Waveshare UPS Module 3S with three 18650 cells in 3S

### Features

- Kiwix library stack in a separate project, [`ktemata-kiwix`](https://github.com/jsoeterbroek/ktemata-kiwix): ZIM server on `:8080`, admin on `:8081`, optional offline AI
- Fullscreen arrow-only Ktemata Reader for local ZIM archives
- Ktemata Library desktop icon opening the local kiwix-serve on `:8080` in Firefox kiosk mode
- UPS INA219 telemetry read by the Pi (`scripts/UPS_3S/`)
- Display brightness (0–100 %) from the ktemata-kiwix admin page
- Wikipedia, maps and Gutenberg content preservation
- Offline library access without networking

---

### Printed Parts

The R8 set lives in [`stl/r8/`](stl/r8) and is generated from [`cad/`](cad) by
[`cad/tools/export.py`](cad/tools/export.py):

| STL | Part |
|---|---|
| `ktemata_r8_tray.stl` | cassette floor and walls, 233.5 × 178.1 × 55 mm |
| `ktemata_r8_deck_lower.stl` | deck lower half, cut face down |
| `ktemata_r8_deck_upper.stl` | deck upper half, cut face down |
| `ktemata_r8_lid_plate.stl` | host-lid keyboard plate |
| `ktemata_r8_deck.stl` | one-piece deck, assembly reference only |

Print the two deck halves, not the one-piece model: the lower half is pre-flipped for the bed, the
upper prints on its cut face, and the M3/M2.5 holes align them. Glue the cut faces with the panel
seat kept clean.

### Build

Needs FreeCAD 1.x for the parts and Blender 5.x for the previews. Both are found on the `PATH` or in
`/Applications`; `FREECADCMD` and `BLENDER` override that.

```bash
python3 cad/tools/export.py            # default R8 set -> stl/r8
python3 cad/tools/export.py r8_tray    # one part
python3 cad/tools/render.py            # previews -> renders/r8
```

Optional decks use the same tray and export on request:

```bash
python3 cad/tools/export.py r8_deck_td2_5in         # Touch Display 2, 5"
python3 cad/tools/export.py r8_deck_waveshare_7in   # Waveshare 7inch DSI LCD (C)
```

The earlier R5 parts (`r5_tray`, `r5_deck`, `r5_lid_cover`) are still OpenSCAD models in `cad/` and
export only when named. Every export is binary, centred on x/y, dropped to z=0 and checked for directed-edge
manifoldness. The dimensions live in [`cad/r8/params.py`](cad/r8/params.py), whose guards check the
host envelope, the deck/tray interface and the closed lid clearance on every build. Each part is also
saved as a FreeCAD document in [`cad/freecad/`](cad/freecad); it holds the finished solid, so change
the Python source rather than the document.

---

### Documentation

- [`docs/R8.md`](docs/R8.md) — R8 hardware, CAD and vertical-envelope specification
- [`docs/wiring/WIRING.md`](docs/wiring/WIRING.md) — R8 assembly and wiring rules
- [`docs/BOM.md`](docs/BOM.md) — parts list and ordering notes
- [`docs/RELEASING.md`](docs/RELEASING.md) — Gitflow branches, tags and release checklist
- [`docs/COMPARISONS.md`](docs/COMPARISONS.md) — Ktemata R8 vs ACID Laptop V2 vs Project NOMAD
- [`docs/AIRFLOW.md`](docs/AIRFLOW.md) — optional Active Cooler and 40 mm deck fan
- [`docs/PAINT.md`](docs/PAINT.md) — paint schemes, stencils and stickers
- [`CHANGELOG.md`](CHANGELOG.md) — changes by revision

### License

Hardware, CAD and documentation: **CC BY-SA 4.0** — see [`LICENSE`](LICENSE). Bundled book
content and third-party material follow [`LICENSE-CONTENT`](LICENSE-CONTENT).
