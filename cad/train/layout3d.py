"""3D layout of the new train (phase size): every new part a simple solid of its true size at its place. Not the final
parts: no lead-ins, crush ribs, marks or fillets. What stays (crank centres, pins, keel screws, holder box) is imported
from cad/robot; clearances from cad/fits.py; the tooth forms are the choice of probes/teeth.py.
Robot frame, mm: x right, y back, z up; crank axes along x.   uv run --no-sync python cad/train/layout3d.py  -> out/*.stl"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ROOT, ROOT + "/cad", ROOT + "/cad/robot"):
    if p not in sys.path: sys.path.insert(0, p)
import trimesh
from manifold3d import CrossSection, Manifold, Mesh
from shapely.affinity import rotate as srot, translate as stra
from shapely.geometry import Point, Polygon, box as sbox
from shapely.ops import unary_union
from cad import fits as F
from cad.cots import m3, n20
import old_drive as D                                                  # the drive it was planned from (frozen); the built train: cad/robot/drive.py
import power as PW
SH = D.SH
OUT = os.path.join(HERE, "out"); ROBOT_OUT = os.path.join(ROOT, "cad", "robot", "out")

# ---------------- what stays: crank centres, throw, phases, pins (drive.py / shells.py)
Oy, Oz = D.Oy, D.Oz
PINR, PIN_X1, JR = D.PINR, D.PIN_X1, D.JR
A0 = [(D.A_ALL[i, 0], D.A_ALL[i + 4, 0]) for i in range(4)]            # pins at pose 0: +x leg i, -x leg i + 4
THROW = math.hypot(A0[0][0][1] - Oy[0], A0[0][0][2] - Oz)
PIN_ANG = [math.degrees(math.atan2(a[2] - Oz, a[1] - Oy[i])) for i, (a, _) in enumerate(A0)]

# ---------------- teeth (review 2026-12-28 and probes/pinion.py): module 1.4, 22.5 deg, helical 40 deg, thinned for the worst case
M, AL, BETA = 1.4, 22.5, 40.0
# two gear sets on the same axes, tips and hand; s: thickness at the pitch circle, standard pi m / 2 = 2.20; fat: what each may print fatter a flank
SETS = {"first": dict(fat=0.05, teeth={"crank": dict(z=10, s=1.80, ra=7.90, rf=5.43), "idler": dict(z=9, s=1.807, ra=7.45, rf=4.98),
                                       "pinion": dict(z=8, s=2.379, ra=7.13, rf=4.79)}),
        "spare": dict(fat=0.10, teeth={"crank": dict(z=10, s=1.70, ra=7.90, rf=5.33), "idler": dict(z=9, s=1.707, ra=7.45, rf=4.88),
                                       "pinion": dict(z=8, s=2.279, ra=7.13, rf=4.69)})}
SET = os.environ.get("GEARS", "first")                                 # GEARS=spare: every probe on the second set
TEETH = SETS[SET]["teeth"]
A_CI, A_PI = 13.63, 12.79                                              # centre distances crank-idler, pinion-idler
KEY = 0.10                                                             # gear on the crank's key, a side (new fit, assumed; crush ribs take the play up: crank 1 is its coupon)
FLAT, FLAT_CH = 1.9, 0.2                                                             # the crank's bed flat, below the plane of its axes
J_PLAY = math.sqrt((JR + F.TURN.side) ** 2 - (JR ** 2 - (FLAT - FLAT_CH) ** 2)) - (FLAT - FLAT_CH)   # bearing on the two edges over the flat's chamfer
ERR, FAT = 0.10, SETS[SET]["fat"]                                                  # centre error (assumed); teeth printed fatter a flank (journal Ø4.0 printed 3.9-4.0, measurements.csv; k1 measures it)
PLAY_CI = J_PLAY + F.STEEL.side + KEY + ERR
PLAY_PI = 2 * F.STEEL.side + F.MOTOR_SEAT.side / 2 + ERR                # shaft in the +x wall, idler on its screw, half the motor's seat; the pinion is pressed on (DSHAFT)

I = []
for a, b in zip(Oy, Oy[1:]):
    I.append(((a + b) / 2, Oz + math.sqrt(A_CI ** 2 - ((b - a) / 2) ** 2)))
MC = (I[1][0], I[1][1] + A_PI)

# ---------------- widths along x
W = F.WALL_MIN
WX0, WX1 = 3.40, 3.40 + W                                              # spine walls (they were 2.39 .. 4.39): room for the gears' discs
TH = F.GEAR_THRUST_CRANK.side
WB0, WB1 = WX1 + TH, WX1 + TH + W                                      # crank webs
BOSS = 0.25                                                            # thrust rings: on the wall towards a disc, on the hub at the other side
GC = GI = WX0 - TH                      # half widths: crank gear, idler
DISC = 0.6                                                             # disc under the teeth: it takes the bed, not the teeth
AX = 2 * TH + 0.05                              # tooth ends to the partner's disc: more than both axial plays
GD = GC - BOSS                                                         # disc side
RING_R, RING_K = 3.6, 4.9                                              # thrust ring radius: pinion and idlers; round the crank's key
CT = (-GD + DISC, GD - DISC - AX)                                      # crank teeth x
IT = (-GD + DISC + AX, GD - DISC)                                      # idler teeth x
OVERLAP = CT[1] - IT[0]
EPS_B = OVERLAP * math.tan(math.radians(BETA)) / (math.pi * M)         # what the helix adds to the contact ratio
KEY_X = WB0 - 0.1 - GC - GD                                             # the full key ends here: the gear clears the +x web before it lines up


def th_at(z, s, r):
    al = math.radians(AL); rb = M * z * math.cos(al) / 2; inv = lambda a: math.tan(a) - a
    return 2 * r * (s / (M * z) + inv(al) - inv(math.acos(min(1.0, rb / r))))


def raw(kind, grow=0.0):
    t = TEETH[kind]; z, s, ra, rf = t["z"], t["s"], t["ra"], t["rf"]; rb = M * z * math.cos(math.radians(AL)) / 2
    rs = np.r_[rf - 0.3, np.linspace(max(rb, rf), ra, 9)]; pts = []
    for k in range(z):
        c = 2 * math.pi * k / z; half = [th_at(z, s, max(r, rb)) / 2 / max(r, rb) for r in rs]
        pts += [(r * math.cos(c - h), r * math.sin(c - h)) for r, h in zip(rs, half)] + [(r * math.cos(c + h), r * math.sin(c + h)) for r, h in list(zip(rs, half))[::-1]]
    g = Polygon(pts).buffer(0).union(Point(0, 0).buffer(rf, 64))
    return g.buffer(grow, join_style=1) if grow else g


def cut(kind, mates):
    """tooth roots cleared by the partner itself, rolled round at the worst case (axes at their closest, teeth fatter)"""
    g = raw(kind); z = TEETH[kind]["z"]
    for mk, a, play in mates:
        zm = TEETH[mk]["z"]; mate = raw(mk, 2 * FAT); sw = []
        for t in np.linspace(-0.5, 0.5, 41):                         # one tooth pitch of rolling, in this gear's frame
            th = 360 / z * t                                          # this gear turns th; the mate -th z / zm
            m = srot(mate, 180 + 180 / zm - th * z / zm, origin=(0, 0)); m = stra(m, a - play, 0)
            sw.append(srot(m, -th, origin=(0, 0)))
        s = unary_union(sw)
        g = g.difference(unary_union([srot(s, 360 / z * k, origin=(0, 0)) for k in range(z)]))
    return max(g.geoms, key=lambda q: q.area) if g.geom_type != "Polygon" else g


PROFILE = {"crank": cut("crank", [("idler", A_CI, PLAY_CI)]), "idler": cut("idler", [("crank", A_CI, PLAY_CI), ("pinion", A_PI, PLAY_PI)]),
           "pinion": cut("pinion", [("idler", A_PI, PLAY_PI)])}


# ---------------- phases at pose 0, on the plane x = 0 (deg, tooth 0 from +y towards +z)
def _mate(na, ca, pa, nb, cb):
    ba = math.degrees(math.atan2(cb[1] - ca[1], cb[0] - ca[0])); u = na * (ba - pa) / 360
    return ba + 180 - 360 * (0.5 - u) / nb


C = [(y, Oz) for y in Oy]; PH = {"crank-gear-1": 0.0}
for _i in range(3):
    PH[f"idler-{_i+1}"] = _mate(10, C[_i], PH[f"crank-gear-{_i+1}"], 9, I[_i])
    PH[f"crank-gear-{_i+2}"] = _mate(9, I[_i], PH[f"idler-{_i+1}"], 10, C[_i + 1])
PH["pinion"] = _mate(9, I[1], PH["idler-2"], TEETH["pinion"]["z"], MC)
RATIO = {**{f"crank-{i+1}": 1.0 for i in range(4)}, **{f"crank-gear-{i+1}": 1.0 for i in range(4)}, **{f"idler-{i+1}": -10 / 9 for i in range(3)}, "pinion": 10 / TEETH["pinion"]["z"]}
CENTRE = {**{f"crank-{i+1}": C[i] for i in range(4)}, **{f"crank-gear-{i+1}": C[i] for i in range(4)}, **{f"idler-{i+1}": I[i] for i in range(3)}, "pinion": MC, "motor-shaft": MC}
RATIO["motor-shaft"] = RATIO["pinion"]

# ---------------- solids
X2 = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)      # local z -> x, local (x, y) -> (y, z)


def cs(poly):
    polys = [poly] if poly.geom_type == "Polygon" else list(poly.geoms)
    r = []
    for q in polys: r += [np.array(q.exterior.coords)[:-1]] + [np.array(h.coords)[:-1] for h in q.interiors]
    return CrossSection([a.astype("f8") for a in r], __import__("manifold3d").FillRule.EvenOdd)


def px(poly, x0, x1, twist=0.0, c=(0, 0)):
    """(y, z) outline from x0 to x1; twist: deg per mm about its origin, the outline true at x = 0; then moved to c"""
    if twist: poly = srot(poly, twist * x0, origin=(0, 0))
    m = cs(poly).extrude(x1 - x0, 16 if twist else 0, twist * (x1 - x0)).transform(X2)
    return m.translate((x0, c[0], c[1]))


def cx(y, z, r, x0, x1): return Manifold.cylinder(x1 - x0, r, r, 64).transform(X2).translate((x0, y, z))
def cz(x, y, r, z0, z1): return Manifold.cylinder(z1 - z0, r, r, 64).translate((x, y, z0))
def box(lo, hi): return Manifold.cube(tuple(float(b - a) for a, b in zip(lo, hi))).translate(tuple(float(v) for v in lo))
def turn(m, deg, c): return m.translate((0, -c[0], -c[1])).rotate((deg, 0, 0)).translate((0, c[0], c[1]))
TW = lambda kind: math.degrees(math.tan(math.radians(BETA)) / (M * TEETH[kind]["z"] / 2))


# crank, in (u, v): u from the axis towards the +x pin, v up from the bed flat; it prints on v = -FLAT
def stad(u0, u1, r): return unary_union([Point(u0, 0).buffer(r, 48), Point(u1, 0).buffer(r, 48), sbox(min(u0, u1), -r, max(u0, u1), r)])
def lying(p, g=0.0):
    """outline cut by the bed flat, its two edges chamfered FLAT_CH (first layer); g grows the bore instead"""
    if g: return p.intersection(sbox(-20, -FLAT - g, 20, 20))
    q = p.intersection(sbox(-20, -FLAT + FLAT_CH, 20, 20)); b = p.intersection(sbox(-20, -FLAT, 20, -FLAT + FLAT_CH))
    if b.is_empty or p.bounds[1] > -FLAT + .01: return p                   # the neck does not reach the flat
    l = p.intersection(sbox(-20, -FLAT - .001, 20, -FLAT + .001))
    if l.is_empty or l.bounds[2] - l.bounds[0] < 2 * FLAT_CH + .1: return p.intersection(sbox(-20, -FLAT, 20, 20))
    x0, _, x1, _ = l.bounds
    e = q.intersection(sbox(-20, -FLAT + FLAT_CH - .001, 20, -FLAT + FLAT_CH + .001)).bounds
    return q.union(Polygon([(x0 + FLAT_CH, -FLAT), (x1 - FLAT_CH, -FLAT), (e[2], -FLAT + FLAT_CH + .001), (e[0], -FLAT + FLAT_CH + .001)]))
HALF = THROW / 2                                                       # key: a stadium as long as the web, centred on the axis
NECK_R = 1.65                                                          # groove (it was 1.43): the bead stays off it over the whole bore play
RAMP = math.radians(20)                                                # groove's outer side: the leg's bead climbs it and comes off


def crank(i):
    gx0, gx1 = SH.snap_groove(i); q = []
    q.append(px(lying(stad(-HALF, HALF, JR)), -GD, KEY_X))                                            # full key
    q.append(px(lying(stad(0, HALF, JR)), KEY_X - 0.01, GC))                                          # what still lets the gear pass
    q.append(px(lying(Point(0, 0).buffer(JR, 48)), -WB0 - 0.01, WB0 + 0.01))                          # journals
    for s in (1, -1):
        q.append(px(lying(stad(0, s * THROW, JR)), *((WB0, WB1) if s > 0 else (-WB1, -WB0))))         # webs
        n = 8; rs = [(WB1 - 0.01, gx0, PINR), (gx0, gx1, NECK_R)]
        rl = (PINR - NECK_R) / math.tan(RAMP)
        rs += [(gx1 + rl * k / n, gx1 + rl * (k + 1) / n, NECK_R + (PINR - NECK_R) * (k + 1) / n) for k in range(n)]
        rs += [(gx1 + rl, PIN_X1 - 0.6, PINR), (PIN_X1 - 0.6, PIN_X1, PINR - 0.3)]
        for a, b, r in rs:
            a, b = (a, b + 0.001) if s > 0 else (-b - 0.001, -a); q.append(px(lying(Point(s * THROW, 0).buffer(r, 48)), a, b))
    return turn(Manifold.batch_boolean(q, __import__("manifold3d").OpType.Add), PIN_ANG[i], (0, 0)).translate((0, Oy[i], Oz))


CH = 0.4                                                               # bed chamfer (cad/dfm.py BED_CHAMFER)
def disc(c, r, side):
    """the disc under the teeth, chamfered at its bed face; side -1: bed towards -x"""
    a = Manifold.cylinder(CH, r - CH, r, 96) + Manifold.cylinder(DISC - CH + .01, r, r, 96).translate((0, 0, CH))
    return (a.transform(X2) if side < 0 else a.rotate((180, 0, 0)).transform(X2)).translate((side * GD, c[0], c[1]))


def spare_mark(m, c, deg, r0, r1, side):
    """the spare set's mark: one straight groove 0.8 x 0.5 across the hub's end face (up in the print, no support), nothing on the first set"""
    if SET != "spare": return m
    g = srot(sbox(r0, -0.4, r1 + 0.3, 0.4), deg, origin=(0, 0)); a, b = sorted((side * (GC - 0.5), side * (GC + 1))); return m - px(g, a, b, c=c)


def crank_gear(i):
    c, ph = C[i], PH[f"crank-gear-{i+1}"]
    g = px(srot(PROFILE["crank"], ph, origin=(0, 0)), *CT, twist=TW("crank"), c=c) + disc(c, TEETH["crank"]["ra"] - 0.1, -1) \
        + cx(*c, TEETH["crank"]["rf"], CT[1] - 0.01, GC - BOSS) + cx(*c, RING_K, CT[1], GC)
    bore = srot(lying(stad(-HALF, HALF, JR + KEY), KEY), PIN_ANG[i], origin=(0, 0)); g = g - px(bore, -GC - 1, GC + 1, c=c)
    for k in range(i + 1):                                               # its number in dots beside the key, on the face towards +x
        d = srot(Point((k - i / 2) * 1.9, 3.6).buffer(0.6, 24), PIN_ANG[i], origin=(0, 0)); g = g - px(d, GC - 0.5, GC + 1, c=c)
    return spare_mark(g, c, PIN_ANG[i] - 90, FLAT, RING_K, 1)             # beside the key's flat side, away from the dots


def idler(i):
    c = I[i]
    g = px(srot(PROFILE["idler"], PH[f"idler-{i+1}"], origin=(0, 0)), *IT, twist=-TW("idler"), c=c) + disc(c, TEETH["idler"]["ra"] - 0.1, 1) \
        + cx(*c, RING_R, -GI, IT[0] + 0.01)
    return spare_mark(g - cx(*c, m3.HOLE_R, -9, 9), c, 0, m3.SHANK_R, RING_R, -1)


D_R = n20.SHAFT_R + F.DSHAFT.side                                      # pinion pressed on the D shaft (coupon c10)


def pinion():
    c = MC
    g = px(srot(PROFILE["pinion"], PH["pinion"], origin=(0, 0)), *CT, twist=TW("pinion"), c=c) + disc(c, TEETH["pinion"]["ra"] - 0.1, -1) \
        + cx(*c, TEETH["pinion"]["rf"], CT[1] - 0.01, GC - BOSS) + cx(*c, RING_R, CT[1], GC)
    return spare_mark(g - px(Point(0, 0).buffer(D_R, 48).intersection(sbox(-5, -5, 5, D_R - n20.SHAFT_FLAT)), -9, 9, c=c), c, 0, n20.SHAFT_R, RING_R, 1)


# ---------------- frame: spine (walls, keel, motor tower with a bridge on top)
SLW = JR + F.TURN.side
YTOP = max(c[1] for c in I) + m3.HOLE_R + W                            # wall tops, over the idler axles
TOW = (Oy[1] + SLW, Oy[2] - SLW)                                       # tower between the slots of cranks 2 and 3
BR0 = MC[1] + TEETH["pinion"]["ra"] + PLAY_PI + F.GEAR_TIP.side         # bridge, over the pinion: it comes in along x with the motor
BR1 = BR0 + 5.6
MX1 = -(WX1 - 1.0)                                                     # gearbox face: the 10 mm shaft reaches 2.2 into the +x wall
KEEL_TOP = Oz - TEETH["crank"]["ra"] - PLAY_CI - 0.1                   # under crank 3's tip at its lowest
Y0, Y1 = Oy[0] - D.SPF + 1.8, Oy[3] + D.SPB - 0.5                      # 1.8 and 0.5 shorter than now: 0.5 or more to base and body
STEP_Z = D.SPB_STEP_Z - 1.0                                              # 1.0 lower: the unit slides back under the base's rear lip 1.0 up
Y1T = Oy[3] + SLW + W + 0.1                                            # rear fingers above the step
SCREW_M = [(TOW[0] + 2.6, (BR0 + BR1) / 2), (MC[0] + 3.74, (BR0 + BR1) / 2)]   # motor holder's two M3 x 6, along +x
RIB = (TOW[0] + 2.0, TOW[1] - 2.0, 3.0)                                # +x tower wall thickened outside: it carries the bridge alone
Y0T, Z0T = Oy[0] - SLW - W - 1.2, 19.0                                       # front fingers cut back above here: the body tips over them
TAB = (2.2, MC[0] + 3.74)                                              # holder's M3 x 6, down into the bridge


def spine():
    q = []
    for s in (1, -1):
        a, b = (WX0, WX1) if s > 0 else (-WX1, -WX0)
        q += [box((a, Y0, D.ZSP0), (b, Y1, STEP_Z)), box((a, Y0, STEP_Z - .01), (b, Y1T, YTOP)),
              box((a, -D.KY, D.ZKEEL0), (b, D.KY, D.ZSP0 + .01))]
    m = sum(q[1:], q[0]) + box((-WX1, -D.KY, D.ZKEEL0), (WX1, D.KY, KEEL_TOP)) + box((WX0, TOW[0], YTOP - .01), (WX1, TOW[1], BR0 + .01))
    m = m + box((-WX1, TOW[0], BR0), (WX1, TOW[1], BR1))
    zr = YTOP - .5
    m = m + cs(Polygon([(WX1 - .01, zr), (WX1 + RIB[2], zr + RIB[2]), (WX1 + RIB[2], BR1 - RIB[2]), (WX1 - .01, BR1)])).extrude(RIB[1] - RIB[0]).rotate((90, 0, 0)).translate((0, RIB[1], 0))
    front = cs(Polygon([(Y0 - 1, Z0T), (Y0, Z0T), (Y0T, Z0T + (Y0T - Y0)), (Y0T, YTOP + 1), (Y0 - 1, YTOP + 1)])).extrude(30).transform(X2).translate((-15, 0, 0))
    m = m - front
    # the two outer fingers end at the step: standing alone up to the wall top they would break in the hand; the caps' tongues go by the inner walls
    m = m - box((-9, -60, STEP_Z), (9, Oy[0], YTOP + 1)) - box((-9, Oy[3], STEP_Z), (9, 60, YTOP + 1))
    # thrust rings on the wall each disc faces: -x wall for the cranks, +x wall for the idlers
    for o in Oy: m = m + cx(o, Oz, RING_K, -WX0 - .01, -WX0 + BOSS)
    for c in I: m = m + cx(*c, RING_R, WX0 - BOSS, WX0 + .01)
    for o in Oy: m = m - cx(o, Oz, SLW, -9, 9) - box((-9, o - SLW, Oz), (9, o + SLW, YTOP + .02))
    for k, c in enumerate(I): m = m - cx(*c, m3.PILOT_R, -9, 0) - cx(*c, m3.HOLE_R, 0, 9)
    m = m - cx(*MC, m3.HOLE_R, 0, 12)                                                                  # the shaft's bearing, through
    for x, y, zh, L in D.KEEL_SCREWS: m = m - cz(x, y, m3.PILOT_R, 0, KEEL_TOP + 1)                   # keel pilots go through: no thin skin under crank 3
    for y, z in SCREW_M: m = m - cx(y, z, m3.PILOT_R, -9, -WX1 + 4.4)
    return m - cz(*TAB, m3.PILOT_R, BR1 - 4.4, BR1 + 1)


# ---------------- journal caps: two rails and two cross bars each, tongues in the slots, a lug each side on the idler's screw
CAP_H = 3.0; LUGX = WX1 + W + F.NEIGHBOUR.side; LUGR = m3.HOLE_R + W; TG = SLW - F.TURN.side
ZTG = Oz + JR + F.TURN.side


def cap(k):
    i, j, c = (0, 1, I[0]) if k == 0 else (2, 3, I[2])
    y0, y1 = (Oy[0] - SLW - W, TOW[0] - F.LOCATOR.side) if k == 0 else (TOW[1] + F.LOCATOR.side, Oy[3] + SLW + W)
    z1 = YTOP + CAP_H; q = []
    for s in (1, -1):
        a, b = (WX0, WX1) if s > 0 else (-WX1, -WX0); la, lb = (WX1 + F.NEIGHBOUR.side, LUGX) if s > 0 else (-LUGX, -WX1 - F.NEIGHBOUR.side)
        q += [box((a, y0, YTOP), (b, y1, z1))] + [box((a, Oy[n] - TG, ZTG), (b, Oy[n] + TG, YTOP + .01)) for n in (i, j)]
        q += [cx(*c, LUGR, la, lb), box((la, c[0] - LUGR, c[1]), (lb, c[0] + LUGR, z1)), box((min(la, s * WX1 - .01), c[0] - LUGR, YTOP + .2), (max(lb, s * WX1 + .01), c[0] + LUGR, z1))]
    bars = [(Oy[n] - TG, min(Oy[n] + TG, y1)) for n in (i, j)]
    if k == 1: bars[1] = (bars[1][0], y1)
    if k == 0: bars[0] = (y0, bars[0][1])
    for a, b in bars: q.append(box((-WX0 - .01, a, YTOP), (WX0 + .01, b, z1)))
    m = sum(q[1:], q[0])
    for e in I: m = m - cx(*e, TEETH["idler"]["ra"] + F.STEEL.side + F.GEAR_TIP.side, -WX0, WX0)
    m = m - cx(*MC, TEETH["pinion"]["ra"] + PLAY_PI + 0.2, -9, WX0) - cx(*c, m3.HOLE_R, -9, 9)
    m = m - box((-9, MC[0] - 9, MC[1] - 7.6), (-WX1 + F.NEIGHBOUR.side, MC[0] + 9, z1 + 1))           # clear of the motor holder: it bears on the spine only
    if k == 1: m = m - box((-2 - F.LOCATOR.side, PAD[0] - .5, z1 - 1.5), (2 + F.LOCATOR.side, y1 + 1, z1 + 1))       # groove for the holder's foot
    return m


# ---------------- motor holder: a square tube on a flange, lips behind the can; prints on the flange, no support
FL = (-WX1 - W, -WX1); MS = F.MOTOR_SEAT.side
MX0 = MX1 - n20.L


def motor_holder():
    y, z = MC; hy, hz = n20.W / 2 + MS, n20.H / 2 + MS; xr = MX0 - MS
    m = box((xr - W, y - hy - W, z - hz - W), (FL[1], y + hy + W, z + hz + W)) + box((FL[0], TOW[0] + .0, z + hz), (FL[1], y + hy + W, BR1)) \
        + box((FL[0], TOW[0], I[1][1]), (FL[1], TOW[1], z - hz)) - cx(*I[1], m3.BUTTON_HEAD_R + 0.5, -20, 0) - box((-20, I[1][0] - m3.BUTTON_HEAD_R - .5, 0), (0, I[1][0] + m3.BUTTON_HEAD_R + .5, I[1][1]))
    m = m - box((xr, y - hy, z - hz), (FL[1] + 1, y + hy, z + hz))
    m = m - box((xr - W - 1, y - hy, z - hz + 1.2), (xr + .01, y + hy, z + hz - 1.2))                # open behind: leads; lips 1.2 above and below
    for a, b in SCREW_M: m = m - cx(a, b, m3.HOLE_R, -20, 0)
    return m


# ---------------- cell holder: its box from power.py, new foot and tab
PAD = (Oy[3] - 1.0, Oy[3] + SLW + W)


def cell_holder():
    """as built by cad/robot/power.py: the plan drew the 9-cell box here, with its foot and tab"""
    return load(os.path.join(ROBOT_OUT, "cell-holder.stl"))


# ---------------- bought parts
def screw(p, axis, L, head="button"):
    r, h, _ = m3.HEADS[head]; m = Manifold.cylinder(L, 1.5, 1.5, 32) + Manifold.cylinder(h, r, r, 32).translate((0, 0, -h))
    if axis == "x": m = m.transform(X2)
    if axis == "-z": m = m.rotate((180, 0, 0))
    return m.translate(tuple(float(v) for v in p))


def motor(): return box((MX0, MC[0] - n20.W / 2, MC[1] - n20.H / 2), (MX1, MC[0] + n20.W / 2, MC[1] + n20.H / 2))
def shaft():
    return px(Point(0, 0).buffer(n20.SHAFT_R, 48).intersection(sbox(-5, -5, 5, n20.SHAFT_R - n20.SHAFT_FLAT)), MX1 - .01, MX1 + n20.SHAFT_L, c=MC)


SCREWS = {"axle-1": ((-LUGX, *I[0]), "x", 16.0, "button"), "axle-2": ((-WX1, *I[1]), "x", 10.0, "button"), "axle-3": ((-LUGX, *I[2]), "x", 16.0, "button"),
          "motor-screw-1": ((FL[0], *SCREW_M[0]), "x", 6.0, "button"), "motor-screw-2": ((FL[0], *SCREW_M[1]), "x", 6.0, "button"),
          "holder-screw": ((*TAB, BR1 + W), "-z", 6.0, "button"),
          **{f"keel-{k+1}": ((x, y, zh), "z", L, "socket") for k, (x, y, zh, L) in enumerate(D.KEEL_SCREWS)}}


def load(path):
    t = trimesh.load(path); t.merge_vertices()
    return Manifold(Mesh(np.asarray(t.vertices, "f4"), np.asarray(t.faces, "u4")))


def tri(m):
    q = m.to_mesh(); return trimesh.Trimesh(np.asarray(q.vert_properties)[:, :3], np.asarray(q.tri_verts), process=True)


PRINTED = {"spine": spine, **{f"crank-{i+1}": (lambda i=i: crank(i)) for i in range(4)}, **{f"crank-gear-{i+1}": (lambda i=i: crank_gear(i)) for i in range(4)},
           **{f"idler-{i+1}": (lambda i=i: idler(i)) for i in range(3)}, "pinion": pinion, "front-cap": lambda: cap(0), "rear-cap": lambda: cap(1),
           "motor-holder": motor_holder, "cell-holder": cell_holder}
BOUGHT = {"motor": motor, "motor-shaft": shaft, **{n: (lambda v=v: screw(*v)) for n, v in SCREWS.items()}}


# ---------------- coupon k1: the front half of the real train
K1_Y, LEG_K1 = 1.2, "leg-1"                                            # cut between slots 2 and 3, through the keel; the leg stub is leg 1's own end


def k1_spine():
    """the spine up to y K1_Y and the wall tops: slots 1, 2, idler 1, both walls tied by the keel; idler 2's holes stay unused"""
    return spine() ^ box((-WX1, -60, 0), (WX1, K1_Y, YTOP))


