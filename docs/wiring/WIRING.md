# Ktemata wiring — R7

The R7 build is a 3S pack, 12.6 V charging, the **Waveshare UPS Module 3S**, a Pi 5 and the
**Raspberry Pi Touch Display 2, 7"**. This page is the assembly record; verify pinouts against the
parts and the hardware as received before connecting or powering anything.

## R7 assembly rules

Build the R7 system on the prototyping board with the Dupont jumpers (BOM 20). The custom PCH is a
separate build with its own rules below.

1. **Pack and charging.** Three matched cells in 3S, with 12.6 V / 2 A charge equipment. Keep the
   insulating panels fitted and verify pack-fuse placement with the factory holders before assembly.
   The supplied DC5521 lead connects directly to the UPS charge input; the PCH adds no sense or charge
   path. The supplied self-lock button plugs directly into the UPS switch input.
2. **Pi power.** Use the UPS manufacturer's Pi power lead. Never connect the bench USB-C supply and the
   UPS to the Pi simultaneously. No USB-PD capability is documented; verify loaded voltage,
   peripheral-current behaviour and `vcgencmd get_throttled` rather than relying on the desktop
   warning.
3. **Nothing crosses the hinge.** The keyboard is wireless, the display lead stays inside the cassette,
   and the lid plate is solid. Do not route any cable or ribbon across the case hinge.
4. **One controller.** The Pi 5 is the only computer and the only I²C master. Its bus 2 carries the UPS
   gauge; the Waveshare display's touch interface is a separate connection to the same Pi. Do not add
   a second bus master or a separate controller board.
5. **UPS gauge I²C.** Take SDA, SCL and GND from the UPS 2×4 header to Pi GPIO12/13 (physical pins
   32/33) plus a ground pin; the header's 3.3 V and 5 V pins stay open. Enable
   `dtoverlay=i2c2-pi5,pins_12_13`, confirm the INA219 answers at `0x41` with `sudo i2cdetect -y 2`,
   then install the tray monitor with `sudo ./scripts/UPS_3S/install.sh --i2c-bus 2`.
6. **Display software.** The default Touch Display 2 7" is auto-detected; only the Waveshare deck
   variant needs its overlay (`dtoverlay=vc4-kms-dsi-waveshare-panel,7_0_inchC,i2c1`). Validate the
   overlay and touch operation on the intended Ubuntu release before final assembly.
7. **First power-up.** With the Pi disconnected, verify the pack and regulated outputs, then confirm
   the UPS gauge at `0x41` once the Pi is connected. Repeat the undervoltage check under load.
8. **Proposal gate.** The UPS, display, spacer stack and thermal design still require the bench and fit
   gates in [`R7.md`](../R7.md).

Cooling and case sensing are optional in R7: the deck opening, tray vent grid and fan curve exist,
the hardware does not. The design and its installer setup are in [`AIRFLOW.md`](../AIRFLOW.md).

## R7 PCH assembly rules

The PCH is a passive carrier — no conversion, no fuse, no protection, no monitoring of its own. The
practice is here; confirm the header pinout against the built board.

1. **Match pin 1.** Mate the PCH's 2×4 UPS header J5 one-to-one with the module's header and mark pin 1
   on the cable. A reversed ribbon puts 5 V on an I²C line and 3.3 V on ground; use a keyed connector or
   a shrouded header if you can.
2. **No 5 V distribution.** J5 breaks out the UPS header's SDA, SCL and GND; its 3.3 V and 5 V pins are
   left open. The Pi 5 and 7-inch display stay on the UPS Module 3S's USB-C lead; do not route the Pi's
   5 A through this board.
3. **Direct supplied harnesses.** The red/black self-lock button plugs directly into the UPS switch
   input; the supplied DC5521 lead plugs directly into the UPS charge input. The pack charges with the
   output switch off.
4. **No fuse on the PCH.** The Module 3S's protection covers the in-module 3S pack; the PCH only carries
   post-protection 2 A branches. Do not fit the 5 A cartridge here. If a pack is built outside the
   module, its fuse belongs in the pack's positive lead, upstream of the module.
5. **Ground and mounting.** GND is a filled zone on both copper layers (F.Cu coplanar with the routing,
   B.Cu solid underneath); re-check both fills after any layout change. Mount on the four M2.5 holes
   with nylon standoffs so the JST shells cannot touch the tray or shielding.
6. **First power-up.** With the UPS output off, check the 12.6 V branches for shorts. Then connect the
   charge source and the UPS and confirm the charge branch and the UPS gauge at `0x41`; connect the Pi
   last.
7. **PCH↔UPS cables.** J5 is the 2×4 UPS header and J7/J8 the 12.6 V branch. The supplied charge and
   switch leads connect directly at the UPS, not the PCH. Nothing else connects: there is no sense tap,
   the UPS header's 3.3 V pins are left open because there is no second 3.3 V source, and the J8 12.6 V
   aux remains unused.
