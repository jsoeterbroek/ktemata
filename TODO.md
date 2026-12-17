# TODO

## R7

- [x] Shorten the cassette tray by 10 mm (65 → 55) so the deck and display clear the Peli rim and the lid closes.
- [x] Include the 8 mm foam pad in the deck-height guards (`R7_GLASS_HOST_Z`, deck asserts).
- [ ] Print and fit the 55 mm tray/deck: confirm the lid closes, the deck clears the Peli rim and the M3 × 30 screws engage the gusset inserts.
- [ ] Measure the display/Pi/Duo stack and the Active Cooler intake clearance (14.3 mm calculated) before fitting cooling.
- [ ] Fit the Active Cooler and 40 mm deck fan (hardware; the openings and fan curve are in place — see `docs/AIRFLOW.md`).
- [ ] Re-save the slicer project `stl/r7/ktemata_r7_cass.3mf` from the rebuilt STLs (the R6 project was removed as stale).
- [ ] Make `--no-display-overlay` the installer default for the R7 Touch Display 2; the Waveshare overlay is still the default.
- [ ] Fix the `HOST="1400"` build: the R5 OLED button assert in `common.scad` fires (pre-existing; R5 part coordinates are fixed while the host plan changes).
- [ ] Create a proper build guide at https://ktemata.org/build.html (steps 05–09 are still placeholders).
- [ ] Create a YouTube video.
- [x] simplify the 'Ask the library' search box in admin.
- [x] When in Wi-Fi AP mode, open browser port 8080 for every client that connects (Captive Portal)
- [x] Develop kiwix-reader further and/or kiwix-serve html interface
- [x] Add fan control based on CPU temperature.
- [x] Add a temperature sensor for the case interior.

## R8 (on the horizon)

- [ ] Add a physical button to disable display power (to conserve power when in Wi-Fi AP mode).
- [ ] re-implement esp32 and OLED (maybe CoreS3)
- [ ] Add two USB connector holes to `ktemata_r7_deck`.
