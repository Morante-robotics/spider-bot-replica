"""body-on-base joint (plan.json joint «body-on-base», approved 2026-12-15): two Ø4 pins on the body's front wall drop
into sockets on the base's wall bosses (fits.TURN; +x round, -x a slot), three flat seats (the pins' shoulders and a
back pad on the cup top), the two front snap hooks (shells.snap_geometry, unchanged catch) and a back hook: the tab's
foot under a rib on the cup's outer face. Every number is a named parameter below; the probe that set it is
scratchpad j/d2.py (2026-12-15), run on the printed STLs. Robot frame, mm; angles a in deg about C, 0 = front (-y),
+90 = +x. Features are few-faced solids: convex hulls of a few points, ruled lofts through quad sections, revolves."""
import os, hashlib, math
import numpy as np
from build123d import (Solid, Shell, Face, Wire, Vector, Pos, Box, Cylinder, Cone, Plane, Polygon, extrude, revolve,
                       Axis, Align)
from scipy.spatial import ConvexHull
from cad import fits as F

C = np.array([0.0, -5.0])                         # the bowl's axis (x, y): the probe's polar centre
LOC, WIN, TURN, LEGP = F.LOCATOR.side, F.WINDOW.side, F.TURN.side, F.MOVING_PATH.side
MIN = (Align.CENTER, Align.CENTER, Align.MIN)
LO = (Align.MIN, Align.MIN, Align.MIN)
# ---- front pins (body) and sockets (base): d2.py
PA = 27.0                    # pin angle +-PA: the base wall is full height there and the leg band >= 5.5 mm (probe p5)
PIN_RC = 39.8                # pin axis radius about C: (-18.07, -40.46) / (18.07, -40.46)
PIN_R = 2.0                  # Ø4 pin (rules 3.2: pegs >= Ø4)
PIN_L, PIN_CH = 3.5, 0.6     # pin length under the shoulder, tip chamfer (lead-in)
ZS = 21.5                    # seat z: the pad's underside (shoulder) on the socket boss top, under the body's lowest point there
PAD_R = PIN_R + 2.0          # pad disk round the pin (2.0 wall)
PAD_H = 2.0                  # pad thickness
ROOT = 1.5                   # pad's root block grown into the body wall past its inner face
FIL = 0.5                    # 45 deg root fillet stand-in at the pin's root
HOLE_R = PIN_R + F.PIN_SOCKET.side   # socket bore r 2.20 (fits.PIN_SOCKET 0.20, coupon c14 test 5 row 20, Morante 2026-12-18; was TURN 0.25)
SLOT = 0.5                   # the -x socket is a slot +-SLOT in x (two located pins would over-constrain)
SOCK = 4.2                   # socket depth below ZS
LEAD = 0.6                   # 45 deg lead-in at the socket mouth (rules 3.1: 0.5-1)
BOSS_W = HOLE_R + 2.0        # boss outer r (2.0 wall round the bore)
BOSS_R0, BOSS_R1 = 38.0, 42.2   # the boss's web to the base wall (radii about C), +-BOSS_DA
BOSS_DA = 4.5
# ---- back: rib on the cup's outer face (base), hook = the tab's foot under it (body), back pad on the cup top (body)
ZC = 21.0                    # rib's catch face z (the hook's top is TURN under it)
RP, RH = 1.5, 0.3            # rib protrusion (+y), end-face height (then a 45 deg ramp back to the face)
HX = 8.0                     # rib half-width
RELIEF_X = 19.5              # tab-foot relief half-width (the whole foot under the tilt, plan edit 3)
ZB = 25.7                    # cup top z: the back pad's seat
YP0 = 33.0                   # back pad's front edge (the cup top spans y 31..36)
PADB_X = 7.0                 # back pad half-width
PADB_ROOT = 1.0              # back pad rooted this far below its seat into the tab
# ---- clears on the body (d2.py)
FRONT_A = 62.0               # front arc: the body's rim at the base's top + LOCATOR over the base's true inner face, |a| <= FRONT_A
BACK_A = (148.0, 212.0)      # back wrap: WINDOW off the base's outer face
CORNER = ((140.5, 147.5), (212.5, 219.5), 46.5, 52.8, 20.0, 26.7)    # rear corners (a0, a1) x2, r0, r1, z0, z1
LEDGE = ((33.0, 47.0), (313.0, 327.0), 35.0, 42.6, 22.0, 27.2)        # +-40 deg ledges
FILL_A, FILL_R, FILL_Z1 = (29.0, 36.2), (41.0, 43.2), 29.5            # rim fill: the front corner of the leg-0/4 notch
FILL_Z0, FILL_K, FILL_A0 = 24.0, 1.72, 33.5                            # its bottom: 0.5 off the window strip's slanted edge
POST = ((117.0, 129.0), (231.0, 243.0), 49.0, 51.0, 28.0, 32.0)       # base: rear posts' top trims (the rim touched their edge)
HOOK_CH = 0.7                # front hooks' lower outer edge chamfer (45 deg, under the 0.8 hook: the catch face stays)
# ---- seam lips (check 14 CLOSED, 2026-12-15): a skirt on the body hanging LOC inside the base's inner face behind every rim
# seam the front window sees, so no straight line passes body + base there (a labyrinth). Front arc: from the centre to
# the socket bosses (boss edge at a 20.6), bridged over the base's top into the body wall; leg-0/4 window strip: from the
# boss's reach (a 33.4) past the strip's slanted top, rooted up into the fill / the body over the strip.
LIP_FRONT_A = 19.5           # |a| <= this (the boss cylinder starts at 27 - 6.4 = 20.6 at PIN_RC)
LIP_STRIP_A = (33.5, 43.5)   # |a| in this (the ray at x 25.7, z 27 crosses the lip at a ~43)
LIP_WIN = (40.0, 24.3)       # past |a| 40 the lip stays above z 24.3: the leg window's front face (y -33, z <= 24.0) stands inside the strip face
LIP_T = 1.4                  # lip thickness along r (3 lines of 0.4 across the strip lip's ~35 deg lean)
LIP_H = 1.5                  # front lip under the base's top
LIP_HS = 2.5                 # strip lip under the lowest base top within +-LIP_ENV (the strip's step drops to z 24 at a 33.5)
LIP_ENV = 3.0                # deg: envelope of the base top the strip lip is sized from
LIP_BR = 1.0                 # front bridge: thickness over the base's top (LOC over it), 45 deg top, LIP_IN into the body wall
LIP_IN = 1.0
# ---- strap screw relief (the way off: the eye block's back-bottom edge, y -17 z 54.8, sweeps past the M3 head's top
# front edge at ~3.7 deg of tilt): a 45 deg chamfer along x over the head's width.
# The printed body has it; its screw went with the old train (cad/train/old_drive.py): frozen numbers, the body does not change
STRAP_X, STRAP_Y, STRAP_ZS1, STRAP_HEAD_R = -1.0, -11.986431564159188, 55.70488871678428, 2.75
SCREW_CH = 2.2               # chamfer leg (the head's corner passes the 2.2 chamfer face >= 1.0 off: scratchpad j2/scr.py)
SCREW_XM = 0.75              # x margin each side of the head
# ---- the way on / off at crank pose KC (tilt about the back catch, slide, lift): j3
TILT, TILT_MAX, SLIDE, CATCH_LIFT = 6.0, 8.0, 1.4, TURN
TAB_Y = 36.5                 # the tab's front face y (body_features reads it off the body as tabf and asserts it): the tilt's pivot
# ---- front of the joint, A + C (plan body-on-base, re-plan 2026-12-18; probes scratchpad j15/p5.py): the fingers grown to 2.0
# backward, a 45 deg catch on hook and rib, the ribs rooted to the wall's real inner face; a foot under each finger screwed
# from below (M3x6 ISO 7380) through a boss on the base. Finger x span, rib z, wall yw: shells.snap_boxes (unchanged numbers)
FING_T = 2.0                 # finger thickness (y), grown +y from its front face yf (was SNT 1.14): beam root z 35 (FING_Z0)
HOOK_OVER = 0.50             # hook front past the rib's tip (y): the overlap the finger flexes over (strain 0.33 %, ~4.9 N, j15/p5.py)
CATCH_GAP = 0.20             # hook's 45 deg catch face this far (z) under the rib's when clamped (hook top <= 13.56 at the rib tip)
HOOK_Z0 = 12.65              # hook's flat underside: its tip HOOK_MIN + 0.01 thick under the 45 deg catch (13.06 at y -42.86)
HOOK_MIN = 0.4               # hook's thinnest section (two 0.2 layers): where the bowl wall rises under it the hook stops short
RELIEF_Y = 0.3               # boss relief reaches this far back of the finger's front face (the hook's back corner at yf + 0.05: gap 0.25 >= fits 0.2)
HOOK_FLOOR = F.LOCATOR.side  # hook underside over the base below it (boss relief or the bowl wall): a fixed part, LOCATOR
FOOT_D = 5.2                 # foot depth (y) from the finger's front face: yf .. yf + 5.2 (0.61 from the spine, j15/p5.py)
FOOT_Z0, FOOT_Z1 = 13.0, 18.6     # foot bottom (0.1 over its boss: the screw closes it) and flat top (the finger's junction)
FOOT_FLAT = 4.06             # flat top from the finger's front face back to yf + 4.06 (y -38.0), then 45 deg down to the foot's back face (prints roof-on-bed: no support)
PILOT_L = 4.5                # Ø2.8 pilot depth from the foot's bottom (end z 17.5, 1.1 under the top); M3x6: 3.9 of thread
BOSS_FR = 4.2                # front boss r (Ø8.4 = counterbore 6.0 + 2 x 1.2)
BOSS_FZ0, BOSS_FZ1 = 9.0, 12.9    # boss bottom (heads 1.24 under the skin at most, Morante 2026-12-18 «(a)») and flat top
CB_Z1 = 10.9                 # counterbore roof: the head's face (head 9.25 .. 10.9); 2.0 of base clamped between head and boss top
SCREW_L = 6.0                # M3x6 ISO 7380 (cad/cots/m3.M3X6)


