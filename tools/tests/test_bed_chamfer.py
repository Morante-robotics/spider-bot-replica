"""Check 19 «bed chamfer» (tools/cad_verify.check_bed_chamfer) and its helper cad/dfm.bed_chamfer.

Robot batch 1 (build-log 5): every bed-side gear face and journal needed sanding before the train turned (the first
layer's flare). A gear printed with square bed edges must FAIL; the same gear through dfm.bed_chamfer must PASS.

DRIVE_CHAMFERED: today's drive (cad/robot/out) has no bed chamfer, so test_drive_today asserts the check FAILS on
it. The cad-fixer who chamfers drive.py's gears and journals (dfm.bed_chamfer) flips DRIVE_CHAMFERED to True, and the
same test then asserts it PASSES.
"""
import os
import sys
import tempfile
from types import SimpleNamespace

import numpy as np
import pytest
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
import cad_verify as cv  # noqa: E402

DRIVE_CHAMFERED = True       # flip to True once cad/robot/drive.py chamfers the gears' and journals' bed edges


def gear_profile(z=12, r_root=5.0, r_tip=6.0):
    """A gear-like outline: z square-ish teeth between r_root and r_tip (module 1)."""
    pts = []
    for k in range(z):
        a = 2 * np.pi * k / z
        for da, r in ((-0.30, r_root), (-0.12, r_tip), (0.12, r_tip), (0.30, r_root)):
            pts.append((r * np.cos(a + da * 2 * np.pi / z), r * np.sin(a + da * 2 * np.pi / z)))
    return pts


def build(chamfer, width=3.0, bore=1.65, size=None):
    """The gear (+ a Ø4 journal stub on top) in build123d, bed face at z 0, chamfered with dfm.bed_chamfer or not;
    exported coarse (common.STL_TOL[False], the checks' STL) and loaded back as a mesh."""
    from build123d import Align, Cylinder, Polygon, Pos, export_stl, extrude
    from cad import common, dfm
    g = extrude(Polygon(*gear_profile(), align=None), amount=width) \
        + Pos(0, 0, width) * Cylinder(2.0, 4.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    g = g - Cylinder(bore, 30)
    if chamfer:
        g = dfm.bed_chamfer(g, (0, 0, -1), size or dfm.BED_CHAMFER)
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "g.stl")
        tol, ang = common.STL_TOL[False]
        export_stl(g, f, tolerance=tol, angular_tolerance=ang)
        return trimesh.load(f, force="mesh")


def run(spec, meshes):
    rep = cv.Report()
    cv.check_bed_chamfer(spec, meshes, rep)
    return rep


def test_square_gear_fails_and_chamfered_passes():
    for chamfer, fails in ((False, 1), (True, 0)):
        m = build(chamfer)
        s = SimpleNamespace(PARTS={"g": {"mesh": m}, "h": {"mesh": m.copy()}}, GEARS=[("g", "h")])
        rep = run(s, {"g": m, "h": m})
        assert rep.fails == 2 * fails, rep.lines


def test_print_orient_and_explicit_list():
    """The bed is found through PRINT_ORIENT (gear lying on its -x face), and BED_CHAMFER overrides the default."""
    m = build(False)
    m.apply_transform(cv.rot([0, 1, 0], 90))          # part frame: bed face (z 0) now faces -x
    X2Z = np.array([[0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1.0]])
    s = SimpleNamespace(PARTS={"g": {"mesh": m}}, PRINT_ORIENT={"g": X2Z}, BED_CHAMFER={"parts": ["g"], "size": 0.4})
    rep = run(s, {"g": m})
    assert rep.fails == 1 and "bed outline inset" in "\n".join(rep.lines)
    s.BED_CHAMFER = {"parts": []}
    assert run(s, {"g": m}).fails == 0


def test_half_chamfer_fails():
    """A 0.2 chamfer where 0.4 is asked is not enough; the 0.4 one reads about 0.35 (0.4 - the low section's 0.05)."""
    from cad import dfm
    assert dfm.BED_CHAMFER == cv.BED_CHAMFER_SIZE
    half, full = build(True, size=0.2), build(True)
    s = SimpleNamespace(PARTS={"g": {"mesh": half}}, BED_CHAMFER={"parts": ["g"], "size": 0.4})
    assert run(s, {"g": half}).fails == 1
    ins, _ = cv.bed_inset(full)
    assert 0.3 < np.median(ins) < 0.4 and np.mean(ins < 0.25) < cv.BED_CHAMFER_SHARE


def test_drive_today():
    """Today's drive gears and crank journals: FAIL until the fixer's chamfer (then flip DRIVE_CHAMFERED)."""
    spec = cv.load_spec(os.path.join(ROOT, "cad", "robot", "drive_verify.py"))
    names = sorted({n for p in spec.GEARS for n in p})
    base = os.path.join(ROOT, "cad", "robot")
    missing = [n for n in names if not os.path.exists(os.path.join(base, spec.PARTS[n]["stl"]))]
    if missing:                    # cad/robot/out is not in git (CI): the synthetic gear tests above still run
        pytest.skip(f"cad/robot/out not built ({', '.join(missing[:3])}…): run cad/robot/build.py first")
    meshes = {n: trimesh.load(os.path.join(base, spec.PARTS[n]["stl"]), force="mesh") for n in names}
    rep = run(spec, meshes)
    if DRIVE_CHAMFERED:
        assert rep.fails == 0, [ln for ln in rep.lines if "FAIL" in ln]
    else:
        assert rep.fails == len(names), rep.lines
