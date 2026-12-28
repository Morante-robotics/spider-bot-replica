"""The spare gear set beside the first: the hub faces with the groove that tells them apart -> images/spare-mark.png.
    uv run --no-sync python cad/train/probes/spare_view.py   (after layout3d.py and GEARS=spare layout3d.py)"""
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, trimesh
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out"); fig = plt.figure(figsize=(12, 8)); l = np.array([.4, -.5, .77])
for r, pre in enumerate(("", "spare-")):
    for c, (n, s) in enumerate((("crank-gear-2", 1), ("idler-2", -1), ("pinion", 1))):
        t = trimesh.load(os.path.join(OUT, pre + n + ".stl")); v = t.vertices - t.bounds.mean(0); v = np.c_[v[:, 1] * s, v[:, 2], v[:, 0] * s]; k = trimesh.Trimesh(v, t.faces, process=False).face_normals; ax = fig.add_subplot(2, 3, 3 * r + c + 1, projection="3d", proj_type="ortho")
        g = .35 + .6 * np.clip(k @ l, 0, 1); ax.add_collection3d(Poly3DCollection(v[t.faces], facecolors=np.c_[g, g * .85, g * .3, np.ones(len(g))])); ax.set(xlim=(-8, 8), ylim=(-8, 8), zlim=(-8, 8), title=(pre or "first set: ") + n); ax.view_init(68, -70); ax.set_axis_off()
fig.tight_layout(); fig.savefig(os.path.join(OUT, "..", "images", "spare-mark.png"), dpi=80)
