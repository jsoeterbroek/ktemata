# TODO

## R8

- [x] Shorten the cassette tray by 10 mm (65 → 55) so the deck and display clear the Peli rim and the lid closes.
- [x] Include the 8 mm foam pad in the deck-height guards (`R7_GLASS_HOST_Z`, deck asserts).
- [ ] Print and fit the corrected R8 tray with the deck: confirm all six screws line up, the lid closes, the deck clears the Peli rim and the M3 × 30 screws engage the gusset inserts.
- [ ] Measure the display/Pi/Duo stack and the Active Cooler intake clearance (14.3 mm calculated) before fitting cooling.
- [ ] Fit the Active Cooler and 40 mm deck fan (hardware; the openings and fan curve are in place — see `docs/AIRFLOW.md`).
- [ ] Re-save the slicer project `stl/r8/ktemata_r8_cass.3mf` from the rebuilt STLs (the R6 project was removed as stale).
- [x] Default the installer to the R7 Touch Display 2: no Waveshare overlay, no Brightness app; `--display-overlay` opts into the Waveshare panel and its 1024 × 600 rotation mode.
- [x] Give the Touch Display 2 brightness control: the admin's **Power & display** box writes `/sys/class/backlight/<device>/brightness` (0–100 %, scaled to `max_brightness`; device auto-selected, `KTEMATA_BACKLIGHT` override). The Waveshare app stays behind `--display-overlay`.
- [x] Make `HOST="1400"` build: the shared OLED pocket now clears the button, so all R7 parts compile for the 1400.
- [ ] Create a proper build guide at https://ktemata.org/build.html (steps 05–09 are still placeholders).
- [ ] Create a YouTube video.
- [x] simplify the 'Ask the library' search box in admin.
- [x] When in Wi-Fi AP mode, open browser port 8080 for every client that connects (Captive Portal)
- [x] Develop kiwix-reader further and/or kiwix-serve html interface
- [x] Add fan control based on CPU temperature.
- [x] Add a temperature sensor for the case interior.
- [ ] Add a physical button to disable display power (to conserve power when in Wi-Fi AP mode).
- [ ] re-implement esp32 and OLED (maybe CoreS3)
- [ ] Add two USB connector holes to `ktemata_r8_deck`.
