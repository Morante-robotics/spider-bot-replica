"""Surface samples of the parts that stay, for the clearance probes: legs over the 24 poses, base, body, posts, holder,
lid, switch, LEDs. Writes the scratch file given (npz). uv run --no-sync python cad/train/probes/sample.py <out.npz>"""
import os, sys
import numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path[:0] = [R, R + "/cad", R + "/cad/robot"]
os.chdir(R + "/cad/robot")
import trimesh
import verify as V
OUT = sys.argv[1]
S = {}
def samp(n, k):
    p = V.PARTS[n]; m = p.get("mesh"); m = m if m is not None else trimesh.load(p["stl"])
    q, _ = trimesh.sample.sample_surface(m, k, seed=1)
    return np.vstack([q, m.vertices])
box = lambda q: q[(np.abs(q[:, 0]) < 34) & (np.abs(q[:, 1]) < 45) & (q[:, 2] > -2) & (q[:, 2] < 75)]
for i in range(8):
    q = samp(f"leg-{i}", 90000)
    for t in range(24):
        X = V.poses(t).get(f"leg-{i}", np.eye(4)); S[f"leg-{i}@{t}"] = box(q @ X[:3, :3].T + X[:3, 3]).astype("f4")
for n in ["base", "body"]: S[n] = box(samp(n, 900000)).astype("f4")
for n in [f"leg-post-{k}" for k in range(8)] + ["cell-holder", "cell-lid", "jst-xh", "ss12d00-switch", "leds"]:
    if n in V.PARTS: S[n] = box(samp(n, 60000)).astype("f4")
np.savez(OUT, **S); print({k: len(v) for k, v in S.items() if "@" not in k})
L = np.vstack([v for k, v in S.items() if "@" in k])
Oy = [-27.83, -10.85, 6.37, 24.92]
for i, y in enumerate(Oy):
    d = np.hypot(L[:, 1] - y, L[:, 2] - 17)
    print("crank", i + 1, "legs' least |x| within r 6.5:", round(float(np.abs(L[d < 6.5, 0]).min()), 2), "r 8.2:", round(float(np.abs(L[d < 8.2, 0]).min()), 2))
for z in range(20, 62, 3):
    m = np.abs(L[:, 2] - z) < 1.5
    print("z", z, "legs least |x| by y:", [(y, round(float(np.abs(L[m & (np.abs(L[:, 1] - y) < 3), 0]).min()), 1) if (m & (np.abs(L[:, 1] - y) < 3)).any() else "-") for y in range(-34, 35, 6)])
