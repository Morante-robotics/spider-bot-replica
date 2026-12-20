"""The robot as it stands (cad/robot/out): check 20 «strength» without its FEA (the full check and CI run that), and
check 19 «bed chamfer» on the drive's gears and journals. Both need the built STLs and skip without them (CI builds
them, verify.yml)."""
import glob
import os
import sys

import pytest
import trimesh

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
from robotics_harness.cad import strength as S  # noqa: E402
from robotics_harness.cad import verify as CV  # noqa: E402

OUT = os.path.join(ROOT, "cad", "robot", "out")


def built():
    if not glob.glob(os.path.join(OUT, "leg-*.stl")) or not os.path.exists(os.path.join(OUT, "crank-1.stl")):
        pytest.skip("cad/robot/out not built: run cad/robot/build.py first")


def test_robot_strength_today():
    """Check 20 on today's robot, its snaps against their coupons (cad/fits.py SNAP_CAL): no FAIL."""
    built()
    spec_path = os.path.join(ROOT, "cad", "robot", "verify.py")
    spec = CV.load_spec(spec_path)
    meshes = CV.load_meshes(spec, spec_path)
    rep = CV.Report()
    S.check(spec, meshes, rep, fea=False, spec_dir=os.path.dirname(spec_path))
    assert rep.fails == 0, "\n".join(ln for ln in rep.lines if "FAIL" in ln)
    assert any("snap leg tube" in ln for ln in rep.lines) and any("gear crank-1" in ln for ln in rep.lines)


def test_drive_bed_chamfer_today():
    """The drive's gears and crank journals carry their bed chamfer (dfm.bed_chamfer): check 19 passes on each."""
    built()
    spec = CV.load_spec(os.path.join(ROOT, "cad", "robot", "drive_verify.py"))
    names = sorted({n for p in spec.GEARS for n in p})
    base = os.path.join(ROOT, "cad", "robot")
    meshes = {n: trimesh.load(os.path.join(base, spec.PARTS[n]["stl"]), force="mesh") for n in names}
    rep = CV.Report()
    CV.check_bed_chamfer(spec, meshes, rep)
    assert rep.fails == 0, [ln for ln in rep.lines if "FAIL" in ln]
