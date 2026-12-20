"""Pictures of the c15 + g5 kit (kits/06-c15-g5), English and Spanish: the pieces, one sketch per test and the
measuring drawing. Sketches are not to scale. Run from the repo root:
    uv run python kits/06-c15-g5/make_figures.py [spanish output folder]
Writes the PNGs here (English) and, if a folder is given, there with the Spanish text (same file names)."""
import os
import shutil
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.patches import Polygon, Rectangle, FancyArrowPatch, Circle, Ellipse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import figures as F  # noqa: E402

RED, BLUE, YEL, GRN = F.PRINT_HEX["red"], F.PRINT_HEX["blue"], F.PRINT_HEX["yellow"], F.PRINT_HEX["green"]
PUR, GREY, INK, OKC = "#8e44ad", "#9a9a9a", "#1a1a1a", "#1e7e34"
FS = F.FONT

T = {
 "en": {
  "pieces": "Plate c15 + g5: each piece as it comes off the printer (resting as on the bed)",
  "p_body": "c15 body piece\n(arch with 2 round pins\nand 2 fingers with a hook)",
  "p_base": "c15 base piece\n(the tallest, stands on end;\nthin brim around it)",
  "p_cupr": "g5 right cup\n(leg 1 socket)", "p_cupl": "g5 left cup\n(leg 5 socket,\nwith a flat side)",
  "p_post1": "g5 post\n(cylinder with a head,\nlies on its side)", "p_post2": "g5 post\n(the other one, same)",
  "p_stub": "g5 leg stub\n(block with a slot)", "p_tag": "g5 tag\n(plate with the number 5)",
  "body": "c15 body piece\n(front of the body)", "base": "c15 base piece\n(front of the base)",
  "cupr": "right cup\n(leg 1 socket)", "cupl": "left cup\n(leg 5 socket)", "post": "post", "stub": "leg stub",
  "tag": "number tag",
  "front": "front", "back": "back", "up": "up",
  "wall": "base wall", "rib": "rib", "finger": "finger + hook", "foot": "foot", "boss": "boss", "screw": "M3×6 screw",
  "shell": "body shell", "hexkey": "2 mm hex key",
  "c1": "Test 1: put on the body piece, listen for the clicks", "c1a": "1 · rest the fingers on the ribs", "c1b": "2 · press down",
  "c1c": "3 · click, one per finger", "click": "click!",
  "c2": "Test 2: screwed, try the feeler under the 4 front seats", "feeler": "0.1 feeler", "shoulder": "pin shoulder",
  "foot2": "foot", "left": "left", "right": "right", "c2n": "no clack when you press each of the 4 points",
  "c3": "Test 3: both screws in and out, 5 times", "c3a": "from below: screw in", "c3b": "and out again", "x5": "× 5, each screw",
  "crack": "look here for cracks:\nlayer lines of the pilot",
  "c4": "Test 4: screwed, 2 kg up at the front rim", "kg2": "2 kg", "c4n": "0.2 feeler at the seam: does it enter?",
  "c5": "Test 5: off by hand (unscrewed)", "c5a": "unscrewed: two fingers lift the front", "c5b": "screwed: it does not come off",
  "c6": "Test 6: feeler between rib and wall", "c6n": "slide the 0.2 feeler along the rib, 8.1 mm", "ribs": "rib",
  "c7": "Test 7: push 10 N at the rim, four directions", "c7n": "after each push: feeler 0.1 at the seam",
  "g1": "Test 1 and 8: post into the cup, feeler under the cone", "cup": "cup", "cone": "cone seat", "cap": "cap",
  "feeler2": "0.2 feeler", "g1n": "0.2 feeler under the cone: it must not enter",
  "g2": "Test 2: post screw in and out, 5 times", "g2a": "post loose, thumb on the cap", "g2n": "M3×10 screw from below",
  "g3": "Test 3 and 6: the leg stub cannot spin about the post", "g3a": "seen from above (post axis = the dot)",
  "g3b": "feeler at the stub's end", "g3c": "turn it by hand: it stops within ±10°", "g3d": "roll ≤ 0.084 × distance",
  "g4": "Test 4: the stub slides along the post", "g5": "Test 5: gap under the cap", "g5n": "0.6 to 1.0 mm",
  "g7": "Test 7: 2 kg on the cap, 1 minute", "g7n": "stub in place, weight on the cap",
  "m": "Measure: A to L, caliper, in mm", "motor": "N20 motor", "spring": "conical spring", "head": "ISO 7380 M3 head",
  "motor_w": "A  body width", "motor_h": "B  body height", "motor_l": "C  body length (no shaft)", "motor_d": "D  shaft Ø",
  "motor_f": "E  across the D flat", "motor_s": "F  shaft length", "sp_b": "G  base Ø", "sp_t": "H  tip Ø",
  "sp_f": "I  free height", "sp_c": "J  pressed flat (compressed)", "hd_d": "K  head Ø", "hd_h": "L  head height",
 },
 "es": {
  "pieces": "Placa c15 + g5: cada pieza como sale de la impresora (apoyada como en la cama)",
  "p_body": "c15 pieza del cuerpo\n(arco con 2 pasadores redondos\ny 2 dedos con gancho)",
  "p_base": "c15 pieza de la base\n(la más alta, de pie;\nborde fino alrededor)",
  "p_cupr": "g5 copa derecha\n(casquillo de la pata 1)", "p_cupl": "g5 copa izquierda\n(casquillo de la pata 5,\ncon un lado plano)",
  "p_post1": "g5 poste\n(cilindro con cabeza,\nsale tumbado)", "p_post2": "g5 poste\n(el otro, igual)",
  "p_stub": "g5 trozo de pata\n(bloque con una ranura)", "p_tag": "g5 etiqueta\n(placa con el número 5)",
  "body": "c15 pieza del cuerpo\n(frente del cuerpo)", "base": "c15 pieza de la base\n(frente de la base)",
  "cupr": "copa derecha\n(casquillo pata 1)", "cupl": "copa izquierda\n(casquillo pata 5)", "post": "poste", "stub": "trozo de pata",
  "tag": "etiqueta con el número",
  "front": "delante", "back": "detrás", "up": "arriba",
  "wall": "pared de la base", "rib": "costilla", "finger": "dedo + gancho", "foot": "pie", "boss": "taco", "screw": "tornillo M3×6",
  "shell": "carcasa del cuerpo", "hexkey": "llave Allen 2 mm",
  "c1": "Prueba 1: pon la pieza del cuerpo y escucha los clics", "c1a": "1 · apoya los dedos sobre las costillas", "c1b": "2 · presiona hacia abajo",
  "c1c": "3 · clic, uno por dedo", "click": "¡clic!",
  "c2": "Prueba 2: atornillado, prueba la galga bajo los 4 apoyos de delante", "feeler": "galga 0,1", "shoulder": "hombro del pasador",
  "foot2": "pie", "left": "izquierda", "right": "derecha", "c2n": "ningún golpeteo al pulsar cada uno de los 4 puntos",
  "c3": "Prueba 3: los dos tornillos dentro y fuera, 5 veces", "c3a": "desde abajo: atornilla", "c3b": "y desatornilla", "x5": "× 5, cada tornillo",
  "crack": "mira aquí si hay grietas:\ncapas del agujero guía",
  "c4": "Prueba 4: atornillado, 2 kg hacia arriba en el borde de delante", "kg2": "2 kg", "c4n": "galga de 0,2 en la junta: ¿entra?",
  "c5": "Prueba 5: se quita con la mano (sin tornillos)", "c5a": "sin tornillos: dos dedos levantan el frente", "c5b": "atornillado: no se sale",
  "c6": "Prueba 6: galga entre la costilla y la pared", "c6n": "desliza la galga de 0,2 a lo largo de la costilla, 8,1 mm", "ribs": "costilla",
  "c7": "Prueba 7: empuja 10 N en el borde, cuatro direcciones", "c7n": "tras cada empujón: galga 0,1 en la junta",
  "g1": "Pruebas 1 y 8: poste en la copa, galga bajo el cono", "cup": "copa", "cone": "asiento cónico", "cap": "cabeza",
  "feeler2": "galga 0,2", "g1n": "galga de 0,2 bajo el cono: no debe entrar",
  "g2": "Prueba 2: tornillo del poste dentro y fuera, 5 veces", "g2a": "poste suelto, el pulgar sobre la cabeza", "g2n": "tornillo M3×10 desde abajo",
  "g3": "Pruebas 3 y 6: el trozo de pata no puede girar sobre el poste", "g3a": "visto desde arriba (eje del poste = el punto)",
  "g3b": "galga en el extremo del trozo", "g3c": "gíralo con la mano: se para dentro de ±10°", "g3d": "juego ≤ 0,084 × distancia",
  "g4": "Prueba 4: el trozo de pata se desliza por el poste", "g5": "Prueba 5: hueco bajo la cabeza", "g5n": "de 0,6 a 1,0 mm",
  "g7": "Prueba 7: 2 kg sobre la cabeza, 1 minuto", "g7n": "trozo de pata puesto, peso sobre la cabeza",
  "m": "Medir: A a L, calibre, en mm", "motor": "motor N20", "spring": "muelle cónico", "head": "cabeza ISO 7380 M3",
  "motor_w": "A  ancho del cuerpo", "motor_h": "B  alto del cuerpo", "motor_l": "C  largo del cuerpo (sin eje)", "motor_d": "D  Ø del eje",
  "motor_f": "E  entre caras del plano en D", "motor_s": "F  largo del eje", "sp_b": "G  Ø de la base", "sp_t": "H  Ø de la punta",
  "sp_f": "I  altura libre", "sp_c": "J  aplastado (comprimido)", "hd_d": "K  Ø de la cabeza", "hd_h": "L  altura de la cabeza",
 },
}


