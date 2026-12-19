"""Writes the viewer (live MuJoCo in the browser): everything it loads, from the robot as it stands today, into viewer/dist/ (not committed):

    spider-bot.xml, meshes/   the web model: the published MuJoCo model (tools/mjcf_export.py, the real parts shown, the
                              collision hulls hidden in group 3) with timestep 1 ms and the motor's ctrl range -1..1
    viewer.json               what the page needs besides the physics (schema: viewer/README.md «New viewer»)
    index.html, three-r147.js the page (viewer/src/web.html) and its renderer, copied
    mujoco.js, mujoco.wasm    MuJoCo for the browser, npm @mujoco/mujoco (vendor.sh mujoco; downloaded when missing)

    uv run python viewer/src/build.py --out viewer/dist                     # from the CAD (cad/robot/out must be built)
    uv run python viewer/src/build.py --out viewer/dist --model sim/mujoco  # from an existing mjcf_export --publish folder

The physics is not touched: the model is mjcf_export's, bar those two attributes (see WEB_NOTE). Units in viewer.json:
metres and radians, as MuJoCo has them, except where a key says mm or deg; the robot frame is MuJoCo's world frame at
qpos 0 (z up, forward = -Y).
"""
import argparse, json, math, os, re, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__)); VIEWER = os.path.dirname(HERE); ROOT = os.path.dirname(VIEWER)
RB = os.path.join(ROOT, "cad", "robot")
sys.path[:0] = [HERE, os.path.join(ROOT, "tools"), ROOT, RB]

WEB_TIMESTEP = 1e-3        # s: the browser runs ~3.4x real time at 1 ms (check 21 uses the spec's 0.25 ms)
NOMINAL_V = 3.0            # the N20's rated voltage (cad/cots/n20.py: «3 V, 100 rpm»); ctrl = battery voltage / this
MUJOCO_VERSION = "3.10.0"

WEB_NOTE = """web viewer model: made by viewer/src/build.py from the published model. Two attributes differ from it, nothing else:
 timestep 1 ms (the published model and check 21 use 0.25 ms) and the motor's ctrlrange -1..1 (it was 0..1).
 ctrl = battery voltage / nominal voltage (3 V); a negative ctrl is the motor's leads swapped. This is exact for a DC
 motor: its stall torque and its free speed both scale with the voltage u (torque = u*stall*(1 - w/(u*w_free))), and the
 actuator below, force = gain*ctrl + biasprm[2]*w with gain = stall and biasprm[2] = -stall/w_free, is that line:
 u*stall - (stall/w_free)*w, linear in u, so ctrl -1..1 is -3 V..+3 V with the sign flipping the stall torque and the
 free speed, and the speed-dependent term is the same back-EMF drag for either sign."""


# ---- names, groups and the report's rows (no CAD imports: the spec V and the geometry are passed in)
LEG = re.compile(r"^leg-\d+$")                         # leg-0..7; leg-post-k is the guide post under leg k

EN = {"base": "base", "body": "body", "n20-motor": "N20 motor, 3 V (metal gearbox, Ø3 D-shaft)",
      "ag13-cells": "6 × AG13 / LR44 cell", "cell-springs": "3 × conical spring 7 mm", "nickel-strip": "nickel strip 0.3",
      "ss12d00-switch": "SS12D00G3 switch", "leds": "2 × 5 mm LED + resistor", "jst-xh": "JST-XH 3-pin (pair)"}


def group(n, V):
    if n in ("base", "body"): return "carcasas"
    if LEG.match(n) or n.startswith("leg-post-"): return "patas"   # the posts are the legs' guide
    if n in ("cell-holder", "cell-lid"): return "energia"
    if V.PARTS[n].get("hardware"): return "comprado"
    return "motriz"                                      # spine, cranks, idlers, sleeves, transfer, drive unit, pinion


