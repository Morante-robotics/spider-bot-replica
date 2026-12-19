#!/usr/bin/env python3
"""Coupons for the S 1.0 robot (phase 3, local): every fit that is `assumed` in fits.py or never printed, cut from the
real constants of cad/robot (drive.py, shells.py) and cad/fits.py. One fit per coupon, 2-3 steps, step numbers
engraved (or edge notches where a face is too thin), flat, no support. Print table: README.md here / the report.

  c1-leg-snap     leg snap: crank pin groove + end-tube bead and slit (fits.PRESS), 3 bead radii
  c2-motor-seat   N20 in its U (fits.MOTOR_SEAT), 3 seats + a printed 12x10 stand-in
  c3-gear-tip     module-1.0 10T pair at the real centre distance in a pocket (fits.GEAR_TIP), 3 pockets
  c4-pilots       M3 self-tapping pilots at the real depths, 3 diameters (drive.M3_PILOT_R)
  c5-seats        ISO 7380 button-head seat hole and socket-head counterbore on the bed (STEEL, FIRST_LAYER)
  c6-marks        engraved numbers 1-4 at the real size, 3 depths (drive.MARK_DEPTH)
  c7-leg-turn     leg end tube turning on the crank pin (fits.TURN), 3 bores
  c8-neighbour    two parts side by side, 3 gaps (fits.NEIGHBOUR)
  c9-leg-window   leg neck in an open-top window, 3 widths (fits.LEG_OPEN / LEG_PATH)
  c10-dshaft      pinion D-bore on the motor's D-shaft (fits.DSHAFT), 3 bores
  c11-snap        body <-> base front snap: finger + hook on the base's rib (fits.PRESS), 3 rib depths
  c12-cell-lid    cell lid lip bump in the holder's groove (power.py, fits.PRESS), 3 bump heights

Frame: each part in its print position, z = 0 is the bed.
    ../../.venv/bin/python build.py [--part c1-leg-snap] [--fine]
"""
import os
import sys
import math

from build123d import Box, Cylinder, Pos, Rot, Plane, Polygon, extrude, Align, Compound, Axis, Text, FontStyle

HERE = os.path.dirname(os.path.abspath(__file__))
ROBOT = os.path.join(HERE, "..", "robot")
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, ROBOT)
import timebudget  # noqa: E402
from cad import common, fits as F  # noqa: E402
import shells as SH  # noqa: E402   (the robot's numbers: read, never copied)
import drive as D  # noqa: E402

OUT = os.path.join(HERE, "out")

# ---- numbers: every one imported or derived from the robot's code
W = F.WALL_MIN                         # walls
M3_HOLE_R, M3_PILOT_R, IPR = D.M3_HOLE_R, D.M3_PILOT_R, D.IPR
LABEL_FS, LABEL_DEPTH = D.MARK_FS, 0.7                # engraved number: the robot's 3 mm digit; coupons use 0.7 deep (c6: 0.5 hardly readable); drive.MARK_DEPTH stays 0.5
STEP_TXT = "1234"

# c1 / c7: the crank pin and the leg's end tube (shells.py: groove, bead, slit; drive.crank: the pin)
PINR, WB1 = D.PINR, D.WB1
PIN_LEN = SH.PIN_X1 - WB1                              # pin from the web face to its tip
GX0, GX1 = SH.snap_groove(0)                           # groove span in robot |x| (leg 0 / crank 1)
FLOOR_X = SH.PIN_X1 + SH.PIN_TRIM                      # tube bore floor (the pin tip stands PIN_TRIM short of it)
MOUTH_ABOVE_WEB = 1.0                                  # tube mouth this far over the web face when pushed home
BORE_DEPTH = FLOOR_X - (WB1 + MOUTH_ABOVE_WEB)
BEAD_Z = BORE_DEPTH - (FLOOR_X - 0.5 * (GX0 + GX1))    # bead centre: on the groove centre when the pin tip is PIN_TRIM from the floor
BORE_R = SH.BORE_R[0]                                  # leg 0's designed bore (tilted-pin ellipse)
# v2 (batch 1: bead inner r 1.68 / 1.80 / 1.85 on pin r 2.14 = interference 0.29-0.46 a side, no tube snapped over the pin):
# the bead's inner r = PINR - interference, interference per side 0.20 / 0.15 / 0.10 (tube 1-3). The chosen step sets
# shells.snap_bead_r: set to PINR - 0.05 (tube 4, the step that snapped on, held and turned; fits.SNAP_PIN; coupon c1 v2, 2026-12-10).
SNAP_INTERF_STEPS = [0.20, 0.15, 0.10, 0.05]
BEAD_STEPS = [PINR - i for i in SNAP_INTERF_STEPS]
TURN_STEPS = [F.TURN.side - 0.10, F.TURN.side, F.TURN.side + 0.10]

PLATE_T = 2.0


