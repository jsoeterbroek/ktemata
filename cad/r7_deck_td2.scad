// Ktemata R7 - deck for the Raspberry Pi Touch Display 2 (5" and 7")
//
// The Waveshare build (r7_deck.scad) mounted its panel by four M3 inserts in the panel's rear
// skin. Touch Display 2 has none: it carries four outer M2.5 threaded bosses, 8.5 mm behind its
// body, on a pattern published per size. Those bosses are the mount. Everything else on this deck
// is the Waveshare deck's layout unchanged: the DC5521 charge jack, the latching switch, the
// guarded 40 mm fan opening, the six tray-wall screws and the upside-down UPS Module 3S under the
// hinge strip.
//
// Orientation. "Portrait" is the panel's native format (720 x 1280), not a mounting direction.
// Both panels are mounted with their long axis along the deck's x, exactly like the Waveshare
// they replace: 189.32 mm along the deck's 172.5 mm y cannot fit, and the 5" would leave no strip
// for the jack, switch and fan. The panel's connector edge (its native bottom) sits at the deck's
// right end, inside the seat opening, so the DSI and GPIO tails drop straight into the tray.
//
// Height. Touch Display 2 is 15.9 mm (5") / 14.92 mm (7") deep to the boss end face, against the
// Waveshare's 10.5. The deck body therefore grows to BASE + depth so the glass stays flush with the
// visible top: 18.9 mm and 17.92 mm. In the cassette that puts the glass at 69.9 / 68.92 mm above
// the host floor, 4.5 / 5.48 mm under the Peli 1200 base's 74.4 mm rim, with 19.7 / 20.7 mm of
// closed-case clearance to the keyboard lid.
//
// The pocket floor is opened to a seat ring: the ring holds the four boss seats and the panel's
// edge, and the opening passes the Pi's four M2.5 x 15 extensions and both ribbon tails. The
// 7" variant's seat is 23 mm wide on the left because the UPS Module 3S's third boss (deck-local
// x 35, y 91.5) would otherwise lose the floor above it. A boss seat at its 25 mm inset does not
// reach a 7 mm ring, so each seat gets one 4 mm arm to the nearer side edge.
//
// PRINT THE TWO HALVES (see the print-half modules at the end): the one-piece model needs support
// under the nine underside pads. The panel pocket, the connector recesses, the
// countersinks and the fan opening face upward; the seat ring and the boss seats print on the bed,
// and the full-height guard bars grow from it, so nothing needs support.
//
// Fit prototype: the boss depth and the two ribbon-tail positions are taken from Pi's mechanical
// drawings, not measured on a received panel. Check the seat depth and the connector clearing
// before committing a painted deck.
include <common.scad>

// ---------------------------------------------------------------- tray interface (assembly)
R7V_TRAY_X0   = 2.5;                       // tray inner wall
R7V_TRAY_Y0   = 2.5;
R7V_TRAY_W    = 228.5;                    // 233.5 - 2 x 2.5
R7V_TRAY_L    = 173.1;                    // 178.1 - 2 x 2.5
R7V_CLR       = 0.3;                      // deck -> tray wall, per side
R7V_W         = R7V_TRAY_W - 2*R7V_CLR;   // 227.9
R7V_L         = R7V_TRAY_L - 2*R7V_CLR;   // 172.5
R7V_R         = 5.2;                      // tray inner corner 5.5 less the clearance
R7V_BASE      = 3;                        // material under the panel bosses
R7V_BODY_Z    = R7_DECK_Z;                // 43, deck underside in the cassette (tray rim - 12)

// Six tray wall-gusset screw centres, in assembly (tray) coordinates. r7_tray.scad's
// R7T_DECK_SUPPORTS must equal this list; its flat tops are 5 mm below this deck's underside.
R7V_SUPPORTS = [
    [20, 9.5, 0, 1],
    [200, 9.5, 0, 1],
    [14, 168.6, 0, -1],
    [200, 168.6, 0, -1],
    [9.5, 89.05, 1, 0],
    [224, 89.05, -1, 0]
];
R7V_PAD_DROP  = 5;                        // deck underside down to the support top
R7V_PAD_D     = 10;                       // local boss that lands on the gusset
R7V_SCREW_M3  = 3.4;                      // M3 clearance
R7V_CSK_M3    = 6.4;                      // 90 deg countersink for an M3 countersunk head
R7V_HIDDEN_HEAD = 5.0;                    // low-head M3 driven from the seat ring

