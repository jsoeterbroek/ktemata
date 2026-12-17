// Ktemata R7 - cassette tray (the base's floor, display well and power band)
//
// The tray is the R7 cassette floor. The deck carries the display, Pi/Duo, and the upside-down
// Waveshare UPS Module 3S; the tray carries the PCH carrier footprint and is otherwise a clear
// floor. The Pi 5 and NVMe Base Duo are bolted to the back of the display, so they hang inside the
// display well and the tray never touches them.
//
// Coordinates: x left->right, drawing y = 0 at the hinge end, z = 0 at the underside, rising.
// PRINT FLOOR DOWN as modelled: walls and gussets grow upward and the vent grid drops straight
// through the floor, so nothing needs support.
//
// This is a fit part, not a released design: the deck carries the panel (see r7_deck.scad); the
// DSI/PCIe lead routing and the UPS harness bends are unmodelled. The asserts below guard the
// published envelope only.
include <common.scad>

// ---------------------------------------------------------------- host and tray
R7T_W        = HOST_L - 2*HOST_CLR;        // 233.5, Peli 1200 interior less 1.5 mm a side
R7T_L        = HOST_W - 2*HOST_CLR;        // 178.1
R7T_PAD      = R7_PAD;                     // tray underside -> host floor (8 mm foam)
R7T_H        = R7_TRAY_H;                  // underside -> rim, 55: 10 mm under the old 65
R7T_FLOOR    = 3;
R7T_WALL     = 2.5;
R7T_R        = 8;                          // outer corner radius

// ---------------------------------------------------------------- display well
R7T_DISP_W   = 189.32;                     // Raspberry Pi Touch Display 2, 7" panel width
R7T_DISP_L   = 120.24;                     // panel height
R7T_DISP_T   = 14.92;                      // glass to the panel's outer M2.5 boss faces
R7T_DISP_CLR = 0.7;                        // well -> display pocket, per side
R7T_WELL_W   = R7T_DISP_W + 2*R7T_DISP_CLR;
R7T_WELL_L   = R7T_DISP_L + 2*R7T_DISP_CLR;
R7T_WELL_X0  = (R7T_W - R7T_WELL_W)/2;
R7T_WELL_Y0  = R7T_L - R7T_WALL - R7T_WELL_L - 4;   // 4 mm in from the far wall; the display sits
                                                // at the FAR end: in the flat-open posture the
                                                // keyboard (lid) is behind the hinge, so the glass
                                                // wants to be the furthest thing from it

// Deck interface: six triangular gussets on the inside walls. Their flat tops sit at
// R7T_SUPPORT_TOP_Z = R7T_H - 17, with an M3 heat-set insert dropped in from above. The deck uses
// short bosses under its screw holes to bridge the 5 mm between its underside (R7T_BOSS_Z) and
// these tops. Entries are [screw x, screw y, inward wall normal x, inward wall normal y] in drawing
// coordinates; r7_deck.scad duplicates the list as R7D_SUPPORTS, so keep them equal.
R7T_BOSS_Z          = R7T_H - 12;          // 43, deck underside
R7T_SUPPORT_TOP_Z   = R7T_H - 17;          // 38: flat top, 17 mm below the tray rim
R7T_SUPPORT_INSET   = 7;                   // insert centre in from the inner wall
R7T_SUPPORT_DEPTH   = 15;                  // flat top depth, wall -> cavity
R7T_SUPPORT_W       = 12;                  // gusset width along the wall
R7T_SUPPORT_EMBED   = 0.6;                 // overlap into the wall for a clean union
R7T_DECK_SUPPORTS = [
    [20, R7T_WALL + R7T_SUPPORT_INSET, 0, 1],
    [200, R7T_WALL + R7T_SUPPORT_INSET, 0, 1],
    [14, R7T_L - R7T_WALL - R7T_SUPPORT_INSET, 0, -1],
    [200, R7T_L - R7T_WALL - R7T_SUPPORT_INSET, 0, -1],
    [R7T_WALL + R7T_SUPPORT_INSET, R7T_L/2, 1, 0],
    [R7T_W - R7T_WALL - R7T_SUPPORT_INSET, R7T_L/2, -1, 0]
];

// Display stack below the glass, for the assert: Pi plane 29 mm behind the glass (panel + 15 mm M2.5
// extensions) + the Duo's 12 mm standoffs + Duo pcb + a drive below it. The panel is already inside
// R7T_PI_PLANE; adding R7T_DISP_T again here is what made the guard unbuildable at 60.92 mm.
R7T_PI_PLANE = 29;
R7T_DUO_STAND = 12;
R7T_DUO_PCB   = 1.6;
R7T_DRIVE     = 4;
R7T_STACK     = R7T_PI_PLANE + R7T_DUO_STAND + R7T_DUO_PCB + R7T_DRIVE;

// ---------------------------------------------------------------- power band
// The deck body sits at R7T_BOSS_Z over the display well; its six pads land on the wall gussets at
// R7T_SUPPORT_TOP_Z. The power band is not a separate pocket: it is the free floor from the hinge
// wall to the well. The UPS now hangs from the deck underside, so the tray has no UPS keep-out.

// PCH carrier footprint, from the built PCH board outline:
// 63.05 x 66.05 mm outline (100..163 x 100..166). The tray no longer prints the four short posts;
// the board must be mounted on external standoffs or an insulating carrier.
R7T_PCH_W     = 63.05;
R7T_PCH_X0    = R7T_W - R7T_WALL - R7T_PCH_W;             // 167.95