def box(x0, y0, z0, x1, y1, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def cylz(x, y, r, z0, z1):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(r, z1 - z0)


def cylx(y, z, r, x0, x1):
    return Pos((x0 + x1) / 2, y, z) * Rot(0, 90, 0) * Cylinder(r, x1 - x0)


def digits(txt, x, y, ztop, depth=LABEL_DEPTH, fs=LABEL_FS):
    """cutter of an engraved number on a face with normal +z at height ztop (read from above), centred at x, y."""
    t = Text(txt, fs, font_style=FontStyle.BOLD, align=(Align.CENTER, Align.CENTER))
    t = extrude(t.faces(), depth + 0.5)
    return Pos(x, y, ztop - depth) * t


def bottom_digits(txt, x, y, depth=LABEL_DEPTH, fs=LABEL_FS):
    """cutter of an engraved number on the bed face (read from below, mirrored as the face is seen from below)."""
    t = Text(txt, fs, font_style=FontStyle.BOLD, align=(Align.CENTER, Align.CENTER))
    t = extrude(t.faces(), depth + 0.5)
    return Pos(x, y, depth) * Rot(180, 0, 0) * t


def compound(*solids):
    return Compound(children=list(solids))


# ---------------------------------------------------------------- c1 / c7: crank pin and end tube
# Printed as the plater prints the robot's legs and cranks: the pin and the tube axis HORIZONTAL (print +x), the tube on a flat
# foot (a block under the tube, as wide as the tube, so the wall stays WALL_MIN round the bore), slit up, no support in the bore.
# Built standing along z (as before), then turned: standing (x, y, z) -> print (y, z, x).
def _lay(shape, y, z):
    """standing solid -> lying along print x; its standing origin goes to print (0, y, z)."""
    return Pos(0, y, z) * (Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * shape)


WEB_HW = 6.0                                           # pin web half-width (print y)
TUBE_R_OUT = PINR + max(TURN_STEPS) + W                # widest tube's outer r (pitch of the row)
TUBE_Y0 = WEB_HW + 1.5 + TUBE_R_OUT                    # first tube's axis (print y)
TUBE_PITCH = 2 * TUBE_R_OUT + 1.5


def _pin():
    """the real crank pin (drive.crank): Ø(2 PINR) with the snap groove (neck SNAP_NECK_R), lying along print x from a web."""
    pin = cylz(0, 0, PINR, PLATE_T - 0.01, PLATE_T + PIN_LEN)
    g0, g1 = PLATE_T + GX0 - WB1, PLATE_T + GX1 - WB1
    pin = pin - (cylz(0, 0, PINR + 0.5, g0, g1) - cylz(0, 0, SH.SNAP_NECK_R, g0 - 0.01, g1 + 0.01))
    web = box(-WEB_HW, -PINR, 0, WEB_HW, PINR + 3.0, PLATE_T)          # standing on its edge; the pin's axis PINR over the bed
    return _lay(web + pin, 0, PINR)


def _tube(bore_r, rb, slit, label):
    """end tube, standing open end down (then lain by _lay): bore, closed end SNAP_WALL thick, wall WALL_MIN; with rb: the bead,
    the slit (+y = up when printed) and its 45 deg chamfers (SLIT_CHAMFER, as the leg). The foot (y < 0) is the flat it lies on."""
    r_out = bore_r + W
    length = BORE_DEPTH + SH.SNAP_WALL
    tube = cylz(0, 0, r_out, 0, length) + box(-r_out, -r_out, 0, r_out, 0, length)
    bore = cylz(0, 0, bore_r, -0.01, BORE_DEPTH)
    if rb is not None:
        ring = cylz(0, 0, bore_r + 0.4, BEAD_Z - SH.SNAP_BW / 2, BEAD_Z + SH.SNAP_BW / 2) - \
            cylz(0, 0, rb, BEAD_Z - SH.SNAP_BW / 2 - 0.01, BEAD_Z + SH.SNAP_BW / 2 + 0.01)
        bore = bore - ring
    tube = tube - bore
    if slit:
        zs1 = BORE_DEPTH + SH.SLIT_END
        tube = tube - box(-SH.SNAP_SLIT / 2, 0, -0.01, SH.SNAP_SLIT / 2, r_out + 1, zs1)
        h, c = SH.SNAP_SLIT / 2, SH.SLIT_CHAMFER
        ye = math.sqrt(r_out ** 2 - h ** 2)
        vee = Plane(origin=(0, 0, -0.01), x_dir=(1, 0, 0), z_dir=(0, 0, 1)) * Polygon(
            (-h - c, ye + 1.0), (-h - c, ye - 0.0 + 0.0), (-h, ye - c), (h, ye - c), (h + c, ye), (h + c, ye + 1.0), align=None)
        tube = tube - extrude(vee, amount=zs1 + 0.01)
    return tube - digits(label, 0, 0, length)


def _tube_row(specs):
    return [_lay(_tube(*sp, str(i + 1)), TUBE_Y0 + i * TUBE_PITCH, sp[0] + W) for i, sp in enumerate(specs)]


def c1_leg_snap():
    return compound(_pin(), *_tube_row([(BORE_R, rb, True) for rb in BEAD_STEPS]))


def c7_leg_turn():
    return compound(_pin(), *_tube_row([(PINR + s, None, False) for s in TURN_STEPS]))


# ---------------------------------------------------------------- c2: N20 in its U
MOTOR_STEPS = [F.MOTOR_SEAT.side - 0.10, F.MOTOR_SEAT.side, F.MOTOR_SEAT.side + 0.10]
U_LEN = 8.0                                            # channel length (printed standing: the robot's U rises along +x)


def _u(s, label):
    w, h = D.N20_W + 2 * s, D.N20_H + 2 * s
    ow, oh = w + 2 * D.DU_W, h + D.DU_W
    u = box(-ow / 2, 0, 0, ow / 2, oh, U_LEN) - box(-w / 2, D.DU_W, -0.01, w / 2, oh + 0.01, U_LEN + 0.01)
    t = Text(label, LABEL_FS, font_style=FontStyle.BOLD, align=(Align.CENTER, Align.CENTER))
    t = extrude(t.faces(), LABEL_DEPTH + 0.5)               # engraved on the floor's outer face (normal -y)
    return u - Pos(0, LABEL_DEPTH, U_LEN / 2) * Rot(90, 0, 0) * t


def c2_motor_seat():
    parts, x = [], 0.0
    for i, s in enumerate(MOTOR_STEPS):
        ow = D.N20_W + 2 * s + 2 * D.DU_W
        parts.append(Pos(x + ow / 2, 0, 0) * _u(s, str(i + 1)))
        x += ow + 4
    parts.append(box(x, 0, 0, x + D.N20_W, D.N20_H, U_LEN))       # stand-in at the motor's catalogue section (the real one is to be measured)
    return compound(*parts)


# ---------------------------------------------------------------- c3: gear pair in its pocket
GEAR_N = D.ZT
GEAR_CC = D.cc(D.ZT, D.ZI[0])                          # crank gear <-> idler 1 centre distance with backlash
TIP_STEPS = [0.25, F.GEAR_TIP.side, 0.50]              # 0.25 = the bare minimum the fit derives (datasheet), 0.5 = chassis rev 4 (before)
TIP_PITCH = 2 * (D.rt(GEAR_N) + max(TIP_STEPS) + W) + 1.5
PLATE3_T = 3.0


def _gear_solid(teeth, phase, cx, cy, z0, h, bore_r):
    c, s = math.cos(phase), math.sin(phase)
    pts = [(cx + u * c - v * s, cy + u * s + v * c) for u, v in D.gear_profile(teeth)]
    g = extrude(Plane(origin=(0, 0, z0)) * Polygon(*pts, align=None), amount=h)
    return g - cylz(cx, cy, bore_r, z0 - 0.01, z0 + h + 0.01)


def c3_gear_tip():
    ph_b = D._mate(GEAR_N, (0, 0), 0.0, GEAR_N, (GEAR_CC, 0))
    r_in = lambda s: D.rt(GEAR_N) + s
    x0, x1 = -(r_in(max(TIP_STEPS)) + W + 3.5), GEAR_CC + r_in(max(TIP_STEPS)) + W
    y1 = (len(TIP_STEPS) - 1) * TIP_PITCH + r_in(max(TIP_STEPS)) + W
    plate = box(x0, -(r_in(max(TIP_STEPS)) + W), 0, x1, y1, PLATE3_T)
    walls, cavs = [], []
    for k, s in enumerate(TIP_STEPS):
        y = k * TIP_PITCH
        for cx in (0.0, GEAR_CC):
            walls.append(cylz(cx, y, r_in(s) + W, PLATE3_T - 0.01, PLATE3_T + D.GW))
            cavs.append(cylz(cx, y, r_in(s), PLATE3_T, PLATE3_T + D.GW + 0.1))
            plate = plate - cylz(cx, y, M3_PILOT_R, PLATE3_T - 2.5, PLATE3_T + 0.01)
        plate = plate - digits(str(k + 1), x0 + 1.75, y, PLATE3_T)
    body = plate
    for wl in walls:
        body = body + wl
    for cv in cavs:
        body = body - cv
    for k in range(len(TIP_STEPS)):                                       # (pilots again: the walls closed the cavities' floors above them)
        for cx in (0.0, GEAR_CC):
            body = body - cylz(cx, k * TIP_PITCH, M3_PILOT_R, PLATE3_T - 2.5, PLATE3_T + 0.01)
    gx = x1 + 3 + D.rt(GEAR_N)
    ga = _gear_solid(GEAR_N, 0.0, gx, 0, 0, D.GW, IPR + F.STEEL.side)
    gb = _gear_solid(GEAR_N, ph_b, gx + 2 * D.rt(GEAR_N) + 2, 0, 0, D.GW, IPR + F.STEEL.side)
    return compound(body, ga, gb)


# ---------------------------------------------------------------- c4: M3 pilots
PILOT_R_STEPS = [M3_PILOT_R - 0.05, M3_PILOT_R, M3_PILOT_R + 0.05]
DEPTH_KEEL = D.KEEL_LEN - D.KEEL_BOSS_T + D.KEEL_PILOT_OVER      # keel M3 x 5: 3 in the pilot + 0.2 over the tip
DEPTH_TP = 4.0                                                    # transfer-pin M3 x 16: 4.0 of thread in the web + boss (drive.TP_L comment)
PITCH4 = 7.0


def c4_pilots():
    floor = W
    h = max(DEPTH_KEEL, DEPTH_TP) + floor
    blk = box(-PITCH4 * 1.5, -PITCH4 * 1.5, 0, PITCH4 * 1.5, PITCH4 * 1.5, h)
    for j, r in enumerate(PILOT_R_STEPS):
        x = (j - 1) * PITCH4
        blk = blk - cylz(x, PITCH4, r, h - DEPTH_KEEL, h + 0.01) - cylz(x, 0, r, h - DEPTH_TP, h + 0.01)
        blk = blk - digits(str(j + 1), x, -PITCH4, h)
    # axle pilots: through the spine wall (WALL_MIN thick), printed on edge so the hole is horizontal like the spine's
    wall = box(PITCH4 * 2.4, -PITCH4 * 1.5, 0, PITCH4 * 2.4 + W, PITCH4 * 1.5, 11.0)
    for j, r in enumerate(PILOT_R_STEPS):
        wall = wall - Pos(PITCH4 * 2.4 + W / 2, (j - 1) * PITCH4, 6.0) * Rot(0, 90, 0) * Cylinder(r, W + 0.2)
    return compound(blk, wall)


# ---------------------------------------------------------------- c5: screw-head seats
SEAT_STEPS = [F.STEEL.side - 0.10, F.STEEL.side, F.STEEL.side + 0.10]        # added to the shank / head radius


def c5_seats():
    plate = box(0, -5, 0, 32, 5, W)                                    # button head: M3 hole through a WALL_MIN plate, head Ø5.7 bears on the face
    for j, s in enumerate(SEAT_STEPS):
        plate = plate - cylz(6 + 10 * j, 0, IPR + s, -0.01, W + 0.01)
    blk = box(0, 12, 0, 32, 24, D.M3_HEAD_H + D.KEEL_BOSS_T)           # socket head: counterbore opens on the bed, floor KEEL_BOSS_T
    for j, s in enumerate(SEAT_STEPS):
        x = 6 + 10 * j
        blk = blk - cylz(x, 18, D.M3_HEAD_R + s, -0.01, D.M3_HEAD_H) - cylz(x, 18, M3_HOLE_R, 0, D.M3_HEAD_H + D.KEEL_BOSS_T + 0.01)
    for j in range(3):
        plate = plate - digits(str(j + 1), 6 + 10 * j, 3.0, W, depth=0.4, fs=LABEL_FS * 0.5)
    return compound(plate, blk)


# ---------------------------------------------------------------- c6: engraved numbers
MARK_STEPS = [D.MARK_DEPTH - 0.2, D.MARK_DEPTH, D.MARK_DEPTH + 0.2]
TILE_T = max(MARK_STEPS) + W


def c6_marks():
    tiles = []
    for j, d in enumerate(MARK_STEPS):
        y = j * 11.0
        t = box(0, y, 0, 24, y + 9, TILE_T)
        for k in range(j + 1):                                          # step number: j+1 notches on the left edge
            t = t - box(-0.01, y + 1.5 + 2.2 * k, TILE_T - 1.0, 1.0, y + 2.7 + 2.2 * k, TILE_T + 0.01)
        t = t - digits("1234", 12.5, y + 4.5, TILE_T, depth=d)
        tiles.append(t)
    return compound(*tiles)


# ---------------------------------------------------------------- c8: neighbours
NEIGH_STEPS = [0.05, F.NEIGHBOUR.side, 0.15]


def c8_neighbour():
    out = []
    for j, g in enumerate(NEIGH_STEPS):
        y = j * 12.0
        a, b = box(0, y, 0, 10, y + 8, 4), box(10 + g, y, 0, 20 + g, y + 8, 4)
        out += [a - digits(str(j + 1), 5, y + 4, 4, depth=0.4), b]
    return compound(*out)


# ---------------------------------------------------------------- c9: open-top window
WIN_STEPS = [F.LEG_PATH.side - 0.10, F.LEG_PATH.side, F.LEG_PATH.side + 0.10]   # the robot's value (0.5) in the middle: a «0.5 rubs» result has a step above it
BAR_W = 2 * W                                                          # stand-in for the leg's neck: a 4 mm strip


def c9_leg_window():
    ws = [BAR_W + 2 * s for s in WIN_STEPS]
    x0, blk = 0.0, None
    x1 = sum(ws) + 4 * W
    blk = box(0, 0, 0, x1, 10 + 4.5, 5)
    x = W
    for j, w in enumerate(ws):
        blk = blk - box(x, -0.01, -0.01, x + w, 10, 5.01) - digits(str(j + 1), x + w / 2, 12.2, 5, depth=0.4, fs=LABEL_FS * 0.9)
        x += w + W
    bar = box(x1 + 4, 0, 0, x1 + 4 + BAR_W, 10 - 0.5, 5 - 0.5)
    return compound(blk, bar)


# ---------------------------------------------------------------- c10: pinion D-bore on the D-shaft
DSHAFT_STEPS = [-0.10, F.DSHAFT.side, 0.10]


def c10_dshaft():
    out = []
    for j, ds in enumerate(DSHAFT_STEPS):
        cx = j * (2 * D.rt(D.ZP) + 3)
        g = _gear_solid(D.ZP, 0.0, cx, 0, 0, D.GW, 0.1)
        r = D.SHAFT_R + F.DSHAFT.side + ds
        bore = cylz(cx, 0, r, -0.01, D.GW + 0.01) - box(cx - r - 1, r - D.SHAFT_FLAT, -0.02, cx + r + 1, r + 1, D.GW + 0.02)
        g = g - bore - digits(str(j + 1), cx, -D.rp(D.ZP) * 0.45, D.GW, depth=0.4, fs=LABEL_FS * 0.8)
        out.append(g)
    return compound(*out)


# ---------------------------------------------------------------- c11: body <-> base front snap (finger + hook on the base's rib)
# Section of shells.snap_geometry (u = robot y from the base wall's inner face yw = 0, v = robot z), extruded along x. Three ribs
# on a wall piece (rib depth RIBD -0.2 / 0 / +0.2) and ONE finger piece (finger + hook + root block, shells.finger_root), each
# printed on its broad face (finger: its back face on the bed, hook up; wall: outer face on the bed, rib up).
RIB_STEPS = [SH.RIBD - 0.2, SH.RIBD, SH.RIBD + 0.2]
RIB_W = SH.SNW + 1.0                                   # the rib's x span (snap_geometry: SNW + 2 x 0.5)
YF11 = SH.RIBD + SH.SNG                                # finger's wall-side face (robot RIBD, not the step's)
GRIP_LEN, PIECE_GAP = 8.0, 3.5                        # hand grip length; clear space between the finger piece and the wall piece (v2: batch 1 fused them)
WT = max(SH.BASE_WALL, LABEL_DEPTH + 0.4)               # wall piece thickness: the robot's BASE_WALL 0.84 would leave 0.14 under a 0.7 digit; >= 0.4 under it
WALL_BELOW, WALL_ABOVE = 3.0, 5.0                      # wall piece: below the hook's foot SNZ / above it


def c11_snap():
    vh = WALL_BELOW + WALL_ABOVE
    pitch = RIB_W + 3.0
    wx = 3 * pitch + 2.0
    wall = box(-wx / 2, 0, 0, wx / 2, vh, WT)
    for j, d in enumerate(RIB_STEPS):
        cx = (j - 1) * pitch
        v0 = WALL_BELOW + 0.9                           # rib z SNZ + 0.9 .. + 1.9, rooted 0.6 in the wall
        wall = wall + _prism_x([(v0 + v, WT + u) for u, v in SH.rib_profile(d)], cx - RIB_W / 2, cx + RIB_W / 2)     # the base's rib section, chamfered end
        wall = wall - digits(str(j + 1), cx, 1.6, WT, fs=LABEL_FS)
    fl = SH.FING_Z1 - SH.SNZ                            # finger piece length (print y): hook foot to the root block's end
    fw = SH.SNW
    t, fin_in = SH.SNT, SH.FING_IN
    fing = box(-fw / 2, 0, 0, fw / 2, SH.FING_Z0 + 0.3 - SH.SNZ, t)
    hook = box(-fw / 2, 0, t - 0.01, fw / 2, 0.8, t + YF11 - F.WINDOW.side)       # y = SNZ .. SNZ + 0.8, hangs toward the wall (print up)
    block = box(-fw / 2, SH.FING_Z0 - SH.SNZ, 0, fw / 2, fl, t + fin_in)           # the root block, embedded in the body's wall
    grip = box(-fw / 2 - 3.0, fl - 0.01, 0, fw / 2 + 3.0, fl + GRIP_LEN, t + fin_in)     # handle for the hand (not a robot feature)
    finger = fing + hook + block + grip
    return compound(wall, Pos(0, -(fl + GRIP_LEN) - PIECE_GAP, 0) * finger)


# ---------------------------------------------------------------- c12: cell lid <-> cell-holder front wall (power.py lips)
import power as PW  # noqa: E402

LIP_STEPS = [PW.BUMP - 0.1, PW.BUMP, PW.BUMP + 0.1]    # bump proud of the lip: engagement 0.1 / 0.2 / 0.3 past the LOCATOR gap
WALL_V = PW.LIP_L + 4.0


def _prism_x(pts, x0, x1):
    """polygon in (print y, print z) extruded along x from x0 to x1."""
    # dir given: a clockwise polygon flips the face normal and the prism went to x0 - (x1 - x0) .. x0 (c12's bump stood
    # beside the lip, 2026-11-28)
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * Polygon(*pts, align=None), amount=x1 - x0, dir=(1, 0, 0))


