"""Pictures of the jam-diagnosis kit, from the built STLs (cad/robot/out). The cell holder, lid and wiring are left
out: the printed robot still carries the old holder.

    uv run python -B kits/07-jam-diagnosis/pictures.py
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
ROBOT = os.path.join(HERE, "..", "..", "cad", "robot")
sys.path.insert(0, ROBOT)
import verify as V                                                              # noqa: E402
from robotics_harness.core import figures as F                                  # noqa: E402

COL = F.colours(V)
HI, SKIN, GREY = "#12b84a", "#e8b088", "#b9bcc2"
DRIVE = ["spine", "crank-1", "crank-2", "crank-3", "crank-4", "idler-1", "idler-2", "idler-3", "journal-cap",
         "motor-u", "transfer", "transfer-pin", "axle-1", "axle-2", "axle-3"]
MOTOR = ["n20-motor", "n20-shaft", "pinion"]
LEGS = [f"leg-{k}" for k in range(8)]
POSTS = [f"leg-post-{k}" for k in range(8)]
SCREWS = [f"post-screw-{k}" for k in range(8)]
ROBOT_PARTS = ["base", *DRIVE, *MOTOR, "transfer-cheek", "strap-screw", *LEGS, *POSTS, *SCREWS]


def mesh(n):
    p = V.PARTS[n]
    m = p.get("mesh")
    return m.copy() if m is not None else trimesh.load(os.path.join(ROBOT, p["stl"]))


M = {n: mesh(n) for n in ROBOT_PARTS}


def item(n, hi=(), lift=(0, 0, 0), alpha=1.0):
    m = M[n].copy()
    m.apply_translation(lift)
    return {"mesh": m, "color": HI if n in hi else COL.get(n, GREY), "alpha": alpha}


def panel(ax, items, view, labels=(), title=None):
    proj = F.draw(ax, items, view=view)
    if labels:
        F.side_labels(ax, [(proj(p)[0], t) for p, t in labels])
    if title:
        ax.set_title(title, fontsize=F.FONT + 1)
    return proj


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), dpi=130, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(name)


def centre(n):
    return M[n].bounds.mean(axis=0)


def finger(tip, up=(0, 0, 1), r=4.5, length=26):
    up = np.asarray(up, float) / np.linalg.norm(up)
    a = np.asarray(tip, float) + up * r
    c = trimesh.creation.capsule(height=length, radius=r)
    c.apply_translation(-c.bounds.mean(axis=0))
    c.apply_transform(trimesh.geometry.align_vectors([0, 0, 1], up))
    c.apply_translation(a + up * length / 2)
    return {"mesh": c, "color": SKIN, "alpha": 0.95, "edges": False}


# set-up: body off, robot on a cup, legs in the air
fig, ax = plt.subplots(figsize=(9, 6.5))
cup = trimesh.creation.cylinder(radius=22, height=60, sections=40)
cup.apply_translation([0, 0, -30.2])
panel(ax, [item(n, hi=["n20-motor"]) for n in ROBOT_PARTS] + [{"mesh": cup, "color": GREY}], (20, -55),
      labels=[((-10, -2, 54), "motor (body off)"), ((0, 0, -30), "cup: legs hang free"),
              (M["base"].bounds[0] + [8, 8, 15], "base")])
save(fig, "setup.png")

# A1: probes on the motor's two solder points, at its rear end
x0 = M["n20-motor"].bounds[0][0]
cy, cz = centre("n20-motor")[1:]
probes = []
for dy, c in ((-3.2, "#d62728"), (3.2, "#222222")):
    tip = np.array([x0 - 0.3, cy + dy, cz])
    d = np.array([-1.0, dy / 12, 0.55])
    d /= np.linalg.norm(d)
    p = trimesh.creation.cylinder(radius=0.9, segment=[tip, tip + 30 * d], sections=12)
    probes.append({"mesh": p, "color": c})
fig, ax = plt.subplots(figsize=(9, 6))
panel(ax, [item(n, hi=["n20-motor"]) for n in DRIVE + MOTOR + ["transfer-cheek", "strap-screw"]] + probes, (18, -150),
      labels=[((x0, cy - 3.2, cz), "red probe: one motor wire\n(its solder point at the rear)"),
              ((x0, cy + 3.2, cz), "black probe: the other")])
save(fig, "a1.png")

# A2: the clamp's screw and where the finger rests
top = M["transfer-cheek"].bounds[1][2]
spot = [-15.0, cy, top]
fig, ax = plt.subplots(figsize=(9, 6.5))
panel(ax, [item(n, hi=["strap-screw"]) for n in DRIVE + MOTOR + ["transfer-cheek", "strap-screw"]] + [finger(spot)],
      (28, -125), labels=[([-1.0, -12.0, M["strap-screw"].bounds[1][2]], "clamp screw: back it out\n1 turn (2.5 mm key)"),
                          (spot, "finger here, light:\non the clamp, over the motor's tail"),
                          ])
save(fig, "a2.png")


def posts(name, out):
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 6.2))
    hi = [f"leg-post-{k}" for k in out]
    lab = [([*centre(f"leg-post-{k}")[:2], M[f"leg-post-{k}"].bounds[1][2]], f"leg {k}") for k in out]
    panel(axes[0], [item(n, hi=hi, lift=(0, 0, 0)) for n in ROBOT_PARTS if n not in SCREWS], (90, -90), lab,
          "From above (front at the bottom): posts out")
    sc = [f"post-screw-{k}" for k in out]
    lab = [([*centre(f"post-screw-{k}")[:2], M[f"post-screw-{k}"].bounds[0][2]], f"leg {k}") for k in out]
    panel(axes[1], [item(n, hi=sc) for n in ["base", *SCREWS, *LEGS]], (-90, -90), lab,
          "From below (front at the top): their screws")
    fig.subplots_adjust(wspace=0.3)
    save(fig, name)


posts("a3.png", [0, 3, 4, 7])
posts("a4.png", [1, 2, 5, 6])

# A5: clamp + motor + pinion out as one, then turn the big gear by hand
lift = (0, 0, 42)
up = ["transfer-cheek", *MOTOR]
fig, ax = plt.subplots(figsize=(9, 8))
big = M["transfer"].bounds
gear_top = [big[1][0] - 1.5, centre("transfer")[1], big[1][2]]
items = [item(n, hi=["transfer"]) for n in DRIVE]
items += [item(n, lift=lift) for n in up] + [item("strap-screw", hi=["strap-screw"], lift=(0, -6, 66))]
proj = panel(ax, items, (20, -40),
             labels=[([-1.0, -18.0, M["strap-screw"].bounds[1][2] + 66], "1. screw out"),
                     ([-10, cy, top + 42], "2. clamp + motor + pinion\nstraight up, as one"),
                     (gear_top, "3. turn the double gear\nby a fingertip")])
F.move_arrow(ax, proj, [-16, -14, 60], [-16, -14, 88], "#1a1a1a")
save(fig, "a5.png")

# A5b: the motor alone in its U, held by a finger (the clamp out), as on 2026-12-22
mtop = M["n20-motor"].bounds[1][2]
fig, ax = plt.subplots(figsize=(9, 6.5))
panel(ax, [item(n, hi=["n20-motor"]) for n in DRIVE + MOTOR] + [finger([-16.0, cy, mtop])], (28, -125),
      labels=[([-16.0, cy, mtop], "finger here: the motor flat\nand straight in the U"),
              ([M["motor-u"].bounds[0][0] + 1, centre("motor-u")[1], centre("motor-u")[2]], "motor holder (U), no clamp")])
save(fig, "a5b.png")

# A6: the bought parts on the bench
cells = []
for k in range(3):                                                              # LR44: Ø11.6 x 5.4, drawn a hair apart
    c = trimesh.creation.cylinder(radius=5.8, height=5.3, sections=48)
    c.apply_translation([0, 0, 2.7 + 5.4 * k])
    cells.append({"mesh": c, "color": "#c9ccd2"})
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1, 1.6]})
ax = axes[0]
proj = F.draw(ax, cells, view=(12, -90))
lo, hi = proj([0, 0, 0])[0][1], proj([0, 0, 16.2])[0][1]
ax.annotate("", xy=(9, hi), xytext=(9, lo), arrowprops=dict(arrowstyle="<|-|>", color="#d62728", lw=2))
ax.text(10, (lo + hi) / 2, "3 cells", color="#d62728", fontsize=F.FONT, va="center")
ax.set_xlim(-9, 19)
ax.set_title("caliper over a column of 3 LR44\n(3 × 5.4 = 16.2 mm in the data sheet)", fontsize=F.FONT + 1)
F.draw(axes[1], [{"mesh": mesh("cell-springs"), "color": "#c9ccd2"}], view=(28, 62))
axes[1].set_title("springs on their strip: height free and fully crushed,\nand the strip's own thickness",
                  fontsize=F.FONT + 1)
save(fig, "a6.png")


def table(name, rows, widths, height):
    fig, ax = plt.subplots(figsize=(14, height))
    ax.set_axis_off()
    t = ax.table(cellText=rows[1:], colLabels=rows[0], colWidths=widths, cellLoc="left", loc="center",
                 bbox=[0, 0, 1, 1])
    t.auto_set_font_size(False)
    t.set_fontsize(F.FONT)
    for (r, _), c in t.get_celld().items():
        c.set_linewidth(0.6)
        if r == 0:
            c.set_facecolor("#e8e8e8")
            c.set_text_props(weight="bold")
    save(fig, name)


table("results.png", [["Test", "Read or seen", "Stops in 5 pulses"],
                      ["A1 volts turning / jammed", "", ""], ["A2 clamp loose, finger", "", ""],
                      ["A3 corner posts out", "", ""], ["A4 middle posts out", "", ""],
                      ["A5 by hand, posts in", "", "hard spots per crank turn:"],
                      ["A5 by hand, posts out", "", "hard spots per crank turn:"],
                      ["A5b motor in the U, no clamp, finger", "", ""],
                      ["A6 each LR44, volts", "", "-"], ["A6 column of 3 LR44, mm", "", "-"],
                      ["A6 spring free / crushed, mm", "", "-"], ["A6 spring + solder on strip, mm", "", "-"],
                      ["A6 strip thickness, mm", "", "-"], ["A6 beep + strip to springs", "", "-"]],
      [0.34, 0.40, 0.26], 6.0)
table("decide.png", [["If you see", "Suspect it points to", "Next"],
                     ["A1: sinks to about 2 V or less", "supply: cells, leads,\ncontacts", "fix them; then the new\nholder goes ahead"],
                     ["A2 or A5b: clearly better", "motor clamp", "clamp corrected"],
                     ["A3 or A4: much better; A5: one hard spot\nper turn, gone without posts",
                      "leg posts / leg slots", "posts and slots redesigned\nbefore printing"],
                     ["A5: many evenly spaced spots,\nwith and without posts", "gear teeth",
                      "sand, or print the chamfered train\nalready on the yellow plate"],
                     ["Nothing makes it better", "not found", "nothing printed;\ncontact model refined"]],
      [0.36, 0.28, 0.36], 3.8)

