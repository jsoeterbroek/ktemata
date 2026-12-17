// Ktemata R7 - deck, Waveshare 7inch DSI LCD (C) alternative
//
// The R7 default deck now carries the Raspberry Pi Touch Display 2, 7" (cad/r7_deck.scad). This is
// the panel it was first drawn for, kept as its own part the way r5_lid_cover keeps its Waveshare
// cover: the Waveshare module is 10.5 mm deep to its rear envelope and mounts by four M3 inserts in
// that skin, so it cannot share the TD2 deck's seat. Opt-in export only.
//
// r5's deck was the cassette's whole top face. R7 keeps that: the keyboard moved to the host lid
// (r7_lid_plate), so this deck carries the Waveshare 7inch DSI LCD (C) in a 10.5 mm pocket, the
// 12.6 V DC5521 charge jack, the 10 mm latching switch and a guarded air-flow opening, and it closes
// the whole tray opening. There is no separate display frame any more.
//
// The Waveshare UPS Module 3S is mounted upside down on the underside of this deck, left of the
// fan, on M3 bosses. The tray no longer carries the UPS.
//
// One joint: six M3 countersunk screws down through the top face into heat-set inserts in the
// tray's wall gussets (pattern shared with r7_tray.scad). The screw bosses sit in the deck's solid
// perimeter, so no screw ever passes through the display. The panel is held by its own four M3
// inserts through the floor ring around a large central through-opening, entered from below once
// the deck is out - the same service order r5 used.
//
// Coordinates: deck-local, y = 0 at the hinge edge, z = 0 at the underside (the deck body; six
// support pads project 5 mm below it) and z = 13.5 at the visible top face. In the cassette the
// body underside is at z 43, so the glass lands at 64.5 mm above the host floor: 1.5 mm proud of
// the tray's 55 mm rim and 9.9 mm under the Peli 1200 base's 74.4 mm rim.
//
// PRINT AS MODELLED: underside on the bed. The panel pocket, the two connector recesses, the
// countersinks and the fan opening face upward; the lead slot and screw holes are through. The
// full-height guard bars grow from the bed, so nothing needs support. The deck keeps a full-thickness
// frame outside the pocket; the 3 mm pocket-floor ring is printed on the bed, and the central opening
// is cut through it.
//
// Fit prototype: the panel's insert depth, standoff-extension diameter and two lead exits are not
// measured. The large through-opening leaves the panel on a 60 mm side-rail frame and lets the Pi's
// inner standoffs hang into the tray; the fan opening is a separate convection aid, not a fan curve.
include <common.scad>

// ---------------------------------------------------------------- tray interface (assembly)
R7D_TRAY_X0   = 2.5;                       // tray inner wall
R7D_TRAY_Y0   = 2.5;
R7D_TRAY_W    = 228.5;                    // 233.5 - 2 x 2.5
R7D_TRAY_L    = 173.1;                    // 178.1 - 2 x 2.5
R7D_CLR       = 0.3;                      // deck -> tray wall, per side
R7D_W         = R7D_TRAY_W - 2*R7D_CLR;   // 227.9
R7D_L         = R7D_TRAY_L - 2*R7D_CLR;   // 172.5
R7D_R         = 5.2;                      // tray inner corner 5.5 less the clearance
R7D_T         = 13.5;                     // underside -> visible top face
R7D_BASE      = 3;                        // material under the panel

// Six tray wall-gusset screw centres, in assembly (tray) coordinates. r7_tray.scad's
// R7T_DECK_SUPPORTS must equal this list; its flat tops are 5 mm below this deck's underside.
R7D_SUPPORTS = [
    [20, 9.5, 0, 1],
    [200, 9.5, 0, 1],
    [14, 168.6, 0, -1],
    [200, 168.6, 0, -1],
    [9.5, 89.05, 1, 0],
    [224, 89.05, -1, 0]
];
R7D_PAD_DROP = 5;                          // deck underside down to the support top
R7D_PAD_D    = 10;                         // local boss that lands on the gusset
// The bottom-right gusset at x 200 is under the display pocket. Its screw is driven from the
// pocket floor before the panel is fitted; use an M3 low-head screw and remove the display to
// service it. It is not accessible from the visible deck face.
R7D_HIDDEN_SUPPORT = [200, 168.6];
R7D_HIDDEN_HEAD = 5.0;
function r7d_hidden(s) =
    abs(s[0] - R7D_HIDDEN_SUPPORT[0]) < 0.01
    && abs(s[1] - R7D_HIDDEN_SUPPORT[1]) < 0.01;