# v3: a thin x-slice of the real holder and lid (power.py), y measured from the front wall's outer face YF. BOTH lips OUTSIDE their
# wall (grooves on the outer faces, each behind its local pad), bumps opposing (front +y, back -y): the lid is clamped between them,
# a 0.2 shift frees at most one. Nothing between the walls. The wall piece prints STANDING (grooves on vertical faces); lids flat.
Y_FI = PW.YFI - PW.YF                                  # front wall's inner face (= PW.W)
Y_BI, Y_B = PW.YBI - PW.YF, PW.YB - PW.YF              # back wall's inner / outer face
Y_FP, Y_BP = PW.YFP - PW.YF, PW.YBP - PW.YF            # outer faces at the pads (front -PAD, back Y_B + PAD)
WALL_H = PW.LIP_L + 3.0                                # wall height above the base plate (the robot's wall is taller)
SLICE_W = PW.LIP_W + 2 * F.LOCATOR.side + 2 * PW.PAD_M + 8.0   # x width of the wall piece
LID_W = PW.LIP_W + 4.0
YS = -Y_FP + PW.LIP_T + F.LOCATOR.side                 # shift of all y so the front lip's outer face is at 0 (print y >= 0)


def _lid_piece(bump, label):
    lw, lt = PW.LIP_W, PW.LIDT
    yf = YS + Y_FP - F.LOCATOR.side                        # front lip's wall-side face (lip spans yf - LIP_T .. yf, bump +y)
    yb = YS + Y_BP + F.LOCATOR.side                        # back lip's wall-side face (lip spans yb .. yb + LIP_T, bump -y)
    plate = box(-LID_W / 2, yf - PW.LIP_T, 0, LID_W / 2, yb + PW.LIP_T, lt)
    zc = lt + PW.LIP_L - 0.4 - PW.BUMP_H / 2           # bump centre: 0.4 + half under the lip's tip (power.zc, mirrored)
    hh = PW.BUMP_H / 2
    out = plate
    for y0, sgn, ylo in ((yf, +1, yf - PW.LIP_T), (yb, -1, yb)):
        out = out + box(-lw / 2, ylo, lt - 0.01, lw / 2, ylo + PW.LIP_T, lt + PW.LIP_L)
        yo = y0 - sgn * 0.1
        out = out + _prism_x([(yo, zc - hh), (y0, zc - hh), (y0 + sgn * bump, zc - hh + bump), (y0 + sgn * bump, zc + hh - bump), (y0, zc + hh), (yo, zc + hh)],
                             -lw / 2, lw / 2)
    return out - digits(label, 0, 0.5 * (yf + yb), lt, depth=0.4)


