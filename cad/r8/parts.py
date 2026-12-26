"""Ktemata R8 - the printed parts as FreeCAD solids. Runs inside FreeCAD (see build.py).

Every part is a function returning a Part shape in its modelled orientation; PARTS adds the rotation
that puts it on the print bed. Dimensions live in params.py.
"""
import math

import FreeCAD
import Part

from . import params as P

V = FreeCAD.Vector
X, Z = V(1, 0, 0), V(0, 0, 1)
OVER = 1                               # over-cut past a face, for clean booleans


# ---------------------------------------------------------------- helpers
def rrect(x, y, w, h, r=0):
    """A w x h face with its corner at (x, y) and corner radius r."""
    if r <= 0:
        return Part.makePlane(w, h, V(x, y, 0))
    x1, y1, k = x + w, y + h, r * (1 - math.sqrt(0.5))
    # straight edge start, straight edge end, then the middle of the corner arc that follows
    runs = [(V(x + r, y), V(x1 - r, y), V(x1 - k, y + k)),
            (V(x1, y + r), V(x1, y1 - r), V(x1 - k, y1 - k)),
            (V(x1 - r, y1), V(x + r, y1), V(x + k, y1 - k)),
            (V(x, y1 - r), V(x, y + r), V(x + k, y + k))]
    edges = []
    for i, (a, b, mid) in enumerate(runs):
        if a.distanceToPoint(b) > 1e-7:
            edges.append(Part.makeLine(a, b))
        edges.append(Part.Arc(b, mid, runs[(i + 1) % 4][0]).toShape())
    return Part.Face(Part.Wire(edges))


def disc(x, y, d):
    return Part.Face(Part.Wire(Part.makeCircle(d / 2, V(x, y, 0))))


def prism(face, z, h):
    return face.translated(V(0, 0, z)).extrude(V(0, 0, h))


def box(x0, y0, x1, y1, z, h):
    return Part.makeBox(x1 - x0, y1 - y0, h, V(x0, y0, z))


def cyl(x, y, z, d, h):
    return Part.makeCylinder(d / 2, h, V(x, y, z))


def cone(x, y, z, d1, d2, h):
    return Part.makeCone(d1 / 2, d2 / 2, h, V(x, y, z))


def csk_up(x, y, z, head, extra):
    """90 degree M3 countersink opening upward at z."""
    h = (head - P.M3_CLR) / 2
    return cone(x, y, z - h - 0.02, P.M3_CLR, head + extra, h + 0.03)