// ---------------------------------------------------------------- panel
R7D_PANEL     = [192.96, 110.76];         // Waveshare 7inch DSI LCD (C)
R7D_PANEL_R   = 8;                        // panel corner radius (Waveshare drawing)
R7D_PANEL_T   = 10.50;                    // glass to rear envelope
R7D_PANEL_CLR = 0.35;                     // pocket wall clearance per side
R7D_PANEL_C   = [116.75 - R7D_TRAY_X0 - R7D_CLR,
                 115.52 - R7D_TRAY_Y0 - R7D_CLR];   // 113.95 x 112.72, centred over the tray's well
R7D_PANEL_X0  = R7D_PANEL_C[0] - R7D_PANEL[0]/2;
R7D_PANEL_Y0  = R7D_PANEL_C[1] - R7D_PANEL[1]/2;
// Measured panel-relative rear features from r5_lid_cover_waveshare_7in.scad. The outer inserts are
// not centred on the glass; the inner Pi standoffs sit in the through-opening and need no passages.
R7D_PANEL_INSETS = [[34.42, 31.58], [160.67, 31.58],
                    [34.42, 97.07], [160.67, 97.07]];  // M3, 126.25 x 65.49 span
R7D_POCKET    = [R7D_PANEL[0] + 2*R7D_PANEL_CLR,
                 R7D_PANEL[1] + 2*R7D_PANEL_CLR];   // 193.66 x 111.46
R7D_POCKET_R  = R7D_PANEL_R + R7D_PANEL_CLR;       // 8.35, follows the display corners

// Large through-opening in the pocket floor. Margins are measured from the deck outline:
// 60 mm side rails, 60 mm on the fan/connector side, 10 mm at the far edge. The display panel
// bridges the opening and is still fixed by its four outer inserts, which sit outside it.
R7D_OPEN_MARGIN_X      = 60;
R7D_OPEN_MARGIN_TOP    = 60;   // fan, jack and switch edge (deck y = 0)
R7D_OPEN_MARGIN_BOTTOM = 10;
R7D_OPEN_X0 = R7D_OPEN_MARGIN_X;
R7D_OPEN_X1 = R7D_W - R7D_OPEN_MARGIN_X;
R7D_OPEN_Y0 = R7D_OPEN_MARGIN_TOP;
R7D_OPEN_Y1 = R7D_L - R7D_OPEN_MARGIN_BOTTOM;

// Panel leads: a slot in the 3 mm floor ring at the panel's hinge edge; it merges into the large
// through-opening. The DSI/touch tails drop straight into the tray volume where the Pi already hangs.
R7D_SLOT      = [34, 6];
R7D_SLOT_Y    = 58;                       // 1 mm clear of the pocket edge at 56.99
R7D_SLOT_CX   = R7D_PANEL_C[0];

// ---------------------------------------------------------------- connectors
// Both nuts go on top, inside an 8 mm recess: the plate below them stays 5.5 mm. Printing the nut
// pocket from the underside would put a bridge over it, and a separate collar cannot hang below a
// slab whose underside is on the bed.
R7D_JACK      = [40, 25];
R7D_JACK_D    = 8.2;                      // DC5521 panel jack: 8 mm mounting hole + print clearance
R7D_SW        = [120, 25];
R7D_SW_D      = 10.2;                     // 10 mm latching switch + print clearance
R7D_RECESS    = 25;                       // nut recess
R7D_RECESS_D  = 8;

// ---------------------------------------------------------------- guarded fan opening
// One 40 mm fan opening between the existing jack and switch. The guard bars occupy the full
// plate thickness, so they grow from the bed instead of bridging the opening at the top face.
R7D_FAN_C        = [80, 28.5];
R7D_FAN_D        = 38;                     // 38 mm clear opening for a 40 mm fan
R7D_FAN_HOLE_SP  = 32;                     // 40 mm fan mounting pattern
R7D_FAN_SCREW_D  = 3.4;
R7D_GRILLE_BARS  = 7;
R7D_GRILLE_BAR   = 1.4;
R7D_GRILLE_EMBED = 1.5;

