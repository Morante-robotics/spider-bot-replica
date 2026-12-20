"""cad_verify spec for the coupons: every coupon is its own printed test piece, none touches another.

They are `bench` parts (a jig used on the bench, not in the machine): only integrity (closed solid, walls, bed) and the
print check apply. No motion, joints or retention exist between coupons; the fits they prove are in README.md's table.

    uv run rh verify cad/coupons/verify.py --smoke
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from cad import design  # noqa: E402
B = design(os.path.basename(HERE))

NAMES = list(B.PARTS)
if os.environ.get("COUPON_PARTS"):      # e.g. COUPON_PARTS=c15-front,g5-guide: check only the coupons just rebuilt (the others' STLs are older than fits.py and stay as printed)
    NAMES = [n for n in NAMES if n in os.environ["COUPON_PARTS"].split(",")]
# loose pieces per coupon (a pin plate + 3 tubes, a stand-in + 3 U's, one gear pair + the plate...): bodies is that count, on purpose
BODIES = {"c1-leg-snap": 5, "c2-motor-seat": 4, "c3-gear-tip": 3, "c4-pilots": 2, "c5-seats": 2, "c6-marks": 3,
          "c7-leg-turn": 4, "c8-neighbour": 6, "c9-leg-window": 2, "c10-dshaft": 3, "c11-snap": 2, "c12-cell-lid": 4,
          "c15-front": 2, "g5-guide": 6, "g5-stub": 1}   # c15: body piece, base piece; g5: right cup, left cup, 2 posts, leg stub, number tag
PARTS = {n: {"stl": f"out/{n}.stl", "bench": True, "bodies": BODIES[n]} for n in NAMES}
PARTS[NAMES[0]]["fixed"] = True
MOTION = [0]


def poses(t):
    return {}


ASSEMBLY = []
RETAIN = {}
JOINTS = {}
MARKS = {}
ACCESS = []
PRINT_ORIENT = {}
SECTIONS = []
LABELS = {"en": {"c1-leg-snap": "leg snap coupon", "c2-motor-seat": "motor seat coupon",
                 "c3-gear-tip": "gear tip coupon", "c4-pilots": "M3 pilot coupon",
                 "c5-seats": "head seat coupon", "c6-marks": "engraved numbers coupon",
                 "c7-leg-turn": "leg-on-pin turning coupon", "c8-neighbour": "neighbour gap coupon",
                 "c9-leg-window": "leg window coupon", "c10-dshaft": "D-shaft coupon", "c11-snap": "body-on-base snap coupon",
                 "c12-cell-lid": "cell lid coupon",
                 "c15-front": "front joint coupon (hooks and screws)", "g5-guide": "leg guide coupon (post, cup, slot)",
                 "g5-stub": "leg stub with its slot (alone)"}}
MEASURE = []


# ---- separate pieces of one coupon must not touch or come within NEIGHBOUR of each other in print layout (c11 batch 1 lesson:
# the finger piece's grip overlapped the wall piece's footprint and they printed fused). Standalone:  uv run python verify.py
# Exempt by design: coupons whose pieces are a pair placed at a tested gap (c8: gaps 0.05-0.15;).
PAIR_BY_DESIGN = {"c8-neighbour"}


def piece_gaps(name):
    """min distance (mm) between every two separate pieces (connected shells) of out/<name>.stl; None if one piece."""
    import trimesh
    m = trimesh.load(os.path.join(HERE, "out", f"{name}.stl"))
    parts = m.split(only_watertight=False)
    worst = None
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            a, b = parts[i], parts[j]
            dist = min(float(trimesh.proximity.ProximityQuery(a).on_surface(b.vertices)[1].min()),
                       float(trimesh.proximity.ProximityQuery(b).on_surface(a.vertices)[1].min()))   # vertex-to-surface, both ways
            worst = dist if worst is None else min(worst, dist)
    return len(parts), worst


if __name__ == "__main__":
    from cad import fits as F
    bad = 0
    for n in NAMES:
        k, g = piece_gaps(n)
        if n in PAIR_BY_DESIGN:
            print(f"SKIP {n}: {k} pieces, min gap {g:.3f} (pair at a tested gap, by design)")
            continue
        ok = g is None or g >= F.NEIGHBOUR.side
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {n}: {k} pieces, min gap {"-" if g is None else format(g, ".3f")} mm (need >= {F.NEIGHBOUR.side})")
    sys.exit(1 if bad else 0)
