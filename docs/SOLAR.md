# Solar charging — R8

**Status: recommendation only.** No panel, controller or harness change is in the BOM or
CAD yet. Prices checked 2026-12-08, EU/NL, panel availability re-checked 2026-12-21; they are
indicative.

R8 has one charge input: the Waveshare UPS Module 3S DC5521, specified **12.6 V / 2 A**. Waveshare
ships a 12.6 V / 2 A adapter for it; the input still needs a regulated 3S charge source, not a
bare panel. A **3S MPPT/CC-CV block** goes between the panel and the jack.

## Why a panel cannot connect directly

| | Jackery SolarSaga 100W (JS-100C/F) | UPS Module 3S input |
|---|---|---|
| Voltage | Vmp 20 V, **Voc 24.8–25 V** | **12.6 V** (3S pack, 9–12.6 V) |
| Current | Imp 5 A, **Isc 5.6 A** | **2 A** |
| Regulation | none; USB-C is 5 V/3 A only | 12.6 V / 2 A supply |
| Connector | DC7909/DC8020 8 mm | DC5521 5.5 × 2.1 mm, centre-positive |

Direct connection puts ~2× the rated voltage and up to 2.5× the rated current into the charge
input. The UPS's protections (S-8254AA, AO4407A, HY2213) protect the pack, not the charge input
against a 25 V source. Waveshare's own warning is to use the supplied 12.6 V supply.

## Decision

| Build | Controller | Panel | Added weight | Cost | Verdict |
|---|---|---|---|---|---|
| **Compact** | Genasun **GV-5-Li-12.5V** | Renogy **E.FLEX-SE 30W PRO** | **0.64 kg** | **€178** | **Recommended** for the carried R8 |
| Budget, exact 12.6 V | **CN3722 3S** module | Renogy **30 W rigid** | 2.9 kg | €61 | Cheapest correct electrical match; rigid panel, bare board |
| Reuse a 100 W panel | Victron **SmartSolar MPPT 75/10** | SolarSaga 100W | 4.1 kg | €95 + panel | Only path that clamps the 100 W panel to 2 A |

## Recommended kit