def c12_cell_lid():
    lw = PW.LIP_W + 2 * F.LOCATOR.side
    hw = SLICE_W / 2
    ztop = PW.W + WALL_H                                # wall top = lid underside when seated; base plate PW.W thick
    yf0, yfi, yb0, ybi = YS, YS + Y_FI, YS + Y_B, YS + Y_BI    # front outer / inner, back outer / inner (no pad)
    base = box(-hw, yf0 - PW.PAD, 0, hw, yb0 + PW.PAD, PW.W)
    front = box(-hw, yf0, 0, hw, yfi, ztop)
    back = box(-hw, ybi, 0, hw, yb0, ztop)
    zc = ztop - PW.LIP_L + 0.4 + PW.BUMP_H / 2
    g0, g1 = zc - PW.BUMP_H / 2 - F.LOCATOR.side, zc + PW.BUMP_H / 2 + F.LOCATOR.side
    pw_ = lw / 2 + PW.PAD_M
    wall = base + front + back
    wall = wall + box(-pw_, yf0 - PW.PAD, g0 - PW.PAD_M, pw_, yf0 + 0.01, ztop)          # front pad, outer face
    wall = wall + box(-pw_, yb0 - 0.01, g0 - PW.PAD_M, pw_, yb0 + PW.PAD, ztop)           # back pad, outer face
    wall = wall - box(-lw / 2, yf0 - PW.PAD, g0, lw / 2, yf0 - PW.PAD + PW.GROOVE, g1)    # front groove, on the pad's outer face
    wall = wall - box(-lw / 2, yb0 + PW.PAD - PW.GROOVE, g0, lw / 2, yb0 + PW.PAD + 0.01, g1)   # back groove
    y_lid = yb0 + PW.PAD + PIECE_GAP + 0.5               # lid pieces start (their local y 0 = front lip's outer face) behind the wall piece
    pw = LID_W + PIECE_GAP
    pieces = [wall] + [Pos((i - 1) * pw, y_lid, 0) * _lid_piece(b, str(i + 1)) for i, b in enumerate(LIP_STEPS)]
    return compound(*pieces)


