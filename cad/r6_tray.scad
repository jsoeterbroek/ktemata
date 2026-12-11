// Ktemata R6 - cassette tray (the base's floor, display well and power band)
//
// The tray is the R6 cassette floor. The deck carries the display, Pi/Duo, and the upside-down
// Waveshare UPS Module 3S; the tray carries the PCH carrier footprint and is otherwise a clear
// floor. The Pi 5 and NVMe Base Duo are bolted to the back of the display, so they hang inside the
// display well and the tray never touches them.
//
// Coordinates: x left->right, drawing y = 0 at the hinge end, z = 0 at the underside, rising.
// PRINT FLOOR DOWN as modelled: walls and gussets grow upward and the vent grid drops straight
// through the floor, so nothing needs support.
//
// This is a fit part, not a released design: the deck carries the panel (see r6_deck.scad); the
// DSI/PCIe lead routing and the UPS harness bends are unmodelled. The asserts below guard the
// published envelope only.
include <common.scad>

// ---------------------------------------------------------------- host and tray
R6T_W        = HOST_L - 2*HOST_CLR;        // 233.5, Peli 1200 interior less 1.5 mm a side
R6T_L        = HOST_W - 2*HOST_CLR;        // 178.1
R6T_PAD      = 8;                          // tray underside -> host floor (r5's pad height)
R6T_H        = 65;                         // underside -> rim
R6T_FLOOR    = 3;
R6T_WALL     = 2.5;
R6T_R        = 8;                          // outer corner radius

// ---------------------------------------------------------------- display well
R6T_DISP_W   = 189.32;                     // Raspberry Pi Touch Display 2, 7" panel width
R6T_DISP_L   = 120.24;                     // panel height
R6T_DISP_T   = 14.92;                      // glass to the panel's outer M2.5 boss faces
R6T_DISP_CLR = 0.7;                        // well -> display pocket, per side
R6T_WELL_W   = R6T_DISP_W + 2*R6T_DISP_CLR;
R6T_WELL_L   = R6T_DISP_L + 2*R6T_DISP_CLR;
R6T_WELL_X0  = (R6T_W - R6T_WELL_W)/2;
R6T_WELL_Y0  = R6T_L - R6T_WALL - R6T_WELL_L - 4;   // 4 mm in from the far wall; the display sits
                                                // at the FAR end: in the flat-open posture the
                                                // keyboard (lid) is behind the hinge, so the glass
                                                // wants to be the furthest thing from it

// Deck interface: six triangular gussets on the inside walls. Their flat tops sit at
// R6T_SUPPORT_TOP_Z = R6T_H - 17, with an M3 heat-set insert dropped in from above. The deck uses
// short bosses under its screw holes to bridge the 5 mm between its underside (R6T_BOSS_Z) and
// these tops. Entries are [screw x, screw y, inward wall normal x, inward wall normal y] in drawing
// coordinates; r6_deck.scad duplicates the list as R6D_SUPPORTS, so keep them equal.
R6T_BOSS_Z          = R6T_H - 12;          // deck underside
R6T_SUPPORT_TOP_Z   = R6T_H - 17;          // 48: flat top, 17 mm below the tray rim
R6T_SUPPORT_INSET   = 7;                   // insert centre in from the inner wall
R6T_SUPPORT_DEPTH   = 15;                  // flat top depth, wall -> cavity
R6T_SUPPORT_W       = 12;                  // gusset width along the wall
R6T_SUPPORT_EMBED   = 0.6;                 // overlap into the wall for a clean union
R6T_DECK_SUPPORTS = [
    [20, R6T_WALL + R6T_SUPPORT_INSET, 0, 1],
    [200, R6T_WALL + R6T_SUPPORT_INSET, 0, 1],
    [14, R6T_L - R6T_WALL - R6T_SUPPORT_INSET, 0, -1],
    [200, R6T_L - R6T_WALL - R6T_SUPPORT_INSET, 0, -1],
    [R6T_WALL + R6T_SUPPORT_INSET, R6T_L/2, 1, 0],
    [R6T_W - R6T_WALL - R6T_SUPPORT_INSET, R6T_L/2, -1, 0]
];

// Display stack below the glass, for the assert: panel + 15 mm M2.5 extensions (Pi plane at 29) +
// the Duo's 12 mm standoffs + Duo pcb + drive.
R6T_PI_PLANE = 29;
R6T_DUO_STAND = 12;
R6T_DUO_PCB   = 1.6;
R6T_DRIVE     = 4;
R6T_STACK     = R6T_DISP_T + R6T_PI_PLANE + R6T_DUO_STAND + R6T_DUO_PCB + R6T_DRIVE;

// ---------------------------------------------------------------- power band
// The deck body sits at R6T_BOSS_Z over the display well; its six pads land on the wall gussets at
// R6T_SUPPORT_TOP_Z. The power band is not a separate pocket: it is the free floor from the hinge
// wall to the well. The UPS now hangs from the deck underside, so the tray has no UPS keep-out.

// PCH carrier footprint, taken from cad/kicad/r6/PCH/PCH.kicad_pcb as the source of truth:
// 63.05 x 66.05 mm outline (100..163 x 100..166). The tray no longer prints the four short posts;
// the board must be mounted on external standoffs or an insulating carrier.
R6T_PCH_W     = 63.05;
R6T_PCH_X0    = R6T_W - R6T_WALL - R6T_PCH_W;             // 167.95

