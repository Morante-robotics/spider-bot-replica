"""Spec of the c14 kit: only the c14 coupon (the coupons' own spec has every coupon)."""
PARTS = {"c14-joint": {"stl": "../../cad/coupons/out/c14-joint.stl", "bench": True, "bodies": 4}}
ASSEMBLY, RETAIN, JOINTS, MARKS, ACCESS, SECTIONS, MEASURE = [], {}, {}, {}, [], [], []
MOTION = [0]
LABELS = {"es": {"c14-joint": "cupón c14: unión cuerpo-base (anillo del cuerpo, anillo de la base, barra de casquillos, pasador Ø4)"},
          "en": {"c14-joint": "coupon c14: body-base joint (body ring, base ring, socket bar, Ø4 test pin)"}}


def poses(t):
    return {}
