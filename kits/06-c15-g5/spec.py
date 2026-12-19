"""Spec of the c15 + g5 kit: the two coupons of plate print/coupons/coupons-c15-g5.3mf and the four screws they take."""
import trimesh


def _screw(r, h):
    return trimesh.creation.cylinder(radius=r, height=h, sections=24)


PARTS = {"c15-front": {"stl": "../../cad/coupons/out/c15-front.stl", "bench": True, "bodies": 2},
         "g5-guide": {"stl": "../../cad/coupons/out/g5-guide.stl", "bench": True, "bodies": 6}}
for _i in (1, 2):
    PARTS[f"front-screw-{_i}"] = {"mesh": _screw(2.85, 1.65), "hardware": True, "label": "M3×6 cabeza botón (ISO 7380)",
                                  "label_en": "M3×6 button head (ISO 7380), front screw"}
    PARTS[f"post-screw-{_i}"] = {"mesh": _screw(2.85, 1.65), "hardware": True, "label": "M3×10 cabeza botón (ISO 7380)",
                                 "label_en": "M3×10 button head (ISO 7380), post screw"}
ASSEMBLY, RETAIN, JOINTS, MARKS, ACCESS, SECTIONS, MEASURE = [], {}, {}, {}, [], [], []
MOTION = [0]
LABELS = {"es": {"c15-front": "cupón c15: frente de la unión (pieza del cuerpo y pieza de la base)",
                 "g5-guide": "cupón g5: guía de pata (2 copas, 2 postes, trozo de pata, etiqueta)"},
          "en": {"c15-front": "coupon c15: joint front (body piece and base piece)",
                 "g5-guide": "coupon g5: leg guide (2 cups, 2 posts, leg stub, number tag)"}}


def poses(t):
    return {}
