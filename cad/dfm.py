"""Design for manufacture: what the P2S prints (Bambu PLA Basic, 0.4 nozzle, 0.20 layers), one home per rule.

Printable minimums per feature type: datasheet robot «Phase 1» / build-log/4-looks-first.md «Top-down redesign,
phase 1» (measured on prints 2026-11-11/12). The numbers that live in fits.py are imported from it, not repeated.

    from cad import dfm
    part = dfm.bed_chamfer(part, bed_normal=(-1, 0, 0))     # the face printed on the bed is the part's -x face

The bed chamfer: build-log/5-final-assembly.md «Robot batch 1» (2026-12): every bed-side gear face and journal needed
sanding before the train turned (the first layer's flare, «elephant's foot»). tools/cad_verify.py check 19 «bed chamfer»
fails a GEARS part (or one listed in a spec's BED_CHAMFER) whose bed outline is not inset by the chamfer.
"""
import numpy as np

from cad import fits as F
from cad.cots import m3

# ---------------- printable minimums (phase 1, measured) --------------------------------------------------------
MODULE_MIN = F.MODULE_MIN       # 1.0: gear train v2 turned at module 1 (2026-11-12); 0.6 was the S 0.70 model
WALL_MIN = F.WALL_MIN           # 2.0: fork side wall, test leg v2 (measurements.csv, 2026-11-11); drive plates 1.2 broke (2026-11-24)
JOURNAL_D_MIN = 4.0             # printed journal Ø4 turning in a printed bore: crankshaft journal 4.0 printed 3.9-4.0
JOURNAL_FIT = F.TURN            # its bore: fits.bore(JOURNAL_D_MIN, TURN) (coupon c7: 0.25 a side)
SCREW_D_MIN = m3.D              # M3: clearance test, M3 column (2026-11-11); M2 holes (Ø2.3) were never measured
SCREW_FIT = F.STEEL             # its clearance hole: m3.HOLE_D 3.3 (coupon c5)
MARK_MIN = 3.0                  # engraved number height, ASSUMED (phase 1: «not measured: the one assumption»);
                                # the drive's cranks use engraved dots Ø1.2 instead (2026-12-05, drive_verify MINIMUMS)
MINIMUMS = {"module": (MODULE_MIN, "measured", "gear train v2, 2026-11-12"),
            "wall": (WALL_MIN, "measured", "test leg v2 fork wall, 2026-11-11"),
            "journal": (JOURNAL_D_MIN, "measured", "crankshaft journal printed 3.9-4.0; bore with TURN"),
            "screw": (SCREW_D_MIN, "measured", "M3 with STEEL: clearance block 2026-11-11, coupon c5"),
            "mark": (MARK_MIN, "assumed", "phase 1 table: not measured")}

# ---------------- the bed ---------------------------------------------------------------------------------------
FIRST_LAYER = F.FIRST_LAYER     # 0.2: first layers come out wider (assumed, fits.py)
BED_CHAMFER = 0.4               # chamfer on the bed face's edges against that flare (build-log 5 decision: 0.4 on the
                                # bed-side edges of the gears and journals); two layers, under the 45 deg overhang limit

# ---------------- support and orientation -----------------------------------------------------------------------
SUPPORT_MAX = 0.30              # most support a part may need, as a fraction of its own volume (coordinator rule 20-30 %)
ORIENT_RULE = ("Lay each part on its largest flat face that leaves (1) every turning bore and journal axis vertical "
               "(round, not a layer-stepped oval), (2) the loaded direction across the layers, not along them (pegs, "
               "posts and snap arms lie down), (3) no support inside a pocket, bore or under a bridge nobody can reach, "
               "(4) support under SUPPORT_MAX of the part's volume, and chamfer its bed face's edges BED_CHAMFER "
               "(bed_chamfer) where a fit, a gear or a journal meets the bed.")


def bed_normal(orient):
    """The part-frame outward normal of the face that a PRINT_ORIENT 4x4 lays on the bed (world -z taken back)."""
    R = np.asarray(orient, float)[:3, :3]
    return tuple(float(v) for v in R.T @ np.array([0.0, 0.0, -1.0]))


def bed_chamfer(shape, bed_normal=(0, 0, -1), size=BED_CHAMFER, tol=1e-3):
    """Chamfer `size` (45 deg) every edge of the planar face(s) that lie on the bed: the faces whose outward normal is
    bed_normal (the part's frame) and that lie at the part's extreme along it. Holes in those faces are chamfered too
    (the flare closes them as well). Returns the new solid; raises if no face lies on the bed."""
    from build123d import GeomType
    n = np.asarray(bed_normal, float)
    n = n / np.linalg.norm(n)
    pts, _ = shape.tessellate(0.05)                     # the part's extreme along n (a curved face can reach past every vertex)
    reach = max(float(np.dot(n, (p.X, p.Y, p.Z))) for p in pts)
    faces = []
    for f in shape.faces():
        if f.geom_type != GeomType.PLANE:
            continue
        fn = np.asarray(tuple(f.normal_at()), float)
        if np.dot(fn, n) > 1 - 1e-6 and float(np.dot(n, tuple(f.center()))) > reach - tol:
            faces.append(f)
    if not faces:
        raise ValueError(f"bed_chamfer: no planar face on the bed along {tuple(n)}")
    edges = [e for f in faces for e in f.edges()]
    return shape.chamfer(size, None, edges)
