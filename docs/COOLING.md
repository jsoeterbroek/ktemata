# R6 — cooling and airflow

**Status: applied in CAD and exported; not printed or measured.** The deck, tray and plenum changes
below are in `r6_deck.scad`, `r6_tray.scad` and `r6_plenum.scad`; the STLs were regenerated (tray
10 236 triangles, plenum 1 494, deck 6 116, 0 bad edges). R6 is a fit prototype; the only thermal
evidence so far is arithmetic from published component dimensions. Powered operation is flat-open
only — closing the host lid means power off — so every path here is for the open posture.

R6 has two air movers and two openings:

- the **Raspberry Pi Active Cooler** on the Pi, which faces down into the cassette with its intake
  **11.2 mm** above the tray floor (`docs/R6.md`, vertical envelope);
- one **Ø38 mm deck opening** at `R6D_FAN_C`, which is a **case** exhaust, not a CPU exhaust. The
  Pi hangs under the display at deck y 60–170; the opening is at y 28.5, in the 60 mm hinge strip.

The tray floor grid under the Pi is the inlet. It is the only opening into the cassette that
reaches the cooler's intake, and it is the part the pre-change build got wrong.

## What the pre-change geometry did

| Item | Pre-change value | Effect |
|---|---|---|
| Deck opening | Ø38 at `(80, 28.5)`, 1134 mm² | 24% of the circle sits directly over the UPS PCB (`x 28–88, y 2–95`); the rest draws through the 4 mm deck-to-UPS gap, about 477 mm² — 42% of the hole |
| Tray grid | 48 × Ø4 on an 11 mm pitch, about 603 mm² | 3 mm floor over an 8 mm pad on the Peli floor. A full-sheet pad seals it; the cooler then pulls against a closed plenum |
| Perimeter gap | 1.5 mm at the floor, widening to about 8 mm at the flared rim (published 236.5 mm floor vs measured 250 mm mouth) | An adequate inlet **only** if the pad has a channel to it. As built with a solid pad, it dead-ends |
| Partition | none | The cassette is one volume. A second deck opening would short-circuit across the hinge strip |

`docs/R6.md` said the UPS was "left of the fan"; the old `(80, 28.5)` opening put its footprint
under it. The opening now sits at 163, 56 mm clear, so the contradiction is closed in CAD. Confirm
the measured UPS still matches `x 28–88, y 2–95`; the new opening no longer depends on that gap.

## Decision

**One inlet at the tray floor, one outlet at the deck, one case fan. This is the third candidate's
principle, with the inlet moved to the floor — not two holes in the deck.**

| Candidate | What it actually does | Verdict |
|---|---|---|
| One deck hole, fan out | Exhaust only. Inlet is the perimeter gap → plenum → floor grid | **Correct**, once the plenum is opened and the fan is moved off the UPS |
| Two deck holes, both out | The same leak split between two suctions. No second path through the Pi, and the fans can recirculate each other's exhaust | **Reject** |
| Two deck holes, one out one in | Both sit in the same 60 mm hinge strip; air crosses the strip 100 mm from the cooler unless a baffle down toward the floor separates them | Fallback only, with a baffle |

A sealed host has no path through its wall; the perimeter gap is the leak that makes the loop work.
Two exhausts do not create a second path, they only pull harder on the same leak.

## Air path

```text
room
  -> perimeter gap (1.5 mm at the floor, ~8 mm at the rim)
  -> printed 8 mm plenum spacer
  -> floor grid under the Pi
  -> Active Cooler intake
  -> cooler exhaust, into the cassette cavity
  -> deck fan at (163, 28.5)
  -> room
```

The cooler and the case fan are in series. The case fan lowers cavity pressure, which helps the
cooler; it does not fight it.

Flow budget: 12 W at a 10 K cavity rise needs about **3.6 m³/h** (`Q = P / (rho * cp * dT)`). A
40 mm 5 V 4-pin fan is roughly 4–6 m³/h free air and about half that through a grille and this path.
One fan is marginal but plausible; fix the restriction before adding a second.

## Applied change set

### Deck — `cad/r6_deck.scad`

```scad
R6D_FAN_C = [163, 28.5];   // was [80, 28.5]
```

Clearances at the new centre:

| Feature | Clearance |
|---|---|
| UPS footprint (`x 28–88`) | 56 mm to the fan edge |
| Switch recess, Ø25 at `(120, 25)` | 11.5 mm to the fan edge |
| Wall-gusset pad, Ø10 at `(197.2, 6.7)` | 16.6 mm to the fan edge |
| Panel pocket at `y 56.99` | 9.5 mm |
| Deck front edge at `y 0` | 9.5 mm |

The grille, the 32 mm screw pattern and the existing fan asserts all follow `R6D_FAN_C`; the
pocket, connector-recess and UPS-clearance asserts pass. Exported: 6 116 triangles, 0 bad edges.

### Tray — `cad/r6_tray.scad`

```scad
R6T_VENT_D = 5;    // was 4
R6T_VENT_P = 10;   // was 11
```