R7D_SCREW     = 3.4;                      // M3 clearance
R7D_CSK       = 6.4;                      // 90 deg countersink for an M3 countersunk head

// ---------------------------------------------------------------- under-deck UPS
// UPS Module 3S: 93 x 60 x 21.1 mm, four O3 holes on an 86 x 46 mm pattern. The long axis is y
// (left of the fan); its top two and lower-left holes land on deck material, while the lower-right
// hole is over the through-opening and is intentionally left off the mount. The board sits 4 mm
// below the deck on M3 inserts; the cells hang below it into the tray.
R7D_UPS_W        = 60;
R7D_UPS_L        = 93;
R7D_UPS_X0       = 28;
R7D_UPS_Y0       = 2;
R7D_UPS_BOSS_D   = 8;
R7D_UPS_STANDOFF = 4;
R7D_UPS_H        = 21.1;
R7D_UPS_HOLES = [[35, 5.5], [81, 5.5], [35, 91.5]];  // fourth hole at (81, 91.5) is over the opening

// Pocket edges, deck-local (the pocket is the panel plus clearance).
R7D_POCKET_X0 = R7D_PANEL_C[0] - R7D_POCKET[0]/2;   // 17.12
R7D_POCKET_X1 = R7D_PANEL_C[0] + R7D_POCKET[0]/2;   // 210.78
R7D_POCKET_Y0 = R7D_PANEL_C[1] - R7D_POCKET[1]/2;   // 56.99
R7D_POCKET_Y1 = R7D_PANEL_C[1] + R7D_POCKET[1]/2;   // 168.45

function r7d_edge_dist(x, y, x0, y0, x1, y1) =
    sqrt(pow(max(max(x0 - x, 0), x - x1), 2) + pow(max(max(y0 - y, 0), y - y1), 2));

// ---------------------------------------------------------------- guards
assert(R7D_W <= R7D_TRAY_W - 2*R7D_CLR + 1e-9 && R7D_L <= R7D_TRAY_L - 2*R7D_CLR + 1e-9,
       "the deck is wider than the tray's inner walls allow");
assert(R7D_POCKET_X0 > R7D_CSK/2 + 3,
       "no room between the panel pocket and the deck's side edge for a screw head");
assert(R7D_L - R7D_POCKET_Y1 > 3,
       "the panel pocket reaches the deck's far edge");
assert(R7D_POCKET_Y0 > R7D_RECESS + 15,
       "the hinge strip is too short for the connector recesses and the pocket");
for (p = R7D_PANEL_INSETS)
    assert(p[0] > R7D_SCREW/2 + 1 && p[0] < R7D_PANEL[0] - R7D_SCREW/2 - 1
           && p[1] > R7D_SCREW/2 + 1 && p[1] < R7D_PANEL[1] - R7D_SCREW/2 - 1,
           "a panel fixing screw would break out of the pocket floor");
// The Pi standoffs sit inside the large through-opening, so they no longer need passages
// through a pocket floor.
assert(R7D_OPEN_X0 > R7D_POCKET_X0 + 1 && R7D_OPEN_X1 < R7D_POCKET_X1 - 1
       && R7D_OPEN_Y0 > R7D_POCKET_Y0 + 1 && R7D_OPEN_Y1 < R7D_POCKET_Y1 - 1,
       "the through-opening must stay inside the display pocket");
for (p = R7D_PANEL_INSETS) {
    px = R7D_PANEL_X0 + p[0];
    py = R7D_PANEL_Y0 + p[1];
    assert(px < R7D_OPEN_X0 || px > R7D_OPEN_X1 || py < R7D_OPEN_Y0 || py > R7D_OPEN_Y1,
           "a panel fixing insert would fall inside the through-opening");
}
assert(R7D_SLOT_Y > R7D_POCKET_Y0 && R7D_SLOT_Y + R7D_SLOT[1] < R7D_POCKET_Y1,
       "the panel lead slot must stay under the panel");
assert(R7D_JACK[1] - R7D_RECESS/2 > 2 && R7D_SW[1] - R7D_RECESS/2 > 2,
       "a connector recess would break out of the deck's hinge edge");
assert(abs(R7D_JACK[0] - R7D_SW[0]) > R7D_RECESS + 2,
       "the jack and switch recesses touch");
