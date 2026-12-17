# Offline knowledge systems compared

> **ACID for a turnkey rugged appliance; NOMAD for AI/multi-user/server duty; Ktemata for an
> open, low-power, repairable build you own.**

**Ktemata R7 vs ACID Laptop V2 vs a typical Project NOMAD build.**

Three answers to the same question — how do you keep a useful library when the network is gone —
from three different directions:

- **Ktemata R7** is a DIY rugged laptop: a Peli 1200, a Raspberry Pi 5, a 7" touch display and a
  3S UPS, with printed parts and open CAD. It is the project this repository documents.
- **ACID Laptop V2** is a turnkey product from Avant-Garde Labs: a sealed, IP67-rated 10.1" offline
  library laptop with a fixed content set.
- **Project NOMAD** is open-source software for an x86 Linux box. The "typical" configuration below
  is its **recommended mini-PC tier** ($500–800, Ryzen 7/9, 32 GB, 1 TB); its **NOMAD Deck** is a
  documented $2,400 portable build in a Pelican 1510, called out separately because it is the
  closest thing to a NOMAD laptop.

Prices are from December 2026, before tax and shipping, and currencies are not converted
precisely. Specs marked **vendor claim** or **estimate** are not independently verified.

**Bias note:** Ktemata is this repository's project. Its numbers come from the design model and BOM;
ACID's come from the vendor listing; NOMAD's come from the project's own measured builds. Where a
number is unmeasured or unpublished, it says so.

---

## At a glance

| | **Ktemata R7** | **ACID Laptop V2** | **Project NOMAD** |
|---|---|---|---|
| **What it is** | DIY printed laptop in a Peli 1200 | Turnkey rugged offline laptop | Software for an x86 mini PC; Deck and cyberdeck builds add portability |
| **Price** | ≈ €550–660 in parts (≈ $600–720) | $690–700 | $850–1,150 typical cyberdeck; $500–800 headless server; Deck ≈ $2,400 |
| **Compute** | Raspberry Pi 5, 4 GB | **Not published** by the vendor | Ryzen 7/9 (780M/890M class), 32 GB |
| **Storage** | 2 × 512 GB NVMe (1 TB) | Fixed, "completely filled" | 1 TB NVMe, upgradeable |
| **Display** | 7" 720 × 1280 touch | 10.1" touch | None (BYO); Deck has 16.1" 1440p |
| **Keyboard** | Rii K06, 151 × 59 mm | Full-size | BYO |
| **Battery** | 3S 18650, 33–39 Wh | Built in; **16+ h**, 24+ h screen off (vendor claim) | None in the server; Deck uses a 240 Wh power station |
| **Ruggedness** | Peli 1200 case (IP67 empty); build not rated | **IP67 rated** | None; Deck is a Pelican 1510 build, not rated |
| **AI** | Optional 3B model, a few tokens/s | None documented | **8B at 12–17 tok/s** on 780M; much faster with a GPU |
| **Openness** | MIT software, CC BY-SA 4.0 CAD/docs | Closed hardware, software and content | Apache 2.0 software; BYO hardware |
| **DIY effort** | High: print, assemble, flash, solder | None: unbox and use | Low for software; medium for the Deck |
| **Best for** | Owners/builders who want open, low-power, repairable | Non-technical buyers who want it now, long battery, water resistance | AI, homelab, classrooms, multi-device libraries |

*NOMAD's compute and storage rows describe its recommended mini-PC tier; the cheaper $850–1,150
cyberdeck and the $2,400 Deck are detailed in the hardware and cost sections.*

---

## Feature matrix