# ---------------------------------------------------------------- c14: body-on-base joint (rings cut from the real built parts)
# The body's lower ring (z 12.8..31: rim, the two Ø4 pins on their pads, the back pad, the tab foot and hook relief, the seam lips,
# the front snap fingers) and the base's upper ring (z 13..31.2: the two sockets +x round / -x slot, the back rib, the front snap
# ribs) are the robot's own parts cut by two horizontal planes (their STEP, from `robot/build.py`): the fit at rest is the robot's.
# A flange FLANGE_W wide x FLANGE_H high along each cut (body: the top cut, on the bed when the body is printed roof-on-bed
# turned over; base: the bottom cut) joins the loose pieces and stops the ring flexing, which would hide a rocking seat.
# The flange is kept FLANGE_CLEAR off the other ring's walls at those heights. A socket bar (round and slot holes at two
# clearances) and a loose Ø4 test pin finish the coupon.
import joint as JT  # noqa: E402
from build123d import Cone, import_step, Wire, Face, Vector, Solid, extrude as _extrude  # noqa: E402
from shapely.geometry import Polygon as _SP  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

BODY_Z0, BODY_Z1 = 12.8, 31.0                          # body ring: the rim's low point .. the top cut
BASE_Z0, BASE_Z1 = 13.0, 31.2                          # base ring: the bottom cut .. the walls' top
FLANGE_W, FLANGE_H, FLANGE_CLEAR = 6.0, 2.0, 0.6       # flange hoop width (from the ring's outline in; no neck under it), height, off the other ring
FLANGE_CLOSE = 8.0                                     # closing radius that bridges the gaps between the ring's loose pieces
SOCKET_STEPS = [0.20, 0.25]                            # socket bar: bore / slot clearance a side (rows 1, 2); the robot's is fits.TURN
BAR_T, BAR_WALL, BAR_PITCH_X = JT.SOCK + 1.2, 2.0, 2.0   # bar thickness (bore depth + a floor), wall round a bore
TPIN_L = 8.0                                           # loose test pin length (printed standing)
C14_GAP = 6.0                                          # clear space between the c14 pieces on the plate
_STEP = {}


def _robot_step(name):
    if name not in _STEP:
        _STEP[name] = import_step(os.path.join(ROBOT, "out", f"{name}.step"))
    return _STEP[name]


def _slab(z0, z1):
    return Pos(0, 0, (z0 + z1) / 2) * Box(300, 300, z1 - z0)


def _loop_pts(wire):
    """closed wire -> ordered (x, y) points (edges chained by their end points)."""
    segs = []
    for e in wire.edges():
        p = [(float(q.X), float(q.Y)) for q in (e @ (i / 8) for i in range(9))]
        segs.append(p)
    out = segs.pop(0)
    while segs:
        for k, s in enumerate(segs):
            if np_close(s[0], out[-1]): out += s[1:]; segs.pop(k); break
            if np_close(s[-1], out[-1]): out += s[::-1][1:]; segs.pop(k); break
        else:
            raise RuntimeError("c14: section loop does not close")
    return out


