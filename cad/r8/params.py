"""Ktemata R8 - every shared dimension, and the guards that keep them consistent.

Plain Python with no FreeCAD import, so paint.py and the Blender scenes read the same numbers the
geometry in parts.py is built from. Importing this module runs the shared guards; a violated one
raises GuardError and nothing is exported.

Units are mm. Drawing coordinates: x left -> right, y = 0 at the hinge end, z = 0 at a part's
underside. The host is a Peli 1200; KTEMATA_HOST=1400 (export.py --host 1400) selects the larger one.
"""
import math
import os


class GuardError(ValueError):
    """A dimension broke one of the design rules."""


def guard(ok, message):
    if not ok:
        raise GuardError(message)


# ---------------------------------------------------------------- host case
# Peli's published interiors: length, width, lid depth, base depth.
HOSTS = {"1200": (236.5, 181.1, 30.2, 74.4),
         "1400": (300.0, 225.3, 30.0, 101.6)}
HOST = os.environ.get("KTEMATA_HOST", "1200")
guard(HOST in HOSTS, f'unknown host "{HOST}": use one of {", ".join(HOSTS)}')
HOST_L, HOST_W, HOST_LID, HOST_BOT = HOSTS[HOST]
HOST_CLR = 1.5                         # printed part -> host wall, per side

# ---------------------------------------------------------------- fasteners
M25_CLR = 2.8                          # M2.5 clearance hole
M25_CSK = 4.7                          # DIN 7991 M2.5 head
M3_CLR = 3.4                           # M3 clearance hole
M3_CSK = 6.4                           # 90 deg countersink for an M3 countersunk head
M3_LOW_HEAD = 5.0                      # low-head M3, driven from the panel seat
M3_INS_D = 4.2                         # heat-set insert hole: 4.6 OD - 0.4 melt
M3_INS_H = 6.0                         # insert depth: 5.7 mm insert + margin

# ---------------------------------------------------------------- vertical envelope
# Heights are measured from the host floor, so the foam pad counts. The deck has to finish under the
# base rim or the lid lands on the display instead of on its seal.
PAD = 8                                # closed-cell foam under the tray
TRAY_H = 55                            # tray underside -> rim
DECK_Z = TRAY_H - 12                   # 43, deck underside, tray coordinates
BASE_GLASS_Z = DECK_Z + 17.92          # 60.92, default deck's glass, tray coordinates
GLASS_HOST_Z = PAD + BASE_GLASS_Z      # 68.92 above the host floor

# ---------------------------------------------------------------- keyboard lid plate
# The plate carries only the K06. z = 0 is the rear/tape face, z = LID_T the visible front.
LID_W = HOST_L - 2 * HOST_CLR          # 233.5
LID_L = HOST_W - 2 * HOST_CLR          # 178.1
LID_R = 8
LID_T = 15.0                           # 4 mm behind the K06 + its 11 mm body, keys flush
LID_KB_SEAT_Z = 4.0                    # K06 underside above the rear face

# Rii K06: 151 x 59 x 11 (manual, ver 1.2); its corner radius is fitted to the manual's drawing.
KB_BODY = (151, 59, 11)
KB_CORNER = 6.4
KB_CLR = 0.3                           # printed clearance per side
KB_POCKET = (KB_BODY[0] + 2 * KB_CLR, KB_BODY[1] + 2 * KB_CLR)   # 151.6 x 59.6
KB_X0 = (LID_W - KB_POCKET[0]) / 2
KB_Y0 = LID_L - 16 - KB_POCKET[1]
# The K06 rests on a ledge along each long wall, over the straight run only. Its 45 degree underside
# prints without support when the front is on the bed.
KB_SEAT = 2.5                          # ledge width
KB_SEAT_X0 = KB_X0 + KB_CORNER
KB_SEAT_X1 = KB_X0 + KB_POCKET[0] - KB_CORNER
KB_LEDGE_OVERLAP = 0.8                 # ledge -> wall overlap for a clean union
KB_LEDGE_LIP = 0.05                    # square edge left at the ledge's tip

