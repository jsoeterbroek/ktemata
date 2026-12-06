# Fan and case-temperature breakout

A single-sheet KiCad 10 project for the board that joins the Pi 5 fan pair, the 2-way JST-SH
splitter and the DS18B20 case sensor. The schematic and a **50 × 35 mm, two-layer PCB** are
released; fabrication data is in [`gerbers/`](gerbers/).

| Ref | Part | Nets |
|---|---|---|
| J1 | Pi 5 FAN, JST-SH 1.0 4-pin SMD socket | 1 `+5V`, 2 `FAN_PWM`, 3 `GND`, 4 `FAN_TACH` |
| J2 | 2-way splitter, JST-SH 1.0 4-pin SMD socket | same pinout; the Active Cooler's tach only |
| J4 | Pi 40-pin, 3-wire | 1 `+3V3` (pin 1), 2 `GND` (pin 9), 3 `W1_DQ` (pin 7) |
| J3 | DS18B20, 3-pin | 1 VDD, 2 DQ, 3 GND |
| R1 | 4.7 kΩ | `W1_DQ` to `+3V3` |
| C1 | 100 nF | `+3V3` to `GND`, optional |

The 5 V fan net and the 3.3 V sensor net are separate; only GND is common. J1 and J2 are board
sockets: use a male-to-male JST-SH pigtail from the Pi FAN socket to J1, and plug the splitter's
male plug into J2. The deck fan's tach is left open; keep the Active Cooler on the tach side of
the splitter.

## Board

| Item | Value |
|---|---|
| Size | 50 × 35 mm, 2 layers, 1.6 mm FR4 |
| Mounting | four M2.5 NPTH holes, 3 mm from each edge |
| Connectors | J1/J2 JST-SH 1.0 4-pin SMD sockets; J3/J4 2.54 mm 3-pin headers |
| Passives | R1 4.7 kΩ 0805; C1 100 nF 0805 |
| Copper | F.Cu signal and fan tracks; B.Cu GND ring; GND vias |

The board checks **DRC 0 violations, 0 unconnected pads**. The fabrication set is
[`gerbers/`](gerbers/) (Gerbers plus Excellon drill), and the editable board is
[`fan_temp.kicad_pcb`](fan_temp.kicad_pcb).

Assembly rules, wire gauges, the star ground and the pre-power checks are in
[`docs/WIRING.md`](../../../../docs/WIRING.md) §2, "Fan and temperature breakout".

## Checks

```bash
kicad-cli sch erc --severity-all -o /tmp/fan_temp_erc.rpt fan_temp.kicad_sch
kicad-cli sch export netlist --format kicadxml -o /tmp/fan_temp.xml fan_temp.kicad_sch
kicad-cli pcb drc --severity-all -o /tmp/fan_temp_drc.rpt fan_temp.kicad_pcb
kicad-cli pcb export gerbers -o gerbers/ \
  --layers "F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts" fan_temp.kicad_pcb
kicad-cli pcb export drill -o gerbers/ --format excellon fan_temp.kicad_pcb
```

The schematic is ERC-clean (**0 errors, 0 warnings**) and the board is DRC-clean
(**0 violations, 0 unconnected pads**). The exported netlist is
[`fan_temp.net`](fan_temp.net); the six nets are `+5V`, `FAN_PWM`, `FAN_TACH`, `GND`, `+3V3` and
`W1_DQ`. The project opens as `fan_temp.kicad_pro`.

The installer enables the corresponding firmware pieces by default:
`dtoverlay=w1-gpio,gpiopin=4` and the 45/55/65/75 °C fan curve. See
[`docs/COOLING.md`](../../../../docs/COOLING.md) and
[`docs/POST_INSTALL.md`](../../../../docs/POST_INSTALL.md).
