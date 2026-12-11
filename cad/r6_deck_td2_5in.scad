// Ktemata R6 - deck for the Raspberry Pi Touch Display 2, 5" (91.46 x 143.4, bosses 72.96 x 122.74)
//
// See r6_deck_td2.scad for the shared layout and the orientation/height notes. This file is the
// panel spec only: outline, boss depth and the seat-ring insets.
//
// Seat: 7 mm all round. The 5" panel leaves 42 mm of deck either side and 77 mm at the hinge end,
// so the UPS Module 3S's bosses all fall outside the pocket and the ring needs no widening.
//
// Export: python3 cad/tools/export.py r6_deck_td2_5in
include <r6_deck_td2.scad>

R6V_SPEC_TD2_5IN = [143.4, 91.46, 15.9, 10.33, 9.25, [7, 7, 7, 7]];

module r6_deck_td2_5in() r6_deck_td2(R6V_SPEC_TD2_5IN);
