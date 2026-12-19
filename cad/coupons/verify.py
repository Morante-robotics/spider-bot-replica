"""cad_verify spec for the coupons: every coupon is its own printed test piece, none touches another.

They are `bench` parts (a jig used on the bench, not in the machine): only integrity (closed solid, walls, bed) and the
print check apply. No motion, joints or retention exist between coupons; the fits they prove are in README.md's table.

    ../../.venv/bin/python ../../tools/cad_verify.py verify.py --smoke
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from cad import design  # noqa: E402
B = design(os.path.basename(HERE))

NAMES = list(B.PARTS)
if os.environ.get("COUPON_PARTS"):      # e.g. COUPON_PARTS=c15-front,g5-guide: check only the coupons just rebuilt (the others' STLs are older than fits.py and stay as printed)
    NAMES = [n for n in NAMES if n in os.environ["COUPON_PARTS"].split(",")]
# loose pieces per coupon (a pin plate + 3 tubes, a stand-in + 3 U's, one gear pair + the plate...): bodies is that count, on purpose
BODIES = {"c1-leg-snap": 5, "c2-motor-seat": 4, "c3-gear-tip": 3, "c4-pilots": 2, "c5-seats": 2, "c6-marks": 3,
          "c7-leg-turn": 4, "c8-neighbour": 6, "c9-leg-window": 2, "c10-dshaft": 3, "c11-snap": 2, "c12-cell-lid": 4,
          "c14-joint": 4,   # c14: body ring, base ring, socket bar, test pin
          "c15-front": 2, "g5-guide": 6, "g5-stub": 1}   # c15: body piece, base piece; g5: right cup, left cup, 2 posts, leg stub, number tag
PARTS = {n: {"stl": f"out/{n}.stl", "bench": True, "bodies": BODIES[n]} for n in NAMES}
PARTS[NAMES[0]]["fixed"] = True
MOTION = [0]


def poses(t):
    return {}


ASSEMBLY = []
RETAIN = {}
JOINTS = {}
MARKS = {}
ACCESS = []
PRINT_ORIENT = {}
SECTIONS = []
LABELS = {"es": {"c1-leg-snap": "cupón enganche pierna", "c2-motor-seat": "cupón asiento motor",
                 "c3-gear-tip": "cupón punta de engranaje", "c4-pilots": "cupón pilotos M3",
                 "c5-seats": "cupón asientos de cabeza", "c6-marks": "cupón números grabados",
                 "c7-leg-turn": "cupón giro pierna-pin", "c8-neighbour": "cupón vecinos",
                 "c9-leg-window": "cupón ventana de pierna", "c10-dshaft": "cupón eje en D", "c11-snap": "cupón enganche cuerpo-base",
                 "c12-cell-lid": "cupón tapa de pilas", "c14-joint": "cupón unión cuerpo-base",
                 "c15-front": "cupón unión delantera (ganchos y tornillos)", "g5-guide": "cupón guía de pata (poste, copa, ranura)",
                 "g5-stub": "trozo de pata con ranura (solo)"}}
MEASURE = []


# ---- separate pieces of one coupon must not touch or come within NEIGHBOUR of each other in print layout (c11 batch 1 lesson:
# the finger piece's grip overlapped the wall piece's footprint and they printed fused). Standalone:  ../../.venv/bin/python verify.py
# Exempt by design: coupons whose pieces are a pair placed at a tested gap (c8: gaps 0.05-0.15;).
PAIR_BY_DESIGN = {"c8-neighbour"}
C14_REST_TOL = 0.05    # mm3: the coupon's rings may overlap each other at rest by no more than the robot's own body x base does


def piece_gaps(name):
    """min distance (mm) between every two separate pieces (connected shells) of out/<name>.stl; None if one piece."""
    import trimesh
    m = trimesh.load(os.path.join(HERE, "out", f"{name}.stl"))
    parts = m.split(only_watertight=False)
    worst = None
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            a, b = parts[i], parts[j]
            dist = min(float(trimesh.proximity.ProximityQuery(a).on_surface(b.vertices)[1].min()),
                       float(trimesh.proximity.ProximityQuery(b).on_surface(a.vertices)[1].min()))   # vertex-to-surface, both ways
            worst = dist if worst is None else min(worst, dist)
    return len(parts), worst


C14_NECK = 6.0          # mm: the flange loop of each c14 ring is at least this wide everywhere (no neck narrower)
C14_RASTER = 0.4        # mm: pixel of the point-in-mesh raster of the flange slice
C14_FLANGE_Z = 1.0      # mm: the slice height in the print frame (flange z 0-2)


def c14_flange(stl=None, z=C14_FLANGE_Z, pix=C14_RASTER):
    """per ring (body, base) of out/c14-joint.stl: slice at height z by point-in-mesh raster (not section polygons: they merged an open C
    into one polygon). Returns [(name, pieces, holes, neck)]: pieces = connected pieces of material (want 1), holes = enclosed empty
    regions (want 1: the ring's inside closed all round), both of what a C14_NECK-wide disk leaves inside the slice; neck = the loop's
    narrowest width in mm (want >= C14_NECK)."""
    import numpy as np
    import trimesh
    from scipy import ndimage as ndi
    parts = sorted(trimesh.load(stl or os.path.join(HERE, "out", "c14-joint.stl")).split(only_watertight=False), key=lambda p: p.bounds[0][0])
    out = []
    for name, m in zip(("body ring", "base ring"), parts[:2]):
        (x0, y0, _), (x1, y1, _) = m.bounds
        xs = np.arange(x0 - 2 * pix, x1 + 2 * pix, pix); ys = np.arange(y0 - 2 * pix, y1 + 2 * pix, pix)
        gx, gy = np.meshgrid(xs, ys)
        pts = np.c_[gx.ravel(), gy.ravel(), np.full(gx.size, z)]
        ok = (pts[:, 0] >= x0 - 1) & (pts[:, 0] <= x1 + 1)
        mask = np.zeros(len(pts), bool)
        mask[ok] = m.contains(pts[ok])
        mask = mask.reshape(gx.shape)

        def topo(mk):
            _, pieces = ndi.label(mk)
            _, empties = ndi.label(~mk)
            return pieces, empties - 1          # empties - 1: the outside is one of them
        def opened(r):                           # the material left after a disk of radius r (mm) is rolled inside it: parts narrower than 2 r are gone
            op = ndi.binary_dilation(ndi.distance_transform_edt(mask) >= r / pix, structure=ndi.generate_binary_structure(2, 1),
                                     iterations=int(round(r / pix)))
            return op & mask
        neck, r = 0.0, 0.5
        while r <= 12.0:                         # the widest disk that leaves one closed loop: 2 r = the loop's narrowest width
            p, h = topo(opened(r))
            if p == 1 and h == 1: neck = 2 * r      # (not monotone: a pocket round a finger is closed by a strip under 2 r that the disk removes)
            r += 0.5
        pieces, holes = topo(opened(C14_NECK / 2))     # what the 6 mm disk leaves: one loop (1 piece), its inside closed all round (1 hole)
        out.append((name, pieces, holes, neck))
    return out


def c14_fit():
    """c14 body ring x base ring at rest (undo the print layout, same slabs on the robot's built parts): overlap volume mm3 of
    the coupon and of the robot. Returns (coupon, robot)."""
    import numpy as np
    import trimesh
    import manifold3d as M3
    def man(m): return M3.Manifold(M3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
    slab = lambda z0, z1: M3.Manifold.cube([300, 300, z1 - z0]).translate([-150, -150, z0])
    rb = man(trimesh.load(os.path.join(HERE, "..", "robot", "out", "body.stl"))); ra = man(trimesh.load(os.path.join(HERE, "..", "robot", "out", "base.stl")))
    rb = rb ^ slab(B.BODY_Z0, B.BODY_Z1); ra = ra ^ slab(B.BASE_Z0, B.BASE_Z1)
    robot = (rb ^ ra).volume()
    parts = sorted(trimesh.load(os.path.join(HERE, "out", "c14-joint.stl")).split(only_watertight=False), key=lambda p: p.bounds[0][0])
    body, base = parts[0].copy(), parts[1].copy()                       # print layout: body ring at x 0.., base ring right of it
    body.vertices = body.vertices * [1, -1, -1] + [0, 0, B.BODY_Z1]          # turned back over (rot 180 about x)
    base.vertices = base.vertices + [0, 0, B.BASE_Z0]; mb = man(base)       # x: the layout's shift is found by the best match with the robot's ring
    guess = float(np.array(ra.to_mesh().vert_properties)[:, 0].min() - base.bounds[0][0])
    best = max((float((mb.translate([guess + d, 0, 0]) ^ ra).volume()), d) for d in np.arange(-3.0, 3.001, 0.05))
    base.vertices = base.vertices + [guess + best[1], 0, 0]
    coupon = (man(body) ^ man(base)).volume()
    return coupon, robot


if __name__ == "__main__":
    from cad import fits as F
    bad = 0
    if "c14-joint" in NAMES:
        cv, rv = c14_fit()
        ok = cv <= rv + C14_REST_TOL
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} c14-joint rest overlap body ring x base ring: coupon {cv:.3f} mm3, robot {rv:.3f} mm3 (coupon <= robot + {C14_REST_TOL})")
    if "c14-joint" in NAMES:
        for name, pieces, holes, neck in c14_flange():
            ok = pieces == 1 and holes == 1 and neck >= C14_NECK
            bad += not ok
            print(f"{'PASS' if ok else 'FAIL'} c14-joint {name} flange (z {C14_FLANGE_Z}): {pieces} piece(s), {holes} hole(s) closed all round, narrowest {neck:.1f} mm (need 1 loop, 1 hole, >= {C14_NECK})")
    for n in NAMES:
        k, g = piece_gaps(n)
        if n in PAIR_BY_DESIGN:
            print(f"SKIP {n}: {k} pieces, min gap {g:.3f} (pair at a tested gap, by design)")
            continue
        ok = g is None or g >= F.NEIGHBOUR.side
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {n}: {k} pieces, min gap {"-" if g is None else format(g, ".3f")} mm (need >= {F.NEIGHBOUR.side})")
    sys.exit(1 if bad else 0)
