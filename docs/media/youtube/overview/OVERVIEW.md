# Ktemata — overview video (3–5 min)

The short companion to the 12-minute long-form ([`../VOICE_OVER.md`](../VOICE_OVER.md)). Same
tone rules: **no music**, room tone and handling sounds only; calm, practical, not apocalyptic,
not an advert. The narration is condensed from the long-form; facts follow
[`docs/POWER.md`](../../../POWER.md) and [`docs/R7.md`](../../../R7.md).

**Working title:** *Ktemata — an offline library in a Peli case*
**Planned length:** 4:55 (+2 s tail)

Build the cut with:

```bash
python3 docs/media/youtube/overview/build_overview.py            # -> ktemata_overview.mp4
python3 docs/media/youtube/overview/build_overview.py --dry-run  # print the timeline only
python3 docs/media/youtube/overview/build_overview.py --reel     # re-render the R7 CAD reel
```

Every section has an id. Drop files in to replace the placeholders; nothing else changes:

- `voice_over/<id>.m4a` — the narration for that section. The section grows to fit the clip.
- `footage/<id>.mp4` — filmed footage. It replaces the section's stills (trimmed or looped to fit).

Without either, the build is a silent animatic on the planned timings: usable to check pacing.

---

## Script and shot list

### `open` — 0:00 · 20 s

**FILM:** Closed Peli 1200 on a wooden table, hard side light. Hands open both latches (keep
the click), lift the lid. Display wakes to the Ktemata splash. Tight on the latch, then wide.
*Placeholder:* `ktemata_proto_r6.png`.

> What if the internet went down, and stayed down? Not for an hour — long enough that the
> cloud, the maps and the search results are simply not there.
>
> This is Ktemata. A small, rugged, offline library.

### `timeline` — 0:20 · 60 s

**PLATES:** `A.png` → `P.png`, 3.75 s each, slow push. The card text is legible at that pace;
do not narrate the cards word for word.

> Knowledge has never survived by itself. It survives because someone copies it, carries it,
> and teaches it again.
>
> Clay tablets outlived the scribes who pressed them. Alexandria tried to hold the world in one
> place — and when it declined, the texts survived only where someone had made a copy.
> Monks copied by hand. Print made copies cheap. Science built a record that strangers could
> check and rebuild.
>
> Each step made knowledge easier to copy — and more dependent on a system. Today that system
> is a data centre somewhere else, a subscription, a router and a power grid.

### `ktemata` — 1:20 · 10 s

**PLATE:** `Q.png`, held.

> A library that only exists online is a library with a single point of failure. Ktemata
> moves a useful slice of it back into your hands.

### `hardware` — 1:30 · 40 s

**CAD:** the R7 reel (`r7_reel.scad`): the case turns, the keyboard lid opens, the deck and the
display lift out of the cassette and settle back. Then **FILM:** the parts laid out on the
bench — Pi 5 with NVMe Base Duo, Touch Display 2, K06, UPS Module 3S with its three 18650s.
*Placeholders:* reel, `ups.jpg`, `step3.jpg`.

> It is a Raspberry Pi 5 in a Peli 1200 case. A 7-inch touch display, a compact keyboard in
> the lid, an NVMe drive for the library, and a UPS module with three 18650 cells — so it
> keeps running when the plug is pulled.
>
> The case is IP67. It closes on its seal, and it can be carried. The electronics sit in a
> printed cassette; every part is parametric OpenSCAD, and the print files are published.

### `kiss` — 2:10 · 20 s

**FILM:** Top-down, slow: the open cassette, the deck lifted on one side, the single power
path visible. *Placeholder:* `fan_temp_pcb.png`, `site_r5_showcase_realistic.png`.

> It is deliberately simple. One computer, one display, one drive, one battery system. No
> extra microcontroller, no second screen, no extra radio. Every added part is another thing
> to fail when nothing else works.

### `nomad` — 2:30 · 20 s

**GRAPHIC:** `nomad_plate.png`, written by `nomad_plate.py` from the figures in
[`docs/COMPARISONS.md`](../../../COMPARISONS.md).

> If you know Project NOMAD, this is the same idea on smaller hardware. NOMAD runs on an x86
> mini-PC built for AI and server work: 80 to 90 watts under load, and its portable Deck uses
> about 28 watts in normal use. For reading a library, that is more machine than the job needs.
> A Pi 5 reads on under eight watts, and about fourteen when it works hard. Smaller battery,
> smaller solar panel, smaller charger.

