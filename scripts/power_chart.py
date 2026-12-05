#!/usr/bin/env python3
"""Power model for docs/POWER.md: Ktemata R6 vs Project NOMAD, all running 24/7.

Single source of truth for the numbers in that page. It prints the markdown tables and
writes the two charts, so the prose, the tables and the images cannot drift apart.

  python3 scripts/power_chart.py            # tables to stdout + charts into docs/
  python3 scripts/power_chart.py --tables   # tables only
  python3 scripts/power_chart.py --site     # dark-theme charts to site/img/
  python3 scripts/power_chart.py --compare  # Prepper Disk charts + tables
  python3 scripts/power_chart.py --emp      # EMP shielding tables

Inputs are measured where a measurement exists (see docs/POWER.md for the sources); the
efficiency, depth-of-discharge, peak-sun-hour and panel-derate figures are assumptions and
are named as such in the output.
"""
import sys, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(os.path.dirname(HERE), "docs")

# ---------------- assumptions ----------------
ETA = 0.88          # UPS Module 3S 3S -> 5 V converter, assumed
DOD = 0.85          # usable depth of discharge of the 3S pack
PSH = 3.5           # peak sun hours, Netherlands annual average
DERATE = 0.65       # panel angle/soiling/temperature 0.70 x charger 0.93
GRID = 0.30         # EUR/kWh, for the cost row
PACK_WH = 3 * 3.7 * 3.0     # 3x18650 3.0 Ah in 3S = 33.3 Wh
PACK_WH_35 = 3 * 3.7 * 3.5  # 3.5 Ah cells = 38.9 Wh

# ---------------- Ktemata R6, at the 5 V rail ----------------
# Pi 5 4 GB: 3.0 W headless idle, 8.8 W all-core (raspberry.tips measurements, Oct 2026);
# Waveshare 7inch DSI LCD (C): 5 V / 0.5 A = 2.5 W with backlight; SN740 NVMe: 0.5 W idle /
# 4.7 W max. The 7-inch panel is ~1.1 W above R5's 5-inch panel.
# Cooling: Active Cooler + 40 mm 4010 deck fan on the Pi 5's 5 V header. Neither current is
# published; comparable 4010 fans draw 0.07-0.14 A. Model 0.3 W at low duty, 1.0 W at full.
K = {
    "screen off, Pi up":  (4.0, "Pi 3.0 + NVMe 0.5 + panel logic 0.3 + 0.2 W margin; fans off"),
    "idle, screen on":    (6.5, "Pi 3.0 + NVMe 0.5 + 2.5 W backlight + 0.3 W fans + 0.2 W margin"),
    "reading / Kiwix":    (7.9, "idle + touch and page turns"),
    "browsing + maps":    (10.3, "Chromium, one tab set + 0.5 W fans"),
    "heavy (video/CPU)":  (14.6, "~8.8 W CPU-bound + 7-inch display + 1.0 W fans; thermally capped"),
}

# Ktemata's Pi 5 has the same 2.4/5 GHz radio on board. R6 ships with it DISABLED by policy
# (dtoverlay=disable-wifi), not because the hardware cannot do it; hostapd + dnsmasq make it an
# access point in one config change. AP_EXTRA_W is the estimate for that mode - same order as the
# Prepper Disk's figure, and explicitly not measured on a Pi 5.
AP_EXTRA_W = 0.40

# ---------------- 24/7 duty profiles (at the 5 V rail) ----------------
# Every platform is scored over the same 24 h. Ktemata has a display bolted to it, so it gets
# a realistic profile; NOMAD is headless and serves over the LAN, so 100 % of its time is idle
# or loaded with no display of its own.
PROFILES = {   # values are energy per day at the 5 V rail (Wh), not watts
    "Ktemata R6 — screen off 24 h": (24 * K["screen off, Pi up"][0],
                                     "server role, display never lit"),
    "Ktemata R6 — 4 h reading + 20 h off": (20 * K["screen off, Pi up"][0] + 4 * K["reading / Kiwix"][0],
                                            "4 h reading, display off otherwise"),
    "Ktemata R6 — kiosk, display on 24 h": (24 * K["idle, screen on"][0],
                                            "display always lit; the worst case for R6"),
    "Ktemata R6 — Wi-Fi hotspot (est. +0.4 W)": (24 * (K["screen off, Pi up"][0] + AP_EXTRA_W),
                                            "radio enabled by config, screen off"),
}