def np_close(a, b): return abs(a[0] - b[0]) + abs(a[1] - b[1]) < 1e-4


def _footprint(shape, z):
    """shapely footprint of `shape` (build123d) at height z: the faces of its thin slab z..z+0.02 lying at z."""
    thin = shape & _slab(z, z + 0.02)
    polys = []
    for f in thin.faces():
        if abs(f.center().Z - z) < 1e-3 and abs(f.normal_at().Z) > 0.99:
            polys.append(_SP(_loop_pts(f.outer_wire()), [_loop_pts(w) for w in f.inner_wires()]).buffer(0))
    return unary_union(polys)


def _hoop(fp, avoid=None):
    """the ring's footprint closed into one hoop band: the loose pieces joined by the closing of the footprint (FLANGE_CLOSE round,
    so the gaps between them bridge along the ring's own outline), the hole inside left open, the band FLANGE_W wide from the outline in."""
    from shapely.geometry import Polygon
    closed = fp.buffer(FLANGE_CLOSE, join_style=1).buffer(-FLANGE_CLOSE, join_style=1)
    if hasattr(closed, "geoms"): raise RuntimeError("c14: the footprint does not close into one piece: raise FLANGE_CLOSE")
    filled = Polygon(closed.exterior)
    band = unary_union([fp, filled.difference(filled.buffer(-FLANGE_W, join_style=1))])
    if avoid is not None and not avoid.is_empty:     # where the other ring's parts cut the band, a pad FLANGE_W wide round them keeps the loop's neck
        band = unary_union([band, avoid.buffer(FLANGE_W, join_style=1).intersection(filled)])
    return band


def _flange(ring, z_cut, up, other, zs_other):
    """flange solid along the cut at z_cut (up = +1: it grows up from the cut, -1: down): a closed hoop FLANGE_W wide round the whole
    ring's footprint (ring = the wall footprint plus the band that closes it), less FLANGE_CLEAR round the other part's footprints at zs_other."""
    zz = z_cut - FLANGE_H if up < 0 else z_cut
    fp = unary_union([_footprint(ring, z) for z in ([z_cut - 0.1, z_cut - FLANGE_H + 0.1] if up < 0 else [z_cut + 0.02, z_cut + FLANGE_H - 0.1])])   # the walls flare (monotone): both ends of the flange's height cover the footprint over all of it
    avoid = unary_union([_footprint(other, z) for z in zs_other]).buffer(FLANGE_CLEAR + 0.05, join_style=1).simplify(0.03)
    reg = _hoop(fp, avoid).buffer(0.3, join_style=1).simplify(0.1)     # grown 0.3 then simplified 0.1: fewer faces (the fuse time), a clear ledge off the ring's walls
    reg = reg.difference(avoid).buffer(-0.15, join_style=1).buffer(0.15, join_style=1)   # no slivers (the mesher failed on one)
    solids = []
    for g in (reg.geoms if hasattr(reg, "geoms") else [reg]):
        if g.area < 1.0: continue
        outer = Wire.make_polygon([Vector(x, y, zz) for x, y in list(g.exterior.coords)[:-1]], close=True)
        inner = [Wire.make_polygon([Vector(x, y, zz) for x, y in list(i.coords)[:-1]], close=True) for i in g.interiors]
        solids.append(_extrude(Face(outer, inner), amount=FLANGE_H, dir=(0, 0, 1)))
    return solids


def c14_rings():
    """(body ring, base ring) in the robot's frame, as assembled (rest pose), flanges included."""
    body, base = _robot_step("body"), _robot_step("base")
    bring = body & _slab(BODY_Z0, BODY_Z1)
    aring = base & _slab(BASE_Z0, BASE_Z1)
    bfl = _flange(bring, BODY_Z1, -1, aring, [BODY_Z1 - FLANGE_H + 0.1, BODY_Z1 - 0.1])
    afl = _flange(aring, BASE_Z0, +1, bring, [BASE_Z0 + 0.1, BASE_Z0 + FLANGE_H - 0.1])
    for s in bfl: bring = bring + s
    for s in afl: aring = aring + s
    return bring, aring


def _socket_bar():
    """2 rows x (round, slot): the base sockets' bores at SOCKET_STEPS, through, lead-in on top, 2 mm walls; standing on the bed."""
    hx = JT.HOLE_R + 0.25 + JT.SLOT + BAR_WALL
    pitch_y = 2 * (JT.HOLE_R + 0.25 + BAR_WALL)
    cw = 2 * hx
    lab = 9.0
    L, Wd = lab + 2 * cw, 2 * pitch_y
    bar = box(0, 0, 0, L, Wd, BAR_T)
    for i, s in enumerate(SOCKET_STEPS):
        r = JT.PIN_R + s
        cy = (i + 0.5) * pitch_y
        for j, slot in enumerate((False, True)):
            cx = lab + (j + 0.5) * cw
            xs = (-JT.SLOT, JT.SLOT) if slot else (0.0,)
            for dx in xs:
                bar = bar - cylz(cx + dx, cy, r, -0.1, BAR_T + 0.1)
                bar = bar - Pos(cx + dx, cy, BAR_T - JT.LEAD / 2 + 0.005) * Cone(r, r + JT.LEAD, JT.LEAD + 0.01)
            if slot: bar = bar - box(cx - JT.SLOT, cy - r, -0.1, cx + JT.SLOT, cy + r, BAR_T + 0.1)
        bar = bar - digits(f"{round(s * 100):d}", lab / 2, cy, BAR_T, fs=LABEL_FS)
    return bar


