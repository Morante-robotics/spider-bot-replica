"""D. Strength at 3 V: teeth, key and gear hub, crank neck, pin and journal, the spine's end fingers, the printed leg's split tube.
Stalled = the motor's whole 117.7 N mm (n20.line, 3 V, no resistance) through one part; normal = the highest motor torque of train_sim.py
(probe C) at friction 0.35 and 0.2. Hand = robotics_harness HAND, 10 N at up to 5 mm. PLA 39 MPa in the layers, half across them (assumed).
FAIL: normal under 2, stalled or hand under 1.
    uv run --no-sync python cad/train/probes/strength3v.py [peak at 0.35] [peak at 0.2]      (GEARS=spare: the second set)"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
import layout3d as L
from cad import fits as F
from cad.cots import n20
from robotics_harness.cad import strength as ST
from shapely import contains_xy
from shapely.geometry import Point
XY, Z = ST.S_XY.value, ST.S_Z; E = ST.E_XY.value; P35, P20 = [float(v) for v in (sys.argv[1:] + ["90", "43"][len(sys.argv) - 1:])][:2]
ST3 = n20.line(3.0, 0.0, n20.STALL_AMPS[1])[0]; R1 = L.RATIO["pinion"]; bad = []


def row(what, per, limit, stall=1.0, note=""):
    """per: MPa for each N mm of motor torque; stall: share of the stall torque that can reach it"""
    s = [limit / (per * t) for t in (ST3 * stall, P35, P20)]; no = s[0] <= 1 or s[1] < 2 or s[2] < 2
    print("  %-26s stalled %5.1f MPa, safety %5.1f; walking, friction 0.35: %5.1f, 0.2: %5.1f  (limit %g MPa)%s%s" % (what, per * ST3 * stall, *s, limit, note, "  <- under" if no else "")); bad.append((what, "stalled" if s[0] <= 1 else "walking at 0.35 only" if s[2] >= 2 else "walking")) if no else 0


def modulus(p):
    x, y = np.meshgrid(np.arange(-6, 6, .02), np.arange(-6, 6, .02)); k = contains_xy(p, x, y); c = p.centroid; X, Y = x[k] - c.x, y[k] - c.y
    return min((Y ** 2).sum() / np.abs(Y).max(), (X ** 2).sum() / np.abs(X).max()) * 4e-4


print("gear set %s, stall %.1f N mm, highest torque walking %.0f (friction 0.35), %.0f (0.2)" % (L.SET, ST3, P35, P20))
# teeth: the whole force of the pinion's mesh on the tip of one tooth; section on the cut outline
for k in ("pinion", "idler", "crank"):
    t = L.TEETH[k]; g = L.PROFILE[k]; f = 1 / (L.A_PI * L.TEETH["pinion"]["z"] / (L.TEETH["pinion"]["z"] + 9)); best = 0        # N a N mm, at the real pitch circle; the crank's mesh carries less (idler 2 gives half to each side) unless one side is stuck
    for r in np.arange(t["rf"] + .03, t["ra"] - .8, .05):
        q = Point(0, 0).buffer(r, 256).exterior.intersection(g); a = [v.length for v in getattr(q, "geoms", [q]) if v.length > .15]
        if len(a) >= t["z"]: best = max(best, 6 * f * (t["ra"] - r) / (L.OVERLAP * float(np.median(a)) ** 2))
    row(k + " tooth", best, XY)
# key: the crank's torque as a couple on the long sides of the stadium; the hub's wall as a ring bent by it
arm = 2 * (L.HALF + L.JR) * 2 / 3; f = R1 / arm; ln = L.KEY_X + L.GD; wall = L.TEETH["crank"]["rf"] - L.HALF - L.JR - L.KEY; h = L.OVERLAP + L.DISC
row("key, pressure on its side", f / (ln * L.HALF), XY); R = L.HALF + L.JR + wall / 2; row("hub wall round the key", f / 2 / (wall * h) + f * R / 8 / (h * wall ** 2 / 6), XY)
# crank: torsion in the journal (shear along the layers), then a stuck leg: the crank's whole torque on one pin
row("journal, torsion", R1 / (2 * modulus(L.lying(Point(0, 0).buffer(L.JR, 64)))), Z)
f = R1 / L.THROW; mid = (L.WB1 + L.PIN_X1) / 2; gx0 = min(L.SH.snap_groove(i)[0] for i in range(4)); zp, zn = modulus(L.lying(Point(0, 0).buffer(L.PINR, 64))), modulus(L.lying(Point(0, 0).buffer(L.NECK_R, 64)))
row("pin root, one leg stuck", f * (mid - L.WB1) / zp, XY); row("neck, one leg stuck", f * (L.PIN_X1 - gx0) / (L.PIN_X1 - L.WB1) * (L.PIN_X1 - gx0) / 2 / zn, XY)
print("  by hand at the pin's tip: the neck breaks at %.0f N (today's at %.0f), the pin at its root at %.0f" % (XY * zn / (L.PIN_X1 - gx0), XY * modulus(Point(0, 0).buffer(L.SH.SNAP_NECK_R, 64)) / (L.PIN_X1 - gx0), XY * zp / (L.PIN_X1 - L.WB1)))
# spine's end fingers: free from the slot to STEP_Z, bent across the layers. Helix thrust of an end crank with the whole torque on it, on the ring's edge
for n, w in (("front", L.Oy[0] - L.SLW - L.Y0), ("rear", L.Y1 - L.Oy[3] - L.SLW)):
    f = R1 / (L.A_CI * 10 / 19) * math.tan(math.radians(L.BETA)); hh = np.linspace(.05, L.SLW, 40); wd = w + L.SLW - np.sqrt(np.maximum(L.SLW ** 2 - hh ** 2, 0)); row(n + " finger, helix thrust", float((f * hh / (wd * L.W ** 2 / 6)).max()), Z)
    lev = min(ST.HAND.lever, L.STEP_Z - L.Oz); s = ST.HAND.force * lev / (w * L.W ** 2 / 6) + ST.HAND.force / (w * L.W); tip = Z * w * L.W ** 2 / 6 / (L.STEP_Z - L.Oz)
    low = 20.0 - L.Oz; print("  %-26s %.2f x %.1f: hand %.1f MPa, safety %.2f; breaks at %.1f N on its tip (z %.2f); cut down to z 20.0: safety %.2f, %.1f N%s" % (n + " finger, a hand", w, L.W, s, Z / s, tip, L.STEP_Z, Z / (ST.HAND.force * low / (w * L.W ** 2 / 6) + ST.HAND.force / (w * L.W)), Z * w * L.W ** 2 / 6 / low, "  <- under" if Z < s else ""))
    if Z < s: bad.append((n + " finger", "a hand"))
# leg on and off: the split tube opens SNAP_PIN over the pin, on by the tip, off by the groove's 20 deg side
for i in range(4):
    ri, ro = L.SH.snap_bead_r(i), L.SH.END_RS[i]; t, Rm = ro - ri, (ro + ri) / 2
    for tilt in (0., 3.):
        a = math.radians(tilt); d = L.PINR - (ri * math.cos(a) - L.SH.SNAP_BW / 2 * math.sin(a)); c = ST.snap_check("c-ring", "c1", r_in=ri, r_out=ro, interference=d); s = E * c["eps"]
        ln = 6.0; P = 2 * d * E * (ln * t ** 3 / 12) / (3 * Rm ** 3); N = 2 * math.pi * P; pull = [N * (math.tan(L.RAMP) + m) / (1 - m * math.tan(L.RAMP)) for m in (.2, .35)]
        if i in (0, 3): print("  leg %d on and off, tilted %d deg: opens %.3f a side, strain %.2f %%, %.0f MPa, safety %.1f (%.1f if it bends across the layers); coupon c1: %s; pull to take it off about %.0f to %.0f N (thick-ring estimate)" % (i, tilt, d, 100 * c["eps"], s, XY / s, Z / s, c["level"], *pull))
        if not tilt and (c["level"] == "fail" or XY / s < 2): bad.append(("leg %d" % i, "on and off"))
print("D strength: " + ("FAIL " + "; ".join("%s (%s)" % b for b in bad) if bad else "PASS")); sys.exit(bool(bad))