CLOSED_CLEAR = HOST_BOT + HOST_LID - LID_T - GLASS_HOST_Z

guard(GLASS_HOST_Z <= HOST_BOT - 1,
      f"host {HOST}: deck top at {GLASS_HOST_Z} mm is above the {HOST_BOT} mm base interior: "
      "shorten the tray")
guard(LID_KB_SEAT_Z + KB_BODY[2] == LID_T,
      "the keyboard seat + body must equal the plate's visible front")
guard(LID_T + 4 <= HOST_LID,
      f"host {HOST}: lid plate + service clearance needs {LID_T + 4} mm, the lid is {HOST_LID}")
guard(CLOSED_CLEAR >= 5,
      f"host {HOST}: only {CLOSED_CLEAR} mm between the keyboard face and the display glass")

# ---------------------------------------------------------------- tray
TRAY_W = HOST_L - 2 * HOST_CLR         # 233.5
TRAY_L = HOST_W - 2 * HOST_CLR         # 178.1
TRAY_FLOOR = 3
TRAY_WALL = 2.5
TRAY_R = 8                             # outer corner radius

# Display well: Touch Display 2, 7" plus clearance, 4 mm in from the far wall. In the flat-open
# posture the keyboard is behind the hinge, so the glass wants to be the furthest thing from it.
WELL_CLR = 0.7
WELL_L = 120.24 + 2 * WELL_CLR
WELL_Y0 = TRAY_L - TRAY_WALL - WELL_L - 4

# Deck interface: six triangular gussets on the inside walls, each with an M3 insert in its flat top.
# Entries are (screw x, screw y, inward wall normal x, inward wall normal y), drawing coordinates.
SUPPORT_TOP_Z = TRAY_H - 17            # 38, flat top
SUPPORT_INSET = 7                      # insert centre in from the inner wall
SUPPORT_DEPTH = 15                     # flat top, wall -> cavity
SUPPORT_W = 12                         # along the wall
SUPPORT_EMBED = 0.6                    # overlap into the wall for a clean union
TRAY_SUPPORTS = (
    (20, TRAY_WALL + SUPPORT_INSET, 0, 1),
    (200, TRAY_WALL + SUPPORT_INSET, 0, 1),
    (14, TRAY_L - TRAY_WALL - SUPPORT_INSET, 0, -1),
    (200, TRAY_L - TRAY_WALL - SUPPORT_INSET, 0, -1),
    (TRAY_WALL + SUPPORT_INSET, TRAY_L / 2, 1, 0),
    (TRAY_W - TRAY_WALL - SUPPORT_INSET, TRAY_L / 2, -1, 0),
)

# Vent grid under the Pi/Duo so the Active Cooler is not breathing against a sealed floor.
VENT_D = 4
VENT_P = 11
VENT_W = 85                            # Pi footprint
VENT_L = 56

# Below the glass: Pi plane (panel + 15 mm extensions), the Duo's standoffs, its pcb and a drive.
DISPLAY_STACK = 29 + 12 + 1.6 + 4

guard(PAD + TRAY_H <= HOST_BOT - 1,
      f"host {HOST}: pad + tray = {PAD + TRAY_H} mm, the base is {HOST_BOT}")
guard(DISPLAY_STACK + TRAY_FLOOR + 4 <= BASE_GLASS_Z,
      f"the display + Pi + Duo stack is {DISPLAY_STACK} mm below the glass at {BASE_GLASS_Z} mm; "
      f"that leaves under 4 mm over the {TRAY_FLOOR} mm tray floor")
guard(SUPPORT_INSET + M3_INS_D / 2 + 1 <= SUPPORT_DEPTH,
      "the M3 insert needs more flat top depth")
guard(SUPPORT_W >= M3_INS_D + 4, "the gusset is too narrow for an M3 insert")
for _x, _y, _nx, _ny in TRAY_SUPPORTS:
    guard(TRAY_WALL + SUPPORT_W / 2 < _x < TRAY_W - TRAY_WALL - SUPPORT_W / 2,
          f"support at x {_x} runs into a corner or short wall")
    guard(TRAY_WALL + SUPPORT_W / 2 < _y < TRAY_L - TRAY_WALL - SUPPORT_W / 2,
          f"support at y {_y} runs into a corner or long wall")
