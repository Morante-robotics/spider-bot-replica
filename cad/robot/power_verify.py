"""Power parts' cad_verify spec, merged into verify.py by interior_verify.py (plan.json: cell-holder, cell-lid, ag13-cells,
ss12d00-switch, leds, jst-xh; contacts and the holder M3 as hardware). Nothing here moves: no poses_interior.
The holder stands on the spine's bridge and the rear cap (power.fixing)."""
import os, sys
import numpy as np
import trimesh
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
from cad import fits
from robotics_harness.cad.verify import tool
import power as PW

HW = {"ag13-cells": f"{PW.N_CELLS} x AG13 / LR44 cell", "cell-springs": "3 x conical spring 7 mm on a nickel strip", "nickel-strip": "nickel strip 0.3",
         "holder-screw": "M3×6 button head (ISO 7380)", "ss12d00-switch": "SS12D00G3 switch", "leds": "2 x 5 mm LED + resistor",
      "jst-xh": "JST-XH 3-pin (pair)"}
# the manual's hardware table (rh kit --manual): rows [count, name], summed over parts with the same name (hardware.md names)
HW_ROWS = {"ag13-cells": {"en": [[PW.N_CELLS, "AG13 / LR44 cell"]]},
           "cell-springs": {"en": [[3, "conical spring 7 mm"], [1, "nickel strip 0.3 × 5 × 37 mm"]]},
           "nickel-strip": {"en": [[1, "nickel strip 0.3 × 5 × 37 mm"]]},
           "holder-screw": {"en": [[1, "M3×6 button head screw (ISO 7380)"]]},
           "ss12d00-switch": {"en": [[1, "slide switch SS12D00 (SPDT, 3 mm lever)"]]},
           "leds": {"en": [[2, "5 mm LED"], [2, "resistor 100–220 Ω, ¼ W"]]},
           "jst-xh": {"en": [[1, "JST-XH 3-pin pair with leads"]]}}
GLUED = ("leds", "jst-xh", "ss12d00-switch")          # held by a drop of glue (Morante 2026-11-23: lax on small non-critical fits): not retention-checked
PARTS = {"cell-holder": {"stl": "out/cell-holder.stl"}, "cell-lid": {"stl": "out/cell-lid.stl"},
         **{n: {"stl": f"out/{n}.stl", "hardware": True, "label": l, "hw": HW_ROWS[n], **({"fixed": True} if n in GLUED else {})} for n, l in HW.items()}}
PAIR_GAP = {("ag13-cells", "cell-holder"): fits.STEEL.side - 0.01, ("cell-holder", "cell-springs"): fits.STEEL.side - 0.01,
            ("ag13-cells", "cell-lid"): fits.STEEL.side - 0.01,
            ("cell-holder", "nickel-strip"): fits.STEEL.side - 0.01, ("cell-lid", "nickel-strip"): fits.STEEL.side - 0.01}   # bought parts in printed seats: STEEL a side is the design gap

RETAIN = {"cell-holder": {"spin": None, "slide": None, "play": 0.6},     # M3 through the tab into the bridge, foot on the rear cap, its rib in the cap's groove
          "cell-lid": {"spin": None, "slide": None, "play": 0.6},        # 2 snap legs on the side walls (opened by pulling the two leg ends outward, never lifting the lid); in y between the front and back walls (LOCATOR)
          "ag13-cells": {"spin": [0, 1, 0], "slide": None, "play": 0.6},  # cradle (STEEL), lid, spring vs strip; free to spin on their axis
          "cell-springs": {"spin": [0, 1, 0], "slide": None, "play": 0.6},    # between the front wall and the cells; the lid's stays keep it down
          "nickel-strip": {"spin": None, "slide": None, "play": 0.6},    # between the cells and the back wall
          "holder-screw": {"spin": [0, 0, 1], "slide": [0, 0, 1], "play": 0.6},   # its thread in the bridge
          "ss12d00-switch": {"spin": None, "slide": None, "play": 0.6},  # lever slot + keeper in the body; glued (Morante 2026-11-23)
          "leds": {"spin": None, "slide": None, "play": 0.6},            # dome on the bore mouth (+y keeper: open decision)
          "jst-xh": {"spin": None, "slide": None, "play": 1.0}}          # on the lid, hangs on its wires (open decision)
