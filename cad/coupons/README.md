# coupons: fits of the S 1.0 robot that were assumed or never printed

Built by `build.py` from the robot's constants (`cad/robot/drive.py`, `shells.py`, `cad/fits.py`); STL in `out/`.
Digits engraved on each coupon = step number (c6: notches on the left edge, 1-3; c4 / c5 blocks: steps run along the
row, 1-3 in order). Print all on one plate, 0.2 mm layers, PLA, no support. c1 / c7 print as the robot's legs and cranks do: pin and tube axis horizontal (the tubes lie on a flat foot, slit up, no support in the bore); c11 / c12 lie on their broad faces.

| Coupon | Fit | Steps | Morante measures | Robot constant it sets |
|---|---|---|---|---|
| c1-leg-snap | PRESS (leg snap) | **v2** bead inner r = pin r - interference 0.20 / 0.15 / 0.10 / 0.05 a side (`SNAP_INTERF_STEPS`, tube 1-4; batch 1 at 0.29-0.46 snapped on none; later `snap_bead_r` = PINR - the chosen step) on the real pin with its groove; bore = leg 0's BORE_R (a circle: the tilted-pin ellipse needs the leg's cone, not cut here), slit + 45 deg chamfers as the leg | tube pushed on the pin by hand: snaps over the tip? stays when pulled? comes off with a pull? | `shells.snap_bead_r`, `SNAP_BW`, `SNAP_SLIT`, `fits.PRESS` |
| c2-motor-seat | MOTOR_SEAT | 0.10 / 0.20 / 0.30 a side round 12 x 10 (U 1-3), plus a 12 x 10 stand-in | the real N20 (caliper first: 12 x 10?) drops in by hand, does not rattle | `fits.MOTOR_SEAT`, `drive.N20_W/H` |
| c3-gear-tip | GEAR_TIP | 0.25 / 0.40 / 0.50 round the tips (pockets 1-3), 2 gears 10 T, centre distance 10.10 | gear pair on two M3 screws turns freely by hand, tips not rubbing | `fits.GEAR_TIP` |
| c4-pilots | M3 pilot (M3_PILOT_R) | Ø2.4 / 2.5 / 2.6; depths 3.2 (keel), 4.0 (transfer pin), 2.0 through-wall on edge (axles) | M3 screw goes in with the key, holds a firm pull, does not split the block | `drive.M3_PILOT_R`, `KEEL_PILOT_OVER`, `KEEL_LEN` |
| c5-seats | button seat + socket counterbore (STEEL, FIRST_LAYER) | hole / head radius +0.05 / +0.15 / +0.25 | M3 button head sits flat on the plate; socket head drops into the bed-side counterbore | `fits.STEEL` use, `FIRST_LAYER`, `M3_HOLE_R`, `BTN_R` |
| c6-marks | engraved numbers 3 mm | depth 0.3 / 0.5 / 0.7 ("1234") | readable by eye at arm's length; the digit is not filled | `drive.MARK_DEPTH`, `MARK_FS` |
| c7-leg-turn | TURN (leg tube on the crank pin) | bore r = pin + 0.15 / 0.25 / 0.35 (tube 1-3) | tube turns and rocks on the pin; no slop that clicks | `fits.TURN` on the leg joint, `shells.BORE_R` |
| c8-neighbour | NEIGHBOUR | gap 0.05 / 0.10 / 0.15 (pairs 1-3) | two blocks separate by hand, not welded | `fits.NEIGHBOUR` |
| c9-leg-window | MOVING_PATH (robot 0.5, real base clearance 0.49-0.50) | slot 0.40 / 0.50 / 0.60 a side (MOVING_PATH -0.10 / 0 / +0.10) round a 4 mm strip | strip slides along its slot without rubbing | `fits.MOVING_PATH` (and `LEG_OPEN`) |
| c10-dshaft | DSHAFT | D-bore radius -0.10 / 0 / +0.10 (gears 1-3) | presses on the motor's Ø3 D-shaft (needs the motor) | `fits.DSHAFT` |
| c11-snap | PRESS (body <-> base front snap) | rib depth RIBD -0.2 / 0 / +0.2 (ribs 1-3; **v2**: centred on the robot's RIBD 1.4857, finger piece 3.5 mm clear of the wall piece: batch 1 printed fused) on a wall piece, one finger piece (finger SNT x SNW, hook, root block, as `shells.snap_geometry` / `finger_root`, plus a hand grip) | finger piece pushed over each rib: snaps over it? stays when pulled? comes off with a pull, finger not cracked? | `shells.RIBD` (SNG, SNT, SNW stay), `fits.PRESS`, `fits.WINDOW` |
| c12-cell-lid | PRESS (cell lid <-> cell-holder lips) | v3, option b (both lips outside their wall, bumps oppose, local pads under the grooves): not printed: Morante skipped batch 3 (2026-12-10); the lid is tried on the robot print | each lid lip pressed down inside the wall piece: clicks in? holds without rattling in y (the bumps oppose, so the lid is clamped)? pulls out without breaking the lip? | `power.BUMP`, `BUMP_H`, `LIP_T`, `LIP_L`, `GROOVE`, `fits.PRESS` |
| c14-joint | body-on-base joint (TURN sockets, 3 flat seats, back hook, front snap) | **cut from the robot's own parts** (their STEP): body ring z 12.8-31 (pins, pads, back pad, tab foot, seam lips, front fingers), base ring z 13-31.2 (+x round / -x slot sockets, back rib, front ribs), a closed hoop flange along each cut, 6 wide x 2 high (`FLANGE_W`, `FLANGE_H`, 0.6 off the other ring, no neck under 6: a pad round the base's front fingers) so the rings do not flex and hide rocking; socket bar: round and slot holes at 0.20 / 0.25 a side (rows 1, 2) for the loose printed Ø4 test pin | tests 1-5 below | `joint.py` (`PIN_R`, `TURN`, `SLOT`, `SOCK`, `ZS`, `ZC`, `RP`, `PADB_X`), `fits.TURN`, `fits.LOCATOR` |
| c15-front | body-on-base joint front, re-plan A + C (2.0 fingers, 45 deg hooks, feet, rooted ribs, bosses, counterbores) | **cut from the robot's own parts** (their STEP): body piece = slab x +-26, y -60..-30.5, z 12.6..`SH.FING_Z1` + 2.5 (both pins, both fingers with hook, foot and Ø2.8 pilot), flange 2 high x 8 wide on the cut; base piece = same slab, z 8..27.2 (both sockets at r `PIN_R` + `fits.PIN_SOCKET`, both rooted ribs, both bosses with Ø6.0 counterbore + Ø3.3 hole), flange on the cut kept off the screw axes; 2 x M3x6 ISO 7380 (bought) | tests c15-1..7 below | `joint.py` (`FING_T`, `HOOK_OVER`, `CATCH_GAP`, `FOOT_*`, `PILOT_L`, `BOSS_*`, `CB_Z1`), `fits.PIN_SOCKET`, `shells.snap_boxes`; **SNAP_CAL entry** (finger across layers); plan j10, j11, j12 |
| g5-guide | leg guide (cup socket + post + leg slot) | **cut from the robot's own parts**: base cup piece of leg 1 (right, roofed socket, wedge) and of leg 5 (left, D flat, its bed flats), x-slab around the post, z 0..17; 2 posts built by `legguide.post_solid` (Ø5.7 D, cap, Ø2.8 pilot 9.0 deep) lying on the flat; leg stub: leg 1's STEP in a box u +-9, s +-7, z 12..32 about the post axis (6.2 slot, 2.0 rails, lands); number tag; 2 x M3x10 ISO 7380 (bought) | tests g5-1..4 below | `legguide.py` (`SOCK_R`, `SOCK_FLAT`, `HOLE_R`, `POST_*`, `PILOT_*`, `SLOT_HW`, `RAIL_HW`), `fits.TURN`, `fits.LOCATOR`; plan g1 (roll), g12 (post wall) |