| Feature | Ktemata R7 | ACID V2 | NOMAD recommended | NOMAD Deck |
|---|---|---|---|---|
| Screen included | 7" touch | 10.1" touch | No | 16.1", no touch |
| Keyboard included | Compact, with touchpad | Full-size | No | Folding, with trackpad |
| Battery included | 33–39 Wh | Yes | No | 240 Wh power station |
| Solar input | External 3S MPPT/CC-CV | Not documented | Via power station | 110 W panel input |
| IP rating | Case only; build not rated | **IP67 rated** | None | Case only; build not rated |
| Local AI | Optional 3B, a few tok/s | None documented | 8B at 12–17 tok/s; GPU faster | Same as recommended |
| Content updates | Upload ZIMs | No easy path | Online when available | Online when available |
| Multi-device serving | Wi-Fi AP / captive portal | Wi-Fi hotspot | Yes | Yes |
| Admin UI | Yes | None documented | Yes | Yes |
| Open source | MIT software, CC BY-SA CAD | No | Apache 2.0 | Apache 2.0 |
| Printable parts | Yes | No | No (BYO hardware) | Yes, 10 parts |
| Repairable / upgradeable | Component level | Vendor parts | Yes | Yes |
| Storage upgrade | Two M.2 slots, populated | No | Yes | Yes |
| Active cooling | Optional fan provision | Unknown | Yes | Yes |
| Video / media | Only through ZIM content | TED/Khan videos included | Jellyfin and other services | Jellyfin and other services |

## Hardware

### Ktemata R7

| Item | Detail |
|---|---|
| Computer | Raspberry Pi 5, 4 GB |
| Storage | Pimoroni NVMe Base Duo, 2 × 512 GB WD SN740 (ASM1182e, PCIe Gen 2, ~220 MB/s per drive under load) |
| Display | Raspberry Pi Touch Display 2, 7", 720 × 1280, MIPI DSI, touch over I²C |
| Keyboard | Rii K06, 2.4 GHz/Bluetooth, touchpad, 151 × 59 × 11 mm |
| Case | Peli 1200, 236.5 × 181.1 mm plan, 74.4 mm base + 30.2 mm lid |
| Power | Waveshare UPS Module 3S + 3 × 18650 (3S), 5 V/5 A out, 12.6 V/2 A charge in |
| Battery | 33.3 Wh (3.0 Ah cells) to 38.9 Wh (3.5 Ah cells) |
| Cooling | Passive; guarded 38 mm deck opening and tray vent grid provision an optional fan |
| Dimensions / mass | Case is 270 × 246 × 124 mm class; finished build ≈ 2.5–3.0 kg (**estimate, not published**) |
| Build | Printed tray, deck halves and lid plate; off-the-shelf electronics; perfboard or PCH power carrier |

The Pi 5 is the limiting part. Four gigabytes is enough for Kiwix, maps, the admin and a small
model, but it is not an AI machine and it will thermal-limit under a sustained all-core load. The
7" panel and tiny keyboard make it a notebook, not a workstation.

### ACID Laptop V2

| Item | Detail |
|---|---|
| Computer | **Not published.** The listing sells an appliance, not a spec sheet. Ask the vendor before buying if CPU/RAM matter to you. |
| Storage | Fixed capacity, described as completely filled with the included library |
| Display | 10.1" touch |
| Keyboard | Full-size, integrated |
| Case | IP67-rated rugged enclosure |
| Power | Internal battery; USB-C charging; can recharge other devices; ships with a 120 V USB-A power block |
| Battery life | 16+ hours, 24+ hours with the display off (**vendor claim**) |
| Content | 60,000 books, Wikipedia, WikiMed, Wikivoyage, iFixit, Ready.gov, TED, Khan Academy, government survival documents (**vendor claim**) |
| Updates | No easy update path: the vendor FAQ says the content is in an uncommon rendered format and the storage is full |
| AI | None documented |
| Mass | **Not published** |
| Origin | Assembled in New York from internationally sourced parts |

Avant-Garde Labs also lists an **ACID Laptop V3** pre-order ($829) and the smaller ACID Mini
models; this comparison is the V2 as currently sold.

ACID competes on finish, battery and ruggedness, not on transparency. The lack of published compute
makes it hard to compare on performance; the fixed content makes it hard to compare on freshness.
It is the only one of the three that arrives as a finished, rated appliance.

### Project NOMAD (recommended tier and Deck)

