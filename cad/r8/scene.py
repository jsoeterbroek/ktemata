"""Where the R8 parts sit in the host, for the Blender renders. Plain Python, no Blender import.

Host coordinates: z = 0 the Peli floor, y = 0 the hinge end. A matrix is a row-major 4 x 4 list.
"""
import math

from . import params as P

# khaki / amber / sand on near-black, matching the video plates
COLORS = {"r8_tray": "#8a7a5a", "r8_deck": "#d9a441", "r8_lid_plate": "#c9b48a",
          "panel_glass": "#15171a", "k06": "#2b2d31"}


def mul(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = [[sum(out[i][k] * m[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    return out


def move(x, y, z):
    return [[1, 0, 0, x], [0, 1, 0, y], [0, 0, 1, z], [0, 0, 0, 1]]


def rot_x(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]]


def rot_z(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


MIRROR_Y = [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def assembly(explode=0.0, lid=80.0, spin=0.0):
    """Part name -> matrix, centred on the tray.

    explode 0..1 lifts the deck 95 mm and the glass a further 45 mm; lid is the opening angle
    (0 closed, 80 open); spin turns the whole scene about z.
    """
    p = P.TD2_7IN
    deck_z = P.PAD + P.DECK_Z + 95 * explode
    # The plate is mirrored front-up and set HOST_LID under the hinge pivot, so one rotation about
    # the hinge carries it from closed (front facing the deck) to open (front facing the viewer).
    lid_m = mul(move(0, 0, P.HOST_BOT), rot_x(lid - 180), move(0, 0, -P.HOST_LID), MIRROR_Y)
    placed = {
        "r8_tray": move(0, 0, P.PAD),
        "r8_deck": move(P.DECK_OFF_X, P.DECK_OFF_Y, deck_z),
        "panel_glass": move(P.DECK_OFF_X + p.panel_x0, P.DECK_OFF_Y + p.panel_y0,
                            deck_z + p.t - 2 + 45 * explode),
        "r8_lid_plate": lid_m,
        "k06": mul(lid_m, move(P.KB_X0 + P.KB_CLR,
                               P.LID_L - P.KB_Y0 - P.KB_POCKET[1] + P.KB_CLR, P.LID_KB_SEAT_Z)),
    }
    world = mul(rot_z(spin), move(-P.TRAY_W / 2, -P.TRAY_L / 2, 0))
    return {name: mul(world, m) for name, m in placed.items()}
