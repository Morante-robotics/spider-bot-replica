"""The trap of the scenario «legs guided while walking»: every leg post grown by some mm a side must stop the crank or throw a leg off its line,
and the real posts must not. Needs robotics-harness with `pin_tilt` (released legs tilt on their pins and touch as hard as the rest).
    uv run --no-sync python cad/train/probes/legs_ball.py [post growth mm a side, 0]"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); sys.path.insert(0, ROOT)
import numpy as np
from robotics_harness.cad import verify as CV
from robotics_harness.sim import scenarios as SC
SPEC = os.path.join(ROOT, "cad", "robot", "verify.py"); fat = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
spec = CV.load_spec(SPEC); meshes = CV.load_meshes(spec, SPEC)
if fat:
    for i in range(8):
        m = meshes[f"leg-post-{i}"]; c = m.bounds.mean(0); e = m.extents
        m.vertices = c + (m.vertices - c) * np.array([1 + 2 * fat / e[0], 1 + 2 * fat / e[1], 1.0])
res = SC.run(spec, meshes, only=["legs guided while walking"], cache=os.path.join(ROOT, "cad", "robot", "out", "mjcf", "hulls"))
rep = CV.Report(); SC.report(spec, res, rep); print(f"post +{fat} mm a side: {res[0].get('turns', 0):.2f} crank turns\n" + rep.text())
