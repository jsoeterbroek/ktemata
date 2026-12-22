#!/usr/bin/env python3
"""Battery runtime test: log a Ktemata device's battery state once a minute until it goes down.

Runs on the laptop, not the device, so the log survives the shutdown it is waiting for.
Each sample is one SSH call that reads the UPS gauge (ktemata-ups-tray --once), uptime,
CPU temperature and the backlight state; a ping tells "network up, SSH down" from "off".

  python3 scripts/UPS_3S/runtime_test.py                       # host ktemata-wifi, bus 2
  caffeinate -i python3 scripts/UPS_3S/runtime_test.py --host ktemata-wifi --out run.csv

  python3 scripts/UPS_3S/runtime_test.py --summary run.csv    # summary from a log, any time

Before the first sample a pre-flight check refuses to start unless the device answers, runs
on battery (charger unplugged), shows at least --full-pct charge (default 92 %: this UPS
charger stops at about 12.3 V, 4.1 V per cell, which the gauge shows as about 92 %) and has
its display off. --force skips it; a log
that already has samples is a resumed run and skips it too.

The run starts at the first "On battery" sample and ends at the last sample that answered,
once the device has been unreachable for --down-min minutes (default 10). A summary goes to
the terminal and to <out>.summary.txt. The low-battery guard (ups_guard.py, default 9.9 V)
shuts the Pi down before the pack's own cut-off, so the run ends at that threshold.

EXPECTED VERSUS REAL
  The gauge's "Runtime remaining" (usable Wh left / recent average power) is the expectation.
  The summary compares its first on-battery estimate, as an expected end time, with the real
  end, and lists every hour of the run: the gauge's estimate of the time left against the time
  that was really left. A restarted logger appends to the same CSV and reads the earlier rows.

Keep the laptop awake (caffeinate) and on the same network; a laptop that sleeps logs a gap,
not a shutdown.
"""

import argparse
import csv
import datetime as dt
import os
import re
import subprocess
import sys
import time

REMOTE = r"""
{ups} --i2c-bus {bus} --once 2>&1
echo "Uptime: $(cut -d' ' -f1 /proc/uptime)"
echo "CPU temp: $(awk '{{printf "%.1f", $1/1000}}' /sys/class/thermal/thermal_zone0/temp 2>/dev/null)"
echo "Backlight: $(cat /sys/class/backlight/*/bl_power 2>/dev/null | head -1)"
"""

FIELDS = [
    "time", "status", "uptime_s", "state", "charge_pct", "pack_v", "current_ma",
    "power_w", "runtime_est", "alert", "cpu_c", "display", "note",
]

PATTERNS = {
    "state": r"^State:\s*(.+)$",
    "charge_pct": r"^Charge estimate:\s*([\d.]+)\s*%",
    "pack_v": r"^Pack voltage:\s*([\d.]+)\s*V",
    "current_ma": r"^Battery current:\s*(-?[\d.]+)\s*mA",
    "power_w": r"^Battery power:\s*(-?[\d.]+)\s*W",
    "runtime_est": r"^Runtime remaining:\s*(.+?)(?:\s+at\s+.*)?$",
    "alert": r"^Alert level:\s*(.+)$",
    "uptime_s": r"^Uptime:\s*([\d.]+)",
    "cpu_c": r"^CPU temp:\s*([\d.]+)",
    "display": r"^Backlight:\s*(\d+)",
}


def parse(text):
    row = {}
    for key, pattern in PATTERNS.items():
        match = re.search(pattern, text, re.MULTILINE)
        row[key] = match.group(1).strip() if match else ""
    if row["display"]:
        row["display"] = "on" if row["display"] == "0" else "off"
    if row["uptime_s"]:
        row["uptime_s"] = str(int(float(row["uptime_s"])))
    return row


def minutes(text):
    """ups_tray's format_duration(long=True): "<1 minute", "42 min", "29 h 21 min"."""
    text = (text or "").strip()
    if text.startswith("<1"):
        return 0.5
    match = re.fullmatch(r"(?:(\d+)\s*h\s*)?(\d+)\s*min", text)
    if not match:
        return None
    return int(match.group(1) or 0) * 60 + int(match.group(2))


def clock(t):
    return t.strftime("%a %H:%M")