def save(fig, out):
    fig.savefig(out, dpi=110, bbox_inches="tight")
    plt.close(fig)


def parts():
    c15 = sorted(trimesh.load(os.path.join(ROOT, "cad/coupons/out/c15-front.stl")).split(only_watertight=False),
                 key=lambda m: m.bounds[0][0])
    g5 = sorted(trimesh.load(os.path.join(ROOT, "cad/coupons/out/g5-guide.stl")).split(only_watertight=False),
                key=lambda m: m.bounds[0][0])
    return c15, g5


def pieces(lang, out):
    """The 8 pieces as they sit on the bed, read from the plate's 3mf."""
    t = T[lang]
    sc = trimesh.load(os.path.join(ROOT, "print/coupons/coupons-c15-g5.3mf"), force="scene")
    g = {m.metadata.get("name"): m for m in sc.dump()}
    order = [("3", RED, "p_body"), ("1", BLUE, "p_base"), ("7", GRN, "p_cupr"), ("9", GRN, "p_cupl"),
             ("11", YEL, "p_post1"), ("13", YEL, "p_post2"), ("5", PUR, "p_stub"), ("15", GREY, "p_tag")]
    fig, axs = plt.subplots(2, 4, figsize=(16, 9.2))
    for ax, (k, col, key) in zip(axs.flat, order):
        m = g[k].copy()
        m.apply_translation(-m.bounds[0])
        e = m.bounds[1] - m.bounds[0]
        F.draw(ax, [{"mesh": m, "color": col}], view=(28, -55), smooth=True)
        ax.set_title(t[key] + f"\n{e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm", fontsize=11)
    fig.suptitle(t["pieces"], fontsize=14)
    plt.tight_layout(rect=(0, 0, 1, 0.95))
    save(fig, out)