// Vent grid under the Pi/Duo so the Active Cooler is not breathing against a sealed floor.
R7T_VENT_D   = 4;
R7T_VENT_P   = 11;
R7T_VENT_W   = 85;                        // Pi footprint
R7T_VENT_L   = 56;

// ---------------------------------------------------------------- envelope guards
assert(R7T_PAD + R7T_H <= HOST_BOT - 1,
       str("host ", HOST, ": pad + tray = ", R7T_PAD + R7T_H, " mm, the base is ", HOST_BOT));
assert(R7T_BOSS_Z == R7_DECK_Z,
       str("r7_tray's deck plane (", R7T_BOSS_Z, ") and common.scad's R7_DECK_Z (", R7_DECK_Z,
           ") have drifted apart"));
// The stack hangs from the glass, which the default deck puts at R7_BASE_GLASS_Z; the tray has to
// leave 4 mm of air over its floor for the drive and the vent grid.
assert(R7T_STACK + R7T_FLOOR + 4 <= R7_BASE_GLASS_Z,
       str("display + Pi + Duo stack is ", R7T_STACK, " mm below the glass at ",
           R7_BASE_GLASS_Z, " mm; that leaves under 4 mm over the ", R7T_FLOOR,
           " mm tray floor - lengthen the extensions' keep-out or lower the deck"));
assert(R7T_PCH_X0 + R7T_PCH_W <= R7T_W - R7T_WALL + 0.05,
       str("PCH is ", R7T_PCH_W, " mm wide; the inner floor is ", R7T_W - 2*R7T_WALL));
// The gussets must fit the 12 mm wall run, hold the insert with plastic around it, and stay clear
// of the PCH footprint.
assert(R7T_SUPPORT_INSET + M3_INS_D/2 + 1 <= R7T_SUPPORT_DEPTH,
       "the M3 insert needs more flat top depth");
assert(R7T_SUPPORT_W >= M3_INS_D + 4,
       "the gusset is too narrow for an M3 insert");
for (s = R7T_DECK_SUPPORTS) {
    assert(s[0] > R7T_WALL + R7T_SUPPORT_W/2
           && s[0] < R7T_W - R7T_WALL - R7T_SUPPORT_W/2,
           str("support at x ", s[0], " runs into a corner or short wall"));
    assert(s[1] > R7T_WALL + R7T_SUPPORT_W/2
           && s[1] < R7T_L - R7T_WALL - R7T_SUPPORT_W/2,
           str("support at y ", s[1], " runs into a corner or long wall"));
}
assert(R7T_SUPPORT_TOP_Z < R7T_BOSS_Z,
       "the support top must sit below the deck underside so its screw has engagement");

// ---------------------------------------------------------------- helpers
// One wall gusset. The screw centre is R7T_SUPPORT_INSET above the inner wall; the triangular
// prism starts inside the wall and widens to a flat top. The insert is cut separately in r7_tray.
module r7t_support(s) {
    wx = s[0] - s[2]*R7T_SUPPORT_INSET;
    wy = s[1] - s[3]*R7T_SUPPORT_INSET;
    ang = atan2(-s[3], s[2]);              // physical inward normal
    translate([wx, R7T_L - wy, R7T_FLOOR])
        rotate([0, 0, ang])
            rotate([90, 0, 0])
                linear_extrude(height=R7T_SUPPORT_W, center=true)
                    polygon([[-R7T_SUPPORT_EMBED, 0],
                             [-R7T_SUPPORT_EMBED, R7T_SUPPORT_TOP_Z - R7T_FLOOR],
                             [R7T_SUPPORT_DEPTH, R7T_SUPPORT_TOP_Z - R7T_FLOOR]]);
}

module r7t_supports()
    for (s = R7T_DECK_SUPPORTS) r7t_support(s);

module r7t_vent_grid() {
    x0 = R7T_W/2 - R7T_VENT_W/2;
    y0 = R7T_WELL_Y0 + R7T_WELL_L/2 - R7T_VENT_L/2;
    nx = floor(R7T_VENT_W/R7T_VENT_P);
    ny = floor(R7T_VENT_L/R7T_VENT_P);
    for (i = [0:nx])
        for (j = [0:ny])
            translate([x0 + i*R7T_VENT_P + (R7T_VENT_W - nx*R7T_VENT_P)/2,
                       R7T_L - (y0 + j*R7T_VENT_P + (R7T_VENT_L - ny*R7T_VENT_P)/2), -1])
                cylinder(d=R7T_VENT_D, h=R7T_FLOOR + 2);
}

// ---------------------------------------------------------------- the part
module r7_tray() {
    difference() {
        union() {
            // shell: floor + walls, square edges so the whole part prints floor-down without support
            difference() {
                linear_extrude(R7T_H) rrect(R7T_W, R7T_L, R7T_R);
                translate([R7T_WALL, R7T_L - R7T_L + R7T_WALL, R7T_FLOOR])
                    linear_extrude(R7T_H)
                        rrect(R7T_W - 2*R7T_WALL, R7T_L - 2*R7T_WALL, R7T_R - R7T_WALL);
            }
            r7t_supports();
        }
        r7t_vent_grid();
        for (s = R7T_DECK_SUPPORTS)
            translate([s[0], R7T_L - s[1], R7T_SUPPORT_TOP_Z - M3_INS_H])
                cylinder(d=M3_INS_D, h=M3_INS_H + 1);
    }
}
