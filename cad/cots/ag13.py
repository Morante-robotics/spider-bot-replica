"""Button cell AG13 / LR44 (alkaline, 1.5 V), stacked 2 per column in the cell holder.

Local origin: centre of the cell's flat (negative) face; axis +z; a stack of n is n * H tall.
"""
from cad import fits as F

ITEM = "Button cells, AG13 / LR44"
SOURCE = ("https://www.amazon.es/dp/B098SLL8GW",
          "https://leantec.es/tienda/pila-de-boton-ag13-lr44-gp76a-l1154-357-a76-v13ga-1-5v/")

D, H = 11.6, 5.4                    # IEC LR44 datasheet; hardware.md Ø11.6 x 5.4
R = D / 2
CRADLE_FIT = F.STEEL                # bought part in a printed cradle (power.PD = CELL_D + 2 * STEEL.side)
MASS = 2.0                          # g per cell (estimate: LR44 datasheets ~1.9-2.0 g; weigh on arrival)
MASS_SOURCE = "estimated: LR44 datasheets 1.9-2.0 g a cell, not weighed"

MEASURED_ON_ARRIVAL = False
MEASURED = {}                       # nothing measured yet: datasheet sizes


def body(n=1):
    """A stack of n cells as one cylinder (two touching faces would not export watertight), z 0..n*H."""
    from build123d import Align, Cylinder
    return Cylinder(R, n * H, align=(Align.CENTER, Align.CENTER, Align.MIN))


def cutout(fit=CRADLE_FIT, n=1):
    """The cradle: Ø D + 2 fit.side, z -fit.side..n*H + fit.side."""
    from build123d import Align, Cylinder, Pos
    return Pos(0, 0, -fit.side) * Cylinder(R + fit.side, n * H + 2 * fit.side, align=(Align.CENTER, Align.CENTER, Align.MIN))


def keepout(n=1):
    """The stack's way out of an open-topped cradle: its body swept D along +x (across its axis)."""
    from build123d import Align, Box, Pos
    return body(n) + Pos(D / 2, 0, 0) * Box(D, D, n * H, align=(Align.CENTER, Align.CENTER, Align.MIN))
