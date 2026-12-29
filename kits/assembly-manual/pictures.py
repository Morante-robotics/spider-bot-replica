"""The manual's electronics pictures: the real objects (not symbols), one picture per joint, and where they sit.

    uv run python kits/assembly-manual/pictures.py          # elec-*.png beside this file

The circuit is cad/robot/power_verify.py's: connector wire 1 = holder +, wire 2 = holder - (and motor, LEDs'
short legs), wire 3 = the switched + (motor, resistors); the slide switch joins 1 and 3.
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Wedge  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

W1, W2, W3 = "#d62828", "#222222", "#e8a800"      # the colour a wire is DRAWN with tells its connector number
PLAIN = "#2f6fd0"                                 # a wire that reaches the connector only through a joint
INK = "#1a1a1a"
FADE = 0.16
FS = 15


def canvas(h, w=100):
    fig = plt.figure(figsize=(w / 10, h / 10))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_axis_off()
    return fig, ax


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), dpi=100, facecolor="white")
    plt.close(fig)


def text(ax, x, y, s, size=FS, ha="center", va="center", bold=False, color=INK, alpha=1.0, box=False):
    ax.text(x, y, s, fontsize=size, ha=ha, va=va, color=color, alpha=alpha, zorder=20,
            fontweight="bold" if bold else "normal", linespacing=1.25,
            bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=color, lw=1.2) if box else None)


def wire(ax, pts, color, alpha=1.0, bare=True):
    """An insulated wire along pts, its last bit stripped."""
    x, y = zip(*pts)
    ax.plot(x, y, color="white", lw=10, solid_capstyle="round", solid_joinstyle="round", zorder=3, alpha=alpha)
    ax.plot(x, y, color=color, lw=6, solid_capstyle="round", solid_joinstyle="round", zorder=4, alpha=alpha)


def num(ax, x, y, n, alpha=1.0):
    """The tape flag with the wire's number."""
    ax.add_patch(Circle((x, y), 2.3, fc="white", ec={1: W1, 2: W2, 3: W3}[n], lw=3, zorder=12, alpha=alpha))
    text(ax, x, y, str(n), bold=True, alpha=alpha)


def joint(ax, x, y, name=None, alpha=1.0, hot=False, dy=4.6):
    """A soldered joint under heat-shrink: a dark sleeve."""
    if hot:
        ax.add_patch(Circle((x, y), 4.6, fc="#c8f0d3", ec="#009e3d", lw=2.5, zorder=8))
    ax.add_patch(FancyBboxPatch((x - 2.2, y - 0.9), 4.4, 1.8, boxstyle="round,pad=0.5", fc="#4b4b4b", ec="black",
                                zorder=9, alpha=alpha))
    if name:
        text(ax, x, y + dy, name, size=FS - 1, bold=True, color="#007a30" if hot else INK, alpha=alpha)


def jst(ax, x, y, half, out=-1, alpha=1.0, numbers=True, wires=True):
    """A connector half: white housing at x, y; its three wires leave towards out (-1 left, +1 right).
    Returns the wires' ends {number: (x, y)}."""
    ax.add_patch(Rectangle((x - 4, y - 7), 8, 14, fc="#f6f2e6", ec=INK, lw=2, zorder=6, alpha=alpha))
    face = x - out * 4
    for i in range(3):
        yy = y + (1 - i) * 4.2
        if half == "A":       # sockets
            ax.add_patch(Rectangle((face - out * -0.2 - 1.6 * (out < 0), yy - 1.1), 1.6, 2.2, fc="#555555", zorder=7, alpha=alpha))
        else:                 # pins
            ax.add_patch(Rectangle((min(face, face - out * 2.4), yy - 0.5), 2.4, 1.0, fc="#c9a227", ec=INK, zorder=7, alpha=alpha))
    text(ax, x, y - 9.3, f"plug half {half}", size=FS - 1, bold=True, alpha=alpha)
    ends = {}
    for n, color, i in ((1, W1, 0), (2, W2, 1), (3, W3, 2)):
        yy = y + (1 - i) * 4.2
        end = (x + out * 11, yy)
        if wires:
            wire(ax, [(x + out * 4, yy), end], color, alpha)
        if numbers:
            num(ax, x + out * 8, yy, n, alpha)
        ends[n] = end
    return ends


