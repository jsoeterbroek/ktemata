# Ktemata — BOM

Parts for the R7 build/test inside a bought Peli case.

Prices are indicative, in euro, for scale only.

Purchasing list for the R7 build. Assembly and testing are in
[`wiring/WIRING.md`](wiring/WIRING.md); design notes in [`R7.md`](R7.md). Cooling hardware is
optional; see [`AIRFLOW.md`](AIRFLOW.md).

---

## A. Parts

| # | Part | Qty | Spec / role | ≈ Price |
|---|---|---|---|---|
| 1 | Raspberry Pi 5, 4 GB | 1 | 58 × 49 mm mount. No 40-pin header: the Pi + Duo mount behind the Touch Display 2, 7"; keep the Pi power and display terminations as in the [wiring rules](wiring/WIRING.md). | € 121 |
| 2 | **Raspberry Pi Touch Display 2, 7"** | 1 | **R7 default display.** 189.32 × 120.24, 720 × 1280, 14.92 mm to its four outer **M2.5** bosses (70.71 × 140, 25 mm in from the edges; the corner tabs span 99.71 × 168.55). Mounts in the deck's seat ring with the display's own M2.5 screws, glass flush with the deck's top face at 68.92 mm above the host floor. | € 62 |
| 3 | Touch Display 2 cable set | 1 set | **Included with the panel:** the 22-way → 15-way mini FFC for the Pi 5 and the 3-pin GPIO power cable. Touch I²C rides the DSI FFC, so no separate 4-pin lead is needed. | incl. |
| 4 | **Waveshare UPS Module 3S** | 1 | **R7 power board.** 3S 18650 (9–12.6 V), 5 V / 5 A out, **12.6 V / 2 A charge input**, INA219 at **0x41**; its shunt reads as **0.02 Ω** (measured; the schematic shows 0.1 Ω). 93 × 60 × 21.1 mm with cells, 86 × 46 mm mounting pattern, Ø3 mm holes. Use the supplied 12.6 V / 2 A adapter or a verified 3S regulator. | € 22 + adapter |
| 4b | Waveshare XH2.54 self-lock output button, red/black, 15 cm | 1 | Supplied with the UPS Module 3S (item 4). Plugs directly into the UPS switch port. | Included |
| 4c | XH2.54 → DC5521 female charge lead, 15 cm | 1 | Supplied with the UPS Module 3S (item 4). The 12.6 V / 2 A source plugs directly into the UPS through this lead. | Included |
| 5 | 18650 Li-ion cells, flat-top, unprotected, matched triple | **3** | Same batch, ≤ 67 mm long, 3.0–3.5 Ah. Three in series for the R7 UPS Module 3S; do not mix old/new or different cell models. | € 5 ea |
| 7 | Rii K06 keyboard | 1 | 151 × 59 × 11 mm, touchpad, 2.4 GHz + Bluetooth. Fits the 172 mm width and the 11 mm pocket. | € 40 |
| 8 | **Pimoroni NVMe Base Duo (PIM704)** | 1 | Two M.2 M-key slots (2230–2280) behind an **ASM1182e** PCIe Gen 2 packet switch: ≈450 MB/s total, ≈220 MB/s each with both drives busy, so run it at Gen 2. 85 × 56 mm, mounts **under the Pi on its own 12 mm M2.5 standoffs** with both drives on its top face; power comes over the PCIe FPC (5 V/GND pads on the board if a drive needs more). Firmware ≥ 2024-05-17 for NVMe boot; **slot B is picked first** at boot. | € 40 |
| 9 | WD SN740 512 GB, M.2 2242 | 2 | 2.38 mm single-sided, 4.7 W max, 300 TBW. | € 40–60 |
| 10 | microSDHC 32 GB (A1/V30) | 1 | Boot card. Used only once. | € 13 |
| 11 | Panasonic ML-2020, JST plug | 1 | Pi 5 clock backup on J5. Enable with `dtparam=rtc_bbat_vchg=3000000`. | € 5.43 |
| 12 | Dupont jumpers, female–female, 20 cm | 1 set | R7 UPS INA219 I²C (**0x41**) to the Pi. The Module 3S gauge's effective shunt is 0.02 Ω; the software reads it directly. | € 5 |
| 13a | M3 × 30 countersunk hex screws, steel | 5 | DIN 7991 / ISO 10642; **dk 6.0 mm, k 1.7 mm, 2.0 mm hex**. Five full-face-deck screws through the 17.92 mm deck + 5 mm support pads into the tray's wall-gusset heat-set inserts (the Waveshare deck is 13.5 mm and uses M3 × 25). The hidden x 200 screw is a **low-head M3 × 16**. The panel screws through the deck's 3 mm floor are **4 × M3 × 6–8**. | € 2.60 / 25 |
| 23b | M3 × 6 countersunk hex screws, steel | 4 | Same DIN 7991 head and 2.0 mm hex. For the 4 mm lid cover **or** alternate plate into the display's rear inserts; gives ≈1.04 mm engagement. | € 2.45 / 25 |
| 25 | Peli 1200 hard case | 1 | 236.5 × 181.1 mm plan, 74.4 mm base + 30.2 mm lid interior. | € 100–145 |

Price the R7 total after the parts are selected and bench-verified.

## Notes