| Part | Key figures | Price |
|---|---|---|
| **Genasun GV-5-Li-12.5V** | 3S Li-ion MPPT, **12.5 V CC/CV**, 5 A max, **27 V max input**, 55 W panel rating, 80 g, 110 × 56 × 29 mm, IP40, 10-year warranty | €115 ([Genasun Europe/DSB Power](https://genasun.eu/products/genasun-gv-5-lithium-12-5-volt-mppt)); $104 ([Sunforge](https://sunforgellc.com/product/gv-5/)) |
| **Renogy E.FLEX-SE 30W PRO** | 30 W, **Vmp 15.96 V, Imp 1.88 A, Voc 19.04 V, Isc 1.97 A**, DC + USB outputs, 0.56 kg, folded **268 × 225 × 18 mm** | €62.99 ([Renogy EU](https://eu.renogy.com/products/renoy-30w-portable-solar-panel)) |
| Fuse + holder | **2.5 A** blade in the positive lead | ~€5 |
| DC5521 male plug | into the R8 deck jack, centre-positive | ~€3 |

The panel's **Voc 19.0 V** is inside the Genasun's 27 V limit and under its 22 V recommended
maximum. Vmp 16 V leaves ~3.4 V headroom over the 12.5 V battery, so the buck MPPT tracks it.
Worst-case output is `30 W × 0.95 / 12.5 V ≈ 2.3 A`.

### Panel rule

The panel is the part most likely to disappear. The E.FLEX-SE 30W PRO is still sold by Renogy EU
(2026-12-21) but is no longer in its menus, and the US store lists it as unavailable. Any
replacement must meet every line:

| Rule | Limit | Why |
|---|---|---|
| Open-circuit voltage | **Voc ≤ 22 V** | Genasun recommended maximum input; 27 V is its absolute limit |
| Maximum-power voltage | **Vmp ≥ 15 V** | ≥2.5 V over the 12.5 V pack, so the buck MPPT can track |
| Rated power | **20–30 W** | `30 W × 0.95 / 12.5 V ≈ 2.3 A` stays under the 2.5 A fuse; less charges slowly |
| Short-circuit current | **Isc ≈ 2 A** (≤2.5 A) | follows from 30 W at 16–18 V; a higher Isc means a bigger panel |
| Output | **DC lead at panel voltage** (DC5521 or bare) | a USB-only panel cannot feed the Genasun |
| Carry | ≤0.9 kg, folds flat | it travels with the case |

Read Voc and Isc from the datasheet, then measure them before the first connection (see the
checklist). A panel sold as "12 V" usually has Voc 21–25 V: check, do not assume.

**Backup panel: Raddy SP30.** 30 W, **Vmp 16.8 V, Imp 1.8 A, Voc 20 V, Isc 1.95 A**, DC5521
output at panel voltage (16.8 V / 1.95 A), QC3.0 and USB-C as well, **0.82 kg**, folded
250 × 315 × 20 mm, CE, 1-year warranty. A 2 m DC5521-to-DC5521 lead is included. It meets the
rule on every line; it is 260 g heavier than the Renogy and only splash-proof, so keep it out of
rain. $49.49 at [Radioddity](https://www.radioddity.com/products/raddy-sp30) (US store); EU
stock is unconfirmed: Amazon ASIN B0CHFHDS11.

The UPS schematic's 1812 input fuse is marked 3 A, and 2.3 A is ≈0.7 C on 3.0–3.5 Ah cells, so a
**2.5 A fuse** is the compromise. Waveshare's 2 A is the supplied adapter's rating, not a hard
cutoff. A 33–39 Wh pack charges from empty in roughly 1.2–1.5 h at full sun, 2–4 h in practice.

### Caveats

- **12.5 V, not 12.6 V.** That is 95–97 % SoC, and the HY2213 balancer operates at the top of
  the charge; at a 12.5 V ceiling it may never conduct. Top off with the stock 12.6 V adapter
  every few months, or order the factory-custom **GV-5-Li-CV at 12.6 V** ($135).
- The Genasun is **IP40**. Treat it as an inline dongle in a dry pouch on the panel lead; its
  LVD load output stays open.
- The R8 deck jack is in the deck top face and is reachable with the **lid open**. Closed-case
  solar charging needs a new sealed feed-through; the current design has none.
- The old **22 × 16 mm MPPT pocket is r5**, not R8. The Genasun does not fit it; use a pouch or
  print a new holder.
- The INA219 cannot distinguish mains from solar (`POWER.md`); record the source manually.
- On a cloudy day a 30 W panel may not keep up with the load. The `ktemata-ups-guard` service
  powers the Pi off cleanly when the pack stays below 9.9 V while not charging
  ([`POST_INSTALL.md`](POST_INSTALL.md#low-battery-shutdown)); with `POWER_OFF_ON_HALT=1` it then
  stays off instead of rebooting into a pack that has only just recovered.
- **Do not connect the mains adapter and the solar controller at the same time.** One source per
  jack; the R8 design has no source ORing.

## Alternatives

### Budget, exact 12.6 V — ~€61

- **CN3722 3S MPPT module**: 18–25 V input, **12.6 V / 3 A** output, 45 × 31 mm. Example specs:
  [LaskaKit LA123046B](https://www.laskakit.cz/en/solarni-nabijecka-li-ion-clanku-cn3722-3s/)
  (sold out); generic CN3722 3S boards are widely available. Verify the 12.6 V setpoint with a
  meter, add a heatsink above 2 A, and put it in a box: it is a bare board with no overcurrent or
  short-circuit protection.
- **Renogy 30 W rigid monocrystalline** (RNG-30D-SS): 30 W, **Vmp 18.0 V, Imp 1.67 A, Voc
  21.6 V, Isc 1.82 A**, 570 × 341 × 25 mm, 2.8 kg, €50.99. This is the 18 V-nominal panel the
  CN3722 expects; output is ~2.1 A at 12.6 V.
- The rigid panel does not fit inside the 236 × 181 mm Peli 1200 interior; it is carried
  separately.

### Reuse the SolarSaga 100W — ~€95 + panel

- **Victron SmartSolar MPPT 75/10**: set a user-defined profile to **absorption 12.6 V, float
  12.6 V, max charge current 2 A**, equalisation off. 75 V PV limit accepts the SolarSaga's
  24.8 V Voc; the 2 A limit is the only way to keep the 100 W panel inside the UPS rating.
  0.5 kg, Bluetooth/app, ~10 mA self-consumption. The 100 W panel is still 4× oversized for a
  25.2 W input, but it reaches 2 A in poor light.
- The Genasun and CN3722 must not be used with the 100 W panel: they would deliver up to 5 A
  and 3 A respectively.

## Wiring

```text
panel DC output ──► controller IN+ / IN−
                    controller BAT+ ──► 2.5 A fuse ──► DC5521 centre
                    controller BAT− ─────────────────► DC5521 sleeve
DC5521 male ──► R8 deck DC-099 jack (5.5 × 2.1, centre-positive)
             ──► supplied lead ──► UPS Module 3S charge input
```

- Confirm centre-positive with a meter before the first plug-in.
- Keep the controller on the panel side of the deck jack; the case stays sealed.
- The controller's output must be **12.6 V (or 12.5 V) CC/CV**, current-limited by the panel or
  the controller to **≤2.5 A** (2 A is Waveshare's nominal adapter rating).
- A 2.5 A fuse is in the positive lead at the controller output; the UPS's own 3 A input fuse
  remains the second barrier.

## BOM delta

Replace the two draft lines in `BOM.md` §B:

| Draft line | Replace with | Price |
|---|---|---|
| 3S solar/charger module with 12.6 V output, €20–35 | Genasun **GV-5-Li-12.5V** (or CN3722 3S for the budget build) | €115 |
| Foldable 20–30 W panel, €50–80 | Renogy **E.FLEX-SE 30W PRO**, or any panel that meets the [panel rule](#panel-rule) (backup: Raddy SP30) | €62.99 |
| — | 2.5 A fuse, holder, DC5521 male plug | ~€8 |

The Genasun exceeds the draft controller budget; the CN3722 stays inside it.

## Verification checklist

- [ ] Panel **Voc and Isc** measured before connection; Voc ≤ 22 V for the Genasun/CN3722.
- [ ] Controller output measured at **12.5–12.6 V** no-load, correct polarity.
- [ ] 2.5 A fuse fitted in the positive lead; UPS input fuse intact.
- [ ] Charge current read at the UPS INA219 (`0x41`): ≤2.5 A, tapering at top of charge; 2 A is
      the nominal adapter rating.
- [ ] No reverse current or panel drain at night.
- [ ] Controller and fuse not hot at 2 A in still air; Genasun in a dry enclosure.
- [ ] Pack top-balanced with the stock 12.6 V adapter, then a capacity check against `POWER.md`.

## References

- Waveshare UPS Module 3S: [wiki](https://www.waveshare.com/wiki/UPS_Module_3S),
  [schematic](https://files.waveshare.com/wiki/UPS%20Module%203S/Ups01.pdf).
- Jackery SolarSaga 100W: [user guide](https://mm.jackery.com/content/dam/jackery/mm/user-guide/sp/Jackery%20SolarSaga%20100W%20Solar%20Panel.pdf).
- Renogy E.FLEX-SE 30W PRO: [EU listing](https://eu.renogy.com/products/renoy-30w-portable-solar-panel).
- Raddy SP30: [user manual with specifications](https://raddy-download.s3.amazonaws.com/Raddy_SP30_User_Manual_20230913.pdf),
  [Radioddity listing](https://www.radioddity.com/products/raddy-sp30).
- Renogy 30W rigid: [EU listing](https://eu.renogy.com/pages/30w-monocrystalline-solar-rigid-panels-rng-30d-ss-html).
- Genasun GV-5: [specifications](https://sunforgellc.com/product/gv-5/).
- CN3722 3S: [module reference](https://www.laskakit.cz/en/solarni-nabijecka-li-ion-clanku-cn3722-3s/).
- Victron SmartSolar 75/10: [product page](https://www.victronenergy.com/solar-charge-controllers/smartsolar-mppt-75-10-75-15-100-15-100-20).
- Power model and pack capacity: [`POWER.md`](POWER.md); parts and prices: [`BOM.md`](BOM.md).