def led(ax, x, y, lit=False, alpha=1.0, colour="#d62828", labels=False):
    """A 5 mm LED, legs down: the long leg (+) left, the short leg (-) right. Returns (long end, short end)."""
    if lit:
        ax.add_patch(Circle((x, y + 3.2), 6.5, fc="#ffd966", ec="none", alpha=0.55 * alpha, zorder=4))
    ax.add_patch(Wedge((x, y + 3.6), 3.2, 0, 180, fc=colour, ec=INK, zorder=6, alpha=alpha))
    ax.add_patch(Rectangle((x - 3.2, y + 0.8), 6.4, 2.8, fc=colour, ec=INK, zorder=6, alpha=alpha))
    ax.add_patch(Rectangle((x - 3.7, y), 7.4, 0.9, fc=colour, ec=INK, zorder=6, alpha=alpha))
    for dx, length in ((-1.5, 9.0), (1.5, 6.0)):
        ax.plot([x + dx, x + dx], [y, y - length], color="#8a8a8a", lw=3, zorder=5, alpha=alpha)
    if labels:
        text(ax, x - 3.0, y - 8.6, "long leg +", ha="right", size=FS - 1, alpha=alpha)
        text(ax, x + 3.0, y - 5.0, "short leg −", ha="left", size=FS - 1, alpha=alpha)
    return (x - 1.5, y - 9.0), (x + 1.5, y - 6.0)


def resistor(ax, x, y, vertical=True, alpha=1.0, bands=("#8b4513", "#000000", "#8b4513")):
    """A 1/4 W resistor centred on x, y (100 ohm: brown black brown; 220 ohm: red red brown)."""
    if vertical:
        ax.plot([x, x], [y - 5, y + 5], color="#8a8a8a", lw=3, zorder=5, alpha=alpha)
        ax.add_patch(FancyBboxPatch((x - 1.2, y - 2.6), 2.4, 5.2, boxstyle="round,pad=0.35", fc="#e6cfa0", ec=INK,
                                    zorder=6, alpha=alpha))
        for i, c in enumerate(bands):
            ax.add_patch(Rectangle((x - 1.5, y + 1.3 - 1.4 * i), 3.0, 0.7, fc=c, zorder=7, alpha=alpha))
    return (x, y - 5)


def switch(ax, x, y, alpha=1.0, on=None, scale=1.0):
    """The slide switch SS12D00, pins down. Returns the three pin ends (left, middle, right)."""
    s = scale
    ax.add_patch(Rectangle((x - 7 * s, y), 14 * s, 6 * s, fc="#c9ccd1", ec=INK, lw=1.5, zorder=6, alpha=alpha))
    ax.add_patch(Rectangle((x - 5.5 * s, y + 0.7 * s), 11 * s, 2.2 * s, fc="#222222", zorder=7, alpha=alpha))
    lx = x + (2.2 * s if on else -2.2 * s)
    ax.add_patch(Rectangle((lx - 1.8 * s, y + 6 * s), 3.6 * s, 4.5 * s, fc="#222222", ec=INK, zorder=7, alpha=alpha))
    pins = []
    for dx in (-4.5, 0, 4.5):
        ax.add_patch(Rectangle((x + (dx - 0.55) * s, y - 4 * s), 1.1 * s, 4 * s, fc="#c9a227", ec=INK, lw=0.8,
                               zorder=5, alpha=alpha))
        pins.append((x + dx * s, y - 4 * s))
    return pins


