# Airflow and case cooling — R8

**Status: optional hardware. R8 provides the guarded deck opening, the tray vent grid and the
installer fan curve, but ships without the cooler, fan or case sensor.** This page holds the cooling
design and the material that used to sit in [`R8.md`](R8.md), [`wiring/WIRING.md`](wiring/WIRING.md),
[`BOM.md`](BOM.md), [`POST_INSTALL.md`](POST_INSTALL.md) and [`PAINT.md`](PAINT.md).

Without the parts below R8 is a flat-open, passively cooled machine: it is powered off before the host
lid is closed. Fitting them lets the Pi 5 sustain load with the lid open.

## Cooling set

### Fan pair

| Part | Role | Notes |
|---|---|---|
| **Raspberry Pi Active Cooler** | SoC cooler | 63.5 × 42.5 × 13.7 mm; clips to the Pi's component side, which faces down into the cassette. With the R8 Pi plane 29.9 mm behind the glass, its intake sits **14.3 mm** above the tray floor top (11 mm = 8 mm pad + 3 mm floor), over the Ø4 grid. Plugs into the Pi 5 4-pin fan header. |
| **40 mm 4010 fan** (2-pack) | Deck exhaust | 5 V, 4-pin **JST-SH 1.0** plug, 32 mm hole pattern. One fan goes through the deck's Ø38 opening; the second is a spare. Check that the screws span the deck plus the 10 mm fan; otherwise add 4 × M3 × 30 pan-head + nyloc nuts. |
| **2-way 4-pin JST-SH 1.0 splitter** | Shared header | Feeds the Active Cooler and deck fan from the Pi 5's single header. Pass **one tach** only; never parallel tach wires. If unavailable, make one from a JST-SH 4-pin pigtail. |

The Pi 5 firmware curve drives both fans. Use 4-pin 5 V fans and keep the pair under 0.5 A.

### Deck opening

One guarded **Ø38 mm** opening, four M3 holes on the 40 mm fan's **32 mm square** pattern, seven
**1.4 mm full-height guard bars**. The guard bars occupy the deck's full thickness and need no
bridging or support.

| Deck | Centre, deck-local | Notes |
|---|---|---|
| Touch Display 2 (7" and 5") | **(80, 25)** | In line with the charge jack and switch |
| Waveshare 7inch DSI LCD (C) | **(80, 28.5)** | Same opening, shifted to clear the pocket |

The opening pairs with the tray's Ø4 floor grid under the Pi. It is a convection aid in the open
operating posture, not a validated cooling path.

### Tray vent grid

Ø4 mm holes on an **11 mm pitch** through the tray floor, over an **85 × 56 mm** Pi footprint
centred on the display well. The grid keeps the Active Cooler from breathing against a sealed
floor. Keep the 8 mm foam pad and any cable out of the grid.

### Case temperature sensor

**DS18B20**, genuine bare **TO-92**, 3.0–5.5 V, ±0.5 °C; not a wired probe. Mount it in free air
inside the tray, away from the Pi exhaust.

- TO-92 pin order, flat face towards you: **1 GND, 2 DQ, 3 VDD**.
- Board header J3 is **1 VDD, 2 DQ, 3 GND**, so the outer wires cross.
- **4.7 kΩ** from DQ to 3.3 V; a 100 nF capacitor across VDD/GND is optional.
- Pi side: GND to pin 9, DQ to GPIO4 (pin 7), VDD to 3.3 V (pin 1).
- `dtoverlay=w1-gpio,gpiopin=4`; the sensor appears as `/sys/bus/w1/devices/28-*/temp` in
  millidegrees.

The sensor is a monitor, not the fan input: the fan curve remains SoC-driven.

### Fan/temperature breakout

A **50 × 35 mm, two-layer breakout** carries the two fan connectors, the Pi FAN and Pi 40-pin
connectors, the DS18B20 connector, R1 4.7 kΩ and optional C1 100 nF.

![Fan and case-temperature breakout PCB](media/fan_temp_pcb.png)

*Top side. J1 is the Pi FAN input, J2 the splitter output, J4 the Pi 40-pin branch, J3 the DS18B20
header; R1 and C1 sit between them. The four corner holes are M2.5.*

| Ref | Value | Qty | Part | Placement |
|---|---|---|---|---|
| J1, J2 | PI_FAN / SPLITTER | 2 | JST-SH 1.0 4-pin **SMD socket**, SM04B-SRSS-TB | Left and right edges; J1 faces the Pi FAN header, J2 the splitter |
| — | Pi FAN lead | 1 | JST-SH 1.0 4-pin **male-to-male pigtail**, ~100 mm | J1 to Pi FAN |
| J3 | DS18B20 | 1 | 3-pin 2.54 mm header: VDD, DQ, GND | Bottom edge, centre |
| — | DS18B20 lead | 1 | 3-pin 2.54 mm Dupont **female–female** lead, 200 mm; cut one end and solder it to the TO-92 | J3 to the sensor |
| J4 | PI_40PIN | 1 | 3-pin 2.54 mm header: 3V3, GND, GPIO4 | Top edge, centre |
| R1 | 4.7k | 1 | 0805 resistor: DQ pull-up | Centre |
| C1 | 100nF | 1 | 0805, optional decoupling | Upper left |

Mount the board on four M2.5 nylon standoffs or a small printed bracket; the tray has no dedicated
bosses. Face J1 toward the Pi FAN header and keep the board and its solder side clear of the Ø4
grid and the Active Cooler intake.

### Wiring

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