// ---------------------------------------------------------------- panel spec
// p = [width along x, height along y, glass -> boss end face,
//      boss inset from the x edges, boss inset from the y edges,
//      seat ring insets [left, top, right, bottom] inside the pocket]
// Touch Display 2, Pi mechanical drawings: 5" 91.46 x 143.4, bosses 51 x 103.7, tab outer span
// 72.96 x 122.74, depth 15.9;
// 7" 120.24 x 189.32, bosses 70.71 x 140, tab outer span 99.71 x 168.55, depth 14.92. Both have R5
// corners and the Pi's 49 x 58 M2.5 hole pattern centred on the rear.
R7V_PANEL_R    = 5;
R7V_POCKET_CLR = 0.35;                    // pocket wall clearance per side
R7V_SCREW      = M25_CLR;                 // 2.8, panel boss screws (the display's own M2.5)
R7V_CSK        = M25_CSK;                 // 4.7
R7V_TAB_PAD    = 11;                      // seat disc kept in the opening around each boss
R7V_ARM_W      = 4;                       // bars that carry a seat disc to the pocket edge
R7V_FAR        = 3.5;                     // pocket -> deck's far edge

// ---------------------------------------------------------------- connectors
// Kept from r7_deck.scad: both nuts sit on top inside an 8 mm recess; the plate below stays thick.
R7V_JACK      = [40, 25];
R7V_JACK_D    = 8.2;                      // DC5521 panel jack
R7V_SW        = [120, 25];
R7V_SW_D      = 10.2;                     // latching switch
R7V_RECESS    = 25;                       // nut recess
R7V_RECESS_D  = 8;

// ---------------------------------------------------------------- guarded fan opening
R7V_FAN_C        = [80, 25];              // in line with the jack and switch
R7V_FAN_D        = 38;                    // 38 mm clear opening for a 40 mm fan
R7V_FAN_HOLE_SP  = 32;                    // 40 mm fan mounting pattern
R7V_FAN_SCREW_D  = 3.4;
R7V_GRILLE_BARS  = 7;
R7V_GRILLE_BAR   = 1.4;
R7V_GRILLE_EMBED = 1.5;

// ---------------------------------------------------------------- under-deck UPS
// Waveshare UPS Module 3S: 93 x 60 x 21.1, three of its four O3 holes used. Unchanged from
// r7_deck.scad; the deck-local hole list is the source for both variants.
R7V_UPS_W        = 60;
R7V_UPS_L        = 93;
R7V_UPS_X0       = 28;
R7V_UPS_Y0       = 2;
R7V_UPS_BOSS_D   = 8;
R7V_UPS_STANDOFF = 4;
R7V_UPS_H        = 21.1;
R7V_UPS_HOLES    = [[35, 5.5], [81, 5.5], [35, 91.5]];

// ---------------------------------------------------------------- panel functions
function r7v_pocket_w(p) = p[0] + 2*R7V_POCKET_CLR;
function r7v_pocket_h(p) = p[1] + 2*R7V_POCKET_CLR;
function r7v_pocket_x0(p) = (R7V_W - r7v_pocket_w(p))/2;
function r7v_pocket_y0(p) = R7V_L - R7V_FAR - r7v_pocket_h(p);
function r7v_pocket_r(p) = R7V_PANEL_R + R7V_POCKET_CLR;
function r7v_t(p) = R7V_BASE + p[2];
function r7v_void_x0(p) = r7v_pocket_x0(p) + p[5][0];
function r7v_void_y0(p) = r7v_pocket_y0(p) + p[5][1];
function r7v_void_x1(p) = r7v_pocket_x0(p) + r7v_pocket_w(p) - p[5][2];
function r7v_void_y1(p) = r7v_pocket_y0(p) + r7v_pocket_h(p) - p[5][3];
function r7v_void_r(p) =
    max(0, r7v_pocket_r(p) - min(p[5][0], p[5][1], p[5][2], p[5][3]));