def ping(host):
    flag = ["-t", "3"] if sys.platform == "darwin" else ["-W", "3"]
    try:
        return subprocess.run(
            ["ping", "-c", "1", *flag, host], capture_output=True, timeout=6
        ).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def sample(args):
    cmd = REMOTE.format(ups=args.ups_tool, bus=args.i2c_bus)
    try:
        result = subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", args.host, cmd],
            capture_output=True, text=True, timeout=30,
        )
    except subprocess.TimeoutExpired:
        result = None
    if result is not None and result.returncode == 0 and "State:" in result.stdout:
        row = parse(result.stdout)
        row["status"] = "up"
        return row
    note = ""
    if result is not None:
        lines = (result.stderr or result.stdout).strip().splitlines()
        note = lines[-1][:120] if lines else f"ssh exit {result.returncode}"
    else:
        note = "ssh timed out"
    return {"status": "ping-only" if ping(args.host) else "down", "note": note}


def preflight(row, full_pct):
    """Problems that make the run unfair, as (problem, fix) pairs; empty when ready."""
    if row.get("status") != "up":
        return [("The device does not answer over SSH"
                 + (" (it answers ping)" if row.get("status") == "ping-only" else ""),
                 "Check that it is on and reachable: ssh " + "<host>")]
    problems = []
    state = row.get("state", "")
    if state != "On battery":
        problems.append((f"The charger is still connected (UPS state: {state or 'unknown'})",
                         "Unplug the charger from the UPS DC5521 input."))
    try:
        charge = float(row.get("charge_pct") or "nan")
    except ValueError:
        charge = float("nan")
    if not charge >= full_pct:
        shown = f"{charge:.1f} %" if charge == charge else "unknown"
        problems.append((f"The pack is not full: {shown} at {row.get('pack_v') or '?'} V "
                         f"(need {full_pct:.0f} % or more)",
                         "Charge to full first: about 100 % (12.6 V) with the charge "
                         "current near zero, then unplug."))
    if row.get("display") == "on":
        problems.append(("The display is on",
                         "Turn it off with the button under the brightness slider in the "
                         "library admin."))
    return problems


def hms(seconds):
    seconds = int(seconds)
    return f"{seconds // 3600} h {seconds % 3600 // 60:02d} min"


def summary(rows):
    rows = sorted(rows, key=lambda r: r["time"])
    up = [r for r in rows if r["status"] == "up"]
    battery = [r for r in up if r.get("state", "").lower().startswith("on battery")]
    lines = []
    if not battery:
        lines.append("No sample on battery: the run never started (was the charger unplugged?).")
        return "\n".join(lines)
    first, last = battery[0], up[-1]
    t0 = dt.datetime.fromisoformat(first["time"])
    t1 = dt.datetime.fromisoformat(last["time"])
    after = [r for r in rows if r["time"] > last["time"]]
    down_at = after[0]["time"] if after else ""
    ended = bool(after)
    lines += [
        f"On battery from   {first['time']}  ({first['pack_v']} V, {first['charge_pct']} %)",
        f"Last answer       {last['time']}  ({last['pack_v']} V, {last['charge_pct']} %, {last['state']})",
        f"First miss        {down_at or '- (still answering: the run has not ended)'}",
        f"Runtime           {hms((t1 - t0).total_seconds())} (to the last answer; the shutdown "
        "falls in the minute after)",
    ]
    powers = [float(r["power_w"]) for r in battery if r.get("power_w")]
    if powers:
        lines.append(f"Battery power     mean {sum(powers) / len(powers):.2f} W, "
                     f"min {min(powers):.2f} W, max {max(powers):.2f} W over {len(powers)} samples")
    if last.get("uptime_s"):
        lines.append(f"Device uptime     {hms(int(last['uptime_s']))} at the last answer")
    if any(r.get("display") == "on" for r in battery):
        lines.append("Note: the display was on for part of the run.")
    lines += expected_vs_real(battery, t0, t1, ended)
    gaps = sum(1 for r in rows if r["status"] != "up" and r["time"] < last["time"])
    if gaps:
        lines.append(f"Note: {gaps} missed sample(s) before the end (network or laptop sleep).")
    return "\n".join(lines)