### c14-joint tests (body ring on base ring)

Print: the body ring turned over, **rim up, flange on the bed** (as the body is printed roof-on-bed: the rim is the top); the
base ring as it is printed (cut face on the bed); socket bar flat; test pin standing. 0.2 mm layers, PLA. The plate has
0.9 g of support: under the body ring's back pad and tab foot, and under the base ring's cup underside; snap it off with
pliers and clean the tab foot's top before test 1, so the click feels real. Pieces come loose; do not glue.

1. **Put on tilted, back first:** hook the body ring's tab foot under the rib of the base ring (back), then lower the front down
   until both front hooks click. Pass: two clicks, no force beyond a thumb press, nothing cracks.
2. **Seats:** with the base ring on a sheet of glass, press each of the 4 corners of the body ring with a finger. Pass: no clack
   (no rocking) at any corner, and a 0.2 mm feeler does not enter under any of the 3 seats (the two pin shoulders, the back pad).
3. **Clicks:** both front clicks and the back hook are felt when going on (3 distinct stops). Fail: one is missing or mushy.
4. **Off by hand:** one hand on the front rim lifts the front (tilt), the body ring comes off backwards. 10 cycles on and off.
   Pass: no whitening at the hooks, the rib or the pins after the 10 cycles.
5. **Socket bar:** try the loose Ø4 test pin in each of the 4 holes (row 1 = 0.20, round then slot; row 2 = 0.25, round then slot;
   digits 20 / 25 on the bar). Report the smallest clearance where it slides in with no wobble felt. The robot's value is
   `fits.TURN` 0.25 (the real sockets in the base ring are the same: compare).