function r7v_tabs(p) =
    let (x0 = r7v_pocket_x0(p) + R7V_POCKET_CLR,
         y0 = r7v_pocket_y0(p) + R7V_POCKET_CLR,
         xs = [x0 + p[3], x0 + p[0] - p[3]],
         ys = [y0 + p[4], y0 + p[1] - p[4]])
        [for (y = ys) for (x = xs) [x, y]];
function r7v_in_pocket(p, x, y) =
    x > r7v_pocket_x0(p) && x < r7v_pocket_x0(p) + r7v_pocket_w(p)
    && y > r7v_pocket_y0(p) && y < r7v_pocket_y0(p) + r7v_pocket_h(p);
function r7v_edge_dist(x, y, x0, y0, x1, y1) =
    sqrt(pow(max(max(x0 - x, 0), x - x1), 2) + pow(max(max(y0 - y, 0), y - y1), 2));

// ---------------------------------------------------------------- geometry helpers
// One bar from each boss seat to the nearer side edge. Without it a seat at the TD2's 25 mm inset
// would float as an island inside the floor opening. A second bar would fence off a pocket of the
// opening between the two arms and the ring, so the seat gets one arm only.
module r7v_tab_arms(tab, px, py, pw, ph) {
    if (tab[0] < px + pw/2)
        translate([px, tab[1] - R7V_ARM_W/2]) square([tab[0] - px, R7V_ARM_W]);
    else
        translate([tab[0], tab[1] - R7V_ARM_W/2]) square([px + pw - tab[0], R7V_ARM_W]);
}

module r7v_box(x0, y0, x1, y1, z, h) translate([x0, y0, z]) cube([x1 - x0, y1 - y0, h]);

// 90 deg M2.5 countersink opening downward from the deck's underside at z = 0.
module r7v_csk_under(x, y)
    translate([x, y, -(R7V_CSK - R7V_SCREW)/2 - 0.02])
        cylinder(d1=R7V_CSK + 0.4, d2=R7V_SCREW, h=(R7V_CSK - R7V_SCREW)/2 + 0.03);

// 90 deg countersink opening upward from the seat ring at z = R7V_BASE (hidden deck screw).
module r7v_csk_hidden(x, y, head=R7V_HIDDEN_HEAD)
    translate([x, y, R7V_BASE - (head - R7V_SCREW_M3)/2 - 0.02])
        cylinder(d1=R7V_SCREW_M3, d2=head + 0.4, h=(head - R7V_SCREW_M3)/2 + 0.03);

// 90 deg M3 countersink in the visible top face at z = t.
module r7v_csk_top(x, y, z)
    translate([x, y, z - (R7V_CSK_M3 - R7V_SCREW_M3)/2 - 0.02])
        cylinder(d1=R7V_SCREW_M3, d2=R7V_CSK_M3 + 0.4,
                 h=(R7V_CSK_M3 - R7V_SCREW_M3)/2 + 0.03);

module r7v_support_pads() {
    for (s = R7V_SUPPORTS)
        translate([s[0] - R7V_TRAY_X0 - R7V_CLR,
                   s[1] - R7V_TRAY_Y0 - R7V_CLR, -R7V_PAD_DROP])
            cylinder(d=R7V_PAD_D, h=R7V_PAD_DROP + 0.01);
}

module r7v_ups_bosses() {
    for (h = R7V_UPS_HOLES)
        translate([h[0], h[1], -R7V_UPS_STANDOFF])
            cylinder(d=R7V_UPS_BOSS_D, h=R7V_UPS_STANDOFF + 0.01);
}

