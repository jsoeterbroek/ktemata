# Ktemata — overview video (~10 min)

A practical, number-led overview, modelled on the format of *An Offline Internet in a Box*
(AcreSystems, Project NOMAD): a calm household-library framing, one chapter per question a viewer
asks (what is it, what does it cost, how much fits, how long does it run, how do I share it), every
figure on screen, sources in the description. Where that video stops at "for a Pi, look elsewhere",
this one is the Pi route, with the hardware in full.

Tone, as the long-form ([`../VOICE_OVER.md`](../VOICE_OVER.md)): **no music**, room tone and
handling sounds only; calm, practical, not apocalyptic, not an advert. Facts follow
[`docs/POWER.md`](../../../POWER.md), [`docs/COMPARISONS.md`](../../../COMPARISONS.md),
[`docs/R7.md`](../../../R7.md), [`docs/BOM.md`](../../../BOM.md), [`docs/SOLAR.md`](../../../SOLAR.md)
and [`docs/POST_INSTALL.md`](../../../POST_INSTALL.md).

**Working title:** *Ktemata — an offline library in a Peli case*
**Planned length:** 9:40 (+2 s tail); with the synthetic narration it runs 10:15.

```bash
python3 docs/media/youtube/overview/plates.py                    # chapter cards + number plates
python3 docs/media/youtube/overview/voice_over.py                # narration -> voice_over/<id>.m4a
python3 docs/media/youtube/overview/build_overview.py            # -> ktemata_overview.mp4
python3 docs/media/youtube/overview/build_overview.py --dry-run  # print the timeline only
python3 docs/media/youtube/overview/build_overview.py --reel     # re-render the R7 CAD reel
```

The build regenerates the plates when any is missing. Every section has an id; drop files in to
replace the placeholders, nothing else changes:

