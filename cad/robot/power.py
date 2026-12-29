"""Power parts of cad/robot (plan.json): the 2S3P AG13 cell holder (3 columns of N_STACK cells; front tab
screwed on the spine's bridge, foot on the rear cap: fixing()), its snap lid, and the bought parts as hardware
from their datasheets: 6 x AG13, 3 conical springs soldered on a nickel strip (- bus), nickel strip (+), SS12D00 switch, two 5 mm LEDs + resistors, JST-XH.

    uv run python power.py [--part cell-holder] [--fine]

Every layout number is the plan's probe (layout.py, read by shells.CL), every clearance cad/fits.py; what the holder stands on is
drive.POWER_IFACE.
Robot frame, mm: x right, y back, z up.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ROOT, ROOT + "/cad", HERE):
    if p not in sys.path: sys.path.insert(0, p)
from build123d import Box, Cylinder, Cone, Sphere, Pos, Rot, Align, Compound, Polygon, extrude, Plane, Axis, chamfer
from cad import fits as F
from robotics_harness.cad import build as B
from cad.cots import m3, ag13, ss12d00, jst_xh, led5
import layout as FE
import shells as SH

CL, S, P, motion = SH.CL, FE.S, FE.P, FE.motion
OUT = SH.OUT
MIN = (Align.MIN, Align.MIN, Align.MIN)

# ---------------------------------------------------------------- drive interface: what the holder stands on
import drive as _DRV
D = _DRV.POWER_IFACE          # bridge top and TAB (its screw), the rear cap's top and foot place, the motor holder's rear face
K = SH.FE.K                                           # printed sizes set at S 0.70 grow with S
W = CL.W                                              # wall fits.WALL_MIN (loaded, rules 3.2)
# ---------------------------------------------------------------- cells, contacts (datasheets) and holder box (probe)
CELL_D, CELL_H = ag13.D, ag13.H                            # AG13 / LR44: Ø11.6 (IEC LR44 datasheet) x 5.5 (measured)
N_STACK = 2                                           # cells in series per column: 2 = 3 V, three columns in parallel (Morante 2026-12-28; 2026-12-27 to 28 it was 3 = 4.5 V)
CZ = CL.PZ                                            # cells' axis height (PZ 31)
PD = CELL_D + 2 * F.STEEL.side + 0.03                 # cradle Ø: cell + STEEL a side (bought part in printed seat); 0.03: the coarse mesh's facets cut 0.012 into it
PITCH = PD + 0.8 * K                                      # 3 stacks side by side, 0.8 rib (two lines) between cradles
SPR = CL.SPR                                          # spring between strips STEEL off their walls, 2.5: real room 2.8 (the old holder's 1.8 needs a shoehorn for the cells: Morante, 2026-12-29)
SPR_R0, SPR_R1 = 3.5, 2.0                             # conical spring Ø7 base on the wall -> Ø4 on the cell (to buy)
STRIP_T = 0.3                                         # nickel strip 0.3 thick (to buy, probe)
L_IN = N_STACK * CELL_H + SPR + 2 * STRIP_T + 2 * F.STEEL.side  # inner length along y: a strip at each end
SPR_ROOM = tuple(L_IN - 2 * STRIP_T - N_STACK * h for h in (ag13.H, ag13.H_MIN))  # real room, strips flat on their walls, tallest / shortest cells: 2.8 to 3.8
HX = 1.5 * PITCH - 0.4 * K + W; HY = L_IN / 2 + W         # outer half sizes (probe hx, hy)
Z0 = CZ - PD / 2 - W                                  # floor underside
ZT = CZ + PD / 2                                      # wall top = lid underside (cells' top + STEEL)
YB = D["FOOT_Y"][1]                                   # back outer face, over the end of the foot on the rear cap's last bar. Anywhere from here to 3 mm
YF = YB - 2 * HY; CY = YF + HY                        # forward box, lid and legs stay 6 or more from body, base and legs, seat and way on (2026-12-28)
assert YF >= D["HOLDER_Y1"] + F.WINDOW.side, "the cell box meets the motor holder"
YFI, YBI = YF + W, YB - W                             # inner faces
XS = (-PITCH, 0.0, PITCH)
CYC = YBI - F.STEEL.side - STRIP_T - N_STACK * CELL_H / 2   # cells' stack centre: pushed by the spring against the strip
NSX = HX - W - F.STEEL.side                           # strip half-width: inside the holder's side walls, STEEL a side (the probe's CL.NSX 18.5 x 1.43 overran the walls)
SUPPLY_V = N_STACK * ag13.VOLTS                       # 3 V, behind the cells' own resistance (fresh, middle of the datasheet's range)
SUPPLY_OHMS = N_STACK * sum(ag13.OHMS) / 2 / len(XS)  # all the columns full
N_CELLS = N_STACK * len(XS)
# ---------------------------------------------------------------- fixing: a tab over the spine's bridge (M3 x 6 down) and a foot with a rib in the rear cap's groove
TX, TY = D["TAB"]; ZTB = D["BRIDGE_TOP"]; TABZ1 = ZTB + W                       # screw; tab on the bridge
M3_D, M3_HEAD_D, M3_HEAD_H = m3.D, m3.BUTTON_HEAD_D, m3.BUTTON_HEAD_H           # ISO 7380 button head, 2 mm key
M3_L = m3.M3X6; HOLE_R = m3.HOLE_R
TAB_X = (-D["HALF_X"] + 0.3, TX + HOLE_R + W); TAB_Y0 = TY - HOLE_R - W
STEM_T = 1.0                                          # the stem up to the tab bends across the layers: 3.0 thick (2.0 was 1.5 times the cap's ear that broke; review 2026-12-29),
STEM_G = YF - D["HOLDER_Y1"] - F.WINDOW.side           # and a gusset under the tab, as deep as the motor holder leaves room
MARK_W, MARK_D = 1.6, 0.8                             # a groove in the front wall over each spring's place: a mark, nothing stands proud (Morante 2026-12-27: the
MARK_Z0 = CZ + 3.1                                    # springs are soldered on the strip, the rings were in the way); seen above the strip, up to the wall top
STOP_D = F.STEEL.side + STRIP_T + 1.4                 # step at the bottom of each cradle, under strip and spring: a cell's rim (+) stays 1.4 off the - bus
STOP_Z1 = CZ - 4.3                                    # its top: 0.8 under the spring's base
BUS_H = 5.5                                           # - bus: nickel strip on the front wall, centred on the cells' axis, the springs soldered on it
BUS_HZ = BUS_H / 2 + F.STEEL.side                     # half-height of its channel (through the cradle ribs)
RIB_Y0 = YFI + 2.6                                    # ribs start here: the bus with its springs drops in front of them
RIB_Y1 = YBI - F.STEEL.side - STRIP_T - 0.45          # ribs end here: the + strip drops behind them
RIB_CUT_Z = CZ + 3.0                                  # cells out: between their ends the ribs stop here, a fingertip gets beside a cell
RIB_END0, RIB_END1 = 2.5, 3.25                        # full-height rib ends kept, front / back (they block a turned-round lid)
WIRE_W, WIRE_D = 2.0, 1.5                             # wire slots in the wall tops (- bus front, + strip back), m3
WIRE_X = (10.5, 0.0)                                  # their x: the front one beside the tab, between a stay of the lid and a spring's groove
# ---------------------------------------------------------------- lid: plate between the raised front and back walls (they hold it in y), one wide snap leg
# down each SIDE wall (there the body leaves room), hooked under a ridge. The four 1.1 x 3.1 x 5 lips printed standing broke twice (Morante 2026-12-27): they
# bent across the layers. The lid is one U profile printed standing on its front edge: the legs bend along the layers.
LIDT = CL.LIDT                                        # lid plate, WALL_MIN
ZW = ZT + LIDT                                        # front and back wall tops: flush with the lid
JZ = ZT + LIDT + 11.5 / 2                             # JST pair stands on the lid (probe CL.JZ 43.5 put it 0.4 into the lid)
LIP_T, LIP_W = 2.0, 10.0                              # snap leg: thickness (it was 1.1), width along y (3.1)
HOOK = 0.5                                            # engagement; the leg bends out this much
RIDGE = HOOK + F.LOCATOR.side                         # ridge proud of the side wall, and the leg's bump proud of the leg
FLAT = 0.4                                            # their flat tips
LEAD = 2 * RIDGE                                      # shallow flank that meets first when the lid goes down (half the push of a 45 deg one); the flank that holds is 45 deg
LIP_X0 = HX + RIDGE + F.LOCATOR.side                  # leg's inner face
LIP_Z0 = Z0 - 3.0                                     # leg's end, under the floor: the lid opens by pulling the two ends outward, never by lifting it
BUMP_Z = Z0 + 0.2 + LEAD + FLAT / 2                   # centre of the bump's flat (the snap's place, not tied to the leg's end)
RIDGE_Z = BUMP_Z + FLAT + RIDGE + 0.1                 # centre of the ridge's flat: the 45 deg flanks 0.3 apart vertically when shut
LIP_L = ZT - BUMP_Z                                   # lever, plate to bump
EPS_SNAP = 1.5 * LIP_T * HOOK / LIP_L ** 2            # y = eps L^2 / (1.5 t)
PULL = 1.2                                            # the leg's end flares out: a fingertip pulls it outward (its edge 1.0 high)
BED_CH = 0.4                                          # chamfer round the lid's bed face (its front edge): the first layer's flare
GUSSET = 0.6                                          # 45 deg fillet in the corner leg / plate
LID_Y0, LID_Y1 = YFI + F.LOCATOR.side, YBI - F.LOCATOR.side
STAY_W, STAY_T, STAY_GAP = 4.0, 1.4, 0.3              # two stays under the lid's front edge, between the columns: they keep the spring strip down (nothing else
                                                      # does since the rings went). Turned round they meet the + strip: the lid shuts one way only
PLUS, PLUS_T, PLUS_D = 3.0 * K, 0.8 * K, 0.4 * K                  # '+' engraved on the back wall's outer face (wall left 0.8)

def prism_y(pts, y0, y1):
    """polygon of (x, z) points extruded along y, y0..y1."""
    return extrude(Plane(origin=(0, y0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon(*pts, align=None), amount=y1 - y0, dir=(0, 1, 0))

def fixing(b):
    """The holder's fixing, all of it: the front wall raised to a tab over the spine's bridge, and a foot under the back wall on the rear
    cap, its rib in the cap's groove (LOCATOR a side): the screw holds it down and in y, the rib and the screw in x."""
    x0, x1 = TAB_X; rw, rd = D["FOOT_RIB"]; f0, f1 = D["FOOT_Y"]; hx, zc = D["HALF_X"], D["CAP_TOP"]
    b += Pos(x0, YF, ZT - 1) * Box(x1 - x0, W, TABZ1 - ZT + 1, align=MIN)                       # front wall up
    b += Pos(x0, TAB_Y0, ZTB) * Box(x1 - x0, YF + W - TAB_Y0, W, align=MIN)                     # tab
    g = extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * Polygon((YF + 0.01, ZT - 5), (YF - STEM_T, ZT - 5 + STEM_T), (YF - STEM_T, ZTB - STEM_G + STEM_T),
                                                                                       (YF - STEM_G, ZTB), (YF - STEM_G, ZTB + 0.01), (YF + 0.01, ZTB + 0.01), align=None), amount=x1 - x0, dir=(1, 0, 0))
    b += g                                                                                      # stem thicker in front, 45 deg gusset under the tab
    b -= Pos(TX, TY, ZTB - 1) * Cylinder(HOLE_R, W + 2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b += Pos(-hx, f0, zc) * Box(2 * hx, f1 - f0, Z0 - zc + 0.01, align=MIN) + Pos(-rw, f0, zc - rd) * Box(2 * rw, f1 - f0, rd + 0.01, align=MIN)
    return b

def holder():
    b = Pos(-HX, YF, Z0) * Box(2 * HX, 2 * HY, ZT - Z0, align=MIN)
    b -= Pos(-HX + W, YFI, CZ) * Box(2 * (HX - W), 2 * (HY - W), ZT - CZ + 1, align=MIN)            # open top
    for x in XS:                                                                                      # cradles
        b -= Pos(x, YFI, CZ) * Rot(-90, 0, 0) * Cylinder(PD / 2, YBI - YFI, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for x in (-PITCH / 2, PITCH / 2):                 # ribs between the columns up to the wall tops: a cell cannot lean on its neighbour
        rib = Pos(x - PITCH / 2, RIB_Y0, CZ - 0.01) * Box(PITCH, RIB_Y1 - RIB_Y0, ZT - CZ + 0.01, align=MIN)
        for xc in (x - PITCH / 2, x + PITCH / 2):
            rib -= Pos(xc - PD / 2 - 0.02, RIB_Y0 - 1, CZ - 1) * Box(PD + 0.04, RIB_Y1 - RIB_Y0 + 2, ZT - CZ + 2, align=MIN)
        rib -= Pos(x - PITCH / 2, RIB_Y0 + RIB_END0, RIB_CUT_Z) * Box(PITCH, RIB_Y1 - RIB_END1 - RIB_Y0 - RIB_END0, ZT - RIB_CUT_Z + 1, align=MIN)
        b += rib
    b -= Pos(-NSX - F.STEEL.side, YFI, CZ - BUS_HZ) * Box(2 * (NSX + F.STEEL.side), RIB_Y0 - YFI, BUS_HZ + 1, align=MIN)   # - bus channel through the cradle ribs
    b = fixing(b)
    for y0 in (YF, YBI):                              # front and back walls up to the lid's top: they hold the lid in y
        b += Pos(-HX, y0, ZT - 0.01) * Box(2 * HX, W, LIDT + 0.01, align=MIN)
    for x in XS:                                      # each spring's place: a groove in the front wall; the step under it keeps the cell off the bus
        b -= Pos(x - MARK_W / 2, YFI - MARK_D, MARK_Z0) * Box(MARK_W, MARK_D + 0.01, ZW - MARK_Z0 + 1, align=MIN)
        b += Pos(x, YFI - 0.01, CZ) * Rot(-90, 0, 0) * Cylinder(PD / 2 + 0.05, STOP_D + 0.01, align=(Align.CENTER, Align.CENTER, Align.MIN)) \
            - Pos(x - PD, YFI - 1, STOP_Z1) * Box(2 * PD, STOP_D + 2, 2 * PD, align=MIN)
    # wire slots in the wall tops: - bus lead (front), + strip lead (back)
    for x0, y0 in zip(WIRE_X, (YF - 0.5, YBI - 0.5)):
        b -= Pos(x0 - WIRE_W / 2, y0, ZT - WIRE_D) * Box(WIRE_W, W + 1, WIRE_D + LIDT + 1, align=MIN)
    for sx in (1, -1):                                # ridges along the side walls, the lid's legs hook under them
        q = [(HX - 0.1, RIDGE_Z - FLAT / 2 - RIDGE), (HX, RIDGE_Z - FLAT / 2 - RIDGE), (HX + RIDGE, RIDGE_Z - FLAT / 2),
             (HX + RIDGE, RIDGE_Z + FLAT / 2), (HX, RIDGE_Z + FLAT / 2 + LEAD), (HX - 0.1, RIDGE_Z + FLAT / 2 + LEAD)]
        b += prism_y([(sx * x, z) for x, z in q], YF, YB)
    for bx, bz in ((PLUS, PLUS_T), (PLUS_T, PLUS)):                                            # '+' mark: polarity
        b -= Pos(-bx / 2, YB - PLUS_D, CZ - bz / 2) * Box(bx, PLUS_D + 0.5, bz, align=MIN)
    assert len(b.solids()) == 1 and b.is_valid, f"cell-holder: {len(b.solids())} solids"
    return b

def lid():
    xo = LIP_X0 + LIP_T
    l = Pos(-xo, LID_Y0, ZT) * Box(2 * xo, LID_Y1 - LID_Y0, LIDT, align=MIN)
    for sx in (1, -1):
        q = [(xo, ZT + 0.01), (xo, LIP_Z0 + 1 + PULL), (xo + PULL, LIP_Z0 + 1), (xo + PULL, LIP_Z0), (LIP_X0, LIP_Z0), (LIP_X0, BUMP_Z - FLAT / 2 - LEAD), (LIP_X0 - RIDGE, BUMP_Z - FLAT / 2),
             (LIP_X0 - RIDGE, BUMP_Z + FLAT / 2), (LIP_X0, BUMP_Z + FLAT / 2 + RIDGE), (LIP_X0, ZT - GUSSET), (LIP_X0 - GUSSET, ZT + 0.01)]
        l += prism_y([(sx * x, z) for x, z in q], LID_Y0, LID_Y0 + LIP_W)      # from the front edge: that is the bed when it prints
    for x in (-PITCH / 2, PITCH / 2):
        l += Pos(x - STAY_W / 2, LID_Y0, CZ + BUS_H / 2 + STAY_GAP) * Box(STAY_W, STAY_T, ZT - CZ - BUS_H / 2 - STAY_GAP + 0.01, align=MIN)
    l = chamfer(l.faces().filter_by(Axis.Y).group_by(Axis.Y)[0].edges(), BED_CH)      # the face at LID_Y0: on the bed
    assert len(l.solids()) == 1 and l.is_valid, f"cell-lid: {len(l.solids())} solids"
    return l

# ---------------------------------------------------------------- hardware (datasheets)
def cells():
    out = []
    for x in XS:                                      # each stack as one cylinder (two faces touching would not export watertight)
        out.append(Pos(x, CYC - N_STACK * CELL_H / 2, CZ) * Rot(-90, 0, 0) * Cylinder(CELL_D / 2, N_STACK * CELL_H, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    return Compound(out)

def springs():
    """the - bus, one piece made on the bench: the 3 springs soldered on a nickel strip that lies on the front wall."""
    y0 = YFI + F.STEEL.side
    b = Pos(-NSX, y0, CZ - BUS_H / 2) * Box(2 * NSX, STRIP_T, BUS_H, align=MIN)
    for x in XS:
        b += Pos(x, y0 + STRIP_T, CZ) * Rot(-90, 0, 0) * Cone(SPR_R0, SPR_R1, SPR, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return b

def strip():
    return Pos(-NSX, YBI - F.STEEL.side - STRIP_T, CZ + 0.2) * Box(2 * NSX, STRIP_T, ZT - 0.25 - CZ - 0.2, align=MIN)   # above the cradle ribs (z >= CZ), under the lid

def holder_screw():
    up = (Align.CENTER, Align.CENTER, Align.MIN)
    return Compound([Pos(TX, TY, TABZ1 - M3_L) * Cylinder(M3_D / 2, M3_L, align=up), Pos(TX, TY, TABZ1) * Cylinder(M3_HEAD_D / 2, M3_HEAD_H, align=up)])

# SS12D00G3 slide switch (datasheet): body 8.6 x 3.6 x 3.5, lever 1.5 x 1.5 x 3.0 proud; pins bendable (no volume)
SW_BODY, SW_LEVER = ss12d00.BODY, ss12d00.LEVER  # (x, y, z): y along the lever, out through the body's back wall
SWZ = CL.SWZ                                          # probe SWZ 22
SW_PROUD = 1.0                                        # lever tip stands out of the body's outer skin by this much (a thumb)
def _skin_y(z, ob):
    """body skin y at x 0 (robot frame), z: ob 'out' = outer skin (the control table's back meridian), 'in' = inner skin (probe rows)."""
    import numpy as np
    from scipy.interpolate import PchipInterpolator
    zj = z / S + motion.ORIGIN[2]
    if ob == "in": zs, R = FE.BODY_ROWS; yj = np.interp(zj, zs, R[:, 2])
    else: c = np.array(SH.BO.SKIN_CTRL, float); yj = PchipInterpolator(c[:, 0], c[:, 1:], axis=0)(zj)[2]
    return float((yj - motion.ORIGIN[1]) * S)
SWY_IN = _skin_y(SWZ, "in")                           # body inner back face at the switch (34.2)
# the lever's upper edge meets the sloped outer skin highest (skin leans back with z): tip = outer there + SW_PROUD, so the body
# of the switch sits SWY1 - SWY_IN deep in the wall (pocket in the wall, lever through the slot)
SWY1 = _skin_y(SWZ + SW_LEVER[2] / 2, "out") + SW_PROUD - SW_LEVER[1]
def switch():
    bx, by, bz = SW_BODY; lx, ly, lz = SW_LEVER
    return Compound([Pos(-bx / 2, SWY1 - by, SWZ - bz / 2) * Box(bx, by, bz, align=MIN),
                     Pos(-lx / 2, SWY1, SWZ - lz / 2) * Box(lx, ly, lz, align=MIN)])

# 5 mm LEDs (datasheet: Ø5 dome/body, flange Ø5.8 x 1, 8.6 overall) in the big eyes' bores (shells.led_pos, flange on the floor's
# back face LEDF behind the bore floor, dome forward in the bore); 1/4 W resistors Ø2.3 x 6.5 upright behind them (leads bendable, no volume)
LED_D, LED_FL_D, LED_FL_H, LED_H = led5.D, led5.FLANGE_D, led5.FLANGE_H, led5.H
RES_D, RES_L, RES_GAP = led5.RES_D, led5.RES_L, 2.0
RES_BORE_R = 8.2                                      # clear radius of the eye bore at y -49..-47.5 (section of body.stl 2026-12-15; 9.5 further back)
RES_Z0 = RES_BORE_R - 0.5 - F.LOCATOR.side - RES_L   # resistor's top 0.5 + LOCATOR inside the bore's clear radius (it stood in the wall); leads bent up, as the probe's RYO layout
BO = SH.BO
def led_axis(sx):
    x, y, z = SH.led_pos(sx)
    return x, SH.led_apex_y() - SH.LED_STICK, z      # dome tip: LED_STICK in front of the eye's apex, the flange's front face on the seat tube's back end
def leds():
    out = []
    for sx in (1, -1):
        x, tip, z = led_axis(sx)
        body = (Pos(x, tip + LED_D / 2, z) * Sphere(LED_D / 2)                        # dome + barrel + flange fused (rooted 0.01:
                + Pos(x, tip + LED_D / 2, z) * Rot(-90, 0, 0) * Cylinder(LED_D / 2, LED_H - LED_D / 2 - LED_FL_H + 0.01, align=(Align.CENTER, Align.CENTER, Align.MIN))
                + Pos(x, tip + LED_H - LED_FL_H, z) * Rot(-90, 0, 0) * Cylinder(LED_FL_D / 2, LED_FL_H, align=(Align.CENTER, Align.CENTER, Align.MIN)))
        out += [body, Pos(x, tip + LED_H + RES_GAP / 2 + RES_D / 2, z + RES_Z0) * Cylinder(RES_D / 2, RES_L, align=(Align.CENTER, Align.CENTER, Align.MIN))]   # upright up the block's back face, as the probe has it
    return Compound(out)

# JST-XH 3-pin mated pair (datasheet: housing 9.9 x 5.75, 2.5 pitch; mated height ~ 11.5 incl. plug), along x (probe JX/JY/JZ)
JST = jst_xh.SIZE
def jst():
    jx, jy, jz = JST
    return Pos(CL.JX - jx / 2, CL.JY - jy / 2, JZ - jz / 2) * Box(jx, jy, jz, align=MIN)

PARTS = {"cell-holder": holder, "cell-lid": lid}
HARDWARE = {"ag13-cells": cells, "cell-springs": springs, "nickel-strip": strip, "holder-screw": holder_screw,
            "ss12d00-switch": switch, "leds": leds, "jst-xh": jst}

def write_all(names=None, fine=False):
    for n in names or list(PARTS) + list(HARDWARE):
        sh = (PARTS.get(n) or HARDWARE[n])()
        B.export(n, sh, OUT, fine=fine)
        print(f"    {n}: {len(sh.solids())} solid(s), valid {sh.is_valid}, {sh.volume:.0f} mm3"
              + (f", {sh.volume * 1.24e-3:.1f} g PLA" if n in PARTS else ""), flush=True)

if __name__ == "__main__":
    a = B.part_args(__doc__, {**PARTS, **HARDWARE})
    write_all(a.part, a.fine)
    print(f"snap leg strain {EPS_SNAP * 100:.2f} %, box y {YF:.2f}..{YB:.2f}, foot on z {D['CAP_TOP']:.2f}, tab on z {ZTB:.2f}")
