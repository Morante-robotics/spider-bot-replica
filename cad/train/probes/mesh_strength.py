"""Wedge test on the outlines, tooth and crank strength, torque and speed. uv run --no-sync python cad/train/probes/mesh_strength.py"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.dirname(HERE); sys.path.insert(0, TR); sys.path.insert(0, HERE)
import layout3d as L, teeth as T
from shapely.affinity import rotate, translate
from shapely.geometry import LineString, Point
from cad.cots import n20
from robotics_harness.cad import strength as ST
SIG = 39.0
# 1 wedge: outlines grown FAT a flank, axes nearer by the plays; free turn of one gear with the other held, 12 phases of a pitch
def free(k1, k2, a, close, fat):
    A, B = L.PROFILE[k1].buffer(fat), L.PROFILE[k2].buffer(fat); z1, z2 = L.TEETH[k1]["z"], L.TEETH[k2]["z"]; r = []
    for f in np.linspace(0, 1, 12, endpoint=False):
        A1 = rotate(A, f * 360 / z1, origin=(0, 0)); ok = []
        for d in np.arange(-14, 14.01, .25):
            B1 = translate(rotate(B, 180 + 180 / z2 - f * 360 / z2 + d, origin=(0, 0)), a - close, 0)
            if A1.intersection(B1).area < 2e-3: ok.append(d)
        r.append(0 if not ok else (max(ok) - min(ok) + .25))
    return min(r)
for k1, k2, a, c in (("crank", "idler", L.A_CI, L.PLAY_CI), ("pinion", "idler", L.A_PI, L.PLAY_PI)):
    t1, t2 = L.TEETH[k1], L.TEETH[k2]
    f = [T.form(L.M, math.radians(L.AL), t1["z"], t2["z"], t1["s"], t2["s"], t1["ra"], t2["ra"], a, c, L.FAT)]
    print("%s x %s: a %.2f, play %.2f, free turn (deg) nominal %.1f, worst closeness %.1f, worst + teeth 0.05 fatter %.1f, 0.10 fatter %.1f (0 = wedged; flat outlines, no skew: wedge.py has the full case)" % (k1, k2, a, c, free(k1, k2, a, 0, 0), free(k1, k2, a, c, 0), free(k1, k2, a, c, .05), free(k1, k2, a, c, .10)))
    axial = 2 * L.TH
    eb = (L.OVERLAP - axial) * math.tan(math.radians(L.BETA)) / math.pi / L.M
    print("   contact ratio: transverse %.2f nominal, %.2f apart; with the helix %.2f and %.2f (%.2f with the gears also pushed %.2f apart along x)" % (f[0][2], f[0][3], f[0][2] + L.EPS_B, f[0][3] + L.EPS_B, f[0][3] + eb, axial))
# 2 torque and speed
import power as PW
R0, R1 = abs(L.D.RATIO["pinion"]), L.RATIO["pinion"]
print("pinion turns a crank turn: %.3f now, %.3f new: torque x %.2f, speed x %.2f (no friction counted; one mesh fewer)" % (R0, R1, R1 / R0, R0 / R1))
print("at 3 V stalled: cranks %.0f now, %.0f N mm new; free %.0f -> %.0f rpm" % (n20.STALL_TORQUE * R0, n20.STALL_TORQUE * R1, 100 / R0, 100 / R1))
cells = [n20.line(PW.SUPPLY_V, PW.SUPPLY_OHMS, a)[0] for a in n20.STALL_AMPS]
print("stall on the holder's cells (%.1f V, %.1f ohm): %s N mm at the motor (0.17 / 0.67 A stalled at 3 V)" % (PW.SUPPLY_V, PW.SUPPLY_OHMS, np.round(cells)))
TQ = max(max(cells), n20.STALL_TORQUE)
# 3 teeth: whole stall torque on one tooth's tip; section measured on the cut outline
for k, tq in (("pinion", TQ), ("idler", TQ * 9 / L.TEETH["pinion"]["z"]), ("crank", TQ * R1)):
    t = L.TEETH[k]; F = tq / (L.M * t["z"] / 2); g = L.PROFILE[k]; best = (0, 0, 0)
    z = t["z"]; c = [rr for rr in np.arange(t["rf"] + .03, t["ra"] - .8, .05)]
    for r in c:
        ring = Point(0, 0).buffer(r, 256).exterior.intersection(g); arcs = [q.length for q in getattr(ring, "geoms", [ring])]
        if len(arcs) < z: continue
        w = float(np.median([a for a in arcs if a > .15])); s = 6 * F * (t["ra"] - r) / (L.OVERLAP * w * w)
        if s > best[0]: best = (s, r, w)
    print("%s tooth: %.1f N on the tip, worst section r %.2f thick %.2f: %.1f MPa, safety %.1f; Lewis %.1f MPa" % (k, F, best[1], best[2], best[0], SIG / best[0], ST.lewis_stress(F, L.OVERLAP, L.M, max(z, 10))))
print("today: Lewis m 1, %.1f wide, %.1f N: %.1f MPa" % (L.D.GW, n20.STALL_TORQUE * R0 / 5, ST.lewis_stress(n20.STALL_TORQUE * R0 / 5, L.D.GW, 1.0, 10)))
# 4 crank: hand force at the pin tip, now and new; section moduli with the bed flat
def W(poly):
    cx, cy = poly.centroid.x, poly.centroid.y; xs, ys = np.meshgrid(np.arange(-6, 6, .02), np.arange(-6, 6, .02))
    from shapely import contains_xy
    q = contains_xy(poly, xs, ys); X, Y = xs[q] - cx, ys[q] - cy; dA = 4e-4
    return min((Y ** 2).sum() * dA / np.abs(Y).max(), (X ** 2).sum() * dA / np.abs(X).max()), q.sum() * dA
gx0, gx1 = L.SH.snap_groove(0); H = 20.0
new, old = L.lying(Point(0, 0).buffer(L.NECK_R, 64)), Point(0, 0).buffer(L.SH.SNAP_NECK_R, 64); root = L.lying(Point(0, 0).buffer(L.PINR, 64))
for n, p, x in (("neck now, dia 2.86", old, gx0), ("neck new, dia 3.30", new, gx0), ("pin root now", Point(0, 0).buffer(L.PINR, 64), L.D.WB1), ("pin root new", root, L.WB1)):
    w, a = W(p); print("%s: Z %.2f mm3; %g N at the tip: %.0f MPa, breaks (39 MPa) at %.0f N" % (n, w, H, H * (L.PIN_X1 - x) / w, SIG * w / (L.PIN_X1 - x)))
w, a = W(L.lying(L.stad(0, L.HALF, L.JR))); jz, _ = W(L.lying(Point(0, 0).buffer(L.JR, 64)))
tq = TQ * R1; print("journal in torsion at stall: %.0f N mm over 2 Z %.1f = %.0f MPa in shear (strength taken as half, 19.5); half a crank each side: %.0f" % (tq, 2 * jz, tq / (2 * jz), tq / 2 / (2 * jz)))
key = L.lying(L.stad(-L.HALF, L.HALF, L.JR)); print("key: long side %.1f, wall of the gear at the key's ends %.2f (tied by the 0.8 disc and the hub)" % (2 * L.HALF + 2 * L.JR, L.TEETH["crank"]["rf"] - L.HALF - L.JR - L.KEY))
g = L.PROFILE["crank"]
for i in range(4):
    b = rotate(L.lying(L.stad(-L.HALF, L.HALF, L.JR + L.KEY), L.KEY), L.PIN_ANG[i] - L.PH["crank-gear-%d" % (i + 1)], origin=(0, 0)); print("   gear %d: least wall round the key %.2f" % (i + 1, g.exterior.distance(b)))
print("idler: wall round the screw %.2f; pinion round the shaft %.2f" % (L.PROFILE["idler"].exterior.distance(Point(0, 0)) - 1.65, L.PROFILE["pinion"].exterior.distance(Point(0, 0)) - L.D_R))
# 5 leg off its pin
print("groove side %.0f deg; bead to neck with the pin on the bore: %s (it was %.2f)" % (math.degrees(L.RAMP), [round(L.SH.snap_bead_r(i) - (L.SH.BORE_R[i] - L.PINR) - L.NECK_R, 2) for i in range(4)], L.SH.snap_bead_r(0) - (L.SH.BORE_R[0] - L.PINR) - L.SH.SNAP_NECK_R))
# 6 friction: torque at the legs for 1 at the motor, the legs' load shared by the four cranks. Every mesh: sliding of the teeth
# (mu pi (1/z1 + 1/z2) / 2 / cos helix), the turning radius of its axle under the tooth force, and the net helix thrust on its ring.
def train(mu, new):
    ratio = R1 if new else R0
    tan = math.tan(math.radians(L.BETA)) if new else 0; cb = math.cos(math.radians(L.BETA)) if new else 1; al = math.cos(math.radians(L.AL if new else 20))
    rc, ri = (L.A_CI * 10 / 19, L.A_CI * 9 / 19) if new else (5.05, 5.05); zc, zi = (10, 9) if new else (10, 10)
    mesh = lambda z1, z2: 1 - mu * math.pi * (1 / z1 + 1 / z2) / 2 / cb
    axle = lambda F, r: mu * F / al * r                        # torque lost on an axle of radius r under tooth force F
    q = 1.0                                                     # useful torque of each crank
    def crank_in(out_f):                                        # tooth force into a crank that drives a leg pair and passes out_f on
        net = q / rc; F = (q + out_f * rc) / rc
        for _ in range(20): F = (q + out_f * rc + axle(F + out_f, L.JR) + mu * net * tan * (L.RING_K + L.HALF + L.JR) / 2) / rc
        return F
    def idler_in(outs):                                         # an idler's thrusts cancel; what is left is the tilt couple on its ring
        o = sum(outs); F = o
        for _ in range(20): F = o + (axle(F + o, 1.5) + mu * o * tan * ri / 3.4 * L.RING_R * 0) / ri
        return F
    ec = mesh(zc, zi); f4 = crank_in(0) / ec; f3 = crank_in(idler_in([f4]) / ec) / ec; f1 = crank_in(0) / ec; f2 = crank_in(idler_in([f1]) / ec) / ec
    if new:
        # the tilt couple of the idlers: thrust x radius over the hub's length, on the ring's edge
        def tilt(f): return mu * f * tan * ri / 6.0 * L.RING_R / ri
        F = idler_in([f2, f3]) + tilt(f2 + f3); zp = L.TEETH["pinion"]["z"]; rp = L.A_PI * zp / (zp + 9); F = F * ri / (L.A_PI - rp) / mesh(zp, 9)
        return 4 * q / (F * rp + axle(F, 1.5) + mu * F * tan * 2.0)      # last: thrust on the gearbox's own bush, r 2 (assumed)
    F = idler_in([f2, f3]) / mesh(10, 13); rs = 6.5 * 1.01; T = F * rs + axle(F, 1.5); Fb = T / 8.5; Fb = (T + axle(Fb, 1.5)) / 8.5 / mesh(17, 14)
    return 4 * q / (Fb * 7.0)
for mu in (0.0, 0.2, 0.3):   # the gearbox's bush counted at the same friction as the plastic: the hard case
    a, b = train(mu, False), train(mu, True); print("friction %.1f: crank torque per unit at the motor %.2f now, %.2f new: x %.2f" % (mu, a, b, b / a))
mu = .3; F = TQ / (L.A_PI * L.TEETH["pinion"]["z"] / (L.TEETH["pinion"]["z"] + 9)); print("helix thrust at stall: %.1f N on the pinion, pushed %s; it goes into the gearbox, not on a wall" % (F * math.tan(math.radians(L.BETA)), "towards -x, the motor"))
