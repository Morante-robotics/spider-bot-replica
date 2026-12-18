"""5 mm LED (red or yellow) and its 1/4 W resistor, from the Arduino kit.

LED local origin: centre of the flange's back (lead) face; the dome points +z: flange z 0..FLANGE_H, barrel to the
dome, dome tip at z H; leads along -z. Resistor (res_body): its axis along +z from its origin.
"""
from cad import fits as F

ITEM = ("LED, 5 mm", "Resistor, 100–220 Ω")
SOURCE = ("owned: Arduino kit",)

D, FLANGE_D, FLANGE_H, H = 5.0, 5.8, 1.0, 8.6   # datasheet: Ø5 dome/body, flange Ø5.8 x 1, 8.6 overall (hardware.md Ø5, flange Ø5.8)
R = D / 2                                         # shells.LED_R
RES_D, RES_L = 2.3, 6.5                           # 1/4 W resistor body (hardware.md Ø2.3 x 6.5)
LEAD_ROOM = 5.0                                   # leads' bend room behind the flange (assumed, not measured)
BORE_FIT = F.TURN                                 # shells: LED_HOLE_R = LED_D / 2 + TURN.side, LED_FLOOR_R = LED_FL_D / 2 + TURN.side
MASS = 0.35 + 0.2                   # g, one LED and its resistor (estimate: usual 5 mm LED ~0.35 g, 1/4 W resistor ~0.2 g)
MASS_SOURCE = "estimated: usual 5 mm LED and 1/4 W resistor, not weighed"

MEASURED_ON_ARRIVAL = False
MEASURED = {}


def body():
    """Flange, barrel and dome fused (the barrel rooted 0.01 into the flange, as power.leds)."""
    from build123d import Align, Cylinder, Pos, Sphere
    up = (Align.CENTER, Align.CENTER, Align.MIN)
    return (Cylinder(FLANGE_D / 2, FLANGE_H, align=up)
            + Pos(0, 0, FLANGE_H - 0.01) * Cylinder(R, H - R - FLANGE_H + 0.01, align=up)
            + Pos(0, 0, H - R) * Sphere(R))


def res_body():
    from build123d import Align, Cylinder
    return Cylinder(RES_D / 2, RES_L, align=(Align.CENTER, Align.CENTER, Align.MIN))


def cutout(fit=BORE_FIT, length=H):
    """Body hole R + fit.side from the flange's front face up `length`, flange hole FLANGE_D / 2 + fit.side under it."""
    from build123d import Align, Cylinder, Pos
    up = (Align.CENTER, Align.CENTER, Align.MIN)
    return (Pos(0, 0, -fit.side) * Cylinder(FLANGE_D / 2 + fit.side, FLANGE_H + 2 * fit.side, align=up)
            + Pos(0, 0, FLANGE_H) * Cylinder(R + fit.side, length, align=up))


def keepout():
    """The leads' room behind the flange: Ø FLANGE_D, LEAD_ROOM long, z -LEAD_ROOM..0."""
    from build123d import Align, Cylinder, Pos
    return Pos(0, 0, -LEAD_ROOM) * Cylinder(FLANGE_D / 2, LEAD_ROOM, align=(Align.CENTER, Align.CENTER, Align.MIN))