### `library` — 2:50 · 40 s

**SCREEN CAPTURE** on the device: the Kiwix library index → a Wikipedia article, follow two
links → OpenStreetMap ZIM, zoom on a region → a Gutenberg book, page forward. Then **FILM:**
a phone joining the Ktemata hotspot and opening the same library.
*Placeholder:* `kiwix-index.png`.

> The library is Kiwix. Wikipedia, maps, Gutenberg books, manuals — whatever archives you
> choose to carry. Search, read, follow links. It behaves like a local website, because it is
> one.
>
> Switch on the hotspot and any phone in the room can read it too. There is no uplink: the
> library never phones home. The person with the flat phone can still read.

### `admin` — 3:30 · 25 s

**SCREEN CAPTURE:** the admin page — storage and archive count, the power box, uploading a
ZIM, the library index rebuilding. *Placeholders:* `admin_1.png` – `admin_3.png`.

> Everything is managed from one plain admin page: storage, the library index, and power. A
> new archive is uploaded, checked, and published. No terminal needed. An install script sets
> all of it up.

### `power` — 3:55 · 20 s

**GRAPHIC:** `site_runtime.png`, `site_profile.png`. **FILM (optional):** the 12.6 V lead
going in, a small solar panel in the grass.

> It runs on about six watts with the screen on. That is three to four hours of reading from
> the battery, longer with the screen off. It charges from one 12.6-volt input — mains, a
> solar regulator, or a hand crank — and you can read while it charges.

### `ai` — 4:15 · 15 s

**SCREEN CAPTURE:** the optional AI librarian answering with citations.
*Placeholders:* `screens/ktemata_admin_ai_*.png`.

> There is an optional local AI. It is slow, and it can be wrong; it is a librarian — find the
> passage, show the source — not an oracle. Skip it, and the books are still there.

### `close` — 4:30 · 25 s

**FILM:** Lid closes, latches snap, case carried out of frame. End on `Q.png` (site address).

> Ktemata is Greek for “possessions”. Thucydides wrote his history as *a possession for all
> time*. That is the idea: a repairable, low-power box that keeps a library in the room when
> the network is not.
>
> The build guide is at ktemata.org; the models and scripts are on GitHub. Start with one
> archive. Read something with the network off.

---

## Filming notes

- 1080p30 minimum, 4K if the camera allows; the build scales everything to 1920 × 1080.
- Screen captures: record the Pi directly (`wf-recorder` / `grim` on Wayland) rather than
  filming the panel; film the panel only for the hotspot shot.
- Record room tone for 30 s in each location. Latch, lid and key sounds close-mic'd.
- Voice-over: one file per section id, 48 kHz, leave ~0.3 s of silence at each end.

---

## YouTube metadata

**Title:** Ktemata: an offline library in a Peli case (Raspberry Pi 5, Wikipedia, maps, books)

**Description:**

```
What if the internet went down — and stayed down?

Ktemata is a small, rugged, offline library: a Raspberry Pi 5 in an IP67 Peli 1200 case, with a
7" touch display, a keyboard in the lid, an NVMe drive and a three-cell UPS. Wikipedia, maps and
Project Gutenberg run locally through Kiwix — no account, no cloud, no connection. A local
hotspot lets any phone in the room read the same library.

Open hardware and software: parametric OpenSCAD case, print files, install scripts and
documentation (CC BY-SA 4.0).

Build guide: https://ktemata.org
Source, CAD and STLs: https://github.com/jsoeterbroek/ktemata
Library stack: https://github.com/jsoeterbroek/ktemata-kiwix

Chapters
0:00 What if the network stays down?
0:20 How knowledge survives: copies
1:20 Ktemata
1:30 Hardware
2:10 Deliberately simple
2:30 Like Project NOMAD, at a fraction of the power
2:50 The library: Wikipedia, maps, books
3:30 The admin page
3:55 Power and charging
4:15 Optional local AI
4:30 A possession for all time
```

Re-check the chapter times against the build's printed timeline once the voice-over is in:
sections grow to fit their narration.

**Tags:** offline library, raspberry pi 5, kiwix, offline wikipedia, peli case, cyberdeck,
preparedness, project nomad, openscad, 3d printing, digital preservation, off grid computer, project gutenberg,
openstreetmap offline, ups 18650, open hardware

**Thumbnail:** the open case on the table, display lit with a Wikipedia article, keyboard lid
up; large text “NO INTERNET. STILL READING.” in the plates' amber on the dark grey.