54 × Ø5 instead of 48 × Ø4: about 1060 mm² open instead of 603 mm². The 3 mm floor keeps 5 mm webs;
the grid is unloaded and stays inside the Pi footprint. Exported: 10 236 triangles, 0 bad edges.

### Plenum — printed part

[`cad/r6_plenum.scad`](../cad/r6_plenum.scad) replaces the solid 8 mm foam pad with an 8 mm open
frame: five **30 × 5 mm top-open notches** in the far short wall (750 mm² total), four **Ø10 posts**
tied to the side walls, and a 1.2 mm bottom rim. It is open top and bottom; the tray floor is the
duct roof and the host floor its base. Fit it with the notches at the **far end**, opposite the deck
exhaust. Export: 1 494 triangles, 0 bad edges; 24.9 cm³, about **31 g** of PLA.

- The tray seats at the same 8 mm, so `R6T_PAD` and the deck/glass heights do not change.
- Tape the top edge with 0.5 mm closed-cell foam if the tray does not seat airtight; the 1.4 mm rim
  clearance allows it.
- A 5 mm open-cell filter pad can sit inside the frame under the grid; lift the tray to service it.

Do not fit the plenum backwards: with the notches at the hinge end the inlet is next to the deck
exhaust and the loop short-circuits.

### Second opening — only as a fallback

If the soak still fails after the plenum and the grid are fixed, add a 40 mm **intake** at
`(80, 28.5)` — not a second exhaust. That requires moving the UPS off the deck underside and a
baffle from the deck underside down about 30 mm at `x ≈ 120`, `y 0–60`, so the two openings cannot
short-circuit across the hinge strip. Without the baffle, the second hole makes the case worse.

## Trigger and control

The Pi 5's 4-pin fan header already drives the Active Cooler. Put the case fan on a **4-pin
splitter that passes one tach** (never parallel tach wires) and let the firmware curve drive both.
The curve runs in the VPU and survives a Linux hang; a userspace daemon does not.

The Pi 5 defaults are 50 / 60 / 67.5 / 75 °C at PWM 75 / 125 / 175 / 250 with 5 K hysteresis. For
a case fan, start earlier so the cavity is flushed before the cooler saturates. The installer writes
this curve by default (`--no-fan-curve` keeps a custom one):

```ini
dtparam=fan_temp0=45000,fan_temp0_hyst=5000,fan_temp0_speed=100
dtparam=fan_temp1=55000,fan_temp1_hyst=5000,fan_temp1_speed=150
dtparam=fan_temp2=65000,fan_temp2_hyst=5000,fan_temp2_speed=200
dtparam=fan_temp3=75000,fan_temp3_hyst=5000,fan_temp3_speed=255
```

It replaces any existing `dtparam=fan_temp*` lines and takes effect after a reboot. These are Pi 5
parameters (`/boot/firmware/overlays/README`); PWM is 0–255. Check the splitter's total current
against the header's 5 V budget before fitting two fans.

The DS18B20 case sensor (BOM 30) reads the cavity independently of the SoC; the installer enables
its 1-Wire bus and the admin Power box shows it. It is not in the fan loop. Use it to verify the
cavity stays below 45 °C; if a hot charge derates the pack, use that reading before adding a
case-temperature fan curve.

## Verification gates

- [ ] **UPS footprint:** confirm the measured UPS still matches `x 28–88, y 2–95`; the new opening
      at 163 is 56 mm clear, so a mismatch no longer throttles the fan. The old deck at 80 is
      superseded.
- [ ] **Grid under the cooler:** confirm the tray grid is centred on the Active Cooler's intake, not
      offset by the display's off-centre standoff pattern.
- [ ] **Plenum fit:** notches at the far end, tray seats at 8 mm without rocking, and the top edge
      sealed or taped. Air must pass from the far perimeter gap, through the notches, to the grid.
- [ ] **Inlet works:** tissue or incense at the far perimeter gap is drawn **in** with the deck fan
      running; it must not be blown out or still.
- [ ] **Thermal soak:** 30 min sustained load, flat open. `vcgencmd get_throttled` reports `0x0`,
      SoC below 80 °C, and the cavity ambient below 45 °C (DS18B20, BOM 30).
- [ ] **Fan follows the curve:** after the reboot, `/sys/class/hwmon/hwmon*/pwm1` rises through the
      four levels under load; the tach reports a non-zero value; the case fan does not stall at
      level 1.
- [ ] **Closed-case protection:** the under-deck fan, its screws and the grille clear the UPS, the
      tray floor and the closed keyboard plate; powered operation remains flat-open only.

## Open items

- The plenum's top-edge seal is 0.5 mm tape, not a moulded gasket; the hinge-end leak is unmeasured.
- The UPS bosses, display standoff extensions and the real stack are unmeasured
  (`docs/R6.md`, gates). The 11.2 mm cooler-to-floor figure is arithmetic, not a caliper reading.
- A second fan is a measurement-driven fallback, not part of the baseline.