def expected_vs_real(battery, t0, t1, ended):
    """The gauge's estimate against what happened: at the start, then once an hour."""
    lines = ["", "Expected versus real"]
    first = next((r for r in battery if minutes(r.get("runtime_est")) is not None), None)
    if not first:
        lines.append("  The gauge gave no runtime estimate on battery.")
        return lines
    t_first = dt.datetime.fromisoformat(first["time"])
    est = minutes(first["runtime_est"])
    expected_end = t_first + dt.timedelta(minutes=est)
    real = (t1 - t_first).total_seconds() / 60
    lines.append(f"  Expected at start {hms(est * 60)} (gauge at {clock(t_first)}, "
                 f"{first['power_w']} W) -> ends {clock(expected_end)}")
    if not ended:
        lines.append(f"  So far            {hms(real * 60)} on battery; the run has not ended.")
        return lines
    diff = real - est
    lines.append(f"  Real              {hms(real * 60)} -> ended {clock(t1)}")
    lines.append(f"  Difference        {'+' if diff >= 0 else '-'}{hms(abs(diff) * 60)} "
                 f"({diff / est * 100:+.0f} % against the estimate)" if est else "")
    lines += ["", "      Elapsed   Gauge expects left   Really left   Error"]
    next_hour = 0
    for r in battery:
        t = dt.datetime.fromisoformat(r["time"])
        elapsed = (t - t0).total_seconds() / 60
        if elapsed < next_hour * 60:
            continue
        next_hour = int(elapsed // 60) + 1
        left = minutes(r.get("runtime_est"))
        really = (t1 - t).total_seconds() / 60
        err = f"{(left - really) / really * 100:+.0f} %" if left is not None and really >= 1 else "-"
        lines.append(f"  {hms(elapsed * 60):>11}   {hms(left * 60) if left is not None else '-':>18}"
                     f"   {hms(really * 60):>11}   {err:>5}")
    return lines


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as fh:
        return [{k: (r.get(k) or "") for k in FIELDS} for r in csv.DictReader(fh)]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--host", default="ktemata-wifi", help="ssh host (default ktemata-wifi)")
    p.add_argument("--i2c-bus", type=int, default=2, help="UPS gauge I2C bus (default 2)")
    p.add_argument("--ups-tool", default="/usr/local/bin/ktemata-ups-tray")
    p.add_argument("--interval-s", type=int, default=60, help="seconds between samples (default 60)")
    p.add_argument("--down-min", type=int, default=10,
                   help="stop after this many minutes unreachable (default 10)")
    p.add_argument("--out", help="CSV log (default runtime-<host>-<start>.csv here); "
                   "an existing log is appended to")
    p.add_argument("--summary", metavar="CSV", help="print the summary of a log and exit")
    p.add_argument("--full-pct", type=float, default=92.0,
                   help="charge %% needed to start, read on battery (default 92)")
    p.add_argument("--force", action="store_true", help="start without the pre-flight check")
    args = p.parse_args(argv)

    if args.summary:
        print(summary(load(args.summary)))
        return 0

    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M")
    out = args.out or f"runtime-{args.host}-{stamp}.csv"
    new = not os.path.exists(out)
    rows = load(out)
    if rows:
        print(f"Resuming {out}: {len(rows)} earlier sample(s); pre-flight check skipped.")
    elif not args.force:
        problems = preflight(sample(args), args.full_pct)
        if problems:
            print("Not ready for a runtime test:\n")
            for problem, fix in problems:
                print(f"  - {problem}.\n    {fix.replace('<host>', args.host)}")
            print("\nCharge your device to full first, unplug the charger and turn the display "
                  "off, then run this test again (or pass --force).")
            return 1
        print("Pre-flight OK: on battery, full, display off.")
    down_since = None
    print(f"Logging {args.host} every {args.interval_s} s to {out}; Ctrl-C to stop.", flush=True)
    with open(out, "a", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
        if new:
            writer.writeheader()
        try:
            while True:
                started = time.monotonic()
                row = sample(args)
                row["time"] = dt.datetime.now().isoformat(timespec="seconds")
                rows.append({k: row.get(k, "") for k in FIELDS})
                writer.writerow(row)
                fh.flush()
                if row["status"] == "up":
                    down_since = None
                    left = minutes(row.get("runtime_est"))
                    end = (f"  expects end {clock(dt.datetime.now() + dt.timedelta(minutes=left))}"
                           if left is not None else "")
                    print(f"{row['time']}  up  {row['state']:<14} {row['pack_v']:>6} V "
                          f"{row['charge_pct']:>5} %  {row['power_w']:>6} W  "
                          f"uptime {hms(int(row['uptime_s'] or 0))}  display {row['display']}{end}",
                          flush=True)
                else:
                    down_since = down_since or time.monotonic()
                    print(f"{row['time']}  {row['status']}  {row.get('note', '')}", flush=True)
                    if time.monotonic() - down_since >= args.down_min * 60:
                        break
                time.sleep(max(1, args.interval_s - (time.monotonic() - started)))
        except KeyboardInterrupt:
            print("\nStopped.")
    text = summary(rows)
    with open(out + ".summary.txt", "w") as fh:
        fh.write(text + "\n")
    print("\n" + text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
