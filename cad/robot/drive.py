"""Drive of cad/robot, approved by Morante 2026-12-28 (plan and its probes: cad/train): the N20's 8 T pinion drives idler 2, four
one-piece cranks with a slid-on 10 T helical gear each, three 9 T idlers on M3 screws, one spine, two caps, and the motor in its holder
as one unit on 2 M3 x 6. The N20 and the screws are hardware (meshes in drive_verify.py). A second set of gears with thinner teeth
(SPARE) is printed with it and stays out of the assembly.

Clearances only from cad/fits.py; crank centres, pins and phases from shells.py / motion.py; tooth forms chosen in cad/train/probes.
Robot frame, mm: x across (right legs +x), y along (front -y), z up; crank axes along x.

    uv run python drive.py [--part spine] [--fine] [--layout]
"""
import functools, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ROOT, ROOT + "/cad", HERE):
    if p not in sys.path: sys.path.insert(0, p)
from build123d import Box, Cone, Cylinder, Plane, Polygon, Polyline, Pos, Rot, Solid, extrude, make_face
from shapely.affinity import rotate as srot, translate as stra
from shapely.geometry import Point, Polygon as SPoly
from shapely.ops import unary_union
from cad import dfm, fits as F
from robotics_harness.cad import build as B
from cad.cots import m3, n20
import shells as SH                        # CL (layout.py), FE (S, P, patched pivots, A_ALL)
FE, CL, P, A_ALL = SH.FE, SH.CL, SH.P, SH.A_ALL
OUT = SH.OUT

# ---------------- what the printed base and legs fix: crank centres, throw, pins, keel
O = [FE.motion.pivot(i, P)[1] for i in range(4)]    # crank centres (motion.py)
Oy = [float(o[1]) for o in O]; Oz = float(O[0][2])
W = F.WALL_MIN
JR = 1.5 * FE.K                                     # crank journal Ø4.29 (TURN)
PINR = CL.PINR                                      # crank pin (legs' bore TURN over it)
PIN_X1 = SH.PIN_X1                                  # pin tip (|x|), set in shells.py (the legs' bore floor is cut from it)
THROW = math.hypot(A_ALL[0, 0][1] - Oy[0], A_ALL[0, 0][2] - Oz)
PIN_ANG = [math.degrees(math.atan2(A_ALL[i, 0][2] - Oz, A_ALL[i, 0][1] - Oy[i])) for i in range(4)]   # the +x pin; the -x pin is opposite
IPR = m3.SHANK_R
M3_HEAD_R, M3_HEAD_H = m3.SOCKET_HEAD_R, m3.SOCKET_HEAD_H
BTN_R, BTN_H = m3.BUTTON_HEAD_R, m3.BUTTON_HEAD_H
M3_PILOT_R, M3_HOLE_R = m3.PILOT_R, m3.HOLE_R
KY = CL.KY                                          # keel half-length (y)
ZSP0 = Oz - JR - F.TURN.side - W - 0.3 * FE.K       # wall bottom
# keel M3 x 5 from below: head in a counterbore of a base boss (shells.py), bearing on KEEL_BOSS_T; the keel stands on the boss tops
KEEL_SCREW_Y = (-KY + 1.8 * FE.K, KY - 1.8 * FE.K)
BASE_FLOOR = FE.BASE_WALL_R
KEEL_BOSS_T, KEEL_HEAD_Z, KEEL_LEN = F.WALL_MIN, M3_HEAD_H, m3.M3X5
KEEL_SCREWS = [(0.0, y, KEEL_HEAD_Z, KEEL_LEN) for y in KEEL_SCREW_Y]    # (x, y, z of the head's bearing face, length), shank up
ZKEEL0 = KEEL_HEAD_Z + KEEL_BOSS_T                  # keel foot on the boss tops

# ---------------- teeth (cad/train/probes teeth*.py, wedge.py): module 1.4, 22.5 deg, helix 40 deg, thinned for the worst case
M, AL, BETA = 1.4, 22.5, 40.0
# s: thickness at the pitch circle (standard pi m / 2 = 2.20); fat: what each flank may print fatter; same axes, tips and hand in both sets
SETS = {"first": dict(fat=0.05, teeth={"crank": dict(z=10, s=1.80, ra=7.90, rf=5.43), "idler": dict(z=9, s=1.807, ra=7.45, rf=4.98),
                                       "pinion": dict(z=8, s=2.379, ra=7.13, rf=4.79)}),
        "spare": dict(fat=0.10, teeth={"crank": dict(z=10, s=1.70, ra=7.90, rf=5.33), "idler": dict(z=9, s=1.707, ra=7.45, rf=4.88),
                                       "pinion": dict(z=8, s=2.279, ra=7.13, rf=4.69)})}