ALLOWED_CONTACT = {("cell-lid", "cell-holder"): "lid plate rests on the side walls and the ribs; its legs hook under the ridges",
                   ("cell-springs", "ag13-cells"): "spring pressed on the front cell (the contact)",
                   ("nickel-strip", "ag13-cells"): "strip on the back cells' + faces (the contact)",
                   ("holder-screw", "cell-holder"): "M3 head clamps the tab",
                   ("cell-holder", "spine"): "tab on the bridge", ("cell-holder", "rear-cap"): "foot on the cap (its rib in the groove: the JOINTS row)",
                   ("holder-screw", "spine"): "self-tapping M3 in the bridge's pilot Ø2.8 (m3.PILOT_R)",
                   ("cell-lid", "jst-xh"): "the JST pair stands on the lid, glued (drop of glue)"}
JOINTS = {("cell-lid", "cell-holder"): {"fit": fits.PRESS, "why": "lid-on-holder: snap legs, LOCATOR 0.2 a side"},
          ("ag13-cells", "cell-holder"): {"fit": fits.STEEL, "why": "cells in their cradles (bought part in a printed seat)"},
          ("cell-holder", "rear-cap"): {"fit": fits.LOCATOR, "where": [[0, sum(PW.D["FOOT_Y"]) / 2, PW.D["CAP_TOP"] - PW.D["FOOT_RIB"][1] / 2], [6.0, 3.0, PW.D["FOOT_RIB"][1] - 0.2]], "why": "the foot's rib in the cap's groove"}}
UP = [0, 0, 1]
LED_UP, LED_IN = 20.0, 25.5    # the LEDs' way in: up into the bore's open underside (y -35..-18 at the eye's x), then -y along the bore to the seat
ASSEMBLY = [("cell-holder", UP, {"step": 14, "note": "straight down behind the motor: the foot's rib in the groove, the tab on the bridge"}),
            ("holder-screw", UP, {"step": 14, "except": {"spine": "self-tapping M3 in the bridge's pilot Ø2.8"}}),
            ("nickel-strip", UP, {"step": 19}),              # contact (wired) before the cells
            ("cell-springs", [[0, 0, -30.0], [0, -1.8, 0]], {"step": 19, "note": "dropped into the cradle, then pushed 1.8 mm forward against the front wall, a spring under each groove (soldered on their strip on the bench)"}),
            ("ag13-cells", UP, {"step": 19}),                # + toward the strip
            ("cell-lid", UP, {"step": 20, "except": {"cell-holder": "the lid's snap legs bend out over the holder's side ridges"}}),
            ("jst-xh", UP, {"step": 21}),
            ("leds", [[0, 0, LED_UP], [0, -LED_IN, 0]], {"step": 22, "bench": ["body"], "note": "bench, body upside down: each LED with its resistor dropped into the eye bore's open underside behind the eye (y -32..-20), then pushed forward along the bore until the flange stops on the seat tube (dome 2.5 out of the eye)"}),
            ("ss12d00-switch", [0, -1, 0], {"step": 23, "bench": ["body"], "note": "bench: lever out the back, in from the front against the keeper, a drop of glue (Morante 2026-11-23), before the body goes on"})]
def _nail(s):
    """a finger from outside (-y) at the lever's side s (+-1), lever at that end of its throw: nail tip (Ø2.5) from 1.8 short of the
    lever's tip, then the fingertip (Ø10) from the tip outwards."""
    x = s * (PW.SW_LEVER[0] / 2 + PW.ss12d00.THROW / 2 + 0.25 + 1.25); tip = PW.SWY1 + PW.SW_LEVER[1]
    return trimesh.boolean.union([tool("finger", [x, tip - 1.8, PW.SWZ], [0, 1, 0], d=2.5, reach=1.9),
                                  tool("finger", [x, tip, PW.SWZ], [0, 1, 0], d=10.0, reach=25.0)])
