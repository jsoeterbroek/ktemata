# KiCad 10.0

## CLI
Use the cli to edit, create kicad files, kicad-cli location:
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli

## Design rules check
Check design rules after each edit, eg.:
/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb drc PCH/PCH.kicad_pcb

# R6 system project

`ktemata.kicad_pro` is a three-sheet A4/A3 wiring project:

| Sheet | File | Contents |
|---|---|---|
| `/` | `ktemata.kicad_sch` | index and reading notes |
| `/Power` | `power.kicad_sch` | 12.6 V input, UPS Module 3S, PCH block (J16), switch and 3S pack |
| `/Pi 5 and its peripherals` | `pi.kicad_sch` | Pi 5, Waveshare 7-inch DSI display, NVMe Base Duo, keyboard, RTC cell |

Nets leave a sheet as global labels; `ktemata_r6_connections.csv` is generated from the exported
netlist:

```bash
kicad-cli sch export netlist --format kicadxml -o /tmp/ktemata_r6.xml ktemata.kicad_sch
python3 ../../../scripts/kicad_netlist_csv.py /tmp/ktemata_r6.xml \
  -o ktemata_r6_connections.csv
```

There is no MCU/status sheet. The Pi 5 sheet keeps the display, storage, keyboard and RTC cell.

# Power / charge carrier board (PCH)

[`PCH/`](PCH/) is a separate single-sheet project and a 63 × 66 mm two-layer board. It is a
power-only carrier with three connectors:

| Connector | Nets | Job |
|---|---|---|
| J5 `UPS3S_HDR_2X4` | `GND` (5/6), `+5V` (7/8); 1–4 NC | Waveshare UPS Module 3S header |
| J7 `UPS_12V6_IN` | `BAT_12V6_OUT`, `GND` | UPS 12.6 V branch in |
| J8 `AUX_12V6_OUT` | `BAT_12V6_OUT`, `GND` | 12.6 V auxiliary output |

There is no conversion, protection, controller, display or charge-sense divider on the board.
Parts are in [`PCH/PCH.csv`](PCH/PCH.csv); fabrication data is in [`PCH/gerbers/`](PCH/gerbers/).
The board checks clean: ERC 0 errors (embedded-symbol warnings only) and DRC 0 violations,
0 unconnected pads. Details and the EMC review are in [`PCH/README.md`](PCH/README.md) and
[`PCH/EMC.md`](PCH/EMC.md); the system-level EMC assessment is [`EMC.md`](EMC.md).

`PCH.net` is the exported netlist and `PCH.kicad_pcb` the board.

# Fan and case-temperature breakout

[`fan_temp/`](fan_temp/) is a standalone single-sheet project for the board that joins the Pi
5 fan header, the 2-way JST-SH splitter and the DS18B20 case sensor. It includes a **50 × 35 mm,
two-layer PCB**; fabrication data is in [`fan_temp/gerbers/`](fan_temp/gerbers/).

| Ref | Connector / part | Nets |
|---|---|---|
| J1 | Pi 5 FAN, JST-SH 1.0 4-pin SMD socket | 1 `+5V`, 2 `FAN_PWM`, 3 `GND`, 4 `FAN_TACH` |
| J2 | 2-way splitter, JST-SH 1.0 4-pin SMD socket | same pinout; Active Cooler tach only |
| J4 | Pi 40-pin, 3-wire | 1 `+3V3` (pin 1), 2 `GND` (pin 9), 3 `W1_DQ` (pin 7) |
| J3 | DS18B20, 3-pin | 1 VDD, 2 DQ, 3 GND |
| R1 | 4.7 kΩ | `W1_DQ` to `+3V3` |
| C1 | 100 nF | `+3V3` to `GND`, optional |

The 5 V fan net and the 3.3 V sensor net are separate; only GND is common. J1/J2 are sockets: a
male-to-male JST-SH pigtail links the Pi FAN socket to J1, and the splitter's male plug goes into
J2. The deck fan's tach is left open. Assembly is in
[`docs/WIRING.md`](../../../docs/WIRING.md) §2.

The board is 50 × 35 mm, 1.6 mm, with four M2.5 holes on a 29 × 44 mm pattern. The R6 tray prints
four matching bosses; the board mounts rotated 90° with J1 toward the far/Pi end. DRC is 0
violations and 0 unconnected pads; Gerbers and drill data are in
[`fan_temp/gerbers/`](fan_temp/gerbers/).
The [board render and placement table](fan_temp/README.md) show the connector roles and mounting
rule.

```bash
kicad-cli sch erc --severity-all -o /tmp/fan_temp_erc.rpt fan_temp.kicad_sch   # 0/0
kicad-cli sch export netlist --format kicadxml -o /tmp/fan_temp.xml fan_temp.kicad_sch
kicad-cli pcb drc --severity-all -o /tmp/fan_temp_drc.rpt fan_temp.kicad_pcb    # 0/0
```

[`fan_temp.net`](fan_temp/fan_temp.net) is the exported netlist; the project opens as
[`fan_temp.kicad_pro`](fan_temp/fan_temp.kicad_pro).
