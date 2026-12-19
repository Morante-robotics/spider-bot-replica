"""M3 screws: socket head M3 x 5 / x 10 (ISO 4762) and button head M3 x 10 / x 16 (ISO 7380-1), self-tapping into
printed pilots (the robot has no nuts or steel pins: hardware.md notes).

Local origin: centre of the head's bearing face; the head stands along +z (z 0..head height), the shank along -z
(z -length..0): bd_warehouse's own frame, so body() is its screw unmoved.

Head sizes for cutouts are hardware.md's (socket Ø5.5 x 3.0, button Ø5.7 x 1.65). bd_warehouse 0.4.0 models the socket
head Ø5.68 (ISO 4762's knurled-head maximum) and the button head Ø5.7 x 1.65: body() is its shape, cutout() and
keepout() use ours. Holes are ours too, from prints, not bd_warehouse's tables:
  clearance  HOLE_D 3.3 = fits.bore(3, STEEL) (coupon c5: Ø3.1 stops an M3, Ø3.3 and 3.5 pass)
             vs bd_warehouse clearance_hole_diameters Close 3.2 / Normal 3.4 / Loose 3.6 (ISO 273, for drilled metal)
  pilot      PILOT_D 2.8 (Morante 2026-12-10; coupon c4: no M3 went into Ø2.4-2.6; holes print ~0.2 under, so 2.8
             prints ~2.6, between the core Ø2.39 and the pitch Ø2.68; assumed until the robot's screws go in)
             vs bd_warehouse tap_hole_diameters Soft 2.5 / Hard 2.7 (tapped metal: a printed 2.5 takes no M3)
"""
from cad import fits as F

ITEM = ("Socket head screw M3 × 5", "Socket head screw M3 × 10", "Button head screw M3 × 10", "Button head screw M3 × 16")
SOURCE = ("https://www.amazon.es/dp/B0DZWR53CD",
          "https://www.amazon.es/dp/B0FHVGKK1C",
          "https://vueloverde.com/es/101-tornillo-cabeza-alomada-allen-inoxidable-a2-iso-7380",
          "https://vueloverde.com/es/tornillo-cabeza-alomada-allen-inoxidable-a2-iso-7380/917-tornillo-m3x16-cabeza-alomada-allen-inoxidable-a2-iso-7380-1-unidad.html")

D = 3.0                                           # M3 shank (drive.IPR = D / 2, power.M3_D)
SHANK_R = D / 2                                   # 1.5: drive.IPR
SOCKET_HEAD_D, SOCKET_HEAD_H = 5.5, 3.0           # ISO 4762 (hardware.md head Ø5.5 x 3.0); power.M3_HEAD_D, M3_HEAD_H
SOCKET_HEAD_R = SOCKET_HEAD_D / 2                 # 2.75: drive.M3_HEAD_R
SOCKET_KEY = 2.5                                  # hex key (hardware.md)
BUTTON_HEAD_D, BUTTON_HEAD_H = 5.7, 1.65          # ISO 7380-1 (hardware.md head Ø5.7 x 1.65): drive.BTN_H
BUTTON_HEAD_R = BUTTON_HEAD_D / 2                 # 2.85: drive.BTN_R
BUTTON_KEY = 2.0                                  # hex key (hardware.md)
M3X5, M3X10, M3X16 = 5.0, 10.0, 16.0              # the lengths bought (hardware.md): drive.KEEL_LEN, STRAP_L / power.M3_L, TP_L
M3X6 = 6.0                                        # ISO 7380 button head (Morante has it, 2026-12-18): the body-on-base front screws (joint.SCREW_L)

HOLE_FIT = F.STEEL                                # screw shank in a printed hole (coupon c5)
DENSITY = 7.85e-3                   # g/mm³, steel (usual value): a screw's mass is its modelled volume x DENSITY
HOLE_R = SHANK_R + HOLE_FIT.side                  # 1.65: drive.M3_HOLE_R, power.HOLE_R (= fits.bore(D, STEEL) / 2)
HOLE_D = 2 * HOLE_R                               # 3.3
PILOT_R = 1.4                                     # self-tapping pilot (see above): drive.M3_PILOT_R
PILOT_D = 2 * PILOT_R

HEADS = {"socket": (SOCKET_HEAD_R, SOCKET_HEAD_H, SOCKET_KEY), "button": (BUTTON_HEAD_R, BUTTON_HEAD_H, BUTTON_KEY)}

MEASURED_ON_ARRIVAL = False
MEASURED = {"HOLE_D": (3.3, "coupon c5 2026-12-10: M3 passes Ø3.3 and Ø3.5, not Ø3.1"),
            "PILOT_D": (2.8, "coupon c4 2026-12-10: no M3 into Ø2.4-2.6 (test closed); 2.8 chosen by Morante, assumed")}


def body(length, head="socket"):
    """The screw from bd_warehouse (simple=True: no thread), at the local origin above."""
    from bd_warehouse.fastener import ButtonHeadScrew, SocketHeadCapScrew
    if head == "socket":
        return SocketHeadCapScrew("M3-0.5", length, "iso4762", simple=True)
    return ButtonHeadScrew("M3-0.5", length, "iso7380_1", simple=True)


def cutout(length, head="socket", fit=HOLE_FIT, thread="pilot", head_depth=None, over=0.2):
    """Hole for the screw: the shank z -length-over..0 as a pilot (Ø PILOT_D, the thread bites) or a clearance hole
    (thread="clear": SHANK_R + fit.side); the head's pocket (head R + fit.side) from z 0 up head_depth (default the
    head's height; 0 for none)."""
    from build123d import Align, Cylinder, Pos
    up = (Align.CENTER, Align.CENTER, Align.MIN)
    r = PILOT_R if thread == "pilot" else SHANK_R + fit.side
    hole = Pos(0, 0, -length - over) * Cylinder(r, length + over + 0.01, align=up)
    hr, hh, _ = HEADS[head]
    hd = hh if head_depth is None else head_depth
    return hole + Cylinder(hr + fit.side, hd, align=up) if hd > 0 else hole


def keepout(head="socket", tool="hex-key", reach=None):
    """The tool that turns it: a cylinder from the head's top out along +z, the size of tools/cad_verify.TOOLS[tool]
    (hex-key Ø4 x 50, screwdriver Ø6 x 100), as cad_verify.tool() checks ACCESS."""
    import os
    import sys
    from build123d import Align, Cylinder, Pos
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
    from cad_verify import TOOLS
    d, r0 = TOOLS[tool]
    return Pos(0, 0, HEADS[head][1]) * Cylinder(d / 2, reach or r0, align=(Align.CENTER, Align.CENTER, Align.MIN))