ACCESS = [{"at": "holder-screw", "tool": tool("hex-key", [PW.TX, PW.TY, PW.TABZ1 + PW.M3_HEAD_H], UP), "why": "2 mm hex key from above", "tool_en": "2 mm hex key"},
          {"at": "nickel-strip", "tool": tool("finger", [0, PW.YBI - fits.STEEL.side - PW.STRIP_T / 2, PW.ZT - 0.25], UP, d=1.0, reach=30.0), "why": "tweezers tip (Ø1) on the strip's top edge, down into its slot", "tool_en": "tweezers"},
          {"at": "cell-springs", "tool": tool("finger", [0, PW.YFI + fits.STEEL.side + 3.0, PW.CZ + PW.SPR_R0], UP, d=3.0, reach=30.0), "why": "fingertip (Ø3) on the middle spring, pressed against the front wall"},
          {"at": "leds", "tool": tool("finger", [PW.led_axis(1)[0], PW.led_axis(1)[1] + PW.LED_H, PW.led_axis(1)[2]], [0, 1, 0], d=5.0, reach=30.0), "why": "fingertip on the LED's back, pushed forward into its bore"},
          {"at": "ss12d00-switch", "tool": tool("finger", [0, PW.SWY1 - PW.SW_BODY[1], PW.SWZ], [0, -1, 0], d=4.0, reach=15.0), "why": "fingertip on the switch body, pushed back until the lever stands out"},
          *[{"at": "ss12d00-switch", "tool": _nail(s), "why": f"from outside: nail and fingertip beside the lever's {'+x' if s > 0 else '-x'} end of throw"} for s in (1, -1)],
          {"at": "ag13-cells", "tool": tool("finger", [0, PW.CYC, PW.ZT], UP, d=10.0, reach=30.0), "why": "cells pressed down against the spring"},
          {"at": "cell-lid", "tool": tool("finger", [0, PW.CY, PW.ZT + PW.LIDT], UP, d=12.0, reach=30.0), "why": "lid pressed shut; to open, pull the two leg ends outward (under the floor), never lift the lid"},
          {"at": "jst-xh", "tool": tool("finger", [PW.CL.JX, PW.CL.JY, PW.JZ + PW.JST[2] / 2], UP, d=10.0, reach=30.0), "why": "latched by hand"}]
PRINT_ORIENT = {"cell-holder": np.eye(4),   # floor down, as print/README.md plates it: on its back the front wall's inner face prints over air and the tab bends across its layers
                "cell-lid": np.array([[1.0, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])}   # standing on its front edge (90 deg about x): the U profile lies in the layers, no support
MARKS = {"cell-lid": "legs and the two stays under the lid go to the front, over the springs (turned round it does not shut); to open, pull the two leg ends outward, never lift the lid",
         "ag13-cells": "+ face toward the nickel strip (back); '+' engraved on the holder's back wall"}
LABELS = {"en": {"cell-holder": "cell holder", "cell-lid": "cell lid", "ag13-cells": f"{PW.N_CELLS} AG13 button cells", "cell-springs": "3 conical springs on their nickel strip",
                 "nickel-strip": "nickel strip", "holder-screw": "holder screw (M3×6 button head)", "ss12d00-switch": "slide switch",
                 "leds": "2 LEDs with resistors", "jst-xh": "JST-XH connector"}}
# which end of each cell stack is +: the cells' + face goes toward the back wall, i.e. the nickel strip (MARKS["ag13-cells"], power.PLUS
# engraved on the holder's back wall); the springs, soldered on a strip on the front wall, are the − bus. rh figures' wiring diagram reads it.
WIRING = {"plus": "strip"}
MEASURE = [{"what": "cradle Ø (cell + 0.15 a side)", "point": [0, PW.CY, PW.CZ], "normal": [0, 1, 0],
            "from": [-PW.PD / 2, PW.CY, PW.CZ], "to": [PW.PD / 2, PW.CY, PW.CZ], "nominal": round(PW.PD, 2), "tol": 0.1, "tool": "caliper"},
           {"what": "tab hole Ø (M3 + STEEL)", "point": [PW.TX, PW.TY, PW.TABZ1], "normal": [0, 0, 1],
            "from": [PW.TX - PW.HOLE_R, PW.TY, PW.TABZ1], "to": [PW.TX + PW.HOLE_R, PW.TY, PW.TABZ1], "nominal": round(2 * PW.HOLE_R, 2), "tol": 0.1, "tool": "caliper"}]