guard(SUPPORT_TOP_Z < DECK_Z,
      "the support top must sit below the deck underside so its screw has engagement")

# ---------------------------------------------------------------- deck, common to every panel
# Deck-local coordinates: y = 0 at the hinge edge, z = 0 at the plate's underside; the support pads
# and UPS bosses project below it.
DECK_TRAY_X0 = 2.5                     # tray inner wall
DECK_TRAY_Y0 = 2.5
DECK_CLR = 0.3                         # deck -> tray wall, per side
DECK_W = 228.5 - 2 * DECK_CLR          # 227.9
DECK_L = 173.1 - 2 * DECK_CLR          # 172.5
DECK_R = 5.2                           # tray inner corner 5.5 less the clearance
DECK_BASE = 3                          # material under the panel
DECK_OFF_X = DECK_TRAY_X0 + DECK_CLR   # deck-local -> tray coordinates
DECK_OFF_Y = DECK_TRAY_Y0 + DECK_CLR

# The tray's gusset screws in tray coordinates; equal to TRAY_SUPPORTS on the 1200, guarded below.
DECK_SUPPORTS = ((20, 9.5), (200, 9.5), (14, 168.6), (200, 168.6), (9.5, 89.05), (224, 89.05))
DECK_PAD_DROP = 5                      # deck underside -> gusset top
DECK_PAD_D = 10

# Charge jack and switch: both nuts sit on top in an 8 mm recess; the plate below stays thick.
JACK = (40, 25)
JACK_D = 8.2                           # DC5521 panel jack
SWITCH = (120, 25)
SWITCH_D = 10.2                        # latching switch
RECESS_D = 25                          # nut recess diameter
RECESS_T = 8                           # nut recess depth

# Guarded opening for a 40 mm fan. The bars run the full plate thickness, so they grow from the bed.
FAN_D = 38
FAN_HOLE_SP = 32
FAN_SCREW_D = 3.4
GRILLE_BARS = 7
GRILLE_BAR = 1.4
GRILLE_EMBED = 1.5

# Waveshare UPS Module 3S, upside down under the hinge strip. Three of its four holes are used; the
# fourth lands over the floor opening.
UPS_W = 60
UPS_L = 93
UPS_H = 21.1
UPS_X0 = 28
UPS_Y0 = 2
UPS_BOSS_D = 8
UPS_STANDOFF = 4
UPS_HOLES = ((35, 5.5), (81, 5.5), (35, 91.5))

if HOST == "1200":                     # the deck is cut for this tray only
    guard(all(math.dist(t[:2], d) < 1e-6 for t, d in zip(TRAY_SUPPORTS, DECK_SUPPORTS)),
          "TRAY_SUPPORTS and DECK_SUPPORTS have drifted apart")
guard(UPS_STANDOFF + UPS_H < DECK_Z - 3, "the under-deck UPS hangs below the tray floor")
guard(JACK[1] - RECESS_D / 2 > 2 and SWITCH[1] - RECESS_D / 2 > 2,
      "a connector recess would break out of the deck's hinge edge")
guard(abs(JACK[0] - SWITCH[0]) > RECESS_D + 2, "the jack and switch recesses touch")


def deck_screws():
    """The six deck screws in deck-local coordinates."""
    return [(x - DECK_OFF_X, y - DECK_OFF_Y) for x, y in DECK_SUPPORTS]


def edge_dist(x, y, box):
    """Distance from a point to a box (x0, y0, x1, y1); 0 inside it."""
    x0, y0, x1, y1 = box
    return math.hypot(max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1))


def in_box(x, y, box):
    return box[0] < x < box[2] and box[1] < y < box[3]


