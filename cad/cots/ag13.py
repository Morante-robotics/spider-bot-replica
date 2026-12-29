"""Button cell AG13 / LR44 (alkaline, 1.5 V), stacked power.N_STACK per column in the cell holder.

Local origin: centre of the cell's flat (negative) face; axis +z; a stack of n is n * H tall.
"""
from cad import fits as F

ITEM = "Button cells, AG13 / LR44"
SOURCE = ("https://www.amazon.es/dp/B098SLL8GW",
          "https://leantec.es/tienda/pila-de-boton-ag13-lr44-gp76a-l1154-357-a76-v13ga-1-5v/")

D, H = 11.6, 5.5                    # D: IEC LR44 datasheet, hardware.md; H measured (the datasheet's is 5.4)
H_MIN = 5.0                         # shortest LR44 the IEC 60086-2 size allows (5.4 - 0.4): from memory, neither the standard nor a cell checked
R = D / 2
CRADLE_FIT = F.STEEL                # bought part in a printed cradle (power.PD = CELL_D + 2 * STEEL.side)
MASS = 1.85                         # g per cell: Energizer A76 (LR44) datasheet, typical weight
MASS_SOURCE = "datasheet: Energizer A76 (LR44) typical 1.85 g a cell"
VOLTS = 1.5
OHMS = (3.0, 9.0)                   # impedance of a fresh cell at 40 Hz: Energizer A76 datasheet (an AAA: 0.15-0.3)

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
