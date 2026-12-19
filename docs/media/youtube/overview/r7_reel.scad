// Ktemata R7 - animated reel for the overview video (turntable, lid opens, cassette explodes).
//   openscad --animate 360 --imgsize=1920,1080 -o frame.png r7_reel.scad
// render_reel.py drives this; $t runs 0..1 over the clip. The parts are the real R7 modules,
// placed in host coordinates (z = 0 the Peli floor, y = 0 the hinge end); the display panel and
// the K06 are plain stand-ins, like the R5 assembly's components.
ASSEMBLY = true;
include <../../../../cad/common.scad>
include <../../../../cad/r7_tray.scad>
include <../../../../cad/r7_deck.scad>
use <../../../../cad/r7_lid_plate.scad>

$fn = 48;

// ---- palette: the plates' amber / khaki / sand on dark grey -----------------------------------
C_TRAY  = "#8a7a5a";   // khaki
C_DECK  = "#d9a441";   // amber
C_LID   = "#c9b48a";   // sand
C_GLASS = "#15171a";
C_KEYS  = "#2b2d31";

// ---- timeline -------------------------------------------------------------------------------
T = is_undef(T) ? $t : T;                          // -D T=0.4 for a still
function clamp(x) = min(1, max(0, x));
function ease(x) = let(c = clamp(x)) c * c * (3 - 2 * c);   // smoothstep
function ramp(a, b) = ease((T - a) / (b - a));

SPIN    = 360 * T;                                 // one turn over the clip
LID_A   = 180 - 100 * ramp(0.04, 0.22);            // closed (180) -> open (80 deg from the base)
EXPLODE = ramp(0.30, 0.52) - ramp(0.80, 0.97);     // out, hold, back in

// ---- placement --------------------------------------------------------------------------------
TRAY_Z  = R7_PAD;
DECK_X  = R7V_TRAY_X0 + R7V_CLR;
DECK_Z  = TRAY_Z + R7_DECK_Z + 95 * EXPLODE;
P       = R7V_SPEC_TD2_7IN;
GLASS_Z = DECK_Z + R7V_BASE + P[2] - 2 + 45 * EXPLODE;   // panel rises out of its seat
HINGE_Z = HOST_BOT;                                     // Peli hinge on the seal line

module panel() color(C_GLASS)
    translate([DECK_X + (R7V_W - P[0]) / 2,
               DECK_X + R7V_L - R7V_FAR - R7V_POCKET_CLR - P[1], GLASS_Z])
        linear_extrude(2) rrect(P[0], P[1], 4);

// Lid: the plate front-up, mirrored and set HOST_LID under the pivot, so a rotation about the
// hinge (x axis, y = 0, seal height) carries it from closed (180: rear on the lid ceiling, front
// facing down onto the deck) to open (front facing the viewer at +y).
module lid() translate([0, 0, HINGE_Z]) rotate([-LID_A, 0, 0]) translate([0, 0, -HOST_LID])
    mirror([0, 1, 0]) {
    color(C_LID) r7_lid_plate();
    color(C_KEYS) translate([R5_KB_X0 + R5_KB_CLR,
                             R7_LID_L - R5_KB_Y0 - R5_KB_POCKET[1] + R5_KB_CLR, R7_LID_KB_SEAT_Z])
        linear_extrude(KB_BODY[2] - 0.2) rrect(KB_BODY[0], KB_BODY[1], R5_KB_CORNER);
}

module scene() {
    color(C_TRAY) translate([0, 0, TRAY_Z]) r7_tray();
    color(C_DECK) translate([DECK_X, DECK_X, DECK_Z]) r7_deck();
    panel();
    lid();
}

// spin about the tray centre, which sits on the origin so a fixed camera stays on it
rotate([0, 0, SPIN]) translate([-R7T_W / 2, -R7T_L / 2, 0]) scene();