| Item | Recommended server | NOMAD Deck |
|---|---|---|
| Computer | Minisforum/Beelink, Ryzen 7/9 (8845HS, 780M/890M), 32 GB DDR5, 1 TB NVMe | Minisforum UM890 Pro, 64 GB, 1 TB |
| Display | None — access from any browser on the LAN | ARZOPA Z3FC 16.1", 2560 × 1440, USB-C |
| Keyboard | None | ProtoArc XK01 TP folding keyboard with trackpad |
| Network | Your LAN; a router/AP for a private network | GL.iNet Beryl 7 travel router |
| Power | Mains; a UPS is recommended | EcoFlow RIVER 2, 240 Wh, 110 W solar input |
| Case | None | Pelican 1510 with 10 printed PETG parts |
| Mass | Mini PC only: ~0.6 kg | ≈ 8–10 kg (**estimate**: case, power station, PC, monitor) |
| Price | $500–800 | ≈ $2,400 as configured |

NOMAD is a software stack first. It runs on almost any x86 Ubuntu/Debian machine; the "typical"
configuration is a mini PC in a closet, not a laptop. The Deck is a personal, documented build —
not a product — and its 240 Wh power station is above the 100 Wh carry-on limit.

A cheaper **portable NOMAD cyberdeck** is the other common shape. Gridless Geek's November 2026
build (the independent comparison linked below) uses:

| Item | Detail |
|---|---|
| Computer | Beelink EQR7, Ryzen 7 7735U, 32 GB DDR5, 1 TB NVMe |
| Display | ARZOPA 15.6" 1080p portable USB-C |
| Keyboard | ProtoArc XK01 folding keyboard with trackpad |
| Network | GL.iNet Slate AX, Wi-Fi 6 |
| Power | EcoFlow RIVER 2 (256 Wh) at basecamp, or 2 × 99.6 Wh USB-C power banks for carry-on |
| Case | Apache 4800 / Pelican 1500 class hard case |
| Cost | **$850–1,150** |

The 7735U has Radeon 680M graphics, so its 8B AI is slower than the 780M/890M builds above. Its
advantage is price and carry-on power: two 99.6 Wh packs are each under the 100 Wh airline limit,
where the Deck's single 240 Wh station is not.

---

## Power and runtime

Ktemata's figures are calculated from component draws; NOMAD's Deck figures are measured; ACID only
publishes hours, not watt-hours.

| | Ktemata R7 | ACID Laptop V2 | NOMAD server | NOMAD Deck |
|---|---:|---:|---:|---:|
| Idle, screen off | 4.0 W | — | 7–9 W | 21 W |
| Idle, screen on | 6.2–6.5 W | — | — | 28 W (normal use) |
| Reading / browsing | 7.6–10.3 W | — | — | 28 W |
| Heavy / AI | 13.6–14.6 W | — | 80–90 W | 91 W |
| Battery | 33–39 Wh | **not published** | none | 240 Wh |
| Runtime, screen on | 3.2–3.8 h reading; 3.8–4.7 h idle | **16+ h** (claim) | — | ≈ 7 h (normal) |
| Runtime, screen off | 6.2–7.3 h | **24+ h** (claim) | — | 9 h 50 m |
| Runtime, AI | n/a (too slow to matter) | n/a | — | 2 h 15 m |
| Charge input | 12.6 V / 2 A | USB-C | mains | Mains/solar/car |

Two honest notes:

- **Ktemata's runtime is a session buffer, not a day.** Three 18650 cells are the floor of the
  case; a six-cell pack does not fit. Reading is 3–4 hours (3.2–3.8 h on the model), not 16.
- **NOMAD's server idles at 7–9 W — a little above Ktemata's 6.2–6.5 W screen-on draw — but loads 10×
  higher.** For a 24/7 headless library that is efficient; for a laptop, you must add a screen,
  keyboard, router and battery, and the power budget grows accordingly.

---

## Content and software