Check in code (`verify.py`): the c14 pieces are closed, wall and print checks (`cad_verify`), and the body ring x base ring
overlap at rest is the robot's or less (it is measured from the coupon STL against `robot/out`), and each ring's flange slice (z 1.0, point-in-mesh raster) is one closed loop with its inside closed all round and no neck under 6 mm (`c14_flange`; it fails on the old open-C STL).

Grams (PLA 1.24 g/cm3): c1 2.1, c2 3.4, c3 8.9, c4 3.7, c5 2.8, c6 2.1, c7 2.1, c8 2.4, c9 1.3, c10 2.2, c11 1.5, c12 2.1, **c14 23.5 g sliced** (1 h 04 min; body ring 10.9, base ring 8.6, socket bar + pin 3.0, support 0.9 = 3.9 %: 0.6 under the body ring, 0.3 under the base ring; CAD volumes 13.9 / 10.3 / 3.0 / 0.1).

Print orientation (batch 2 / v2): c1 pin piece: pin axis horizontal, web standing, no support; c1 tubes: axis horizontal on the flat foot, slit up, no support. c11 wall piece: outer face on the bed, rib up, no support; c11 finger piece: back face on the bed, hook up, no support. c12 wall piece: a thin x-slice of the real holder, STANDING (base plate on the bed; front and back wall each with its groove on the outer face behind a local pad, both vertical, nothing between the walls; no support); c12 lids: a slice of the real lid (plate on the bed, one front lip + one back lip standing up, front bump toward +y, back toward -y, 45 deg faces, no support). Turn a lid over and drop its lips over the two outer faces from above.
Piece spacing check: `uv run python verify.py` (min gap between separate pieces >= `fits.NEIGHBOUR`; c8 is exempt: its pairs are the tested gaps).