def guard_deck_common(fan_c, pocket_y0):
    """Rules every deck shares: pads, UPS envelope, fan opening and connector recesses."""
    for bx, by in deck_screws():
        guard(DECK_PAD_D / 2 < bx < DECK_W - DECK_PAD_D / 2
              and DECK_PAD_D / 2 < by < DECK_L - DECK_PAD_D / 2,
              "a support pad would break out of the deck edge")
        guard(not in_box(bx, by, (UPS_X0 - 8, UPS_Y0 - 8, UPS_X0 + UPS_W + 8, UPS_Y0 + UPS_L + 8)),
              "a wall gusset runs into the under-deck UPS envelope")
    guard(fan_c[1] - FAN_D / 2 > 2 and fan_c[1] + FAN_D / 2 + 2 <= pocket_y0,
          "the fan opening must leave material at the hinge edge and the panel pocket")
    guard(fan_c[0] - FAN_D / 2 > 2 and fan_c[0] + FAN_D / 2 < DECK_W - 2,
          "the fan opening runs into the deck's side edge")
    for c in (JACK, SWITCH):
        guard(math.dist(fan_c, c) > FAN_D / 2 + RECESS_D / 2 + 2,
              "the fan opening runs into a connector recess")


# ---------------------------------------------------------------- Touch Display 2 decks
# The panel hangs on its own four M2.5 bosses. The pocket floor is opened to a seat ring that holds
# the boss seats; the opening passes the Pi's standoff extensions and both ribbon tails. Panels lie
# with their long axis along x and their connector edge at the deck's right end.
TD2_PANEL_R = 5
TD2_POCKET_CLR = 0.35                  # per side
TD2_TAB_D = 11                         # seat disc kept in the opening around each boss
TD2_ARM_W = 4                          # bar that carries a seat disc to the pocket edge
TD2_FAR = 3.5                          # pocket -> the deck's far edge
TD2_FAN_C = (80, 25)                   # in line with the jack and switch


class TD2:
    """One Touch Display 2 size and the deck layout that follows from it.

    boss_in is the boss inset from the panel's x and y edges; seat is the seat-ring width
    (left, top, right, bottom) inside the pocket.
    """

    def __init__(self, w, h, depth, boss_in, seat):
        self.w, self.h, self.depth = w, h, depth
        self.t = DECK_BASE + depth     # glass flush with the visible top
        self.pw, self.ph = w + 2 * TD2_POCKET_CLR, h + 2 * TD2_POCKET_CLR
        self.px = (DECK_W - self.pw) / 2
        self.py = DECK_L - TD2_FAR - self.ph
        self.pr = TD2_PANEL_R + TD2_POCKET_CLR
        self.pocket = (self.px, self.py, self.px + self.pw, self.py + self.ph)
        self.void = (self.px + seat[0], self.py + seat[1],
                     self.px + self.pw - seat[2], self.py + self.ph - seat[3])
        self.void_r = max(0, self.pr - min(seat))
        x0, y0 = self.px + TD2_POCKET_CLR, self.py + TD2_POCKET_CLR
        self.panel_x0, self.panel_y0 = x0, y0
        self.tabs = [(x, y) for y in (y0 + boss_in[1], y0 + h - boss_in[1])
                     for x in (x0 + boss_in[0], x0 + w - boss_in[0])]

    def check(self):
        px0, py0, px1, py1 = self.pocket
        vx0, vy0, vx1, vy1 = self.void
        guard(py0 > 3 and DECK_L - py1 >= TD2_FAR - 1e-9,
              "the panel pocket breaks out of the deck's hinge or far edge")
        guard(px0 > 3 and DECK_W - px1 > 3, "the panel pocket breaks out of the deck's side")
        guard(vx1 > vx0 and vy1 > vy0, "the seat ring leaves no opening")
        guard_deck_common(TD2_FAN_C, py0)
        r = TD2_TAB_D / 2
        for x, y in self.tabs:
            guard(px0 + 0.5 < x - r and x + r < px1 - 0.5 and py0 + 0.5 < y - r and y + r < py1 - 0.5,
                  "a panel boss seat would break out of the pocket")
        # The Pi's 49 x 58 pattern is centred on the panel; its extensions pass the opening.
        cx, cy = (px0 + px1) / 2, (py0 + py1) / 2
        guard(vx0 < cx - 24.5 - 5 and cx + 24.5 + 5 < vx1 and vy0 < cy - 29 - 5 and cy + 29 + 5 < vy1,
              "a Pi standoff extension would land on the pocket floor")
        for x, y in UPS_HOLES:
            guard(edge_dist(x, y, self.void) > UPS_BOSS_D / 2 + 0.5,
                  "a UPS boss would lose the pocket floor above it")
        for x, y in deck_screws():
            if in_box(x, y, self.pocket):
                h = M3_LOW_HEAD / 2
                guard(edge_dist(x, y, self.void) > h + 0.5,
                      "the hidden low-head screw misses the seat ring")
                guard(px0 < x - h and x + h < px1 and py0 < y - h and y + h < py1,
                      "the hidden low-head screw breaks out of the panel pocket")
            else:
                guard(edge_dist(x, y, self.pocket) > M3_CSK / 2 + 1,
                      "a deck support screw or its head would land in the panel pocket")
            guard(edge_dist(x, y, self.void) > 0,
                  "a support pad would sit under the floor opening")
        top = PAD + DECK_Z + self.t
        guard(top <= HOST_BOT - 1,
              f"the deck's top face is at {top} mm above the host floor, the base is {HOST_BOT}")
        guard(HOST_BOT + HOST_LID - LID_T - top >= 5,
              "not enough closed-case clearance over the glass for the keyboard lid")