# ---------------- Project NOMAD, AI off (idle is unchanged by disabling AI) ----------------
# Measured: OptiPlex 7060/7070 Micro 18/13 W, ThinkCentre M710q 11-13 W, M920q 12-15 W,
# M75q Gen 2 ~12 W (ServeTheHome); Minisforum UM890 Pro 7-9 W idle / 80-90 W load.
# NOMAD's own figure is "15-65 W depending on load".
NOMAD = {
    "NOMAD budget (refurb SFF)":        (14.5, 50, "11-18 W idle measured, mid 14.5"),
    "NOMAD recommended (UM890 class)":   (8.0, 85, "7-9 W idle measured, mid 8.0"),
    "NOMAD power (+RTX 3060)":          (35.0, 250, "30-40 W idle INFERRED (3060 Ti alone ~11 W)"),
}


# ---------------- Prepper Disk (commercial, Raspberry Pi 4B 2 GB headless) ----------------
# Measured Pi 4B idle: 540 mA at 5 V = 2.7 W, nothing on USB (Dramble power benchmarks).
# The board also runs its own Wi-Fi access point; ~0.35 W is an estimate, not a measurement.
PREPPER = {
    "draw": 2.7 + 0.35,
    "devices": 20,            # vendor: "up to 20 phones, laptops and tablets at once"
    "price_eur": 270.95,      # Premium 512 GB, vendor price 28 Oct 2026
    "price_sw_eur": 150.95,   # software-only SD card for an existing Pi
    "storage_gb": 512,
}


def pack(w5v):
    """5 V-rail watts -> watts drawn from the 2S pack."""
    return w5v / ETA


def wh_day_5v(w5v):
    return w5v * 24.0


def panel_w(wh_day_at_pack):
    return wh_day_at_pack / (PSH * DERATE)


def battery_wh(wh_day_at_pack):
    return wh_day_at_pack / DOD


def eur_year(wh_day):
    return wh_day * 365 / 1000.0 * GRID


def fmt_w(w):
    """Whole watts above 20, one decimal below so 6.5 and 14.6 do not read as 6 and 15."""
    return f"{w:.1f}" if w < 20 else f"{w:.0f}"


def rows():
    """(label, headline draw in its own unit, Wh/day at the pack, note)"""
    out = []
    for name, (wh5v, note) in PROFILES.items():
        out.append((name, wh5v / 24.0, pack(wh5v), note))
    for name, (idle, load, note) in NOMAD.items():
        out.append((name, idle, wh_day_5v(idle), note))
    return out


def table_247():
    print("| Platform (24/7, AI off) | Draw | Wh/day | Solar panel | Battery, 1 day | €/yr at €0.30/kWh |")
    print("|---|---|---|---|---|---|")
    for name, w, wh, note in rows():
        unit = "5 V" if name.startswith("Ktemata") else "wall"
        print(f"| {name} | {w:.1f} W ({unit}) | {wh:.0f} | {panel_w(wh):.0f} W | "
              f"{battery_wh(wh):.0f} Wh | €{eur_year(wh):.0f} |")
    print()


def table_ktemata():
    print("| State (R6) | 5 V rail | at pack | runtime, 33.3 Wh | runtime, 38.9 Wh |")
    print("|---|---|---|---|---|")
    for name, (w, note) in K.items():
        r30 = PACK_WH * ETA * DOD / w
        r35 = PACK_WH_35 * ETA * DOD / w
        print(f"| {name} | {w:.1f} W | {pack(w):.1f} W | {r30:.1f} h | {r35:.1f} h |")
    print()


def table_profile_power():
    print("| Platform | Idle | Load | Ratio load/idle |")
    print("|---|---|---|---|")
    print(f"| Ktemata R6 | {K['idle, screen on'][0]:.1f} W (5 V) | "
          f"{K['heavy (video/CPU)'][0]:.1f} W (5 V) | {K['heavy (video/CPU)'][0] / K['idle, screen on'][0]:.1f}x |")
    for name, (idle, load, note) in NOMAD.items():
        print(f"| {name} | {idle:.1f} W | {load} W | {load / idle:.1f}x |")
    print()