def motor(ax, x, y, alpha=1.0, spin=False):
    """The N20: gearbox left with its shaft, can right with its two tabs. Returns the tabs' ends (top, bottom)."""
    ax.add_patch(Rectangle((x - 12, y - 1.0), 5, 2.0, fc="#b8b8b8", ec=INK, zorder=5, alpha=alpha))
    ax.add_patch(Rectangle((x - 7, y - 5.5), 7, 11, fc="#d9b44a", ec=INK, lw=1.5, zorder=6, alpha=alpha))
    ax.add_patch(Rectangle((x, y - 5.5), 10, 11, fc="#cfd3d8", ec=INK, lw=1.5, zorder=6, alpha=alpha))
    ax.add_patch(Rectangle((x + 10, y - 4.5), 1.4, 9, fc="#eeeeee", ec=INK, zorder=6, alpha=alpha))
    tabs = []
    for dy in (3.0, -3.0):
        ax.add_patch(Rectangle((x + 11.4, y + dy - 0.7), 3, 1.4, fc="#c9a227", ec=INK, zorder=6, alpha=alpha))
        tabs.append((x + 14.4, y + dy))
    if spin:
        ax.annotate("", xy=(x - 10, y + 4), xytext=(x - 10, y - 4), zorder=10,
                    arrowprops=dict(arrowstyle="-|>", color="#009e3d", lw=3, mutation_scale=20,
                                    connectionstyle="arc3,rad=-0.8"))
    return tabs


def flat_strip(ax, x, y, w=26, alpha=1.0):
    ax.add_patch(Rectangle((x, y), w, 4, fc="#b9bec6", ec=INK, lw=1.5, zorder=6, alpha=alpha))


def spring_strip(ax, x, y, w=30, alpha=1.0):
    """The strip with the three springs standing on it (seen from above, springs pointing up)."""
    ax.add_patch(Rectangle((x, y), w, 3.4, fc="#b9bec6", ec=INK, lw=1.5, zorder=6, alpha=alpha))
    xs = [x + w * f for f in (0.15, 0.5, 0.85)]
    for xx in xs:
        for i, r in enumerate((3.2, 2.7, 2.2, 1.7)):
            ax.add_patch(matplotlib.patches.Ellipse((xx, y + 3.4 + 1.5 * i), 2 * r, 1.5, fc="none", ec="#6b6f75", lw=2.5,
                                                    zorder=7, alpha=alpha))
    return xs


def holder(ax, x, y, cells=False, alpha=1.0, wires=True, lid=False):
    """The cell holder from above, the robot's front at the bottom: flat strip (+) at the back (top), springs (-) at
    the front. Lower left corner x, y; 36 x 22. Returns the wires' ends (+, -)."""
    ax.add_patch(Rectangle((x, y), 36, 22, fc="#ffd633", ec=INK, lw=2, zorder=2, alpha=alpha))
    ax.add_patch(Rectangle((x + 2, y + 2), 32, 18, fc="#fff0ad", ec=INK, lw=1, zorder=2, alpha=alpha))
    ax.add_patch(Rectangle((x + 3, y + 17.4), 30, 1.8, fc="#b9bec6", ec=INK, zorder=6, alpha=alpha))
    ax.add_patch(Rectangle((x + 3, y + 2.6), 30, 1.6, fc="#b9bec6", ec=INK, zorder=6, alpha=alpha))
    for i in range(3):
        cx = x + 8 + 10 * i
        ax.plot([cx + d for d in (-2, 2, -2, 2, 0)], [y + 4.2 + 0.9 * j for j in range(5)], color="#6b6f75", lw=2, zorder=7, alpha=alpha)
        if cells:
            for j in range(2):
                ax.add_patch(Rectangle((cx - 4.4, y + 8.4 + 4.5 * j), 8.8, 4.3, fc="#d5d8dd", ec=INK, zorder=8, alpha=alpha))
                text(ax, cx, y + 11.6 + 4.5 * j, "+", size=FS - 3, alpha=alpha)
    text(ax, x + 4.5, y + 20.9, "+", size=FS + 4, bold=True, color=W1, alpha=alpha)
    text(ax, x + 4.5, y + 1.2, "−", size=FS + 4, bold=True, alpha=alpha)
    plus, minus = (x + 18, y + 30), (x + 27, y - 8)
    if wires:
        wire(ax, [(x + 18, y + 18.3), plus], PLAIN, alpha)
        wire(ax, [(x + 27, y + 3.4), minus], PLAIN, alpha)
    return plus, minus


