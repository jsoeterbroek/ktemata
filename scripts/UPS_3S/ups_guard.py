#!/usr/bin/env python3
"""Low-battery shutdown guard for the Waveshare UPS Module 3S.

Powers the Pi off cleanly before the UPS's over-discharge protection cuts its output. Runs as
a root systemd service (ktemata-ups-guard.service), independent of the desktop tray.

The decision uses the pack voltage only. It shuts down when the pack is not charging and every
reading stays below the threshold for the hold time; one reading at or above the threshold, or
any charge current, resets the count. That ignores load spikes, and stays valid when the INA219
current reading saturates. A sensor error never shuts down: a lost gauge is not an
empty pack.

    ups_guard.py --once                 # one reading and the decision, then exit
    ups_guard.py --dry-run              # log what it would do, never power off
    ups_guard.py --threshold-v 10.2     # a more cautious cutoff

The default threshold, 9.9 V (3.3 V a cell under load), is a starting point until the pack's
discharge cutoff is bench-tested (docs/R7.md).
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from dataclasses import dataclass

THRESHOLD_V = 9.9          # loaded 3S pack, 3.3 V a cell
HOLD_S = 60.0              # sustained this long before shutting down
INTERVAL_S = 5.0
SHUNT_OHM = 0.02           # effective gauge shunt, measured (INA219.py)
CHARGE_MA = 20.0           # above this the pack is charging: never shut down
MIN_THRESHOLD_V, MAX_THRESHOLD_V = 9.0, 11.5   # 3.0-3.83 V a cell


@dataclass(frozen=True)
class Reading:
    voltage_v: float
    current_ma: float      # negative while discharging


class Guard:
    """Decide from successive readings whether the pack is empty enough to power off."""

    def __init__(self, threshold_v: float = THRESHOLD_V, hold_s: float = HOLD_S) -> None:
        if not MIN_THRESHOLD_V <= threshold_v <= MAX_THRESHOLD_V:
            raise ValueError(f"threshold must be {MIN_THRESHOLD_V}-{MAX_THRESHOLD_V} V")
        if hold_s < 0:
            raise ValueError("hold time must not be negative")
        self.threshold_v = threshold_v
        self.hold_s = hold_s
        self.low_since: float | None = None

    def update(self, reading: Reading, now: float) -> str:
        """'ok', 'charging', 'low' (counting down) or 'shutdown'."""
        if reading.current_ma > CHARGE_MA:
            self.low_since = None
            return "charging"
        if reading.voltage_v >= self.threshold_v:
            self.low_since = None
            return "ok"
        if self.low_since is None:
            self.low_since = now
        return "shutdown" if now - self.low_since >= self.hold_s else "low"

    def remaining_s(self, now: float) -> float:
        return 0.0 if self.low_since is None else max(0.0, self.hold_s - (now - self.low_since))


def read(bus: int, address: int, shunt_ohm: float = SHUNT_OHM) -> Reading:
    from INA219 import INA219          # vendor driver beside this file; needs python3-smbus
    sensor = INA219(i2c_bus=bus, addr=address, shunt_ohm=shunt_ohm)
    return Reading(sensor.getBusVoltage_V(), sensor.getCurrent_mA())


def log(message: str) -> None:
    print(message, flush=True)         # journald under systemd


def warn_users(message: str) -> None:
    subprocess.run(["wall", message], check=False, capture_output=True)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--i2c-bus", type=int, default=1, help="1 standard pins, 2 for GPIO12/13")
    ap.add_argument("--address", type=lambda s: int(s, 0), default=0x41)
    ap.add_argument("--shunt-ohm", type=float, default=SHUNT_OHM,
                    help=f"effective gauge shunt in ohm (default {SHUNT_OHM})")
    ap.add_argument("--threshold-v", type=float, default=THRESHOLD_V,
                    help=f"pack voltage to shut down below (default {THRESHOLD_V})")
    ap.add_argument("--hold-s", type=float, default=HOLD_S,
                    help=f"seconds below the threshold first (default {HOLD_S:g})")
    ap.add_argument("--interval-s", type=float, default=INTERVAL_S)
    ap.add_argument("--dry-run", action="store_true", help="log only, never power off")
    ap.add_argument("--once", action="store_true", help="print one reading and exit")
    args = ap.parse_args(argv)
    if args.i2c_bus < 0:
        ap.error("--i2c-bus must not be negative")
    if args.interval_s <= 0:
        ap.error("--interval-s must be positive")
    if args.shunt_ohm <= 0:
        ap.error("--shunt-ohm must be positive")
    if not MIN_THRESHOLD_V <= args.threshold_v <= MAX_THRESHOLD_V:
        ap.error(f"--threshold-v must be {MIN_THRESHOLD_V}-{MAX_THRESHOLD_V}")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    guard = Guard(args.threshold_v, args.hold_s)

    if args.once:
        try:
            r = read(args.i2c_bus, args.address, args.shunt_ohm)
        except Exception as exc:               # noqa: BLE001 - report any sensor failure
            print(f"UPS read failed on bus {args.i2c_bus}, 0x{args.address:02x}: {exc}",
                  file=sys.stderr)
            return 1
        state = guard.update(r, time.monotonic())
        print(f"{r.voltage_v:.2f} V  {r.current_ma:+.0f} mA  threshold "
              f"{args.threshold_v:.2f} V  -> {state}")
        return 0

    mode = " (dry run)" if args.dry_run else ""
    log(f"guarding: power off below {args.threshold_v:.2f} V for {args.hold_s:g} s{mode}")
    failing = False
    while True:
        now = time.monotonic()
        try:
            r = read(args.i2c_bus, args.address, args.shunt_ohm)
        except Exception as exc:               # noqa: BLE001
            if not failing:
                log(f"sensor error, not shutting down: {exc}")
            failing = True
            guard.low_since = None
            time.sleep(args.interval_s)
            continue
        if failing:
            log("sensor recovered")
            failing = False

        was_low = guard.low_since is not None
        state = guard.update(r, now)
        if state == "low" and not was_low:
            msg = (f"Ktemata: battery low ({r.voltage_v:.2f} V). Powering off in "
                   f"{guard.remaining_s(now):.0f} s unless charging starts.")
            log(msg)
            warn_users(msg)
        elif state in ("ok", "charging") and was_low:
            log(f"recovered: {r.voltage_v:.2f} V, {r.current_ma:+.0f} mA ({state})")
        elif state == "shutdown":
            msg = f"Ktemata: battery empty ({r.voltage_v:.2f} V). Powering off now."
            log(msg + mode)
            if args.dry_run:
                guard.low_since = None
            else:
                warn_users(msg)
                subprocess.run(["systemctl", "poweroff"], check=False)
                return 0
        time.sleep(args.interval_s)


if __name__ == "__main__":
    raise SystemExit(main())