- FAN pinout: **1 +5 V (red), 2 PWM (blue), 3 GND (black), 4 tach (yellow)**. The plugs are keyed
  but small; verify pin 1 and continuity before power.
- Plug the splitter's male plug into J2 and link the Pi FAN socket to J1 with a male-to-male
  JST-SH pigtail. One splitter socket carries all four wires to the Active Cooler; the other
  carries **5 V, PWM and GND only** to the deck fan.
- Leave the deck fan's tach open — cut it at the plug if the splitter commons all four pins. Never
  parallel the two tach wires: the firmware's boot check must see the Active Cooler.
- Keep fan +5 V and sensor +3.3 V separate. Only GND is common, joined at one star point with FAN
  pin 3, splitter pin 3, sensor GND and Pi pin 9.
- Route the deck fan's lead inside the cassette from the deck's hinge strip to the Pi; it must not
  cross the host hinge.
- Use 26 AWG for fan 5 V/GND, 28–30 AWG for PWM/tach/DQ; keep the sensor lead away from the fan PWM
  wire.
- Before power, check continuity net by net, no 5 V–3.3 V short, and no 5 V on DQ.

### Software

The installer writes the Pi 5 firmware curve to `/boot/firmware/config.txt` when fan support is
enabled:

```ini
dtparam=fan_temp0=45000,fan_temp0_hyst=5000,fan_temp0_speed=100
dtparam=fan_temp1=55000,fan_temp1_hyst=5000,fan_temp1_speed=150
dtparam=fan_temp2=65000,fan_temp2_hyst=5000,fan_temp2_speed=200
dtparam=fan_temp3=75000,fan_temp3_hyst=5000,fan_temp3_speed=255
```

The firmware reads the SoC temperature and drives both fans with the same PWM; the splitter passes
only the Active Cooler's tach. It is skipped on anything that is not a Pi 5. Use
`--no-fan-curve` to keep a custom curve or when no fan is fitted.

Verify after the reboot:

```bash
cat /sys/devices/platform/cooling_fan/hwmon/*/fan1_input
cat /sys/devices/platform/cooling_fan/hwmon/*/pwm1
cat /sys/bus/w1/devices/28-*/temp     # 42312 = 42.312 °C
vcgencmd get_throttled               # 0x0 after a 30 min load
```

The installer already carries the fan-curve and 1-Wire edits. The fan curve was tested against
synthetic `config.txt` copies: a fresh file gets four live lines, a second run is byte-identical,
existing `fan_temp*` lines are replaced while a commented line is left alone, `--no-fan-curve` and
a non-Pi 5 model leave the file untouched, and a dry run changes nothing. It has not yet been run
on the Pi 5 with the fans fitted. The case-sensor overlay was tested the same way: one
`dtoverlay=w1-gpio,gpiopin=4`, idempotent, a bare or differently pinned overlay is handled,
`--no-case-temp`, a non-Pi 5 model and a dry run leave the file untouched.

### Power

The Active Cooler plus the 40 mm 4010 draw an estimated **0.3 W at low duty** and **1.0 W at full**.
Neither current is published; comparable 4010 fans draw 0.07–0.14 A, and the Active Cooler current
is unpublished. Unplug the pair and read the UPS INA219 to replace the estimate.

### Thermal gates

R8 should repeat the R8 gates with the cooling fitted:

- Measure Pi temperature, throttling and internal ambient in the flat-open posture under
  representative light and sustained heavy loads.
- Confirm a non-zero `fan1_input` and a rising `pwm1` under load.
- Confirm the foam pad and any cable do not block the tray grid.
- Confirm the deck opening stays clear of the jack, switch, connector recesses and panel pocket.
- Confirm the fan/temp board and its solder side stay off the Ø4 grid and the Active Cooler intake.

## Parts (moved from the R8 BOM)

These were R8 BOM items 27–30. They are R8 parts and are not in the R8 purchasing list.

| # | Part | Qty | Spec / role | ≈ Price |
|---|---|---|---|---|
| 27 | **Raspberry Pi Active Cooler** | 1 | CPU cooler, 63.5 × 42.5 × 13.7 mm. Clips to the Pi's component side; intake 14.3 mm above the tray floor top. | € 6 |
| 28 | **40 mm 4010 fan for Raspberry Pi 5** (2-pack) | 1 pack | 5 V, 4-pin JST-SH 1.0, 32 mm pattern. One deck exhaust, one spare. | € 8 |
| 29 | **2-way 4-pin JST-SH 1.0 fan splitter** | 1 | Shares the Pi header; one tach only. | € 4 |
| 30 | **DS18B20 case temperature sensor** | 1 | Genuine TO-92, 3.0–5.5 V, ±0.5 °C; supplied pull-up is a spare. | € 2.89 |

## Provenance in the R8 tree

The feature is deferred. The current R8 CAD still cuts the guarded deck opening and the tray vent
grid, and the installer still supports the fan curve and case sensor. The KiCad sources for the
fan/temp breakout were removed with `cad/kicad/`; this page retains the design. The R8 BOM, wiring
page and build notes no longer carry them.

If an R8 deck must be fully closed, remove the opening from the deck model before printing; the R8
build does not populate it.

## Sources

- [Raspberry Pi Active Cooler product brief](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008188-DS-2-raspberry-pi-active-cooler-product-brief.pdf):
  dimensions, mounting and ventilation requirements.
- [Raspberry Pi 5 thermal testing](https://www.raspberrypi.com/news/heating-and-cooling-raspberry-pi-5/):
  throttling and Active Cooler behaviour under sustained load.
