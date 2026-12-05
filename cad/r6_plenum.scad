// Ktemata R6 - plenum spacer (the tray's air inlet, replacing the 8 mm foam pad)
//
// The tray's Ø5 floor grid sits over the Active Cooler's intake, but the foam pad under the tray
// closes it. This part is the pad's replacement: an 8 mm open frame that lets room air enter at the
// FAR end (opposite the deck's fan), spread under the tray floor and rise through the grid.
//
// Open top and bottom: the tray floor closes the top, the host floor the bottom, so the part is a
// frame rather than a box. Five top-open notches in the far short wall are the inlet; the rest of
// the perimeter wall is solid and holds the tray floor. Four posts carry the floor over the span.
//
// Coordinates: x left->right, y = 0 at the hinge end, z = 0 on the host floor, rising.
// PRINT AS MODELLED: bottom on the bed, walls and posts upward. The notches are open at the top,
// so no bridge or support is needed.
include <common.scad>

R6P_W        = HOST_L - 2*HOST_CLR;        // 233.5, the tray's outer footprint
R6P_L        = HOST_W - 2*HOST_CLR;        // 178.1
R6P_H        = 8;                          // = R6T_PAD; the foam pad it replaces
R6P_WALL     = 3;
R6P_R        = 8;
R6P_RIM_T    = 1.2;                        // bottom rim: bed adhesion and a flat foot
R6P_RIM_W    = 5;

// Four posts carry the tray floor; all sit outside the tray's grid footprint, so they do not
// obstruct the cooler's intake. Each is tied to the nearest side wall (x = 0 or x = R6P_W) by a
// short rib, so the part prints as one connected solid. Entries are [x, y] with y = 0 at the hinge.
R6P_POST_D   = 10;
R6P_RIB_W    = 3;
R6P_POSTS    = [[45, 55], [188, 55], [45, 150], [188, 150]];

// Inlet: five top-open notches in the far short wall, away from the deck fan. A top-open notch
// prints without a bridge; the tray floor forms its roof once fitted.
R6P_NOTCH_N     = 5;
R6P_NOTCH_W     = 30;
R6P_NOTCH_H     = 5;
R6P_NOTCH_PITCH = 37.5;

// r6_tray's Ø5 grid footprint, duplicated so the post clearance is checked. Keep equal to
// R6T_W/2 - R6T_VENT_W/2 .. + and the well centre ± R6T_VENT_L/2 in r6_tray.scad.
R6P_GRID = [74.25, 88.22, 159.25, 144.22];

assert(R6P_H == 8,
       "the plenum height is tied to R6T_PAD; change both or the tray stack moves");
assert(R6P_WALL*2 < R6P_W && R6P_WALL*2 < R6P_L,
       "the plenum walls leave no interior");
assert(R6P_NOTCH_H < R6P_H - R6P_RIM_T,
       "the inlet notch reaches the bottom rim");
for (p = R6P_POSTS) {
    assert(p[0] > R6P_WALL + R6P_POST_D/2 && p[0] < R6P_W - R6P_WALL - R6P_POST_D/2
           && p[1] > R6P_WALL + R6P_POST_D/2 && p[1] < R6P_L - R6P_WALL - R6P_POST_D/2,
           "a plenum post runs into the perimeter wall");
    assert(p[0] + R6P_POST_D/2 < R6P_GRID[0] || p[0] - R6P_POST_D/2 > R6P_GRID[2]
           || p[1] + R6P_POST_D/2 < R6P_GRID[1] || p[1] - R6P_POST_D/2 > R6P_GRID[3],
           "a plenum post sits under the tray's inlet grid");
}
for (i = [0:R6P_NOTCH_N-1]) {
    x = R6P_W/2 + (i - (R6P_NOTCH_N-1)/2) * R6P_NOTCH_PITCH;
    assert(x - R6P_NOTCH_W/2 > R6P_R + 4 && x + R6P_NOTCH_W/2 < R6P_W - R6P_R - 4,
           "an inlet notch runs into a corner radius");
}

module r6p_frame() difference() {
    linear_extrude(R6P_H) rrect(R6P_W, R6P_L, R6P_R);
    translate([R6P_WALL, R6P_WALL, -1])
        linear_extrude(R6P_H + 2)
            rrect(R6P_W - 2*R6P_WALL, R6P_L - 2*R6P_WALL, R6P_R - R6P_WALL);
}

module r6p_rim() difference() {
    linear_extrude(R6P_RIM_T) rrect(R6P_W, R6P_L, R6P_R);
    translate([R6P_RIM_W, R6P_RIM_W, -1])
        linear_extrude(R6P_RIM_T + 2)
            rrect(R6P_W - 2*R6P_RIM_W, R6P_L - 2*R6P_RIM_W, R6P_R - R6P_RIM_W);
}

module r6p_posts()
    for (p = R6P_POSTS) translate([p[0], p[1], 0]) cylinder(d=R6P_POST_D, h=R6P_H);

// A short rib from each post to the nearer side wall. The ribs stop outside the grid footprint,
// so the flow from the far notches to the centre stays open.
module r6p_ribs()
    for (p = R6P_POSTS) {
        x0 = p[0] < R6P_W/2 ? 0 : p[0];
        x1 = p[0] < R6P_W/2 ? p[0] : R6P_W;
        translate([x0, p[1] - R6P_RIB_W/2, 0])
            cube([x1 - x0, R6P_RIB_W, R6P_H]);
    }

module r6p_notches()
    for (i = [0:R6P_NOTCH_N-1]) {
        x = R6P_W/2 + (i - (R6P_NOTCH_N-1)/2) * R6P_NOTCH_PITCH;
        translate([x - R6P_NOTCH_W/2, R6P_L - R6P_WALL - 0.1, R6P_H - R6P_NOTCH_H])
            cube([R6P_NOTCH_W, R6P_WALL + 0.2, R6P_NOTCH_H + 1]);
    }

module r6_plenum() difference() {
    union() {
        r6p_frame();
        r6p_rim();
        r6p_posts();
        r6p_ribs();
    }
    r6p_notches();
}

if (is_undef(ASSEMBLY)) r6_plenum();