module r7v_fan_cut(t) {
    translate([R7V_FAN_C[0], R7V_FAN_C[1], -1])
        cylinder(d=R7V_FAN_D, h=t + 2);
    for (dx = [-R7V_FAN_HOLE_SP/2, R7V_FAN_HOLE_SP/2])
        for (dy = [-R7V_FAN_HOLE_SP/2, R7V_FAN_HOLE_SP/2])
            translate([R7V_FAN_C[0] + dx, R7V_FAN_C[1] + dy, -1])
                cylinder(d=R7V_FAN_SCREW_D, h=t + 2);
}

module r7v_fan_grille(t) {
    for (b = [-(R7V_GRILLE_BARS-1)/2 : (R7V_GRILLE_BARS-1)/2]) {
        y = R7V_FAN_C[1] + b * (R7V_FAN_D / (R7V_GRILLE_BARS + 0.5));
        half = sqrt(max(0, pow(R7V_FAN_D/2, 2)
                          - pow(b * (R7V_FAN_D/(R7V_GRILLE_BARS + 0.5)), 2)));
        r7v_box(R7V_FAN_C[0] - half - R7V_GRILLE_EMBED, y - R7V_GRILLE_BAR/2,
                R7V_FAN_C[0] + half + R7V_GRILLE_EMBED, y + R7V_GRILLE_BAR/2,
                0, t);
    }
}

// ---------------------------------------------------------------- the part
module r7_deck_td2(p) {
    t    = r7v_t(p);
    pw   = r7v_pocket_w(p);
    ph   = r7v_pocket_h(p);
    px   = r7v_pocket_x0(p);
    py   = r7v_pocket_y0(p);
    pr   = r7v_pocket_r(p);
    vx0  = r7v_void_x0(p);
    vy0  = r7v_void_y0(p);
    vx1  = r7v_void_x1(p);
    vy1  = r7v_void_y1(p);
    vr   = r7v_void_r(p);
    tabs = r7v_tabs(p);
    cx   = px + pw/2;
    cy   = py + ph/2;