TEETH = SETS["first"]["teeth"]
ZT, ZI, ZP = TEETH["crank"]["z"], TEETH["idler"]["z"], TEETH["pinion"]["z"]
A_CI, A_PI = 13.63, 12.79                           # centre distances crank-idler, pinion-idler
KEY = F.KEY.side
FLAT, FLAT_CH = 1.9, 0.2                            # the crank's bed flat, this far below its axes; its edges' chamfer
J_PLAY = math.sqrt((JR + F.TURN.side) ** 2 - (JR ** 2 - (FLAT - FLAT_CH) ** 2)) - (FLAT - FLAT_CH)   # journal bearing on the two edges over the chamfer
ERR = 0.10                                          # centre error of the print (assumed)
PLAY_CI = J_PLAY + F.STEEL.side + KEY + ERR
PLAY_PI = 2 * F.STEEL.side + F.MOTOR_SEAT.side / 2 + ERR
I = [((a + b) / 2, Oz + math.sqrt(A_CI ** 2 - ((b - a) / 2) ** 2)) for a, b in zip(Oy, Oy[1:])]   # idler axes, over the crank line
MC = (I[1][0], I[1][1] + A_PI)                      # motor axis, over idler 2
# how far each turning part can move off its axis and along it, from its own bearings (drive_verify.play_clearance)
PLAY_R = {"crank": J_PLAY, "crank-gear": J_PLAY + KEY, "idler": F.STEEL.side, "pinion": F.STEEL.side}
PLAY_X = F.GEAR_THRUST_CRANK.side

# ---------------- widths along x
TH = F.GEAR_THRUST_CRANK.side
WX0, WX1 = 3.40, 3.40 + W                           # spine walls
WB0, WB1 = WX1 + TH, WX1 + TH + W                   # crank webs, just outside the walls
BOSS = 0.25                                         # thrust rings: on the wall towards a disc, on the hub at the other side
GC = WX0 - TH                                       # half-width of every gear
GD = GC - BOSS                                      # its disc side
DISC = 0.6                                          # disc under the teeth: it takes the bed, not the teeth
AX = 2 * TH + 0.05                                  # tooth ends to the partner's disc: more than both axial plays
RING_R, RING_K = 3.65, 4.9                          # thrust ring radius: idlers and pinion; round the crank's key
CT, IT = (-GD + DISC, GD - DISC - AX), (-GD + DISC + AX, GD - DISC)      # teeth along x: cranks and pinion; idlers
OVERLAP = CT[1] - IT[0]                             # working face width
HALF = THROW / 2                                    # key: a stadium as long as the web, centred on the axis
KEY_X = WB0 - 0.1 - GC - GD                         # the full key ends here: the gear clears the +x web before it lines up with the key
NECK_R = 1.65                                       # pin groove (Ø3.3). Its outer side: STEP_A up to the leg's bead (r SH.snap_bead_r, 0.05 inside the pin, measured
STEP_A, RAMP = math.radians(60), math.radians(4)    # on coupon c1), then a gentle ramp to the shoulder: the bead stops where the old square shoulder stopped it,
GROOVE_IN = (0.18, 0.18, 0.18, 0.24)                # and comes off along the ramp (leg_pull). A crank: how far inside the bead's margin the step starts, TURN still
                                                    # free to the bead (crank 4: 0.18, accepted for its legs 2026-11-23; there it keeps the play within 1.0)
TIP_CH = 0.6                                        # lead cone at the pin's tip


# ---------------- tooth outlines (shapely, y-z)
def th_at(z, s, r):
    al = math.radians(AL); rb = M * z * math.cos(al) / 2; inv = lambda a: math.tan(a) - a
    return 2 * r * (s / (M * z) + inv(al) - inv(math.acos(min(1.0, rb / r))))


def _raw(t, grow=0.0):
    z, s, ra, rf = t["z"], t["s"], t["ra"], t["rf"]; rb = M * z * math.cos(math.radians(AL)) / 2
    rs = np.r_[rf - 0.3, np.linspace(max(rb, rf), ra, 9)]; pts = []
    half = [th_at(z, s, max(r, rb)) / 2 / max(r, rb) for r in rs]
    for k in range(z):
        c = 2 * math.pi * k / z
        pts += [(r * math.cos(c - h), r * math.sin(c - h)) for r, h in zip(rs, half)] + [(r * math.cos(c + h), r * math.sin(c + h)) for r, h in list(zip(rs, half))[::-1]]
    g = SPoly(pts).buffer(0).union(Point(0, 0).buffer(rf, 64))
    return g.buffer(grow, join_style=1) if grow else g