- `voice_over/<id>.m4a` — the narration for that section. The section grows to fit the clip.
  [`voice_over.py`](voice_over.py) synthesises them from the quotes below (edge-tts,
  `en-US-AvaNeural`, the timeline video's voice); a recorded clip with the same name replaces it.
- `screens/ktemata_reader.mov`, `screens/ktemata_admin.mov` — screen captures, cut into
  `library`, `shelf`, `share` and `install` as excerpts (timings in `build_overview.py`). Every
  screen grab is cropped below the browser bar, which shows private tabs.
- `footage/<id>.mp4` — filmed footage. It replaces the section's shots (the chapter card stays).

Without either, the build is a silent animatic on the planned timings: usable to check pacing.

**Plates** (`plates/`, written by [`plates.py`](plates.py)): `card_<id>.png` opens every chapter
but the cold open (2.5 s); `bom`, `zim`, `ai`, `runtime`, `nomad`, `solar` and `recap` carry the
numbers. Change a figure in its source document first, then in `plates.py`.

---

## Script and shot list

### `open` — 0:00 · 35 s

**FILM:** a kitchen shelf: torch, first-aid kit, a row of books — and the closed Peli 1200. Hands
open both latches (keep the click), lift the lid; the display wakes to the Ktemata splash.
*Placeholders:* `ktemata_proto_r6.png`, `site_r5_showcase_realistic.png`.

> Most homes keep a few things on hand without thinking about it. A torch in the drawer, a
> first-aid kit, a shelf of books. Here is one more: a small computer in a waterproof case that
> holds Wikipedia, maps and thousands of books — and keeps reading when the power and the internet
> are gone.
>
> In this video: what is inside it, what it costs, how much library fits, how long it runs on its
> battery, how to charge it from the sun, and how to share it with every phone in the room.

### `what` — 0:35 · 40 s

**CARD** `01 What Ktemata is`. **PLATE:** `Q.png`. **FILM:** the open case on the table, wide.
*Placeholder:* `site_r5_showcase_rendered.png`.

> It is called Ktemata — Greek for "possessions". It is an open hardware project: a Raspberry Pi 5
> in a Peli 1200 case, with printed parts, open CAD and install scripts. The software is MIT; the
> CAD and documentation are CC BY-SA.
>
> If you know Project NOMAD, this is the same idea from the other end. NOMAD is free software for an
> x86 mini PC, and it is very good at AI and at serving a whole household. It does not run on a
> Raspberry Pi. Ktemata is the Pi route: smaller, slower, on a fraction of the power — and it
> brings its own screen, keyboard and battery.

### `parts` — 1:15 · 70 s

**CARD** `02 The hardware, part by part`. **PLATE:** `bom.png`. **CAD:** the R7 reel
(`r7_reel.scad`). **FILM:** the parts laid out on the bench, one at a time, each named as it is
picked up — Pi 5, Touch Display 2, K06, NVMe Base Duo with both drives, UPS Module 3S with its
three cells, the empty Peli. *Placeholders:* reel, `ups.jpg`, `step3.jpg`.

> Here is the parts list. The computer is a Raspberry Pi 5 with 4 GB, about 121 euros. The display
> is the official Touch Display 2, seven inches, 720 by 1280, 62 euros. The keyboard is a Rii K06
> with a touchpad, 40 euros. It lives in the lid, and it is wireless, so no cable crosses the hinge.
>
> Storage is a Pimoroni NVMe Base Duo: two M.2 slots under the Pi, with two 512 GB drives. The
> library lives on NVMe, not on a memory card — it is faster, and it lasts longer when it is read
> all day.
>
> Power is a Waveshare UPS Module 3S with three 18650 cells: five volts out to the Pi, and one
> 12.6-volt charge input. The case is a Peli 1200, an IP67-rated case.
>
> All in, about 550 to 660 euros in parts, plus filament and a 3D printer. Prices are indicative,
> December 2026.

### `case` — 2:25 · 45 s

**CARD** `03 The printed cassette`. **CAD:** reel (deck and display lift out and settle).
**FILM:** six screws out, the deck lifted on one side, UPS underneath, Pi and drives on the
display's back. *Placeholders:* reel, `site_r5_exploded.png`, `fan_temp_pcb.png`.

> The electronics sit in a printed cassette that drops into the case. A tray, 55 millimetres tall,
> stands on an 8-millimetre pad. The deck on top carries the display in a pocket, flush with its
> face, just under the case rim — so the lid still closes, with about 20 millimetres left for the
> keyboard.
>
> The UPS hangs under the deck; the Pi and the drives are bolted to the back of the display. Six
> screws, and the whole top lifts out. Every part is parametric OpenSCAD and the STLs are
> published. Expect twenty to forty hours of printing.

### `library` — 3:10 · 50 s

**CARD** `04 Offline Wikipedia with Kiwix`. **PLATE:** `zim.png`. **SCREEN CAPTURE** on the device:
the Kiwix library index → search a word → a Wikipedia article, follow two links.
*Placeholder:* `kiwix-index.png`.

> The heart of it is Kiwix. Kiwix reads ZIM files — compressed, searchable snapshots of whole
> websites. English Wikipedia comes in three sizes: 119 GB with pictures, 49 without, and 13 GB for
> a mini version with the opening summary of each article. That is the August 2026 build.
>
> One 512 GB drive holds the system, Wikipedia, the maps and the small references. The whole
> Ktemata library — about 890 GB — does not fit on one; Gutenberg and Khan Academy need the second
> slot. Search works the way you would expect: type a word, follow the links, and it reads like the
> live site, frozen on the day it was built.

### `shelf` — 4:00 · 35 s

**CARD** `05 Maps, books and references`. **SCREEN CAPTURE:** the OpenStreetMap ZIM, zoom on a
region → a Gutenberg book, page forward → WikiMed. *Placeholders:* `kiwix-index.png`, `start.jpg`.

> There are ZIM files for much more than Wikipedia. OpenStreetMap maps. Project Gutenberg's free
> books. WikiMed for medicine, Wikivoyage for travel, Wiktionary, repair guides and manuals.
>
> A sensible first shelf: Wikipedia without pictures, a medical reference, your own region's maps
> and Gutenberg. You choose what to carry, and you can swap a ZIM later without rebuilding anything.

### `ai` — 4:35 · 45 s

**CARD** `06 Optional local AI`. **PLATE:** `ai.png`. **SCREEN CAPTURE:** the AI librarian
answering with citations, then the cited article opened. *Placeholders:*
`screens/ktemata_admin_ai_*.png`.

> There is an optional local AI. Ollama runs a small model on the Pi itself — no account, and
> nothing leaves the case. The rule of thumb: a model needs about its download size in memory.
> Qwen 2.5, with 3 billion parameters, is 1.9 GB, and that is what fits next to the system and Kiwix
> in the Pi's 4 GB. Gemma 3 at 12 billion is 8 GB; it does not.
>
> On a Pi that means a few tokens a second — slower than reading. So Ktemata uses it as a
> librarian: it finds the passage and shows the source. A local model can be confidently wrong;
> check its answer against the library, especially anything medical. Skip the AI, and the books are
> still there.

### `power` — 5:20 · 75 s

**CARD** `07 Power, battery and runtime`. **PLATES:** `runtime.png`, then `nomad.png`. **FILM
(optional):** the admin Power box reading *On battery*. *Placeholder:* `site_profile.png`.

> Power is where the choice really shows. With the screen off and the Pi up, Ktemata draws about
> 4 watts. Screen on and idle, 6.2. Reading in Kiwix, 7.6. Browsing with maps, about 10; flat out,
> 13.6.
>
> The battery is three 18650 cells: 33 to 39 watt-hours. That is three to four hours of reading,
> or six to seven with the screen off. It is a session, not a day. These figures are calculated from
> component draws, not yet a measured discharge, so treat them as a model.
>
> For comparison: NOMAD's recommended mini PC idles at 7 to 9 watts — about what Ktemata draws with
> its screen on — but pulls 80 to 90 under load. The NOMAD Deck, its portable build, uses about
> 28 watts in normal use and carries a 240 watt-hour power station. Same library, a very different
> appetite: a smaller battery, a smaller panel, a smaller charger.

### `solar` — 6:35 · 45 s

**CARD** `08 Charging: mains, solar, crank`. **PLATE:** `solar.png`. **FILM:** the 12.6 V lead into
the deck jack; the folding panel in the grass with the controller in a pouch on its lead.
*Placeholder:* `site_energy.png`.

> Charging is one input: 12.6 volts, 2 amps, through a jack on the deck — mains through its
> adapter, a solar controller, or a hand crank, and you can read while it charges. One source at a
> time.
>
> A bare solar panel must not go straight in: a 100-watt panel opens at 25 volts. Put a 3S lithium
> MPPT controller between them. The recommended kit is a 30-watt folding panel and a Genasun
> controller: 640 grams, about 180 euros.
>
> Running all day with four hours of reading, Ktemata needs about 125 watt-hours — a 55-watt panel
> at three and a half sun hours. A NOMAD mini PC needs 84; a build with a graphics card, 369.

### `share` — 7:20 · 40 s

**CARD** `09 Sharing it over its own Wi-Fi`. **FILM:** a phone joins the `Ktemata` network; the
captive-portal sheet opens the library; a second phone, a laptop. *Placeholders:*
`kiwix-index.png`, `site_readers.png`.

> Switch on the hotspot and Ktemata makes its own Wi-Fi network. Any phone, tablet or laptop that
> joins it lands on the library: the captive portal opens Kiwix by itself. No app to install, and no
> uplink — the library never phones home. Give the network a passphrase if you want one. The
> hotspot costs about half a watt.
>
> The person with the flat phone and no signal can still look things up.

### `install` — 8:00 · 45 s

**CARD** `10 Install and keep it current`. **SCREEN CAPTURE:** the two installers scrolling, then
the admin page — storage, a ZIM upload, the index rebuilding, the Power box.
*Placeholders:* `admin_1.png` – `admin_3.png`.

> Installing is two scripts on Raspberry Pi OS. The first prepares the device: display, power and
> network. The second, from the ktemata-kiwix project, installs the library server, the admin page
> and, if you ask for it, the AI. It needs the internet while you install and download content, so
> build it on a normal week.
>
> After that, everything is managed from one admin page in the browser: storage, uploading a new
> ZIM, rebuilding the index, and the battery. Refresh the content once a season, and keep the
> previous copy until the new one checks out.

### `honest` — 8:45 · 25 s

**CARD** `11 What it is not`. **FILM:** the bench, a half-assembled cassette.
*Placeholder:* `site_r5_showcase_realistic.png`.

> Two honest notes. R7 is a design revision: the parts are modelled and exported, but the assembly
> is not yet bench-verified — the last verified build is R5. And it is a build, not a product: you
> source the parts, print the case and own the integration. The Peli case is IP67; the finished
> build is not rated.

### `recap` — 9:10 · 30 s

**CARD** `12 Recap`. **PLATE:** `recap.png`. **FILM:** lid closes, latches snap, the case goes back
on the shelf next to the torch.

> To recap. A Raspberry Pi 5 in a Peli case, about 550 to 660 euros in parts, all of it open.
> Wikipedia from 13 to 119 GB, and two drives for the whole library. Under 8 watts to read, three
> to four hours on its cells. One 12.6-volt input for mains or sun, and its own Wi-Fi for every
> phone in the room.
>
> Ktemata is Greek for "possessions". A library you keep, like the torch in the drawer. The build
> guide is at ktemata.org.

---

## Filming notes

- 1080p30 minimum, 4K if the camera allows; the build scales everything to 1920 × 1080.
- Screen captures: record the Pi directly (`wf-recorder` / `grim` on Wayland) rather than
  filming the panel; film the panel only for the hotspot shot.
- Record room tone for 30 s in each location. Latch, lid and key sounds close-mic'd.
- Voice-over: one file per section id, 48 kHz, leave ~0.3 s of silence at each end. At ~150 words a
  minute the narration fits the planned lengths; the build grows a section that runs over.

---

## YouTube metadata

**Title:** Ktemata: an offline library in a Peli case (Raspberry Pi 5, Wikipedia, maps, solar)

**Description:**

```
A small computer in a waterproof case can hold Wikipedia, offline maps and thousands of books, and keep reading when the power and the internet are gone. Ktemata is the Raspberry Pi route: a Pi 5 in a Peli 1200 with a 7" touch display, a keyboard in the lid, two NVMe drives and a three-cell battery. This video walks through the parts and what they cost, how much library fits, which AI fits in 4 GB, how long it runs, how to charge it from the sun, and how to share it with every phone in the room.

Open hardware and software: parametric OpenSCAD case, print files, install scripts and documentation. Not sponsored, and no affiliate links.

Chapters
0:00 A library that works with the network off
0:35 What Ktemata is
1:20 The hardware, part by part
2:33 The printed cassette
3:18 Offline Wikipedia with Kiwix (ZIM sizes)
4:09 Maps, books and references
4:44 Optional local AI: what fits in 4 GB
5:35 Power, battery and runtime
6:50 Charging: mains, solar, crank
7:44 Sharing it over its own Wi-Fi
8:24 Install and keep it current
9:09 What it is not
9:35 Recap

Key numbers
- Parts: Raspberry Pi 5 4 GB €121, Touch Display 2 7" €62, Rii K06 €40, NVMe Base Duo €40, 2 × 512 GB NVMe €80–120, UPS Module 3S + 3 × 18650 €37, Peli 1200 €100–145. About €550–660 in parts (December 2026, indicative), excluding the printer.
- English Wikipedia ZIM files (Kiwix): with pictures 119 GB (Aug 2026 build), no pictures 49 GB, mini 13 GB. The full Ktemata library is 833 GiB (about 890 GB): one 512 GB drive holds Wikipedia, maps and small references; the second holds the rest.
- Local AI rule of thumb: a model needs about its download size in memory. Qwen 2.5 3B (1.9 GB) fits the Pi's 4 GB; Gemma 3 12B (8.2 GB) does not. A few tokens per second on the Pi.
- Power (calculated at the 5 V rail): screen off 4.0 W, idle with screen 6.2 W, reading 7.6 W, browsing with maps 9.8 W, heavy 13.6 W.
- Battery: 3 × 18650 in 3S, 33.3–38.9 Wh. Reading 3.3–3.8 h; screen off 6.2–7.3 h. Calculated, not yet a measured discharge.
- Project NOMAD for comparison: recommended mini PC 7–9 W idle, 80–90 W loaded; NOMAD Deck about 28 W in normal use with a 240 Wh power station.
- Charging: one 12.6 V / 2 A input. Never connect a bare panel: use a 3S Li-ion MPPT controller. Recommended kit: 30 W folding panel + Genasun GV-5-Li-12.5V, 0.64 kg, about €178.
- 24/7 with 4 h of reading: about 125 Wh/day, a 55 W panel at 3.5 peak sun hours (NOMAD mini PC 84 W; with an RTX 3060, 369 W).
- Hotspot: its own Wi-Fi network with a captive portal that opens the library; no uplink. About +0.4 W.
- Status: R7 is a design revision, not yet bench-verified as an assembly. The Peli case is IP67; the finished build is not rated.
- A local AI model can be confidently wrong. Check answers against the library, especially anything medical.

Sources (checked December 2026)
Ktemata build guide: https://ktemata.org
Ktemata source, CAD and STLs: https://github.com/jsoeterbroek/ktemata
Library, admin and AI stack: https://github.com/jsoeterbroek/ktemata-kiwix
Power budget: https://github.com/jsoeterbroek/ktemata/blob/main/docs/POWER.md
Comparison with Project NOMAD and ACID: https://github.com/jsoeterbroek/ktemata/blob/main/docs/COMPARISONS.md
Solar charging: https://github.com/jsoeterbroek/ktemata/blob/main/docs/SOLAR.md
Project NOMAD: https://github.com/Crosstalk-Solutions/project-nomad
Kiwix Wikipedia ZIM downloads: https://download.kiwix.org/zim/wikipedia/
Ollama Qwen 2.5: https://ollama.com/library/qwen2.5
Ollama Gemma 3: https://ollama.com/library/gemma3
Raspberry Pi 5 power: https://raspberry.tips/en/raspberrypi-tutorials/raspberry-pi-power-consumption-update-2026-all-models-compared
Genasun GV-5-Li-12.5V: https://genasun.eu/products/genasun-gv-5-lithium-12-5-volt-mppt

Sizes and prices change. Check the download pages before you buy a drive.

#OfflineLibrary #RaspberryPi5 #Kiwix
```

Chapter times are from the build with the synthetic narration (10:15). Re-check them against
the build's printed timeline whenever a clip changes: sections grow to fit their narration.

**Tags:** offline library, raspberry pi 5, kiwix, offline wikipedia, peli case, cyberdeck,
preparedness, project nomad, openscad, 3d printing, solar charging, 18650, off grid computer,
project gutenberg, openstreetmap offline, local ai, open hardware

**Thumbnail:** the open case on a kitchen shelf beside a torch, display lit with a Wikipedia
article; large text "OFFLINE LIBRARY · 7.6 W" in the plates' amber on the dark grey.