// Vent grid under the Pi/Duo so the Active Cooler is not breathing against a sealed floor.
R6T_VENT_D   = 4;
R6T_VENT_P   = 11;
R6T_VENT_W   = 85;                        // Pi footprint
R6T_VENT_L   = 56;

// ---------------------------------------------------------------- envelope guards
assert(R6T_PAD + R6T_H <= HOST_BOT - 1,
       str("host ", HOST, ": pad + tray = ", R6T_PAD + R6T_H, " mm, the base is ", HOST_BOT));
// The stack hangs from the glass, which the default deck puts at R6_BASE_GLASS_Z; the tray has to
// leave 4 mm of air over its floor for the drive and the vent grid.
assert(R6T_STACK + R6T_FLOOR + 4 <= R6_BASE_GLASS_Z,
       str("display + Pi + Duo stack is ", R6T_STACK, " mm below the glass at ",
           R6_BASE_GLASS_Z, " mm; that leaves under 4 mm over the ", R6T_FLOOR,
           " mm tray floor - lengthen the extensions' keep-out or lower the deck"));
assert(R6T_PCH_X0 + R6T_PCH_W <= R6T_W - R6T_WALL + 0.05,
       str("PCH is ", R6T_PCH_W, " mm wide; the inner floor is ", R6T_W - 2*R6T_WALL));
// The gussets must fit the 12 mm wall run, hold the insert with plastic around it, and stay clear
// of the PCH footprint.
assert(R6T_SUPPORT_INSET + M3_INS_D/2 + 1 <= R6T_SUPPORT_DEPTH,
       "the M3 insert needs more flat top depth");
assert(R6T_SUPPORT_W >= M3_INS_D + 4,
       "the gusset is too narrow for an M3 insert");
for (s = R6T_DECK_SUPPORTS) {
    assert(s[0] > R6T_WALL + R6T_SUPPORT_W/2
           && s[0] < R6T_W - R6T_WALL - R6T_SUPPORT_W/2,
           str("support at x ", s[0], " runs into a corner or short wall"));
    assert(s[1] > R6T_WALL + R6T_SUPPORT_W/2
           && s[1] < R6T_L - R6T_WALL - R6T_SUPPORT_W/2,
           str("support at y ", s[1], " runs into a corner or long wall"));
}
assert(R6T_SUPPORT_TOP_Z < R6T_BOSS_Z,
       "the support top must sit below the deck underside so its screw has engagement");

// ---------------------------------------------------------------- helpers
// One wall gusset. The screw centre is R6T_SUPPORT_INSET above the inner wall; the triangular
// prism starts inside the wall and widens to a flat top. The insert is cut separately in r6_tray.
module r6t_support(s) {
    wx = s[0] - s[2]*R6T_SUPPORT_INSET;
    wy = s[1] - s[3]*R6T_SUPPORT_INSET;
    ang = atan2(-s[3], s[2]);              // physical inward normal
    translate([wx, R6T_L - wy, R6T_FLOOR])
        rotate([0, 0, ang])
            rotate([90, 0, 0])
                linear_extrude(height=R6T_SUPPORT_W, center=true)
                    polygon([[-R6T_SUPPORT_EMBED, 0],
                             [-R6T_SUPPORT_EMBED, R6T_SUPPORT_TOP_Z - R6T_FLOOR],
                             [R6T_SUPPORT_DEPTH, R6T_SUPPORT_TOP_Z - R6T_FLOOR]]);
}

module r6t_supports()
    for (s = R6T_DECK_SUPPORTS) r6t_support(s);

module r6t_vent_grid() {
    x0 = R6T_W/2 - R6T_VENT_W/2;
    y0 = R6T_WELL_Y0 + R6T_WELL_L/2 - R6T_VENT_L/2;
    nx = floor(R6T_VENT_W/R6T_VENT_P);
    ny = floor(R6T_VENT_L/R6T_VENT_P);
    for (i = [0:nx])
        for (j = [0:ny])
            translate([x0 + i*R6T_VENT_P + (R6T_VENT_W - nx*R6T_VENT_P)/2,
                       R6T_L - (y0 + j*R6T_VENT_P + (R6T_VENT_L - ny*R6T_VENT_P)/2), -1])
                cylinder(d=R6T_VENT_D, h=R6T_FLOOR + 2);
}

// ---------------------------------------------------------------- the part
module r6_tray() {
    difference() {
        union() {
            // shell: floor + walls, square edges so the whole part prints floor-down without support
            difference() {
                linear_extrude(R6T_H) rrect(R6T_W, R6T_L, R6T_R);
                translate([R6T_WALL, R6T_L - R6T_L + R6T_WALL, R6T_FLOOR])
                    linear_extrude(R6T_H)
                        rrect(R6T_W - 2*R6T_WALL, R6T_L - 2*R6T_WALL, R6T_R - R6T_WALL);
            }
            r6t_supports();
        }
        r6t_vent_grid();
        for (s = R6T_DECK_SUPPORTS)
            translate([s[0], R6T_L - s[1], R6T_SUPPORT_TOP_Z - M3_INS_H])
                cylinder(d=M3_INS_D, h=M3_INS_H + 1);
    }
}
