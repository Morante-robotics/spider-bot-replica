"""Button cell SR44W / 357 (silver oxide, 1.55 V; the size of an AG13 / LR44, hence the name), stacked power.N_STACK per column in the cell holder.

Local origin: centre of the cell's flat (negative) face; axis +z; a stack of n is n * H tall.
"""
from cad import fits as F

ITEM = "Button cells, SR44W / 357"
SOURCE = "https://www.amazon.es/dp/B001UNOU98"

D, H = 11.6, 5.5                    # D: Renata 357 datasheet (0 / -0.2); H measured on LR44, the same size (the datasheet's is 5.4, 0 / -0.25)
H_MIN = 5.0                         # shortest cell of this size: Energizer EPX76 (SR44) datasheet, 5.00 to 5.40
R = D / 2
CRADLE_FIT = F.STEEL                # bought part in a printed cradle (power.PD = CELL_D + 2 * STEEL.side)
MASS = 2.30                         # g per cell: Renata 357 datasheet
MASS_SOURCE = "datasheet: Renata 357 (SR44W) about 2.30 g a cell"
VOLTS = 1.55
OHMS = (3.0, 10.0)                  # impedance at 40 Hz: Energizer EPX76 (SR44) datasheet; Renata gives none (an AAA: 0.15-0.3)

MEASURED_ON_ARRIVAL = False
MEASURED = {"H": (5.5, "caliper 2026-12-29, two cells stacked 11.0, measurements.csv")}      # D: not measured, datasheet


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
