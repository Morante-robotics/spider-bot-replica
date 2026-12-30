"""Check 21 «walk» (rh walk, rh mjcf) on the Spider-Bot: the MuJoCo robot moves as the sweep says, its motor is the
N20's line, and the check fails on what would stop the real robot: the motor wired the wrong way round (it backs off),
a motor too weak for the walk (it stalls), and two parts that touch while it walks.

The model tests need no STLs; the walking ones need cad/robot/out (GitHub Actions builds it, verify.yml) and skip
without it.
"""
import glob
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
mujoco = pytest.importorskip("mujoco")
from robotics_harness.cad import verify as CV  # noqa: E402
from robotics_harness.fab import print_report as PR  # noqa: E402
from robotics_harness.sim import mjcf as MX  # noqa: E402
from robotics_harness.sim import walk as W  # noqa: E402

SPEC_PATH = os.path.join(ROOT, "cad", "robot", "verify.py")
OUT = os.path.join(ROOT, "cad", "robot", "out")
HULLS = os.path.join(OUT, "mjcf", "hulls")


@pytest.fixture(scope="module")
def spec():
    return CV.load_spec(SPEC_PATH)


@pytest.fixture(scope="module")
def meshes(spec):
    if not glob.glob(os.path.join(OUT, "leg-*.stl")) or not os.path.exists(os.path.join(OUT, "crank-1.stl")):
        pytest.skip("cad/robot/out not built: run cad/robot/build.py first")
    return CV.load_meshes(spec, SPEC_PATH)


@pytest.fixture(scope="module")
def bare(spec):
    """The joints and the motor, no hulls (no STL, no CoACD)."""
    md = MX.build(spec, None, geoms=False)
    return md, mujoco.MjModel.from_xml_string(md.xml)


# ---------------------------------------------------------------- the model


def test_legs_and_gears_move_as_the_sweep(spec, bare):
    """At each of the 24 crank poses every leg and gear sits where cad_verify's sweep puts it (shells.leg_frame,
    drive_verify.poses_interior), and the pins are on their legs."""
    sys.path.insert(0, os.path.join(ROOT, "cad", "robot"))
    import drive
    md, m = bare
    d = mujoco.MjData(m)
    sign = float(np.dot(spec.WALK["axis"], [1.0, 0.0, 0.0]))
    parts = list(spec.WALK["legs"]) + list(spec.WALK["cranks"]) + list(spec.WALK["gears"]) + ["n20-shaft"]
    assert {f"crank-gear-{i + 1}" for i in range(4)} <= set(parts)
    for k in range(24):
        d.qpos[:] = MX.qpos_at(m, spec, sign * drive.crank_angle(k))
        mujoco.mj_fwdPosition(m, d)
        assert np.abs(d.efc_pos[:d.ne]).max() < 1e-6                  # m: every connect and gear tie holds
        P, ref = MX.part_poses(m, d, md, parts), spec.poses(k)
        for n in parts:
            assert np.abs(P[n] - ref[n]).max() < 1e-3, (k, n)


def test_motor_is_the_n20_line(spec, bare):
    """Stall torque at standstill, none at the free speed (cad/cots/n20.py), on the holder's cells: less torque than on a
    firm supply of the same voltage."""
    from cad.cots import n20
    mot = spec.WALK["motor"]
    assert mot["stall"] < n20.line(4.5, 0.0, n20.STALL_AMPS[1])[0] == pytest.approx(1.5 * n20.STALL_TORQUE)
    _, m = bare
    d = mujoco.MjData(m)
    d.ctrl[0] = 1.0
    jm = m.jnt_dofadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, "pinion")]
    mujoco.mj_forward(m, d)
    assert d.actuator_force[0] * 1e3 == pytest.approx(mot["stall"], rel=1e-6)
    d.qvel[jm] = mot["free_rpm"] * 2 * np.pi / 60
    mujoco.mj_forward(m, d)
    assert abs(d.actuator_force[0]) < 1e-6                           # N m (the XML keeps 6-7 digits)


def test_pose_numbers(spec):
    """The report's crank pose numbers are the sweep's: a walking-turn angle of one pose step is pose 1 or 23."""
    assert W.pose_of(spec, 0.0) == pytest.approx(0.0)
    assert W.pose_of(spec, 2 * np.pi / 24) in (pytest.approx(1.0), pytest.approx(23.0))


# ---------------------------------------------------------------- the robot walking (cad/robot/out)