    // ---------------------------------------------------------------- guards
    assert(py > 3 && R7V_L - (py + ph) >= R7V_FAR,
           "the panel pocket breaks out of the deck's hinge or far edge");
    assert(px > 3 && R7V_W - (px + pw) > 3,
           "the panel pocket breaks out of the deck's side");
    assert(vx1 - vx0 > 0 && vy1 - vy0 > 0, "the seat ring leaves no opening");
    assert(R7V_FAN_C[1] + R7V_FAN_D/2 + 2 <= py,
           "the fan opening runs into the panel pocket");
    assert(R7V_FAN_C[0] - R7V_FAN_D/2 > 2
           && R7V_FAN_C[0] + R7V_FAN_D/2 < R7V_W - 2,
           "the fan opening runs into the deck's side edge");
    assert(R7V_JACK[1] - R7V_RECESS/2 > 2 && R7V_SW[1] - R7V_RECESS/2 > 2,
           "a connector recess would break out of the deck's hinge edge");
    assert(abs(R7V_JACK[0] - R7V_SW[0]) > R7V_RECESS + 2,
           "the jack and switch recesses touch");
    for (c = [R7V_JACK, R7V_SW])
        assert(sqrt(pow(R7V_FAN_C[0] - c[0], 2) + pow(R7V_FAN_C[1] - c[1], 2))
                   > R7V_FAN_D/2 + R7V_RECESS/2 + 2,
               "the fan opening runs into a connector recess");
    // Every panel boss seat must stay inside the pocket. The arms added in the floor cut carry
    // each seat to the pocket edge, so a seat at any inset cannot become a floating island.
    for (tab = tabs)
        assert(tab[0] - R7V_TAB_PAD/2 > px + 0.5 && tab[0] + R7V_TAB_PAD/2 < px + pw - 0.5
               && tab[1] - R7V_TAB_PAD/2 > py + 0.5 && tab[1] + R7V_TAB_PAD/2 < py + ph - 0.5,
               "a panel boss seat would break out of the pocket");
    // The Pi's four M2.5 x 15 extensions (Pi's 49 x 58 pattern, centred on the panel) pass the
    // opening; nothing else of the Pi reaches the pocket floor.
    for (dx = [-49/2, 49/2])
        for (dy = [-58/2, 58/2])
            assert(cx + dx - 5 > vx0 && cx + dx + 5 < vx1
                   && cy + dy - 5 > vy0 && cy + dy + 5 < vy1,
                   "a Pi standoff extension would land on the pocket floor");
    for (h = R7V_UPS_HOLES)
        assert(r7v_edge_dist(h[0], h[1], vx0, vy0, vx1, vy1) > R7V_UPS_BOSS_D/2 + 0.5,
               "a UPS boss would lose the pocket floor above it");
    for (s = R7V_SUPPORTS) {
        bx = s[0] - R7V_TRAY_X0 - R7V_CLR;
        by = s[1] - R7V_TRAY_Y0 - R7V_CLR;
        if (r7v_in_pocket(p, bx, by)) {
            assert(r7v_edge_dist(bx, by, vx0, vy0, vx1, vy1) > R7V_HIDDEN_HEAD/2 + 0.5,
                   "the hidden low-head screw misses the seat ring");
            assert(bx - R7V_HIDDEN_HEAD/2 > px && bx + R7V_HIDDEN_HEAD/2 < px + pw
                   && by - R7V_HIDDEN_HEAD/2 > py && by + R7V_HIDDEN_HEAD/2 < py + ph,
                   "the hidden low-head screw breaks out of the panel pocket");
        } else {
            assert(r7v_edge_dist(bx, by, px, py, px + pw, py + ph) > R7V_CSK_M3/2 + 1,
                   "a deck support screw or its head would land in the panel pocket");
        }
        assert(r7v_edge_dist(bx, by, vx0, vy0, vx1, vy1) > 0,
               "a support pad would sit under the floor opening");
        assert(bx > R7V_PAD_D/2 && bx < R7V_W - R7V_PAD_D/2
               && by > R7V_PAD_D/2 && by < R7V_L - R7V_PAD_D/2,
               "a support pad would break out of the deck edge");
        assert(bx < R7V_UPS_X0 - 8 || bx > R7V_UPS_X0 + R7V_UPS_W + 8
               || by < R7V_UPS_Y0 - 8 || by > R7V_UPS_Y0 + R7V_UPS_L + 8,
               "a wall gusset runs into the under-deck UPS envelope");
    }
    assert(R7V_UPS_STANDOFF + R7V_UPS_H < R7V_BODY_Z - 3,
           "the under-deck UPS hangs below the tray floor");
    // The deck sits over the 8 mm pad, so the host floor is R7_PAD below its datum. Without the pad
    // this passed at 65 mm tray height while the deck top actually stood 4.5 mm above the base rim.
    assert(R7_PAD + R7V_BODY_Z + t <= HOST_BOT - 1,
           str("the deck's top face is at ", R7_PAD + R7V_BODY_Z + t,
               " mm above the host floor, the base interior is ", HOST_BOT));
    assert(HOST_BOT + HOST_LID - R7_LID_T - (R7_PAD + R7V_BODY_Z + t) >= 5,
           "not enough closed-case clearance over the glass for the keyboard lid");

