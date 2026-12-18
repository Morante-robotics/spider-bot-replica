"""Pictures of the c14 kit (kits/05-c14-joint), English and Spanish: the four pieces, the corners of test 2, the three
side sketches of tests 1, 3 and 4 and the socket bar of test 5. Run from the repo root:
    uv run python kits/05-c14-joint/make_figures.py
Writes pieces.png, corners.png, tilt.png, stops.png, off.png, bar.png here (English) and into the folder given as
argv[1] with Spanish names, if given."""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.patches import Polygon, FancyArrowPatch, Rectangle
from matplotlib.transforms import Affine2D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
import figures as F  # noqa: E402

STL = os.path.join(HERE, "..", "..", "cad", "coupons", "out", "c14-joint.stl")
RED, BLUE, YEL, GRN = F.PRINT_HEX["red"], F.PRINT_HEX["blue"], F.PRINT_HEX["yellow"], F.PRINT_HEX["green"]
T = {
    "en": {"pieces": "Coupon c14: the four pieces as printed", "body": "body ring", "base": "base ring",
           "bar": "socket bar", "pin": "test pin Ø4", "corners": "Test 2: press each corner, one at a time",
           "tilt": "Test 1: on tilted, back first", "s1": "1 · hook the back\nunder the rib", "s2": "2 · lower the front",
           "s3": "3 · two clicks", "rib": "rib (base)", "foot": "tab foot (body)", "hooks": "front hooks",
           "stops": "Test 3: three stops while going on", "k1": "stop 1\nback hook", "k2": "stop 2\nfront click", "k3": "stop 3\nfront click",
           "off": "Test 4: off by hand", "o1": "1 · lift the front", "o2": "2 · slide it back and off",
           "bar_t": "Test 5: socket bar (loose Ø4 pin)", "r25": "row 25: 0.25 mm a side", "r20": "row 20: 0.20 mm a side",
           "round": "round", "slot": "slot", "front": "front", "back": "back", "click": "click"},
    "es": {"pieces": "Cupón c14: las cuatro piezas como se imprimen", "body": "anillo del cuerpo", "base": "anillo de la base",
           "bar": "barra de casquillos", "pin": "pasador de prueba Ø4", "corners": "Prueba 2: pulsa cada esquina, una por una",
           "tilt": "Prueba 1: se pone inclinado, primero la parte de atrás", "s1": "1 · engancha atrás\nbajo la costilla",
           "s2": "2 · baja la parte de delante", "s3": "3 · dos clics", "rib": "costilla (base)", "foot": "pie de la lengüeta (cuerpo)",
           "hooks": "ganchos delanteros", "stops": "Prueba 3: tres topes al ponerlo", "k1": "tope 1\ngancho de atrás",
           "k2": "tope 2\nclic delantero", "k3": "tope 3\nclic delantero", "off": "Prueba 4: se quita con la mano",
           "o1": "1 · levanta la parte de delante", "o2": "2 · desliza hacia atrás y sácalo",
           "bar_t": "Prueba 5: barra de casquillos (pasador Ø4 suelto)", "r25": "fila 25: 0,25 mm por lado",
           "r20": "fila 20: 0,20 mm por lado", "round": "redondo", "slot": "alargado", "front": "delante", "back": "detrás",
           "click": "clic"},
}


def parts():
    p = sorted(trimesh.load(STL).split(only_watertight=False), key=lambda m: m.bounds[0][0])
    return p   # body ring, base ring, socket bar, pin


def pieces(lang, out):
    t, (body, base, bar, pin) = T[lang], parts()
    fig, ax = plt.subplots(figsize=(11, 5.2))
    proj = F.draw(ax, [{"mesh": body, "color": RED}, {"mesh": base, "color": BLUE}, {"mesh": bar, "color": YEL},
                       {"mesh": pin, "color": GRN}], view=(90, -90))
    ax.set_title(t["pieces"], fontsize=F.FONT + 2)
    pts = [(proj(body.bounds.mean(axis=0))[0], t["body"]), (proj(base.bounds.mean(axis=0))[0], t["base"]),
           (proj(bar.bounds.mean(axis=0))[0], t["bar"]), (proj(pin.bounds.mean(axis=0))[0], t["pin"])]
    F.side_labels(ax, pts)
    fig.savefig(out, dpi=110, bbox_inches="tight")
    plt.close(fig)


def corners(lang, out):
    t, (body, *_r) = T[lang], parts()
    fig, ax = plt.subplots(figsize=(7, 6))
    proj = F.draw(ax, [{"mesh": body, "color": RED}], view=(90, -90))
    v = body.vertices
    lo, hi = v.min(axis=0), v.max(axis=0)
    for k, (cx, cy) in enumerate([(lo[0], hi[1]), (hi[0], hi[1]), (hi[0], lo[1]), (lo[0], lo[1])]):
        i = np.argmin((v[:, 0] - cx) ** 2 + (v[:, 1] - cy) ** 2)
        xy = proj(v[i])[0]
        ax.add_patch(plt.Circle(xy, 6, fc="white", ec="#1a1a1a", lw=1.5, zorder=20))
        ax.text(xy[0], xy[1], str(k + 1), ha="center", va="center", fontsize=F.FONT + 2, weight="bold", zorder=21)
    ax.set_title(t["corners"], fontsize=F.FONT + 2)
    fig.savefig(out, dpi=110, bbox_inches="tight")
    plt.close(fig)