def probes(ax, a, b, note, at):
    """The multimeter's two probes touching a and b."""
    for (px, py), c, dx in ((a, "#d62828", -5), (b, "#222222", 5)):
        ax.add_patch(Polygon([(px, py - 0.3), (px + dx - 1, py - 7), (px + dx + 1, py - 7)], fc="#dddddd", ec=INK, zorder=15))
        ax.plot([px + dx, px + 1.4 * dx], [py - 7, py - 12], color=c, lw=9, solid_capstyle="round", zorder=15)
    text(ax, *at, note, bold=True, color="#007a30", box=True)


def battery(ax, x, y, note="2 AAA = 3 V"):
    """Two AAA cells in a holder used only for tests: + and - wire ends. Returns (+, -)."""
    for i in range(2):
        yy = y + 5.4 * i
        ax.add_patch(Rectangle((x, yy), 17, 4.8, fc="#4a7bd0", ec=INK, zorder=6))
        ax.add_patch(Rectangle((x + (17 if i else -1.2), yy + 1.4), 1.2, 2, fc="#cfd3d8", ec=INK, zorder=6))
    text(ax, x + 8.5, y - 2.6, note, size=FS - 1)
    return (x + 19, y + 7.8), (x - 2, y + 2.4)


# ---------------------------------------------------------------- the pictures

def parts():
    fig, ax = canvas(132)
    text(ax, 50, 128, "Put these on the table", size=FS + 3, bold=True)
    jst(ax, 16, 111, "A", out=1)
    jst(ax, 84, 111, "B", out=-1)
    text(ax, 50, 111, "the two halves\nof one plug\n(JST, 3 wires each)")
    holder(ax, 8, 62)
    text(ax, 26, 51.5, "1 cell holder (printed, yellow)\nwith a wire on each strip")
    motor(ax, 72, 82)
    text(ax, 74, 71, "1 motor\n(2 small tabs at the back)")
    led(ax, 63, 52, labels=False)
    led(ax, 73, 52)
    resistor(ax, 84, 50)
    resistor(ax, 90, 50)
    text(ax, 68, 38, "2 LEDs\nred or yellow")
    text(ax, 88, 39, "2 resistors\n100 to 220 Ω")
    switch(ax, 20, 24, on=False)
    text(ax, 20, 12.5, "1 slide switch (SS12D00)\nfrom your workshop box", bold=True)
    for i, c in enumerate((PLAIN, PLAIN, PLAIN)):
        wire(ax, [(44, 30 - 3 * i), (50, 31 - 3 * i), (58, 28 - 3 * i), (62, 30 - 3 * i)], c)
    text(ax, 53, 12.5, "thin wire,\nheat-shrink\nor tape")
    ax.add_patch(Rectangle((73, 20), 20, 13, fc="#2e8b57", ec=INK, zorder=3))
    for i in range(8):
        for j in range(5):
            ax.add_patch(Circle((75 + 2.3 * i, 22 + 2.2 * j), 0.45, fc="white", zorder=4))
    ax.plot([72, 94], [18, 35], color=W1, lw=6, zorder=9)
    ax.plot([72, 94], [35, 18], color=W1, lw=6, zorder=9)
    text(ax, 83, 12.5, "no perfboard:\nit has no place\nin the robot")
    save(fig, "elec-00-parts.png")


