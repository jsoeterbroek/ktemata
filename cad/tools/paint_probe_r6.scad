// R6 PROTOTYPE paint geometry: fit/layout artwork only, not paint-ready production masks.
// The visible surfaces swap against R5: the cover is the keyboard lid; the deck is the
// cassette's full-face deck carrying the Raspberry Pi Touch Display 2, 7".  Every deck number is
// read from the CAD itself (r6_deck.scad -> r6_deck_td2.scad), so a panel, control or fastener
// change moves the paint with it instead of leaving a proposal in this file.
include <../r6_deck.scad>

// Touch Display 2, 7": active area only - outline, boss pattern, depth and corner radius are the
// deck's constants (R6_SPEC below).
R6_ACTIVE_W = 154.56;
R6_ACTIVE_H = 86.94;

// The deck sits 0.3 mm inside the tray walls; the drawing frame is the cassette.
R6_SPEC  = R6V_SPEC_TD2_7IN;
R6_OFF_X = R6V_TRAY_X0 + R6V_CLR;
R6_OFF_Y = R6V_TRAY_Y0 + R6V_CLR;
R6_PANEL_X = R6_OFF_X + r6v_pocket_x0(R6_SPEC) + R6V_POCKET_CLR;
R6_PANEL_Y = R6_OFF_Y + r6v_pocket_y0(R6_SPEC) + R6V_POCKET_CLR;

// Common painted outlines.  The lower part is the R6 deck, which is smaller than the cassette
// (the R5 deck overhung it); both are drawn in cassette coordinates.
echo(P_W = COVER_W);
echo(P_L = COVER_L);
echo(P_DECK_W = R6V_W);
echo(P_DECK_L = R6V_L);
echo(P_DECK_X0 = R6_OFF_X);
echo(P_DECK_Y0 = R6_OFF_Y);
echo(P_DECK_R = R6V_R);
echo(P_DECK_T = R6V_BASE + R6_SPEC[2]);
echo(P_COVER_R = COVER_R);

// R6 lid: the measured K06 envelope at the R5-derived coordinates. The lid carries no display
// or status hardware, so the keyboard opening is its only aperture.
echo(P_KB_X0 = R5_KB_X0);
echo(P_KB_Y0 = R5_KB_Y0);
echo(P_KB_W = R5_KB_POCKET[0]);
echo(P_KB_H = R5_KB_POCKET[1]);
echo(P_KB_R = R5_KB_CORNER + R5_KB_CLR);

// R6 deck: display pocket, flat paint-border datum and active-area annotation.
echo(P_C_GAP = COVER_GAP);
echo(P_C_FRAME = COVER_FRAME);
echo(P_PANEL_X = R6_PANEL_X);
echo(P_PANEL_Y = R6_PANEL_Y);
echo(P_DISP_W = R6_SPEC[0]);
echo(P_DISP_H = R6_SPEC[1]);
echo(P_DISP_R = R6V_PANEL_R);
echo(P_ACTIVE_W = R6_ACTIVE_W);
echo(P_ACTIVE_H = R6_ACTIVE_H);

// The deck's controls: charge jack at deck-local (40, 25), latching switch at (120, 25), and the
// guarded 40 mm fan opening at (80, 25), all in the hinge strip.
echo(P_BTN_X = R6_OFF_X + R6V_SW[0]);
echo(P_BTN_Y = R6_OFF_Y + R6V_SW[1]);
echo(P_BTN_D = R6V_SW_D);
echo(P_BTN_BODY = R6V_SW_D);
echo(P_CHG_X = R6_OFF_X + R6V_JACK[0]);
echo(P_CHG_Y = R6_OFF_Y + R6V_JACK[1]);
echo(P_CHG_D = R6V_JACK_D);
echo(P_CHG_NUT_D = R6V_RECESS);
echo(P_FAN_X = R6_OFF_X + R6V_FAN_C[0]);
echo(P_FAN_Y = R6_OFF_Y + R6V_FAN_C[1]);
echo(P_FAN_D = R6V_FAN_D);
echo(P_FAN_BARS = R6V_GRILLE_BARS);
echo(P_FAN_BAR = R6V_GRILLE_BAR);

// Six deck screws: the tray wall-gusset pattern, in tray (drawing) coordinates.
echo(P_NS = len(R6V_SUPPORTS));
echo(P_S0 = R6V_SUPPORTS[0][0]); echo(P_S0Y = R6V_SUPPORTS[0][1]);
echo(P_S1 = R6V_SUPPORTS[1][0]); echo(P_S1Y = R6V_SUPPORTS[1][1]);
echo(P_S2 = R6V_SUPPORTS[2][0]); echo(P_S2Y = R6V_SUPPORTS[2][1]);
echo(P_S3 = R6V_SUPPORTS[3][0]); echo(P_S3Y = R6V_SUPPORTS[3][1]);
echo(P_S4 = R6V_SUPPORTS[4][0]); echo(P_S4Y = R6V_SUPPORTS[4][1]);
echo(P_S5 = R6V_SUPPORTS[5][0]); echo(P_S5Y = R6V_SUPPORTS[5][1]);

cube(1);
