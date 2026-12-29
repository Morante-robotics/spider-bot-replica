"""Is a jam in «legs guided while walking» the robot's or the model's? The same scenario with finer contact shapes (tol, mm: 0.2 is the check's, the
leg-post clearance is 0.25) and a few grams more or less on the chassis, which a real jam would not notice. Prints the crank's turns, where it stopped, and the contacts then.
    uv run --no-sync python cad/train/probes/legs_spread.py [tol 0.2] [grams 0] [seconds 1.4] [time step, s: 2.5e-4]
A leg more than the clearance inside its post (deepest contact, printed) is a contact the solver lost, not a jam."""
import os, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); sys.path.insert(0, ROOT)
import numpy as np, mujoco
from robotics_harness.cad import verify as CV
from robotics_harness.sim import scenarios as SC
SPEC = os.path.join(ROOT, "cad", "robot", "verify.py"); NAME = "legs guided while walking"
tol, dm, sec, dt = (float(a) for a in (sys.argv[1:] + ["0.2", "0", "1.4", "2.5e-4"][len(sys.argv) - 1:]))
spec = CV.load_spec(SPEC); meshes = CV.load_meshes(spec, SPEC)
sc = next(s for s in spec.SIM["scenarios"] if s["name"] == NAME); sc.update(tol_mm=tol, seconds=sec, budget_s=6000.0)
g, why = spec.WALK["extra_mass"]["wires"]; spec.WALK["extra_mass"]["wires"] = (g + dm, why)
spec.WALK["timestep"] = dt
trace, step, deep = [], mujoco.mj_step, [0.0, None, 0.0]


def traced(model, data):
    step(model, data)
    if data.ncon and (k := int(np.argmin(data.contact.dist[:data.ncon]))) >= 0 and data.contact.dist[k] * 1e3 < deep[0]:
        deep[:] = [float(data.contact.dist[k]) * 1e3, tuple(model.body(model.geom_bodyid[x]).name for x in data.contact.geom[k]), float(data.time)]
    if len(trace) == 0 or data.time - trace[-1][0] >= 0.02:
        q = [float(data.qpos[model.jnt_qposadr[model.joint(f"crank-{i + 1}").id]]) / 2 / np.pi for i in range(4)]
        c = {}
        for k in range(data.ncon):
            n = tuple(model.body(model.geom_bodyid[x]).name for x in (data.contact[k].geom1, data.contact[k].geom2)); f = np.zeros(6)
            mujoco.mj_contactForce(model, data, k, f); d, p = c.get(n, (0.0, 0.0)); c[n] = (min(d, data.contact[k].dist * 1e3), p + abs(f[0]))
        trace.append((data.time, q[0], sorted(((round(p, 1), round(d, 3), *n) for n, (d, p) in c.items()), reverse=True)[:3]))


mujoco.mj_step = traced; t = time.time()
r = SC.run(spec, meshes, only=[NAME], cache=os.path.join(ROOT, "cad", "robot", "out", "mjcf", "hulls"))[0]
print(f"tol {tol} mm, {dm:+g} g, {sec} s, step {dt * 1e3:g} ms: {r.get('turns', -1):.2f} crank turns; pairs {r.get('pairs')}; worst contact error {max(c['error_mm'] for c in r['contacts']):.3f} mm; {time.time() - t:.0f} s wall", r.get("not_evaluated", ""))
if "legs" in r: print("  off line, deg:", {k: round(v, 1) for k, v in r["legs"].items()}, "tilt:", {k: round(v[0], 1) for k, v in r["tilt"].items()})
print(f"  deepest contact {deep[0]:.3f} mm, {deep[1]}, at t {deep[2]:.3f}")
for a in trace[::3]: print(f"  t {a[0]:.2f} turn {a[1]:+.3f}", a[2])