def numbers():
    fig, ax = canvas(52)
    text(ax, 50, 48, "Plug the two halves together, then number the wires", size=FS + 2, bold=True)
    a = jst(ax, 40, 24, "A", out=-1, numbers=False)
    for n, c, i in ((1, W1, 0), (2, W2, 1), (3, W3, 2)):
        yy = 24 + (1 - i) * 4.2
        wire(ax, [(52, yy), (71, yy)], c)
        num(ax, 24, yy, n)
        num(ax, 66, yy, n)
        wire(ax, [(a[n][0], yy), (22, yy)], c)
    ax.add_patch(Rectangle((44, 17), 8, 14, fc="#ece5cf", ec=INK, lw=2, zorder=8))
    text(ax, 57, 14.7, "half B", size=FS - 1, bold=True)
    text(ax, 24, 36, "tape a number on each")
    text(ax, 66, 36, "same number on the\nwire in line with it")
    text(ax, 50, 5.5, "Your wire colours may differ, even between the two halves. Trust only the tape.", bold=True)
    save(fig, "elec-01-numbers.png")


def motor_wires():
    fig, ax = canvas(46)
    tabs = motor(ax, 30, 24)
    for (tx, ty), up, name in zip(tabs, (1, -1), ("motor wire M", "motor wire N")):
        wire(ax, [(tx - 1, ty), (56, ty), (62, ty + 7 * up), (80, ty + 7 * up)], PLAIN)
        joint(ax, tx, ty)
        text(ax, 80, ty + 11.5 * up, name, bold=True)
    probes(ax, (80, 34), (80, 14), "beep: good", (59, 4.5))
    text(ax, 24, 40, "one wire on each tab,\npointing straight back")
    save(fig, "elec-02-motor.png")


def plus_wire():
    fig, ax = canvas(36)
    flat_strip(ax, 14, 18)
    wire(ax, [(39, 20), (58, 20), (66, 26), (82, 26)], PLAIN)
    joint(ax, 40, 20)
    text(ax, 27, 27, "flat strip\n(becomes holder +)", bold=True)
    text(ax, 82, 31, "+ wire", bold=True)
    probes(ax, (18, 18), (82, 25.5), "beep: good", (50, 7))
    save(fig, "elec-03-plus.png")


def minus_wire():
    fig, ax = canvas(46)
    xs = spring_strip(ax, 14, 18, w=46)
    x = 0.5 * (xs[1] + xs[2]) + 3
    wire(ax, [(x, 19.5), (x, 13), (68, 13), (76, 24), (88, 24)], PLAIN)
    joint(ax, x, 18.6)
    text(ax, 88, 30, "− wire", bold=True)
    text(ax, 37, 39, "strip with 3 springs (becomes holder −)", bold=True)
    text(ax, 70, 6, "solder it BETWEEN the middle spring\nand the end spring, on the slot's side", size=FS - 1, bold=True)
    probes(ax, (xs[0], 26.5), (87, 24), "beep from\neach spring", (13, 5))
    save(fig, "elec-04-minus.png")


def switch_wires():
    fig, ax = canvas(56)
    pins = switch(ax, 34, 34, on=True, scale=1.4)
    for p, to, name in ((pins[0], (66, 16), "switch wire S (end pin)"), (pins[1], (66, 26), "switch wire T (middle pin)")):
        wire(ax, [p, (p[0], to[1]), to], PLAIN)
        joint(ax, p[0], p[1] - 0.6)
        text(ax, to[0] + 1.5, to[1], name, ha="left", bold=True, size=FS - 1)
    text(ax, 72, 45, "third pin:\nleave it empty")
    ax.annotate("", xy=(pins[2][0] + 0.6, pins[2][1] + 1), xytext=(63, 43), zorder=10, arrowprops=dict(arrowstyle="->", color=INK, lw=1.5))
    probes(ax, (66, 25.5), (66, 15.5), "lever one way: beep\nother way: silent", (32, 6))
    save(fig, "elec-05-switch.png")