| | Ktemata R7 | ACID Laptop V2 | NOMAD |
|---|---|---|---|
| **Library** | Any Kiwix ZIM: Wikipedia, Wikivoyage, WikiMed, Gutenberg, OSM maps, etc. Two 512 GB drives; the full 833 GiB library does not fit, so choose the set. | Curated, fixed: 60,000 books, Wikipedia, WikiMed, Wikivoyage, iFixit, Ready.gov, TED, Khan, survival docs | Full Wikipedia, world street maps, Khan K–12, survival/medical/agriculture/cooking, optional media (Jellyfin) |
| **Updates** | Upload ZIMs through the admin; rebuild the index | **No easy path**; storage is full and the format is rendered | Checks for newer content when online; Docker services update |
| **Reader** | Kiwix on :8080, Ktemata Reader for arrow-only reading, admin on :8081 | Vendor interface | Web dashboard for any device on the LAN |
| **Multi-device** | Wi-Fi AP/captive portal; phones and laptops can use the library | Wi-Fi hotspot | Yes — the whole point; every device gets a browser |
| **AI** | Optional: Ollama + KiwixRAG, `llama3.2:3b` Q4, **a few tokens/s on the Pi**; last-resort quality | None documented | `llama3.1:8b` at 12–17 tok/s on a 780M; 40–270 tok/s with a GPU |
| **Admin / telemetry** | Storage, upload, reindex, power/UPS, case temperature, brightness, AI index | None documented | Dashboard, services, benchmarks, updates |
| **Other services** | Library, reader, admin, UPS telemetry | Library only | Jellyfin, Vaultwarden, IT tools, mesh radios, arbitrary Docker containers |

Ktemata is the most *editable* library; NOMAD is the most *capable* one; ACID is the most
*appliance-like* one. If content freshness matters, ACID is the weak choice. If local AI matters,
Ktemata is the weak choice.

---

## Openness and ownership

| | Ktemata R7 | ACID Laptop V2 | NOMAD |
|---|---|---|---|
| **Source** | Software MIT, prose/CAD CC BY-SA 4.0; STLs, BOM, scripts in the repo | Closed | Apache 2.0 |
| **Hardware** | Off-the-shelf modules + printed parts; you can substitute | Proprietary assembly | Your choice; Deck files free |
| **Repair** | Any part is replaceable at component level | Vendor parts store; 30-day returns | Replace/upgrade any component |
| **Lock-in** | None; fork it or stop | Content, format and service tied to the vendor | Low; the stack runs on standard Linux |
| **Support** | Yourself and the repo | Small-shop warranty/support | Community; no warranty |

This is the sharpest difference. Ktemata and NOMAD are things you can inspect and change. ACID is a
thing you buy and use. If the device must survive the vendor disappearing, ACID is the weakest of
the three; if it must work without you becoming a sysadmin, ACID is the strongest.

---

## Cost

| Build | Base | Extras | Realistic total |
|---|---:|---:|---:|
| **Ktemata R7** | €508–613 (BOM lines: Pi 121, display 62, UPS 22, cells 15, keyboard 40, Duo 40, drives 80–120, SD 13, RTC 5, jumpers 5, screws 5, case 100–145) | 12.6 V supply €15–25, filament ≈ €25 | **€550–660** (≈ $600–720) |
| **ACID Laptop V2** | $690–700 | Tax, shipping; no assembly | **$690–750+** |
| **NOMAD recommended** | $500–800 server | Display/keyboard/mouse $150–400; UPS/power station $209+ if portable | **$900–1,400** for a workstation |
| **NOMAD cyberdeck (typical)** | $850–1,150 complete (Gridless Geek build) | Power banks or a power station if not included | **$850–1,150** |
| **NOMAD Deck** | ≈ $2,400 as configured | Solar panel $367 bundle | **≈ $2,400–2,800** |
| **NOMAD budget** | $150–300 used mini PC | Peripherals/power | **$300–600** |

Ktemata excludes the 3D printer, tools and failed prints; NOMAD excludes your time. ACID's price
includes assembly, finish, the case and a fixed library — that is what the premium buys.