def u(a):
    t = math.radians(a); return np.array([math.sin(t), -math.cos(t)])
def at(a, r): return C + r * u(a)


def hull_solid(pts):
    """convex hull of a few points as a solid with one planar face per hull facet."""
    pts = np.asarray(pts, float); h = ConvexHull(pts); groups = {}
    for s, e in zip(h.simplices, h.equations):
        k = None
        for kk in groups:
            if np.allclose(kk, e, atol=1e-6): k = kk; break
        groups.setdefault(k if k is not None else tuple(e), []).extend(s)
    faces = []
    for e, idx in groups.items():
        P = pts[np.unique(idx)]; n = np.array(e[:3]); c = P.mean(0); a = P - c
        e1 = a[np.argmax(np.linalg.norm(a, axis=1))]; e1 = e1 / np.linalg.norm(e1); e2 = np.cross(n, e1)
        P = P[np.argsort(np.arctan2(a @ e2, a @ e1))]
        faces.append(Face(Wire.make_polygon([Vector(*p) for p in P], close=True)))
    s = Solid(Shell(faces)).fix()
    return s if s.volume > 0 else Solid(Shell([f.reversed() if hasattr(f, "reversed") else f for f in faces]))


def band(a0, a1, rlo, rhi, zlo, zhi, step=1.0):
    """sector band about C: r rlo(a)..rhi(a), z zlo(a)..zhi(a), a0..a1: a ruled loft through quad sections step apart."""
    aa = np.linspace(a0, a1, max(2, int(round((a1 - a0) / step)) + 1)); ws = []
    for a in aa:
        p0, p1 = at(a, rlo(a)), at(a, rhi(a))
        ws.append(Wire.make_polygon([Vector(p0[0], p0[1], zlo(a)), Vector(p1[0], p1[1], zlo(a)), Vector(p1[0], p1[1], zhi(a)),
                                     Vector(p0[0], p0[1], zhi(a))], close=True))
    return Solid.make_loft(ws, ruled=True)