# ------------------------------------------------------------- sketch helpers (not to scale)
def poly(ax, pts, fc, lw=1.0, **k):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=INK, lw=lw, **k))


def rect(ax, x0, y0, x1, y1, fc, **k):
    poly(ax, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fc, **k)


def arrow(ax, a, b, col=INK, lw=1.8, ms=18, **k):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw, **k))


def note(ax, xy, txt, to=None, fs=None, fc="white", **k):
    if to is None:
        ax.text(xy[0], xy[1], txt, fontsize=fs or FS - 1, ha="center", va="center", bbox=dict(boxstyle="round", fc=fc), **k)
    else:
        ax.annotate(txt, xy, to, fontsize=fs or FS - 1, ha="center", va="center", bbox=dict(boxstyle="round", fc=fc),
                    arrowprops=dict(arrowstyle="-", color=INK), **k)


def blade(ax, x0, y0, x1, y1, t):
    """a feeler gauge: a thin steel strip with its label"""
    ax.add_patch(Polygon([(x0, y0 - 0.5), (x1, y1 - 0.5), (x1, y1 + 0.5), (x0, y0 + 0.5)], fc="#b8c4d0", ec=INK, lw=0.8))
    ax.text(x0, y0 + 3, t, fontsize=FS - 2, ha="center", va="bottom")