for (s = R7D_SUPPORTS) {
    bx = s[0] - R7D_TRAY_X0 - R7D_CLR;
    by = s[1] - R7D_TRAY_Y0 - R7D_CLR;
    if (r7d_hidden(s)) {
        assert(by - R7D_HIDDEN_HEAD/2 > R7D_OPEN_Y1,
               "the hidden support head reaches the through-opening");
        assert(by + R7D_HIDDEN_HEAD/2 < R7D_POCKET_Y1,
               "the hidden support head breaks out of the display pocket");
    } else {
        assert(r7d_edge_dist(bx, by, R7D_POCKET_X0, R7D_POCKET_Y0,
                             R7D_POCKET_X1, R7D_POCKET_Y1) > R7D_CSK/2 + 1,
               "a deck support screw or its head would land in the panel pocket");
        assert(r7d_edge_dist(bx, by, R7D_OPEN_X0, R7D_OPEN_Y0,
                             R7D_OPEN_X1, R7D_OPEN_Y1) > R7D_CSK/2 + 1,
               "a deck support screw would land in the through-opening");
    }
    assert(bx > R7D_PAD_D/2 && bx < R7D_W - R7D_PAD_D/2
           && by > R7D_PAD_D/2 && by < R7D_L - R7D_PAD_D/2,
           "a support pad would break out of the deck edge");
}
for (s = R7D_SUPPORTS) {
    bx = s[0] - R7D_TRAY_X0 - R7D_CLR;
    by = s[1] - R7D_TRAY_Y0 - R7D_CLR;
    assert(bx < R7D_UPS_X0 - 8 || bx > R7D_UPS_X0 + R7D_UPS_W + 8
           || by < R7D_UPS_Y0 - 8 || by > R7D_UPS_Y0 + R7D_UPS_L + 8,
           "a wall gusset runs into the under-deck UPS envelope");
}
assert(R7D_UPS_STANDOFF + R7D_UPS_H < R7_DECK_Z - 3,
       "the under-deck UPS hangs below the tray floor");
assert(R7D_FAN_C[1] - R7D_FAN_D/2 > 2
       && R7D_FAN_C[1] + R7D_FAN_D/2 < R7D_POCKET_Y0 - 2,
       "the fan opening must leave material at the hinge edge and panel pocket");
for (c = [R7D_JACK, R7D_SW])
    assert(sqrt(pow(R7D_FAN_C[0] - c[0], 2) + pow(R7D_FAN_C[1] - c[1], 2))
               > R7D_FAN_D/2 + R7D_RECESS/2 + 2,
           "the fan opening runs into a connector recess");

// ---------------------------------------------------------------- geometry
module r7d_box(x0, y0, x1, y1, z, h) translate([x0, y0, z]) cube([x1 - x0, y1 - y0, h]);

// 90 deg M3 countersink opening in the visible top face at z = R7D_T.
module r7d_csk(x, y, z=R7D_T, head=R7D_CSK)
    translate([x, y, z - (head - R7D_SCREW)/2 - 0.02])
        cylinder(d1=R7D_SCREW, d2=head + 1.4, h=(head - R7D_SCREW)/2 + 0.03);

module r7d_support_pads() {
    for (s = R7D_SUPPORTS)
        translate([s[0] - R7D_TRAY_X0 - R7D_CLR,
                   s[1] - R7D_TRAY_Y0 - R7D_CLR, -R7D_PAD_DROP])
            cylinder(d=R7D_PAD_D, h=R7D_PAD_DROP + 0.01);
}

module r7d_ups_bosses() {
    for (h = R7D_UPS_HOLES)
        translate([h[0], h[1], -R7D_UPS_STANDOFF])
            cylinder(d=R7D_UPS_BOSS_D, h=R7D_UPS_STANDOFF + 0.01);
}

module r7d_fan_cut() {
    translate([R7D_FAN_C[0], R7D_FAN_C[1], -1])
        cylinder(d=R7D_FAN_D, h=R7D_T + 2);
    for (dx = [-R7D_FAN_HOLE_SP/2, R7D_FAN_HOLE_SP/2])
        for (dy = [-R7D_FAN_HOLE_SP/2, R7D_FAN_HOLE_SP/2])
            translate([R7D_FAN_C[0] + dx, R7D_FAN_C[1] + dy, -1])
                cylinder(d=R7D_FAN_SCREW_D, h=R7D_T + 2);
}

