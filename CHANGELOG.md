# Changelog

Notable changes to the Ktemata case, CAD and device image. Dates are ISO 8601.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [R8] — 2026-12-26

**Reprint the tray.** The deck and lid plate are the same as R7.

### Fixed

- **The cassette tray was mirrored against the deck.** The tray model flipped y and the decks did not,
  so two of the six gusset inserts (x 14 and x 20) sat 6 mm off their deck screws and the vent grid
  missed the Pi. The tray now uses the deck's orientation. An R7 tray does not fit.
- **UPS gauge read about 5× low.** The software now uses the measured 0.02 Ω effective shunt
  (`--shunt-ohm`, `SHUNT_OHM`) instead of the schematic's 0.1 Ω.

### Added

- **Low-battery shutdown.** `scripts/UPS_3S/ups_guard.py` runs as the root service
  `ktemata-ups-guard` and powers the Pi off when the UPS pack stays below 9.9 V for 60 s while not
  charging, before the pack protection cuts the output. Voltage only, so it survives a saturated
  current reading; a sensor error never shuts down. `install_ktemata.sh` installs it by default
  (`--no-ups-guard`, `--ups-guard-threshold V`), as does `scripts/UPS_3S/install.sh`
  (`--no-guard`, `--threshold-v V`). `docs/POST_INSTALL.md` covers testing and
  `POWER_OFF_ON_HALT=1`; the new **Halt power** hardware check warns until the Pi 5 bootloader
  has it, and never changes the EEPROM.
- **Battery runtime test.** `scripts/UPS_3S/runtime_test.py` logs a full discharge, with a pre-flight
  check before it starts.
- **Solar panel rule.** `docs/SOLAR.md` lists the limits any replacement panel must meet, with the
  Raddy SP30 as backup for the Renogy E.FLEX-SE 30W PRO.
- Previews of every R8 part and of the assembly in `renders/r8/`.

### Changed

- **Revision R7 → R8.** `cad/r8/`, `stl/r8/ktemata_r8_*.stl`, `renders/r8/`, `docs/R8.md`,
  `docs/paint/r8/`, `stl/stencil/r8/` and `--rev r8`. R7 stays available under its tags.
- **CAD moved from OpenSCAD to FreeCAD, renders to Blender.** `cad/r8/params.py` holds the
  dimensions and guards, `cad/r8/parts.py` the solids; `export.py` writes `stl/r8/` and
  `cad/freecad/*.FCStd`, and the video reel is `r8_reel.py`. The R7 `.scad` files are gone. Arcs are
  now true arcs instead of 40-sided polygons, so the deck and lid meshes differ from R7 only by that.
  `render.py` without arguments draws R8; the R5 parts, views and checks still use OpenSCAD.

### Removed

- **Perfboard and PCH carrier.** There is one build: off-the-shelf electronics with the UPS Module 3S
  charged through its DC5521 input and its gauge wired straight to Pi GPIO12/13 with Dupont jumpers.
  `docs/INSTALL_Simplified_PCH.md` and the PCH rules in `docs/wiring/WIRING.md` are gone.

## [R7.3] — 2026-12-17

### Changed

- **Split the Kiwix library stack into `ktemata-kiwix`.** The ZIM server, browser admin, AI and
  ZIM tooling moved to <https://github.com/jsoeterbroek/ktemata-kiwix> with their history and a
  standalone `install_kiwix.sh`. Ktemata keeps the device: CAD, hardware docs, OS, display, power,
  network, reader/kiosk launchers and the device installer.
- `docs/POST_INSTALL.md` is now the device guide; the library/admin/AI sections moved to the new
  repository. The device installer no longer installs kiwix-tools, the admin or the AI.

### Added

- **Offline knowledge systems comparison.** `docs/COMPARISONS.md` compares Ktemata R7 with the
  ACID Laptop V2 and a typical Project NOMAD build: hardware, power and runtime, content, openness,
  cost, DIY effort, and "if you are X, choose Y" recommendations.

## [R7.2] — 2026-12-17

Documentation only: the changelog labels the R7.1 release.

## [R7.1] — 2026-12-17

### Added

- **Release strategy.** `docs/RELEASING.md` documents Gitflow for hardware revisions: branch roles,
  when to tag `main` (`R<n>`, `R<n>.<m>`), and the release checklist. AGENTS.md links it.
- **Touch Display 2 brightness control.** The admin's *Power & display* box has a 0–100 % slider
  that writes `/sys/class/backlight/<device>/brightness`, scaled to that device's
  `max_brightness`. The device is auto-selected (DSI/panel names first) and can be pinned with
  `KTEMATA_BACKLIGHT`; a missing or unreadable device disables the slider. The admin unit keeps
  `ProtectSystem=strict` but turns off `ProtectKernelTunables` so the sysfs write is allowed.