def c14_joint():
    bring, aring = c14_rings()
    # body: turned over (roof on the bed equivalent: the rim up), top cut on the bed
    b = Rot(180, 0, 0) * bring
    b = Pos(0, 0, -b.bounding_box().min.Z) * b
    a = Pos(0, 0, -BASE_Z0) * aring
    bb, ab = b.bounding_box(), a.bounding_box()
    dx = bb.max.X - ab.min.X + C14_GAP
    a = Pos(dx, 0, 0) * a
    ab = a.bounding_box()
    bar = _socket_bar(); bbar = bar.bounding_box()
    bar = Pos(ab.max.X + C14_GAP - bbar.min.X, ab.min.Y - bbar.min.Y, 0) * bar
    pin = Pos(0, 0, 0) * (cylz(0, 0, JT.PIN_R, 0, TPIN_L - JT.PIN_CH) + Pos(0, 0, TPIN_L - JT.PIN_CH) * Cone(JT.PIN_R, JT.PIN_R - JT.PIN_CH, JT.PIN_CH, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    bb2 = bar.bounding_box()
    pin = Pos(bb2.min.X + JT.PIN_R, bb2.max.Y + C14_GAP + JT.PIN_R, 0) * pin
    a.tessellate(*common.STL_TOL[False])    # the base meshed alone first: meshed in one pass with the others its STL came out with a hairline gap
    return compound(b, a, bar, pin)


# ---------------------------------------------------------------- c15: the joint's front (A + C, re-plan 2026-12-18)
# The front of the body (two 2.0 fingers with 45 deg hooks, feet, Ø2.8 pilots, the two pins) and of the base (two rooted ribs, two
# bosses with Ø6.0 counterbore + Ø3.3 hole, the two pin sockets at r PIN_R + PIN_SOCKET) cut from the real body and base STEPs as
# a slab x +-C15_X, y C15_Y0..C15_Y1. Body piece: cut flat at C15_ZTOP above the fingers' root block, printed roof-down as the body (rim up),
# the flat cut on the bed, a flange 2 high on the cut. Base piece: cut flat at C15_ZB under the bosses, printed on its side -x down as the
# base (the slab's -x end is a flat on the bed), a flange 2 high on the cut kept clear of the counterbores. Two M3x6 ISO 7380 (bought).
C15_X = 26.0                                           # slab half-width in x: both pins (18.07 + pad 4.0) and both bosses (8.57 + 4.2)
C15_Y0, C15_Y1 = -60.0, -30.5                          # slab in y: past the outermost front wall .. well behind the fingers' feet
C15_ZB0 = 12.6                                         # body piece bottom (the hooks' underside 12.65)
C15_ZTOP = SH.FING_Z1 + 2.5                            # body cut: 2.5 over the fingers' root block (the flange sits there, 2 high)
C15_ZB = 8.0                                           # base cut: 1.0 under the boss bottom (BOSS_FZ0 9.0)
C15_ZBTOP = 27.2                                       # base piece top: over the wall's top (26.65)
C15_FLANGE_W = 8.0                                     # flange band, from the wall's footprint toward +y (inward)
C15_INSET = 0.5                                        # flange kept this far inside the slab's cut faces
C15_SPIKE = (21.4, 26.5, -41.0, -35.5, 20.0, 24.0)   # x (|x|), y, z of a detached 0.6 mm2 fin hanging under the body wall beside each pin pad: clipped (no tested feature)
C15_GAP = 6.0                                          # clear space between pieces on the plate
C15_AVOID_R = 3.4                                      # flange kept this far from each screw axis (counterbore r 3.15 + the key's room)


def _shift_band(fp, w, step=0.5):
    from shapely.affinity import translate
    d, parts = 0.0, []
    while d <= w + 1e-9:
        parts.append(translate(fp, 0.0, d)); d += step
    return unary_union(parts)


def _extrude_region(reg, z0, h):
    """shapely (multi)polygon -> solids extruded from z0 up by h."""
    out = []
    for g in (reg.geoms if hasattr(reg, "geoms") else [reg]):
        if g.area < 1.0: continue
        outer = Wire.make_polygon([Vector(x, y, z0) for x, y in list(g.exterior.coords)[:-1]], close=True)
        inner = [Wire.make_polygon([Vector(x, y, z0) for x, y in list(i.coords)[:-1]], close=True) for i in g.interiors]
        out.append(_extrude(Face(outer, inner), amount=h, dir=(0, 0, 1)))
    return out


def _flange_region(fp, avoid=None):
    from shapely.geometry import box as sbox
    reg = _shift_band(fp.buffer(0.3, join_style=1), C15_FLANGE_W).buffer(0.2, join_style=1).buffer(-0.2, join_style=1)   # grown 0.3 round the wall: its face crosses the flange's side (c14: tangent faces broke the mesher)
    reg = reg.intersection(sbox(-C15_X + C15_INSET, C15_Y0, C15_X - C15_INSET, C15_Y1 - C15_INSET)).simplify(0.1)   # off the slab's cut faces (coincident faces broke the mesher)
    if avoid is not None: reg = reg.difference(avoid)
    return reg.buffer(-0.15, join_style=1).buffer(0.15, join_style=1)


def _label_spot(reg, need=3.0):
    from shapely.ops import polylabel
    g = max(reg.geoms if hasattr(reg, "geoms") else [reg], key=lambda p: p.area)
    p = polylabel(g, 0.05)
    r = g.exterior.distance(p)
    if r < need: raise RuntimeError(f"label spot only {r:.2f} mm from the flange edge (need {need})")
    return float(p.x), float(p.y)


def c15_front():
    body, base = _robot_step("body"), _robot_step("base")
    bp = body & box(-C15_X, C15_Y0, C15_ZB0, C15_X, C15_Y1, C15_ZTOP)
    xa, xb, ya, yb, za, zb = C15_SPIKE
    for sx in (1, -1): bp = bp - box(min(sx * xa, sx * xb), ya, za, max(sx * xa, sx * xb), yb, zb)
    fpb = unary_union([_footprint(bp, C15_ZTOP - 0.1), _footprint(bp, C15_ZTOP - FLANGE_H + 0.1)])
    rb = _flange_region(fpb)
    for s in _extrude_region(rb, C15_ZTOP - FLANGE_H, FLANGE_H): bp = bp + s
    lx, ly = _label_spot(rb)
    bp = Rot(180, 0, 0) * bp
    bp = Pos(0, 0, -bp.bounding_box().min.Z) * bp
    bp = bp - bottom_digits("15", lx, -ly)
    ap = base & box(-C15_X, C15_Y0, C15_ZB, C15_X, C15_Y1, C15_ZBTOP)
    fpa = unary_union([_footprint(ap, C15_ZB + 0.02), _footprint(ap, C15_ZB + FLANGE_H - 0.1)])
    xys = [xy for _, xy, _ in JT.front_xy(SH)]
    from shapely.geometry import Point
    avoid = unary_union([Point(float(x), float(y)).buffer(C15_AVOID_R) for x, y in xys])
    ra = _flange_region(fpa, avoid)
    for s in _extrude_region(ra, C15_ZB, FLANGE_H): ap = ap + s
    lx, ly = _label_spot(ra, 2.8)
    ap = ap - digits("15", lx, ly, C15_ZB + FLANGE_H)
    ap = Rot(0, -90, 0) * ap                                # on its side, -x face down (robot's PRINT_ORIENT for the base)
    ap = Pos(0, 0, -ap.bounding_box().min.Z) * ap
    bb = bp.bounding_box(); ab = ap.bounding_box()
    ap = Pos(bb.max.X - ab.min.X + C15_GAP, bb.min.Y - ab.min.Y, 0) * ap
    bp.tessellate(*common.STL_TOL[False]); ap.tessellate(*common.STL_TOL[False])    # each meshed alone first (c14: in one pass a hairline gap came out)
    return compound(bp, ap)


# ---------------------------------------------------------------- g5: the leg guide (post, cup socket, leg slot)
import legguide as LG  # noqa: E402
G5_LEG = 1                                             # right leg (roofed socket) whose post, slot and cup are cut; its mirror 5 is the left cup
G5_LEFT = G5_LEG + 4
G5_CUP_HW = 11.0                                       # cup piece half-width in y about the post axis (the wedge is 9.4 across at its root + fillet)
G5_CUP_IN, G5_CUP_OUT = 17.5, 7.0                      # cup piece's x extent: inboard past the wedge (16 + fillet), outboard past the cup (r 5.05)
G5_SPIKE = (-4.5, 2.0, -10.5, -7.0, 13.95, 17.1)       # box about the post axis (dx, dy, z): a thin blade 8 mm to the side of the cup, above its top 13.9, clipped (no tested feature)
G5_CUP_Z1 = 17.0                                       # cup piece top (the cup's top 13.9 + 3)
G5_STUB_U, G5_STUB_S, G5_STUB_Z = 9.0, 7.0, (12.0, 32.0)   # leg stub: u +-, s +-, z range about the post axis (lands 15.5 / 27.62, root rails 10.2 across)
G5_PLINTH_NZ = 0.7                                     # faces whose normal points down more than this (z < -0.7, steeper than 45 deg) get a plinth to the bed
G5_PLINTH_CROSS = 0.05                                 # mm3: a prism crossing the stub by more than this is the slot's ceiling, not carried down
G5_LEG_ROT = -110.0                                    # the plater lays legs 0-2, 4-6 @ -110,0,0 (robot/verify.py _LEG_ORIENT)
TAG_W, TAG_D = 12.0, 8.0


def _g5_cup(L, left):
    f = LG.frame(L); px, py = float(f["P"][0]), float(f["P"][1])
    x0, x1 = (LG.BED_X - 0.05, px + G5_CUP_IN) if left else (px - G5_CUP_IN, px + G5_CUP_OUT)
    c = _robot_step("base") & box(x0, py - G5_CUP_HW, 0.0, x1, py + G5_CUP_HW, G5_CUP_Z1)
    dx0, dx1, dy0, dy1, dz0, dz1 = G5_SPIKE
    c = c - box(px + dx0, py + dy0, dz0, px + dx1, py + dy1, dz1)
    c = Rot(0, -90, 0) * c                                 # on its side, -x down
    return Pos(0, 0, -c.bounding_box().min.Z) * c


def _g5_post(L):
    pl = LG._plane(L)
    p = pl.location.inverse() * LG.post_solid(L)             # the leg's local frame: u along x, s along y, z up
    lay = Plane(origin=(0, 0, 0), x_dir=(0, 0, 1), z_dir=(0, 1, 0))     # local (u, s, z) -> print (z, x, y): the flat (u -2.5) on the bed, cap flush
    p = lay * p
    return Pos(0, 0, -p.bounding_box().min.Z) * p


def _g5_stub(L):
    leg = import_step(os.path.join(ROBOT, "out", f"leg-{L}.step"))
    f = LG.frame(L); P = f["P"]
    loc = LG._plane(L).location
    s = leg & (loc * box(-G5_STUB_U, -G5_STUB_S, G5_STUB_Z[0], G5_STUB_U, G5_STUB_S, G5_STUB_Z[1]))
    s = Rot(G5_LEG_ROT, 0, 0) * s
    s = Pos(0, 0, -s.bounding_box().min.Z) * s
    # plinth: every face that faces down steeper than 45 deg (outer skin under the lower rail, rail ends) is carried to the bed by a vertical prism
    # of its own outline. A prism that would cross the stub (the slot's ceiling: its prism runs through the slot and the lower rail) is skipped: the
    # slot stays empty and its ceiling bridges the leg's own span.
    prisms = []
    for f in s.faces():
        try: n = f.normal_at()
        except Exception: continue
        if n.Z >= -G5_PLINTH_NZ: continue
        top = f.bounding_box().max.Z
        pr = _extrude(f, amount=top + 0.5, dir=(0, 0, -1)) & box(-500, -500, 0.0, 500, 500, top + 1.0)
        if (pr & s).volume > G5_PLINTH_CROSS: continue
        prisms.append(pr)
    for pr in prisms: s = s + pr
    return s


def g5_guide():
    pieces = [_g5_cup(G5_LEG, False), _g5_cup(G5_LEFT, True), _g5_post(G5_LEG), _g5_post(G5_LEFT), _g5_stub(G5_LEG)]
    tag = box(0, 0, 0, TAG_W, TAG_D, PLATE_T) - digits("5", TAG_W / 2, TAG_D / 2, PLATE_T)
    pieces.append(tag)
    out, x = [], 0.0
    for p in pieces:                                       # a row along x, each from y 0, z on the bed
        bb = p.bounding_box()
        out.append(Pos(x - bb.min.X, -bb.min.Y, 0) * p); x += bb.max.X - bb.min.X + C15_GAP
    return compound(*out)


def g5_stub():
    return _g5_stub(G5_LEG)


PARTS = {"c1-leg-snap": c1_leg_snap, "c2-motor-seat": c2_motor_seat, "c3-gear-tip": c3_gear_tip, "c4-pilots": c4_pilots,
         "c5-seats": c5_seats, "c6-marks": c6_marks, "c7-leg-turn": c7_leg_turn, "c8-neighbour": c8_neighbour,
         "c9-leg-window": c9_leg_window, "c10-dshaft": c10_dshaft,
         "c11-snap": c11_snap, "c12-cell-lid": c12_cell_lid, "c14-joint": c14_joint,
         "c15-front": c15_front, "g5-guide": g5_guide, "g5-stub": g5_stub}


def main():
    args = common.part_args(__doc__, PARTS)
    for name in args.part or PARTS:
        timebudget.reset(name)
        with timebudget.stage(name):
            common.export(name, PARTS[name](), OUT, fine=args.fine)


if __name__ == "__main__":
    main()