def en_label(n, V):                                       # the public viewer is in English; LABELS["es"] is the workshop kit's
    if n in EN: return EN[n]
    if LEG.match(n): return f"leg {int(n[4:]) + 1}"
    if n.startswith("leg-post-"): return f"leg post {int(n[9:]) + 1}"
    lab = V.PARTS[n].get("label", "")
    if V.PARTS[n].get("hardware") and lab.startswith("M2"): return f"{lab.replace('x', '×').replace(' Allen', '').replace('.0', '')} socket screw ({n})"
    return n.replace("-", " ")


def parse_report(path):
    """(head, rows): the «cad_verify:» line of cad/robot/verify-result.txt and its FAIL/WARN rows as (level, section, text)."""
    txt = open(path).read().splitlines()
    head = next((l for l in txt if l.startswith("cad_verify:")), "")
    sec = None; raw = []
    for l in txt:
        m = re.match(r"== (\d+) ", l)
        if m: sec = int(m.group(1)); continue
        m = re.match(r"\s+(FAIL|WARN)\s+(.*)", l)
        if m: raw.append((m.group(1), sec, m.group(2)))
    return head, raw


def select_issues(raw, known, closest):
    """The warnings the viewer shows, from parse_report's rows. known: the part names; closest(a, b) -> (point, distance)
    where the two parts come closest at pose 0 (mm, robot frame)."""
    issues = []; leg_base = []
    for lvl, sec_, msg in raw:
        pair = re.match(r"(\S+) × (\S+?)(?: \(.*?\))?: (.*)", msg)
        if lvl == "WARN" and sec_ not in (2, 9): continue                            # print-orientation and wall-thickness notes are not fit problems
        if not pair:
            issues.append(dict(level=lvl.lower(), kind="other", parts=[], at=[], text=msg[:200])); continue
        a, b, rest = pair.groups()
        if a not in known or b not in known: continue
        at, dist = closest(a, b)
        if lvl == "WARN" and sec_ == 9 and "not measured" in rest:
            if LEG.match(a) and b == "base": leg_base.append((a, at)); continue
            issues.append(dict(level="warn", kind="unmeasured", parts=[a, b], at=[at], dist=round(dist, 2), text=rest[:160]))
        elif lvl == "WARN" and "coarse" in rest:
            g = re.search(r"gap ([\d.]+) mm", rest)
            issues.append(dict(level="warn", kind="coarse", parts=[a, b], at=[at], gap=float(g.group(1)) if g else None, text=rest[:160]))
        elif lvl == "FAIL":
            issues.append(dict(level="fail", kind="fail", parts=[a, b], at=[at], dist=round(dist, 2), text=rest[:200]))
        elif lvl == "WARN":
            issues.append(dict(level="warn", kind="other", parts=[a, b], at=[at], text=rest[:160]))
    if leg_base:
        issues.append(dict(level="warn", kind="unmeasured", parts=["base"] + [a for a, _ in leg_base], at=[p for _, p in leg_base], group="legs-base",
                           text="leg necks in the base's windows: fit not measured yet"))
    issues.sort(key=lambda i: (i["level"] != "fail", ))
    return issues


def patch_xml(xml):
    """The web model's two changes to the published XML (a regex, no second copy of the physics)."""
    xml, n1 = re.subn(r'(<option [^>]*?timestep=")[^"]*(")', rf'\g<1>{WEB_TIMESTEP:g}\g<2>', xml, count=1)
    xml, n2 = re.subn(r'(<general name="motor"[^>]*?ctrlrange=")0 1(")', r'\g<1>-1 1\g<2>', xml, count=1)
    if n1 != 1 or n2 != 1:
        sys.exit("build.py: the published XML has no <option timestep=...> or no motor ctrlrange=\"0 1\": did mjcf_export change?")
    head, rest = xml.split("\n", 1)
    return head + "\n<!--\n" + WEB_NOTE.replace("--", "- -") + "\n-->\n" + rest