---

## DIY effort

| | Build time | Skills | Risk |
|---|---|---|---|
| **Ktemata R7** | 20–40 h printing + an afternoon assembling, flashing and installing | 3D printing, basic wiring/soldering (perfboard or PCH), Linux CLI, patience with fit | **Highest**: R7 is a design revision, not a bench-verified kit; first builds may need iteration; no certification |
| **ACID Laptop V2** | 0 | None | Lowest: a finished product with a warranty |
| **NOMAD** | 1–2 h for the software (needs internet); a weekend or more for the Deck | Linux install; printing/assembly for the Deck | Low for software, medium for the portable build |

Ktemata is not a kit in the "all parts in a bag" sense. You source the BOM, print the case, and own
the integration. That is the point if you want it; it is a barrier if you don't.

---

## Ruggedness and portability

- **ACID** is the only one with an IP67 *rating on the finished device*. If it must survive rain,
  dust and a drop, this is the safe answer.
- **Ktemata** uses an IP67 Peli case and keeps the charge/power hardware inside, so the shell need
  not be cut; the case seal can remain intact. But the assembled device is not certified, and the
  printed deck is a structural part you made. Carry-on battery is easy: ~35 Wh.
- **NOMAD** has no ruggedness claim. The Deck lives in a Pelican 1510, but it is a heavy build with
  a 240 Wh power station that **cannot fly**; the headless server is not portable at all without a
  case, screen, keyboard and battery. A cyberdeck with two 99.6 Wh packs can fly, but it is still a
  built case, not a rated laptop.

For a device that lives in a backpack and gets rained on, ACID wins. For a device that lives in a
car or a cabin and is carried occasionally, Ktemata's Peli is enough. For a server in a closet,
NOMAD is the right shape.

---

## If you are … this one is best

- **A non-technical buyer who wants a working offline library today, with long battery and water
  resistance** → **ACID Laptop V2.** It is the only turnkey, rated appliance. Accept the fixed
  content, the closed design and the lack of AI.
- **A developer, AI tinkerer or homelab owner who wants local models and a real Linux box** →
  **NOMAD recommended** (or the power tier with a GPU). Do not buy Ktemata for AI; the Pi is for
  retrieval, not inference.
- **A maker who wants to print, repair, modify and truly own the whole stack** → **Ktemata R7.**
  No vendor, no lock-in, component-level repair, and a case you can reprint.
- **Someone who needs 16+ hours away from power** → **ACID.** Ktemata's three cells are a 3–4 hour
  reading buffer; NOMAD's server has no battery at all.
- **Someone who needs the lowest average power and a solar-friendly laptop** → **Ktemata.** 4–6.5 W
  idle against 8 W headless NOMAD and 21 W for the Deck; a 48–78 W panel plus a 128–209 Wh day
  battery sustains it 24/7.
- **A classroom, community centre or family that wants one library for many phones and laptops** →
  **NOMAD.** It is a server first; every device gets a browser. Ktemata can do this on a budget, but
  it is a laptop serving a room, not a server.
- **Someone who needs maps and Wikipedia but never AI, and wants to add their own ZIMs** →
  **Ktemata** if you will build it, **NOMAD** if you want a prebuilt stack and more power.
- **Someone who needs a fixed, curated, tamper-resistant library for a family member** → **ACID.**
  No admin surface to break, no updates to manage — and no way to add content either.
- **Someone who must fly with the device** → **Ktemata** (~35 Wh), **ACID** (check its Wh first), or
  a **NOMAD cyberdeck with sub-100 Wh packs**. Not the NOMAD Deck: its 240 Wh station is above the
  carry-on limit.
- **Someone with under $300 and a spare monitor/keyboard** → **NOMAD budget tier** on a used mini
  PC. Ktemata is a ~$600 build once the case and parts are counted.
