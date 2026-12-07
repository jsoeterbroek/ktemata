# Ktemata wiring — R6

Wiring is defined **in KiCad**, not here. Three self-contained KiCad 10 projects: the R6 system
schematic, the R6 PCH (a single-sheet board project with its own PCB), and the fan/case-temperature
breakout (a single-sheet schematic and 50 × 35 mm PCB). Each is opened and checked on its own. **If this
page and a schematic ever disagree, the schematic is right.** The fan pair and case sensor are
documented in the standalone breakout rather than in the R6 system project.

| Project | Path | Status |
|---|---|---|
| R6 | `cad/kicad/r6/ktemata.kicad_pro` | Build and test on a prototyping board; final cassette assembly pending |
| R6 PCH | `cad/kicad/r6/PCH/PCH.kicad_pro` | Custom board; build and test |
| R6 fan/temp | `cad/kicad/r6/fan_temp/fan_temp.kicad_pro` | 50 × 35 mm two-layer PCB; ERC/DRC 0/0 |

```bash
open cad/kicad/r6/ktemata.kicad_pro       # macOS; or pick each project in KiCad
open cad/kicad/r6/PCH/PCH.kicad_pro
open cad/kicad/r6/fan_temp/fan_temp.kicad_pro
```

## 1. The projects

The R6 system project uses an A3 index and two A4 sheets:

| sheet | file | Contents |
|---|---|---|
| `/` | `ktemata.kicad_sch` | Index and reading notes |
| `/Power` | `power.kicad_sch` | **3S pack, 12.6 V charging, UPS Module 3S, PCH block (J16)** |
| `/Pi 5 and its peripherals` | `pi.kicad_sch` | **Waveshare 7inch DSI LCD (C)** including its touch interface; UPS gauge I²C; other functions retained |

The **R6 PCH** is a separate single-sheet project and a 63 × 66 mm two-layer board. It carries the
UPS header and the 12.6 V charge branch. The supplied DC5521 charge lead and
self-lock button plug directly into the UPS, not into the PCH. Its schematic, exported
netlist and board are `PCH.kicad_sch`, `PCH.net` and `PCH.kicad_pcb`; parts are in
[`PCH/PCH.csv`](../cad/kicad/r6/PCH/PCH.csv). The R6 `/Power` sheet includes it as block **J16**; the Pi sheet uses
the same global nets, so it does not repeat the block. Connector pinouts stay in the project, not in this page.

The **fan/temperature breakout** is a standalone project with a 50 × 35 mm two-layer PCB in
[`cad/kicad/r6/fan_temp/`](../cad/kicad/r6/fan_temp/fan_temp.kicad_pro). It carries the two fan
connectors, the Pi FAN and Pi 40-pin connectors, the DS18B20 connector, R1 and optional C1. Its
exported netlist is `fan_temp.net`; ERC is **0 errors, 0 warnings** and DRC is **0 violations,
0 unconnected pads**. Fabrication data is in `fan_temp/gerbers/`. Assembly is in §2,
"Fan and temperature breakout".

