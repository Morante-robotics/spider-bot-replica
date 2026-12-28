"""The scenario «legs guided while walking» with a friction of its own on the leg-post contacts. `rh sim` leaves those pairs at MuJoCo's
default, 1.0; printed PLA on PLA is about 0.35 (assumed). The crank pin is a joint in that model, not a contact: it has no friction to set.
The check itself runs as it is (rh verify, check 22); this only says how much of its answer is that 1.0.
    uv run --no-sync python cad/train/probes/legs_guided.py [friction ...]      (default 1.0 0.35)"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); sys.path.insert(0, ROOT)
from robotics_harness.cad import verify as CV
from robotics_harness.sim import mjcf as MX, scenarios as SC
SPEC = os.path.join(ROOT, "cad", "robot", "verify.py"); NAME = "legs guided while walking"
spec = CV.load_spec(SPEC); meshes = CV.load_meshes(spec, SPEC); build = MX.build
for mu in [float(v) for v in sys.argv[1:]] or [1.0, 0.35]:
    def with_mu(*a, **k):
        md = build(*a, **k); n = md.xml.count("<pair "); md.xml = md.xml.replace("<pair ", f'<pair friction="{mu} {mu} 0.005 0.0001 0.0001" '); print(f"  {n} contact pairs at friction {mu}"); return md
    MX.build = with_mu
    for r in SC.run(spec, meshes, only=[NAME], cache=os.path.join(ROOT, "cad", "robot", "out", "mjcf", "hulls")):
        if "legs" not in r: print(mu, r.get("not_evaluated")); continue
        lim = r["limit"]["turn_deg"]; print(f"friction {mu}: {r['turns']:.2f} crank turns; most each leg leaves its line, deg (limit {lim}): " + ", ".join(f"{n} {v:.1f}" for n, v in r["legs"].items())
                                            + "  -> " + ("over: " + ", ".join(n for n, v in r["legs"].items() if v > lim) if max(r["legs"].values()) > lim else "all inside"), flush=True)