module r7d_fan_grille() {
    for (b = [-(R7D_GRILLE_BARS-1)/2 : (R7D_GRILLE_BARS-1)/2]) {
        y = R7D_FAN_C[1] + b * (R7D_FAN_D / (R7D_GRILLE_BARS + 0.5));
        half = sqrt(max(0, pow(R7D_FAN_D/2, 2)
                          - pow(b * (R7D_FAN_D/(R7D_GRILLE_BARS + 0.5)), 2)));
        r7d_box(R7D_FAN_C[0] - half - R7D_GRILLE_EMBED, y - R7D_GRILLE_BAR/2,
                R7D_FAN_C[0] + half + R7D_GRILLE_EMBED, y + R7D_GRILLE_BAR/2,
                0, R7D_T);
    }
}

module r7_deck_waveshare_7in() union() {
    difference() {
        union() {
            linear_extrude(R7D_T) rrect(R7D_W, R7D_L, R7D_R);
            r7d_support_pads();
            r7d_ups_bosses();
        }
        // panel pocket, opening in the top face; corners follow the panel's R8
        translate([R7D_PANEL_C[0] - R7D_POCKET[0]/2,
                   R7D_PANEL_C[1] - R7D_POCKET[1]/2, R7D_BASE])
            linear_extrude(R7D_PANEL_T + 1)
                rrect(R7D_POCKET[0], R7D_POCKET[1], R7D_POCKET_R);
        // large through-opening in the pocket floor, leaving the deck as a frame
        r7d_box(R7D_OPEN_X0, R7D_OPEN_Y0, R7D_OPEN_X1, R7D_OPEN_Y1, -1, R7D_T + 2);
        // panel lead slot through the pocket floor
        r7d_box(R7D_SLOT_CX - R7D_SLOT[0]/2, R7D_SLOT_Y,
                R7D_SLOT_CX + R7D_SLOT[0]/2, R7D_SLOT_Y + R7D_SLOT[1], -1, R7D_BASE + 2);
        // 6 x M3 down through the pads into the tray's wall inserts
        for (s = R7D_SUPPORTS) {
            bx = s[0] - R7D_TRAY_X0 - R7D_CLR;
            by = s[1] - R7D_TRAY_Y0 - R7D_CLR;
            if (r7d_hidden(s)) {
                translate([bx, by, -R7D_PAD_DROP - 1])
                    cylinder(d=R7D_SCREW, h=R7D_BASE + R7D_PAD_DROP + 2);
                r7d_csk(bx, by, R7D_BASE, R7D_HIDDEN_HEAD);
            } else {
                translate([bx, by, -R7D_PAD_DROP - 1])
                    cylinder(d=R7D_SCREW, h=R7D_T + R7D_PAD_DROP + 2);
                r7d_csk(bx, by);
            }
        }
        // 3 x M3 insert sockets for the under-deck UPS board
        for (h = R7D_UPS_HOLES)
            translate([h[0], h[1], -R7D_UPS_STANDOFF])
                cylinder(d=M3_INS_D, h=M3_INS_H + 0.1);
        // 4 x M3 up into the panel's measured outer inserts, heads below the deck
        for (p = R7D_PANEL_INSETS)
            translate([R7D_PANEL_X0 + p[0], R7D_PANEL_Y0 + p[1], -1])
                cylinder(d=R7D_SCREW, h=R7D_BASE + 2);
        // charge jack and power switch: nut recess in the top face, bore through
        translate([R7D_JACK[0], R7D_JACK[1], R7D_T - R7D_RECESS_D])
            cylinder(d=R7D_RECESS, h=R7D_RECESS_D + 1);
        translate([R7D_JACK[0], R7D_JACK[1], -1])
            cylinder(d=R7D_JACK_D, h=R7D_T + 2);
        translate([R7D_SW[0], R7D_SW[1], R7D_T - R7D_RECESS_D])
            cylinder(d=R7D_RECESS, h=R7D_RECESS_D + 1);
        translate([R7D_SW[0], R7D_SW[1], -1])
            cylinder(d=R7D_SW_D, h=R7D_T + 2);
        // guarded 40 mm fan opening
        r7d_fan_cut();
    }
    // Union the guard after the cut so the opening does not delete its bars.
    r7d_fan_grille();
}