# Pi mechanical drawings. 7": bosses 140 x 70.71. The left seat is 23 mm so the UPS boss at (35, 91.5)
# keeps its floor. 5": bosses 103.7 x 51.
TD2_7IN = TD2(189.32, 120.24, 14.92, (24.66, 24.765), (23, 7, 7, 7))
TD2_5IN = TD2(143.4, 91.46, 15.9, (19.85, 20.23), (7, 7, 7, 7))
guard(abs(DECK_Z + TD2_7IN.t - BASE_GLASS_Z) < 1e-9,
      "the default deck's glass plane and BASE_GLASS_Z have drifted apart")

# The one-piece deck would need support under its pads and bosses, so it is cut at the pocket floor:
# two parts that each print on a flat face and glue together. The cut sits 0.01 mm above the floor so
# it is not coincident with it.
SPLIT_Z = DECK_BASE + 0.01

# ---------------------------------------------------------------- Waveshare 7inch DSI LCD (C) deck
# The superseded panel: 10.5 mm deep, held by four M3 inserts in its rear skin.
WS_T = 13.5                            # underside -> visible top
WS_PANEL = (192.96, 110.76)
WS_PANEL_T = 10.5
WS_PANEL_CLR = 0.35
WS_PANEL_C = (116.75 - DECK_OFF_X, 115.52 - DECK_OFF_Y)
WS_PANEL_X0 = WS_PANEL_C[0] - WS_PANEL[0] / 2
WS_PANEL_Y0 = WS_PANEL_C[1] - WS_PANEL[1] / 2
WS_INSERTS = ((34.42, 31.58), (160.67, 31.58), (34.42, 97.07), (160.67, 97.07))   # panel-relative
WS_POCKET_W = WS_PANEL[0] + 2 * WS_PANEL_CLR
WS_POCKET_H = WS_PANEL[1] + 2 * WS_PANEL_CLR
WS_POCKET_R = 8 + WS_PANEL_CLR
WS_POCKET = (WS_PANEL_C[0] - WS_POCKET_W / 2, WS_PANEL_C[1] - WS_POCKET_H / 2,
             WS_PANEL_C[0] + WS_POCKET_W / 2, WS_PANEL_C[1] + WS_POCKET_H / 2)
WS_OPEN = (60, 60, DECK_W - 60, DECK_L - 10)    # through-opening; leaves the deck as a frame
WS_SLOT = (WS_PANEL_C[0] - 17, 58, WS_PANEL_C[0] + 17, 64)    # panel leads, hinge edge
WS_FAN_C = (80, 28.5)