@functools.lru_cache(None)
def profile(kind, which="first"):
    """the outline of a gear, its roots cleared by the partner itself rolled round at the worst case (axes at their closest, teeth fatter)"""
    T, fat = SETS[which]["teeth"], SETS[which]["fat"]; z = T[kind]["z"]; g = _raw(T[kind])
    mates = {"crank": [("idler", A_CI, PLAY_CI)], "idler": [("crank", A_CI, PLAY_CI), ("pinion", A_PI, PLAY_PI)], "pinion": [("idler", A_PI, PLAY_PI)]}[kind]
    for mk, a, play in mates:
        zm = T[mk]["z"]; mate = _raw(T[mk], 2 * fat); sw = []
        for t in np.linspace(-0.5, 0.5, 41):                         # one tooth pitch of rolling, in this gear's frame
            th = 360 / z * t
            sw.append(srot(stra(srot(mate, 180 + 180 / zm - th * z / zm, origin=(0, 0)), a - play, 0), -th, origin=(0, 0)))
        s = unary_union(sw); g = g.difference(unary_union([srot(s, 360 / z * k, origin=(0, 0)) for k in range(z)]))
    g = max(g.geoms, key=lambda q: q.area) if g.geom_type != "Polygon" else g
    return g.simplify(0.004)


# ---------------- phases at crank pose 0, on the plane x = 0 (deg, tooth 0 from +y towards +z)
def _mate(na, ca, pa, nb, cb):
    ba = math.degrees(math.atan2(cb[1] - ca[1], cb[0] - ca[0])); u = na * (ba - pa) / 360
    return ba + 180 - 360 * (0.5 - u) / nb


CRANK_C = [(y, Oz) for y in Oy]; PH = {"crank-gear-1": 0.0}
for _i in range(3):
    PH[f"idler-{_i+1}"] = _mate(ZT, CRANK_C[_i], PH[f"crank-gear-{_i+1}"], ZI, I[_i])
    PH[f"crank-gear-{_i+2}"] = _mate(ZI, I[_i], PH[f"idler-{_i+1}"], ZT, CRANK_C[_i + 1])
PH["pinion"] = _mate(ZI, I[1], PH["idler-2"], ZP, MC)
RATIO = {**{f"{n}-{i+1}": 1.0 for n in ("crank", "crank-gear") for i in range(4)}, **{f"idler-{i+1}": -ZT / ZI for i in range(3)}, "pinion": ZT / ZP}
CENTRE = {**{f"{n}-{i+1}": CRANK_C[i] for n in ("crank", "crank-gear") for i in range(4)}, **{f"idler-{i+1}": I[i] for i in range(3)}, "pinion": MC}


def twist(kind): return math.degrees(math.tan(math.radians(BETA)) / (M * TEETH[kind]["z"] / 2))      # deg a mm along x
def crank_angle(k): return -2 * math.pi * k / 24    # rad about +x (motion.py: the pins' angle falls 15 deg a pose)


# ---------------- solids
def box(lo, hi):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    return Pos(*((lo + hi) / 2)) * Box(*(hi - lo))


def cylx(y, z, r, x0, x1): return Pos((x0 + x1) / 2, y, z) * Rot(0, 90, 0) * Cylinder(r, x1 - x0)
def cylz(x, y, r, z0, z1): return Pos(x, y, (z0 + z1) / 2) * Cylinder(r, z1 - z0)
def conex(y, z, r0, r1, x0, x1): return Pos((x0 + x1) / 2, y, z) * Rot(0, 90, 0) * Cone(r0, r1, x1 - x0)      # r0 at x0


def fuse(shs):
    out = shs[0]
    for s in shs[1:]: out = out + s
    return out


def _prism_x(pts, x0, x1):
    """(y, z) polygon extruded along +x from x0 to x1."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * Polygon(*pts, align=None), amount=x1 - x0, dir=(1, 0, 0))


def _prism_y(pts, y0, y1):
    """(x, z) polygon extruded along +y from y0 to y1."""
    return extrude(Plane(origin=(0, y0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon(*pts, align=None), amount=y1 - y0, dir=(0, 1, 0))


def _prism_z(pts, z0, z1):
    return extrude(Plane(origin=(0, 0, z0)) * Polygon(*pts, align=None), amount=z1 - z0, dir=(0, 0, 1))


def rx(sh, deg, c):
    """turned deg about +x round the axis through (y, z) = c"""
    return Pos(0, *c) * Rot(deg, 0, 0) * Pos(0, -c[0], -c[1]) * sh


def stadium(u0, u1, r, x0, x1):
    a, b = min(u0, u1), max(u0, u1); q = cylx(a, 0, r, x0, x1)
    return q if b - a < 1e-6 else q + cylx(b, 0, r, x0, x1) + box((x0, a, -r), (x1, b, r))


def lying(u0, u1, r, x0, x1):
    """a stadium (or a round) along x cut by the bed flat, the flat's two long edges chamfered FLAT_CH against the first layer"""
    a, b = min(u0, u1), max(u0, u1); q = stadium(a, b, r, x0, x1) - box((x0 - 1, -20, -20), (x1 + 1, 20, -FLAT)); v = -FLAT + FLAT_CH
    h0, h1 = math.sqrt(r * r - FLAT ** 2), math.sqrt(r * r - v * v)
    for e, s in ((a, -1), (b, 1)):
        k = (h1 - h0 + FLAT_CH) / FLAT_CH                                 # the chamfer's line, run past both its ends
        q = q - _prism_x([(e + s * (h0 - FLAT_CH - k), -FLAT - 1), (e + s * (h1 + k), v + 1), (e + s * (h1 + k), -FLAT - 1)], x0 - 1, x1 + 1)
    return q


