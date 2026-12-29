"""Measured fits for the Spider-Bot's printed parts: the one place where clearances live.

Every `build.py` takes its clearances from here instead of typing a number, and every `verify_*.py` spec declares
its joints with these fits (`JOINTS`), so `rh verify` fails any joint that is tighter than
what was measured on a real print. Base v1 (2026-11-13) failed because its cap had 0.3 mm a side typed by hand,
below the measured 0.5: that cannot happen again if the number comes from here.

The measurements behind each fit are in ../measurements.csv (one row per caliper reading or fit trial).
A fit is measured when a printed part showed it works (or showed the next smaller value fails). A fit marked
`assumed` has not been printed yet: a design that uses one needs a coupon first (cad-designer agent, «Coupons»).
When a print gives a new value, change it here, say where it was measured, and rebuild every design that uses it.

All values for Bambu PLA Basic, 0.4 mm nozzle, 0.20 mm layers, on the P2S, with the default X-Y compensation (0).

    from cad import fits
    bore = fits.bore(4.0, fits.TURN)          # Ø4 journal → Ø4.5 hole
    window = leg_w + 2 * fits.WINDOW.side     # 0.5 mm a side
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Fit:
    what: str          # which kind of joint this is
    side: float        # least gap on each side, in mm, with both parts at their nominal (centred) positions
    status: str        # "measured" or "assumed" (needs a coupon before a big part)
    source: str        # where it was measured, or why it is assumed

    @property
    def diametral(self):
        return 2 * self.side


TURN = Fit("printed part turning or sliding in a printed hole (journal, ball in its bore)", 0.25, "measured",
           "clearance block, 2026-11-11: +0.4 mm on the diameter turned roughly, +0.5 used since; test leg v2 and "
           "gear train v2 turned freely with it; coupon c7, 2026-12-04: 0.25 best of 0.15/0.25/0.35")
STEEL = Fit("steel pin or screw in a printed hole (axle, pivot, screw shank)", 0.15, "measured",
            "clearance block, 2026-11-11 (M3 into Ø3.3); test leg v2 and gear train v2; coupon c5, 2026-12-10: M3 passes Ø3.3 "
            "and Ø3.5, not Ø3.1")
WINDOW = Fit("printed part in a printed window, slot or opening (tongue, lid, cap, block, leg in its fork)", 0.5,
             "measured",
             "fork window 0.5 a side, test leg v2, 2026-11-11. Failed below it: base v1 cap 0.3 a side and its "
             "tongues 0.15 a side did not go in, 2026-11-13")
LOCATOR = Fit("short printed skirt or lip that centres a small part on another (≤ 40 mm long)", 0.2, "measured",
              "test cap v2.1 skirts, 2026-11-12: went on and the train turned. Not valid for long or large parts: "
              "use WINDOW there")
PIN_SOCKET = Fit("printed Ø4 locating pin in its printed socket (located, not turning: the body's pins in the base)", 0.2,
                 "measured", "coupon c14 test 5, 2026-12-18: the Ø4 pin goes into the socket bar without play in row 20 "
                 "(0.20 a side; TURN 0.25 had play), Morante; measurements.csv")
GEAR_AXIAL = Fit("spinning gear face to a stationary printed face, at the worst position of every loose part", 0.8,
                 "measured", "test cap v2.1, 2026-11-12 (0.25 mm jammed the train, v2 cap)")
MOVING_PATH = Fit("moving part (a leg) to anything it sweeps past", 0.5, "measured",
               "coupon c9, 2026-12-04: 0.40/0.50/0.60 a side all clear a 4.0 strip, no rubbing. The WINDOW: test leg v2 swung in its fork with 0.5 a side (2026-11-11). Was 0.8, base v1's "
               "LEG_CLR, never printed; lowered with Morante, 2026-11-21 («relaja las condiciones»). Coupon in the "
               "robot's batch")
LEG_OPEN = Fit("moving leg neck in an open-top window: the leg is located by its pin, the window only clears it, "
               "a rub is sanded", 0.4, "measured",
               "coupon c9, 2026-12-04: 0.40/0.50/0.60 a side all clear a 4.0 strip, no rubbing. Morante, 2026-11-23: «Se laxo con tolerancias muy pequeñas en sitios no críticos»; leg-3 cleared the "
               "base's neck window by 0.41 a side against MOVING_PATH 0.5. Coupon in the robot's batch")
NEIGHBOUR = Fit("two fixed printed parts side by side, with no joint between them (only must not touch once "
                "printed)", 0.15, "measured",
                "coupon c8, 2026-12-05: 0.05 and 0.10 welded, 0.15 separated (was 0.1, Morante, 2026-11-21, "
                "after LOCATOR 0.2 never applied here). Large parts (the body or base shell, > 40 mm) keep LOCATOR 0.2")
PRESS = Fit("printed press fit or snap", 0.0, "measured", "coupon c11, 2026-12-04: snap rib depth +0.2 (rib 3) snapped on all 3; fit itself stays 0.0; "
            "coupon c11 v2, 2026-12-10: rib depth RIBD-0.2 (rib 1) pops off with little force; RIBD (rib 2) and RIBD+0.2 (rib 3) hold")
SNAP_PIN = Fit("leg end-tube snap bead over the crank pin shoulder (side < 0: the bead's inner radius is this far inside the pin radius)", -0.05, "measured",
               "coupon c1 v2, 2026-12-10: interference 0.05 (tube 4) snapped on, held, turned; 0.10-0.20 would not go on")
GEAR_THRUST_CRANK = Fit("crank gear face to a spine wall, a side (the crankshaft's webs on the walls locate it)", 0.25,
                        "measured", "gear train test v2, 2026-11-12: the train turned without the cap "
                        "(gear-train-test-v2-the-cap)")
GEAR_THRUST_IDLER = Fit("idler face to a spine wall, a side (idler on a steel pin between the walls)", 0.45,
                        "measured", "gear train test v2, 2026-11-12: the train turned without the cap "
                        "(gear-train-test-v2-the-cap)")
DSHAFT = Fit("printed D-bore pressed on a steel D-shaft (gear motor's Ø3, flat 0.5 deep), modelled at the shaft's "
             "size plus this a side", 0.1, "measured",
             "coupon c10, 2026-12-10, on the N20 (Ø3.0, 2.5 over the flat): -0.10 and 0 did not go on; +0.10 went on "
             "with a firm press and stayed fixed. That press is 4.29 long at 15 % infill, by hand; 6.05 long at 100 % it needed a "
             "hammer (2026-12-29). The robot's pinion now presses only 2.5 long: chosen, not printed yet")
MOTOR_SEAT = Fit("bought metal motor (gearbox and can) against its printed seat faces and clamp", 0.1, "measured",
                 "coupon c2, 2026-12-10, on the N20 (12.0 x 10.0 measured): 0.10 a side dropped in with almost no "
                 "rattle; 0.20 and 0.30 rattled")
KEY = Fit("gear slid on its crank's key (a stadium, flat below), a side; crush ribs on the key take the play up", 0.10, "measured",
          "new train, 2026-12-29: all four gears went on by hand, hard to push, and the train turns (crush ribs on the keys)")
TONGUE_SHORT = Fit("short cap tongue (≤ 12 mm of slot) in a journal slot, a side", 0.15, "measured",
                   "test cap v2.1, 2026-11-12: went on and the train turned with the tongues 4.2 in a 4.5 slot "
                   "(CAP_CLR 0.3 on the width); see measurements.csv. A long tongue (70 mm, base v1) did not go in at "
                   "0.15: use WINDOW for one longer than 12 mm")
GEAR_TIP = Fit("radial room round a gear's tip circle in its printed pocket", 0.4, "measured",
               "coupon c3, 2026-12-10: 0.25 jammed, 0.40 turned freely, 0.50 rattled. Was 0.5 (chassis rev 4), "
               "lowered with Morante, 2026-11-21")
# Removed 2026-11-21 (Morante: checks inherited from designs that no longer exist): TONGUE (base v1's 70 mm cap),
# SLIP_BORE (the friction clutch), MOTOR_PRELOAD (the N20 clamp). Archive tag pre-redesign-2026-11-17 has them.

# printable minimums (datasheet robot «Phase 1 result», measured on prints 2026-11-11/12): wall or plate, gear module
WALL_MIN = 2.0
MODULE_MIN = 1.0

# gears: backlash at the pitch circle, per mesh (gear train test v2, 2026-11-12: turned with 0.20)
GEAR_BACKLASH = 0.20
# first layers come out wider (elephant's foot): add this to a fit that sits on the bed, or chamfer the edge 0.4 mm
FIRST_LAYER = 0.2      # assumed (agent rule), not measured

# Snap calibrations (rh strength, check 20): a coupon that put a snap on at one step and failed at the next.
from robotics_harness.cad.strength import SnapCal  # noqa: E402
# Coupon c1 v2 (2026-12-10, measurements.csv): the leg's end tube on the real crank pin r 2.143 (Ø4.29), bore 2.416
# (shells.BORE_R[0]), wall WALL_MIN 2.0, slit up, tube lying along print x: hoop stress opposite the slit in the layer
# plane. Interference 0.05 a side went on, held and turned; 0.10 / 0.15 / 0.20 would not go on (batch 1: 0.29 / 0.34 /
# 0.46 neither).
C1_PIN_R, C1_BORE_R, C1_WALL = 2.1429, 2.4162, 2.0
SNAP_CAL = {
    "c1": SnapCal("c-ring", {"r_in": C1_PIN_R - 0.05, "r_out": C1_BORE_R + C1_WALL, "interference": 0.05},
                  {"r_in": C1_PIN_R - 0.10, "r_out": C1_BORE_R + C1_WALL, "interference": 0.10}, 0.0,
                  "coupon c1 v2, 2026-12-10: 0.05 a side snapped on; 0.10 would not go on"),
    # Coupon c11 v2 (2026-12-10): the body's front finger (shells.SNT 1.143 thick, hook at SNZ, root at FING_Z0: 22.14
    # free) over the base's rib; the hook's tip sits WINDOW 0.5 off the wall, so it deflects rib depth - 0.5. Ribs 1.29,
    # 1.49, 1.69 all went on (1.29 pops off: retention, not strain). Printed flat: bending stress in the layer plane.
    "c11": SnapCal("cantilever", {"t": 1.1429, "length": 22.143, "deflection": 1.6857 - 0.5}, None, 0.0,
                   "coupon c11 v2, 2026-12-10: rib 1.69 went on (all three did)"),
    # Coupon c15 (2026-12-20): the real body's front finger (joint.py FING_T 2.0 x 7.14, root z 35 to the foot's top z 18.6, hook
    # HOOK_OVER 0.50 over the rib: 0.33 % strain) on the real base's rib, printed roof-down like the body (the finger bends across
    # the layers). Two clicks, 2 kg at the rim, 10 N on the seam in four directions, off only when unscrewed. Beam 16.4 free.
    "c15": SnapCal("cantilever", {"t": 2.0, "length": 16.4, "deflection": 0.3003}, None, 1.0,
                   "coupon c15, 2026-12-20: the real finger (2.0 x 7.14, 0.33 %) went on twice, held 2 kg and 10 N, came off only unscrewed"),
}

ALL = {name: value for name, value in globals().items() if isinstance(value, Fit)}


def bore(d, fit):
    """Hole diameter for a part of diameter d with this fit."""
    return d + fit.diametral


def report():
    """One line per fit, for a design review or a figure."""
    return "\n".join(f"{n:11s} {f.side:.2f} mm a side  {f.status:8s}  {f.what}" for n, f in ALL.items())


if __name__ == "__main__":
    print(report())
