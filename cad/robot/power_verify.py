"""Power parts' cad_verify spec, merged into verify.py by interior_verify.py (plan.json: cell-holder, cell-lid, ag13-cells,
ss12d00-switch, leds, jst-xh; contacts and the holder M3 as hardware). Nothing here moves: no poses_interior.
Entries naming a drive part (motor-u, journal-cap) are added only when drive_verify.py exists."""
import os, sys, importlib.util
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
from cad import fits
from cad_verify import tool
import power as PW

DRIVE = importlib.util.find_spec("drive_verify") is not None
HW = {"ag13-cells": "6 x pila AG13 / LR44", "cell-springs": "3 x muelle conico 7 mm", "nickel-strip": "tira de niquel 0.3",
      "holder-screw": "M3×10 Allen", "ss12d00-switch": "interruptor SS12D00G3", "leds": "2 x LED 5 mm + resistencia",
      "jst-xh": "JST-XH 3 pines (pareja)"}
HW_EN = {"ag13-cells": "6 x AG13 / LR44 cell", "cell-springs": "3 x conical spring 7 mm", "nickel-strip": "nickel strip 0.3",
         "holder-screw": "M3×10 socket head", "ss12d00-switch": "SS12D00G3 switch", "leds": "2 x 5 mm LED + resistor",
         "jst-xh": "JST-XH 3-pin (pair)"}          # the English kit (tools/workshop_kit.py --lang en)
# the manual's hardware table (tools/workshop_kit.py): rows [count, name] per language, summed over parts with the same name (hardware.md names)
HW_ROWS = {"ag13-cells": {"en": [[6, "AG13 / LR44 cell"]], "es": [[6, "pila AG13 / LR44"]]},
           "cell-springs": {"en": [[3, "conical spring 7 mm"]], "es": [[3, "muelle cónico de 7 mm"]]},
           "nickel-strip": {"en": [[1, "nickel strip 0.3 × 5 × 37 mm"]], "es": [[1, "tira de níquel de 0,3 × 5 × 37 mm"]]},
           "holder-screw": {"en": [[1, "M3×10 socket head screw (ISO 4762)"]], "es": [[1, "tornillo M3×10 de cabeza cilíndrica con hueco hexagonal (ISO 4762)"]]},
           "ss12d00-switch": {"en": [[1, "slide switch SS12D00 (SPDT, 3 mm lever)"]], "es": [[1, "interruptor deslizante SS12D00 (SPDT, palanca de 3 mm)"]]},
           "leds": {"en": [[2, "5 mm LED"], [2, "resistor 100–220 Ω, ¼ W"]], "es": [[2, "LED de 5 mm"], [2, "resistencia de 100–220 Ω, ¼ W"]]},
           "jst-xh": {"en": [[1, "JST-XH 3-pin pair with leads"]], "es": [[1, "pareja de conectores JST-XH de 3 pines con cables"]]}}
GLUED = ("leds", "jst-xh", "ss12d00-switch")          # held by a drop of glue (Morante 2026-11-23: lax on small non-critical fits): not retention-checked
PARTS = {"cell-holder": {"stl": "out/cell-holder.stl"}, "cell-lid": {"stl": "out/cell-lid.stl"},
         **{n: {"stl": f"out/{n}.stl", "hardware": True, "label": l, "label_en": HW_EN[n], "hw": HW_ROWS[n], **({"fixed": True} if n in GLUED else {})} for n, l in HW.items()}}
PAIR_GAP = {("ag13-cells", "cell-holder"): fits.STEEL.side - 0.01, ("cell-holder", "cell-springs"): fits.STEEL.side - 0.01,
            ("ag13-cells", "cell-lid"): fits.STEEL.side - 0.01,
            ("cell-holder", "nickel-strip"): fits.STEEL.side - 0.01, ("holder-screw", "journal-cap"): fits.STEEL.side - 0.01, ("cell-lid", "nickel-strip"): fits.STEEL.side - 0.01}   # bought parts in printed seats: STEEL a side is the design gap