def eyes():
    fig, ax = canvas(66)
    text(ax, 50, 62, "Make this twice (two eyes)", size=FS + 2, bold=True)
    long_end, short_end = led(ax, 28, 48)
    resistor(ax, long_end[0], long_end[1] - 6)
    joint(ax, long_end[0], long_end[1] - 0.3)
    text(ax, 22, 46, "long leg +", ha="right", size=FS - 1)
    text(ax, 34, 46, "short leg −", ha="left", size=FS - 1)
    text(ax, 22, 33, "resistor on the\nLONG leg", ha="right", bold=True)
    wire(ax, [(long_end[0], long_end[1] - 11), (long_end[0], 16), (56, 16)], PLAIN)
    joint(ax, long_end[0], long_end[1] - 11)
    wire(ax, [short_end, (39, 38), (39, 28), (56, 28)], PLAIN)
    joint(ax, short_end[0] + 0.5, short_end[1] - 0.2)
    text(ax, 48, 31, "short-leg wire", size=FS - 2)
    text(ax, 45, 19, "resistor wire", size=FS - 2)
    plus, minus = battery(ax, 74, 42)
    wire(ax, [(56, 16), (65, 16), (69, 36), (69, plus[1]), (73, plus[1])], W1)
    wire(ax, [(56, 28), (62, 28), (66, 40), (minus[0], minus[1])], W2)
    text(ax, 50, 6, "Resistor wire to +, short-leg wire to −: the LED lights.\nThe wrong way round it stays dark (no harm).", size=FS - 1, bold=True)
    save(fig, "elec-06-eyes.png")


def half_a(hot, name):
    """Half A with everything that hangs from it; joint `hot` (1, 2, 3) is the one this picture makes."""
    fig, ax = canvas(84)
    a = jst(ax, 14, 42, "A", out=1)
    al = lambda n: 1.0 if n == hot or hot == 0 else FADE  # noqa: E731
    plus, minus = holder(ax, 52, 52, wires=False, alpha=1.0 if hot in (1, 2) else 0.35)
    tabs = motor(ax, 62, 17, alpha=1.0 if hot in (2, 3) else 0.35)
    text(ax, 90, 46, "cell holder\n(seen from above)", size=FS - 2, alpha=1.0 if hot in (1, 2) else 0.35)
    text(ax, 68, 6.5, "motor", size=FS - 2, alpha=1.0 if hot in (2, 3) else 0.35)
    j1, j2, j3 = (40, 70), (40, 42), (40, 27)
    # wire 1: to the holder's + wire (the flat strip)
    wire(ax, [a[1], (30, a[1][1]), (31, j1[1]), j1], W1, al(1))
    wire(ax, [j1, (48, 80), (70, 80), (70, 70.3)], PLAIN, al(1))
    # wire 2: to the holder's - wire (springs) and motor wire M
    wire(ax, [a[2], j2], W2, al(2))
    wire(ax, [j2, (46, 48), (79, 48), (79, 55.4)], PLAIN, al(2))
    wire(ax, [j2, (50, 36), (88, 36), (88, 22), (tabs[0][0], tabs[0][1])], PLAIN, al(2))
    # wire 3: to motor wire N
    wire(ax, [a[3], (30, a[3][1]), (32, j3[1]), j3], W3, al(3))
    wire(ax, [j3, (44, 27), (48, 32), (84, 32), (90, 26), (90, 14), (tabs[1][0], tabs[1][1])], PLAIN, al(3))
    for n, j, label in ((1, j1, "joint A1"), (2, j2, "joint A2"), (3, j3, "joint A3")):
        joint(ax, *j, name=label, alpha=al(n), hot=(n == hot), dy=-5.5 if n == 3 else 5.5)
    text(ax, 61, 77.5, "+ wire", size=FS - 2, alpha=al(1))
    text(ax, 60, 51, "− wire", size=FS - 2, alpha=al(2))
    text(ax, 62, 39, "motor wire M", size=FS - 2, alpha=al(2))
    text(ax, 56, 29.3, "motor wire N", size=FS - 2, alpha=al(3))
    note = {1: "A1: plug wire 1 + holder's + wire",
            2: "A2: plug wire 2 + holder's − wire + motor wire M",
            3: "A3: plug wire 3 + motor wire N",
            0: "Half A finished"}[hot]
    text(ax, 3, 80, note.replace(" + ", "\n+ "), ha="left", va="top", size=FS + 1, bold=True, box=True)
    save(fig, name)


