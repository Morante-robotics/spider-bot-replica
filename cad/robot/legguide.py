"""Leg guide at P (plan.json legs-on-pins, post-in-bracket, leg-posts; alternative «leg guide at P»; approved by
Morante 2026-12-16). Every number is a named parameter here; the probe that set it is named next to it
(scratchpad lg5 b1/b2, lg7 geo/sup, lg8 bed/bulge, lg9 g9u/wayon2/slide8, rv2 key).

  base   8 wedge supports (A1): a loft from inside the bowl wall to a cup under each P (r CUP_R, z CUP_Z0..CUP_TOP),
         cut by the cavity; a D-shaped socket (r SOCK_R, flat SOCK_FLAT) with a 90 deg cone seat; floor FLOOR_T with an
         M3 hole (STEEL); two flat pads on the cup top beside the post (down-stop); cups 5/6 grown and cut flat at BED_X.
  posts  8 printed posts (D-section r POST_R, flat at u -POST_FLAT = the bed face), cap CAP_* flush with the flat,
         0.8 cone at the bottom, M3 pilot r PILOT_R (teardrop) from below.
  legs   root widened to RAIL_HW across, a slot (post + TURN a side) swept over the post's path in the leg's frame
         (pitch flare included), upper lands at LAND_TOP under the cap, flat lower lands at LOW_LAND over the pads.
  body   notch tops raised to NOTCH_TOP, widths NOTCH_W per leg.
Local frame per leg L: origin P (PIV[L]) in plan, uw along the leg outwards, sw sideways (mean over the 24 poses), z up.
"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ROOT, HERE):
    if p not in sys.path: sys.path.insert(0, p)
from cad import fits as F
import layout as FE

TURN, LOC, STEEL, LP, WM = F.TURN.side, F.LOCATOR.side, F.STEEL.side, F.MOVING_PATH.side, F.WALL_MIN
PIV, A_ALL = FE.PIV, FE.A_ALL
PZ = float(PIV[0][2])                  # the pivot's height (all 8 legs)
NPOSE = 24
# ---- post (plan leg-posts)
POST_R = 2.85                          # Ø5.7 (plan; m3 button head Ø5.7 passes under the same Ø)
POST_FLAT = 2.5                        # the D's flat at u = -POST_FLAT (the bed face; the cap is flush with it)
POST_Z0 = 8.3                          # post's lower end (>= 0.3 over the socket floor, plan g2)
POST_CH = 0.8                          # 45 deg cone at the post's bottom edge (seats on the socket cone)
CAP_U0, CAP_U1 = -POST_FLAT, 0.5       # cap along u (3 along the leg, flush with the flat)
CAP_S = 4.6                            # cap half-width (9.2 across)
CAP_T = 1.2                            # cap thickness
CAP_TOP = 29.6                         # cap top z (Morante 2026-12-16; lands LAND_TOP)
CAP_CH = 1.0                           # the cap's 4 vertical corners chamfered 1.0 x 45 deg (clears the rear notches, lg9/wayon.py)
from cad.cots import m3 as _m3
PILOT_R = _m3.PILOT_R                  # M3 self-tapping pilot Ø2.8 (cad/cots/m3.py; coupon c4: no M3 into Ø2.4-2.6), teardrop point up as printed
PILOT_L = 9.0                          # pilot depth from the post's end: the M3x10 tip (z CUP_Z0 + 10 = 16.0) ends 0.3 short of the pilot's end (z 17.3)
PILOT_TIP = 1.7                        # the pilot teardrop's flat top at u (full point 1.98: 0.87 of wall to the post's round side; 1.15 now)
SCREW_L = 10.0                         # M3x10 ISO 7380 button head
BTN_R, BTN_H = 2.85, 1.65              # ISO 7380 M3 head Ø5.7 x 1.65
# ---- cup and socket in the base (plan base, post-in-bracket)
CUP_R = 5.05                           # cup outer r: socket r 3.05 + WALL_MIN (lg7 geo.py RC)
CUP_TOP = 13.9                         # cup top z (nothing of the wedge above it, g10)
CUP_Z0 = 6.0                           # cup floor's underside (the button head's seat; nothing below it, g10)
FLOOR_T = 2.0                          # floor thickness: socket floor at z 8.0
SOCK_R = POST_R + LOC                  # socket bore r 3.05 (fits.LOCATOR)
SOCK_FLAT = POST_FLAT + LOC            # the socket's flat at u = -2.7 (keys the post: the cap goes only across the slot)
SOCK_Z0 = CUP_Z0 + FLOOR_T             # 8.0: socket floor, 5.9 below the cup top (plan «5.9 deep»)
SEAT_Z1 = POST_Z0 + POST_R - (POST_R - POST_CH) + (SOCK_R - POST_R)   # z where the socket cone meets the bore: the post's 0.8 cone lies on it
HOLE_R = 1.5 + STEEL                   # M3 clearance through the floor Ø3.3 (fits.STEEL)
LEAD = 0.5                             # 45 deg lead-in at the socket mouth (rules 3.1)
ROOF_UP = {L: L < 4 for L in range(8)}   # (the roof points at world +x, the print's up: ROOF_ANG)
# base prints on its side, +u up for the right legs: those sockets get a 45 deg roof on +u (the left legs' D flat roofs theirs: 2.84 bridge)
ROOF_LIFT = 0.6                        # the roof's flat top this far past the bore's round (45 deg sides from the bore's tangent points; flat bridge 2*(r*sqrt2 - r - lift))
PAD_U = {L: ((0.5, 2.0) if L % 4 == 3 else (CAP_U0, CAP_U1)) for L in range(8)}   # pads along u: legs 3/7 outboard (lg9/g9u.py, g9)
PAD_S0, PAD_S1 = 3.35, 4.6             # pads across: beside the slot (TURN + 0.25 off the post) to the cup's chord (lg5/b2)
WEDGE_S_TOP, WEDGE_S_SLOPE = 7.0, 0.4  # wedge half-width at the bowl: 7 at the cup top, +0.4 per mm down (9.4 at z 8; lg7 geo.py)
WEDGE_FIL = 2.0                        # fillet >= 2 into the bowl (g10): the loft's bowl end widened by this
ROOF_LOBE = 0.75                       # cup round shifted this far toward the roof: wall >= WALL_MIN past the roof's flat top (2.15) and its corners (2.07; 0.6 left 1.92)
BED_X = -49.53                         # side print: the bed plane (cups 5/6 cut flat here, lg8/bed.py)
BED_CUPS = {5: 5.25, 6: 5.25}          # cups 5/6 grown to r 5.25 on the bed side (+-40 deg about -x, lg8/bulge.py)
# ---- legs (plan legs)
LAND_TOP = 27.62                       # upper lands under the cap (cap underside 28.4: TURN + drift + flare, lg5/b1)
LAND_DROP = {3: 0.20}                  # legs 3/7 (pitch 4..19.5 deg) lift the land 0.66 under the cap's -u corners at poses 18-19: 0.124
                                       # left (scratchpad m4/p3.py 2026-12-16); their upper lands 0.15 lower -> >= TURN
LOW_LAND = 15.5                        # flat lower lands (z at the mid pose), over the pads (lg5/b2)
SLOT_HW = POST_R + TURN                # slot half-width 3.1 (6.2 across)
RAIL_HW = 5.1                          # root widened to 10.2 across: rails 2.0 beside the slot
RAIL_END = 2.0                         # rails run this far past each slot end
K_MID = 12                             # mid pose: the lower lands are horizontal here
# ---- body notches (plan body; lg9/wayon2.py)
NOTCH_TOP = 30.5
NOTCH_W = {0: 12.0, 1: 12.0, 2: 13.5, 3: 16.0, 4: 12.0, 5: 12.0, 6: 13.5, 7: 16.0}
NOTCH_U = (-7.5, 15.0)                 # notch box along u (inside the shell .. outside it); -6 left the rails' inboard end 0.00-0.41 from its face (legs 1/5 poses 9-12, m4/p5.py)
NOTCH_Z0 = 22.0                        # notch box bottom: above the body's seat (joint.ZS 21.5), below today's notch roof (25.3)


def _leg_frame(L, k):
    import shells as SH
    return SH.leg_frame(L, k)


def xf(T, p): return np.asarray(p, float) @ T[:3, :3].T + T[:3, 3]


_FR = {}
def frame(L):
    """per leg: un, sn, upn (leg's neutral frame: un from the mean pin point to P), uw, sw (world, mean over the poses),
    the post axis's span along un and the pitch range (as lg4/m2a.py)."""
    if L in _FR: return _FR[L]
    Pw = np.asarray(PIV[L], float)
    Ts = [_leg_frame(L, k) for k in range(NPOSE)]
    An = np.mean([xf(np.linalg.inv(T), A_ALL[L, k]) for k, T in enumerate(Ts)], axis=0)
    un = (Pw - An) / np.linalg.norm(Pw - An); sn = np.cross([0, 0, 1.0], un); sn /= np.linalg.norm(sn); upn = np.cross(un, sn)
    sw = np.mean([T[:3, :3] @ sn for T in Ts], 0); sw[2] = 0; sw /= np.linalg.norm(sw); uw = np.cross(sw, [0, 0, 1.0])
    _FR[L] = dict(P=Pw, un=un, sn=sn, upn=upn, uw=uw, sw=sw, Ts=Ts)
    return _FR[L]


def local(L, u, s, z):
    """world points of local (u, s, z) about P (uw, sw, z)."""
    f = frame(L); u, s, z = np.broadcast_arrays(np.asarray(u, float), np.asarray(s, float), np.asarray(z, float))
    return np.stack([f["P"][0] + u * f["uw"][0] + s * f["sw"][0], f["P"][1] + u * f["uw"][1] + s * f["sw"][1], z], -1)


def post_axis_in_leg(L, z0=LOW_LAND - 2.0, z1=CAP_TOP):
    """the post's axis (world-vertical at P) in the leg's neutral frame per pose: array (24, 2, 3)."""
    f = frame(L); P = f["P"]; seg = np.array([[P[0], P[1], z0], [P[0], P[1], z1]])
    return np.array([xf(np.linalg.inv(T), seg) for T in f["Ts"]])


def slot_outline(L):
    """the slot's outline in the leg's (un, upn) plane about P: the post axis's sweep (segments z0..z1 over the poses)
    grown by SLOT_HW (shapely, mitre-limited, few sides). Returns (polygon coords [(a, b)], neutral P)."""
    from shapely.geometry import MultiLineString
    f = frame(L); P = f["P"]; ax = post_axis_in_leg(L, LOW_LAND - 3.0, CAP_TOP + 1.0)
    segs = [[(float((p - P) @ f["un"]), float((p - P) @ f["upn"])) for p in s] for s in ax]
    hull = MultiLineString(segs).convex_hull
    poly = hull.buffer(SLOT_HW, join_style=2, mitre_limit=1.5).simplify(0.05)
    return _ccw(poly)


def slot_span(L):
    """the post axis's u range (min, max) in the leg frame at the root's mid height, and the pitch range (deg)."""
    f = frame(L); ax = post_axis_in_leg(L, PZ, PZ); P = f["P"]
    u = [(s[0] - P) @ f["un"] for s in ax]
    pit = []
    for T in f["Ts"]:
        d = T[:3, :3].T @ [0, 0, 1.0]; pit.append(math.degrees(math.atan2(d @ f["un"], d @ f["upn"])))
    return (min(u), max(u)), (min(pit), max(pit))


def lower_land_pads(L):
    """the lowest z of the leg's lower-land plane (fixed in the leg, horizontal at K_MID at LOW_LAND) over the pads'
    footprint over the 24 poses, and per pose (lg5/b2, lg9/g9u.py). Pad top = that minimum - TURN."""
    f = frame(L); P = f["P"]; u0, u1 = PAD_U[L]
    fi = frame(L % 4); mx = np.array([-1.0, 1, 1]) if L >= 4 else np.ones(3)    # the left legs are the right ones mirrored: their lands too
    a, b = np.meshgrid(np.linspace(u0, u1, 7), np.r_[np.linspace(-PAD_S1, -PAD_S0, 4), np.linspace(PAD_S0, PAD_S1, 4)])
    fp = local(L, a.ravel(), b.ravel(), 0.0)
    Pi = fi["P"]; Ti = np.linalg.inv(fi["Ts"][K_MID]); pl = xf(Ti, [Pi[0], Pi[1], LOW_LAND]) * mx; nl = (Ti[:3, :3] @ [0, 0, 1.0]) * mx
    zz = []
    for T in f["Ts"]:
        p = xf(T, pl); n = T[:3, :3] @ nl
        zz.append((p[2] - (n[0] * (fp[:, 0] - p[0]) + n[1] * (fp[:, 1] - p[1])) / n[2]).min())
    return np.array(zz)


def pad_top(L): return float(lower_land_pads(L).min() - TURN)


# ---------------------------------------------------------------- BREP builders
def _plane(L, origin_z=0.0):
    from build123d import Plane
    f = frame(L); P = f["P"]
    return Plane(origin=(float(P[0]), float(P[1]), origin_z), x_dir=tuple(float(v) for v in f["uw"]), z_dir=(0, 0, 1))


def _ccw(g):
    """coords of a shapely polygon, counter-clockwise (so that extrude goes along +z of its plane)."""
    from shapely.geometry.polygon import orient
    return list(orient(g, 1.0).exterior.coords)[:-1]


def _dpoly(r, flat, n=48):
    """D section about the origin: circle r cut by u >= -flat (the flat on the -u side)."""
    from shapely.geometry import Point, box
    return _ccw(Point(0, 0).buffer(r, n // 4).intersection(box(-flat, -r - 1, r + 1, r + 1)))


def roof_angle(L):
    """angle (rad) in the leg's (u, s) plane of the base's print up (world +x): the roof's peak points there, not along u (legs tilt up to 10 deg)."""
    f = frame(L); return math.atan2(float(f["sw"][0]), float(f["uw"][0]))


def _roofed(r, flat, lift=None, ang=0.0, n=48):
    """the D bore section with a 45 deg roof toward the direction `ang` (rad, from +u): the circle's tangent points at +-45 deg
    from it joined by 45 deg sides to a flat top `lift` past r (lift None: the full point r*sqrt2, as the pilot's teardrop).
    Printed with that direction up, nothing hangs over 45 deg."""
    from shapely.geometry import Point, Polygon as SP, box
    from shapely import affinity
    k = r / math.sqrt(2); t = r * math.sqrt(2) if lift is None else r + lift
    w = r * math.sqrt(2) - t
    roof = SP([(k, -k), (t, -w), (t, w), (k, k)]) if lift is not None else SP([(k, -k), (t, 0), (k, k)])
    roof = affinity.rotate(roof, ang, origin=(0, 0), use_radians=True)
    return _ccw(Point(0, 0).buffer(r, n // 4).union(roof).intersection(box(-flat, -r - 1, r + 2, r + 1)))


def post_solid(L):
    """leg-post L in the robot frame (at its place): D-section column, cap, bottom cone, teardrop pilot."""
    from build123d import Polygon, extrude, Box, Pos, Align, Cylinder, Cone, Rot, Plane, Location
    pl = _plane(L)
    zc0 = CAP_TOP - CAP_T
    col = extrude(Plane.XY.offset(POST_Z0 + POST_CH - 0.02) * Polygon(*_dpoly(POST_R, POST_FLAT), align=None), zc0 - POST_Z0 - POST_CH + 0.03)
    cone = Pos(0, 0, POST_Z0) * Cone(POST_R - POST_CH, POST_R, POST_CH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    cone = cone & extrude(Plane.XY.offset(POST_Z0 - 0.1) * Polygon((-POST_FLAT, -5), (5, -5), (5, 5), (-POST_FLAT, 5), align=None), 2.0)
    c = CAP_CH; u0, u1, s = CAP_U0, CAP_U1, CAP_S
    cap = extrude(Plane.XY.offset(zc0) * Polygon((u0 + c, -s), (u1 - c, -s), (u1, -s + c), (u1, s - c), (u1 - c, s), (u0 + c, s), (u0, s - c), (u0, -s + c), align=None), CAP_T)
    post = col.fuse(cone, cap)
    # teardrop pilot: printed lying on the flat (u = -POST_FLAT down), the point toward +u
    td = _roofed(PILOT_R, 99.0, PILOT_TIP - PILOT_R)         # the teardrop's point cut flat at u PILOT_TIP (a 0.56 bridge): the post wall there stays >= 1.0
    pil = extrude(Plane.XY.offset(POST_Z0 - 0.1) * Polygon(*td, align=None), PILOT_L + 0.1)
    post = post.cut(pil)
    return pl.location * post


def screw_mesh(L):
    """post-screw L: M3x10 ISO 7380 button head, head under the cup floor (z CUP_Z0), shank up (trimesh)."""
    import trimesh
    P = frame(L)["P"]
    sh = trimesh.creation.cylinder(radius=1.5, height=SCREW_L, sections=24); sh.apply_translation([P[0], P[1], CUP_Z0 + SCREW_L / 2])
    hd = trimesh.creation.cylinder(radius=BTN_R, height=BTN_H, sections=32); hd.apply_translation([P[0], P[1], CUP_Z0 - BTN_H / 2])
    return trimesh.util.concatenate([sh, hd])


def wedge_add(L):
    """the cup and its wedge support (A1) for leg L, and the two pads (robot frame). The wedge is a loft from a section
    at the cup (|s| <= CUP_R) to a section 14 mm inboard (|s| from WEDGE_S_* + WEDGE_FIL); the caller cuts the cavity."""
    from build123d import Polygon, extrude, loft, Sketch, Plane, Cylinder, Pos, Align, Box, Location
    import shells as _s  # noqa
    f = frame(L); pl = _plane(L)
    r = BED_CUPS.get(L, CUP_R)
    cup = Pos(0, 0, CUP_Z0) * Cylinder(r, CUP_TOP - CUP_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    def sec(u, hw_top, hw_bot):
        return Plane(origin=(u, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * Polygon((-hw_bot, CUP_Z0), (hw_bot, CUP_Z0), (hw_top, CUP_TOP), (-hw_top, CUP_TOP), align=None)
    sb = WEDGE_S_TOP + WEDGE_S_SLOPE * (CUP_TOP - CUP_Z0)
    w = loft([sec(0.0, CUP_R - 0.3, CUP_R - 0.3), sec(-9.0, WEDGE_S_TOP, sb), sec(-16.0, WEDGE_S_TOP + WEDGE_FIL, sb + WEDGE_FIL)])
    pads = []
    pt = pad_top(L); u0, u1 = PAD_U[L]
    if pt > CUP_TOP + 0.05:
        for sg in (1, -1):
            pads.append(Pos((u0 + u1) / 2, sg * (PAD_S0 + PAD_S1) / 2, CUP_TOP - 0.2) * Box(u1 - u0, PAD_S1 - PAD_S0, pt - CUP_TOP + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    lobes = []
    if ROOF_UP[L]:   # the roof's peak (r + ROOF_LIFT toward the print's up) keeps WALL_MIN of cup round it: a second round shifted that way
        a = roof_angle(L)
        lobes.append(Pos(ROOF_LOBE * math.cos(a), ROOF_LOBE * math.sin(a), CUP_Z0) * Cylinder(r, CUP_TOP - CUP_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    sh = cup.fuse(w, *pads, *lobes)
    if L in BED_CUPS:   # cut flat at the bed plane (world x)
        sh = pl.location.inverse() * ((pl.location * sh) - Pos(BED_X - 20, 0, 0) * Box(40, 400, 400))
    return pl.location * sh


def socket_cut(L):
    """the socket (D bore, lead-in, cone seat) and the floor's M3 hole for leg L (robot frame)."""
    from build123d import Polygon, extrude, Plane, Cone, Cylinder, Pos, Align, Box
    pl = _plane(L)
    zs1 = SEAT_Z1
    roof = ROOF_UP[L]
    dsec = _roofed(SOCK_R, SOCK_FLAT, ROOF_LIFT, roof_angle(L)) if roof else _dpoly(SOCK_R, SOCK_FLAT)
    bore = extrude(Plane.XY.offset(zs1) * Polygon(*dsec, align=None), CUP_TOP + 3.0 - zs1)
    # lead-in: the D bore tapered 45 deg (a D loft, not a cone clipped by a box: the clipped cone's coarse STL put one chord
    # across the flat side, 0.0-0.1 from the post's flat at z 13.5-13.8; probe m4/d4.py 2026-12-16)
    lead = extrude(Plane.XY.offset(CUP_TOP - LEAD) * Polygon(*_dpoly(SOCK_R, SOCK_FLAT), align=None), LEAD + 0.3, taper=-45)
    rc0 = SOCK_R - (zs1 - SOCK_Z0)              # the 90 deg cone: r rises 1:1 from the floor to the bore
    cone = Pos(0, 0, SOCK_Z0) * Cone(max(rc0, HOLE_R + 0.01), SOCK_R, zs1 - SOCK_Z0 + 0.01, align=(Align.CENTER, Align.CENTER, Align.MIN))
    cone = cone & extrude(Plane.XY.offset(SOCK_Z0 - 0.1) * Polygon((-SOCK_FLAT, -9), (9, -9), (9, 9), (-SOCK_FLAT, 9), align=None), 3)
    if roof:   # the floor's Ø3.3 hole as a teardrop, point on +u
        hole = extrude(Plane.XY.offset(CUP_Z0 - 1) * Polygon(*_roofed(HOLE_R, 9.0, None, roof_angle(L)), align=None), FLOOR_T + 2.0)
    else:
        hole = Pos(0, 0, CUP_Z0 - 1) * Cylinder(HOLE_R, FLOOR_T + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return [pl.location * x for x in (bore, lead, cone, hole)]


def wedge_feature_boxes(L):
    """FEATURES (check 15) boxes in the robot frame: the cup's core, the socket's wall ring sample, the post's core."""
    def bb(u0, u1, s0, s1, z0, z1):
        p = local(L, [u0, u1, u0, u1], [s0, s0, s1, s1], 0.0); return [[float(p[:, 0].min()), float(p[:, 1].min()), z0], [float(p[:, 0].max()), float(p[:, 1].max()), z1]]
    return {"support": bb(-CUP_R + 0.6, -SOCK_R - 0.3, -1.2, 1.2, CUP_Z0 + 0.3, CUP_TOP - 0.3),
            "floor": bb(-SOCK_R + 0.3, -HOLE_R - 0.3, -0.8, 0.8, CUP_Z0 + 0.2, SOCK_Z0 - 0.2),
            "post": bb(-POST_FLAT + 0.3, POST_R - 0.6, -0.6, 0.6, POST_Z0 + PILOT_L + 0.5, CAP_TOP - CAP_T - 0.5)}   # above the pilot


# ---------------------------------------------------------------- legs (right legs 0..3, in the leg's neutral frame)
def leg_cutters(i):
    """for right leg i: (adds, cuts) in the leg's neutral (robot) frame: the rails (add), the slot, the upper lands, the
    lower lands (cut). Planes of the lands: horizontal at pose K_MID (the lower one at LOW_LAND, the upper at LAND_TOP)."""
    from build123d import Plane, Polygon, extrude, Box, Pos, Align, Location
    f = frame(i); P = f["P"]
    (ua, ub), _ = slot_span(i)
    T12i = np.linalg.inv(f["Ts"][K_MID]); P12 = xf(T12i, P)             # P at pose 12 in the neutral frame
    zl12 = xf(T12i, [P[0], P[1], LOW_LAND]); zu12 = xf(T12i, [P[0], P[1], LAND_TOP - LAND_DROP.get(i, 0.0)]); n12 = T12i[:3, :3] @ [0, 0, 1.0]
    un, sn = f["un"], f["sn"]
    outline = slot_outline(i)
    # slot: the outline in the (un, upn) plane through P (neutral), extruded across sn by +-SLOT_HW
    # the plane's y is z_dir x x_dir = sn x un = -upn: the outline's upn coordinate goes in negated (it was mirrored about P:
    # the slot leaned against the pitch and the post cut the root at its top +u and bottom -u, probe m4/p2.py 2026-12-16)
    plS = Plane(origin=tuple(P - sn * SLOT_HW), x_dir=tuple(un), z_dir=tuple(sn))
    slot = extrude(plS * Polygon(*[(a, -b) for a, b in outline[::-1]], align=None), 2 * SLOT_HW)   # reversed: counter-clockwise again
    # lands: boxes in the pose-12 frame of the land planes (x along the leg's u projected, normal n12)
    ul = un - (un @ n12) * n12; ul /= np.linalg.norm(ul); sl = np.cross(n12, ul)
    u_lo = min(ua, ub) - SLOT_HW - RAIL_END; u_hi = max(ua, ub) + SLOT_HW + RAIL_END
    def slab(origin, up, h):
        pl = Plane(origin=tuple(origin), x_dir=tuple(ul), z_dir=tuple(n12 if up else -n12))
        return pl * Pos((u_lo + u_hi) / 2 - ((origin - P) @ ul) * 0, 0, 0) * Box(u_hi - u_lo, 2 * (CAP_S + 1.5), h, align=(Align.CENTER, Align.CENTER, Align.MIN))
    upper = slab(zu12, True, 8.0)
    lower = slab(zl12, False, 8.0)
    # rails: the root widened to RAIL_HW across between the two land planes
    hz = float((zu12 - zl12) @ n12)
    plR = Plane(origin=tuple(zl12), x_dir=tuple(ul), z_dir=tuple(n12))
    rails = plR * Pos((u_lo + u_hi) / 2, 0, 0) * Box(u_hi - u_lo, 2 * RAIL_HW, hz, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return [rails], [slot, upper, lower], dict(span=(ua, ub), slot_len=u_hi - u_lo - 2 * RAIL_END)


# ---------------------------------------------------------------- body notches
def notch_cut(L, z0):
    """raised notch for leg L: |s| <= NOTCH_W/2, u NOTCH_U, z z0..NOTCH_TOP (robot frame)."""
    from build123d import Box, Pos, Align
    w = NOTCH_W[L]; u0, u1 = NOTCH_U
    return _plane(L).location * (Pos((u0 + u1) / 2, 0, z0) * Box(u1 - u0, w, NOTCH_TOP - z0, align=(Align.CENTER, Align.CENTER, Align.MIN)))


if __name__ == "__main__":
    for L in range(8):
        (ua, ub), (p0, p1) = slot_span(L); f = frame(L)
        print(f"leg {L}: P {np.round(f['P'], 2)} uw {np.round(f['uw'][:2], 3)} span {ua:+.2f}..{ub:+.2f} pitch {p0:.1f}..{p1:.1f} pad top {pad_top(L):.2f} "
              f"lower-land z {lower_land_pads(L).min():.2f}..{lower_land_pads(L).max():.2f}")