RETAIN = {"cell-holder": {"spin": None, "slide": None, "play": 0.6},     # M3 through the tab into ear 2, post on the journal-cap (F)
          "cell-lid": {"spin": None, "slide": None, "play": 0.6},        # 4 snap lips (LOCATOR 0.2 a side), key in the back notch
          "ag13-cells": {"spin": [0, 1, 0], "slide": None, "play": 0.6},  # cradle (STEEL), lid, spring vs strip; free to spin on their axis
          "cell-springs": {"spin": [0, 1, 0], "slide": None, "play": 0.6},    # between the front wall and the cells
          "nickel-strip": {"spin": None, "slide": None, "play": 0.6},    # between the cells and the back wall
          "holder-screw": {"spin": [0, 0, 1], "slide": [0, 0, 1], "play": 0.6},   # threaded into drive block 2 / ear 2
          "ss12d00-switch": {"spin": None, "slide": None, "play": 0.6},  # lever slot + keeper in the body; glued (Morante 2026-11-23)
          "leds": {"spin": None, "slide": None, "play": 0.6},            # dome on the bore mouth (+y keeper: open decision)
          "jst-xh": {"spin": None, "slide": None, "play": 1.0}}          # on the lid, hangs on its wires (open decision)
ALLOWED_CONTACT = {("cell-lid", "cell-holder"): "lid plate rests on the wall tops; lips snap in the grooves (PRESS, coupon)",
                   ("cell-springs", "ag13-cells"): "spring pressed on the front cell (the contact)",
                   ("nickel-strip", "ag13-cells"): "strip on the back cells' + faces (the contact)",
                   ("holder-screw", "cell-holder"): "M3 head clamps the tab",
                   ("cell-lid", "jst-xh"): "the JST pair stands on the lid, glued (drop of glue)"}
JOINTS = {("cell-lid", "cell-holder"): {"fit": fits.PRESS, "why": "lid-on-holder: snap lips, LOCATOR 0.2 lips / 0.2 key (plan)"},
          ("ag13-cells", "cell-holder"): {"fit": fits.STEEL, "why": "cells in their cradles (bought part in a printed seat)"}}
if DRIVE:
    ALLOWED_CONTACT.update({("cell-holder", "motor-u"): "tab rests on the motor-u's ear 2 (plan holder-on-cap)",
                            ("cell-holder", "journal-cap"): "post on the cap top (plan holder-on-cap, F)",
                            ("holder-screw", "motor-u"): "M3 self-tapping into ear 2 (pilot 2.5, coupon c2)"})
    JOINTS[("holder-screw", "journal-cap")] = {"fit": fits.STEEL, "why": "M3 tip through the cap's hole"}

UP = [0, 0, 1]
import drive as _DR
_DY = _DR.UY1 + fits.NEIGHBOUR.side - (PW.HSYY - PW.TABHW) + 0.3         # tab's front edge clear of the U's +y wall
_DZ = 0.3                                                                   # tab 0.3 over ear 2, under the U floor (UZ0 - tab top 0.83)
HOLDER_PATH = [[0, 0, -30.0], [0, -_DY, 0], [0, 0, -_DZ]]   # lowered with its tab behind the U, slid toward -y under the U floor, set on ear 2
LED_UP, LED_IN = 20.0, 25.5    # the LEDs' way in: up into the bore's open underside (y -35..-18 at the eye's x), then -y along the bore to the seat
ASSEMBLY = [("cell-holder", HOLDER_PATH, {"step": 14, "note": "lowered with its tab behind the U, slid in under the U floor, set on ear 2 and the cap"}),
            ("holder-screw", UP, {"step": 14, "except": {"motor-u": "self-tapping M3 in its pilot Ø2.5 (plan m3-screws, assumed, coupon c2)"}}),   # M3 down through the tab and the U's key hole
            ("nickel-strip", UP, {"step": 19}),              # contact (wired) before the cells
            ("cell-springs", [[0, 0, -30.0], [0, -2.0, 0]], {"step": 19, "note": "dropped into the cradle, then pushed 2 mm into the front wall's socket (its top bridge is 0.2 over the cone)"}),
            ("ag13-cells", UP, {"step": 19}),                # + toward the strip
            ("cell-lid", UP, {"step": 20, "except": {"cell-holder": "the lid's snap lips flex into the holder's grooves (fits.PRESS, coupon c1)"}}),
            ("jst-xh", UP, {"step": 21}),
            ("leds", [[0, 0, LED_UP], [0, -LED_IN, 0]], {"step": 22, "bench": ["body"], "note": "bench, body upside down: each LED with its resistor dropped into the eye bore's open underside behind the eye (y -32..-20), then pushed forward along the bore until the flange stops on the seat tube (dome 2.5 out of the eye)"}),
            ("ss12d00-switch", [0, -1, 0], {"step": 23, "bench": ["body"], "note": "bench: lever out the back, in from the front against the keeper, a drop of glue (Morante 2026-11-23), before the body goes on"})]