def prof_band(a0, a1, prof, step=1.0):
    """sector band about C through polygon sections: prof(a) -> [(r, z), ...] (same count at every a), ruled loft."""
    aa = np.linspace(a0, a1, max(2, int(round((a1 - a0) / step)) + 1)); ws = []
    for a in aa:
        ws.append(Wire.make_polygon([Vector(*(float(v) for v in at(a, r)), float(z)) for r, z in prof(a)], close=True))
    return Solid.make_loft(ws, ruled=True)


def sector(a0, a1, r0, r1, z0, z1):
    return band(a0, a1, lambda a: r0, lambda a: r1, lambda a: z0, lambda a: z1, step=1.0)


def cyl(xy, r, z0, z1): return Pos(float(xy[0]), float(xy[1]), z0) * Cylinder(r, z1 - z0, align=MIN)
def cone(xy, r0, r1, z0, z1): return Pos(float(xy[0]), float(xy[1]), z0) * Cone(r0, r1, z1 - z0, align=MIN)


def ring_profile(cup, prof, x_half):
    """a section about the cup's vertical axis: prof [(t, z)], t = +y off the cup's back face (inward to its axis),
    revolved and clipped to |x| <= x_half. cup = (cx, cy, Rf): the back face is the circle r Rf about (cx, cy)."""
    cx, cy, Rf = cup
    pl = Plane(origin=(cx, cy, 0), x_dir=(0, -1, 0), z_dir=(-1, 0, 0))    # local (a, b) = (-y from the axis = radius, z)
    f = pl * Polygon(*[(Rf - t, z) for t, z in prof], align=None)
    r = revolve(f, Axis((cx, cy, 0), (0, 0, 1)), 360)
    return r & (Pos(0, cy - Rf, 0) * Box(2 * x_half, 30.0, 80.0, align=(Align.CENTER, Align.CENTER, Align.MIN)))


# ---- measurements on the meshes (trimesh), the probe's rays
def ray_r(m, a, z, r0=20.0):
    d = np.r_[u(a), 0.0]; o = np.r_[C, z] + r0 * d
    h = m.ray.intersects_location([o], [d])[0]
    return np.sort(np.hypot(h[:, 0] - C[0], h[:, 1] - C[1])) if len(h) else np.array([])


def ray_y(m, x, z, y0=20.0):
    h = m.ray.intersects_location([[x, y0, z]], [[0, 1.0, 0]])[0]; return np.sort(h[:, 1])


def rim_table(base_m, cache):
    """the base's top z, inner and outer r per degree (sections through C, as the probe's rim.npy), cached by the mesh."""
    import trimesh
    key = hashlib.sha1(np.ascontiguousarray(base_m.vertices).tobytes()).hexdigest()[:12]
    p = os.path.join(cache, f"rim_{key}.npy")
    if os.path.exists(p): return np.load(p)
    rows = []
    for th in np.arange(0.0, 360.0, 1.0):
        uu = np.r_[u(th), 0.0]; n = np.cross(uu, [0, 0, 1])
        seg = trimesh.intersections.mesh_plane(base_m, n, np.r_[C, 0.0])
        q = seg.reshape(-1, 3); r = (q[:, :2] - C) @ uu[:2]; z = q[:, 2]; k = (r > 20) & (z < 40)
        if not k.any(): rows.append((th, np.nan, np.nan, np.nan)); continue
        r, z = r[k], z[k]; zt = z.max(); top = r[z > zt - 1.0]
        rows.append((th, zt, top.min(), top.max()))
    R = np.array(rows); np.save(p, R); return R


class Rim:
    def __init__(self, R): self.R = R
    def _f(self, col, a): return float(np.interp(a % 360, self.R[:, 0], self.R[:, col], period=360))
    def zt(self, a): return self._f(1, a)
    def rin(self, a): return self._f(2, a)
    def rout(self, a): return self._f(3, a)


