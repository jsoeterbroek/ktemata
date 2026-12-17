// Ktemata R7 - deck (default): Raspberry Pi Touch Display 2, 7"
//
// The deck is the cassette's whole top face: the keyboard lives in the host lid, so this part
// carries the display, the 12.6 V DC5521 charge jack, the latching switch and a guarded 40 mm fan
// opening, and it closes the tray opening. The Waveshare UPS Module 3S hangs upside down from its
// underside, left of the fan, on M3 bosses.
//
// The panel is the Touch Display 2, 7": 189.32 x 120.24, four outer M2.5 bosses on a 70.71 x 140
// pattern (25 mm in from the edges; the corner tabs around them span 99.71 x 168.55), 14.92 mm from
// the glass to their end faces. "Portrait" is Pi's name for the panel's
// native 720 x 1280 format, not a mounting direction: the long axis runs along the deck's x, as the
// Waveshare's did, because 189.32 mm cannot fit the deck's 172.5 mm y. The panel's connector edge
// sits at the deck's right end, so both ribbon tails drop through the seat opening into the tray.
//
// The deck body is R7V_BASE + 14.92 = 17.92 mm, so the glass stays flush with the visible top:
// 68.92 mm above the host floor (R7_PAD 8 + deck underside 43 + 17.92), 5.48 mm under the Peli
// 1200 base's 74.4 mm rim and 20.7 mm under the closed keyboard lid. The seat ring is 7 mm except
// on the left, where 23 mm keeps floor
// above the UPS Module 3S's third boss (deck-local x 35, y 91.5). Each boss seat sits 25 mm in from
// the panel edge, so a 4 mm arm carries it to the nearer side edge.
//
// All geometry and the guard asserts live in r7_deck_td2.scad, shared with the 5" variant
// (r7_deck_td2_5in.scad). The Waveshare deck is kept as r7_deck_waveshare_7in.scad.
//
// PRINT THE TWO HALVES, not the one-piece model: the lower half is pre-flipped for the bed (cut
// face down, six pads and three UPS bosses up) and the upper prints on its cut face. Glue the cut
// faces with the pocket interior kept clean. The one-piece STL is kept for the assembly.
//
// Export: python3 cad/tools/export.py r7_deck
include <r7_deck_td2.scad>

// spec = [width, height, boss depth, boss inset x, boss inset y, seat [left, top, right, bottom]]
// Boss centres 140 apart along x and 70.71 along y: (189.32 - 140)/2 = 24.66,
// (120.24 - 70.71)/2 = 24.765. The 10.265 edge dimension locates the tab outer edge, not the hole.
R7V_SPEC_TD2_7IN = [189.32, 120.24, 14.92, 24.66, 24.765, [23, 7, 7, 7]];
// This is the deck common.scad's R7_BASE_GLASS_Z describes; the 5" and Waveshare decks are thinner
// and sit lower, so the check stays with the default spec instead of the shared module.
assert(R7V_BODY_Z + R7V_BASE + R7V_SPEC_TD2_7IN[2] == R7_BASE_GLASS_Z,
       str("the default deck's glass plane (", R7V_BODY_Z + R7V_BASE + R7V_SPEC_TD2_7IN[2],
           ") and common.scad's R7_BASE_GLASS_Z (", R7_BASE_GLASS_Z,
           ") have drifted apart: update R7_TRAY_H/R7_DECK_Z"));

module r7_deck() r7_deck_td2(R7V_SPEC_TD2_7IN);

// Printable halves of the one-piece deck (see r7_deck_td2.scad): the lower half is pre-flipped for
// the bed, the upper prints as modelled. Glue at the pocket floor.
module r7_deck_lower() r7_deck_td2_lower(R7V_SPEC_TD2_7IN);
module r7_deck_upper() r7_deck_td2_upper(R7V_SPEC_TD2_7IN);