ACCESS = [{"at": "holder-screw", "tool": tool("hex-key", [0, PW.HSYY, PW.BZ + PW.M3_HEAD_H], UP), "why": "2.5 mm hex key from above, through the U's key hole (motor not in yet)", "tool_en": "2.5 mm hex key", "tool_es": "llave Allen de 2,5 mm"},
          {"at": "nickel-strip", "tool": tool("finger", [0, PW.YBI - fits.STEEL.side - PW.STRIP_T / 2, PW.ZT - 0.25], UP, d=1.0, reach=30.0), "why": "tweezers tip (Ø1) on the strip's top edge, down into its slot", "tool_en": "tweezers", "tool_es": "pinzas"},
          {"at": "cell-springs", "tool": tool("finger", [0, PW.YFI + fits.STEEL.side + 3.0, PW.CZ + PW.SPR_R0], UP, d=3.0, reach=30.0), "why": "fingertip (Ø3) on the middle spring, pressed against the front wall"},
          {"at": "leds", "tool": tool("finger", [PW.led_axis(1)[0], PW.led_axis(1)[1] + PW.LED_H, PW.led_axis(1)[2]], [0, 1, 0], d=5.0, reach=30.0), "why": "fingertip on the LED's back, pushed forward into its bore"},
          {"at": "ss12d00-switch", "tool": tool("finger", [0, PW.SWY1 - PW.SW_BODY[1], PW.SWZ], [0, -1, 0], d=4.0, reach=15.0), "why": "fingertip on the switch body, pushed back until the lever stands out"},
          {"at": "ag13-cells", "tool": tool("finger", [0, PW.CYC, PW.ZT], UP, d=10.0, reach=30.0), "why": "cells pressed down against the spring"},
          {"at": "cell-lid", "tool": tool("finger", [0, PW.CY, PW.ZT + PW.LIDT], UP, reach=30.0), "why": "lid pressed shut; lifted by its back lips"},
          {"at": "jst-xh", "tool": tool("finger", [PW.CL.JX, PW.CL.JY, PW.JZ + PW.JST[2] / 2], UP, d=10.0, reach=30.0), "why": "latched by hand"}]
PRINT_ORIENT = {"cell-holder": np.array([[1.0, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]]),  # on its back wall: cradles, tab,
                                                                       # post and tongues print vertical, no support under the post
                "cell-lid": np.diag([1.0, -1.0, -1.0, 1.0])}           # plate on the bed, lips up (180 deg about x)
MARKS = {"cell-lid": "keyed: back lips over the back wall, key in the back notch (goes on one way)",
         "ag13-cells": "+ face toward the nickel strip (back); '+' engraved on the holder's back wall"}
LABELS = {"es": {"cell-holder": "portapilas", "cell-lid": "tapa del portapilas", "ag13-cells": "6 pilas de botón AG13", "cell-springs": "3 muelles cónicos",
                 "nickel-strip": "tira de níquel", "holder-screw": "tornillo del portapilas (M3×10 de cabeza cilíndrica)", "ss12d00-switch": "interruptor deslizante",
                 "leds": "2 LED con sus resistencias", "jst-xh": "conector JST-XH"},
          "en": {"cell-holder": "cell holder", "cell-lid": "cell lid", "ag13-cells": "6 AG13 button cells", "cell-springs": "3 conical springs",
                 "nickel-strip": "nickel strip", "holder-screw": "holder screw (M3×10 socket head)", "ss12d00-switch": "slide switch",
                 "leds": "2 LEDs with resistors", "jst-xh": "JST-XH connector"}}
# which end of each cell stack is +: the cells' + face goes toward the back wall, i.e. the nickel strip (MARKS["ag13-cells"], power.PLUS
# engraved on the holder's back wall); the springs on the front wall are the − bus. tools/figures.py wiring_diagram reads it.
WIRING = {"plus": "strip"}
MEASURE = [{"what": "cradle Ø (cell + 0.15 a side)", "point": [0, PW.CY, PW.CZ], "normal": [0, 1, 0],
            "from": [-PW.PD / 2, PW.CY, PW.CZ], "to": [PW.PD / 2, PW.CY, PW.CZ], "nominal": round(PW.PD, 2), "tol": 0.1, "tool": "caliper"},
           {"what": "tab hole Ø (M3 + STEEL)", "point": [0, PW.HSYY, PW.ZTB], "normal": [0, 0, 1],
            "from": [-PW.HOLE_R, PW.HSYY, PW.ZTB + 0.6], "to": [PW.HOLE_R, PW.HSYY, PW.ZTB + 0.6], "nominal": round(2 * PW.HOLE_R, 2), "tol": 0.1, "tool": "caliper"}]