def cup_circle(SH):
    """the back pocket's cup (shells.back_pocket): its back face is the circle r (BACK_R x S - depth) about the bowl's back centre."""
    cx, cy = (SH.BA.CX - SH.ORIGIN[0]) * SH.S, (SH.BA.BACK_Y - SH.ORIGIN[1]) * SH.S
    return cx, cy, SH.BA.BACK_R * SH.S - SH.PKT[0]


# ---- base
def base_features(SH):
    """(adds, cuts) on the base: socket bosses + webs, the back rib; socket bores (+x round, -x slot), rear post trims."""
    adds, cuts = [], []
    for s in (1, -1):
        a = s * PA; pc = at(a, PIN_RC); zb = ZS - SOCK - 1.2
        adds += [cyl(pc, BOSS_W, zb, ZS), cone(pc, 0.8, BOSS_W, zb - BOSS_W, zb),
                 sector(a - BOSS_DA, a + BOSS_DA, BOSS_R0, BOSS_R1, zb - 4.0, ZS)]
        hole = [cyl(pc, HOLE_R, ZS - SOCK, ZS + 1.0), cone(pc, HOLE_R, HOLE_R + LEAD, ZS - LEAD, ZS + 0.01)]
        if s < 0:      # slot +-SLOT in x: two more bores and the box between them, lead-in on each
            for dx in (SLOT, -SLOT):
                q = pc + [dx, 0.0]; hole += [cyl(q, HOLE_R, ZS - SOCK, ZS + 1.0), cone(q, HOLE_R, HOLE_R + LEAD, ZS - LEAD, ZS + 0.01)]
            hole += [Pos(float(pc[0]), float(pc[1]), ZS - SOCK) * Box(2 * SLOT, 2 * HOLE_R, SOCK + 1.0, align=MIN)]
        cuts += hole
    fa, fc = front_base(SH); adds += fa; cuts += fc
    cup = cup_circle(SH)
    adds.append(ring_profile(cup, [(-0.6, ZC), (RP, ZC), (RP, ZC + RH), (-0.6, ZC + RH + RP + 0.6)], HX))
    for (a0, a1) in POST[:2]: cuts.append(sector(a0, a1, POST[2], POST[3], POST[4], POST[5]))
    return adds, cuts


def teardrop(xy, r, z0, z1):
    """a vertical bore of radius r with a 45 deg roof toward +x (the base prints on its side, -x down: +x is up)."""
    q = r / math.sqrt(2.0)
    roof = Pos(float(xy[0]), float(xy[1]), z0) * extrude(Polygon((0.0, 0.0), (q, q), (r * math.sqrt(2.0), 0.0), (q, -q), align=None), z1 - z0)
    return cyl(xy, r, z0, z1) + roof


def front_xy(SH):
    """[(sx, (x, y) of the front screw's axis, snap_boxes entry)]: the axis is the foot's centre (finger x, yf + FOOT_D / 2)."""
    out = []
    for d in SH.snap_boxes():
        (x0, yf, _), (x1, _, _) = d["finger"]; sx = 1 if x0 > 0 else -1
        out.append((sx, np.array([(x0 + x1) / 2, yf + FOOT_D / 2]), d))
    return out


def rib_tip(d):
    """the front rib's tip y: the wall face yw + RIBD (shells.snap_boxes)."""
    import shells as _s
    return d["yw"] + _s.RIBD


def front_rib(SH, skin_m, d, n=9):
    """the front rib (base) at one finger: section (y, z) with its catch face at 45 deg (z rises toward the tip, matched to the
    hook's), its tip flat 0.1 and the 45 deg ramp RIB_CH on top (shells.rib_profile), rooted 0.8 into the bowl wall's real inner
    face at every x: rays on the bare skin at n x-slices (the 45 deg underside line and the top face), convex hull of each
    pair of slices. The wall is 2.0: the root stays inside it."""
    (xa, xb), z0 = d["rib_x"], d["rib_z0"]; yt = rib_tip(d); zt = z0 + SH.RIB_H; dn = np.array([0.0, -1.0, -1.0]) / math.sqrt(2.0)
    secs = []
    for x in np.linspace(xa, xb, n):
        h = skin_m.ray.intersects_location([[x, yt, z0]], [dn])[0]
        e = h[np.argmin(np.linalg.norm(h - [x, yt, z0], axis=1))] + 0.8 * dn
        h2 = skin_m.ray.intersects_location([[x, yt, zt]], [[0, -1.0, 0]])[0]; ytop = float(h2[:, 1].max()) - 0.8
        secs.append([[x, yt, z0], [x, yt, z0 + SH.RIB_H - SH.RIB_CH], [x, yt - SH.RIB_CH, zt], [x, ytop, zt], [x, e[1], e[2]]])
    return [hull_solid(secs[i] + secs[i + 1]) for i in range(n - 1)]


