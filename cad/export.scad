// Print-oriented export wrapper (placed on the bed by tools/export.py)
//   openscad -D 'PART="r5_deck"' -o deck.stl export.scad
//
// R5: tray, deck, lid plate, lid cover and alternatives. R7: keyboard lid, tray and full-face
// deck, named individually.
// R5 parts print as modelled except the deck, which flips; the R7 lid flips for the same reason.
ASSEMBLY = true;
include <common.scad>
use <r5_tray.scad>
use <r5_deck.scad>
use <r5_lid_plate.scad>
use <r5_lid_cover.scad>
use <r5_lid_cover_waveshare_7in.scad>
use <r7_lid_plate.scad>
use <r7_tray.scad>
use <r7_deck.scad>
use <r7_deck_td2_5in.scad>
use <r7_deck_waveshare_7in.scad>
PART = "r5_deck";
if (PART=="r5_tray")          r5_tray();                                 // floor down
// The deck is flipped so its TOP face is on the bed (rotate about x), as r5_deck.scad's header
// requires: every keyboard well wall and the OLED pocket then grow straight up, while the
// modelled orientation would hang the 151 x 59 recess and bridge the pcb pocket.
if (PART=="r5_deck")          rotate([180,0,0]) r5_deck();
if (PART=="r5_lid_plate")     r5_lid_plate();                            // lid/tape side down
if (PART=="r5_lid_cover")     r5_lid_cover();                            // lid/tape side down
if (PART=="r5_lid_cover_waveshare_7in") r5_lid_cover_waveshare_7in();    // the 7" alternative
if (PART=="r5_lid_cover_test_dimensions") r5_lid_cover_test_dimensions(); // 1 mm fit template
// R7's lid plate also prints visible-front down: its keyboard ledges then need no support.
if (PART=="r7_lid_plate")         rotate([180,0,0]) r7_lid_plate();
// The R7 tray prints exactly as modelled: floor on the bed, walls and bosses upward.
if (PART=="r7_tray")              r7_tray();
// The R7 deck prints as modelled: underside on the bed, panel pocket, connector recesses and vents up.
if (PART=="r7_deck")              r7_deck();
// The TD2 decks keep the same print orientation; only the panel and its seat differ.
if (PART=="r7_deck_td2_5in")      r7_deck_td2_5in();
if (PART=="r7_deck_td2_5in_lower") r7_deck_td2_5in_lower();             // cut face down, pads up
if (PART=="r7_deck_td2_5in_upper") r7_deck_td2_5in_upper();             // cut face down
// The one-piece deck needs support under its nine underside pads; print the two halves instead.
if (PART=="r7_deck_lower")        r7_deck_lower();                       // cut face down, pads up
if (PART=="r7_deck_upper")        r7_deck_upper();                       // cut face down
if (PART=="r7_deck_waveshare_7in") r7_deck_waveshare_7in();