def helix(poly, phase, x0, x1, tw, c):
    """(y, z) outline swept along x and turned tw deg a mm, true at x = 0"""
    q = srot(poly, phase + tw * x0, origin=(0, 0)); f = make_face(Polyline(*list(q.exterior.coords)[:-1], close=True)).face()
    s = Solid.extrude_linear_with_rotation(f, center=(0, 0, 0), normal=(0, 0, x1 - x0), angle=tw * (x1 - x0))
    return Plane(origin=(x0, *c), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * Solid(s.wrapped)


MARK_DOT_D, MARK_DEPTH = 1.2, 0.5                   # marks: round dots, one a crank number (Morante 2026-12-05: digits blurred at 0.5)
_p = 0.8                                            # crank dots: dice pattern 1.6 apart, off the pin's root and inside the web's edge
CRANK_DOTS = {1: [(0, 0)], 2: [(-_p, -_p), (_p, _p)], 3: [(-_p, -_p), (0, 0), (_p, _p)], 4: [(-_p, -_p), (_p, -_p), (-_p, _p), (_p, _p)]}
CRANK_DOT_U = -0.2
GEAR_DOT_R, GEAR_DOT_STEP = 3.8, 25.0               # gear dots: on an arc beside the key, inside the thrust ring
SPARE_W, SPARE_D = 0.8, 0.5                         # the spare set's mark: one straight groove across the hub's end face


def crank_marks(i):
    q = fuse([cylx(CRANK_DOT_U + u, v, MARK_DOT_D / 2, WB1 - MARK_DEPTH, WB1 + 0.5) for u, v in CRANK_DOTS[i + 1]])
    return Pos(0, Oy[i], Oz) * Rot(PIN_ANG[i], 0, 0) * q


RIB_H, RIB_W, RIB_LEAD = KEY - 0.03, 0.6, 0.8       # crush ribs on the key: they take up fits.KEY, only over the key (the web passes the gear without them)


def crank(i, ribs=True):
    """crank i in (u, v): u from its axis towards the +x pin, v up from the bed flat; one piece: key, journals, webs, pins. Prints on the flat."""
    gx0, gx1 = SH.snap_groove(i); gx1 -= GROOVE_IN[i]; rb = SH.snap_bead_r(i); r1 = (rb - NECK_R) / math.tan(STEP_A); rl = r1 + (PINR - rb) / math.tan(RAMP); xt = PIN_X1 - TIP_CH
    assert gx1 + rl < xt - 0.3, "no shoulder left between the ramp and the tip"
    q = [lying(-HALF, HALF, JR, -GD, KEY_X), lying(0, HALF, JR, KEY_X, GC), lying(0, 0, JR, GC, WB0), lying(0, 0, JR, -WB0, -GD)]
    for s in (1, -1):                                                     # x pieces end to end, from the web out to the pin's tip
        u = s * THROW
        def sp(x0, x1, s=s): return (x0, x1) if s > 0 else (-x1, -x0)
        def cone(ra, rb, x0, x1, s=s, u=u): return conex(u, 0, *((ra, rb) if s > 0 else (rb, ra)), *sp(x0, x1)) - box((-20, -20, -20), (20, 20, -FLAT))
        q += [lying(0, u, JR, *sp(WB0, WB1)), lying(u, u, PINR, *sp(WB1, gx0)), cylx(u, 0, NECK_R, *sp(gx0, gx1)),
              cone(NECK_R, rb, gx1, gx1 + r1), cone(rb, PINR, gx1 + r1, gx1 + rl), lying(u, u, PINR, *sp(gx1 + rl, xt)), cone(PINR, PINR - 0.3, xt, PIN_X1)]
    c = fuse(q)
    if ribs:
        x0, x1 = -GD + 0.3, KEY_X
        def lead(r): return [(x0, r - 0.5), (x0, r), (x0 + 0.2, r + RIB_H), (x1 - RIB_LEAD, r + RIB_H), (x1, r), (x1, r - 0.5)]
        for s in (1, -1):
            c = c + _prism_z([(x, s * r) for x, r in lead(HALF + JR)], -RIB_W / 2, RIB_W / 2) + _prism_y(lead(JR), s * 1.2 - RIB_W / 2, s * 1.2 + RIB_W / 2)
    return Pos(0, Oy[i], Oz) * Rot(PIN_ANG[i], 0, 0) * c - crank_marks(i)


def disc(c, r, side):
    """the disc under the teeth, its rim chamfered on its bed face (x = side GD)"""
    ch = dfm.BED_CHAMFER; a, b, e = side * GD, side * (GD - ch), side * (GD - DISC)
    rim = conex(*c, r - ch, r, a, b) if side < 0 else conex(*c, r, r - ch, b, a)
    return rim + cylx(*c, r, min(b, e), max(b, e))


def round_lead(c, r, side):
    """a round bore's 45 deg lead on the bed face"""
    ch, k = dfm.BED_CHAMFER, 0.2; a, b = side * (GD + k), side * (GD - ch)
    return conex(*c, r + ch + k, r, a, b) if side < 0 else conex(*c, r, r + ch + k, b, a)


def hub_r(kind, which):
    """hub beside the teeth: just inside their roots (a cylinder on the roots' facets leaves slivers)"""
    return float(np.hypot(*np.array(profile(kind, which).exterior.coords).T).min()) - 0.05


def gear_marks(i):
    c = CRANK_C[i]; q = []
    for k in range(i + 1):
        a = math.radians(PIN_ANG[i] + 90 + (k - i / 2) * GEAR_DOT_STEP)
        q.append(cylx(c[0] + GEAR_DOT_R * math.cos(a), c[1] + GEAR_DOT_R * math.sin(a), MARK_DOT_D / 2, GC - MARK_DEPTH, GC + 0.5))
    return fuse(q)


def spare_mark(c, deg, r1, side):
    a, b = sorted((side * (GC - SPARE_D), side * (GC + 1)))
    return rx(box((a, c[0], c[1] - SPARE_W / 2), (b, c[0] + r1 + 1, c[1] + SPARE_W / 2)), deg, c)


def key_bore(i):
    """the crank's key grown by fits.KEY, opened BED_CHAMFER at 45 deg on the bed face (-GD)"""
    r, v, ch, xb = JR + KEY, -FLAT - KEY, dfm.BED_CHAMFER, -GD
    b = stadium(-HALF, HALF, r, -GC - 1, GC + 1) - box((-9, -20, -20), (9, 20, v))
    k = 0.2; x0, x1, r0 = xb - k, xb + ch, r + ch + k                      # the cone runs k past the face
    lead = conex(-HALF, 0, r0, r, x0, x1) + conex(HALF, 0, r0, r, x0, x1) + _prism_y([(x0, -r0), (x1, -r), (x1, r), (x0, r0)], -HALF, HALF)
    b = b + (lead - _prism_y([(x0, -20), (x1, -20), (x1, v), (x0, v - ch - k)], -20, 20))
    return Pos(0, *CRANK_C[i]) * Rot(PIN_ANG[i], 0, 0) * b


def crank_gear(i, which="first"):
    c, t = CRANK_C[i], SETS[which]["teeth"]["crank"]
    g = helix(profile("crank", which), PH[f"crank-gear-{i+1}"], *CT, twist("crank"), c) + cylx(*c, hub_r("crank", which), CT[1] - 0.2, GC - BOSS) + cylx(*c, RING_K, CT[1] - 0.2, GC)
    g = g + disc(c, t["ra"] - 0.1, -1) - key_bore(i) - gear_marks(i)
    return g - spare_mark(c, PIN_ANG[i] - 90, RING_K, 1) if which == "spare" else g


def idler(i, which="first"):
    c, t = I[i], SETS[which]["teeth"]["idler"]
    g = helix(profile("idler", which), PH[f"idler-{i+1}"], *IT, -twist("idler"), c) + cylx(*c, RING_R, -GC, IT[0] + 0.2)
    g = g + disc(c, t["ra"] - 0.1, 1) - cylx(*c, M3_HOLE_R, -9, 9) - round_lead(c, M3_HOLE_R, 1)
    return g - spare_mark(c, 0, RING_R, -1) if which == "spare" else g


PIN_LAND = 2.5                                      # the press: only this long, at the +x hub end; the rest turns free round, the D's flat drives all along


def pinion(which="first"):
    c, t = MC, SETS[which]["teeth"]["pinion"]; r = n20.SHAFT_R + F.DSHAFT.side; rb = n20.SHAFT_R + F.STEEL.side
    g = helix(profile("pinion", which), PH["pinion"], *CT, twist("pinion"), c) + cylx(*c, hub_r("pinion", which), CT[1] - 0.2, GC - BOSS) + cylx(*c, RING_R, CT[1] - 0.2, GC)
    zf, ch = c[1] + r - n20.SHAFT_FLAT, dfm.BED_CHAMFER                     # the D's flat, up; its lead follows it at 45 deg
    bore = cylx(*c, rb, -9, GC - PIN_LAND) + cylx(*c, r, GC - PIN_LAND, 9) - box((-9, c[0] - 5, zf), (9, c[0] + 5, c[1] + 5))
    lead = round_lead(c, rb, -1) - _prism_y([(-GD - 0.2, zf + ch + 0.2), (-GD + ch, zf), (-GD + ch, zf + 9), (-GD - 0.2, zf + 9)], c[0] - 9, c[0] + 9)
    g = g + disc(c, t["ra"] - 0.1, -1) - bore - lead
    return g - spare_mark(c, 0, RING_R, 1) if which == "spare" else g


# ---------------- spine: two walls, keel, and on the +x wall a tower with the bridge the motor holder and the cell holder screw to
SLW = JR + F.TURN.side                              # journal slot half-width
YTOP = max(c[1] for c in I) + M3_HOLE_R + W         # wall tops, over the idler axles
TOW = (Oy[1] + SLW, Oy[2] - SLW)                    # tower between the slots of cranks 2 and 3
BR0 = MC[1] + TEETH["pinion"]["ra"] + PLAY_PI + F.GEAR_TIP.side          # bridge, over the pinion: it comes in along x with the motor
BR1 = BR0 + 2 * (M3_PILOT_R + W)                     # the motor screws' pilots with a W wall over and under
MX1 = -(WX1 - 1.0); MX0 = MX1 - n20.L               # motor: gearbox face; the 10 mm shaft ends in the +x wall
KEEL_TOP = Oz - TEETH["crank"]["ra"] - PLAY_CI - 0.1                     # under crank 3's tip at its lowest
Y0, Y1 = Oy[0] - CL.SPF - 2.4, Oy[3] + CL.SPB + 1.0                      # wall ends: 0.5 or more to the base and the body
FINGER_Z = 20.0                                     # the walls' ends beside slots 1 and 4 stop here, just over the journals (drive_verify asserts their strength)
Y0T, Z0T = Oy[0] - SLW - W - 1.2, 19.0              # front corner cut at 45 deg above Z0T: the body tips over it
_ym = sum(TOW) / 2; SCREW_DY = BTN_R + 0.1                               # two heads side by side, 0.2 apart: 1.86 from pilot to the bridge's edges
SCREW_M = [(_ym - SCREW_DY, (BR0 + BR1) / 2), (_ym + SCREW_DY, (BR0 + BR1) / 2)]   # motor holder's two M3 x 6, along +x
RIB = (TOW[0] + 2.0, TOW[1] - 2.0, 3.0)             # +x tower wall thickened outside: it carries the bridge alone
TAB = (2.2, TOW[1] - M3_PILOT_R - W)                           # cell holder's M3 x 6, down into the bridge
M3_THREAD = 4.4                                     # pilot depth of an M3 x 6 through a W plate: 4 of thread, 0.4 past its tip


def spine():
    q = []
    for s in (1, -1):
        a, b = (WX0, WX1) if s > 0 else (-WX1, -WX0)
        q += [box((a, Y0, ZSP0), (b, Y1, FINGER_Z)), box((a, Oy[0], FINGER_Z - 0.01), (b, Oy[3], YTOP)), box((a, -KY, ZKEEL0), (b, KY, ZSP0 + 0.01))]
    q += [box((-WX1, -KY, ZKEEL0), (WX1, KY, KEEL_TOP)), box((WX0, TOW[0], YTOP - 0.01), (WX1, TOW[1], BR0 + 0.01)), box((-WX1, TOW[0], BR0), (WX1, TOW[1], BR1))]
    zr = YTOP - 0.5
    q.append(_prism_y([(WX1 - 0.01, zr), (WX1 + RIB[2], zr + RIB[2]), (WX1 + RIB[2], BR1 - RIB[2]), (WX1 - 0.01, BR1)], RIB[0], RIB[1]))
    m = fuse(q)
    # thrust rings on the wall each disc faces: -x wall for the cranks, +x wall for the idlers
    for o in Oy: m = m + cylx(o, Oz, RING_K, -WX0 - 0.01, -WX0 + BOSS)
    for c in I: m = m + cylx(*c, RING_R, WX0 - BOSS, WX0 + 0.01)
    zt = Z0T + (Y0T + 2 - Y0)
    m = m - box((-9, -60, FINGER_Z), (9, Oy[0], YTOP + 9)) - box((-9, Oy[3], FINGER_Z), (9, 60, YTOP + 9)) - _prism_x([(Y0 - 1, Z0T - 1), (Y0T + 2, zt), (Y0 - 1, zt)], -9, 9)
    for o in Oy: m = m - cylx(o, Oz, SLW, -9, 9) - box((-9, o - SLW, Oz), (9, o + SLW, YTOP + 0.02))
    for c in I: m = m - cylx(*c, M3_PILOT_R, -9, 0) - cylx(*c, M3_HOLE_R, 0, 9)
    m = m - cylx(*MC, M3_HOLE_R, 0, 12)                                              # the shaft's bearing, through
    for x, y, _zh, _L in KEEL_SCREWS: m = m - cylz(x, y, M3_PILOT_R, 0, KEEL_TOP + 1)     # through: no thin skin under crank 3
    for y, z in SCREW_M: m = m - cylx(y, z, M3_PILOT_R, -9, -WX1 + M3_THREAD)
    return m - cylz(*TAB, M3_PILOT_R, BR1 - M3_THREAD, BR1 + 1)


# ---------------- journal caps: two rails and two cross bars each, tongues in the slots, a lug each side on the idler's screw
CAP_H = 3.0; CAP_TOP = YTOP + CAP_H; CAP_IN = F.NEIGHBOUR.side + 0.05
# the cap's ears, down the walls' outer faces on idlers 1 and 3's screws (one broke on the bench, 2.0 x 7.3, across a layer: Morante 2026-12-29)
AXLE_SEAT = WX1 + F.NEIGHBOUR.side + W               # |x| of the screw head's bearing face on the -x ear, W of ear under it
EAR_T = m3.M3X16 - (AXLE_SEAT + WX1 + F.NEIGHBOUR.side)   # 2.9: the M3x16's tip ends flush with the +x ear's outer face
LUGX = WX1 + F.NEIGHBOUR.side + EAR_T                # ears' outer faces; the -x one is counterbored down to AXLE_SEAT
EAR_HW, EAR_FLARE = 6.0, 1.0                         # half-width in y; 45 deg flare each side into the rail: the root is 2 (EAR_HW + EAR_FLARE)
EAR_CB_R = BTN_R + F.STEEL.side                      # the button head's counterbore
EAR_END, EAR_CH = EAR_CB_R + 1.0, 2.5                # the ear's end this far under its axis; its corners cut at 45 deg
EAR_ROOT = YTOP + 0.2                                # under this z the ear stands free
TIP_LEAD = 0.5                                       # lead cone where the screw's tip enters the +x ear
TG = SLW - F.TURN.side; ZTG = Oz + JR + F.TURN.side                      # tongue half-width; its foot over the journal
FOOT_Y = (Oy[3] - TG + 0.1, Oy[3] - TG + 4.1)                            # cell holder's foot, on the rear cap's last bar
FOOT_RIB = (2.0, 0.8)                                                    # its rib: half-width, depth; the groove leaves W of cap under it


def cap(k):
    i, j, c = (0, 1, I[0]) if k == 0 else (2, 3, I[2])
    y0, y1 = (Oy[0] - SLW - W, TOW[0] - F.LOCATOR.side) if k == 0 else (TOW[1] + F.LOCATOR.side, Oy[3] + SLW + W)
    q = []
    for s in (1, -1):
        a, b = (WX0, WX1) if s > 0 else (-WX1, -WX0); la, lb = (WX1 + F.NEIGHBOUR.side, LUGX) if s > 0 else (-LUGX, -WX1 - F.NEIGHBOUR.side)
        q.append(box((a, y0, YTOP), (b, y1, CAP_TOP)))
        q += [box((a, Oy[n] - TG, ZTG), (b, Oy[n] + TG, YTOP + 0.01)) for n in (i, j)]
        y, z, hw, rw = c[0], c[1] - EAR_END, EAR_HW, EAR_HW + EAR_FLARE
        q += [_prism_x([(y - hw + EAR_CH, z), (y + hw - EAR_CH, z), (y + hw, z + EAR_CH), (y + hw, EAR_ROOT - EAR_FLARE), (y + rw, EAR_ROOT), (y + rw, CAP_TOP),
                        (y - rw, CAP_TOP), (y - rw, EAR_ROOT), (y - hw, EAR_ROOT - EAR_FLARE), (y - hw, z + EAR_CH)], la, lb),
              box((min(la, s * WX1 - 0.01), y - rw, EAR_ROOT), (max(lb, s * WX1 + 0.01), y + rw, CAP_TOP))]
    bars = [(Oy[n] - TG, min(Oy[n] + TG, y1)) for n in (i, j)]
    if k == 0: bars[0] = (y0, bars[0][1])
    else: bars[1] = (bars[1][0], y1)
    q += [box((-WX0 - 0.01, a, YTOP), (WX0 + 0.01, b, CAP_TOP)) for a, b in bars]
    m = fuse(q)
    for e in I: m = m - cylx(*e, TEETH["idler"]["ra"] + F.STEEL.side + F.GEAR_TIP.side, -WX0, WX0)
    m = m - cylx(*MC, TEETH["pinion"]["ra"] + PLAY_PI + 0.2, -9, WX0) - cylx(*c, M3_HOLE_R, -LUGX - 1, LUGX + 1)
    xi = WX1 + F.NEIGHBOUR.side
    m = m - cylx(*c, EAR_CB_R, -LUGX - 1, -AXLE_SEAT) - conex(*c, M3_HOLE_R + TIP_LEAD, M3_HOLE_R, xi - 0.01, xi + TIP_LEAD)
    m = m - box((-9, MC[0] - 9, MC[1] - 7.6), (-WX1 + F.LOCATOR.side + 0.1, MC[0] + 9, CAP_TOP + 1))      # clear of the motor holder: it bears on the spine only
    # the cap floats NEIGHBOUR along x: beside the turning hubs its inner faces stand back CAP_IN, so that a hub's ring runs on the wall and never on the cap
    for n in (i, j): m = m - cylx(Oy[n], Oz, RING_K + J_PLAY + KEY + F.LOCATOR.side, -WX0 - CAP_IN, WX0 + CAP_IN)
    m = m - cylx(*c, RING_R + F.STEEL.side + F.LOCATOR.side, -WX0 - CAP_IN, WX0 + CAP_IN)
    if k == 1:
        g = FOOT_RIB[0] + F.LOCATOR.side; m = m - box((-g, FOOT_Y[0] - 0.5, CAP_TOP - (CAP_H - W)), (g, y1 + 1, CAP_TOP + 1))
    return m


# ---------------- motor holder: a square tube on a flange, lips behind the can; prints on the flange
FL = (-WX1 - W, -WX1); MS = F.MOTOR_SEAT.side; LIP_H = 1.2


def motor_holder():
    y, z = MC; hy, hz = n20.W / 2 + MS, n20.H / 2 + MS; xr = MX0 - MS; hr = BTN_R + 0.5; yi, zi = I[1]
    m = fuse([box((xr - W, y - hy - W, z - hz - W), (FL[1], y + hy + W, z + hz + W)), box((FL[0], SCREW_M[0][0] - M3_HOLE_R - W, z + hz), (FL[1], y + hy + W, BR1)),
              box((FL[0], TOW[0], zi), (FL[1], TOW[1], z - hz))])
    m = m - cylx(yi, zi, hr, -20, 0) - box((-20, yi - hr, zi - 1), (0, yi + hr, zi))                     # over idler 2's screw head
    m = m - box((xr, y - hy, z - hz), (FL[1] + 1, y + hy, z + hz))
    m = m - box((xr - W - 1, y - hy, z - hz + LIP_H), (xr + 0.01, y + hy, z + hz - LIP_H))               # open behind for the leads
    for a, b in SCREW_M: m = m - cylx(a, b, M3_HOLE_R, -20, 0)
    return m


HOLDER_Y1 = MC[0] + n20.W / 2 + MS + W              # motor holder's rear face: the cell box stands behind it
POWER_IFACE = dict(BRIDGE_TOP=BR1, BRIDGE_Y=TOW, TAB=TAB, CAP_TOP=CAP_TOP, FOOT_Y=FOOT_Y, FOOT_RIB=FOOT_RIB, HALF_X=WX1, HOLDER_Y1=HOLDER_Y1)

PARTS = {"spine": spine, **{f"crank-{i+1}": (lambda i=i: crank(i)) for i in range(4)}, **{f"crank-gear-{i+1}": (lambda i=i: crank_gear(i)) for i in range(4)},
         **{f"idler-{i+1}": (lambda i=i: idler(i)) for i in range(3)}, "pinion": pinion, "front-cap": lambda: cap(0), "rear-cap": lambda: cap(1),
         "motor-holder": motor_holder,
         **{f"spare-crank-gear-{i+1}": (lambda i=i: crank_gear(i, "spare")) for i in range(4)}, "spare-idler": lambda: idler(1, "spare"), "spare-pinion": lambda: pinion("spare")}
SPARE = {n: (3 if n == "spare-idler" else 1) for n in PARTS if n.startswith("spare-")}     # printed, not assembled: how many of each


def leg_pull(i=0, mus=(0.2, 0.35)):
    """N to pull leg i off its pin, tube square to it (poses 0 or 12): thick-ring estimate of cad/train/probes/strength3v.py, for two frictions"""
    from robotics_harness.cad import strength as ST
    ri, ro = SH.snap_bead_r(i), SH.END_RS[i]; t, r = ro - ri, (ro + ri) / 2; d = PINR - ri
    n = 2 * math.pi * 2 * d * ST.E_XY.value * (6.0 * t ** 3 / 12) / (3 * r ** 3)
    return [n * (math.tan(RAMP) + m) / (1 - m * math.tan(RAMP)) for m in mus]


def layout():
    print(f"O y {np.round(Oy, 2)} z {Oz:.2f}; idlers {np.round(I, 2).tolist()}; motor {np.round(MC, 2)}, gearbox face x {MX1}; walls x {WX0}..{WX1}, webs ..{WB1}, z {ZSP0:.2f}..{YTOP:.2f}")
    print(f"play crank-idler {PLAY_CI:.2f}, pinion-idler {PLAY_PI:.2f}; tooth overlap {OVERLAP:.2f}; bridge z {BR0:.2f}..{BR1:.2f}, cap top {CAP_TOP:.2f}, keel top {KEEL_TOP:.2f}; leg off its pin {leg_pull()[0]:.0f}-{leg_pull()[1]:.0f} N")


def write_all(names=None, fine=None):
    for n in names or PARTS:
        sh = PARTS[n](); B.export(n, sh, OUT, fine=fine)
        print(f"    {n}: {len(sh.solids())} solid(s), valid {sh.is_valid}, {sh.volume * 1.24e-3:.2f} g solid", flush=True)


if __name__ == "__main__":
    a = B.part_args(__doc__, PARTS, extra=lambda ap: ap.add_argument("--layout", action="store_true"))
    layout()
    if not a.layout: write_all(a.part, a.fine)
