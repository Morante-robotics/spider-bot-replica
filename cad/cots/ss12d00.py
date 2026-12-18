"""Slide switch SS12D00 (SPDT, lever G3 = 3 mm).

Local origin: centre of the body's lever face; the lever stands out along +y (y 0..LEVER[1]), the body behind it
(y -BODY[1]..0); the lever slides along x (THROW between its two positions), drawn at mid-travel; pins along -y.
Sizes as (x, y, z), y along the lever, as cad/robot/power.py has them (SW_BODY, SW_LEVER).
"""
from cad import fits as F

ITEM = "Slide switch, SS12D00"
SOURCE = ("https://www.amazon.es/dp/B08SJ2HVQB",
          "https://leantec.es/tienda/10x-conmutador-deslizante-ss12d00g4-spdt-1p2t/")

BODY = (8.6, 3.5, 3.6)              # datasheet; hardware.md body 8.6 x 3.5 x 3.6
LEVER = (1.5, 3.0, 1.5)             # lever 1.5 x 1.5, 3.0 proud (G3; a G4 stands 1 mm more: hardware.md notes)
THROW = 1.5                         # lever travel between positions (the usual SS12D00 pitch; hardware.md gives no figure)
PIN_L = 4.0                         # solder pins out of the -y face, bent (datasheet typical; assumed, not measured)
POCKET_FIT = F.STEEL                # bought part in its printed pocket (shells: st = F.STEEL.side round the switch)
MASS = 0.6                          # g (estimate for a body this size; weigh on arrival)
MASS_SOURCE = "estimated from its size, not weighed"

MEASURED_ON_ARRIVAL = False
MEASURED = {}


def body():
    """Body y -BODY[1]..0 and the lever y 0..LEVER[1], both centred on x and z."""
    from build123d import Align, Box, Pos
    (bx, by, bz), (lx, ly, lz) = BODY, LEVER
    return (Pos(0, -by / 2, 0) * Box(bx, by, bz)) + (Pos(0, ly / 2, 0) * Box(lx, ly, lz))


def cutout(fit=POCKET_FIT, slot=LEVER[1]):
    """Pocket: the body grown fit.side on every face; lever slot: lever + THROW wide, fit.side round it, `slot` long."""
    from build123d import Box, Pos
    (bx, by, bz), (lx, ly, lz) = BODY, LEVER
    s = fit.side
    pocket = Pos(0, -by / 2, 0) * Box(bx + 2 * s, by + 2 * s, bz + 2 * s)
    return pocket + Pos(0, slot / 2, 0) * Box(lx + THROW + 2 * s, slot, lz + 2 * s)


def keepout():
    """The lever's travel (both positions) and the bent pins' room behind the body."""
    from build123d import Box, Pos
    (bx, by, bz), (lx, ly, lz) = BODY, LEVER
    return (Pos(0, ly / 2, 0) * Box(lx + THROW, ly, lz)) + (Pos(0, -by - PIN_L / 2, 0) * Box(bx, PIN_L, bz))
