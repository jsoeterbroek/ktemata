// R7 PROTOTYPE paint geometry: fit/layout artwork only, not paint-ready production masks.
// The visible surfaces swap against R5: the cover is the keyboard lid; the deck is the
// cassette's full-face deck carrying the Raspberry Pi Touch Display 2, 7".  Every deck number is
// read from the CAD itself (r7_deck.scad -> r7_deck_td2.scad), so a panel, control or fastener
// change moves the paint with it instead of leaving a proposal in this file.
include <../r7_deck.scad>

// Touch Display 2, 7": active area only - outline, boss pattern, depth and corner radius are the
// deck's constants (R7_SPEC below).
R7_ACTIVE_W = 154.56;
R7_ACTIVE_H = 86.94;

// The deck sits 0.3 mm inside the tray walls; the drawing frame is the cassette.
R7_SPEC  = R7V_SPEC_TD2_7IN;
R7_OFF_X = R7V_TRAY_X0 + R7V_CLR;
R7_OFF_Y = R7V_TRAY_Y0 + R7V_CLR;
R7_PANEL_X = R7_OFF_X + r7v_pocket_x0(R7_SPEC) + R7V_POCKET_CLR;
R7_PANEL_Y = R7_OFF_Y + r7v_pocket_y0(R7_SPEC) + R7V_POCKET_CLR;

// Common painted outlines.  The lower part is the R7 deck, which is smaller than the cassette
// (the R5 deck overhung it); both are drawn in cassette coordinates.
echo(P_W = COVER_W);
echo(P_L = COVER_L);
echo(P_DECK_W = R7V_W);
echo(P_DECK_L = R7V_L);
echo(P_DECK_X0 = R7_OFF_X);
echo(P_DECK_Y0 = R7_OFF_Y);
echo(P_DECK_R = R7V_R);
echo(P_DECK_T = R7V_BASE + R7_SPEC[2]);
echo(P_COVER_R = COVER_R);

// R7 lid: the measured K06 envelope at the R5-derived coordinates. The lid carries no display
// or status hardware, so the keyboard opening is its only aperture.
echo(P_KB_X0 = R5_KB_X0);
echo(P_KB_Y0 = R5_KB_Y0);
echo(P_KB_W = R5_KB_POCKET[0]);
echo(P_KB_H = R5_KB_POCKET[1]);
echo(P_KB_R = R5_KB_CORNER + R5_KB_CLR);

// R7 deck: display pocket, flat paint-border datum and active-area annotation.
echo(P_C_GAP = COVER_GAP);
echo(P_C_FRAME = COVER_FRAME);
echo(P_PANEL_X = R7_PANEL_X);
echo(P_PANEL_Y = R7_PANEL_Y);
echo(P_DISP_W = R7_SPEC[0]);
echo(P_DISP_H = R7_SPEC[1]);
echo(P_DISP_R = R7V_PANEL_R);
echo(P_ACTIVE_W = R7_ACTIVE_W);
echo(P_ACTIVE_H = R7_ACTIVE_H);

// The deck's controls: charge jack at deck-local (40, 25), latching switch at (120, 25), and the
// guarded 40 mm fan opening at (80, 25), all in the hinge strip.
echo(P_BTN_X = R7_OFF_X + R7V_SW[0]);
echo(P_BTN_Y = R7_OFF_Y + R7V_SW[1]);
echo(P_BTN_D = R7V_SW_D);
echo(P_BTN_BODY = R7V_SW_D);
echo(P_CHG_X = R7_OFF_X + R7V_JACK[0]);
echo(P_CHG_Y = R7_OFF_Y + R7V_JACK[1]);
echo(P_CHG_D = R7V_JACK_D);
echo(P_CHG_NUT_D = R7V_RECESS);
echo(P_FAN_X = R7_OFF_X + R7V_FAN_C[0]);
echo(P_FAN_Y = R7_OFF_Y + R7V_FAN_C[1]);
echo(P_FAN_D = R7V_FAN_D);
echo(P_FAN_BARS = R7V_GRILLE_BARS);
echo(P_FAN_BAR = R7V_GRILLE_BAR);

// Six deck screws: the tray wall-gusset pattern, in tray (drawing) coordinates.
echo(P_NS = len(R7V_SUPPORTS));
echo(P_S0 = R7V_SUPPORTS[0][0]); echo(P_S0Y = R7V_SUPPORTS[0][1]);
echo(P_S1 = R7V_SUPPORTS[1][0]); echo(P_S1Y = R7V_SUPPORTS[1][1]);
echo(P_S2 = R7V_SUPPORTS[2][0]); echo(P_S2Y = R7V_SUPPORTS[2][1]);
echo(P_S3 = R7V_SUPPORTS[3][0]); echo(P_S3Y = R7V_SUPPORTS[3][1]);
echo(P_S4 = R7V_SUPPORTS[4][0]); echo(P_S4Y = R7V_SUPPORTS[4][1]);
echo(P_S5 = R7V_SUPPORTS[5][0]); echo(P_S5Y = R7V_SUPPORTS[5][1]);

cube(1);
