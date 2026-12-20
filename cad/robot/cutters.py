"""Designed cutters of the shells (speed plan, phase A; Morante 2026-11-23): each leg window is a few-sided prism whose
outline is measured from the legs' motion, never a hull of sampled points cut in OpenCascade.

How a window is made (numbers below):
  1. the wall samples (0.4 mm apart, both faces of the wall) that leg Lg comes within WR + SLACK of, over the
     24 crank poses and its assembly slide along the pin (at its assembly pose ASM_POSE), within RN + 4 of its pivot;
  2. seen along the wall's outward normal n there (horizontal): the lowest such sample per COL column is the window's
     floor; the window is open to the top (ZTOP);
  3. buffered SLACK2 + SMOOTH and simplified SMOOTH: 11-13 straight sides; extruded through the wall band only.
Between two neighbouring windows, wall left narrower than MINW (4 nozzle lines) is added to the first window's outline
(a separate prism there cost 7.7 s of OpenCascade: it cuts thin spikes of the BSpline skin). No pads round the windows:
open-top windows carry no load (the leg is held by its pin), and their booleans on the BSpline skin cost 12 s.

Everything here is numpy, shapely and trimesh (milliseconds to a few seconds); shells.base() turns the prisms into
OpenCascade solids and cuts them in one boolean. leg_gaps() is the check: every leg at every pose and along its
assembly path against the built base, with manifold3d (a few seconds).
"""
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from shapely.geometry import Polygon
from trimesh.remesh import subdivide_to_size

SLACK = 0.05        # mm on top of WR when picking wall samples near the sweep (with SMOOTH: gaps 0.94-1.16 for WR 0.9)
SLACK2 = 0.12       # outline buffer for the 0.4 mm wall sampling
SMOOTH = 0.25       # outline grown and simplified by this: 11-13 sides per window
NOTCH_GROW = 0.35   # extra outline buffer of a notch: body x leg-0/4/7 came out 0.22-0.29 against MOVING_PATH 0.5 (column envelope + simplify)
COL = 0.25          # floor columns along the wall
MINW = 1.6          # wall between two windows narrower than this is cut (4 lines of a 0.4 nozzle)
LEG_STEP = 0.8      # leg surface samples at most this far apart
WALL_STEP = 0.4     # wall surface samples
SLIDE_N = 8         # samples along the assembly slide
LEG_DROP = 30.0     # verify.py: each leg is lowered this far beside its pin, then slid in along it
LEG_SLIDE = {k: 6.6 for k in range(8)}          # shells.CL.LSL; legs 5 and 6 start 10 mm out (drive unit's lug)
LEG_SLIDE.update({5: 10.0, 6: 10.0})
ASM_POSE = {k: 0 for k in range(8)}             # crank pose each leg is put on at: legs 0 and 3 after half a turn (pose 12):
ASM_POSE.update({0: 12, 3: 12, 1: 12, 6: 12})   # leg 0 has no front relief (Morante 2026-11-23 «Lisa»), leg 3 grazes the back
                                                # pocket's side at pose 0; at 12 they clear 1.32 / 1.33. Legs 1 and 6 at 12: their tube
                                                # is coaxial with the pin there (tilt 0), so the bead pushes on at fits.SNAP_PIN 0.05 as
                                                # on coupon c1 v2 (at pose 0 they were tilted 11.0°: 0.157)
PAIRS = ((0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7))


def mesh_of(shape, tol=0.05, ang=0.3):
    """OpenCascade shape -> welded trimesh (tessellate() repeats each face's vertices: unwelded, it is not a manifold)."""
    v, f = shape.tessellate(tol, ang)
    m = trimesh.Trimesh(np.array([[p.X, p.Y, p.Z] for p in v]), np.array(f), process=False)
    m.merge_vertices(digits_vertex=6); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices()
    return m


def envelope(t, z, lower=True):
    """per COL column of t: the lowest (or highest) z. Returns the column ids (sorted) and their z."""
    cb = np.floor(t / COL).astype(int); o = np.lexsort((z if lower else -z, cb)); cb, z = cb[o], z[o]
    first = np.r_[True, cb[1:] != cb[:-1]]; return cb[first], z[first]


