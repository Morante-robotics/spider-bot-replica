# Coupons

Small test prints, each one joint of the robot in the planned size and a step either side, so a fit is chosen by hand before
the whole part is printed. Built by `build.py` from the robot's own constants; STL in `out/`. Results:
[batch 1](../../build-log/4-looks-first.md#coupons-batch-1-results-and-the-motor),
[batch 2](../../build-log/4-looks-first.md#coupons-batch-2-results) and
[c15 and g5](../../build-log/5-final-assembly.md#coupons-c15-and-g5-the-joint-front-and-the-leg-guide); the readings go to
[`measurements.csv`](../../measurements.csv) and the chosen fits to [`fits.py`](../fits.py).

The digit engraved on each piece is its step number (c6: notches on the left edge; c4 and c5: in order along the row).

## Fit coupons

Gaps in mm on each side.

| Coupon | Steps | It is right when | Sets |
|---|---|---|---|
| c1-leg-snap | interference 0.20 / 0.15 / 0.10 / 0.05 (tubes 1–4) | the tube snaps over the pin by hand, stays when pulled and turns | `fits.SNAP_PIN`, `shells.snap_bead_r` |
| c2-motor-seat | 0.10 / 0.20 / 0.30 round 12 × 10, with a printed stand-in | the N20 drops in by hand and does not rattle | `fits.MOTOR_SEAT` |
| c3-gear-tip | 0.25 / 0.40 / 0.50 round the gear tips | two gears on M3 screws turn freely | `fits.GEAR_TIP` |
| c4-pilots | Ø2.4 / 2.5 / 2.6, at three depths | an M3 goes in with the key, holds a firm pull and does not split the block | `drive.M3_PILOT_R` |
| c5-seats | hole and head radius +0.05 / +0.15 / +0.25 | the button head sits flat; the socket head drops into its seat on the bed side | `fits.STEEL`, `FIRST_LAYER` |
| c6-marks | 0.3 / 0.5 / 0.7 deep | the numbers are read at arm's length | `drive.MARK_DEPTH` |
| c7-leg-turn | 0.15 / 0.25 / 0.35 | the tube turns and rocks on the pin with no slop | `fits.TURN` |
| c8-neighbour | gap 0.05 / 0.10 / 0.15 | the two blocks come apart by hand | `fits.NEIGHBOUR` |
| c9-leg-window | 0.40 / 0.50 / 0.60 round a 4 mm strip | the strip slides without rubbing | `fits.MOVING_PATH`, `LEG_OPEN` |
| c10-dshaft | radius −0.10 / 0 / +0.10 | the gear presses onto the motor's Ø3 D-shaft and stays | `fits.DSHAFT` |
| c11-snap | rib depth −0.2 / 0 / +0.2 | the finger snaps over the rib, stays when pulled and does not crack | `shells.RIBD`, `fits.PRESS` |

## Joint coupons

Cut from the robot's own parts, so they test the real shapes.

**c15-front**, the front of the body-on-base joint: a body piece, a base piece and 2 × M3 × 6 (ISO 7380).

1. Put on by hand: two clicks.
2. On glass, screwed: a 0.1 feeler goes in at none of the 4 front seats.
3. Both screws in and out 5 times: none strips, no crack.
4. Screwed, about 2 kg up at the front rim lifts it less than 0.2.
5. Unscrewed it comes off by hand 10 of 10; screwed it does not.
6. A 0.2 feeler goes in nowhere between rib and wall.
7. Screwed, about 10 N sideways at the rim shifts the seam 0.1 or less.

**g5-guide**, the leg guide: two cups of the base, two posts, a piece of leg and 2 × M3 × 10 (ISO 7380).

1. A post drops into each cup and sits on its cone.
2. The screw goes in and out 5 times: it does not strip, no crack.
3. The leg piece cannot spin about the post: 2.5 mm at 30 mm, at most.
4. It slides freely along the post.
5. The gap under the post's cap is 0.6–1.0.
6. Turned by hand, it stops within ±10°.
7. About 2 kg on the cap for 1 minute: no crack, no give.
8. A 0.2 feeler does not go in under the cone of either cup.

Retired, with their code in git: c12 (cell lid, commit `7ad2d15`) and c14 (first body joint, commit `b432043`).

## Print

PLA, 0.2 mm layers; plates and commands: [`print/README.md`](../../print/README.md#coupon-plates). Each piece lies as its part
does on the robot's plates, because a snap or a hole changes with the direction of the layers:

- **c1, c7:** pin and tube axis horizontal, the tube on its flat foot with the slit up. No support, none in the bore.
- **c11:** wall piece on its outer face, rib up; finger piece on its back, hook up.
- **c15:** body piece roof down; base piece on its side (`@0,-90,0`), with a brim.
- **g5:** cups on their sides, posts on their flat, the leg piece as leg 1 (already turned in the STL).

## Rebuild and check

```bash
uv run python build.py                  # every coupon; --part c1-leg-snap for one
uv run python verify.py                 # closed solids, and pieces far enough apart to print separate
```

`COUPON_PARTS=c15-front,g5-guide` checks only those.