### c15-front tests (body piece on base piece, 2 x M3x6; each calibrates plan item c15, j10-j12)
1. Put the body piece on the base piece: 2 of 2 clicks felt (one per finger). Calibrates the SNAP_CAL entry: force at the click (spring scale) and no whitening.
2. On glass, screwed: a 0.1 feeler enters under 0 of 4 at the front (2 shoulders, 2 feet) and no clack pressing the corners. Unscrewed there is no feeler reading: the cut has no back pad, so the body piece rocks on its two shoulders. The back-pad datum (3 seats before screwing) is left to the first robot print.
3. Both screws in and out 5 times with a 2 mm hex screwdriver: 10 of 10 without stripping, no crack along the feet's Ø2.8 pilot wall 1.2 (j12; if it cracks the foot grows to 6.8 deep).
4. Screwed, ~2 kg (20 N) up at the front rim lifts it < 0.2 (feeler).
5. Unscrewed it comes off by hand (two fingers) 10 of 10, nothing whitens; screwed it does not come off by hand.
6. A 0.2 feeler enters nowhere between rib and wall along the ribs' 8.1 mm.
7. Screwed, ~10 N at the rim in +x, -x, +y, -y: the seam shifts <= 0.1 (feeler).

### g5-guide tests (cups, posts, leg stub, 2 x M3x10; each calibrates plan item g5, g1, g12)
1. A post drops into each cup by hand and sits on its cone; no support scars in the socket; a 0.2 feeler does not enter under the cone.
2. Screw in and out 5 times (post loose, thumb on the cap): 5 of 5 without stripping, no crack along the Ø2.8 pilot (layer lines of both the right and left post) nor at the 1.0 flat-side wall (g12).
3. The leg stub on the post cannot spin about it: roll measured in mm by feeler at the stub's end <= 0.084 x distance from the post axis (2.5 mm at 30 mm; g1).
4. The stub slides freely along the post (and tilts through its range).
5. Cap gap under the post's cap by feeler: 0.6-1.0 (plan g5).
6. The stub turned about the post by hand stops within +-10 deg (it cannot spin).
7. ~2 kg (20 N) pressed on the post cap through the leg stub for 1 min: no crack, no give (cap lift <= 0.1).
8. Cone-seat feeler on both cups: a 0.2 feeler does not enter under the post's cone (right and left cup).

Deliberate cut: the plan's slot variants 0.15 / 0.20 / 0.25 a side are dropped; one slot at TURN 0.25 (Morante's default, fewest tests).

Check in code: both coupons are closed solids and keep >= NEIGHBOUR between their pieces (`verify.py`; `COUPON_PARTS=c15-front,g5-guide` checks only them, the older STLs being stale after the 2026-12-18 `fits.py` change).

Pre-print review 2026-12-18 (coupon-check WARNs, none a FAIL): thin surface 1.5-3.4 % = mesh noise, as on the robot's own parts; upright feature thinner than Ø4 at z 20.8-23.6, x +-18.1 = the body's Ø4 pins (by design, as on the robot); overhang over the part = the base piece on its side and the cups (as the robot prints them), support handled per object by the plater; no ASSEMBLY / JOINTS = bench spec.

Grams (PLA 1.24 g/cm3, CAD volume): c15 12.6 (body piece 8.7, base piece 3.9), g5 9.1 (right cup 2.8, left cup 2.8, posts 0.6 + 0.6, leg stub 2.1 with its plinth to the bed, tag 0.2). **Plate c15 + g5 sliced: 18.0 g, 58 min** (`print/coupons/coupons-c15-g5.3mf`; support 0.08 g: none in the stub, none in the left cup, threshold 20° on the c15 base piece so nothing touches its counterbores). Print orientation (PRINT_ORIENT for the plater, as the pieces stand in the STL): c15 body piece roof-down as the body (the flat cut on the bed, rim up, pilots open upward), c15 base piece on its side as the base (@0,-90,0: the slab's -x flat on the bed, the counterbores and holes teardrop-roofed to +x; thin bed contact: brim), g5 cups on their sides as the base (the right cup's x-cut on the bed, the left cup on the cup flats at x -49.53), posts lying on the flat (cap flush on the bed, layers along the axis), leg stub as leg 1 (@-110,0,0, applied in `build.py`: the plate adds no rotation), tag flat.
