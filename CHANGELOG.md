# Changelog

Notable changes to the Ktemata case, CAD and device image. Dates are ISO 8601.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased] — 2026-12-12

### Fixed

- **R6 7" deck display screws.** The four M2.5 seats used the Touch Display 2's corner-tab
  outer span (99.71 × 168.55) as the insert pattern. The inserts are on a **70.71 × 140**
  pattern, 25 mm in from the panel edges; the seats moved and each is carried to the 7 mm floor
  ring by one 4 mm arm.
- **R6 5" deck display screws.** Same mistake: the inserts are on a **51 × 103.7** pattern
  (20.23 / 19.85 mm in from the edges), not 72.96 × 122.74.
- **R5 lid display screws.** `R5_DISP_HOLES` corrected to the same 51 × 103.7 pattern, and the
  R5 lid cover, plate and fit template re-exported.

### Added

- **Flat-printing deck halves.** Both TD2 decks export as a lower and an upper half cut at the
  pocket floor: the lower half is pre-flipped (cut face on the bed, support pads and UPS bosses
  upward), the upper prints on its cut face. The one-piece deck needed support under the whole
  227.9 × 172.5 underside. Glue the cut faces; the six M3 and four M2.5 holes align them.
  New parts: `ktemata_r6_deck_lower`, `ktemata_r6_deck_upper`,
  `ktemata_r6_deck_td2_5in_lower`, `ktemata_r6_deck_td2_5in_upper`.

### Changed

- Reader search now also matches the ZIM name and filename stem (for example
  `khanacademy_en_all_2023-03.zim`), not just the book title, summary, language, category and tags.
- Deck and R5 lid documentation (R6.md, R5.md, BOM.md) now lists the true panel insert patterns
  and the split print workflow.
