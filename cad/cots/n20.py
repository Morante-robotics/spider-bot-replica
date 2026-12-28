"""Gear motor N20 (GA12-N20, 3 V, 100 rpm, metal gearbox, Ø3 D-shaft).

Local origin: centre of the gearbox's output face; the shaft runs along +x from it, the body along -x (x -L..0),
W across y, H across z; the D-shaft's flat faces +z (as cad/robot/drive.py has it: «flat up»).
"""
from cad import fits as F

ITEM = "Gear motor, N20"
SOURCE = ("https://www.amazon.es/dp/B0CC923KT1",
          "https://kamami.pl/en/micro-metal-gearmotors/582289-100rpm-3v-n20-miniature-gearmotor-5906623459414.html")

W, H, L = 12.0, 10.0, 24.0          # body section and length with its gearbox, no shaft (hardware.md 12 x 10, <= 26; caliper 2026-12-10)
SHAFT_R, SHAFT_FLAT = 1.5, 0.5      # Ø3 D-shaft, flat 0.5 deep: 2.5 over the flat (caliper 2026-12-10; fits.DSHAFT)
SHAFT_D = 2 * SHAFT_R
SHAFT_L = 10.0                      # shaft out of the gearbox face (hardware.md Ø3 x 10; caliper 2026-12-10)
WIRE_ROOM = 6.0                     # behind the can: terminal tabs + solder + the leads' bend (assumed, not measured)

# torque (N mm; 1 kg cm = 98.07 N mm). Stall: sellers of the 3 V 100 rpm N20 give 0.8-1.2 kg cm (Tronic.lk RB0067
# 0.8-1.2, Zbotic 1.0, Kamami 0.9 «max»; the CHANCS listing none): the top of the range, for the gear teeth
# (rh strength). Walking: the robot's need, datasheet robot «Motor» (an estimate, not measured).
STALL_TORQUE = 1.2 * 98.07          # assumed: sellers' figures, not measured
WALK_TORQUE = 0.09 * 98.07          # estimate (datasheet robot)
TORQUE_SOURCE = "sellers' stall 0.8-1.2 kg cm (Tronic.lk, Zbotic, Kamami), top of the range; not measured"
FREE_RPM = 100.0                    # output shaft, no load, 3 V: the listings' «100 rpm» (not measured)
GEARBOX = 100                       # gearbox ratio (the listings' 100:1)
RATED_V = 3.0
STALL_AMPS = (0.17, 0.67)           # at RATED_V: what sellers of like N20s list (Phipps GA12-N20-50 0.17; a generic sheet 0.67); not measured
ROTOR_INERTIA = 1.0e-8              # kg m², the can's rotor (estimate: Ø8 x 10 copper-iron, ~1.5 g; no listing gives it)
MASS = 10.0                         # g, motor + gearbox: N20 gearmotor datasheet «net weight 10 g» (HESTORE)
MASS_SOURCE = "datasheet: N20 gearmotor net weight 10 g (HESTORE; listings 9.5-12 g)"

SEAT_FIT = F.MOTOR_SEAT             # body in its printed U and under its strap (coupon c2)
BORE_FIT = F.DSHAFT                 # printed D-bore pressed on the shaft (coupon c10)

MEASURED_ON_ARRIVAL = False         # hardware.md: measure body, shaft and length on arrival (the CHANCS pair was, below)
MEASURED = {"W": (12.0, "caliper 2026-12-10, measurements.csv; coupon c2: MOTOR_SEAT 0.10 a side drops in"),
            "H": (10.0, "caliper 2026-12-10, measurements.csv; coupon c2"),
            "L": (24.0, "caliper 2026-12-10, measurements.csv"),
            "SHAFT_D": (3.0, "caliper 2026-12-10; coupon c10: DSHAFT +0.10 goes on with a firm press"),
            "SHAFT_FLAT": (0.5, "caliper 2026-12-10: 2.5 over the flat; coupon c10"),
            "SHAFT_L": (10.0, "caliper 2026-12-10")}


def line(volts, ohms, amps):
    """(stall torque N mm, free rpm) at the output shaft on a supply of `volts` behind `ohms`, for a motor that draws
    `amps` stalled at RATED_V: the cells' own resistance eats part of the stall torque, not of the free speed."""
    r = RATED_V / amps
    return STALL_TORQUE * volts / RATED_V * r / (r + ohms), FREE_RPM * volts / RATED_V


def body():
    """Box body x -L..0 and the D-shaft x 0..SHAFT_L (flat towards +z)."""
    from build123d import Align, Box, Pos
    b = Pos(-L / 2, 0, 0) * Box(L, W, H)
    return b + shaft_section(SHAFT_R, SHAFT_FLAT, 0.0, SHAFT_L)


def shaft_section(r, flat, x0, x1):
    """A D along +x from x0 to x1: radius r, cut flat `flat` below its top (z > r - flat removed)."""
    from build123d import Align, Box, Cylinder, Pos, Rot
    c = Pos(x0, 0, 0) * Rot(0, 90, 0) * Cylinder(r, x1 - x0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return c - Pos((x0 + x1) / 2, 0, r - flat + r) * Box(x1 - x0 + 2, 2 * r + 2, 2 * r)


def cutout(fit=SEAT_FIT, length=L):
    """The seat: the body grown fit.side on its four long faces, x -length..0 (the gearbox face stays the stop)."""
    from build123d import Box, Pos
    return Pos(-length / 2, 0, 0) * Box(length, W + 2 * fit.side, H + 2 * fit.side)


def dbore(length, fit=BORE_FIT):
    """The pinion's D-bore along +x from 0: radius SHAFT_R + fit.side, flat at (SHAFT_R + fit.side) - SHAFT_FLAT
    (the formula of drive.pinion: r = SHAFT_R + DSHAFT.side, flat box from r - SHAFT_FLAT up)."""
    return shaft_section(SHAFT_R + fit.side, SHAFT_FLAT, 0.0, length)


def keepout():
    """Room for the terminals and leads behind the can: the body's section, WIRE_ROOM long, x -L-WIRE_ROOM..-L."""
    from build123d import Box, Pos
    return Pos(-L - WIRE_ROOM / 2, 0, 0) * Box(WIRE_ROOM, W, H)
