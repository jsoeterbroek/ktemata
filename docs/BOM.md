# Ktemata — BOM

Parts for the R6 build/test inside a bought Peli case.

Prices are indicative, in euro, for scale only.

Wiring: the [`R6 KiCad project`](../cad/kicad/r6/ktemata.kicad_pro), with [`WIRING.md`](WIRING.md)
for the assembly rules. **This list is not derived from the schematic** - it carries prices, suppliers,
quantities and mechanical parts a schematic has none of - but the two are cross-checked: each schematic
block names its item here in a `Part` field, and `python3 scripts/check_bom.py` fails if a block
points at an item that does not exist. Re-export the netlist first (see `WIRING.md` §1).

Design notes: [`R6.md`](R6.md).

---

## A. Parts

| # | Part | Qty | Spec / role | ≈ Price |
|---|---|---|---|---|
| 1 | Raspberry Pi 5, 4 GB | 1 | 58 × 49 mm mount. No 40-pin header: the Pi + Duo mount behind the Touch Display 2, 7"; keep the Pi power and display terminations exactly as shown in the R6 KiCad project. | € 121 |
| 2 | **Raspberry Pi Touch Display 2, 7"** | 1 | **R6 default display.** 189.32 × 120.24, 720 × 1280, 14.92 mm to its four outer **M2.5** bosses (70.71 × 140, 25 mm in from the edges; the corner tabs span 99.71 × 168.55). Mounts in the deck's seat ring with the display's own M2.5 screws, glass flush with the deck's 70.92 mm top face. The **Waveshare 7inch DSI LCD (C)** (192.96 × 110.76, 10.50 mm to the PCB back, M3 inserts) fits only the alternative `r6_deck_waveshare_7in` part with **M3 × 6** screws. | € 62 |
| 3 | Touch Display 2 cable set | 1 set | **Included with the panel:** the 22-way → 15-way mini FFC for the Pi 5 and the 3-pin GPIO power cable. Touch I²C rides the DSI FFC, so no separate 4-pin lead is needed. Check the supplied FFC's length and bend radius against the 29 mm Pi plane before final assembly. | incl. |
| 4 | **Waveshare UPS Module 3S** | 1 | **R6 power board.** 3S 18650 (9–12.6 V), 5 V / 5 A out, **12.6 V / 2 A charge input**, INA219 at **0x41** with a **0.1 Ω** shunt. 93 × 60 × 21.1 mm with cells, 86 × 46 mm mounting pattern, Ø3 mm holes; mounts upside down on the deck underside. Cells not included. The supplied cable harness, remote output switch, insulating panels and fixings remove the custom soldered Pi power feed; use the supplied 12.6 V / 2 A adapter or a verified 3S regulator. | € 22 + adapter |
| 5 | 18650 Li-ion cells, flat-top, unprotected, matched triple | **3** | Same batch, ≤ 67 mm long, 3.0–3.5 Ah. Three in series for the R6 UPS Module 3S; do not mix old/new or different cell models. | € 5 ea |
| 7 | Rii K06 keyboard | 1 | 151 × 59 × 11 mm, touchpad, 2.4 GHz + Bluetooth. Fits the 172 mm width and the 11 mm pocket. | € 40 |
| 8 | **Pimoroni NVMe Base Duo (PIM704)** | 1 | Two M.2 M-key slots (2230–2280) behind an **ASM1182e** PCIe Gen 2 packet switch: ≈450 MB/s total, ≈220 MB/s each with both drives busy, so run it at Gen 2. 85 × 56 mm, mounts **under the Pi on its own 12 mm M2.5 standoffs** with both drives on its top face; power comes over the PCIe FPC (5 V/GND pads on the board if a drive needs more). The straight FPC covers the Pi's microSD slot. Firmware ≥ 2024-05-17 for NVMe boot; **slot B is picked first** at boot. | € 40 |
| 9 | WD SN740 512 GB, M.2 2242 | 1 | 2.38 mm single-sided, 4.7 W max, 300 TBW. Mount at the **42 mm** hole; the bundled 2280 bracket is unused. | € 40–60 |
| 10 | microSDHC 32 GB (A1/V30) | 1 | Boot card. Too small for the library; that stays on the NVMe. | € 13 |
| 11 | Raspberry Pi 5 27 W USB-C supply | 1 | Bench power for the Pi alone. It **cannot charge the R6 UPS Module 3S** and must not be connected simultaneously with the UPS Pi-power lead. | € 12 |
| 12 | Panasonic ML-2020, JST plug | 1 | Pi 5 clock backup on J5. Enable with `dtparam=rtc_bbat_vchg=3000000`. | € 5.43 |
| 20 | Dupont jumpers, female–female, 20 cm | 1 set | R6 UPS INA219 I²C (**0x41**) to the Pi. The Module 3S gauge has a 0.1 Ω shunt; the software reads it directly. | € 5 |
| 23 | **M3 × 25 countersunk hex screws**, steel | **5** | DIN 7991 / ISO 10642; **dk 6.0 mm, k 1.7 mm, 2.0 mm hex**. Six full-face-deck screws through 13.5 mm deck + 5 mm support pads into the tray's six wall-gusset heat-set inserts. The hidden x 200 screw is a **low-head M3 × 16**. The panel screws through the deck's 3 mm floor are **4 × M3 × 6–8**. | € 2.60 / 25 |
| 23a | [M3 × 6 **countersunk hex screws**, steel](https://www.kingmicroschroeven.nl/inbus-torx-schroeven/inbusbout-met-verzonken-kop-staal/inbusbout-verzonkenkop-m3/) | **4** | Same DIN 7991 head and 2.0 mm hex. For the 4 mm lid cover **or** alternate plate into the display's rear inserts; gives ≈1.04 mm engagement. **Do not substitute M3 × 8**, which can bottom out. Sold in packs of 25. | € 2.45 / 25 |
| 23b | **Waveshare XH2.54 self-lock output button**, red/black, 15 cm | 1 | Supplied with the UPS Module 3S (item 4). Plugs directly into the UPS switch port; no PCH connection or LED. Shut the Pi down in software before switching off. | Included |
| 23c | **XH2.54 → DC5521 female charge lead**, 15 cm | 1 | Supplied with the UPS Module 3S (item 4). The 12.6 V / 2 A source plugs directly into the UPS through this lead. | Included |
| 24 | Filament, PETG/PLA + TPU | ≈ 500 g | The R6 cassette; the TPU is only for the charge plug. | € 15 + € 20 |
| 24a | **5 A pack fuse + inline holder** | 1 | 3S pack positive lead, upstream of the UPS Module 3S. 5 A ATO/ATC blade fuse in an insulated inline holder; verify placement with the factory cell holders. See [`WIRING.md`](WIRING.md) §2. | € 3 |
| 25 | Peli 1200 hard case (a 1400 is also accepted) | 1 | 236.5 × 181.1 × 30.2 mm base + 74.4 mm lid interior. See [`R6.md`](R6.md). | € 100–145 |
| 26 | **Prototyping board**, 2.54 mm (breadboard or perfboard) | 1 | R6 system build and test, wired with the Dupont jumpers (20). | € 5 |
| 27 | **Raspberry Pi Active Cooler** | 1 | CPU cooler, 63.5 × 42.5 × 13.7 mm. Clips to the Pi's component side, which faces down into the cassette; its intake sits **11.2 mm** above the tray floor over the Ø4 grid and 8 mm foam pad. Plugs into the Pi 5 4-pin fan header. | € 6 |
| 28 | **40 mm 4010 fan for Raspberry Pi 5** (2-pack) | 1 pack | 5 V, 4-pin **JST-SH 1.0** plug, 32 mm hole pattern. One fan is the deck exhaust through the Ø38 opening; the second is a spare. Example: Pi Hut "2x 40mm Cooling Fans for Raspberry Pi 5" (£6.60); includes 8 nuts/screws. Check the screws span the 13.5 mm deck + 10 mm fan; otherwise add 4 × M3 × 30 pan-head + nyloc nuts. | € 8 |
| 29 | **2-way 4-pin JST-SH 1.0 fan splitter** | 1 | Shares the Pi 5's single fan header between the Active Cooler (27) and the deck fan (28). Pass **one tach** only; never parallel tach wires. If unavailable, make one from a JST-SH 4-pin pigtail. The firmware curve drives both; see [`POST_INSTALL.md`](POST_INSTALL.md). | € 4 |
| 30 | **DS18B20 case temperature sensor** | 1 | [Kiwi Electronics DS18B20 + resistor](https://www.kiwi-electronics.com/nl/ds18b20-digitale-temperatuur-sensor-plus-weerstand-414), genuine, bare **TO-92**, 3.0–5.5 V, ±0.5 °C. **Not a wired probe.** The supplied pull-up is a spare; the board already fits R1 4.7 kΩ and optional C1. Connect it to J3 with the 3-pin Dupont lead below; TO-92 pin order **1 GND, 2 DQ, 3 VDD** crosses J3's **1 VDD, 2 DQ, 3 GND**. Mount in free air inside the tray, away from the Pi exhaust. | € 2.89 |

Price the R6 total after the parts are selected and bench-verified.

## B. Nice to have

Solar charging parts are itemised in §C; the 5 W case-back panel and the hand crank remain here.

| Item | Qty | Note | ≈ Price |
|---|---|---|---|
| 5 W ETFE panel for the case back | 1 | Fits the case back. | € 42.34 |
| Hand crank generator | 1 | Feeds the R6 charge input through a suitable **12.6 V / 3S regulator**; the regulator, not the bare crank, sets the UPS input. Expect a long full-charge effort; the pack has 50% more energy. Separate [handcrank](https://github.com/jsoeterbroek/handcrank) project, not part of this repo. | € 30–70 |
| M2.5 heat-set inserts | — | Only with `BRASS_INSERT=true`. | € 13 |
| M3 heat-set inserts (4.6 mm OD × 5.7 mm) | 6 | Tray wall gussets, `M3_INS_*` in `common.scad`; the display's four outer inserts are separate. | € 8 |
| **≥5 A latching switch** (16 mm, M16×1) **or** a **MOSFET/relay module** driven by the fitted button | 1 | **Future add.** The fitted ABS16CG11ZCB3V is rated 3 A / 24 V, so it only switches the R6 12.6 V charge input. For a real main switch, use a latching switch rated **≥5 A at 5 V DC** (the Pi 5 rail is rated 5 A; this build peaks ≈2.8 A), or keep the button as a low-current control driving a logic-level MOSFET or automotive relay in the 5 V pair. Either way it is still a hard cut — shut the Pi down in software first. | € 5–15 |

---

## Notes

1. **Display.** The **Raspberry Pi Touch Display 2, 5"**: 143.4 × 91.46 mm,
   720 × 1280, active 110.7 × 62.3, 14.92 mm deep (6.42 body + 8.5 **M2.5** standoffs), four standoffs
   on a 51 × 103.7 pattern (20.23 / 19.85 mm in from the edges), 1.4 W. Four **DIN 7991 M2.5 × 8** screws pass through the lid
   cover's 4 mm rear skin into those standoffs; their heads sit in 90° countersinks on the tape side,
   and the display glass is **flush with the entire front face**. It runs landscape in the host lid,
   auto-detected by Pi OS. DSI1 + I2C1 (`i2c1` overlay parameter); the touch is a Goodix at 0x14.
   The **7" Touch Display 2** (189.32 × 120.24, 720 × 1280, active 86.94 × 154.56) is the R6 default
   deck panel: 14.92 mm to four outer **M2.5** bosses on a **70.71 × 140** pattern (25 mm from the edges), glass flush with
   the deck's 70.92 mm top face, four M2.5 screws through the 3 mm seat ring. Its inner Pi pattern is
   **49 × 58**, centred on the rear. The 5" deck alternative uses the same design at 143.4 × 91.46
   (bosses 51 × 103.7).
   The **7" Waveshare 7inch DSI LCD (C)** (192.96 × 110.76, 1024 × 600, 10.50 mm to the PCB back, four
   **M3** inserts at a 126.25 × 65.49 span) is kept as the `r6_deck_waveshare_7in` alternative and as
   the R5 lid alternative; it needs **M3 × 6** screws and its 33.67 mm latch band is what pushed the
   power button onto the deck.
2. **UPS — R6 uses the Waveshare UPS Module 3S.** It is not a drop-in HAT replacement:
   - **3× 18650 in 3S** give approximately 11.1 V nominal, 12.6 V full and 50% more energy than a 2S
     pack of identical cells. The 7-inch panel consumes part of that gain; see [`R6.md`](R6.md) for the
     runtime model. Re-measure the panel's draw: the 2.5 W figure in [`POWER.md`](POWER.md) is the
     Waveshare's, not the Touch Display 2's.
   - **Charge input is 12.6 V / 2 A.** The 8.4 V adapter and 2S solar/crank regulator are incompatible. The panel or
     crank can be retained only if the new regulator accepts their output and supplies a clean 12.6 V rail.
   - The gauge is an **INA219 at 0x41 with a 0.1 Ω shunt**. The firmware must change address, current/power
     calibration, pack-voltage model and capacity. The current channel can saturate near 3.2 A at low pack
     voltage and full output; voltage-based protection must remain valid.
   - The board is **93 × 60 mm**, with an **86 × 46 mm** Ø3 mm mounting pattern and its own three-cell holder.
     Preserve the supplied insulating panels and access for cell service and initial BOOT activation.
   - The supplied cable harness powers the Pi without a custom soldered feed. No USB-PD capability is
     documented, so verify loaded voltage and Pi peripheral-current behaviour rather than assuming PD.
3. **Keyboard.** The **Rii K06** (151 × 59 × 11 mm, touchpad, 2.4 GHz + Bluetooth). At 11 mm it sits entirely
   inside the 14.42 mm face part; the 155 × 89 × 16.5 figure on Rii's product page is the **i4**, which is why
   the pocket used to be described as crossing the split plane. Its touchpad removes the need for a separate
   trackball.
4. **Cooling — Active Cooler plus a case fan.** The R6 stack puts the Pi's component side down into the
   cassette, so the **Raspberry Pi Active Cooler** clips to the SoC with its intake **11.2 mm** above the
   tray floor; the UPS is on the deck underside, not under the Pi. The deck's Ø38 opening takes a second
   40 mm fan as the case exhaust. Both fans share the Pi 5's single 4-pin JST-SH header through a
   splitter, passing one tach; the firmware curve drives both. See [`POST_INSTALL.md`](POST_INSTALL.md).
5. **Storage and clocks.** The NVMe Base Duo + drives and the ML-2020 are the storage side. One 512 GB
   drive holds the OS, Wikipedia, the maps and the small references, **not** the whole 833 GiB library —
   the second slot is what closes that gap (note 7). 
6. **The UPS Module 3S is offered with a 12.6 V / 2 A supply.** Use that supply or a verified 3S regulator;
   an 8.4 V adapter is incompatible. The panel-mount charge hardware stays inside the cassette so the
   bought Peli needs no hole. A 5 V USB-C charger cannot charge the 3S pack, and the Pi's bench USB-C supply
   is not an input to the UPS. The UPS-to-Pi manufactured lead is the normal R6 Pi power path.
7. **The NVMe board.** The NVMe Base Duo has a home in the cassette: it sits on the four Ø8 posts under the
   Pi at x 152–208, y 16–101 (the post top is 7.4 mm), with its own 12 mm standoffs carrying the
   Pi above it and both SSDs on its top face inside that gap. The four corner screws clamp the Duo; the Pi is
   fixed to the Duo's standoffs, so nothing passes through to the tray.
   Capacity: one 512 GB drive formats to ≈477 GiB against an 833 GiB library — Wikipedia + maps + the small
   references fit, Gutenberg and Khan Academy do not. The second slot closes that: 2× 1 TB is two full
   copies of the library, and Pimoroni's tested list includes the SN740 512 GB in this very build.
   Boot order is worth knowing: with two drives the Pi boots from **slot B**, so put the OS there.

> **Safety.** R6's UPS Module 3S uses a **3S** pack: 11.1 V nominal, 12.6 V full, with up to 5 A at 5 V out.
> Use three matched, unprotected flat-top cells from one batch; check polarity and the module's reverse-warning
> indicators before charging. Verify pack-fuse placement with the factory holders, keep the supplied insulating
> panels fitted, and never assemble or rewire the pack powered. Press BOOT only as the manufacturer directs for
> initial protection-chip activation.

## C. Solar charging (recommended)

The charge path is external: panel → 3S MPPT/CC-CV controller → DC5521 → deck jack → UPS. Full
rationale, wiring, caveats and alternatives: [`SOLAR.md`](SOLAR.md). J1 in `power.kicad_sch` is a
`--` source, so these parts carry no schematic `Part` field and `check_bom.py` does not claim them.

| # | Part | Qty | Spec / role | ≈ Price |
|---|---|---|---|---|
| 31 | **Genasun GV-5-Li-12.5V** | 1 | 3S Li-ion MPPT, **12.5 V CC/CV**, 5 A max, **27 V max input**, 55 W panel rating, 80 g, IP40. Replaces the 12.6 V adapter for solar; top off with the stock adapter for balancing. | € 115 |
| 32 | **Renogy E.FLEX-SE 30W PRO** | 1 | 30 W, **Vmp 15.96 V, Imp 1.88 A, Voc 19.04 V, Isc 1.97 A**, DC + USB, 0.56 kg, folded 268 × 225 × 18 mm. | € 62.99 |
| 33 | **2.5 A blade fuse + holder** | 1 | Controller output positive lead; the UPS input fuse is 3 A. | € 5 |
| 34 | **DC5521 male plug** | 1 | R6 deck DC-099 jack, 5.5 × 2.1 mm, centre-positive. | € 3 |

The panel's Voc is inside the controller's 27 V limit; 30 W gives ≈2.3 A at 12.5 V. Do not connect
the mains adapter and the solar controller at the same time. The deck jack is reachable with the lid
open; the controller sits outside the case, on the panel lead.

Alternatives, not the default:

| Part | Qty | Note | ≈ Price |
|---|---|---|---|
| **CN3722 3S MPPT** (18–25 V in, 12.6 V/3 A) + **Renogy 30 W rigid** (Vmp 18.0 V, Voc 21.6 V) | 1 + 1 | Exact 12.6 V; bare board needs a box and heatsink; 2.8 kg panel. | € 61 |
| **Victron SmartSolar MPPT 75/10** + **Jackery SolarSaga 100W** | 1 + 1 | Set 12.6 V / 2 A; the only path that clamps the 100 W panel. | € 95 + panel |

The Genasun and CN3722 must not be used with the 100 W SolarSaga: they would deliver up to 5 A and
3 A into the charge input.

## D. Fan and case-temperature breakout

Schematic and **50 × 35 mm, two-layer PCB** for the Pi 5 fan pair and the DS18B20 case sensor —
project [`cad/kicad/r6/fan_temp/fan_temp.kicad_pro`](../cad/kicad/r6/fan_temp/fan_temp.kicad_pro).
Fabrication data is in [`fan_temp/gerbers/`](../cad/kicad/r6/fan_temp/gerbers/); the board is
50 × 35 mm, 1.6 mm FR4, with four M2.5 mounting holes. Items 27–30 carry the fans, splitter and
sensor; the board-level parts are:

![Fan and case-temperature breakout PCB](media/fan_temp_pcb.png)

*Top side, annotated for placement. J1 is the Pi FAN input, J2 the splitter output, J4 the Pi
40-pin branch, J3 the DS18B20 header; R1 and C1 sit between them. The four corner holes are M2.5.*

| Ref | Value | Qty | Part | Placement |
|---|---|---|---|---|
| J1, J2 | PI_FAN / SPLITTER | 2 | JST-SH 1.0 4-pin **SMD socket**, SM04B-SRSS-TB | Left and right edges; J1 faces the Pi FAN header, J2 the splitter |
| — | Pi FAN lead | 1 | JST-SH 1.0 4-pin **male-to-male pigtail**, ~100 mm, from the Pi FAN socket to J1 | J1 to Pi FAN |
| J3 | DS18B20 | 1 | 3-pin 2.54 mm header: VDD, DQ, GND | Bottom edge, centre |
| — | DS18B20 lead | 1 | 3-pin 2.54 mm Dupont **female–female** lead, 200 mm; cut one end and solder it to the TO-92 | J3 to the sensor |
| J4 | PI_40PIN | 1 | 3-pin 2.54 mm header: 3V3, GND, GPIO4 | Top edge, centre |
| R1 | 4.7k | 1 | 0805 resistor: DQ pull-up | Centre |
| C1 | 100nF | 1 | 0805, optional decoupling | Upper left |
| — | **Fan/temp PCB** | 5 | 50 × 35 mm, 2-layer, 1.6 mm; fabricate from `fan_temp/gerbers/` | Inside the cassette, near the Pi fan header |

J1 and J2 are sockets. The Pi FAN header is also a socket, so J1 needs the male-to-male pigtail;
the 2-way splitter's male plug goes into J2. J3 takes the DS18B20 lead; J4 takes three Dupont
leads from item 20.

The R6 tray has no dedicated bosses for this board. Mount it on four M2.5 nylon standoffs or a
small printed bracket, with J1 facing the Pi FAN header; keep the board and its solder side clear
of the tray's Ø4 vent grid and the Active Cooler intake.

The PCH carrier is documented separately in [`PCH/PCH.csv`](../cad/kicad/r6/PCH/PCH.csv) and
[`PCH/README.md`](../cad/kicad/r6/PCH/README.md); it is no longer part of this BOM.