def k1_leg():
    """leg 1's end with the tube and the bead, 32 mm of arm to hold it by; prints as the leg does (@-130,0,0)"""
    return load(os.path.join(ROBOT_OUT, LEG_K1 + ".stl")) ^ box((0, -60, 0), (32, 60, 60))


K1 = {"k1-spine": k1_spine, "k1-leg-end": k1_leg}
K1_USES = ["k1-spine", "crank-1", "crank-2", "crank-gear-1", "crank-gear-2", "idler-1", "front-cap", "pinion", "k1-leg-end"]


def parts(): return {n: f() for n, f in {**PRINTED, **BOUGHT}.items()}
def at_pose(name, m, k):
    """part at crank pose k of 24 (motion.py: -15 deg a pose)"""
    return turn(m, -15.0 * k * RATIO[name], CENTRE[name]) if name in RATIO else m


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    print("idlers", np.round(I, 2).tolist(), "motor", np.round(MC, 2), "gearbox face x %.2f; walls x %.2f..%.2f, webs ..%.2f; wall top %.2f, bridge %.2f..%.2f, keel top %.2f" % (MX1, WX0, WX1, WB1, YTOP, BR0, BR1, KEEL_TOP))
    print("play: crank-idler %.2f, pinion-idler %.2f; tooth overlap %.2f, helix adds %.2f; key full x %.2f..%.2f; crank gears turned %s from their pins" % (PLAY_CI, PLAY_PI, OVERLAP, EPS_B, -GD, KEY_X, [round((PH[f'crank-gear-{i+1}'] - PIN_ANG[i]) % 36, 1) for i in range(4)]))
    if SET == "spare":                                                 # the second set alone: out/spare-*.stl
        for n in [k for k in PRINTED if k.startswith(("crank-gear", "idler", "pinion"))]:
            m = PRINTED[n](); t = tri(m); t.export(os.path.join(OUT, "spare-" + n + ".stl")); print("spare-%-14s bodies %d watertight %s %s mm %.2f g" % (n, len(m.decompose()), t.is_watertight, np.round(t.extents, 1), m.volume() * 1.24e-3))
        sys.exit()
    tot = 0
    for n, m in parts().items():
        t = tri(m); t.export(os.path.join(OUT, n + ".stl")); g = m.volume() * 1.24e-3
        if n in PRINTED: tot += g
        print("%-14s bodies %d watertight %s %s mm" % (n, len(m.decompose()), t.is_watertight, np.round(t.extents, 1)) + (" %.1f g" % g if n in PRINTED else ""))
    print("printed %.1f g (cell holder included)" % tot)
    g1 = 0
    for n, f in K1.items():
        m = f(); tri(m).export(os.path.join(OUT, n + ".stl")); print("%-14s bodies %d %s mm %.1f g" % (n, len(m.decompose()), np.round(tri(m).extents, 1), m.volume() * 1.24e-3))
    for n in K1_USES: g1 += abs(trimesh.load(os.path.join(OUT, n + ".stl")).volume) * 1.24e-3
    print("k1 %.1f g solid" % g1)