    difference() {
        union() {
            linear_extrude(t) rrect(R7V_W, R7V_L, R7V_R);
            r7v_support_pads();
            r7v_ups_bosses();
        }
        // panel pocket: boss seats at the 3 mm floor, glass at the top face
        translate([px, py, R7V_BASE])
            linear_extrude(p[2] + 1) rrect(pw, ph, pr);
        // open the pocket floor to a seat ring, keeping a disc under each panel boss
        translate([0, 0, -1])
            linear_extrude(R7V_BASE + 1.02) {
                difference() {
                    translate([vx0, vy0]) rrect(vx1 - vx0, vy1 - vy0, vr);
                    for (tab = tabs) {
                        translate(tab) circle(d=R7V_TAB_PAD);
                        if (!(tab[0] - R7V_TAB_PAD/2 < vx0 || tab[0] + R7V_TAB_PAD/2 > vx1
                              || tab[1] - R7V_TAB_PAD/2 < vy0
                              || tab[1] + R7V_TAB_PAD/2 > vy1))
                            r7v_tab_arms(tab, px, py, pw, ph);
                    }
                }
            }
        // 4 x M2.5 up through the seat ring into the panel's own bosses, heads below the deck
        for (tab = tabs) {
            translate([tab[0], tab[1], -1])
                cylinder(d=R7V_SCREW, h=R7V_BASE + 2);
            r7v_csk_under(tab[0], tab[1]);
        }
        // 6 x M3 down through the pads into the tray's wall inserts
        for (s = R7V_SUPPORTS) {
            bx = s[0] - R7V_TRAY_X0 - R7V_CLR;
            by = s[1] - R7V_TRAY_Y0 - R7V_CLR;
            if (r7v_in_pocket(p, bx, by)) {
                translate([bx, by, -R7V_PAD_DROP - 1])
                    cylinder(d=R7V_SCREW_M3, h=R7V_BASE + R7V_PAD_DROP + 2);
                r7v_csk_hidden(bx, by);
            } else {
                translate([bx, by, -R7V_PAD_DROP - 1])
                    cylinder(d=R7V_SCREW_M3, h=t + R7V_PAD_DROP + 2);
                r7v_csk_top(bx, by, t);
            }
        }
        // 3 x M3 insert sockets for the under-deck UPS board
        for (h = R7V_UPS_HOLES)
            translate([h[0], h[1], -R7V_UPS_STANDOFF])
                cylinder(d=M3_INS_D, h=M3_INS_H + 0.1);
        // charge jack and power switch: nut recess in the top face, bore through
        translate([R7V_JACK[0], R7V_JACK[1], t - R7V_RECESS_D])
            cylinder(d=R7V_RECESS, h=R7V_RECESS_D + 1);
        translate([R7V_JACK[0], R7V_JACK[1], -1])
            cylinder(d=R7V_JACK_D, h=t + 2);
        translate([R7V_SW[0], R7V_SW[1], t - R7V_RECESS_D])
            cylinder(d=R7V_RECESS, h=R7V_RECESS_D + 1);
        translate([R7V_SW[0], R7V_SW[1], -1])
            cylinder(d=R7V_SW_D, h=t + 2);
        // guarded 40 mm fan opening
        r7v_fan_cut(t);
    }
    // Union the guard after the cut so the opening does not delete its bars.
    r7v_fan_grille(t);
}

// ---------------------------------------------------------------- print halves
// The one-piece deck puts six 5 mm support pads and three 4 mm UPS bosses below the plate, so the
// slicer has to support the whole 227.9 x 172.5 underside. Cutting at the pocket floor
// (z = R7V_BASE) gives two parts that each print on a flat face:
//   lower: the 3 mm pocket floor, seat ring and the nine pads/bosses. Flipped so the cut face is
//          on the bed and the pads/bosses grow upward.
//   upper: the 14.92 mm pocket frame and top face. Prints as modelled on its cut face.
// Glue the two cut faces, keeping the pocket interior (the panel seat) free of glue; the six M3
// and four M2.5 holes align the halves.
// Cut 0.01 mm above the pocket floor so neither cut face is coincident with the floor face the
// model already has at z = R7V_BASE (coincident faces leave sliver triangles in the mesh).
R7V_SPLIT_Z = R7V_BASE + 0.01;
module r7v_below(z) translate([-10, -10, z - 200]) cube([R7V_W + 20, R7V_L + 20, 200]);
module r7v_above(z) translate([-10, -10, z]) cube([R7V_W + 20, R7V_L + 20, 200]);

module r7_deck_td2_lower(p) translate([0, 0, R7V_SPLIT_Z]) rotate([180, 0, 0])
    intersection() { r7_deck_td2(p); r7v_below(R7V_SPLIT_Z); }

module r7_deck_td2_upper(p)
    intersection() { r7_deck_td2(p); r7v_above(R7V_SPLIT_Z); }
