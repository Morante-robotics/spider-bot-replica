"""The live-MuJoCo viewer's data (viewer/src/build.py): the web model, viewer.json's geoms, crank table and warning
anchors. Needs cad/robot/out (GitHub Actions builds it) and skips without it; mujoco.js is not needed (the functions
are called, not main())."""
import glob
import json
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [os.path.join(HERE, ".."), ROOT, os.path.join(ROOT, "viewer", "src")]
mujoco = pytest.importorskip("mujoco")
import mjcf_export as MX  # noqa: E402

RB = os.path.join(ROOT, "cad", "robot")
OUT = os.path.join(RB, "out")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    if not glob.glob(os.path.join(OUT, "leg-*.stl")) or not os.path.exists(os.path.join(OUT, "crank-1.stl")):
        pytest.skip("cad/robot/out not built: run cad/robot/build.py first")
    import importlib.util                           # by path: "build" is also cad/robot/build.py
    sp = importlib.util.spec_from_file_location("viewer_build", os.path.join(ROOT, "viewer", "src", "build.py"))
    build = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(build)
    cwd = os.getcwd()
    os.chdir(RB)                                    # as build.py main() does: the spec's relative paths
    try:
        spec, meshes = MX.load(os.path.join(RB, "verify.py"))
        out = str(tmp_path_factory.mktemp("dist"))
        build.web_model(spec, meshes, out, None)
        model = mujoco.MjModel.from_xml_path(os.path.join(out, "spider-bot.xml"))
        meta = build.build_json(spec, meshes, model)
    finally:
        os.chdir(cwd)
    json.dumps(meta)                                # it must be JSON as it stands
    return spec, out, model, meta


def test_web_model_changes_only_timestep_and_ctrlrange(built):
    _, _, model, meta = built
    assert model.opt.timestep == 1e-3
    assert tuple(model.actuator_ctrlrange[0]) == (-1.0, 1.0)
    assert meta["motor"]["free_rpm"] == pytest.approx(100.0) and meta["motor"]["nominal_voltage"] == 3.0
    # the DC motor's line holds for either sign: torque = u * stall at standstill, and u * stall - drag * w
    d = mujoco.MjData(model)
    jm = model.jnt_dofadr[mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "pinion")]
    for u in (1.0, 0.5, -1.0):
        d.ctrl[0] = u
        d.qvel[:] = 0
        mujoco.mj_forward(model, d)
        stall = d.actuator_force[0]
        assert stall == pytest.approx(u * meta["motor"]["stall_torque_Nmm"] * 1e-3, rel=1e-6)
        d.qvel[jm] = u * 100 * 2 * np.pi / 60                     # its own free speed: no torque
        mujoco.mj_forward(model, d)
        assert abs(d.actuator_force[0]) < 1e-6


def test_every_visual_geom_has_an_entry_and_vice_versa(built):
    spec, out, model, meta = built
    group1 = {mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, g) for g in range(model.ngeom) if model.geom_group[g] == 1}
    entries = [g["geom"] for g in meta["geoms"]]
    assert len(entries) == len(set(entries))
    assert set(entries) == group1 and group1
    for g in meta["geoms"]:
        assert g["part"] in spec.PARTS and os.path.exists(os.path.join(out, "meshes", g["part"] + ".stl"))
        assert g["group"] in ("carcasas", "patas", "motriz", "energia", "comprado") and g["label"]
    assert any(g["moving"] for g in meta["geoms"]) and any(g["bought"] for g in meta["geoms"])
    assert meta["floor"]["geom"] == "floor" and mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "floor") >= 0
    assert mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, 0) == meta["motor"]["actuator"]
    assert mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_KEY, meta["motor"]["keyframe"]) == meta["motor"]["keyframe_name"]


def test_crank_table_places_the_legs_as_verify_does(built):
    """The table at the 24 crank poses (no physics, only the page's slider) puts every part where verify.poses(k) does."""
    spec, _, model, meta = built
    md = MX.build(spec, None, geoms=False)
    c = meta["crank"]
    assert len(c["q"]) == 360 and len(c["joints"]) == model.nq - 7 == len(c["q"][0])
    names = [mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, j) for j in range(1, model.njnt)]
    assert names == c["joints"]
    d = mujoco.MjData(model)
    # the legs and cranks repeat every turn; a gear's joint is ratio x the crank angle, which does not (a fractional
    # ratio): the table's gear values at 345° are not verify.poses(1)'s at -15°, so the gears are not compared
    parts = list(spec.WALK["legs"]) + list(spec.WALK["cranks"])
    for k in range(24):
        d.qpos[:7] = c["base_qpos"]
        d.qpos[7:] = c["q"][c["pose_deg"][k]]
        mujoco.mj_fwdPosition(model, d)
        assert np.abs(d.efc_pos[:d.ne]).max() < 1e-6              # every connect and gear tie holds
        P, ref = MX.part_poses(model, d, md, parts), spec.poses(k)
        for n in parts:
            assert np.abs(P[n] - ref[n]).max() < 1e-3, (k, n)    # mm


def test_web_model_walks_as_the_check_21_model(built):
    """4 s with the motor on, from the keyframe: at 1 ms within 5 % of the same model at 0.25 ms."""
    _, out, _, meta = built
    xml = open(os.path.join(out, "spider-bot.xml")).read()
    fwd = {}
    for dt in ("0.001", "0.00025"):
        path = os.path.join(out, f"dt-{dt}.xml")
        open(path, "w").write(xml.replace('timestep="0.001"', f'timestep="{dt}"'))
        m = mujoco.MjModel.from_xml_path(path)
        d = mujoco.MjData(m)
        mujoco.mj_resetDataKeyframe(m, d, meta["motor"]["keyframe"])
        while d.time < 4.0 - 1e-9:
            mujoco.mj_step(m, d)
        fwd[dt] = -d.qpos[1] * 1000                               # mm, forward is -Y
    assert fwd["0.00025"] > 50
    assert abs(fwd["0.001"] - fwd["0.00025"]) <= 0.05 * fwd["0.00025"], fwd


def test_every_warning_anchor_has_its_body(built):
    _, _, model, meta = built
    for w in meta["warnings"]:
        assert "anchors" in w and len(w["anchors"]) == len(w["at"])
        for a in w["anchors"]:
            assert mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, a["body"]) >= 0
            assert len(a["local"]) == 3 and all(abs(x) < 0.5 for x in a["local"])      # metres, near the robot


def test_report_parsing():
    import importlib.util
    sp = importlib.util.spec_from_file_location("viewer_build", os.path.join(ROOT, "viewer", "src", "build.py"))
    build = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(build)
    head, rows = build.parse_report(os.path.join(RB, "verify-result.txt"))
    assert head.startswith("cad_verify:") and rows
    iss = build.select_issues([("FAIL", 2, "a × b: too close"), ("WARN", 5, "a × b: thin")], {"a", "b"},
                               lambda a, b: ([0.0, 1.0, 2.0], 0.3))
    assert [i["level"] for i in iss] == ["fail"] and iss[0]["at"] == [[0.0, 1.0, 2.0]]