def web_model(spec, meshes, out, model_dir):
    """spider-bot.xml + meshes/ in `out`: from `model_dir` (a mjcf_export --publish folder) or built from the CAD."""
    import mjcf_export as MX
    if model_dir:
        xml = open(os.path.join(model_dir, "spider-bot.xml")).read()
        mdir = os.path.join(out, "meshes")
        shutil.rmtree(mdir, ignore_errors=True)
        shutil.copytree(os.path.join(model_dir, "meshes"), mdir)
    else:
        visual = {}
        md = MX.build(spec, meshes, cache=os.path.join(RB, "out", "mjcf", "hulls"), visual=visual)
        tmp = os.path.join(out, "_publish")
        xml = open(MX.write_model(md, tmp, visual)).read()
        shutil.rmtree(os.path.join(out, "meshes"), ignore_errors=True)
        shutil.move(os.path.join(tmp, "meshes"), os.path.join(out, "meshes"))
        shutil.rmtree(tmp)
    open(os.path.join(out, "spider-bot.xml"), "w").write(patch_xml(xml))


def check_motor(model):
    """The actuator is the DC motor's line, so ctrl in -1..1 is exact (WEB_NOTE)."""
    import numpy as np
    assert model.nu == 1 and model.actuator_biastype[0] == 1 and model.actuator_gaintype[0] == 0
    gain, bias = model.actuator_gainprm[0], model.actuator_biasprm[0]
    assert gain[0] > 0 and bias[0] == 0 and bias[1] == 0 and bias[2] < 0, (gain[:3], bias[:3])
    assert np.allclose(model.actuator_ctrlrange[0], (-1, 1)), model.actuator_ctrlrange[0]
    return float(gain[0]), float(-gain[0] / bias[2])      # stall torque N m, free speed rad/s


