"""cad_verify spec of the drive (drive.py), merged into verify.py by interior_verify.py: spine, 4 cranks with their gears, 3 idlers on
M3 shanks, 2 caps, the motor unit (holder, N20, pinion), the screws, and the spare gears (printed, not assembled). Poses: crank pose
t of 24 (cad/motion.py POSES, the pins' angle falls 15 deg a pose), every gear turned by its ratio.

    uv run python drive_verify.py          # play_clearance: moving parts pushed to the end of their plays touch nothing fixed
"""
import math, os
import numpy as np
import trimesh
from shapely.geometry import Point, box as box2
import drive as D                                   # first: it puts the project on the path
from cad import fits
from robotics_harness.cad import strength as ST
from robotics_harness.cad.verify import rod, tool

HERE = os.path.dirname(os.path.abspath(__file__))
CRANKS = [f"crank-{i+1}" for i in range(4)]; CGEARS = [f"crank-gear-{i+1}" for i in range(4)]; IDLERS = [f"idler-{i+1}" for i in range(3)]
CAPS = ["front-cap", "rear-cap"]; SPARES = list(D.SPARE)
PRINTED = ["spine"] + CRANKS + CGEARS + IDLERS + ["pinion"] + CAPS + ["motor-holder"]


def m3(length, p_head, axis, button=False):
    """M3 socket cap (ISO 4762, head Ø5.5 x 3) or button head (ISO 7380, Ø5.7 x 1.65) at p_head (its bearing face), shank along axis."""
    a = np.asarray(axis, float); p = np.asarray(p_head, float)
    hr, hh = (D.BTN_R, D.BTN_H) if button else (D.M3_HEAD_R, D.M3_HEAD_H)
    return trimesh.util.concatenate([rod(2 * D.IPR, length, p, a), rod(2 * hr, hh, p - a * hh, a)])


def motor():
    my, mz = D.MC
    b = trimesh.creation.box(extents=[D.n20.L, D.n20.W, D.n20.H]); b.apply_translation([(D.MX0 + D.MX1) / 2, my, mz])
    return b


def shaft():
    my, mz = D.MC
    # the D-shaft as measured (Ø3, 2.5 over the flat, flat up as the pinion's D): a polygon in (y, z), extruded along +x
    circ = Point(0, 0).buffer(D.n20.SHAFT_R, 64).intersection(box2(-2, -2, 2, D.n20.SHAFT_R - D.n20.SHAFT_FLAT))
    sh = trimesh.creation.extrude_polygon(circ, D.n20.SHAFT_L)          # the whole shaft, 10 out of the gearbox face
    T = np.eye(4); T[:3, :3] = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]; T[:3, 3] = [D.MX1, my, mz]
    sh.apply_transform(T)
    return sh


SCREWS = {**{f"axle-{k+1}": (D.m3.M3X10 if k == 1 else D.m3.M3X16, [-D.WX1 if k == 1 else -D.AXLE_SEAT, *D.I[k]], [1, 0, 0]) for k in range(3)},      # 1 and 3 reach both lugs of their cap
          **{f"motor-screw-{k+1}": (D.m3.M3X6, [D.FL[0], *D.SCREW_M[k]], [1, 0, 0]) for k in range(2)},
          **{f"keel-{k+1}": (L, [x, y, zh], [0, 0, 1]) for k, (x, y, zh, L) in enumerate(D.KEEL_SCREWS)}}
BUTTON = ("axle-1", "axle-2", "axle-3", "motor-screw-1", "motor-screw-2")      # ISO 7380 button heads, 2 mm hex key
PARTS = {**{n: {"stl": f"out/{n}.stl"} for n in PRINTED},
         # the spare gears are not PARTS: the walk (check 21) puts every one of PARTS in the machine, "bench" or not. tests/test_drive.py checks their
         # solids and bed chamfers; PRINT_ORIENT has how they lie
         "n20-motor": {"mesh": motor(), "hardware": True, "label": "N20 motor 3 V (metal gearbox)",
                       "hw": {"en": [[1, "N20 gear motor, 3 V, 100 rpm, metal gearbox, Ø3 D-shaft"]]}},
         "n20-shaft": {"mesh": shaft(), "hardware": True, "fixed": True, "label": "N20 motor shaft (D Ø3)",
                       "hw": {"en": []}}}   # part of the bought motor; turns with the pinion (poses), so fixed here
