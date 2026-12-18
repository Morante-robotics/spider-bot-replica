"""JST-XH 3-pin mated pair (male + female, with leads), 2.5 pitch.

Local origin: centre of the pair's bottom face; the mated pair stands along +z (z 0..SIZE[2]), the 3 pins along x;
leads leave both ends along z.
"""
from cad import fits as F

ITEM = "JST-XH 3-pin pair with leads"
SOURCE = ("https://www.amazon.es/dp/B0CBWZBB63",
          "https://leantec.es/tienda/par-de-cables-conector-jst-xh-2-54-mm-3-pines-macho-hembra-20-cm-26awg/")

SIZE = (9.9, 5.8, 11.5)             # datasheet: housing 9.9 x 5.75 (5.8 modelled), mated height ~ 11.5 incl. plug
PITCH, PINS = 2.5, 3                # hardware.md: 2.5 pitch (shops say 2.54: the same connector)
LEAD_ROOM = 5.0                     # leads' bend room at each end (assumed, not measured)
UNPLUG = 6.0                        # the plug's travel to come apart (assumed: its pins' engagement + margin)
SEAT_FIT = F.LOCATOR                # a short printed lip locating it (today it stands on the cell lid, glued)
MASS = 1.5                          # g, the mated pair with ~10 cm of leads (estimate; weigh on arrival)
MASS_SOURCE = "estimated: housings ~0.3 g + leads, not weighed"

MEASURED_ON_ARRIVAL = False
MEASURED = {}


def body():
    from build123d import Align, Box
    return Box(*SIZE, align=(Align.CENTER, Align.CENTER, Align.MIN))


def cutout(fit=SEAT_FIT, depth=SIZE[2]):
    """A pocket `depth` deep from z 0 up: the footprint grown fit.side a side."""
    from build123d import Align, Box
    return Box(SIZE[0] + 2 * fit.side, SIZE[1] + 2 * fit.side, depth, align=(Align.CENTER, Align.CENTER, Align.MIN))


def keepout():
    """Leads at both ends (LEAD_ROOM) and the plug pulled UNPLUG off the top: the footprint, z -LEAD_ROOM..top + both."""
    from build123d import Align, Box, Pos
    z0, z1 = -LEAD_ROOM, SIZE[2] + UNPLUG + LEAD_ROOM
    return Pos(0, 0, z0) * Box(SIZE[0], SIZE[1], z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