def frame_of(n):
    """(t, z, n): n the horizontal outward normal, z up, t = z x n (the window's 2D axes are t, z)."""
    n = np.array([n[0], n[1], 0.0]); n /= np.linalg.norm(n); z = np.array([0, 0, 1.0])
    return np.cross(z, n), z, n


class Windows:
    """leg windows of a base: base0 (trimesh, the base before windows), legs {Lg: trimesh in the neutral pose}, frames(Lg, k) -> 4x4, piv (8, 3), crank pins A (8, 24, 3), wr(Lg), rn, ztop."""

    def __init__(self, base0, legs, frames, piv, A, wr, rn, ztop, samples=None):
        self.base0, self.legs, self.frames, self.piv, self.A, self.wr, self.rn, self.ztop = base0, legs, frames, piv, A, wr, rn, ztop
        self.samples = samples or {}
        self.wall = self._near(base0)
        self.hits = {Lg: self._hits(Lg) for Lg in range(8)}
        for i, j in PAIRS: self._narrow(i, j)

    def _near(self, m):
        """surface samples WALL_STEP apart of the faces of m within rn + 6 of a pivot (the rest of the bowl is never cut)."""
        c = m.triangles_center; keep = np.zeros(len(c), bool)
        for p in self.piv: keep |= np.linalg.norm(c - p, axis=1) <= self.rn + 6
        return subdivide_to_size(m.vertices, m.faces[keep], max_edge=WALL_STEP)[0]

    def u(self, Lg, k):
        u = self.piv[Lg] - self.A[Lg, k]; return u / np.linalg.norm(u)

    def _cloud(self, Lg):
        """the leg's samples within rn + 4 of its pivot (the pivot is fixed by the frames: the filter holds at every pose)
        at the 24 poses and along the slide of its assembly path."""
        V = self.samples.get(Lg)
        if V is None: m = self.legs[Lg]; V = subdivide_to_size(m.vertices, m.faces, max_edge=LEG_STEP)[0]
        V = V[np.linalg.norm(V - self.piv[Lg], axis=1) <= self.rn + 4]
        at = lambda k: V @ self.frames(Lg, k)[:3, :3].T + self.frames(Lg, k)[:3, 3]
        k0 = ASM_POSE[Lg]; q0 = at(k0); u = self.u(Lg, k0)
        return np.vstack([at(k) for k in range(24)] + [q0 + s * u for s in np.linspace(0, LEG_SLIDE[Lg], SLIDE_N)])

    def _hits(self, Lg):
        """wall samples within wr + SLACK of the leg's sweep, and the mean outward normal of the wall there."""
        C = cKDTree(self._cloud(Lg)); w = self.wall[np.linalg.norm(self.wall - self.piv[Lg], axis=1) <= self.rn + 4]
        R = w[np.isfinite(C.query(w, distance_upper_bound=self.wr(Lg) + SLACK)[0])]
        _, _, fi = trimesh.proximity.closest_point(self.base0, R[::max(1, len(R) // 300)])
        nn = self.base0.face_normals[fi]; c = self.base0.triangles_center[fi]
        nn = nn * np.sign((nn[:, :2] * c[:, :2]).sum(1))[:, None]                  # outward (the bowl is round the z axis)
        return R, nn.mean(0)

    def outline(self, R, fr):
        t, z, _ = fr; cs, zs = envelope(R @ t, R @ z, lower=True)
        env = [(c * COL, zz) for c, zz in zip(cs, zs)] + [((cs[-1] + 1) * COL, zs[-1])]
        p = Polygon([(env[0][0], self.ztop)] + env + [(env[-1][0], self.ztop)]).buffer(SLACK2 + SMOOTH, quad_segs=2).simplify(SMOOTH)
        return p if p.geom_type == "Polygon" else max(p.geoms, key=lambda g: g.area)

    def _narrow(self, i, j):
        """wall between windows i and j narrower than MINW, seen along their mean normal (closing of the two outlines):
        its wall samples join window i's, so window i's floor takes the narrow wall down to where it is MINW wide."""
        import shapely
        (Ri, ni), (Rj, nj) = self.hits[i], self.hits[j]; fr = frame_of(ni / np.linalg.norm(ni) + nj / np.linalg.norm(nj))
        U = self.outline(Ri, fr).union(self.outline(Rj, fr))
        F = U.buffer(MINW / 2, quad_segs=3).buffer(-MINW / 2, quad_segs=3).difference(U)
        if F.is_empty: return
        d = np.r_[Ri @ fr[2], Rj @ fr[2]]; w = self.wall
        w = w[(w @ fr[2] >= d.min() - 1.0) & (w @ fr[2] <= d.max() + 1.0)]
        w = w[shapely.contains_xy(F.buffer(0.1), w @ fr[0], w @ fr[1])]
        if len(w): self.hits[i] = (np.vstack([Ri, w]), ni)

    def window(self, Lg):
        """(outline, frame, (d0, d1)): the prism is outline x [d0, d1] along n."""
        R, n = self.hits[Lg]; fr = frame_of(n); d = R @ fr[2]
        return self.outline(R, fr), fr, (d.min() - 1.0, d.max() + 1.0)


def ccw(poly):
    xy = np.array(poly.exterior.coords)[:-1]; return xy if poly.exterior.is_ccw else xy[::-1]


def leg_gaps(base, legs, frames, piv, A, need=0.4):
    """every leg against the base (trimesh) at the 24 poses and along its assembly path (slide, then the drop) at its
    ASM_POSE: [(leg, 'poses' | 'path', min gap, where)], gaps capped at 1 mm. manifold3d, a few seconds."""
    from manifold3d import Manifold, Mesh
    def M(m):
        x = Manifold(Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
        if x.status().name != "NoError" or x.volume() <= 0: raise ValueError(f"leg_gaps: mesh is not a closed manifold ({x.status()})")
        return x
    b = M(base); rows = []
    cap = 1.0                                        # gaps reported up to cap (need 0.4): a smaller search radius is fewer pairs to test
    for Lg in range(8):
        lm = M(legs[Lg]); k0 = ASM_POSE[Lg]; u = piv[Lg] - A[Lg, k0]; u /= np.linalg.norm(u)
        path = [s * u for s in np.linspace(0, LEG_SLIDE[Lg], 12)] + [LEG_SLIDE[Lg] * u + [0, 0, dz] for dz in np.arange(0.5, LEG_DROP + 0.1, 1.0)]
        Ts = [frames(Lg, k) for k in range(24)]
        Tp = []
        for o in path:
            T = frames(Lg, k0).copy(); T[:3, 3] += o; Tp.append(T)
        # the base cut to the box the leg sweeps (+ cap): min_gap over a few thousand triangles, not the whole bowl (45 s -> s)
        bb = np.asarray(legs[Lg].bounds, float); cn = np.array([[bb[i][0], bb[j][1], bb[k][2]] for i in (0, 1) for j in (0, 1) for k in (0, 1)])
        allp = np.concatenate([cn @ T[:3, :3].T + T[:3, 3] for T in Ts + Tp]); lo, hi = allp.min(0) - cap - 0.5, allp.max(0) + cap + 0.5
        bl = b ^ Manifold.cube(list(hi - lo)).translate(list(lo))
        g = min((bl.min_gap(lm.transform(T[:3, :]), cap), k) for k, T in enumerate(Ts)); rows.append((Lg, "poses", *g))
        best = (9.0, None)
        for o, T in zip(path, Tp):
            gg = bl.min_gap(lm.transform(T[:3, :]), cap)
            if gg < best[0]: best = (gg, tuple(np.round(o, 1)))
        rows.append((Lg, f"path@k{k0}", *best))
    return rows


# ---- body: a notch from the rim where a leg comes near the rim, a shallow pocket where it comes near a face below it
def _components(R, link=1.0):
    from scipy.sparse.csgraph import connected_components
    from scipy.sparse import coo_matrix
    pr = cKDTree(R).query_pairs(link, output_type="ndarray")
    n, lab = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(R), len(R))), directed=False)
    return [R[lab == i] for i in range(n)]


def _hull_outline(R, fr):
    from shapely.geometry import MultiPoint
    t, z, _ = fr; p = MultiPoint(np.c_[R @ t, R @ z]).convex_hull.buffer(SLACK2 + SMOOTH, quad_segs=2).simplify(SMOOTH)
    return p


def body_cutters(body, samples, frames, piv, r_pose, r_lift, kc, liftd, rimr, reach=22.0, path=None, path_poses=None, path_legs=()):
    """prisms (outline, frame, (d0, d1)) that clear every leg from the body: samples {Lg: leg surface samples (neutral)};
    a wall sample is hit when a leg comes within r_pose of it at one of the 24 poses, or within r_lift while the body is
    lifted off at crank pose kc (the leg slid down 0..liftd). Hits are split into connected patches: a patch that reaches
    the rim (it spans z rimr) is a notch open to the bottom, seen along the wall's horizontal outward normal; any other
    patch (a face below the rim such as the rear tab, or above it) is a pocket seen along its face normal, only as deep as
    the clearance asks. Only the legs within reach of their pivots are sampled (hits 2026-11-23: within 18 mm); body_gaps
    checks the whole legs."""
    clouds = {}
    for Lg in range(8):
        V = samples[Lg]; V = V[np.linalg.norm(V - piv[Lg], axis=1) <= reach]          # the leg near its pivot (pose-invariant)
        at = lambda k: V @ frames(Lg, k)[:3, :3].T + frames(Lg, k)[:3, 3]
        if path is None or Lg not in path_legs:
            clouds[Lg] = (np.vstack([at(k) for k in range(24)]), np.vstack([at(kc) - [0, 0, s] for s in np.arange(0, liftd + 0.01, 0.5)]))
        else:       # the body's way on/off (4x4 moves of the body): the leg seen from the body, at every crank pose in path_poses
            iv = [np.linalg.inv(T) for T in path]
            Vd = V[::3]; atd = lambda k: Vd @ frames(Lg, k)[:3, :3].T + frames(Lg, k)[:3, 3]      # every 3rd sample: r_lift carries the coarser spacing
            clouds[Lg] = (np.vstack([at(k) for k in range(24)]),
                          np.vstack([atd(k) @ M[:3, :3].T + M[:3, 3] for k in path_poses for M in iv]))
    m = max(r_pose, r_lift) + SLACK + 0.1; boxes = []
    for pose, lift in clouds.values():
        q = np.vstack([pose, lift]); boxes.append((q.min(0) - m, q.max(0) + m))
    tri = body.triangles; tlo, thi = tri.min(1), tri.max(1); keep = np.zeros(len(tri), bool)
    for lo, hi in boxes: keep |= np.all((thi >= lo) & (tlo <= hi), axis=1)             # faces that reach a leg's swept box
    # coarse to fine: a wall point within r of a leg sample has a 2 mm-subdivision vertex within r + 2/sqrt(3) of it,
    # so only the faces with such a vertex are sampled WALL_STEP apart (690 k samples -> a few 10 k)
    fk = np.flatnonzero(keep); Vc, Fc, ix = subdivide_to_size(body.vertices, body.faces[fk], max_edge=2.0, return_index=True)
    trees = [(cKDTree(p_), cKDTree(l_)) for p_, l_ in clouds.values()]
    near = np.zeros(len(Vc), bool)
    for Cp, Cl in trees:
        near |= np.isfinite(Cp.query(Vc, distance_upper_bound=r_pose + SLACK + 1.2)[0]) | np.isfinite(Cl.query(Vc, distance_upper_bound=r_lift + SLACK + 1.2)[0])
    hot = np.unique(fk[ix[near[Fc].any(1)]])
    W = subdivide_to_size(body.vertices, body.faces[hot], max_edge=WALL_STEP)[0] if len(hot) else np.zeros((0, 3))
    out = []
    for Lg in range(8):
        pose, lift = clouds[Lg]; lo, hi = boxes[Lg]; Wl = W[np.all((W >= lo) & (W <= hi), axis=1)]
        Cp, Cl = trees[Lg]
        if not len(Wl): continue
        hit = np.isfinite(Cp.query(Wl, distance_upper_bound=r_pose + SLACK)[0]) | np.isfinite(Cl.query(Wl, distance_upper_bound=r_lift + SLACK)[0])
        if not hit.any(): continue
        for R in _components(Wl[hit]):
            _, _, fi = trimesh.proximity.closest_point(body, R[::max(1, len(R) // 200)])
            if R[:, 2].min() <= rimr + 0.6 and R[:, 2].max() >= rimr - 0.3:    # the patch reaches the rim: a notch from it
                nn = body.face_normals[fi]; cc = body.triangles_center[fi]
                nn = nn * np.sign((nn[:, :2] * cc[:, :2]).sum(1))[:, None]
                fr = frame_of(nn.mean(0)); t, z, n = fr; cs, zs = envelope(R @ t, R @ z, lower=False)
                env = [(q * COL, zz) for q, zz in zip(cs, zs)] + [((cs[-1] + 1) * COL, zs[-1])]
                zb = R[:, 2].min() - 2.0
                poly = Polygon([(env[0][0], zb)] + env + [(env[-1][0], zb)]).buffer(SLACK2 + SMOOTH + NOTCH_GROW, quad_segs=2).simplify(SMOOTH)
                d = R @ n; out.append((poly, fr, (d.min() - 1.0, d.max() + 1.0), f"notch leg {Lg}"))
            else:                                                             # shallow pocket in a face
                n = body.face_normals[fi].mean(0); fr = frame_of(n); t, z, n = fr
                near_leg = np.vstack([P[np.isfinite(cKDTree(R).query(P, distance_upper_bound=r + SLACK)[0])] for P, r in ((pose, r_pose), (lift, r_lift))])
                d0 = (near_leg @ n).min() - r_pose - SLACK; d1 = (R @ n).max() + 0.5
                ol = _hull_outline(R, fr)
                if ol.is_empty or not np.isfinite([d0, d1]).all():            # a one-sample patch at the threshold: its outline simplifies away (new sweep, phase 3); body_gaps still checks it
                    print(f"    [body] pocket leg {Lg}: a {len(R)}-sample patch at {np.round(R.mean(0), 1).tolist()} has no outline, skipped", flush=True); continue
                out.append((ol, fr, (d0, d1), f"pocket leg {Lg}"))
    return out


def body_gaps(body, legs, frames, kc, liftd, need_pose=0.2, need_lift=0.1, path=None, path_poses=(), path_legs=()):
    """every leg against the body (trimesh) at the 24 poses, and while the body is put on from above at crank pose kc
    (lowered from liftd + 30 mm to its seat): [(leg, what, min gap, where)], capped at 1 mm."""
    from manifold3d import Manifold, Mesh
    def M(m):
        x = Manifold(Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
        if x.status().name != "NoError" or x.volume() <= 0: raise ValueError(f"body_gaps: mesh is not a closed manifold ({x.status()})")
        return x
    b = M(body); rows = []
    for Lg in range(8):
        if path is not None:                                             # the body goes on tilted (path), not straight down
            lm = M(legs[Lg]); g = min((b.min_gap(lm.transform(frames(Lg, k)[:3, :]), 1.0), k) for k in range(24)); rows.append((Lg, "poses", *g))
            pp = [(k, P) for k, P in path_poses if Lg in path_legs or k == kc]
            g = min((b.transform(np.ascontiguousarray(T[:3, :])).min_gap(lm.transform(frames(Lg, k)[:3, :]), 1.0), k, i) for k, P in pp for i, T in enumerate(P))
            rows.append((Lg, "path", min(g[0], 1.0), (g[1], g[2]))); continue
        lm = M(legs[Lg])
        g = min((b.min_gap(lm.transform(frames(Lg, k)[:3, :]), 1.0), k) for k in range(24)); rows.append((Lg, "poses", *g))
        lk = lm.transform(frames(Lg, kc)[:3, :]); s, g = 0.0, (9.0, 0.0)                # lowered from liftd + 30 to its seat:
        while s <= liftd + 30.0:                                                            # it advances by the gap (a straight move
            gg = b.translate([0, 0, s]).min_gap(lk, 2.0); g = min(g, (gg, round(s, 1)))      # cannot reach anything farther)
            s += max(0.25, gg - 0.02)
        rows.append((Lg, f"lift@k{kc}", min(g[0], 1.0), g[1]))
        if path is not None:        # the body's tilted way on/off (plan joint body-on-base), at every crank pose in path_poses
            g = min((b.transform(np.ascontiguousarray(T[:3, :])).min_gap(lm.transform(frames(Lg, k)[:3, :]), 1.0), k, i)
                    for k, P in path_poses for i, T in enumerate(P))
            rows.append((Lg, "path", min(g[0], 1.0), (g[1], g[2])))
    return rows