1. **Display.** The **Raspberry Pi Touch Display 2, 5"**: 143.4 × 91.46 mm,
   720 × 1280, active 110.7 × 62.3, 14.92 mm deep (6.42 body + 8.5 **M2.5** standoffs), four standoffs
   on a 51 × 103.7 pattern (20.23 / 19.85 mm in from the edges), 1.4 W. Four **DIN 7991 M2.5 × 8** screws pass through the lid
   cover's 4 mm rear skin into those standoffs; their heads sit in 90° countersinks on the tape side,
   and the display glass is **flush with the entire front face**. It runs landscape in the host lid,
   auto-detected by Pi OS. DSI1 + I2C1 (`i2c1` overlay parameter); the touch is a Goodix at 0x14.
   The **7" Touch Display 2** (189.32 × 120.24, 720 × 1280, active 86.94 × 154.56) is the R7 default
   deck panel: 14.92 mm to four outer **M2.5** bosses on a **70.71 × 140** pattern (25 mm from the edges), glass flush with
   the deck's top face at 68.92 mm above the host floor, four M2.5 screws through the 3 mm seat ring. Its inner Pi pattern is
   **49 × 58**, centred on the rear. The 5" deck alternative uses the same design at 143.4 × 91.46
   (bosses 51 × 103.7).
   The **7" Waveshare 7inch DSI LCD (C)** (192.96 × 110.76, 1024 × 600, 10.50 mm to the PCB back, four
   **M3** inserts at a 126.25 × 65.49 span) is kept as the `r7_deck_waveshare_7in` alternative and as
   the R5 lid alternative; it needs **M3 × 6** screws and its 33.67 mm latch band is what pushed the
   power button onto the deck.
2. **UPS — R7 uses the Waveshare UPS Module 3S.** It is not a drop-in HAT replacement:
   - **3× 18650 in 3S** give approximately 11.1 V nominal, 12.6 V full and 50% more energy than a 2S
     pack of identical cells. The 7-inch panel consumes part of that gain; see [`R7.md`](R7.md) for the
     runtime model. Re-measure the panel's draw: the 2.5 W figure in [`POWER.md`](POWER.md) is the
     Waveshare's, not the Touch Display 2's.
   - **Charge input is 12.6 V / 2 A.** The 8.4 V adapter and 2S solar/crank regulator are incompatible. The panel or
     crank can be retained only if the new regulator accepts their output and supplies a clean 12.6 V rail.
   - The gauge is an **INA219 at 0x41**. The schematic shows a 0.1 Ω shunt, but the gauge reads 5× low with it:
     the effective shunt is **0.02 Ω** (see [`R7.md`](R7.md#gauge-shunt)). Voltage-based protection must not
     depend on the current reading.
   - The board is **93 × 60 mm**, with an **86 × 46 mm** Ø3 mm mounting pattern and its own three-cell holder.
     Preserve the supplied insulating panels and access for cell service and initial BOOT activation.
   - The supplied cable harness powers the Pi without a custom soldered feed. No USB-PD capability is
     documented, so verify loaded voltage and Pi peripheral-current behaviour rather than assuming PD.
3. **Keyboard.** The **Rii K06** (151 × 59 × 11 mm, touchpad, 2.4 GHz + Bluetooth). At 11 mm it sits entirely
   inside the 14.42 mm face part; the 155 × 89 × 16.5 figure on Rii's product page is the **i4**, which is why
   the pocket used to be described as crossing the split plane. Its touchpad removes the need for a separate
   trackball.
4. **Storage and clocks.** The NVMe Base Duo + drives and the ML-2020 are the storage side. One 512 GB
   drive holds the OS, Wikipedia, the maps and the small references, **not** the whole 833 GiB library —
  the second slot is what closes that gap (note 6).
5. **The UPS Module 3S is offered with a 12.6 V / 2 A supply.** Use that supply or a verified 3S regulator;
   an 8.4 V adapter is incompatible. The panel-mount charge hardware stays inside the cassette so the
   bought Peli needs no hole. A 5 V USB-C charger cannot charge the 3S pack, and the Pi's bench USB-C supply
   is not an input to the UPS. The UPS-to-Pi manufactured lead is the normal R7 Pi power path.
6. **The NVMe board.** The NVMe Base Duo has a home in the cassette: it sits on the four Ø8 posts under the
   Pi at x 152–208, y 16–101 (the post top is 7.4 mm), with its own 12 mm standoffs carrying the
   Pi above it and both SSDs on its top face inside that gap. The four corner screws clamp the Duo; the Pi is
   fixed to the Duo's standoffs, so nothing passes through to the tray.
   Capacity: one 512 GB drive formats to ≈477 GiB against an 833 GiB library — Wikipedia + maps + the small
   references fit, Gutenberg and Khan Academy do not. The second slot closes that: 2× 1 TB is two full
   copies of the library, and Pimoroni's tested list includes the SN740 512 GB in this very build.
   Boot order is worth knowing: with two drives the Pi boots from **slot B**, so put the OS there.

> **Safety.** R7's UPS Module 3S uses a **3S** pack: 11.1 V nominal, 12.6 V full, with up to 5 A at 5 V out.
> Use three matched, unprotected flat-top cells from one batch; check polarity and the module's reverse-warning
> indicators before charging. Verify pack-fuse placement with the factory holders, keep the supplied insulating
> panels fitted, and never assemble or rewire the pack powered. Press BOOT only as the manufacturer directs for
> initial protection-chip activation.

## B. Solar charging (recommended)

The charge path is external: panel → 3S MPPT/CC-CV controller → DC5521 → deck jack → UPS. Full
rationale, wiring, caveats and alternatives: [`SOLAR.md`](SOLAR.md).