def bar(lang, out):
    t, (_b, _a, br, pin) = T[lang], parts()
    fig, ax = plt.subplots(figsize=(7, 4.6))
    proj = F.draw(ax, [{"mesh": br, "color": YEL}], view=(90, -90))
    # hole rows: find them from the part itself: the vertices of the vertical inner walls
    ax.set_title(t["bar_t"], fontsize=F.FONT + 2)
    fig.savefig(out, dpi=110, bbox_inches="tight")
    plt.close(fig)
    return br


def sketch(ax, body_tilt, body_dy, shift_x=0.0, front_hook=True):
    """side view, front on the left, back on the right: the base (blue) with its rib at the back and its hooks at the front,
    the body (red) as a bar with its tab foot at the back; body_tilt in degrees (front up)."""
    ax.add_patch(Polygon([(0, 0), (100, 0), (100, 8), (92, 8), (92, 14), (84, 14), (84, 8), (10, 8), (10, 14), (4, 14),
                          (4, 8), (0, 8)], fc=BLUE, ec="#1a1a1a", lw=1))
    ax.add_patch(Polygon([(86, 14), (100, 14), (100, 18), (90, 18)], fc=BLUE, ec="#1a1a1a", lw=0.6, alpha=0))   # (rib drawn above)
    ax.add_patch(Polygon([(84, 14), (96, 14), (96, 17), (94, 17), (92, 15.5), (84, 15.5)], fc="#2a5db0", ec="#1a1a1a", lw=1))
    body = Polygon([(-2, 0), (96, 0), (96, 6), (80, 6), (80, -6), (70, -6), (70, 6), (8, 6), (8, -4), (2, -4), (2, 6),
                    (-2, 6)], fc=RED, ec="#1a1a1a", lw=1)
    tr = Affine2D().translate(shift_x, 8.5 + body_dy).rotate_deg_around(98, 8.5 + body_dy, body_tilt) + ax.transData
    body.set_transform(tr)
    ax.add_patch(body)


def finish(ax, w=(-10, 112), h=(-22, 42)):
    ax.set_xlim(*w)
    ax.set_ylim(*h)
    ax.set_aspect("equal")
    ax.set_axis_off()


def tilt(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
    for ax, (tilt_deg, dy, titl) in zip(axs, [(9, 7, t["s1"]), (4, 3, t["s2"]), (0, 0, t["s3"])]):
        sketch(ax, tilt_deg, dy, shift_x=0)
        finish(ax)
        ax.set_title(titl, fontsize=F.FONT)
    axs[0].annotate(t["rib"], (90, 15), (60, 36), fontsize=F.FONT - 1, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"))
    axs[0].annotate(t["foot"], (74, 5.5), (30, -12), fontsize=F.FONT - 1, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"))
    axs[1].add_patch(FancyArrowPatch((10, 36), (10, 22), arrowstyle="-|>", mutation_scale=18, color="#1a1a1a"))
    axs[2].text(6, 34, t["click"] + "!", fontsize=F.FONT + 2, weight="bold", color="#1e7e34", ha="center")
    axs[2].text(14, 26, t["hooks"], fontsize=F.FONT - 1, ha="left")
    for ax in axs:
        ax.text(0, -21, t["front"], fontsize=F.FONT - 2, color="#555")
        ax.text(98, -21, t["back"], fontsize=F.FONT - 2, color="#555", ha="right")
    fig.suptitle(t["tilt"], fontsize=F.FONT + 2)
    fig.savefig(out, dpi=110, bbox_inches="tight")
    plt.close(fig)


def stops(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.6))
    for ax, (tilt_deg, dy, k) in zip(axs, [(9, 7, "k1"), (3, 2.5, "k2"), (0, 0, "k3")]):
        sketch(ax, tilt_deg, dy)
        finish(ax)
        ax.set_title(t[k], fontsize=F.FONT)
    axs[0].text(88, 28, "●", color="#1e7e34", fontsize=20, ha="center")
    axs[1].text(6, 24, "●", color="#1e7e34", fontsize=20, ha="center")
    axs[2].text(6, 24, "●", color="#1e7e34", fontsize=20, ha="center")
    fig.suptitle(t["stops"], fontsize=F.FONT + 2)
    fig.savefig(out, dpi=110, bbox_inches="tight")
    plt.close(fig)


def off(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.8))
    sketch(axs[0], 9, 7)
    sketch(axs[1], 9, 12, shift_x=-0.0)
    for ax in axs:
        finish(ax, h=(-22, 48))
    axs[0].add_patch(FancyArrowPatch((6, 24), (6, 34), arrowstyle="-|>", mutation_scale=18, color="#1a1a1a"))
    axs[1].add_patch(FancyArrowPatch((60, 38), (96, 38), arrowstyle="-|>", mutation_scale=18, color="#1a1a1a"))
    axs[0].set_title(t["o1"], fontsize=F.FONT)
    axs[1].set_title(t["o2"], fontsize=F.FONT)
    for ax in axs:
        ax.text(0, -21, t["front"], fontsize=F.FONT - 2, color="#555")
        ax.text(98, -21, t["back"], fontsize=F.FONT - 2, color="#555", ha="right")
    fig.suptitle(t["off"], fontsize=F.FONT + 2)
    fig.savefig(out, dpi=110, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    es_dir = sys.argv[1] if len(sys.argv) > 1 else None
    for lang, d, sfx in [("en", HERE, ""), ("es", es_dir, "")] if es_dir else [("en", HERE, "")]:
        for fn in (pieces, corners, tilt, stops, off, bar):
            fn(lang, os.path.join(d, fn.__name__ + ".png"))
    print("done")