def half_b(hot, name):
    """Half B with the switch and the two eyes; joint `hot` (1, 3, 2: the wire's number) is made in this picture."""
    fig, ax = canvas(92)
    b = jst(ax, 14, 46, "B", out=1)
    al = lambda n: 1.0 if n == hot or hot == 0 else FADE  # noqa: E731
    sw = 1.0 if hot in (1, 3) else 0.35
    pins = switch(ax, 62, 72, alpha=sw, on=True)
    eye = 1.0 if hot in (2, 3) else 0.35
    ends = []
    for x in (64, 84):
        long_end, short_end = led(ax, x, 36, alpha=eye)
        resistor(ax, long_end[0], long_end[1] - 4, alpha=eye)
        ends.append(((long_end[0], long_end[1] - 9), short_end))
    j1, j3, j2 = (40, 62), (40, 46), (40, 14)
    # wire 1: to switch wire S (end pin)
    wire(ax, [b[1], (30, b[1][1]), (32, j1[1]), j1], W1, al(1))
    wire(ax, [j1, (50, 66), (pins[0][0], 66), pins[0]], PLAIN, al(1))
    # wire 3: to switch wire T (middle pin) and both resistors' wires
    wire(ax, [b[2] if False else b[3], (26, b[3][1]), (32, j3[1]), j3], W3, al(3))
    wire(ax, [j3, (48, 56), (pins[1][0], 56), pins[1]], PLAIN, al(3))
    for i, ((rx, ry), _) in enumerate(ends):
        wire(ax, [j3, (47, 40 - 6 * i), (52 + 3 * i, 20 - 4 * i), (rx, 20 - 4 * i), (rx, ry)], PLAIN, al(3))
    # wire 2: to both short legs' wires
    wire(ax, [b[2], (30, b[2][1]), (31, j2[1]), j2], W2, al(2))
    for i, (_, (sx, sy)) in enumerate(ends):
        wire(ax, [j2, (46 + 2 * i, 9 - 4 * i), (sx + 4 + i, 9 - 4 * i), (sx + 4 + i, sy - 2), (sx, sy)], PLAIN, al(2))
    for n, j, label, dy in ((1, j1, "joint B1", 5.5), (3, j3, "joint B2", 6.0), (2, j2, "joint B3", -5.5)):
        joint(ax, *j, name=label, alpha=al(n), hot=(n == hot), dy=dy)
    text(ax, 80, 75, "switch", size=FS - 2, alpha=sw)
    text(ax, 50, 69, "wire S", size=FS - 2, alpha=al(1))
    text(ax, 72, 58.5, "wire T", size=FS - 2, alpha=al(3))
    text(ax, 93, 46, "eyes", size=FS - 2, alpha=eye)
    note = {1: "B1: plug wire 1\n+ switch wire S",
            3: "B2: plug wire 3\n+ switch wire T\n+ both resistor wires",
            2: "B3: plug wire 2\n+ both short-leg wires",
            0: "Half B finished"}[hot]
    text(ax, 3, 89, note, ha="left", va="top", size=FS + 1, bold=True, box=True)
    save(fig, name)


