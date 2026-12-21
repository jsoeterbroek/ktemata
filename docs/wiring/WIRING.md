# Ktemata wiring — R7

The R7 build is a 3S pack, 12.6 V charging, the **Waveshare UPS Module 3S**, a Pi 5 and the
**Raspberry Pi Touch Display 2, 7"**. This page is the assembly record; verify pinouts against the
parts and the hardware as received before connecting or powering anything.

## R7 assembly rules

Wire the R7 system with the Dupont jumpers (BOM 12): the UPS header connects straight to the Pi,
with no carrier or prototyping board in between.

1. **Pack and charging.** Three matched cells in 3S, with 12.6 V / 2 A charge equipment. Keep the
   insulating panels fitted and verify pack-fuse placement with the factory holders before assembly.
   The supplied DC5521 lead connects directly to the UPS charge input, and the supplied self-lock
   button plugs directly into the UPS switch input.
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

