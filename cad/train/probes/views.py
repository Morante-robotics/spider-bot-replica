"""Pictures of layout3d.py. uv run --no-sync python cad/train/probes/views.py  -> cad/train/images/plan-*.png"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.dirname(HERE); sys.path.insert(0, TR)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh
import layout3d as L
from robotics_harness.core import figures as FG
os.makedirs(os.path.join(TR, "images"), exist_ok=True)
T = {n: trimesh.load(os.path.join(L.OUT, n + ".stl")) for n in [*L.PRINTED, *L.BOUGHT]}
RO = {n: trimesh.load(os.path.join(L.ROBOT_OUT, n + ".stl")) for n in ["base", *[f"leg-{k}" for k in range(8)], *[f"leg-post-{k}" for k in range(8)], "cell-lid"]}
COL = lambda n: ("#f0c400" if n == "spine" else "#ffdf6b" if "cap" in n else "#e8912d" if n.startswith("crank-gear") else "#d9480f" if n.startswith("crank") else "#7cb342" if n.startswith("idler")
                 else "#1e88e5" if n == "pinion" else "#c9b8f0" if n == "motor-holder" else "#e9e2c0" if n in ("cell-holder", "cell-lid") else "#9aa0a6")
def pic(name, items, view, size=(11, 8), title=None, labels=()):
    fig, ax = plt.subplots(figsize=size); pr = FG.draw(ax, items, view=view)
    for txt, p in labels:
        q = pr([p])[0]; ax.annotate(txt, q, fontsize=10, ha="center", va="center", bbox=dict(fc="white", ec="#444", lw=.6, boxstyle="round,pad=.2"))
    if title: ax.set_title(title, fontsize=13)
    fig.savefig(os.path.join(TR, "images", name), dpi=95, bbox_inches="tight"); plt.close(fig)
it = lambda n, off=(0, 0, 0), a=1.0: {"mesh": (T.get(n) if n in T else RO[n]).copy().apply_translation(off), "color": COL(n), "alpha": a}
UNIT = [n for n in T if not n.startswith("keel") and n not in ("cell-holder", "holder-screw")]
which = sys.argv[1:] or ["iso", "side", "cut", "exploded", "robot", "steps", "k1"]
MU = ["motor", "motor-shaft", "pinion", "motor-holder", "motor-screw-1", "motor-screw-2"]; TRAIN = [n for n in UNIT if n not in MU]; HOLD = ["cell-holder", "cell-lid", "holder-screw"]


def robot_parts(pose=12):
    os.chdir(os.path.join(L.ROOT, "cad", "robot")); sys.path.insert(0, os.getcwd()); sys.modules.pop("verify", None)
    import verify as V
    b = [{"mesh": RO["base"], "color": "#3f7fd0"}] + [{"mesh": RO[f"leg-post-{k}"], "color": "#7fb0ee"} for k in range(8)]; P0 = V.poses(pose)
    return b + [{"mesh": FG.simplify(RO[f"leg-{k}"].copy().apply_transform(P0.get(f"leg-{k}", np.eye(4))), .6), "color": "#d94f4f"} for k in range(8)]


def posed(n, k=12):
    m = (T if n in T else RO)[n].copy()
    if n in L.RATIO:
        a, c = np.radians(-15.0 * k * L.RATIO[n]), L.CENTRE[n]; m.apply_transform(trimesh.transformations.rotation_matrix(a, [1, 0, 0], [0, c[0], c[1]]))
    return {"mesh": m, "color": COL(n)}


if "iso" in which:
    pic("plan-iso.png", [it(n) for n in UNIT], (28, -35), title="The train with its motor (crank 1 at the left)")
    pic("plan-iso-motor.png", [it(n) for n in UNIT + ["cell-holder", "holder-screw"]], (28, 215), title="From the motor's side, with the cell holder")
if "side" in which: pic("plan-side.png", [it(n) for n in UNIT], (0, 0), title="From the right side: all four pins level")
if "cut" in which:
    items = []
    for n in UNIT + ["cell-holder", "holder-screw", "keel-1", "keel-2"]:
        m = T[n].slice_plane([0, 0, 0], [-1, 0, 0], cap=False)
        if len(m.faces): items.append({"mesh": m, "color": COL(n)})
    pic("plan-cut.png", items, (0, 0), title="Cut at the middle", size=(12, 9))
if "exploded" in which:
    items = [it("spine")]; lab = [("1 spine", (6, 0, 6))]
    for i in range(4): items += [it(f"crank-{i+1}", (40, 0, 0)), it(f"crank-gear-{i+1}", (68, 0, 0))]
    items += [it(f"idler-{i+1}", (0, 0, 42)) for i in range(3)] + [it("front-cap", (0, 0, 66)), it("rear-cap", (0, 0, 66))] + [it(n, (-22, 0, 42)) for n in ("axle-1", "axle-2", "axle-3")]
    items += [it("motor-holder", (-72, 0, 0)), it("motor", (-36, 0, 0)), it("motor-shaft", (-36, 0, 0)), it("pinion", (-20, 0, 0)), it("motor-screw-1", (-86, 0, 0)), it("motor-screw-2", (-86, 0, 0))]
    lab += [("2 cranks", (56, -40, 17)), ("2 gears, slid on", (72, -40, 17)), ("3 idlers", (0, -36, 69)), ("4 caps", (0, 38, 98)), ("3, 4 screws", (-30, -30, 69)), ("5 motor, holder and pinion, as one", (-60, -16, 28))]
    pic("plan-exploded.png", items, (22, -62), size=(14, 10), labels=lab, title="What goes where")
if "robot" in which or "steps" in which: RB = robot_parts()
if "robot" in which:
    pic("plan-in-base.png", RB + [posed(n) for n in UNIT + HOLD], (38, -40), size=(13, 9), title="In the base with the legs, body off")
    pic("plan-in-base-top.png", RB + [posed(n) for n in UNIT], (89, -90), size=(11, 9), title="From above, cell holder off")
if "steps" in which:
    fig, ax = plt.subplots(2, 2, figsize=(15, 12))
    near = [q for q in RB]
    off = lambda n, o: {**posed(n), "mesh": posed(n)["mesh"].apply_translation(o)}
    A = [(ax[0, 0], [it(n) for n in TRAIN], (26, -40), "1  The train on the bench: turn it by hand"),
         (ax[0, 1], [it(n) for n in UNIT], (26, 215), "2  Motor on, 2 screws: try it at 3 V. Then the motor off again"),
         (ax[1, 0], near + [posed(n) for n in TRAIN], (42, -40), "3  The train into the base, then the 8 legs and posts"),
         (ax[1, 1], near + [posed(n) for n in TRAIN] + [off(n, (-14, 0, 26)) for n in MU] + [off(n, (0, 0, 34)) for n in HOLD], (34, 220), "4  Motor back (from above, then in), cell holder on top")]
    for a, q, v, t in A: FG.draw(a, q, view=v); a.set_title(t, fontsize=15)
    fig.tight_layout(); fig.savefig(os.path.join(TR, "images", "plan-steps.png"), dpi=85); plt.close(fig)
if "k1" in which:
    k = {n: trimesh.load(os.path.join(L.OUT, n + ".stl")) for n in L.K1}
    on = ["crank-1", "crank-2", "crank-gear-1", "crank-gear-2", "idler-1", "front-cap", "axle-1"]
    leg = k["k1-leg-end"].copy(); c = L.A0[1][0]; leg.apply_translation([12, 0, 0])
    fig, ax = plt.subplots(1, 2, figsize=(15, 7.5))
    FG.draw(ax[0], [{"mesh": k["k1-spine"], "color": "#f0c400"}, *[it(n) for n in on], {"mesh": leg, "color": "#d94f4f"}, it("pinion", (-6, 26, -8)), it("motor", (-34, 26, -8)), it("motor-shaft", (-34, 26, -8))], view=(26, -40)); ax[0].set_title("k1: two cranks, one idler, one cap, a leg end; the pinion on the real motor", fontsize=13)
    FG.draw(ax[1], [{"mesh": k["k1-spine"], "color": "#f0c400"}, *[it(f"crank-{i}", (34, 0, 0)) for i in (1, 2)], *[it(f"crank-gear-{i}", (58, 0, 0)) for i in (1, 2)], it("idler-1", (0, 0, 24)), it("front-cap", (0, 0, 44)), it("axle-1", (-20, 0, 24)), {"mesh": k["k1-leg-end"].copy().apply_translation([70, 0, 0]), "color": "#d94f4f"}, it("pinion", (0, 26, 0))], view=(22, -60)); ax[1].set_title("Its parts", fontsize=13)
    fig.tight_layout(); fig.savefig(os.path.join(TR, "images", "plan-k1.png"), dpi=85); plt.close(fig)