def front_base(SH):
    """(adds, cuts) of the front on the base: the two rooted 45 deg ribs, the two screw bosses (relieved under the hook);
    each boss's counterbore from below and its Ø3.3 hole, both teardrop-roofed to +x."""
    import cutters as CU
    from cad.cots import m3
    skin_m = CU.mesh_of(SH.base_skin(), 0.02, 0.2); adds, cuts = [], []
    for sx, xy, d in front_xy(SH):
        adds += front_rib(SH, skin_m, d)
        (x0, yf, _), (x1, _, _) = d["finger"]
        relief = Pos((x0 + x1) / 2, yf + RELIEF_Y, HOOK_Z0 - HOOK_FLOOR) * Box(x1 - x0 + 0.4, 3.0, 2.0, align=(Align.CENTER, Align.MAX, Align.MIN))
        adds.append(cyl(xy, BOSS_FR, BOSS_FZ0, BOSS_FZ1) - relief)
        cuts += [teardrop(xy, m3.BUTTON_HEAD_R + F.STEEL.side, BOSS_FZ0 - 4.0, CB_Z1), teardrop(xy, m3.HOLE_R, CB_Z1 - 0.01, BOSS_FZ1 + 0.5)]
    return adds, cuts


def front_body(SH, base_m):
    """(cuts, adds, boxes) of the front on the body: the old 0.8 hook and the finger below FOOT_Z0 cut; the finger grown to
    FING_T (+y) from the foot to the root block (FING_Z1); the foot with its pilot; the 45 deg hook, its underside HOOK_FLOOR
    over the base below it (rays down on the built base: the boss relief, or the bowl wall where it rises at the finger's
    outer end, where the hook stops short at HOOK_MIN), 9 x-slices hulled pairwise."""
    from cad.cots import m3
    cuts, adds, boxes = [], [], []
    for sx, xy, d in front_xy(SH):
        (x0, yf, zs), (x1, yb, _) = d["finger"]; yt = rib_tip(d); zr = d["rib_z0"]
        cuts += [Pos(x0 - 0.05, yf - 2.5, FOOT_Z0 - 1.5) * Box(x1 - x0 + 0.1, 2.5 + FING_T + 0.1, 1.5, align=LO),
                 Pos(x0 - 0.05, yf - 2.5, FOOT_Z0 - 0.01) * Box(x1 - x0 + 0.1, 2.5 - 0.003, 0.8, align=LO)]
        strip = Pos(x0, yb - 0.01, FOOT_Z0) * Box(x1 - x0, yf + FING_T - yb + 0.01, SH.FING_Z1 - FOOT_Z0, align=LO)
        pl = Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
        yfl = yf + FOOT_FLAT
        foot = extrude(pl * Polygon((yf, FOOT_Z0), (yf + FOOT_D, FOOT_Z0), (yf + FOOT_D, FOOT_Z1 - (yf + FOOT_D - yfl)), (yfl, FOOT_Z1), (yf, FOOT_Z1),
                                    align=None), amount=x1 - x0, dir=(1, 0, 0))
        pilot = cyl(xy, m3.PILOT_R, FOOT_Z0 - 0.5, FOOT_Z0 + PILOT_L)
        adds.append((strip + foot) - pilot)
        top = lambda y: zr + (y - yt) - CATCH_GAP
        secs = []
        for x in np.linspace(x0 + 0.01, x1 - 0.01, 9):
            def floor(ya, yb_):
                o = [[x, y, top(y) + 0.1] for y in np.linspace(ya, yb_, 5)]     # from just over the hook's top: under the rib's catch face (CATCH_GAP over it)
                h = base_m.ray.intersects_location(o, [[0, 0, -1.0]] * len(o), multiple_hits=False)[0]
                return float(h[:, 2].max()) if len(h) else -1e9
            yb2 = yf + 0.05; ya = yt - HOOK_OVER        # its back 0.05 into the finger: inside the boss relief (to yf + RELIEF_Y), clear of the boss top
            for _ in range(12):
                zb = max(HOOK_Z0, floor(ya, yf) + HOOK_FLOOR)
                if top(ya) - zb >= HOOK_MIN - 1e-6 or ya > yf - 0.05: break
                ya += 0.05
            if top(ya) - zb < HOOK_MIN - 1e-6: continue
            secs.append([[x, yb2, zb], [x, ya, zb], [x, ya, top(ya)], [x, yb2, top(yb2)]])
        adds += [hull_solid(secs[i] + secs[i + 1]) for i in range(len(secs) - 1)]
        full = [s_[0][0] for s_ in secs if abs(s_[1][1] - (yt - HOOK_OVER)) < 1e-6]
        boxes.append({"sx": sx, "hook_full_x": (round(min(full), 2), round(max(full), 2)) if full else None, "slices": len(secs),
                      "front_y": [round(float(s_[1][1]), 2) for s_ in secs], "under_z": [round(float(s_[1][2]), 2) for s_ in secs]})
    return cuts, adds, boxes


def rib_box(SH):
    cx, cy, Rf = cup_circle(SH); y0 = cy - Rf
    return ((-HX + 0.5, y0 + 0.1, ZC + 0.05), (HX - 0.5, y0 + RP - 0.1, ZC + RH))