def chart_247(path):
    data = rows()
    names = [n for n, _, _, _ in data]
    wh = [w for _, _, w, _ in data]
    panels = [panel_w(w) for w in wh]
    fig, ax = plt.subplots(figsize=(9, 4.2))
    y = range(len(data))
    bars = ax.barh(list(y), wh, color="#4a72b0", height=0.62)
    for i, (b, w, p) in enumerate(zip(bars, wh, panels)):
        ax.text(b.get_width() + 12, i, f"{wh[i]:.0f} Wh/day  ·  {panels[i]:.0f} W panel",
                va="center", fontsize=9, color="#333")
    ax.set_yticks(list(y))
    ax.set_yticklabels(names, fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel("energy per day at the pack (Wh)", fontsize=9)
    ax.set_xlim(0, max(wh) * 1.42)
    ax.set_title("24/7 duty: daily energy and the solar panel that sustains it", fontsize=11)
    ax.grid(axis="x", color="#ddd", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def chart_profile(path):
    fig, ax = plt.subplots(figsize=(9, 3.9))
    groups = [("Ktemata R6\n(5 V rail)", K["idle, screen on"][0], K["heavy (video/CPU)"][0])]
    for name, (idle, load, note) in NOMAD.items():
        groups.append((name.replace(" (", "\n("), idle, load))
    x = range(len(groups))
    w = 0.36
    idle = [g[1] for g in groups]
    load = [g[2] for g in groups]
    b1 = ax.bar([i - w / 2 for i in x], idle, w, label="idle", color="#4a72b0")
    b2 = ax.bar([i + w / 2 for i in x], load, w, label="load", color="#c4622d")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() * 1.08,
                    fmt_w(b.get_height()), ha="center", fontsize=8, color="#333")
    ax.set_yscale("log")
    ax.set_ylabel("power (W, log scale)", fontsize=9)
    ax.set_xticks(list(x))
    ax.set_xticklabels([g[0] for g in groups], fontsize=8.5)
    ax.set_ylim(3, 900)
    ax.set_title("Idle versus load: the recommended NOMAD idles lower than a refurb, but loads far higher",
                 fontsize=10.5)
    ax.grid(axis="y", color="#ddd", lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=9)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------------- EMP shielding geometry (docs/COMPARISON-PREPPERDISK.md) ----------------
# Not a power model: this is what an anti-EMP lining of the Peli 1200 interior has to achieve.
# Worst-case slot-antenna estimate SE(dB) ~ 20*log10(lambda / (2*L)) for the longest aperture L.
# The seam is the binding constraint: an un-gasketed lid joint is an 835 mm slot, which is
# -14.9 dB at 1 GHz, i.e. it amplifies rather than shields. CISA's EMP guidelines put 30 dB as
# the Level 3 floor and 80 dB at Level 4.
EMP = {
    "seam_mm": 835,          # 2 x (236.5 + 181.1), the lid/base joint of a Peli 1200
    "area_cm2": 1730,        # interior surface to coat: 2 floors/ceilings + all walls
    "lambda_mm_1ghz": 299.79,
    "cisa_l3_db": 30,
    "cisa_l4_db": 80,
    "nx3_db": (85, 90),      # vendor-claimed attenuation of the Faraday bag they sell
}


def emp_tables():
    import math
    lam, seam = EMP["lambda_mm_1ghz"], EMP["seam_mm"]

    def se_db(L):
        return 20 * math.log10(lam / (2 * L))

    print("| Longest un-gasketed aperture | Worst-case SE at 1 GHz | Verdict |")
    print("|---|---|---|")
    for L, note in ((seam, "the lid/base seam, as shipped"), (100, "one 10 cm hole"),
                    (20, "one 2 cm hole"), (5, "one 5 mm hole"), (2, "one 2 mm hole")):
        db = se_db(L)
        verdict = "amplifies" if db < 0 else ("below CISA L3" if db < EMP["cisa_l3_db"] else
                                             ("meets L3" if db < EMP["cisa_l4_db"] else "meets L4"))
        print(f"| {L} mm ({note}) | {db:+.1f} dB | {verdict} |")
    print()
    print("| Target | Largest allowed aperture at 1 GHz | What that means |")
    print("|---|---|---|")
    for target, label, means in (
            (30, "CISA Level 3", "contact spacing under ~5 mm: knitted-wire or conductive-elastomer "
                                 "gasket in the existing O-ring groove"),
            (40, "typical MIL-STD-461", "under ~1.5 mm: finger-stock or a machined gasket channel"),
            (80, "CISA Level 4", "under ~0.01 mm: a welded, seamless metal box - not a moulded case")):
        L = lam / (2 * 10 ** (target / 20))
        print(f"| {target} dB ({label}) | {L:.2f} mm | {means} |")
    print()
    print("| Consumable | Quantity for one Peli 1200 |")
    print("|---|---|")
    area_m2 = EMP["area_cm2"] / 10000.0
    print(f"| Conductive coating | {EMP['area_cm2']:.0f} cm² ({area_m2:.3f} m²) → "
          f"≈ {2 * area_m2 / 5 * 1000:.0f} mL for two coats at 5 m²/L coverage |")
    print(f"| Seam gasket | {EMP['seam_mm']:.0f} mm of conductive gasket, one continuous loop |")
    print()


def prepper_tables():
    print("| Machine | Draw | Wh/day | Solar panel | Battery, 1 day | Devices served | Per device |")
    print("|---|---|---|---|---|---|---|")
    rows_pd = [
        ("Prepper Disk (Pi 4B, 512 GB)", PREPPER["draw"], PREPPER["devices"]),
        ("Ktemata R6 (Pi 5, screen off)", K["screen off, Pi up"][0], 1),
        ("Ktemata R6 as a Wi-Fi hotspot", K["screen off, Pi up"][0] + AP_EXTRA_W, PREPPER["devices"]),
        ("Ktemata R6 (4 h reading)", None, 1),
    ]
    for name, w, n in rows_pd:
        if w is None:
            wh = PROFILES["Ktemata R6 — 4 h reading + 20 h off"][0]
            w = wh / 24.0
        else:
            wh = wh_day_5v(w)
        print(f"| {name} | {w:.2f} W | {wh:.0f} | {panel_w(wh):.0f} W | {battery_wh(wh):.0f} Wh | "
              f"{n} | {w / n * 1000:.0f} mW |")
    print()
    # A 5 V USB bank powers the Prepper Disk; it cannot feed Ktemata's HAT (B), which wants
    # 8.4 V on its barrel jack. So this is a Prepper-Disk-only figure, not a shared table.
    print("| Prepper Disk on a 5 V USB power bank | Runtime |")
    print("|---|---|")
    for mah in (10000, 20000):
        wh = mah * 3.7 / 1000.0
        print(f"| {mah // 1000} Ah ({wh:.0f} Wh) | {wh * DOD * ETA / PREPPER['draw']:.1f} h |")
    print()
    # cost: docs/BOM.md's indicative build total (parts + the R6 Peli case) against the vendor price
    kt, pd, pds = 605.0, PREPPER["price_eur"], PREPPER["price_sw_eur"]
    print("| | Ktemata R6 (built) | Prepper Disk Premium | Prepper Disk, software only |")
    print("|---|---|---|---|")
    print(f"| Price | ≈ €{kt:.0f} (docs/BOM.md) | €{pd:.2f} | €{pds:.2f} |")
    print(f"| Ratio to Ktemata | 1.0x | {pd / kt:.2f}x | {pds / kt:.2f}x |")
    print(f"| Storage | 512 GB NVMe (of 833 GiB library) | {PREPPER['storage_gb']} GB microSD | "
          f"{PREPPER['storage_gb']} GB card + your Pi |")
    print()


def chart_prepper(path):
    fig, ax = plt.subplots(figsize=(8.8, 3.8))
    names = ["Prepper Disk\nper connected device (of 20)",
             "Ktemata R6 as a hotspot\nper connected device (of 20)",
             "Ktemata R6\nper reader (the device itself)"]
    vals = [PREPPER["draw"] / PREPPER["devices"] * 1000,
            (K["screen off, Pi up"][0] + AP_EXTRA_W) / PREPPER["devices"] * 1000,
            K["idle, screen on"][0] * 1000]
    bars = ax.barh(names, vals, color=["#4a72b0", "#6b8fbf", "#c4622d"], height=0.5)
    for b, v in zip(bars, vals):
        ax.text(b.get_width() * 1.06, b.get_y() + b.get_height() / 2, f"{v:.0f} mW",
                va="center", fontsize=10)
    ax.set_xscale("log")
    ax.set_xlabel("power attributable to one reader (mW, log scale)", fontsize=9)
    ax.set_xlim(100, 12000)
    ax.set_title("Power per reader: a hotspot is shared, a handheld is not",
                 fontsize=10.5)
    ax.grid(axis="x", color="#ddd", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def chart_autonomy(path):
    # Shipped configuration only. The Prepper Disk takes 5 V on USB-C and ships without a cell,
    # so on its own it has zero autonomy. Ktemata carries a 2S pack that the HAT (B) charges from
    # 8.4 V, which a 5 V USB bank cannot feed without a converter - so the two are not
    # interchangeable and are not plotted against each other on a bank.
    fig, ax = plt.subplots(figsize=(7.6, 3.2))
    names = ["Prepper Disk\nships without a battery",
             "Ktemata R6\nown 33.3 Wh pack"]
    hrs = [0.0, PACK_WH * ETA * DOD / K["idle, screen on"][0]]
    bars = ax.barh(names, hrs, color=["#4a72b0", "#c4622d"], height=0.5)
    for b, h in zip(bars, hrs):
        ax.text(max(h, 0.08) + 0.12, b.get_y() + b.get_height() / 2,
                "needs mains or a USB bank" if h == 0 else f"{h:.1f} h with the screen on",
                va="center", fontsize=9, color="#333")
    ax.set_xlim(0, 8.2)
    ax.set_xlabel("hours of operation without mains", fontsize=9)
    ax.set_title("Autonomy as shipped", fontsize=10.5)
    ax.grid(axis="x", color="#ddd", lw=0.6)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------------- website charts (site/img, dark theme) ----------------
# Same data, different rendering: the docs charts are for a white markdown page and are
# unreadable on ktemata.org's dark background, and their labels are too long for a
# 44 rem column. Nothing here changes a number - it reads K, PROFILES, NOMAD, PREPPER.
SITE = os.path.join(os.path.dirname(DOCS), "site", "img")
SC = {"bg": "#1f2830", "fg": "#f2ebe0", "muted": "#a9b2bb", "line": "#2f3a45",
      "accent": "#c99a63", "second": "#6b8fbf"}


def site_style(fig, ax):
    fig.patch.set_facecolor(SC["bg"])
    ax.set_facecolor(SC["bg"])
    ax.tick_params(colors=SC["muted"], labelsize=9)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(SC["line"])
    ax.title.set_color(SC["fg"])
    ax.xaxis.label.set_color(SC["muted"])
    ax.yaxis.label.set_color(SC["muted"])
    ax.grid(color=SC["line"], lw=0.7)
    ax.set_axisbelow(True)


def chart_site_247(path):
    """Daily energy, 24/7: the four Ktemata duty profiles and the three NOMAD tiers."""
    data = rows()
    short = {"Ktemata R6 — screen off 24 h": "Ktemata R6 · screen off 24 h",
             "Ktemata R6 — 4 h reading + 20 h off": "Ktemata R6 · 4 h reading",
             "Ktemata R6 — kiosk, display on 24 h": "Ktemata R6 · kiosk, display on",
             "Ktemata R6 — Wi-Fi hotspot (est. +0.4 W)": "Ktemata R6 · Wi-Fi hotspot",
             "NOMAD budget (refurb SFF)": "NOMAD budget (refurb SFF)",
             "NOMAD recommended (UM890 class)": "NOMAD recommended",
             "NOMAD power (+RTX 3060)": "NOMAD power (+RTX 3060)"}
    fig, ax = plt.subplots(figsize=(7.0, 3.5))
    y = list(range(len(data)))
    wh = [d[2] for d in data]
    colors = [SC["accent"] if n.startswith("Ktemata") else SC["second"] for n, _, _, _ in data]
    bars = ax.barh(y, wh, color=colors, height=0.6)
    for b, v in zip(bars, wh):
        ax.text(b.get_width() + 10, b.get_y() + b.get_height() / 2, f"{v:.0f}",
                va="center", fontsize=9, color=SC["fg"])
    ax.set_yticks(y)
    ax.set_yticklabels([short.get(n, n) for n, _, _, _ in data], fontsize=8.5, color=SC["fg"])
    ax.invert_yaxis()
    ax.set_xlabel("Wh per day (24/7 duty, AI off)", fontsize=9)
    ax.set_xlim(0, max(wh) * 1.22)
    ax.set_title("Ktemata vs NOMAD: daily energy at the pack", fontsize=10.5, loc="left")
    site_style(fig, ax)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def chart_site_profile(path):
    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    groups = [("Ktemata R6", K["idle, screen on"][0], K["heavy (video/CPU)"][0])]
    for name, (idle, load, note) in NOMAD.items():
        groups.append((name.replace(" (", "\n("), idle, load))
    x = list(range(len(groups)))
    w = 0.36
    b1 = ax.bar([i - w / 2 for i in x], [g[1] for g in groups], w, label="idle", color=SC["second"])
    b2 = ax.bar([i + w / 2 for i in x], [g[2] for g in groups], w, label="load", color=SC["accent"])
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() * 1.1,
                    fmt_w(b.get_height()), ha="center", fontsize=8, color=SC["fg"])
    ax.set_yscale("log")
    ax.set_ylabel("watts (log)", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels([g[0] for g in groups], fontsize=8, color=SC["fg"])
    ax.set_ylim(3, 900)
    ax.set_title("Idle vs load: the Pi peaks 2.2× above idle; a mini PC 10×",
                 fontsize=10.5, loc="left")
    site_style(fig, ax)
    leg = ax.legend(frameon=False, fontsize=9, loc="upper left")
    for t in leg.get_texts():
        t.set_color(SC["fg"])
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def chart_site_runtime(path):
    fig, ax = plt.subplots(figsize=(7.0, 2.9))
    names = ["heavy (video/CPU)", "browsing + maps", "reading / Kiwix",
             "idle, screen on", "screen off, Pi up"]
    hrs = [PACK_WH * ETA * DOD / K[n][0] for n in names]
    labels = ["heavy — video, CPU bound", "browsing + maps", "reading / Kiwix",
              "idle, screen on", "screen off, Pi up"]
    bars = ax.barh(labels, hrs, color=SC["accent"], height=0.55)
    for b, h in zip(bars, hrs):
        ax.text(b.get_width() + 0.06, b.get_y() + b.get_height() / 2,
                f"{h:.1f} h", va="center", fontsize=9, color=SC["fg"])
    ax.set_xlim(0, 8.2)
    ax.set_xlabel("hours on the shipped 33.3 Wh pack (3× 18650, 3.0 Ah)", fontsize=9)
    ax.set_title("Runtime by state, no charging", fontsize=10.5, loc="left")
    site_style(fig, ax)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def chart_site_energy(path):
    """The comparison page: 24/7 energy, Prepper Disk and the three NOMAD tiers.

    Ktemata is at the pack and NOMAD at the wall - in both cases the energy the machine
    actually pulls from its source, conversion losses included, which is what a solar panel
    or battery has to supply. The Prepper Disk has no conversion of its own, so it is at its
    5 V input. Same basis as table_247(); the caption says so."""
    items = [("Prepper Disk (Pi 4B, headless)", PREPPER["draw"] * 24, SC["second"]),
             ("Ktemata R6 · Wi-Fi hotspot", pack(K["screen off, Pi up"][0] + AP_EXTRA_W) * 24,
              SC["accent"]),
             ("Ktemata R6 · kiosk, 24 h on", pack(K["idle, screen on"][0]) * 24, SC["accent"]),
             ("NOMAD recommended", NOMAD["NOMAD recommended (UM890 class)"][0] * 24, SC["second"]),
             ("NOMAD budget", NOMAD["NOMAD budget (refurb SFF)"][0] * 24, SC["second"]),
             ("NOMAD power (+RTX 3060)", NOMAD["NOMAD power (+RTX 3060)"][0] * 24, SC["second"])]
    fig, ax = plt.subplots(figsize=(7.0, 3.1))
    names = [i[0] for i in items]
    wh = [i[1] for i in items]
    bars = ax.barh(names, wh, color=[i[2] for i in items], height=0.6)
    for b, v in zip(bars, wh):
        ax.text(b.get_width() + 10, b.get_y() + b.get_height() / 2, f"{v:.0f} Wh",
                va="center", fontsize=9, color=SC["fg"])
    ax.set_xlim(0, max(wh) * 1.22)
    ax.set_xlabel("energy per day, all four running the same 24 hours", fontsize=9)
    ax.set_title("Same duty, different appetite", fontsize=10.5, loc="left")
    site_style(fig, ax)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def chart_site_readers(path):
    fig, ax = plt.subplots(figsize=(7.0, 2.7))
    names = ["Prepper Disk\nper connected device", "Ktemata R6 hotspot\nper connected device",
             "Ktemata R6\nper reader (the device)"]
    vals = [PREPPER["draw"] / PREPPER["devices"] * 1000,
            (K["screen off, Pi up"][0] + AP_EXTRA_W) / PREPPER["devices"] * 1000,
            K["idle, screen on"][0] * 1000]
    bars = ax.barh(names, vals, color=[SC["second"], SC["accent"], SC["accent"]], height=0.5)
    for b, v in zip(bars, vals):
        ax.text(b.get_width() * 1.08, b.get_y() + b.get_height() / 2, f"{v:.0f} mW",
                va="center", fontsize=9, color=SC["fg"])
    ax.set_xscale("log")
    ax.set_xlim(100, 15000)
    ax.set_xlabel("power per reader (mW, log scale)", fontsize=9)
    ax.set_title("A hotspot shares its power; a handheld does not", fontsize=10.5, loc="left")
    site_style(fig, ax)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def chart_site_autonomy(path):
    fig, ax = plt.subplots(figsize=(7.0, 2.3))
    names = ["Prepper Disk — ships without a cell", "Ktemata R6 — own 33.3 Wh pack"]
    hrs = [0.0, PACK_WH * ETA * DOD / K["idle, screen on"][0]]
    bars = ax.barh(names, hrs, color=[SC["second"], SC["accent"]], height=0.5)
    for b, h in zip(bars, hrs):
        ax.text(max(h, 0.05) + 0.1, b.get_y() + b.get_height() / 2,
                "mains or a USB bank" if h == 0 else f"{h:.1f} h with the screen on",
                va="center", fontsize=9, color=SC["fg"])
    ax.set_xlim(0, 8.2)
    ax.set_xlabel("hours without mains", fontsize=9)
    ax.set_title("Autonomy as shipped", fontsize=10.5, loc="left")
    site_style(fig, ax)
    ax.grid(axis="x"); ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def site_charts():
    os.makedirs(SITE, exist_ok=True)
    outs = {"site_24_7.png": chart_site_247, "site_profile.png": chart_site_profile,
            "site_runtime.png": chart_site_runtime, "site_energy.png": chart_site_energy,
            "site_readers.png": chart_site_readers, "site_autonomy.png": chart_site_autonomy}
    for name, fn in outs.items():
        p = os.path.join(SITE, name)
        fn(p)
        print(f"wrote {p}")


if __name__ == "__main__":
    if "--site" in sys.argv:
        site_charts()
        sys.exit(0)
    if "--compare" in sys.argv:
        os.makedirs(DOCS, exist_ok=True)
        chart_prepper(os.path.join(DOCS, "prepperdisk_served.png"))
        chart_autonomy(os.path.join(DOCS, "prepperdisk_autonomy.png"))
        print(f"wrote {os.path.join(DOCS, 'prepperdisk_served.png')}")
        print(f"wrote {os.path.join(DOCS, 'prepperdisk_autonomy.png')}")
        print()
        prepper_tables()
        sys.exit(0)
    if "--emp" in sys.argv:
        emp_tables()
        sys.exit(0)
    if "--tables" not in sys.argv:
        os.makedirs(DOCS, exist_ok=True)
        chart_247(os.path.join(DOCS, "power_24_7.png"))
        chart_profile(os.path.join(DOCS, "power_profile.png"))
        print(f"wrote {os.path.join(DOCS, 'power_24_7.png')}")
        print(f"wrote {os.path.join(DOCS, 'power_profile.png')}")
        print()
    table_247()
    table_ktemata()
    table_profile_power()
