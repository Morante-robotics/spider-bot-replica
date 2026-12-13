# Spider-Bot · Final assembly

Part of the [build log](../build-log.md): its [contents](../build-log.md#contents), [open items](../build-log.md#open-items) and [glossary](../build-log.md#glossary).

## Final assembly

The robot as it is printed and put together, once the coupons had set its fits ([Looks first](4-looks-first.md#coupons-batch-2-results)).
Each step follows the public [assembly manual](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html),
which is made again with every design change, and the [3D viewer](https://morante-robotics.github.io/spider-bot-replica/)
shows the robot as it stands. The first robot plates (base, mechanism and leg 0) printed and went together, but the gear
train only turned after its bed-side faces were sanded by hand: the first layer prints wider than the model. Leg 0 snaps
on and the N20 motor turns the train; the turning sense is still to check before the body and legs 1–7 are printed.

### Robot batch 1: the train jams until it is sanded

**Phase 5 · Final build · 2026-12-13** · Status: 🔄 leg 0 and the motor work after sanding; turning sense not checked

> **In short.** Morante printed the three batch-1 plates (base, mechanism, leg 0) and assembled steps 1–18, 23, 27–32 and 36
> of [kit 04](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/04-s1-robot-batch-1). The gear train was hard to turn and jammed often. He took it apart and
> sanded the gear faces, the teeth, the crank journals, the spine slots and the support left in the transfer gear; after
> that it turns by hand and the N20 motor on 3 V turns it. Leg 0 snaps on, turns and stays on. Every bed-side gear face and
> journal needed sanding, so the first-layer flare is real; the turning sense is not checked yet.

#### What was tried

1. Printed `robot-blue-base`, `robot-yellow` and `robot-red-leg-0`, and assembled the steps above.
2. Turned the train by hand: stiff, and it jammed often.
3. Checked the phase: the idlers are identical (10 T, same width and bore, STL volume 246.08 mm³ each) and go either way
   up; the cranks are not (each has its pins at its own angle and its dots). Pose 0 (pins level, cranks 1 and 4 pointing to
   the spine's ends, 2 and 3 towards each other) only sets the gait timing. A crank one tooth off (36°) still turns freely,
   so phase was not the jam.
4. Disassembled and sanded by hand: gear faces (the first-layer flare), teeth, crank journals, spine slots and the support
   left in the transfer gear (Fig. 1).
5. Reassembled; turned by hand in the base (Fig. 2), then with the N20 at 3 V and leg 0 on (Fig. 3).

#### Result

Videos, in the order of the steps:

_Fig. 1a · Sanding a gear face and the teeth._

https://github.com/user-attachments/assets/5c7cf2b8-ccd1-4a05-8b02-cf9eb52f1707

_Fig. 1b · Sanding the crank journals and the spine slots._

https://github.com/user-attachments/assets/8d15bc6a-25e8-450a-a8aa-f7fc02d5d04c

_Fig. 2 · The sanded train turned by hand in the base: smooth._

https://github.com/user-attachments/assets/5d0409a8-e37a-4f10-bb64-bd43960fb323

_Fig. 3 · The N20 at 3 V turns the train, leg 0 on._

https://github.com/user-attachments/assets/faed2cda-252a-4be7-82f5-22504f14cc46

| «Works if» (kit 04) | Result |
|---|---|
| Leg 0 snaps on, turns, does not fall off | yes (tilted push-on, the [open risk](4-looks-first.md#open-risk-the-snap-on-a-tilted-pin) of coupons batch 2) |
| Both keel screws bite the Ø2.8 pilots | yes |
| Train turns by hand, motor out | smooth, after sanding; jammed before |
| Motor turns the train | yes, 3 V |
| Turning sense (from the right side, front to the left, the cranks turn clockwise) | not verified: leg 0 wobbles with no body to hold it |
| Cell lid clicks and holds | not reported |

Axle screws used: not recorded; not a problem.

#### Mistakes

- **Kit 04, step 32 (Claude's error):** it asked to turn a crank by hand with the motor clamped in, which back-drives the
  N20's 100:1 gearbox. Future kits test the hand turn before the motor goes in, and the motor only powered.
- **`fits.FIRST_LAYER` (0.2) is still `assumed`.** The flare was not designed out, so every bed-side gear face and journal
  needed sanding.

#### Decisions

- **No CAD change now.** When the mechanism is next printed, chamfer 0.4 mm on the bed-side edges of the gears and journals
  in `cad/robot/drive.py` (Open items).
- **Next print unblocked:** `robot-red-body`, legs 1–3 and legs 4–7 waited on leg 0, which snapped on and turned.

#### Next

Check the turning sense with the motor powered: from the right side, with the front to the left, the cranks must turn
clockwise, so the pin goes over the top from front to back. If not, swap the motor's two wires. Try the cell lid; then print.

[↑ Contents](../build-log.md#contents)