def whole():
    fig, ax = canvas(98)
    text(ax, 50, 94, "Test on the table: cells in, plug in, switch on", size=FS + 2, bold=True)
    jst(ax, 40, 50, "A", out=-1, numbers=False, wires=False)
    jst(ax, 52.4, 50, "B", out=1, numbers=False, wires=False)
    holder(ax, 6, 60, cells=True, wires=False)
    tabs = motor(ax, 16, 18, spin=True)
    pins = switch(ax, 78, 72, on=True)
    lows = []
    for x in (73, 89):
        long_end, short_end = led(ax, x, 36, lit=True)
        resistor(ax, long_end[0], long_end[1] - 4)
        lows.append(((long_end[0], long_end[1] - 9), short_end))
    y1, y2, y3 = 54.2, 50.0, 45.8
    wire(ax, [(36, y1), (3, y1), (3, 87), (24, 87), (24, 78.3)], W1)
    wire(ax, [(36, y2), (33, y2), (33, 63.4)], W2)
    wire(ax, [(36, y2), (33, y2), (33, tabs[0][1]), tabs[0]], W2)
    wire(ax, [(36, y3), (25, y3), (25, 27), (37, 27), (37, tabs[1][1]), tabs[1]], W3)
    wire(ax, [(56.4, y1), (pins[0][0], y1), pins[0]], W1)
    wire(ax, [(56.4, y3), (pins[1][0], y3), pins[1]], W3)
    for i, ((rx, ry), (sx, sy)) in enumerate(lows):
        wire(ax, [(56.4, y3), (67, y3), (67, 13), (rx, 13), (rx, ry)], W3)
        wire(ax, [(56.4, y2), (63, y2), (63, 6), (sx + 4, 6), (sx + 4, sy - 1), (sx, sy)], W2)
    for n, yy in ((1, y1), (2, y2), (3, y3)):
        num(ax, 29.5, yy, n)
        num(ax, 60, yy, n)
    text(ax, 91, 73, "lever ON", size=FS - 1, bold=True)
    text(ax, 17, 7, "motor turns", bold=True, color="#007a30", box=True)
    text(ax, 89, 52, "both LEDs\nlight", bold=True, color="#007a30", box=True)
    text(ax, 56, 80, "lever OFF:\neverything stops", bold=True, box=True)
    save(fig, "elec-20-test.png")


def place():
    """Where each thing sits in the finished robot: from the CAD, the body see-through."""
    import robotics_harness.core.figures as F
    from robotics_harness.cad.verify import load_meshes, load_spec
    path = os.path.join(ROOT, "cad", "robot", "verify.py")
    spec = load_spec(path)
    tri = F._placed(spec, load_meshes(spec, path), bench=False)
    show = {"base": (F.PLACED, 1.0), "n20-motor": ("#7a3fb0", 1.0), "cell-holder": ("#f0c400", 1.0),
            "cell-lid": ("#f0c400", 0.45), "jst-xh": ("#009e3d", 1.0), "ss12d00-switch": ("#e8590c", 1.0),
            "leds": ("#d62828", 1.0), "body": ("#d5d5d5", 0.16)}
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_axes([0.2, 0.02, 0.6, 0.96])
    items = [{"mesh": tri[n], "color": c, "alpha": a, "edges": n != "body"} for n, (c, a) in show.items()]
    proj = F.draw(ax, items, (30, 25))
    names = {"n20-motor": "motor", "cell-holder": "cell holder", "jst-xh": "plug (on the lid)", "ss12d00-switch": "switch",
             "leds": "LEDs"}
    F.side_labels(ax, [(proj(tri[n].bounds.mean(axis=0))[0], s) for n, s in names.items()])
    F._save(fig, os.path.join(HERE, "elec-21-place.png"), tight=True)


def main():
    parts()
    numbers()
    motor_wires()
    plus_wire()
    minus_wire()
    switch_wires()
    eyes()
    for hot in (1, 2, 3):
        half_a(hot, f"elec-1{hot - 1}-a{hot}.png")
    for k, hot in enumerate((1, 3, 2)):
        half_b(hot, f"elec-1{3 + k}-b{k + 1}.png")
    whole()
    if "--no-robot" not in sys.argv:
        place()


if __name__ == "__main__":
    main()