- **Someone who wants a media server, Jellyfin, documents and a dashboard** → **NOMAD.**
- **Someone who wants the smallest, lightest self-contained unit** → **Ktemata** (7" and a Peli
  1200) or **ACID** (10.1" and a full keyboard, but heavier and unpublished).

---

## Scorecard

Winners only; no invented scores.

| Criterion | Winner | Why |
|---|---|---|
| Lowest purchase price | **Ktemata** (DIY) / **NOMAD budget** | €550–660 vs $690–700 vs $300–600 |
| Compute | **NOMAD** | Ryzen 7/9 vs Pi 5 vs unpublished |
| Local AI | **NOMAD** | 8B at usable speed; GPU builds far ahead |
| Battery runtime | **ACID** | 16+ h claim vs 3–5 h Ktemata; NOMAD has no battery in the server |
| Ruggedness | **ACID** | IP67 rating on the finished device |
| Openness | **Ktemata** / **NOMAD** | Open hardware+software vs Apache 2.0 software vs closed |
| Repairability | **Ktemata** | Component-level, printed parts, no vendor |
| Least setup effort | **ACID** | Unbox and use |
| Content breadth | **NOMAD** | Wikipedia, maps, courses, media, services, AI |
| Content freshness | **NOMAD** | Online updates vs manual ZIM uploads vs none |
| Power efficiency | **Ktemata** | 4–6.5 W idle |
| Multi-device serving | **NOMAD** | Server-first, any browser |
| Portability | **Ktemata** / **ACID** | Both are laptops; the Deck is a case you carry |

---

## What each is not

- **Ktemata R7 is not a finished product and not an AI box.** It is a design revision with open
  CAD, a calculated power model and a first-build risk. The AI is a 3B model at a few tokens per
  second; the 7" screen and small keyboard are compromises.
- **ACID is not open, upgradeable or an AI machine.** It documents no local AI, the compute is
  unpublished, the content is fixed, and there is no documented way to add your own library. You
  are buying an appliance.
- **NOMAD is not a laptop out of the box.** The software needs an x86 box and an internet
  connection to install; a cyberdeck build ($850–1,150) or the Deck (~$2,400) adds the screen,
  keyboard, case and battery. The Deck is heavy and its battery cannot fly. It is the most capable
  system here, not the most self-contained.

## What would change the verdict

- A measured Ktemata discharge run and a measured Touch Display 2 draw. The runtime table is a
  model; the panel figure is borrowed from the Waveshare panel. If the real draw is higher, the
  battery advantage shrinks further.
- A Ktemata AI benchmark on the Pi 5. "A few tokens per second" is honest but not a substitute for
  a stopwatch.
- An ACID teardown and a published update path. If ACID can be re-flashed and updated, its weakest
  point improves; if its compute is old, its price looks worse.
- A NOMAD Deck weight and a real travel story. The 240 Wh station is the blocker, not the software.

---

## Sources

- Ktemata: [`BOM.md`](BOM.md), [`POWER.md`](POWER.md), [`R7.md`](R7.md), repository `README.md`.
- ACID Laptop V2: <https://avantgardelabs.co/products/acidlaptopv2> and the Etsy listing FAQ
  (content format, storage, shipping) — accessed 2026-12-17.
- Project NOMAD: <https://www.projectnomad.us/hardware>, <https://www.projectnomad.us/deck>,
  <https://www.projectnomad.us/builds>, <https://www.projectnomad.us/offline-computer> — accessed
  2026-12-17.
- Independent comparison: **Gridless Geek, "ACID Laptop V2 vs. DIY Project NOMAD Cyberdeck: Which
  Off-Grid Computer Wins?"**, 24 November 2026,
  <https://www.youtube.com/watch?v=YNRyJNcomLs>. Used for the $850–1,150 cyberdeck BOM and its
  carry-on power approach; its performance verdict is not repeated here because the measurements
  are not published as text.
- NOMAD Deck background and measured runtimes: <https://the-diy-life.com/i-built-a-portable-offline-internet-with-maps-wikipedia-and-local-ai/>
  and the Project NOMAD Deck page.
