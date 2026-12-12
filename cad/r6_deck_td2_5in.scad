// Ktemata R6 - deck for the Raspberry Pi Touch Display 2, 5" (91.46 x 143.4, boss holes 51 x 103.7)
//
// See r6_deck_td2.scad for the shared layout and the orientation/height notes. This file is the
// panel spec only: outline, boss depth and the seat-ring insets.
//
// Seat: 7 mm all round. The 5" panel leaves 42 mm of deck either side and 77 mm at the hinge end,
// so the UPS Module 3S's bosses all fall outside the pocket and the ring needs no widening. Each
// boss seat at its 20 mm inset gets one 4 mm arm to the nearer side edge (see r6_deck_td2.scad).
//
// Export: python3 cad/tools/export.py r6_deck_td2_5in
include <r6_deck_td2.scad>

// Boss centres 103.7 apart along x and 51 along y: (143.4 - 103.7)/2 = 19.85,
// (91.46 - 51)/2 = 20.23. The 10.33 / 9.25 edge dimensions locate the tab outer edges.
R6V_SPEC_TD2_5IN = [143.4, 91.46, 15.9, 19.85, 20.23, [7, 7, 7, 7]];

module r6_deck_td2_5in() r6_deck_td2(R6V_SPEC_TD2_5IN);

// Printable halves, same split and glue joint as the 7" deck (see r6_deck_td2.scad).
module r6_deck_td2_5in_lower() r6_deck_td2_lower(R6V_SPEC_TD2_5IN);
module r6_deck_td2_5in_upper() r6_deck_td2_upper(R6V_SPEC_TD2_5IN);
