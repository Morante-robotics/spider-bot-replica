"""Spec of the jam-diagnosis kit: nothing to print; the printed parts and screws the tests take out."""
import trimesh

_OUT = "../../cad/robot/out"


def _screw():
    return trimesh.creation.cylinder(radius=2.85, height=1.65, sections=24)


PARTS = {n: {"stl": f"{_OUT}/{n}.stl"} for n in ["base", "transfer-cheek", *[f"leg-post-{k}" for k in range(8)]]}
for _i in range(8):
    PARTS[f"post-screw-{_i}"] = {"mesh": _screw(), "hardware": True, "label": "M3×10 button head (ISO 7380), post screw: already in the robot"}
for _i in range(2):
    PARTS[f"front-screw-{_i}"] = {"mesh": _screw(), "hardware": True, "label": "M3×6 button head (ISO 7380), front screw: already in the robot"}
PARTS["strap-screw"] = {"mesh": _screw(), "hardware": True, "label": "M3×10 socket head, clamp screw: already in the robot"}
ASSEMBLY, RETAIN, JOINTS, MARKS, ACCESS, SECTIONS, MEASURE = [], {}, {}, {}, [], [], []
MOTION = [0]
LABELS = {"en": {"base": "base (on the robot)", "transfer-cheek": "motor clamp (on the robot)",
                 **{f"leg-post-{k}": f"leg-guide post of leg {k} (on the robot)" for k in range(8)}}}


def poses(t):
    return {}