# ---------------------------------------------------------------- tray
def tray():
    """Cassette floor and walls. Prints floor down: walls and gussets grow upward, no support.

    Modelled with y = 0 at the hinge, like the decks, so the two share one screw pattern.
    """
    w, l, wall, floor = P.TRAY_W, P.TRAY_L, P.TRAY_WALL, P.TRAY_FLOOR
    shell = prism(rrect(0, 0, w, l, P.TRAY_R), 0, P.TRAY_H).cut(
        prism(rrect(wall, wall, w - 2 * wall, l - 2 * wall, P.TRAY_R - wall), floor, P.TRAY_H))

    gussets, cuts = [], []
    top = P.SUPPORT_TOP_Z - floor
    for sx, sy, nx, ny in P.TRAY_SUPPORTS:
        # Triangular prism: starts inside the wall and widens to a flat top.
        profile = Part.Face(Part.makePolygon([
            V(-P.SUPPORT_EMBED, -P.SUPPORT_W / 2, 0), V(-P.SUPPORT_EMBED, -P.SUPPORT_W / 2, top),
            V(P.SUPPORT_DEPTH, -P.SUPPORT_W / 2, top), V(-P.SUPPORT_EMBED, -P.SUPPORT_W / 2, 0)]))
        g = profile.extrude(V(0, P.SUPPORT_W, 0))
        g.rotate(V(), Z, math.degrees(math.atan2(ny, nx)))
        g.translate(V(sx - nx * P.SUPPORT_INSET, sy - ny * P.SUPPORT_INSET, floor))
        gussets.append(g)
        cuts.append(cyl(sx, sy, P.SUPPORT_TOP_Z - P.M3_INS_H, P.M3_INS_D, P.M3_INS_H + OVER))

    # Vent grid through the floor, centred under the Pi's footprint.
    nx, ny = int(P.VENT_W // P.VENT_P), int(P.VENT_L // P.VENT_P)
    cx, cy = w / 2, P.WELL_Y0 + P.WELL_L / 2
    for i in range(nx + 1):
        for j in range(ny + 1):
            cuts.append(cyl(cx + (i - nx / 2) * P.VENT_P, cy + (j - ny / 2) * P.VENT_P,
                            -OVER, P.VENT_D, floor + 2 * OVER))
    return shell.fuse(gussets).cut(cuts)


# ---------------------------------------------------------------- lid plate
def lid_plate():
    """Host-lid keyboard plate: a solid slab, the K06 opening and its two seat ledges."""
    x0, y0 = P.KB_X0, P.LID_L - P.KB_Y0 - P.KB_POCKET[1]
    y1 = y0 + P.KB_POCKET[1]
    plate = rrect(0, 0, P.LID_W, P.LID_L, P.LID_R).cut(
        rrect(x0, y0, *P.KB_POCKET, P.KB_CORNER + P.KB_CLR))
    slab = prism(plate, 0, P.LID_T)

    # Ledge section, d measured from the opening's edge into the opening.
    seat, lip, z1 = P.KB_SEAT, P.KB_LEDGE_LIP, P.LID_KB_SEAT_Z
    z0 = z1 - seat
    section = [(-P.KB_LEDGE_OVERLAP, z0), (lip, z0), (seat, z1 - lip), (seat, z1),
               (-P.KB_LEDGE_OVERLAP, z1)]
    ledges = []
    for edge, s in ((y0, 1), (y1, -1)):
        pts = [V(P.KB_SEAT_X0, edge + s * d, z) for d, z in section]
        ledges.append(Part.Face(Part.makePolygon(pts + pts[:1])).extrude(
            V(P.KB_SEAT_X1 - P.KB_SEAT_X0, 0, 0)))
    return slab.fuse(ledges)


# ---------------------------------------------------------------- decks
def deck_blank(t):
    """The plate with its six gusset pads and three UPS bosses."""
    pads = [cyl(x, y, -P.DECK_PAD_DROP, P.DECK_PAD_D, P.DECK_PAD_DROP + 0.01)
            for x, y in P.deck_screws()]
    bosses = [cyl(x, y, -P.UPS_STANDOFF, P.UPS_BOSS_D, P.UPS_STANDOFF + 0.01)
              for x, y in P.UPS_HOLES]
    return prism(rrect(0, 0, P.DECK_W, P.DECK_L, P.DECK_R), 0, t).fuse(pads + bosses)


def deck_cuts(t, pocket, fan_c, csk_extra):
    """Cuts every deck shares: tray screws, UPS inserts, jack, switch and fan opening."""
    cuts = []
    for x, y in P.deck_screws():
        # A screw under the panel is a low-head M3 driven from the pocket floor.
        hidden = P.in_box(x, y, pocket)
        top = P.DECK_BASE if hidden else t
        cuts.append(cyl(x, y, -P.DECK_PAD_DROP - OVER, P.M3_CLR, top + P.DECK_PAD_DROP + 2 * OVER))
        cuts.append(csk_up(x, y, top, P.M3_LOW_HEAD if hidden else P.M3_CSK, csk_extra))
    for x, y in P.UPS_HOLES:
        cuts.append(cyl(x, y, -P.UPS_STANDOFF, P.M3_INS_D, P.M3_INS_H + 0.1))
    for (x, y), d in ((P.JACK, P.JACK_D), (P.SWITCH, P.SWITCH_D)):
        cuts.append(cyl(x, y, t - P.RECESS_T, P.RECESS_D, P.RECESS_T + OVER))
        cuts.append(cyl(x, y, -OVER, d, t + 2 * OVER))
    cuts.append(cyl(*fan_c, -OVER, P.FAN_D, t + 2 * OVER))
    h = P.FAN_HOLE_SP / 2
    for dx in (-h, h):
        for dy in (-h, h):
            cuts.append(cyl(fan_c[0] + dx, fan_c[1] + dy, -OVER, P.FAN_SCREW_D, t + 2 * OVER))
    return cuts


def fan_grille(t, fan_c):
    """Guard bars across the fan opening. Fused after the cuts, or the opening would delete them."""
    bars, n, r = [], P.GRILLE_BARS, P.FAN_D / 2
    for i in range(n):
        dy = (i - (n - 1) / 2) * P.FAN_D / (n + 0.5)
        half = math.sqrt(max(0, r * r - dy * dy)) + P.GRILLE_EMBED
        bars.append(box(fan_c[0] - half, fan_c[1] + dy - P.GRILLE_BAR / 2,
                        fan_c[0] + half, fan_c[1] + dy + P.GRILLE_BAR / 2, 0, t))
    return bars


def deck_td2(p):
    """Full-face deck for a Touch Display 2 (params.TD2)."""
    p.check()
    vx0, vy0, vx1, vy1 = p.void
    # Open the pocket floor to the seat ring, keeping a disc under each panel boss. A disc that does
    # not reach the ring gets one arm to the nearer side edge, or it would be a floating island.
    keep, r = [], P.TD2_TAB_D / 2
    for x, y in p.tabs:
        keep.append(disc(x, y, P.TD2_TAB_D))
        if vx0 <= x - r and x + r <= vx1 and vy0 <= y - r and y + r <= vy1:
            left = x < p.px + p.pw / 2
            ax0, ax1 = (p.px, x) if left else (x, p.px + p.pw)
            keep.append(rrect(ax0, y - P.TD2_ARM_W / 2, ax1 - ax0, P.TD2_ARM_W))
    opening = rrect(vx0, vy0, vx1 - vx0, vy1 - vy0, p.void_r).cut(keep)

    cuts = [prism(rrect(p.px, p.py, p.pw, p.ph, p.pr), P.DECK_BASE, p.depth + OVER)]
    cuts += [prism(f, -OVER, P.DECK_BASE + OVER + 0.02) for f in opening.Faces]
    # M2.5 up through the seat ring into the panel's bosses, heads countersunk from below.
    h = (P.M25_CSK - P.M25_CLR) / 2
    for x, y in p.tabs:
        cuts.append(cyl(x, y, -OVER, P.M25_CLR, P.DECK_BASE + 2 * OVER))
        cuts.append(cone(x, y, -h - 0.02, P.M25_CSK + 0.4, P.M25_CLR, h + 0.03))
    cuts += deck_cuts(p.t, p.pocket, P.TD2_FAN_C, 0.4)
    return deck_blank(p.t).cut(cuts).fuse(fan_grille(p.t, P.TD2_FAN_C))


def deck_half(p, upper):
    """One printable half of a TD2 deck, cut at the pocket floor, in the deck's own position."""
    z0 = P.SPLIT_Z if upper else P.SPLIT_Z - 200
    return deck_td2(p).common(box(-10, -10, P.DECK_W + 10, P.DECK_L + 10, z0, 200))


def deck_waveshare():
    """Full-face deck for the superseded Waveshare 7inch DSI LCD (C)."""
    P.check_waveshare()
    t = P.WS_T
    cuts = [prism(rrect(*P.WS_POCKET[:2], P.WS_POCKET_W, P.WS_POCKET_H, P.WS_POCKET_R),
                  P.DECK_BASE, P.WS_PANEL_T + OVER),
            box(*P.WS_OPEN, -OVER, t + 2 * OVER),
            box(*P.WS_SLOT, -OVER, P.DECK_BASE + 2 * OVER)]
    for x, y in P.WS_INSERTS:
        cuts.append(cyl(P.WS_PANEL_X0 + x, P.WS_PANEL_Y0 + y, -OVER, P.M3_CLR,
                        P.DECK_BASE + 2 * OVER))
    cuts += deck_cuts(t, P.WS_POCKET, P.WS_FAN_C, 1.4)
    return deck_blank(t).cut(cuts).fuse(fan_grille(t, P.WS_FAN_C))


# ---------------------------------------------------------------- render stand-ins
def panel_glass():
    """Touch Display 2, 7" glass, corner at the origin."""
    return prism(rrect(0, 0, P.TD2_7IN.w, P.TD2_7IN.h, 4), 0, 2)


def k06():
    """Rii K06 body, corner at the origin; 0.2 mm short so it does not z-fight the plate."""
    return prism(rrect(0, 0, P.KB_BODY[0], P.KB_BODY[1], P.KB_CORNER), 0, P.KB_BODY[2] - 0.2)


# ---------------------------------------------------------------- registry
# name: (builder, rotation about x that puts the part on the print bed)
# The lid plate prints visible front down and a lower deck half cut face down.
PARTS = {
    "r8_tray": (tray, 0),
    "r8_deck": (lambda: deck_td2(P.TD2_7IN), 0),
    "r8_deck_lower": (lambda: deck_half(P.TD2_7IN, False), 180),
    "r8_deck_upper": (lambda: deck_half(P.TD2_7IN, True), 0),
    "r8_lid_plate": (lid_plate, 180),
    "r8_deck_td2_5in": (lambda: deck_td2(P.TD2_5IN), 0),
    "r8_deck_td2_5in_lower": (lambda: deck_half(P.TD2_5IN, False), 180),
    "r8_deck_td2_5in_upper": (lambda: deck_half(P.TD2_5IN, True), 0),
    "r8_deck_waveshare_7in": (deck_waveshare, 0),
}
STANDINS = {"panel_glass": (panel_glass, 0), "k06": (k06, 0)}


def build(name):
    """The part in its modelled orientation, checked to be one valid solid."""
    shape = (PARTS.get(name) or STANDINS[name])[0]().removeSplitter()
    P.guard(shape.isValid() and len(shape.Solids) == 1,
            f"{name}: {len(shape.Solids)} solids, valid: {shape.isValid()}")
    return shape.Solids[0]


def mask(spec):
    """A paint mask: a flat outline less its cuts. Loose pieces are intentional."""
    def face(s):
        return disc(*s["circle"]) if "circle" in s else rrect(*s["rrect"])
    plan = face(spec["outline"]).cut([face(c) for c in spec["cuts"]])
    dx, dy = spec["shift"]
    solids = [prism(f, 0, spec["thickness"]).translated(V(dx, dy, 0)) for f in plan.Faces]
    return Part.makeCompound(solids)