def test_robot_walks_today(spec, meshes):
    """Check 21 on today's robot: it walks forward, does not tip, the N20 has its margin and no part touches another
    between the sweep's poses: no FAIL."""
    rep = CV.Report()
    W.report(W.run(spec, meshes, cache=HULLS), rep)
    assert rep.fails == 0, "\n".join(ln for ln in rep.lines if "FAIL" in ln)


def test_motor_wired_backwards_fails(spec, meshes):
    """The N20's leads swapped: the robot backs off, and the check says it does not walk forward."""
    rep = CV.Report()
    W.report(W.run(spec, meshes, seconds=2.5, cache=HULLS, reverse=True, screen=False), rep)
    assert any("FAIL" in ln and "does not walk forward" in ln for ln in rep.lines), "\n".join(rep.lines)


def test_weak_motor_fails(spec, meshes, monkeypatch):
    """A motor with a tenth of the N20's stall torque cannot carry the walk: torque margin under 1. (A quarter still
    walks, margin 1.4 WARN, since the robot weighs its sliced 273 g instead of solid PLA's 466 g.)"""
    monkeypatch.setitem(spec.WALK["motor"], "stall", spec.WALK["motor"]["stall"] / 10)
    rep = CV.Report()
    W.report(W.run(spec, meshes, seconds=2.5, cache=HULLS, screen=False), rep)
    assert any("FAIL" in ln and "margin" in ln for ln in rep.lines), "\n".join(rep.lines)


def test_fat_post_touches_its_leg(spec, meshes):
    """Leg 0's guide post 0.5 mm fatter a side than its slot allows: the screening finds post and leg touching."""
    import trimesh
    m = meshes["leg-post-0"].copy()
    P = np.asarray(spec.WALK["legs"]["leg-0"]["pivot"], float)
    r = np.linalg.norm(m.vertices[:, :2] - P[:2], axis=1).max()
    m.apply_transform(trimesh.transformations.translation_matrix([P[0], P[1], 0]) @
                      np.diag([(r + 0.5) / r, (r + 0.5) / r, 1.0, 1.0]) @
                      trimesh.transformations.translation_matrix([-P[0], -P[1], 0]))
    fat = dict(meshes, **{"leg-post-0": m})
    md = MX.build(spec, fat, cache=HULLS)
    model = mujoco.MjModel.from_xml_string(md.xml)
    states = [(a, MX.qpos_at(model, spec, np.radians(a))) for a in np.arange(0.0, 360.0, 7.5)]
    found, _, _ = W.screen_parts(model, md, spec, fat, states, only=["leg-post-0"])
    assert ("leg-0", "leg-post-0") in found, found


def test_printed_parts_weigh_what_the_slicer_lays_down(spec):
    """2026-12-18 (Morante: «tienes todos los datos»): solid PLA made the robot 466 g; the sliced plates give each
    part its walls and infill. Bambu numbers unnamed G-code labels in object order: the red plate's first object is
    the body, 71.3 g, not the 129 g of its solid volume. Robot batch 2 (2026-12-20) re-sliced the plates for the new
    body and base (joint A + C, leg guide): 68.8 g and 24.9 g. On 2026-12-21 the leg posts joined the base on
    the blue plate (Morante wants them blue) and it was re-sliced: base 24.7 g, posts 0.48 g each. 2026-12-30, lighter body
    (no hidden blocks behind the eyes, a light range from the roof to its joint): 51.6 g."""
    body = PR.object_masses(os.path.join(ROOT, "print", "robot", "robot-red-1.3mf"))
    assert {o["name"] for o in body} == {"body-0.stl", "leg-0-1.stl", "leg-4-2.stl", "leg-3-3.stl", "leg-7-4.stl"}
    b = next(o for o in body if o["name"] == "body-0.stl")
    assert b["part_g"] == pytest.approx(51.6, abs=0.1) and b["part_g"] / b["volume"] < 0.8 * MX.RHO_PLA.value
    base = PR.object_masses(os.path.join(ROOT, "print", "robot", "robot-blue.3mf"))
    g = {o["name"]: o["part_g"] for o in base}
    assert set(g) == {"base.stl"} | {f"leg-post-{i}.stl" for i in range(8)}
    assert g["base.stl"] == pytest.approx(24.7, abs=0.1) and g["leg-post-0.stl"] == pytest.approx(0.48, abs=0.02)
    sl = MX.sliced(spec.WALK["sliced"], spec.PARTS)
    assert {"base"} | {f"leg-post-{i}" for i in range(8)} <= set(sl)
    assert {f"leg-{i}" for i in range(8)} <= set(sl) and {"crank-2", "crank-gear-2", "body"} <= set(sl)