In the system project, one connector-shaped block per module (`Ktemata:` symbols — also a real library, `ktemata.kicad_sym`,
registered by the project's `sym-lib-table`). Within a sheet the nets are **routed**: each multi-pin net
gets a vertical trunk in the left gutter with a horizontal tap to every pin, junctions where a tap meets
the trunk, and its name on a global label at the top of the trunk. Pins whose net leaves the sheet get a
stub and a global label instead. Wire colour is cosmetic and per-wire: on the power sheet the supplied
UPS button's two terminals are drawn red and black to match its harness. Global labels throughout means a net keeps one bare name across the
whole project, which is what the CSV and this page refer to — and **ERC is clean: 0 violations**.

Derived views, generated from the project — never edited by hand:

```bash
kicad-cli sch export pdf -o ktemata_r6_wiring.pdf cad/kicad/r6/ktemata.kicad_sch
kicad-cli sch erc --severity-all -o /tmp/ktemata_r6_erc.rpt cad/kicad/r6/ktemata.kicad_sch
kicad-cli sch export netlist --format kicadxml -o /tmp/ktemata_r6.xml cad/kicad/r6/ktemata.kicad_sch
python3 scripts/kicad_netlist_csv.py /tmp/ktemata_r6.xml \
  -o cad/kicad/r6/ktemata_r6_connections.csv
python3 scripts/check_bom.py /tmp/ktemata_r6.xml
```

The PCH board is checked separately — ERC for the schematic, DRC for the PCB:

```bash
kicad-cli sch erc --severity-all -o /tmp/pch_erc.rpt cad/kicad/r6/PCH/PCH.kicad_sch
kicad-cli pcb drc --severity-all -o cad/kicad/r6/PCH/DRC.rpt cad/kicad/r6/PCH/PCH.kicad_pcb
```

`cad/kicad/r6/PCH/PCH.net` is the exported netlist. The PCH uses library symbols embedded in the schematic,
so ERC reports `lib_symbol_mismatch` warnings but no electrical errors; DRC is clean.

`cad/kicad/r6/ktemata_r6_connections.csv` is a generated output: one row per pin on every net, so it
cannot drift from the schematic. Edit the schematic to change a connection; never edit the CSV by hand.

[`BOM.md`](BOM.md) stays a separate purchasing list — prices, suppliers, mechanical parts, none of which a
schematic has. The link between the two is a `Part` field on every block naming its BOM item, and

```bash
python3 scripts/check_bom.py /tmp/kt.xml
```

fails if a block names an item the BOM does not have, or if two blocks claim the same one. BOM items with
no symbol (screws, cables, the case) are listed, not failed.

## 2. R6 assembly rules

Use the **R6** schematic for the prototyping build. The custom PCH is a separate build with its own rules in
§3; on the prototyping board, make the same connections with the Dupont jumpers (BOM 20).

1. **Pack and charging.** Three matched cells in 3S, with 12.6 V / 2 A charge equipment. Keep the
   insulating panels fitted and verify pack-fuse placement with the factory holders before assembly. The
   supplied DC5521 lead connects directly to the UPS charge input; the PCH adds no sense or charge path.
   The supplied self-lock button plugs directly into the UPS switch input.
2. **Pi power.** Use the UPS manufacturer's Pi power lead. Never connect the bench USB-C supply and the UPS
   to the Pi simultaneously. No USB-PD capability is documented; verify loaded voltage, peripheral-current
   behaviour and `vcgencmd get_throttled` rather than relying on the desktop warning.
3. **Case fan and splitter.** The Pi 5's dedicated 4-pin **JST-SH 1.0** fan header drives the Active
   Cooler (BOM 27) and the deck fan (BOM 28) through the 2-way splitter (BOM 29). Pinout: **1 +5 V
   (red), 2 PWM (blue), 3 GND (black), 4 tach (yellow)**. The plugs are keyed but small; verify pin 1
   and continuity before power. Plug the splitter's male plug into J2 and link the Pi FAN socket to
   J1 with a male-to-male JST-SH pigtail; one splitter socket carries all four wires to the Active
   Cooler, the other **5 V, PWM and GND only** to the deck fan. Leave the deck fan's tach open — cut
   it at the plug if the splitter commons all four pins — and never parallel the two tach wires: the
   firmware's boot check must see the Active Cooler. Both fans are 5 V; keep the pair under 0.5 A.
   Route the deck fan's lead inside the cassette from the deck's hinge strip to the Pi; it must not
   cross the host hinge. After boot, confirm a non-zero `fan1_input` and a rising `pwm1` under load.
   This harness is on the standalone fan/temp breakout, not in the R6 system project. The drive
   curve is in [`COOLING.md`](COOLING.md).
4. **Case temperature sensor.** Fit the DS18B20 (BOM 30) in free air inside the tray, away from the
   Pi's exhaust. For a TO-92: **pin 1 GND** to Pi pin 9, **pin 2 DQ** to GPIO4 (pin 7), **pin 3 VDD**
   to 3.3 V (pin 1), with a **4.7 kΩ** resistor from DQ to 3.3 V. Enable
   `dtoverlay=w1-gpio,gpiopin=4`; the sensor appears as `/sys/bus/w1/devices/28-*/temp` in
   millidegrees. Verify the pinout first if it is a wired probe. This sensor is on the same
   fan/temp breakout board: J3 is the DS18B20 header and J4 the Pi 40-pin branch.
5. **Nothing crosses the hinge.** The keyboard is wireless, the display lead stays inside the cassette, and
   the lid plate is solid. Do not route any cable or ribbon across the case hinge.
6. **One controller.** The Pi 5 is the only computer and the only I²C master. Its bus 2 carries the UPS
   gauge; the Waveshare display's touch interface is a separate connection to the same Pi. Do not add a
   second bus master or a separate controller board.
7. **UPS gauge I²C.** Take SDA, SCL and GND from the UPS 2×4 header to Pi GPIO12/13 (physical pins 32/33)
   plus a ground pin; the header's 3.3 V and 5 V pins stay open. Enable
   `dtoverlay=i2c2-pi5,pins_12_13`, confirm the INA219 answers at `0x41` with `sudo i2cdetect -y 2`, then
   install the tray monitor with `sudo ./scripts/UPS_3S/install.sh --i2c-bus 2`.
8. **Display software.** The Waveshare panel is not the automatically configured Touch Display 2. Validate
   the R6 overlay and touch operation on the intended Ubuntu release before final assembly.
9. **First power-up.** Follow the R6 schematic with the Pi disconnected, verify the pack and regulated
   outputs, then confirm the UPS gauge at `0x41` once the Pi is connected. Repeat the undervoltage check
   under load.
10. **Proposal gate.** ERC and netlist validation are complete, but the UPS, display, spacer stack and
    thermal design still require the bench and fit gates in [`R6.md`](R6.md).

### Fan and temperature breakout

The fan pair and the case sensor are outside the KiCad system project. A small board near the
Pi's fan header joins them without a harness crossing the hinge. The editable schematic and PCB are
[`cad/kicad/r6/fan_temp/fan_temp.kicad_pro`](../cad/kicad/r6/fan_temp/fan_temp.kicad_pro)
(ERC/DRC 0/0; connectors J1–J4, R1 4.7 kΩ, optional C1 100 nF).

```text
Pi FAN socket -> male JST-SH pigtail -> board -> splitter -> Active Cooler (tach)
                                                           -> deck fan (tach open)
Pi 40-pin 1/7/9 -> 3-wire -> board -> DS18B20 + 4.7k pull-up
```

| Net | Pi FAN | Splitter fan side | DS18B20 | Pi 40-pin |
|---|---|---|---|---|
| +5 V | 1 | 1 | — | — |
| PWM | 2 | 2 | — | — |
| GND | 3 | 3 | 3 | 9 |
| Tach | 4 | 4 | — | — |
| +3.3 V | — | — | 1 | 1 |
| DQ | — | — | 2 | 7 |

- Fit **4.7 kΩ** from DQ to 3.3 V; a 100 nF capacitor across the DS18B20 VDD/GND is optional but
  useful.
- Keep the fan +5 V and the sensor +3.3 V separate. Only GND is common, joined at one star point
  with FAN pin 3, splitter pin 3, sensor GND and Pi pin 9.
- J1 and J2 are board sockets. Use a male-to-male JST-SH pigtail from the Pi FAN socket to J1;
  plug the splitter's male plug into J2. Alternatively cut the splitter's male plug and solder
  its four wires to J2, keeping one male pigtail to the Pi.
- Put the Active Cooler on the splitter socket whose pin 4 is the tach the Pi sees; leave the
  deck fan's tach open. If the splitter commons all four pins, cut the deck fan's yellow tach at
  its plug. Both fans share PWM; use 4-pin 5 V fans.
- DS18B20 TO-92 pinout, flat face towards you, legs down: **1 GND, 2 DQ, 3 VDD**. J3 is
  **1 VDD, 2 DQ, 3 GND**, so the outer wires cross. Use a 3-pin Dupont lead from J3 and solder its
  cut end to the sensor. Fit one 4.7 kΩ pull-up only (R1); the resistor supplied with the sensor is
  a spare. Use 3-wire power, not parasite power, and mount the sensor in free air away from the Pi
  exhaust.
- The R6 tray prints four M2.5 bosses for the 50 × 35 mm PCB on a 29 × 44 mm pattern. Fit the
  board rotated 90° clockwise — J1 toward the far/Pi end, J2 toward the hinge — with four
  M2.5 × 6 self-tapping screws. The underside sits 5 mm above the floor, clear of the UPS, deck
  fan opening, Ø5 vent grid and PCH. Use 26 AWG for fan 5 V/GND, 28–30 AWG for PWM/tach/DQ; keep
  the sensor lead away from the fan PWM wire.
- Before power, check continuity net by net, no 5 V–3.3 V short, and no 5 V on DQ.
- The installer already writes `dtoverlay=w1-gpio,gpiopin=4` and the fan curve. After reboot:
  `cat /sys/bus/w1/devices/28-*/temp`,
  `cat /sys/devices/platform/cooling_fan/hwmon/*/fan1_input` and
  `cat /sys/devices/platform/cooling_fan/hwmon/*/pwm1`.

## 3. R6 PCH assembly rules

The PCH is a passive carrier — no conversion, no fuse, no protection, no monitoring of its own. Nets and
pins live in [`PCH.kicad_pro`](../cad/kicad/r6/PCH/PCH.kicad_pro); the practice is here.

1. **Match pin 1.** Mate the PCH's 2×4 UPS header J5 one-to-one with the module's header and mark pin 1 on
   the cable. A reversed ribbon puts 5 V on an I²C line and 3.3 V on ground; use a keyed connector or a
   shrouded header if you can.
2. **No 5 V distribution.** J5 breaks out the UPS header's SDA, SCL and GND; its 3.3 V and 5 V pins are
   left open. The Pi 5 and 7-inch display stay on the UPS Module 3S's USB-C lead; do not route the Pi's
   5 A through this board.
3. **Direct supplied harnesses.** The red/black self-lock button plugs directly into the UPS switch input;
   the supplied DC5521 lead plugs directly into the UPS charge input. The pack charges with the output
   switch off.
4. **No fuse on the PCH.** The Module 3S's protection covers the in-module 3S pack; the PCH only carries
   post-protection 2 A branches. Do not fit the 5 A cartridge here. If a pack is built outside the module,
   its fuse belongs in the pack's positive lead, upstream of the module.
5. **Ground and mounting.** GND is a filled zone on both copper layers (F.Cu coplanar with the routing, B.Cu solid underneath); re-check both fills after any layout change. Mount on
   the four M2.5 holes with nylon standoffs so the JST shells cannot touch the tray or shielding.
6. **First power-up.** With the UPS output off, check the 12.6 V branches for shorts. Then connect the charge
   source and the UPS and confirm the charge branch and the UPS gauge at `0x41`; connect the Pi last.
7. **PCH↔UPS cables.** J5 is the 2×4 UPS header and J7/J8 the 12.6 V branch. The supplied charge and
   switch leads connect directly at the UPS, not the PCH. Nothing else connects: there is no sense tap,
   the UPS header's 3.3 V pins are left open because there is no second 3.3 V source, and the J8 12.6 V aux
   remains unused.