# ---- body
def body_features(SH, bm, base_m, cache):
    """(cuts, adds, info) on the body from its mesh bm (before the joint) and the built base's mesh base_m."""
    rim = Rim(rim_table(base_m, cache)); cut, add, info, boxes = [], [], {}, []
    zt, rin, rout = rim.zt, rim.rin, rim.rout
    ztm = lambda a, w: max(zt(a + d) for d in np.linspace(-w, w, 9)) + LOC
    # front arc: rim at the base's top + LOCATOR over its true inner face - LOCATOR, 2 deg sections (envelope over +-1.6)
    cut.append(band(-FRONT_A, FRONT_A, lambda a: min(rin(a + d) for d in np.linspace(-2.5, 2.5, 11)) - LOC,
                    lambda a: rout(a) + 4.0, lambda a: zt(a) - 8.0, lambda a: ztm(a, 1.6), step=2.0))
    cut.append(band(BACK_A[0], BACK_A[1], lambda a: min(rin(a + d) for d in (-1, 0, 1)) - 3.0,
                    lambda a: max(rout(a + d) for d in np.linspace(-1.5, 1.5, 7)) + WIN, lambda a: 5.0, lambda a: ztm(a, 1.5), step=2.0))
    for a0, a1 in CORNER[:2]: cut.append(sector(a0, a1, *CORNER[2:]))
    for a0, a1 in LEDGE[:2]: cut.append(sector(a0, a1, *LEDGE[2:]))
    # back hook: groove round the rib (catch gap TURN under it, WINDOW at its tip and over the ramp) and the tab-foot relief
    cup = cup_circle(SH)
    cut.append(ring_profile(cup, [(-1.0, ZC - TURN), (RP + WIN, ZC - TURN), (RP + WIN, ZC + RH + RP + WIN), (-1.0, ZC + RH + RP + WIN + 1.5)], HX + WIN))
    cut.append(ring_profile(cup, [(-1.0, ZC - TURN - 1.3), (WIN, ZC - TURN - 1.3), (WIN, ZC - TURN - 1.2), (WIN + 1.2, ZC - TURN - 4.2),
                                  (-1.0, ZC - TURN - 4.2)], RELIEF_X))
    # front: grown fingers, feet with their pilots, 45 deg hooks (A + C)
    fc, fa, fb = front_body(SH, base_m); cut += fc; add += fa; info["front hooks"] = fb
    # pins: pad on the wall, gusset, pin, root fillet
    for s in (1, -1):
        a = s * PA; pc = at(a, PIN_RC); nm = "+x" if s > 0 else "-x"
        rw = [ray_r(bm, a, z) for z in (22.5, 24.5, 26.5, 28.5, 30.5)]
        r_in = min(v[0] for v in rw if len(v)); rr = r_in + ROOT
        rb = min(ray_r(base_m, a + d, 20.0)[0] for d in (-6.5, 6.5)) - WIN      # the base's inner face beside the boss (the boss is hit first at a)
        zr = max(zt(x) for x in np.arange(a - 7, a + 7.1, 0.5)) + LOC
        rin_edge = float(np.hypot(*(pc - C))) - PAD_R; ztop = ZS + PAD_H + (r_in - rin_edge)
        pad = cyl(pc, PAD_R, ZS, ZS + PAD_H) & (Pos(float(C[0]), float(C[1]), ZS - 1.0) * Cylinder(rb, PAD_H + 2.0, align=MIN))
        g, h = [], []
        for da in (-PAD_R / PIN_RC, PAD_R / PIN_RC):
            aa = a + math.degrees(da)
            g += [list(at(aa, rin_edge)) + [ZS + PAD_H], list(at(aa, rin_edge)) + [ZS], list(at(aa, rb)) + [ZS], list(at(aa, rb)) + [zr], list(at(aa, r_in)) + [ztop]]
            h += [list(at(aa, r_in - 0.3)) + [zr], list(at(aa, rr)) + [zr], list(at(aa, r_in - 0.3)) + [ztop + 1.0], list(at(aa, rr)) + [ztop + 1.0]]
        clip = Pos(float(C[0]), float(C[1]), ZS - FIL - 1.0) * Cylinder(rb, FIL + 2.0, align=MIN)   # the base wall's face beside the boss - WIN
        pin = (cyl(pc, PIN_R, ZS - PIN_L + PIN_CH, ZS) + cone(pc, PIN_R - PIN_CH, PIN_R, ZS - PIN_L, ZS - PIN_L + PIN_CH)
               + (cyl(pc, PIN_R, ZS - 0.01, ZS + 0.5) & clip))
        # root fillet: wide at the pad, clipped as the pad (unclipped, its outer side sat in the socket's lead-in under the
        # base wall's overhang at r 42: the body could not lift 0.25, 2026-12-15 path probe)
        fil = cone(pc, PIN_R, PIN_R + FIL, ZS - FIL, ZS + 0.01) & clip
        add += [pad, hull_solid(g), hull_solid(h), pin, fil]
        info[f"pin {nm}"] = dict(pc=[round(float(v), 2) for v in pc], r_in=round(float(r_in), 2), root_r=round(float(rr), 2), rb=round(float(rb), 2),
                                  zr=round(float(zr), 2), gusset_top=round(float(ztop), 2))
        boxes += [{"name": f"pin {nm}", "box": [[pc[0] - 1.2, pc[1] - 1.2, ZS - PIN_L + PIN_CH], [pc[0] + 1.2, pc[1] + 1.2, ZS]]},
                  {"name": f"pin pad {nm}", "box": [[pc[0] - 1.5, pc[1] - 1.5, ZS + 0.1], [pc[0] + 1.5, pc[1] + 1.5, ZS + PAD_H - 0.1]]}]
        gm = at(a, (rin_edge + r_in) / 2)
        boxes.append({"name": f"pin gusset {nm}", "box": [[gm[0] - 0.8, gm[1] - 0.8, ZS + 0.2], [gm[0] + 0.8, gm[1] + 0.8, ZS + PAD_H + 0.3]]})
    # back pad on the cup top, rooted in the tab
    tabs = [ray_y(bm, x, ZC - 1.0) for x in (-HX, 0.0, HX)]; tabf = min(v[v > 34][0] for v in tabs)
    pl = Plane(origin=(-PADB_X, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    add.append(extrude(pl * Polygon((YP0, ZB + 0.5), (YP0 + 0.5, ZB), (tabf + 0.5, ZB), (tabf + 0.5, ZB + 1.2), (YP0 + 0.7, ZB + 1.2), align=None),
                       amount=2 * PADB_X, dir=(1, 0, 0)))
    add.append(Pos(-PADB_X, tabf - 0.01, ZB - PADB_ROOT) * Box(2 * PADB_X, 7.0, PADB_ROOT + 1.2, align=(Align.MIN, Align.MIN, Align.MIN)))
    boxes.append({"name": "back pad", "box": [[-PADB_X + 0.5, YP0 + 1.0, ZB + 0.05], [PADB_X - 0.5, tabf - 0.2, ZB + 1.1]]})
    # rim fills: the front corner of the leg-0/4 notch
    ezl = lambda a: max(FILL_Z0, FILL_Z0 + (abs(a) - FILL_A0) * FILL_K)
    for s in (1, -1):
        a0, a1 = (FILL_A[0], FILL_A[1]) if s > 0 else (-FILL_A[1], -FILL_A[0])
        add.append(band(a0, a1, lambda a: FILL_R[0], lambda a: FILL_R[1], ezl, lambda a: FILL_Z1, step=0.5))
    # seam lips: the base's inner face r over the lip's height (rays from r 30, +-1 deg), LOC inside it
    def r_face(a, z0, z1):
        return min(v[0] for d in (-1.0, -0.5, 0.0, 0.5, 1.0) for z in np.linspace(z0, z1, 5) for v in [ray_r(base_m, a + d, z, r0=30.0)] if len(v))
    def up(a, r, z0):                          # the body's underside over (a, r) from z0 up (the mesh before the joint)
        p = at(a, r); h = bm.ray.intersects_location([[p[0], p[1], z0]], [[0, 0, 1.0]])[0]
        return float(h[:, 2].min()) if len(h) else np.inf
    def front(a):
        z0 = zt(a) - LIP_H; ro = r_face(a, z0, zt(a) - 0.1) - LOC; ri = ro - LIP_T
        zb = max(zt(a + d) for d in np.linspace(-2, 2, 9)) + LOC; rw = rin(a) + LIP_IN
        return [(ri, z0), (ro, z0), (ro, zb), (rw, zb), (rw, zb + LIP_BR + rw - ri), (ri, zb + LIP_BR)]
    def strip(a):
        z0 = max(min(zt(a + d) for d in np.linspace(-LIP_ENV, LIP_ENV, 13)) - LIP_HS, ZS + LOC, LIP_WIN[1] if abs(a) > LIP_WIN[0] else 0.0)
        zz = [z0, (z0 + zt(a)) / 2, zt(a) - 0.1]           # the strip's inner face leans out going up: the lip follows it
        ro = [r_face(a, z, zt(a) - 0.1) - LOC for z in zz]; ri = [r - LIP_T for r in ro]
        z1 = max(min(max(up(a, ri[0], z0), up(a, ro[-1], z0), up(a, (ri[-1] + ro[-1]) / 2, z0)), z0 + 9.0) + 0.8, zz[-1] + 0.5)
        return [(ri[0], z0), (ro[0], z0), (ro[1], zz[1]), (ro[2], zz[2]), (ro[2], z1), (ri[2], z1), (ri[1], zz[1])]
    cache_p = {}
    def memo(f):
        return lambda a: cache_p.setdefault((f.__name__, round(a, 3)), f(a))
    add.append(prof_band(-LIP_FRONT_A, LIP_FRONT_A, memo(front), step=1.0))
    for s in (1, -1):
        a0, a1 = (LIP_STRIP_A[0], LIP_STRIP_A[1]) if s > 0 else (-LIP_STRIP_A[1], -LIP_STRIP_A[0])
        add.append(prof_band(a0, a1, memo(strip), step=0.5))
    info["lip strip z1"] = [round(float(max(p[1] for p in memo(strip)(s * a))), 2) for s in (1, -1) for a in LIP_STRIP_A]
    # strap screw relief: the eye block's back-bottom edge over the M3 head (rays at the screw's x)
    hx = STRAP_X; h = bm.ray.intersects_location([[hx, STRAP_Y, STRAP_ZS1 + 2.0]], [[0, -1.0, 0]])[0]
    yb = float(h[:, 1].max()); h = bm.ray.intersects_location([[hx, yb - 1.0, STRAP_ZS1 - 6.0]], [[0, 0, 1.0]])[0]; zbk = float(h[:, 2].min())
    pl = Plane(origin=(hx - STRAP_HEAD_R - SCREW_XM, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    cut.append(extrude(pl * Polygon((yb + 0.5, zbk - 0.5), (yb - SCREW_CH - 0.5, zbk - 0.5), (yb + 0.5, zbk + SCREW_CH + 0.5), align=None),
                       amount=2 * (STRAP_HEAD_R + SCREW_XM), dir=(1, 0, 0)))
    info["screw relief edge"] = (round(yb, 2), round(zbk, 2))
    cx, cy, Rf = cup
    boxes.append({"name": "back hook", "box": [[-HX + 0.5, cy - Rf - 0.5, ZC - TURN - 1.1], [HX - 0.5, cy - Rf + RP - 0.1, ZC - TURN - 0.05]]})
    assert abs(tabf - TAB_Y) < 0.05, f"joint.TAB_Y {TAB_Y} != the body's tab front face {tabf:.2f}: update it"
    info.update(tabf=round(float(tabf), 2), cup_y=round(float(cy - Rf), 2))
    return cut, add, info, boxes


def body_path(tabf, th1=TILT, slide=SLIDE, lift=20.0, step=0.5):
    """the body's transforms on its way off at a crank pose (reverse: on): the catch gap taken up, the front raised about the
    back catch (pivot: the hook's top inner edge) to th1, slid `slide` back (+y), lifted."""
    from scipy.spatial.transform import Rotation as Ro
    pv = np.array([0.0, tabf, ZC])
    def T(th, dy, dz):
        Rm = Ro.from_rotvec(math.radians(th) * np.array([-1.0, 0, 0])).as_matrix()
        M = np.eye(4); M[:3, :3] = Rm; M[:3, 3] = pv - Rm @ pv + [0, dy, dz]; return M
    seq = [T(0, 0, z) for z in (0.0, CATCH_LIFT)]
    seq += [T(t, 0, CATCH_LIFT) for t in np.arange(step, th1 + 1e-9, step)]
    seq += [T(th1, s, CATCH_LIFT) for s in np.arange(0.35, slide + 1e-9, 0.35)]
    seq += [T(th1, slide, CATCH_LIFT + z) for z in np.arange(1.0, lift + 1e-9, 1.0)]
    return seq


PATH_LEGS = (2, 3, 6, 7)     # legs whose notches are cut for the way off (the rear half: the body turns about its back); body_gaps checks all 8


def cutter_path(tabf):
    """the way off, coarse (the notches' cutter cloud): 0..8 deg in 2, slide at 6 deg, the first 4 mm of lift."""
    return body_path(tabf, th1=TILT_MAX, lift=0.0, step=2.0) + body_path(tabf, lift=4.0, step=2.0)[-7:]


def boss_box(s):
    pc = at(s * PA, PIN_RC); zb = ZS - SOCK - 1.2
    hy = math.sqrt(BOSS_W ** 2 - (BOSS_W - 0.3) ** 2) - 0.2      # the boss is a cylinder: its chord at the box's outer edge, less 0.2
    return ((pc[0] - BOSS_W + 0.3, pc[1] - hy, zb + 0.1), (pc[0] - HOLE_R - SLOT - 0.2, pc[1] + hy, ZS - 0.1))


def feature_boxes(SH):
    """FEATURES boxes on the body (check 15), from the same numbers (the tab's front face tabf read off the built body)."""
    import trimesh
    out = []
    for s in (1, -1):
        a = s * PA; pc = at(a, PIN_RC); nm = "+x" if s > 0 else "-x"
        pp = at(a, PIN_RC - 1.5)       # the pad is cut at the base's inner face (rb ~ PIN_RC + 0.3): the box sits on its inward side
        out += [{"name": f"pin {nm}", "box": [[pc[0] - 1.2, pc[1] - 1.2, ZS - PIN_L + PIN_CH], [pc[0] + 1.2, pc[1] + 1.2, ZS]]},
                {"name": f"pin pad {nm}", "box": [[pp[0] - 0.8, pp[1] - 0.8, ZS + 0.1], [pp[0] + 0.8, pp[1] + 0.8, ZS + PAD_H - 0.1]]}]
        gm = at(a, PIN_RC - PAD_R + 0.6)
        out.append({"name": f"pin gusset {nm}", "box": [[gm[0] - 0.6, gm[1] - 0.6, ZS + 0.2], [gm[0] + 0.6, gm[1] + 0.6, ZS + PAD_H + 0.3]]})
    cx, cy, Rf = cup_circle(SH)
    out.append({"name": "back pad", "box": [[-PADB_X + 0.5, YP0 + 1.0, ZB + 0.05], [PADB_X - 0.5, cy - Rf, ZB + 1.1]]})
    out.append({"name": "back hook", "box": [[-HX + 0.5, cy - Rf + RP, ZC - TURN - 1.1], [HX - 0.5, cy - Rf + RP + 1.0, ZC - TURN - 0.05]]})   # the tab's foot behind the rib's reach
    return out


def way_on_path():
    """cad_verify ASSEMBLY "path" of the body (from the seat outward): catch gap taken up, front raised about the back
    catch to TILT, slid SLIDE back, lifted (body_path in cad_verify's words)."""
    return [{"move": [0, 0, CATCH_LIFT]}, {"rot": [-1, 0, 0], "deg": TILT, "about": [0, TAB_Y, ZC]}, {"move": [0, SLIDE, 0]}, {"move": [0, 0, 20]}]