for n, (L, p, a) in SCREWS.items():
    b = n in BUTTON
    PARTS[n] = {"mesh": m3(L, p, a, b), "hardware": True, "label": f"M3×{L:g} button head (ISO 7380)" if b else f"M3×{L:g} socket head",
                "hw": {"en": [[1, f"M3×{L:g} button head screw (ISO 7380)" if b else f"M3×{L:g} socket head screw (ISO 4762)"]]}}


def _rx(a, c):
    """4x4: turn a (rad) about +x through (0, c[0], c[1])."""
    T = np.eye(4); ca, sa = math.cos(a), math.sin(a)
    T[1:3, 1:3] = [[ca, -sa], [sa, ca]]; T[1:3, 3] = np.array(c) - T[1:3, 1:3] @ np.array(c); return T


def poses_interior(t):
    a = D.crank_angle(int(t) % 24); out = {n: _rx(D.RATIO[n] * a, D.CENTRE[n]) for n in D.RATIO}
    out["n20-shaft"] = out["pinion"]
    return out


GEARS = [(CGEARS[i], IDLERS[i]) for i in range(3)] + [(CGEARS[i + 1], IDLERS[i]) for i in range(3)] + [(IDLERS[1], "pinion")]
_SCREW_IN = "self-tapping M3 in its pilot Ø2.8 (m3.PILOT_R)"
_CAP_OF = {**{c: CAPS[i // 2] for i, c in enumerate(CRANKS)}, "axle-1": CAPS[0], "axle-3": CAPS[1]}
ALLOWED_CONTACT = {
    **{(c, "spine"): "rails on the wall tops, tongues in the slots (plan cap-on-spine)" for c in CAPS},
    ("motor-holder", "spine"): "flange on the bridge, feet on the -x wall (plan motor-holder-on-spine)",
    ("n20-motor", "motor-holder"): "in its tube at MOTOR_SEAT 0.1, measured on coupon c2 (the JOINTS row checks the fit)",
    ("pinion", "n20-shaft"): "pressed on the D-shaft (fits.DSHAFT 0.1, measured on coupon c10)",
    ("n20-motor", "n20-shaft"): "the shaft leaves the gearbox face (one bought part)",
    ("spine", "base"): "keel foot on the base's two screw bosses",
    **{(g, c): "slid on the key, crush ribs (the JOINTS row asks fits.KEY beside the ribs)" for g, c in zip(CGEARS, CRANKS)},
    **{(f"axle-{k+1}", "spine"): _SCREW_IN + " in the -x wall, tip in the +x wall's STEEL hole" for k in range(3)},
    ("axle-1", CAPS[0]): "head on the front cap's lug", ("axle-3", CAPS[1]): "head on the rear cap's lug",
    **{(f"motor-screw-{k+1}", "motor-holder"): "head on the flange" for k in range(2)},
    **{(f"motor-screw-{k+1}", "spine"): _SCREW_IN + " in the bridge" for k in range(2)},
    **{(f"keel-{k+1}", "spine"): "keel M3 from below, " + _SCREW_IN for k in range(2)},
    **{(f"keel-{k+1}", "base"): "head in its counterbored boss on the bowl floor" for k in range(2)},
}
PAIR_GAP = {**{(i, f"axle-{k+1}"): fits.STEEL.side - 0.01 for k, i in enumerate(IDLERS)}, ("n20-shaft", "spine"): fits.STEEL.side - 0.01}
SPIN = {"spin": [1, 0, 0], "slide": None, "play": 0.6}
RETAIN = {"spine": {"spin": None, "slide": None, "play": 0.3},                      # 2 keel M3 into the base
          **{n: dict(SPIN) for n in CRANKS},                                         # slots, webs, cap tongues
          **{n: dict(SPIN) for n in CGEARS},                                         # key, walls; turns with its crank
          **{n: dict(SPIN, tilt=8.0) for n in IDLERS},                               # STEEL on the shank, rings to the walls
          **{n: {"spin": None, "slide": None, "play": 0.3} for n in CAPS + ["motor-holder"]},
          "pinion": {"spin": [1, 0, 0], "slide": [1, 0, 0], "play": 0.3},            # along x: the press on the D-shaft
          # -x: the lips; +x: the pinion pressed on its shaft meets the +x wall (a press is not a shape the mesh can hold)
          "n20-motor": {"spin": None, "slide": [1, 0, 0], "play": 0.3, "tilt": 1.5, "with": {"n20-shaft": "one bought part"}, "not_by": ["pinion"]},
          **{n: {"spin": SCREWS[n][2], "slide": SCREWS[n][2], "play": 0.3} for n in SCREWS}}   # along its axis: its thread in the pilot
_kx0, _kx1 = D.KEY_X + 0.2, D.GC - 0.1               # the key past its ribs
JOINTS = {**{(c, "spine"): {"fit": fits.TURN, "why": "journal in its open-top slot; webs on the walls"} for c in CRANKS},
          **{(c, _CAP_OF[c]): {"fit": fits.TURN, "why": "cap tongue over the journal"} for c in CRANKS},
          **{(g, c): {"fit": fits.KEY, "where": [[(_kx0 + _kx1) / 2, *D.CENTRE[c]], [_kx1 - _kx0, 12.0, 12.0]], "moves": True, "why": "gear on the crank's key, beside the crush ribs"} for g, c in zip(CGEARS, CRANKS)},
          **{(i, f"axle-{k+1}"): {"fit": fits.STEEL, "why": "idler on its M3 shank"} for k, i in enumerate(IDLERS)},
          **{(g, "spine"): {"fit": fits.GEAR_THRUST_CRANK, "why": "thrust rings to the walls"} for g in CGEARS + IDLERS + ["pinion"]},
          ("n20-shaft", "spine"): {"fit": fits.STEEL, "why": "shaft end turning in the +x wall"},
          ("axle-1", CAPS[0]): {"fit": fits.STEEL, "where": [[D.WX1 + 1.2, *D.I[0]], [1.5, 5.0, 5.0]], "why": "tip in the front cap's far lug"},
          ("axle-3", CAPS[1]): {"fit": fits.STEEL, "where": [[D.WX1 + 1.2, *D.I[2]], [1.5, 5.0, 5.0]], "why": "tip in the rear cap's far lug"},
          ("n20-motor", "motor-holder"): {"fit": fits.MOTOR_SEAT, "why": "N20 in its tube"}}

# ---------------- assembly, in the plan's order: the bench, the motor on for TEST 2 and off again, the base, (legs, posts), the motor back
SET = ["spine"] + [n for p in zip(CRANKS, CGEARS) for n in p] + ["idler-2", "axle-2", "idler-1", "front-cap", "axle-1", "idler-3", "rear-cap", "axle-3"]
UNIT = ("motor-holder", "n20-motor", "n20-shaft", "pinion")
BENCH_UNIT, BENCH_SCREWS = UNIT[::-1], ("motor-screw-1", "motor-screw-2")      # the same parts, for TEST 2 (another order: a step's name must be its own)
UNIT_PATH = [[0, 0, -40.0], [14.0, 0, 0]]
_TH = {"spine": _SCREW_IN}
LEVEL = "pins level: crank 1's right pin to the front, 2 to the back, 3 to the front, 4 to the back"
def _st(n, e): return (e[0], e[1], {**(e[2] if len(e) > 2 else {}), "step": n})      # entry e with its assembly step number
def _on_key(i):
    """gear i over the +x pin and web, half a throw off, then down onto the axis and along the key"""
    a = math.radians(D.PIN_ANG[i]); u = [0.0, math.cos(a) * D.HALF, math.sin(a) * D.HALF]; s = D.KEY_X + D.GD + 0.05
    return [[-(22.0 - s), 0, 0], [0, -u[1], -u[2]], [-s, 0, 0]]
_IN = {0: [[0, 0, -40.0]], 1: [[0, 32.0, 0], [0, 0, -17.5]], 2: [[0, -32.0, 0], [0, 0, -17.5]], 3: [[0, 0, -40.0]]}      # 2 and 3 pass under the bridge
def _before(n): return SET[:SET.index(n)]
ASSEMBLY = [
    *[_st(1, (g, _on_key(i), {"bench": [CRANKS[i]], "except": {CRANKS[i]: "crush ribs on the key"},
                              "note": f"{i+1} dot(s) on the crank and on the gear, same side: over the pin, then snug along the key"})) for i, g in enumerate(CGEARS)],
    *[_st(2, ((CRANKS[i], CGEARS[i]), _IN[i] + [[0.12, 0, 0]], {"bench": _before(CRANKS[i]), "at": 6, "note": "down into its slot, dots to the right, pins one above the other" + (", under the bridge, kept pushed to the left (to the right its gear catches the wall's ring)" if i in (1, 2) else "")})) for i in range(4)],
    _st(3, ("idler-2", [[0, 16.0, -4.0], [0, 0, -8.0]], {"bench": _before("idler-2"), "note": "from the front, under the bridge; " + LEVEL})),
    _st(3, ("axle-2", [-1, 0, 0], {"bench": _before("axle-2"), "except": _TH, "note": "idler 2 spins on it"})),
    _st(4, ("idler-1", [0, 0, 1], {"bench": _before("idler-1"), "note": LEVEL})),
    _st(4, ("front-cap", [0, 0, 1], {"bench": _before("front-cap"), "note": "rails flat on the wall tops"})),
    _st(4, ("axle-1", [-1, 0, 0], {"bench": _before("axle-1"), "except": _TH, "note": "head touches, no more"})),
    _st(5, ("idler-3", [0, 0, 1], {"bench": _before("idler-3"), "note": LEVEL})),
    _st(5, ("rear-cap", [0, 0, 1], {"bench": _before("rear-cap"), "note": "rails flat on the wall tops"})),
    _st(5, ("axle-3", [-1, 0, 0], {"bench": _before("axle-3"), "except": _TH,
                                   "note": "head touches, no more. PHASE CHECK: " + LEVEL + " (one tooth wrong puts a pin 2 mm out). TEST 1: 3 turns each way with a fingertip"})),
    _st(6, (("n20-motor", "n20-shaft"), [1, 0, 0], {"bench": ["motor-holder"], "note": "leads first, can against the lips"})),
    _st(6, ("pinion", [1, 0, 0], {"bench": ["motor-holder", "n20-motor", "n20-shaft"], "note": "pressed on the D-shaft, a finger on the can: the motor no longer slides out"})),
    _st(7, (BENCH_UNIT, UNIT_PATH, {"bench": SET, "note": "from above, 14 out to the left, then in; crank 1 turned a little until the teeth enter"})),
    _st(7, (BENCH_SCREWS, [-1, 0, 0], {"bench": SET + list(UNIT), "except": _TH,
                                       "note": "feet flat on the wall. TEST 2: 3 V in the air, no jerk; then both screws out and the motor unit off"})),
    _st(8, (tuple(SET), [[0, 0, -29.0], [0, 3.5, 0], [0, 0, -1.0]], {"at": 12, "note": "the train without its motor: down 3.5 forward of its place, back, down onto the keel bosses"})),
    *[_st(9, (f"keel-{k+1}", [0, 0, -1], {"except": _TH})) for k in range(2)],
    _st(13, (UNIT, UNIT_PATH, {"at": 12, "note": "back on after the legs, as in the test"})),
    *[_st(13, (f"motor-screw-{k+1}", [-1, 0, 0], {"except": _TH})) for k in range(2)],
]
LEGS_AFTER_STEP = 12                                 # the legs and posts go between the train in the base and the motor unit
_key = lambda n: np.asarray(SCREWS[n][1]) - np.asarray(SCREWS[n][2]) * (D.BTN_H if n in BUTTON else D.M3_HEAD_H)
ACCESS = [*[{"at": n, "tool": tool("hex-key", _key(n), [-1, 0, 0]), "why": "2 mm hex key from the left (ISO 7380 button head)", "tool_en": "2 mm hex key"} for n in BUTTON],
          *[{"at": f"keel-{k+1}", "tool": tool("hex-key", [0, y, zh - D.M3_HEAD_H], [0, 0, -1]), "why": "2.5 mm hex key from below, base on its flank", "tool_en": "2.5 mm hex key"}
            for k, (_x, y, zh, _L) in enumerate(D.KEEL_SCREWS)],
          *[{"at": c, "tool": tool("finger", [0, D.Oy[3 * k], D.CAP_TOP], [0, 0, 1], d=6.0), "why": "pressed down by hand on its end bar"} for k, c in enumerate(CAPS)],
          *[{"at": g, "tool": tool("finger", [D.PIN_X1, *D.CENTRE[g]], [1, 0, 0], d=10.0), "why": "pushed along the key by its hub", "except": [CRANKS[i]]} for i, g in enumerate(CGEARS)],
          {"at": "pinion", "tool": tool("finger", [D.GC, *D.MC], [1, 0, 0], d=10.0), "why": "pressed on the shaft with a thumb, on the bench", "except": ["n20-shaft"]},
          {"at": tuple(SET), "tool": tool("finger", [0, D.Oy[3], D.CAP_TOP], [0, 0, 1], d=10.0), "why": "set onto the keel seat by hand, pressed on the rear cap"},
          {"at": ("n20-motor", "n20-shaft"), "tool": tool("finger", [D.MX1, *D.MC], [1, 0, 0], d=10.0), "why": "pushed in by hand on its gearbox"},
          {"at": BENCH_SCREWS, "tool": tool("hex-key", _key("motor-screw-1"), [-1, 0, 0]), "why": "2 mm hex key from the left, on the bench", "tool_en": "2 mm hex key"},
          *[{"at": u, "tool": tool("finger", [D.MX0 + 6, D.MC[0], D.MC[1] + D.n20.H / 2 + D.MS + D.W], [0, 0, 1], d=10.0), "why": "held by its tube between two fingers"} for u in (UNIT, BENCH_UNIT)]]

# ---------------- print
_X2Z = np.array([[0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1.0]])   # robot +x up (about y): the -x face on the bed
_MX2Z = np.array([[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1.0]])  # robot -x up: the +x face on the bed
_TOPDOWN = np.diag([1.0, -1.0, -1.0, 1.0])
def _orient(n):
    n = n.removeprefix("spare-")
    if n in CRANKS: return np.eye(4) if abs(D.PIN_ANG[CRANKS.index(n)]) < 90 else _TOPDOWN      # lying on its flat, axes horizontal
    if n.startswith("crank-gear") or n == "pinion": return _X2Z                                 # on the disc, teeth up
    if n.startswith("idler") or n == "motor-holder": return _MX2Z                               # on the disc; on the flange
    return _TOPDOWN if n in CAPS else np.eye(4)
PRINT_ORIENT = {n: _orient(n) for n in PRINTED + SPARES}
MARKS = {**{c: f"{i+1} round dot(s) Ø1.2 on the +x web: which crank, and its +x end" for i, c in enumerate(CRANKS)},
         **{g: f"{i+1} round dot(s) Ø1.2 on the hub's +x face, beside the key: the gear of crank {i+1} only (each has its own phase); the key goes in one way (flat side)" for i, g in enumerate(CGEARS)},
         **{n: "any tooth: it meshes with its two cranks' pins level; the ring side goes to the left" for n in IDLERS},
         "pinion": "any tooth; its disc to the gearbox",
         "front-cap": "one way: no groove on top", "rear-cap": "one way: the groove for the cell holder's foot on top, at the back",
         "motor-holder": "one way: flange towards the shaft, feet down over idler 2's screw head"}
MINIMUMS = {"parts": PRINTED, "module": 1.0, "wall": 2.0, "mark": D.MARK_DOT_D}   # Morante 2026-11-26 (datasheet): module 1.0, walls 2.0; marks: dots Ø1.2 (2026-12-05)
def _gear_except():
    """the gears' thin places, each worked out: the disc under the teeth and the hub round the key"""
    out = []
    for g in CGEARS + IDLERS + ["pinion"]:
        s = 1 if g in IDLERS else -1; y, z = D.CENTRE[g]; a, b = sorted((s * (D.GD - D.DISC - 0.05), s * (D.GD + 0.05)))
        out.append({"part": g, "box": [[a, y - 9, z - 9], [b, y + 9, z + 9]], "why": f"the disc under the teeth, {D.DISC} thick (three layers): it carries no load, it takes the bed so that no tooth does"})
        if g in CGEARS: out += [{"part": g, "box": [[-4, min(y + e * 2.0, y + e * 5.6), z - 3.8], [4, max(y + e * 2.0, y + e * 5.6), z + 3.8]],
                                    "why": "hub: 1.5 between the key's ends and the tooth roots, safety 3.0 stalled (cad/train/probes/strength3v.py)"} for e in (-1, 1)] \
                               + [{"part": g, "box": [[D.GC - D.MARK_DEPTH - 0.05, y - 5.5, z - 5.5], [D.GC + 0.05, y + 5.5, z + 5.5]], "why": "the hub's end face with its dots, 0.5 deep: 0.9 from a dot to the key's bore"}]
    return out
MINIMUMS["except"] = _gear_except() + [
    *[{"part": "spine", "box": [[-D.GC - 0.3, c[0] - 5.1, c[1] - 5.1], [-D.GC + 0.05, c[0] + 5.1, c[1] + 5.1]], "why": f"thrust ring {D.BOSS} proud of the 2.0 wall: its rim, not a wall"} for c in D.CRANK_C],
    *[{"part": "spine", "box": [[D.GC - 0.05, c[0] - 3.8, c[1] - 3.8], [D.GC + 0.3, c[0] + 3.8, c[1] + 3.8]], "why": f"thrust ring {D.BOSS} proud of the 2.0 wall: its rim, not a wall"} for c in D.I],
    *[{"part": c, "box": [sorted((s * (D.PIN_X1 - D.TIP_CH - 0.05), s * (D.PIN_X1 + 0.05)))[k:k + 1] + [v + (9 if k else -9) for v in D.CENTRE[c]] for k in (0, 1)], "why": "the pin's tip: a lead cone over the bed flat, sharp edges, no wall"} for c in CRANKS for s in (1, -1)]] + [{"part": _CAP_OF[c], "box": [[-D.WX1 - 0.1, D.CENTRE[c][0] - D.TG - 0.1, D.ZTG - 0.1], [D.WX1 + 0.1, D.CENTRE[c][0] + D.TG + 0.1, D.Oz + D.RING_K + 1.0]],
                                          "why": f"a tongue's foot, {D.W - D.CAP_IN:.1f} thick beside the gear's hub (CAP_IN): it stands in its slot between the walls and only keeps the journal down"} for c in CRANKS]
_GX = lambda n, x, z: {"part": n, "origin": [x, *D.CENTRE[n]], "axis": [1, 0, 0], "width": D.OVERLAP, "teeth": z}
GEAR_GEOM = [*[_GX(g, sum(D.CT) / 2, D.ZT) for g in CGEARS], *[_GX(n, sum(D.IT) / 2, D.ZI) for n in IDLERS], _GX("pinion", sum(D.CT) / 2, D.ZP)]
def _mark(cut):                                     # the engraving's cutter as a mesh in the part's frame
    v, f = cut.tessellate(0.01, 0.2); m = trimesh.Trimesh([[p.X, p.Y, p.Z] for p in v], f); m.merge_vertices(); return m
MARK_GEOM = {**{c: _mark(D.crank_marks(i)) for i, c in enumerate(CRANKS)}, **{g: _mark(D.gear_marks(i)) for i, g in enumerate(CGEARS)}, **{n: None for n in IDLERS + ["pinion"]}}
LABELS = {"en": {"spine": "spine", **{c: f"crank {i+1}" for i, c in enumerate(CRANKS)}, **{g: f"gear of crank {i+1}" for i, g in enumerate(CGEARS)},      # builder names
                 **{n: f"idler {i+1}" for i, n in enumerate(IDLERS)}, "front-cap": "front cap", "rear-cap": "rear cap", "motor-holder": "motor holder",
                 "pinion": "pinion", "n20-motor": "N20 motor", "n20-shaft": "N20 motor shaft",
                 **{f"axle-{k+1}": f"idler axle {k+1} (M3×{SCREWS[f'axle-{k+1}'][0]:g} button head)" for k in range(3)},
                 **{f"motor-screw-{k+1}": f"motor screw {k+1} (M3×6 button head)" for k in range(2)},
                 **{f"keel-{k+1}": f"keel screw {k+1} (M3×{SCREWS[f'keel-{k+1}'][0]:g} socket head)" for k in range(2)},
                 **{f"spare-crank-gear-{i+1}": f"spare gear of crank {i+1} (thinner teeth)" for i in range(4)}, "spare-idler": "spare idler (thinner teeth)", "spare-pinion": "spare pinion (thinner teeth)"}}
# a step that moves several parts as one body: its name in the manual's titles; "how_en" replaces the approach in the title
SUBASSEMBLY = {tuple(SET): {"en": "train without its motor", "colour": "yellow", "how_en": "lower it into the base"},
               **{(CRANKS[i], CGEARS[i]): {"en": f"crank {i+1} with its gear"} for i in range(4)}, BENCH_SCREWS: {"en": "both motor screws"},
               BENCH_UNIT: {"en": "motor unit (holder, motor and pinion), for the bench test"},
               ("n20-motor", "n20-shaft"): {"en": "N20 motor"}, UNIT: {"en": "motor unit (holder, motor and pinion)"}}
_A = D.A_ALL[0, 0]; _yj = float(D.Oy[0])
MEASURE = [{"what": "crank pin Ø at its inner part", "point": [8.0, float(_A[1]), float(_A[2])], "normal": [1, 0, 0],
            "from": [8.0, float(_A[1]) - D.PINR, float(_A[2])], "to": [8.0, float(_A[1]) + D.PINR, float(_A[2])], "nominal": 2 * D.PINR, "tol": 0.1, "tool": "caliper"},
           {"what": "journal slot width", "point": [D.WX1, _yj, D.FINGER_Z - 0.5], "normal": [1, 0, 0],
            "from": [D.WX1, _yj - D.SLW, D.FINGER_Z - 0.5], "to": [D.WX1, _yj + D.SLW, D.FINGER_Z - 0.5], "nominal": 2 * D.SLW, "tol": 0.1, "tool": "caliper"},
           {"what": "crank gear over its tips (10 teeth)", "point": [D.CT[1], _yj, D.Oz], "normal": [1, 0, 0],
            "from": [D.CT[1], _yj - D.TEETH["crank"]["ra"], D.Oz], "to": [D.CT[1], _yj + D.TEETH["crank"]["ra"], D.Oz], "nominal": 2 * D.TEETH["crank"]["ra"], "tol": 0.15, "tool": "caliper"}]


# ---------------- the walls' ends beside slots 1 and 4: free from the slot's middle to FINGER_Z, bent across the layers by a 10 N hand on their tip
def finger_safety():
    out = {}
    for n, w in (("front", D.Oy[0] - D.SLW - D.Y0), ("rear", D.Y1 - D.Oy[3] - D.SLW)):
        lev = min(ST.HAND.lever, D.FINGER_Z - D.Oz); out[n] = ST.S_Z / (ST.HAND.force * lev / (w * D.W ** 2 / 6) + ST.HAND.force / (w * D.W))
    return out
assert min(finger_safety().values()) >= 1.2, finger_safety()


# ---------------- the caps' ears, pushed sideways (along x) at their end: bent across the layers. Against the ear that broke: W thick, 2 (M3_HOLE_R + W) wide
def _section(w, t, c, d):
    """least section modulus of a w x t strip with a c wide, d deep notch out of one face"""
    a, n = w * t, c * d; y = (a * t / 2 - n * (t - d / 2)) / (a - n)
    i = w * t ** 3 / 12 + a * (t / 2 - y) ** 2 - (c * d ** 3 / 12 + n * (t - d / 2 - y) ** 2)
    return i / max(y, t - y)


def ear_safety():
    """{cap: times the old ear's force at break}: the weakest section of every height from the screw's axis to the root, the counterbore out of it"""
    out = {}
    for n, c in (("front", D.I[0]), ("rear", D.I[2])):
        r0 = D.M3_HOLE_R + D.W; old = (2 * r0 * D.W ** 2 / 6) / (D.EAR_ROOT - (c[1] - r0)); new = []
        for z in np.arange(c[1], D.EAR_ROOT + 1e-6, 0.05):
            w = 2 * (D.EAR_HW + max(0.0, z - (D.EAR_ROOT - D.EAR_FLARE))); h = 2 * math.sqrt(max(0.0, D.EAR_CB_R ** 2 - (z - c[1]) ** 2))
            new.append(min(_section(w, D.EAR_T, h, D.LUGX - D.AXLE_SEAT), w * D.EAR_T ** 2 / 6) / (z - (c[1] - D.EAR_END)))
        out[n] = min(new) / old
    return out
assert min(ear_safety().values()) >= 3.0, ear_safety()


# ---------------- teeth: rh strength's Lewis table starts at 10 teeth and these are cut by their partners, so each is worked out on its real outline
def tooth_safety(torque, which="first"):
    """{gear: safety} with the whole force of the pinion's mesh on the tip of one tooth (N mm at the motor): bending on the weakest chord of the
    outline, in the layers (cad/train/probes/strength3v.py). The cranks' meshes carry half of it each while both sides turn: this is one side stuck."""
    f = torque / (D.A_PI * D.ZP / (D.ZP + D.ZI)); out = {}
    for k, t in D.SETS[which]["teeth"].items():
        g = D.profile(k, which); s = 0.0
        for r in np.arange(t["rf"] + 0.03, t["ra"] - 0.8, 0.05):
            q = Point(0, 0).buffer(r, 256).exterior.intersection(g); a = [v.length for v in getattr(q, "geoms", [q]) if v.length > 0.15]
            if len(a) >= t["z"]: s = max(s, 6 * f * (t["ra"] - r) / (D.OVERLAP * float(np.median(a)) ** 2))
        out[k] = ST.S_XY.value / s
    return out
STALL_3V = D.n20.line(D.n20.RATED_V, 0.0, D.n20.STALL_AMPS[1])[0]       # stalled on a firm 3 V: more than the cells give
for _s in D.SETS: assert min(tooth_safety(STALL_3V, _s).values()) >= 1.0, (_s, tooth_safety(STALL_3V, _s))


# ---------------- play-aware clearance: MIN_GAP alone passed cranks 0.20 from a fixed part with 0.25 of play in their journals (they rubbed)
FIXED = ["spine", *CAPS, "motor-holder", "n20-motor", *SCREWS, "cell-holder", "cell-lid", "holder-screw", "base", "body"]
_OWN = {"crank": lambda f: f in ("spine", *CAPS), "crank-gear": lambda f: f == "spine", "idler": lambda f: f == "spine" or f.startswith("axle"), "pinion": lambda f: f in ("spine", "n20-shaft")}


def play_clearance(poses=range(24)):
    """[(gap past the play, mover, fixed, pose)]: every turning part pushed to the end of its bearings' plays (drive.PLAY_R off its axis in 8
    directions, PLAY_X along it) against every part that stands still. Its own bearings are the plays: there 0.85 of the way must still be free
    (the coarse meshes' facets take the rest); against all the others the whole way, and what is left is reported. Negative: mm3 of overlap."""
    import power_verify as PV, verify as V                      # noqa: F401  (the whole robot's parts)
    from robotics_harness.cad.verify import to_manifold
    def mesh(n):
        p = V.PARTS[n]; return to_manifold(p["mesh"] if "mesh" in p else trimesh.load(os.path.join(HERE, p["stl"]), force="mesh"))
    fx = {n: mesh(n) for n in FIXED}; out = []
    for m in D.RATIO:
        kind = m if m == "pinion" else m.rsplit("-", 1)[0]; pr, pa = D.PLAY_R[kind], D.PLAY_X; M0 = mesh(m); reach = math.hypot(pr, pa)
        for k in poses:
            T = _rx(D.RATIO[m] * D.crank_angle(k), D.CENTRE[m]); Mk = M0.transform(T[:3, :4]); a = Mk.bounding_box()
            for f, F in fx.items():
                b = F.bounding_box()
                if any(a[i] - b[i + 3] > 1.5 or b[i] - a[i + 3] > 1.5 for i in range(3)): continue
                g = Mk.min_gap(F, 1.5)
                if g > reach + 0.3: continue
                own = _OWN[kind](f); s = 0.85 if own else 1.0; r = min(pr, fits.TURN.side) if own else pr; w = 9.0     # the journal has J_PLAY only towards its flat
                for d in range(8):
                    for sx in (-1, 1):
                        q = Mk.translate((sx * s * pa, s * r * math.cos(d * math.pi / 4), s * r * math.sin(d * math.pi / 4))); v = (q ^ F).volume()
                        w = min(w, -v if v > 1e-3 else q.min_gap(F, 1.0))
                if not own or w < 0: out.append((round(w, 3), m, f, k))
    worst = {}
    for r in sorted(out): worst.setdefault(r[1:3], r)
    return sorted(worst.values())


if __name__ == "__main__":
    for s in D.SETS: print(f"teeth, {s} set, safety at the stall ({STALL_3V:.0f} N mm):", {k: round(v, 2) for k, v in tooth_safety(STALL_3V, s).items()})
    print("cap ears against a sideways force, times the old ear:", {k: round(v, 2) for k, v in ear_safety().items()})
    print("end fingers against a 10 N hand, safety:", {k: round(v, 2) for k, v in finger_safety().items()})
    for r in play_clearance(): print("%7.3f left past the plays: %s x %s (pose %d)%s" % (*r, "  <- FAIL" if r[0] <= 0 else ""))