def build_json(spec, meshes, model):
    import mujoco, numpy as np, trimesh
    import mjcf_export as MX, drive
    from scipy.spatial import cKDTree
    names = lambda kind, i: mujoco.mj_id2name(model, kind, i)
    O = mujoco.mjtObj
    data = mujoco.MjData(model)
    mujoco.mj_forward(model, data)
    ich = mujoco.mj_name2id(model, O.mjOBJ_BODY, "chassis")
    mats = [spec.poses(k) for k in range(24)]
    moving = {n for P in mats for n, T in P.items() if n in meshes and not np.allclose(np.asarray(T, float), np.eye(4), atol=1e-9)}

    geoms = []
    for g in range(model.ngeom):
        if model.geom_group[g] != 1:
            continue
        n = names(O.mjOBJ_GEOM, g)
        geoms.append(dict(geom=n, part=n, body=names(O.mjOBJ_BODY, int(model.geom_bodyid[g])), group=group(n, spec),
                          label=en_label(n, spec), moving=n in moving, bought=bool(spec.PARTS[n].get("hardware"))))

    ifl = mujoco.mj_name2id(model, O.mjOBJ_GEOM, "floor")
    stall, wfree = check_motor(model)
    jm = mujoco.mj_name2id(model, O.mjOBJ_JOINT, spec.WALK["motor"]["part"])

    # crank table: qpos of every joint but the free one at every 1° of crank (the walking turn is +)
    q0 = model.qpos0.copy()
    joints = [names(O.mjOBJ_JOINT, j) for j in range(1, model.njnt)]
    assert [int(model.jnt_qposadr[j]) for j in range(1, model.njnt)] == list(range(7, model.nq)), "joints are not 1-dof in order"
    table = np.array([MX.qpos_at(model, spec, math.radians(a))[7:] for a in range(360)])
    sign = float(np.dot(spec.WALK["axis"], [1.0, 0.0, 0.0]))
    pose_deg = [round(math.degrees(sign * drive.crank_angle(k))) % 360 for k in range(24)]

    # warnings: anchored to a part's body, the point in the body's frame (m): at qpos 0 every body frame is the world's
    def placed(n):
        m = meshes[n].copy(); m.apply_transform(np.asarray(mats[0].get(n, np.eye(4)), float)); return m

    def closest(a, b):
        A, B = placed(a), placed(b)
        pa = np.vstack([A.vertices, trimesh.sample.sample_surface(A, 3000, seed=0)[0]])
        pb = np.vstack([B.vertices, trimesh.sample.sample_surface(B, 3000, seed=0)[0]])
        d, j = cKDTree(pb).query(pa); i = int(np.argmin(d))
        return ((pa[i] + pb[j[i]]) / 2).round(2).tolist(), float(d[i])

    head, raw = parse_report(os.path.join(RB, "verify-result.txt"))
    issues = select_issues(raw, meshes, closest)
    body_of = {g["part"]: g["body"] for g in geoms}
    for i in issues:
        part = "base" if "base" in i["parts"] else (i["parts"][0] if i["parts"] else None)   # the marker follows this part
        if part is None:
            i["anchors"] = []; continue
        body = body_of[part]; ib = mujoco.mj_name2id(model, O.mjOBJ_BODY, body)
        o = data.xpos[ib] - data.xpos[ich]                   # body origin in the robot frame at qpos 0, m
        i["anchors"] = [dict(part=part, body=body, local=np.round(np.asarray(p) * MX.MM - o, 6).tolist()) for p in i["at"]]
    stamp = time.localtime(os.path.getmtime(os.path.join(RB, "verify-result.txt")))
    return dict(
        version=1, mujoco=MUJOCO_VERSION, model=dict(xml="spider-bot.xml", meshes="meshes/", timestep=model.opt.timestep),
        report=dict(head=head, date=time.strftime("%Y-%m-%d", stamp), n_fail=sum(i["level"] == "fail" for i in issues),
                    n_warn=sum(i["level"] == "warn" for i in issues)),
        geoms=geoms,
        floor=dict(geom="floor", friction=[round(float(x), 6) for x in model.geom_friction[ifl]]),
        motor=dict(actuator=names(O.mjOBJ_ACTUATOR, 0), joint=names(O.mjOBJ_JOINT, jm), nominal_voltage=NOMINAL_V,
                   keyframe=0, keyframe_name=names(O.mjOBJ_KEY, 0), stall_torque_Nmm=round(stall * 1e3, 3),
                   free_rpm=round(wfree * 60 / (2 * math.pi), 3), ctrl_range=[-1, 1]),
        crank=dict(step_deg=1, base_qpos=np.round(q0[:7], 8).tolist(), joints=joints, qpos_first=7,
                   pose_deg=pose_deg, q=np.round(table, 8).tolist()),
        warnings=issues)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=os.path.join(VIEWER, "dist"))
    ap.add_argument("--model", default=None, help="an existing mjcf_export --publish folder (spider-bot.xml + meshes/): "
                    "skips building the model from the CAD")
    a = ap.parse_args()
    out = os.path.abspath(a.out); model_dir = os.path.abspath(a.model) if a.model else None; t0 = time.time()
    os.makedirs(out, exist_ok=True)
    if not all(os.path.exists(os.path.join(out, f)) for f in ("mujoco.js", "mujoco.wasm")):
        subprocess.run(["bash", os.path.join(HERE, "vendor.sh"), "mujoco", out], check=True)
        print(f"mujoco downloaded {time.time() - t0:.1f} s", flush=True)
    import mjcf_export as MX
    os.chdir(RB)
    spec, meshes = MX.load(os.path.join(RB, "verify.py"))
    print(f"spec and meshes {time.time() - t0:.1f} s", flush=True)
    web_model(spec, meshes, out, model_dir)
    print(f"web model {time.time() - t0:.1f} s", flush=True)
    import mujoco
    model = mujoco.MjModel.from_xml_path(os.path.join(out, "spider-bot.xml"))
    meta = build_json(spec, meshes, model)
    with open(os.path.join(out, "viewer.json"), "w") as f:
        json.dump(meta, f, separators=(",", ":"))
    for src, dst in ((os.path.join(HERE, "web.html"), "index.html"), (os.path.join(VIEWER, "three-r147.js"), "three-r147.js")):
        if not os.path.exists(src):
            sys.exit(f"build.py: {src} is missing (three-r147.js: run viewer/src/vendor.sh)")
        shutil.copyfile(src, os.path.join(out, dst))                     # the page and its renderer
    size = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(out) for f in fs)
    print(f"viewer.json {os.path.getsize(os.path.join(out, 'viewer.json')) / 1e3:.0f} kB, {len(meta['geoms'])} geoms, "
          f"{len(meta['warnings'])} warnings; {out} {size / 1e6:.1f} MB; done {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