def joint_section(ax, t, lift=0.0, labels=True, screw=True, screw_dx=0.0):
    """side section of the front joint, front on the left: base wall with its rib and boss (blue), body shell with its
    finger, hook and foot (red), the screw from below (grey). lift raises the body piece."""
    poly(ax, [(0, 0), (4, 0), (4, 34), (0, 34)], BLUE)                           # base wall
    poly(ax, [(4, 26), (7.5, 30), (4, 30)], BLUE)                                # rib, 45 deg catch under it
    rect(ax, 4, 3, 17, 8, BLUE)                                                  # boss
    if screw:
        rect(ax, 9.6, 3, 12.4, 8, "#ffffff")                                     # counterbore + hole
    dy = lift
    rect(ax, -2, 38 + dy, 30, 42 + dy, RED)                                      # body shell
    rect(ax, 8, 12 + dy, 10.5, 38 + dy, RED)                                     # finger
    poly(ax, [(8, 22 + dy), (5.2, 22 + dy), (8, 27.6 + dy)], RED)                # hook, 45 deg
    rect(ax, 8, 9 + dy, 15, 13 + dy, RED)                                        # foot
    if screw:
        rect(ax, 10.1, -3, 11.9, 12 + dy, "#c8c8c8")                              # screw shank
        rect(ax, 8.4, -4.6, 13.6, -3, "#c8c8c8")                                  # head, below the boss floor
    ax.set_xlim(-8, 36)
    ax.set_ylim(-20, 62)
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.text(-6, -10, t["front"], fontsize=FS - 2, color="#555")
    ax.text(35, -10, t["back"], fontsize=FS - 2, color="#555", ha="right")
    if labels:
        note(ax, (2, 20), t["wall"], to=None)
        ax.texts[-1].set_position((-1, 14)); ax.texts[-1].set_ha("right")
        ax.annotate(t["rib"], (6, 29), (-5, 33), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
        ax.annotate(t["finger"], (9, 25), (22, 24), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
        ax.annotate(t["foot"], (14, 11), (24, 14), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")


def c1(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.2))
    for ax, (lift, k) in zip(axs, [(9, "c1a"), (4, "c1b"), (0, "c1c")]):
        joint_section(ax, t, lift=lift, labels=(k == "c1a"), screw=False)
        ax.set_title(t[k], fontsize=FS)
    arrow(axs[1], (20, 58), (20, 46))
    axs[2].text(21, 21, t["click"], fontsize=FS + 3, weight="bold", color=OKC, ha="center")
    fig.suptitle(t["c1"], fontsize=FS + 2, y=1.03)
    save(fig, out)


def c2(lang, out):
    t = T[lang]
    fig, ax = plt.subplots(figsize=(10, 4))
    rect(ax, -28, 0, 28, 5, RED)
    rect(ax, -28, -6, 28, 0, BLUE)
    pts = [(-18, "1", t["shoulder"]), (-8.6, "2", t["foot2"]), (8.6, "3", t["foot2"]), (18, "4", t["shoulder"])]
    for x, n, lab in pts:
        ax.add_patch(Circle((x, 8.5), 2.1, fc="white", ec=INK, lw=1.5, zorder=5))
        ax.text(x, 8.5, n, ha="center", va="center", fontsize=FS, weight="bold", zorder=6)
        ax.text(x, 13.5, lab, ha="center", fontsize=FS - 2)
    blade(ax, -34, -2.5, -23, -2.5, t["feeler"])
    arrow(ax, (-35.5, -2.5), (-28.5, -2.5), ms=14)
    ax.text(-26, -11, t["left"], fontsize=FS - 2, color="#555", ha="center")
    ax.text(26, -11, t["right"], fontsize=FS - 2, color="#555", ha="center")
    ax.text(0, -12, t["c2n"], fontsize=FS - 1, ha="center", color=OKC)
    ax.set_xlim(-42, 34); ax.set_ylim(-16, 20); ax.set_aspect("equal"); ax.set_axis_off()
    ax.set_title(t["c2"], fontsize=FS + 2)
    save(fig, out)


def c3(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.6))
    for ax, k, up in zip(axs, ["c3a", "c3b"], [True, False]):
        joint_section(ax, t, labels=False, screw=True)
        ax.set_title(t[k], fontsize=FS)
        arrow(ax, (11, -14) if up else (11, -6), (11, -6.4) if up else (11, -14))
    note(axs[0], (11, -17), t["hexkey"], fs=FS - 2)
    note(axs[1], (24, 30), t["x5"], fs=FS)
    axs[0].annotate(t["crack"], (13.6, 11), (27, 24), fontsize=FS - 2, arrowprops=dict(arrowstyle="->", color="#b00020"),
                    bbox=dict(boxstyle="round", fc="#fff3f3", ec="#b00020"), ha="center")
    fig.suptitle(t["c3"], fontsize=FS + 2, y=1.03)
    save(fig, out)


def weight(ax, x, y, txt, h=9):
    rect(ax, x - 6, y, x + 6, y + h, "#555555")
    ax.text(x, y + h / 2, txt, ha="center", va="center", color="white", fontsize=FS - 1, weight="bold")


def c4(lang, out):
    t = T[lang]
    fig, ax = plt.subplots(figsize=(7.5, 6))
    joint_section(ax, t, labels=True)
    ax.plot([-1, -1], [42, 56], color=INK, lw=1.5)
    ax.set_ylim(-20, 80)
    weight(ax, -1, 56, t["kg2"])
    blade(ax, -9, 39.2, 0, 39.2, t["feeler2"])
    note(ax, (20, 72), t["c4n"], fs=FS - 1)
    ax.set_title(t["c4"], fontsize=FS + 2)
    save(fig, out)


def c5(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
    joint_section(axs[0], t, lift=0, labels=False, screw=False)
    joint_section(axs[1], t, lift=0, labels=False, screw=True)
    arrow(axs[0], (-4, 46), (-4, 56))
    axs[0].set_title(t["c5a"], fontsize=FS)
    axs[1].set_title(t["c5b"], fontsize=FS)
    axs[1].text(-4, 51, "✕", fontsize=26, color="#b00020", ha="center", weight="bold")
    axs[0].text(14, 56, "10 / 10", fontsize=FS, color=OKC, ha="center")
    fig.suptitle(t["c5"], fontsize=FS + 2, y=1.0)
    save(fig, out)


def c6(lang, out):
    t = T[lang]
    fig, ax = plt.subplots(figsize=(9, 3.8))
    rect(ax, -28, 0, 28, 10, BLUE)
    for x0 in (-17, 3):
        poly(ax, [(x0, 10), (x0 + 14, 10), (x0 + 14, 12.5), (x0, 12.5)], "#2a5db0")
    ax.text(0, 5, t["wall"], ha="center", va="center", color="white", fontsize=FS - 1)
    blade(ax, -34, 10.8, -12, 10.8, t["feeler"])
    arrow(ax, (-12, 14), (4, 14), ms=14)
    ax.text(-10, 17.5, t["c6n"], fontsize=FS - 1, ha="left")
    ax.annotate(t["ribs"], (-10, 11.5), (-22, -6), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
    ax.annotate(t["ribs"], (10, 11.5), (22, -6), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
    ax.text(0, -9, t["c2n"].split("pulsar")[0] if False else "", fontsize=FS)
    ax.set_xlim(-40, 34); ax.set_ylim(-12, 24); ax.set_aspect("equal"); ax.set_axis_off()
    ax.set_title(t["c6"], fontsize=FS + 2)
    save(fig, out)


def c7(lang, out):
    t = T[lang]
    fig, ax = plt.subplots(figsize=(7, 5.6))
    rect(ax, -16, -9, 16, 9, "#d8d8d8")
    rect(ax, -12, -6, 12, 6, RED)
    for (dx, dy, lab) in [(1, 0, "+x"), (-1, 0, "-x"), (0, 1, "+y"), (0, -1, "-y")]:
        arrow(ax, (-dx * 33 - 0 * dy, -dy * 25), (-dx * 19, -dy * 12), col="#b00020", lw=2.4, ms=22)
        ax.text(-dx * 36, -dy * 29, f"{lab}\n10 N", ha="center", va="center", fontsize=FS)
    blade(ax, 22, 0, 30, 0, t["feeler"])
    ax.text(0, 0, t["front"], ha="center", va="center", color="white", fontsize=FS)
    note(ax, (0, -37), t["c7n"], fs=FS - 1)
    ax.set_xlim(-45, 45); ax.set_ylim(-42, 36); ax.set_aspect("equal"); ax.set_axis_off()
    ax.set_title(t["c7"], fontsize=FS + 2)
    save(fig, out)


def cup_section(ax, t, post=True, post_dy=0.0, stub=True, cap_gap=1.2, labels=True, screw=False, screw_out=False):
    """side section of a leg guide: the cup (blue) with its D socket, cone seat and hole, the post (yellow) with its cap,
    the leg stub (purple) between the cone and the cap, the screw from below."""
    poly(ax, [(-9, 0), (9, 0), (9, 14), (3.2, 14), (3.2, 5.5), (1.6, 3.5), (1.6, 2), (-1.6, 2), (-1.6, 3.5),
              (-3.2, 5.5), (-3.2, 14), (-9, 14)], BLUE)                           # cup: socket, cone, hole (floor)
    if post:
        d = post_dy
        poly(ax, [(-2.9, 5.5 + d), (2.9, 5.5 + d), (2.9, 30 + d), (-2.9, 30 + d)], YEL)
        poly(ax, [(-2.9, 5.5 + d), (-1.6, 3.5 + d), (1.6, 3.5 + d), (2.9, 5.5 + d)], YEL)
        rect(ax, -6, 30 + d, 6, 32.5 + d, YEL)                                    # cap
        rect(ax, -0.7, 8 + d, 0.7, 28 + d, "#e7d27a")                              # pilot
    if stub:
        top = 30 - cap_gap
        poly(ax, [(-11, 17), (11, 17), (11, top), (-11, top)], PUR)
        rect(ax, -3, 17, 3, top, "#ffffff", alpha=0)
        ax.add_patch(Rectangle((-2.9, 17), 5.8, top - 17, fc=YEL, ec=INK, lw=1))   # the slot, post inside it
    if screw:
        y1 = -6 if screw_out else 20
        rect(ax, -1.3, y1, 1.3, 2.2, "#c8c8c8") if not screw_out else None
        rect(ax, -2.6, -3.6 - (9 if screw_out else 0), 2.6, -2.0 - (9 if screw_out else 0), "#c8c8c8")
    ax.set_xlim(-16, 17); ax.set_ylim(-14, 42); ax.set_aspect("equal"); ax.set_axis_off()
    if labels:
        ax.annotate(t["cup"], (-8, 12), (-13, 18), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
        ax.annotate(t["cone"], (-2.5, 4.4), (-13, 24 if False else -7), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
        ax.annotate(t["cap"], (5, 31), (13, 37), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
        if stub:
            ax.annotate(t["stub"], (10, 22), (14, 14), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")


def g1(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 2, figsize=(10, 5.2))
    cup_section(axs[0], t, post=True, post_dy=12, stub=False, labels=False)
    arrow(axs[0], (11, 40), (11, 31), lw=2)
    axs[0].set_title(t["g1"].split(":")[1].split(",")[0].strip().capitalize() if False else "1 · " + ("drop the post in" if lang == "en" else "deja caer el poste"), fontsize=FS)
    cup_section(axs[1], t, post=True, stub=False, labels=True)
    blade(axs[1], -15, 5.2, -4, 4.4, t["feeler2"])
    axs[1].set_title("2 · " + (t["g1n"]), fontsize=FS - 1)
    fig.suptitle(t["g1"], fontsize=FS + 2)
    save(fig, out)


def g2(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 2, figsize=(10, 5.2))
    cup_section(axs[0], t, labels=False, stub=False, screw=True)
    arrow(axs[0], (0, -12), (0, -5.5), lw=2)
    axs[0].text(0, -13.5, t["g2n"], fontsize=FS - 2, ha="center")
    axs[0].annotate(t["g2a"], (4, 31), (12, 38), fontsize=FS - 2, arrowprops=dict(arrowstyle="->"), bbox=dict(boxstyle="round", fc="white"), ha="center")
    axs[0].set_title("→ " + ("in" if lang == "en" else "dentro"), fontsize=FS)
    cup_section(axs[1], t, labels=False, stub=False, screw=True, screw_out=True)
    axs[1].set_title("← " + ("out" if lang == "en" else "fuera"), fontsize=FS)
    axs[1].text(12, 20, t["x5"], fontsize=FS, ha="center", bbox=dict(boxstyle="round", fc="white"))
    axs[0].annotate(t["crack"], (-2.2, 18), (-12, 26), fontsize=FS - 3, arrowprops=dict(arrowstyle="->", color="#b00020"),
                    bbox=dict(boxstyle="round", fc="#fff3f3", ec="#b00020"), ha="center")
    fig.suptitle(t["g2"], fontsize=FS + 2)
    save(fig, out)


def g3(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.8))
    for ax in axs:
        poly(ax, [(-16, -7), (16, -7), (16, 7), (-16, 7)], PUR)
        ax.add_patch(Rectangle((-3, -3), 6, 6, fc=YEL, ec=INK))
        ax.add_patch(Circle((0, 0), 0.6, fc=INK))
        ax.set_xlim(-30, 42); ax.set_ylim(-18, 18); ax.set_aspect("equal"); ax.set_axis_off()
    axs[0].set_title(t["g3b"], fontsize=FS)
    arrow(axs[0], (16, 12), (16, 8.5), lw=1.4, ms=14)
    ax = axs[0]
    blade(ax, 22, -7, 36, -7, "")
    ax.text(30, -11, t["feeler"], fontsize=FS - 2, ha="center")
    ax.annotate(t["g3d"], (16, 0), (30, 12), fontsize=FS - 2, arrowprops=dict(arrowstyle="-"), bbox=dict(boxstyle="round", fc="white"), ha="center")
    axs[1].set_title(t["g3c"], fontsize=FS)
    ax = axs[1]
    th = np.linspace(-0.4, 0.4, 20)
    ax.plot(22 * np.cos(th), 22 * np.sin(th) - 0, color=INK)
    arrow(ax, (20, -8), (20, 8), lw=2)
    ax.text(0, -15, "±10°", fontsize=FS + 2, ha="center", color=OKC, weight="bold")
    fig.suptitle(t["g3"] + "\n" + t["g3a"], fontsize=FS + 1)
    save(fig, out)


def g4(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 2, figsize=(9, 5.4))
    for ax, up in zip(axs, [True, False]):
        cup_section(ax, t, labels=(up), stub=False)
        ax.patches[-1]  # noqa
        poly(ax, [(-11, 17 + (6 if up else 0)), (11, 17 + (6 if up else 0)), (11, 26.6 + (-4.6 if up else 0) if False else 26.6),
                  (-11, 26.6)], PUR) if False else None
        y0 = 19 if up else 15.5
        poly(ax, [(-11, y0), (11, y0), (11, y0 + 9), (-11, y0 + 9)], PUR)
        ax.add_patch(Rectangle((-2.9, y0), 5.8, 9, fc=YEL, ec=INK, lw=1))
        arrow(ax, (14, 20) if up else (14, 30), (14, 28) if up else (14, 20), lw=2)
    axs[0].set_title("↑", fontsize=FS + 2)
    axs[1].set_title("↓", fontsize=FS + 2)
    fig.suptitle(t["g4"], fontsize=FS + 2)
    save(fig, out)


def g5(lang, out):
    t = T[lang]
    fig, ax = plt.subplots(figsize=(9, 8))
    cup_section(ax, t, labels=True, stub=True, cap_gap=2.2)
    blade(ax, -16, 28.8, -3, 28.8, t["feeler"])
    ax.annotate(t["g5n"], (-9, 29), (-12, 40), fontsize=FS, arrowprops=dict(arrowstyle="->"), bbox=dict(boxstyle="round", fc="white"), ha="center")
    ax.set_title(t["g5"], fontsize=FS + 2)
    save(fig, out)


def g7(lang, out):
    t = T[lang]
    fig, ax = plt.subplots(figsize=(9, 9))
    cup_section(ax, t, labels=True, stub=True, cap_gap=1.2)
    ax.set_ylim(-14, 58)
    weight(ax, 0, 38, t["kg2"])
    arrow(ax, (14, 50), (14, 36), lw=0.1, ms=0) if False else None
    ax.text(0, 52, t["g7n"], fontsize=FS - 2, ha="center")
    ax.set_title(t["g7"], fontsize=FS + 2)
    save(fig, out)


def measure(lang, out):
    t = T[lang]
    fig, axs = plt.subplots(1, 3, figsize=(16, 6.4), gridspec_kw={"width_ratios": [1.5, 1, 1]})
    # motor, side view: body rectangle, shaft with a D flat
    ax = axs[0]
    rect(ax, 0, 0, 26, 10, "#b9b9b9")
    rect(ax, 26, 3.5, 36, 6.5, "#8a8a8a")
    ax.plot([26, 36], [5.6, 5.6], color=INK, lw=0.6)
    for xy, txt, to in [((13, 10), "A / B", (13, 17)), ((13, 0), "C", (13, -7))]:
        pass
    ax.annotate("", (0, -3), (26, -3), arrowprops=dict(arrowstyle="<->"))
    ax.text(13, -6, "C", ha="center", fontsize=FS + 2, weight="bold")
    ax.annotate("", (-3, 0), (-3, 10), arrowprops=dict(arrowstyle="<->"))
    ax.text(-5, 5, "B", ha="right", va="center", fontsize=FS + 2, weight="bold")
    ax.annotate("", (26, -3), (36, -3), arrowprops=dict(arrowstyle="<->"))
    ax.text(31, -6, "F", ha="center", fontsize=FS + 2, weight="bold")
    ax.annotate("", (38, 3.5), (38, 6.5), arrowprops=dict(arrowstyle="<->"))
    ax.text(40, 5, "D, E", fontsize=FS + 1, weight="bold", va="center")
    ax.text(31, 8.6, "D" if False else "", fontsize=FS)
    rect(ax, 46, 0, 58, 10, "#b9b9b9")
    ax.add_patch(Circle((52, 5), 1.5, fc="#8a8a8a", ec=INK))
    ax.annotate("", (46, 13), (58, 13), arrowprops=dict(arrowstyle="<->"))
    ax.text(52, 15, "A", ha="center", fontsize=FS + 2, weight="bold")
    ax.text(52, -4, "end view" if lang == "en" else "vista de punta", ha="center", fontsize=FS - 2)
    ax.set_xlim(-20, 62); ax.set_ylim(-12, 20); ax.set_aspect("equal"); ax.set_axis_off()
    ax.set_title(t["motor"], fontsize=FS + 1)
    # spring: cone
    ax = axs[1]
    poly(ax, [(-7, 0), (7, 0), (2, 10), (-2, 10)], "#dddddd", lw=1.2)
    for yy in np.linspace(1, 9, 5):
        w = 7 - 5 * yy / 10 * 1.0
        ax.plot([-w, w], [yy, yy], color="#888", lw=1)
    ax.annotate("", (-7, -2), (7, -2), arrowprops=dict(arrowstyle="<->")); ax.text(0, -5, "G", ha="center", fontsize=FS + 2, weight="bold")
    ax.annotate("", (-2, 12), (2, 12), arrowprops=dict(arrowstyle="<->")); ax.text(0, 14, "H", ha="center", fontsize=FS + 2, weight="bold")
    ax.annotate("", (10, 0), (10, 10), arrowprops=dict(arrowstyle="<->")); ax.text(12, 5, "I", fontsize=FS + 2, weight="bold", va="center")
    ax.text(0, -9, "J = " + ("pressed flat" if lang == "en" else "aplastado"), ha="center", fontsize=FS - 1)
    ax.set_xlim(-12, 18); ax.set_ylim(-12, 18); ax.set_aspect("equal"); ax.set_axis_off()
    ax.set_title(t["spring"], fontsize=FS + 1)
    # screw head
    ax = axs[2]
    th = np.linspace(0, np.pi, 30)
    ax.fill(np.r_[-2.85 * np.cos(th)[::-1] * 0 + 2.85 * np.cos(th), -2.85], np.r_[1.65 * np.sin(th), 0], fc="#c8c8c8", ec=INK)
    rect(ax, -1.5, -8, 1.5, 0, "#c8c8c8")
    ax.annotate("", (-2.85, -1.2), (2.85, -1.2), arrowprops=dict(arrowstyle="<->")); ax.text(0, -3.2, "K", ha="center", fontsize=FS + 2, weight="bold")
    ax.annotate("", (4, 0), (4, 1.65), arrowprops=dict(arrowstyle="<->")); ax.text(5, 0.8, "L", fontsize=FS + 2, weight="bold", va="center")
    ax.set_xlim(-8, 9); ax.set_ylim(-10, 5); ax.set_aspect("equal"); ax.set_axis_off()
    ax.set_title(t["head"], fontsize=FS + 1)
    lines = [t["motor_w"], t["motor_h"], t["motor_l"], t["motor_d"], t["motor_f"], t["motor_s"]]
    axs[0].text(-20, -14, "\n".join(lines), fontsize=FS, va="top", family="monospace")
    axs[1].text(-12, -14, "\n".join([t["sp_b"], t["sp_t"], t["sp_f"], t["sp_c"]]), fontsize=FS, va="top", family="monospace")
    axs[2].text(-8, -12, "\n".join([t["hd_d"], t["hd_h"]]), fontsize=FS, va="top", family="monospace")
    fig.suptitle(t["m"], fontsize=FS + 2)
    save(fig, out)


FIGS = [pieces, c1, c2, c3, c4, c5, c6, c7, g1, g2, g3, g4, g5, g7, measure]

if __name__ == "__main__":
    es_dir = sys.argv[1] if len(sys.argv) > 1 else None
    todo = [("en", HERE)] + ([("es", es_dir)] if es_dir else [])
    for lang, d in todo:
        os.makedirs(d, exist_ok=True)
        for fn in FIGS:
            fn(lang, os.path.join(d, fn.__name__ + ".png"))
    print("done")