def check_waveshare():
    px0, py0, px1, py1 = WS_POCKET
    ox0, oy0, ox1, oy1 = WS_OPEN
    guard(px0 > M3_CSK / 2 + 3, "no room between the panel pocket and the deck's side for a screw head")
    guard(DECK_L - py1 > 3, "the panel pocket reaches the deck's far edge")
    guard(py0 > RECESS_D + 15, "the hinge strip is too short for the connector recesses")
    guard(ox0 > px0 + 1 and ox1 < px1 - 1 and oy0 > py0 + 1 and oy1 < py1 - 1,
          "the through-opening must stay inside the display pocket")
    m = M3_CLR / 2 + 1
    for x, y in WS_INSERTS:
        guard(m < x < WS_PANEL[0] - m and m < y < WS_PANEL[1] - m,
              "a panel fixing screw would break out of the pocket floor")
        guard(not in_box(WS_PANEL_X0 + x, WS_PANEL_Y0 + y, WS_OPEN),
              "a panel fixing insert would fall inside the through-opening")
    guard(WS_SLOT[1] > py0 and WS_SLOT[3] < py1, "the panel lead slot must stay under the panel")
    guard_deck_common(WS_FAN_C, py0)
    for x, y in deck_screws():
        if in_box(x, y, WS_POCKET):
            guard(y - M3_LOW_HEAD / 2 > oy1, "the hidden support head reaches the through-opening")
            guard(y + M3_LOW_HEAD / 2 < py1, "the hidden support head breaks out of the pocket")
        else:
            guard(edge_dist(x, y, WS_POCKET) > M3_CSK / 2 + 1,
                  "a deck support screw or its head would land in the panel pocket")
            guard(edge_dist(x, y, WS_OPEN) > M3_CSK / 2 + 1,
                  "a deck support screw would land in the through-opening")


# ---------------------------------------------------------------- paint
def paint_probe():
    """The visible geometry paint.py and stencil_stl.py draw on, in cassette coordinates."""
    p = TD2_7IN
    vals = {
        "P_W": LID_W, "P_L": LID_L, "P_COVER_R": LID_R,
        "P_DECK_W": DECK_W, "P_DECK_L": DECK_L, "P_DECK_X0": DECK_OFF_X, "P_DECK_Y0": DECK_OFF_Y,
        "P_DECK_R": DECK_R, "P_DECK_T": p.t,
        # lid: the keyboard opening is its only aperture
        "P_KB_X0": KB_X0, "P_KB_Y0": KB_Y0, "P_KB_W": KB_POCKET[0], "P_KB_H": KB_POCKET[1],
        "P_KB_R": KB_CORNER + KB_CLR,
        # deck: display, paint clearance and border round it, lit area
        "P_C_GAP": 1.0, "P_C_FRAME": 7,
        "P_PANEL_X": DECK_OFF_X + p.panel_x0, "P_PANEL_Y": DECK_OFF_Y + p.panel_y0,
        "P_DISP_W": p.w, "P_DISP_H": p.h, "P_DISP_R": TD2_PANEL_R,
        "P_ACTIVE_W": 154.56, "P_ACTIVE_H": 86.94,
        # deck controls
        "P_BTN_X": DECK_OFF_X + SWITCH[0], "P_BTN_Y": DECK_OFF_Y + SWITCH[1],
        "P_BTN_D": SWITCH_D, "P_BTN_BODY": SWITCH_D,
        "P_CHG_X": DECK_OFF_X + JACK[0], "P_CHG_Y": DECK_OFF_Y + JACK[1],
        "P_CHG_D": JACK_D, "P_CHG_NUT_D": RECESS_D,
        "P_FAN_X": DECK_OFF_X + TD2_FAN_C[0], "P_FAN_Y": DECK_OFF_Y + TD2_FAN_C[1],
        "P_FAN_D": FAN_D, "P_FAN_BARS": GRILLE_BARS, "P_FAN_BAR": GRILLE_BAR,
        "P_NS": len(DECK_SUPPORTS),
    }
    for i, (x, y) in enumerate(DECK_SUPPORTS):
        vals[f"P_S{i}"], vals[f"P_S{i}Y"] = x, y
    # The sheets print these numbers, so drop binary noise such as 227.90000000000001.
    return {k: round(v, 6) for k, v in vals.items()}