### Fixed

- **Installer targeted the Waveshare panel by default.** R7's Touch Display 2 is auto-detected, so
  the Waveshare overlay is now opt-in (`--display-overlay`); `--no-display-overlay` remains as the
  explicit off. The Waveshare Brightness app follows the same flag, and `--rotate` uses the panel's
  own console mode (720 × 1280 for the Touch Display 2, 1024 × 600 for the Waveshare).
- **`HOST="1400"` failed on the shared OLED pocket.** The pocket was always centred on the deck,
  so on a wider host it ran under the fixed button spot face. It is now pulled left only when the
  centred position collides; the 1200 layout is unchanged and every R7 part builds for the 1400.

## [R7] — 2026-12-17

### Fixed

- **Cassette does not fit the closed Peli 1200.** The tray was 65 mm tall, the deck sat 12 mm
  below its rim, and the default 7" deck is 17.92 mm thick. With the 8 mm foam pad the display
  glass therefore finished at 78.92 mm — 4.5 mm **above** the 74.4 mm base rim — so the lid
  landed on the deck instead of the seal. The tray is now **55 mm** (`R7_TRAY_H`); the deck
  underside is 43 mm and the glass 68.92 mm above the host floor, 5.48 mm under the rim.
- **Height guards ignored the pad.** `R7_BASE_GLASS_Z` counted only the tray and deck, and the
  deck's `HOST_BOT` assert used the same datum. Both now include `R7_PAD`; a new assert fails the
  build if the deck top reaches the base rim again.
- **Tray stack guard double-counted the panel.** `R7T_STACK` added the 14.92 mm panel to a Pi
  plane already measured from the glass, making the guard fail at the corrected height. The stack
  is now Pi plane + Duo standoffs + pcb + drive (46.6 mm).

### Changed

- **Revision R6 → R7.** The current CAD, parts, STLs, docs, paint sheets and site move to R7:
  `cad/r7_*.scad`, `stl/r7/ktemata_r7_*.stl`, `docs/R7.md`, `docs/paint/r7/`,
  `stl/stencil/r7/`. R6 remains in the Git history; R5 stays in the tree as the last bench-verified
  build. The stale slicer project was removed; re-create it from the new STLs.
- `cad/tools/export.py` now builds the **R7 set by default** (tray, deck halves, one-piece deck,
  lid plate). R5 parts and the 5"/Waveshare decks are opt-in.
- Removed the dead KiCad review workflow: no KiCad sources remain after the R6 KiCad retirement.

### Documentation

- README and AGENTS build commands now match the tools (`export.py` has no `--variant` flag).
- R7 heights, the closed-lid clearance (20.7 mm), the display/Pi/Duo stack and the deck
  alternatives are updated across R7.md, BOM.md and the site.
- Airflow: R7 provides the deck opening, tray vent grid and fan curve; the cooler and fan remain
  optional hardware, not part of the default build.

## [R6] — 2026-12-12

### Fixed

- **R6 7" deck display screws.** The four M2.5 seats used the Touch Display 2's corner-tab
  outer span (99.71 × 168.55) as the insert pattern. The inserts are on a **70.71 × 140**
  pattern, 25 mm in from the panel edges; the seats moved and each is carried to the 7 mm floor
  ring by one 4 mm arm.
- **R6 5" deck display screws.** Same mistake: the inserts are on a **51 × 103.7** pattern
  (20.23 / 19.85 mm in from the edges), not 72.96 × 122.74.
- **R5 lid display screws.** `R5_DISP_HOLES` corrected to the same 51 × 103.7 pattern, and the
  R5 lid cover, plate and fit template re-exported.

### Added

- **Flat-printing deck halves.** Both TD2 decks export as a lower and an upper half cut at the
  pocket floor: the lower half is pre-flipped (cut face on the bed, support pads and UPS bosses
  upward), the upper prints on its cut face. The one-piece deck needed support under the whole
  227.9 × 172.5 underside. Glue the cut faces; the six M3 and four M2.5 holes align them.
  New parts: `ktemata_r6_deck_lower`, `ktemata_r6_deck_upper`,
  `ktemata_r6_deck_td2_5in_lower`, `ktemata_r6_deck_td2_5in_upper`.

### Changed

- Reader search now also matches the ZIM name and filename stem (for example
  `khanacademy_en_all_2023-03.zim`), not just the book title, summary, language, category and tags.
- Deck and R5 lid documentation (R6.md, R5.md, BOM.md) now lists the true panel insert patterns
  and the split print workflow.
