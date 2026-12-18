# Spider-Bot · Final assembly

Part of the [build log](../build-log.md): its [contents](../build-log.md#contents), [open items](../build-log.md#open-items) and [glossary](../build-log.md#glossary).

## Final assembly

The robot as it is printed and put together, once the coupons had set its fits ([Looks first](4-looks-first.md#coupons-batch-2-results)).
Each step follows the public [assembly manual](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html),
which is made again with every design change, and the [3D viewer](https://morante-robotics.github.io/spider-bot-replica/)
shows the robot as it stands. The first robot plates (base, mechanism and leg 0) printed and went together, but the gear
train only turned after its bed-side faces were sanded by hand: the first layer prints wider than the model. Leg 0 snaps
on and the N20 motor turns the train; the turning sense is still to check before the body and legs 1–7 are printed. On 2026-12-18 the design checks were extended with strength and walking simulations ([Process](#process-lessons-from-a-physics-verified-robot)).

### Robot batch 1: the train jams until it is sanded

**Phase 5 · Final build · 2026-12-13** · Status: 🔄 leg 0 and the motor work after sanding; turning sense confirmed later ([2026-12-18](#process-lessons-from-a-physics-verified-robot))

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
| Turning sense (from the right side, front to the left, the cranks turn clockwise) | not verified: leg 0 wobbles with no body to hold it. *Later note, 2026-12-18:* the [walk check](#process-lessons-from-a-physics-verified-robot) says counter-clockwise (pins going down at the front); the clockwise text here and in Next is superseded, Morante's powered test decides |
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
clockwise, so the pin goes over the top from front to back (superseded 2026-12-18: the walk check says counter-clockwise, see
[Process](#process-lessons-from-a-physics-verified-robot)). If not, swap the motor's two wires. Try the cell lid; then print.

### Process: lessons from a physics-verified robot

**Phase 5 · Final build · 2026-12-18** · Status: ✅ checks added; turning sense confirmed on the robot; masses computed, speed still to film

> **In short.** DeepMind's write-up of its pumpkin robot («[Beyond Generating CAD: Building Physics-Verified Robots with
> Gemini and Antigravity](https://www.linkedin.com/pulse/beyond-generating-cad-building-physics-verified-robots-aaron-saunders-9zuic/)», Shlens and Saunders, LinkedIn, 2026-12-17) turned 43 of 65 human fixes into checks.
> The same was applied here: a bought-part library, printability rules, a strength check with FEA and a MuJoCo walk check,
> run on Linux in CI. The robot passes all (0 FAIL, 85 WARN). In simulation it walks forward at 42.7 mm/s, and the
> simulation says the cranks turn the opposite way to what was written on 2026-12-13.

#### What changed

| Commit | What | Result on the robot |
|---|---|---|
| 0d43578 | `rounds.py validate` refuses a bought part without a shop listing (or `owned:`) | the N10 07 no shop sold cost a redesign (2026-12-01); now caught at the plan |
| 3b1d9c9 | viewer and manual remade per milestone, not per CAD change (`tools/fresh.py gate`) | both current with this entry |
| 6ab254f | `cad/cots/` (N20, AG13 cells, switch, M3 screws, JST-XH, LED: body, cutout, keep-out, shop listing); `cad/dfm.py`; check 19 «bed chamfer» | no solid changed; check 19 fails the old gear train (first-layer flare) and passes the 4 cranks, 3 idlers, transfer and pinion, now chamfered 0.4 mm; crank 3 was 0.19 mm from the motor mount, now 0.20 |
| 57ee29d, 5868055 | check 20 «strength» (snap and Lewis tooth checks, sections under a hand, FEA with scikit-fem and gmsh) and `verify.yml` | 6 new WARN: legs 2, 3, 6, 7 and the body fingers bend across the layers unlike their coupons, the cell-lid lips have no coupon, the 10- and 13-tooth gears have SF 1.5 and 2.0 only at a stall |
| 6aa818d | check 21 «walk» (MuJoCo, N20 on its torque-speed line) | see below |

The strength check fails on the real past failures (the 1.2 mm motor plate, leg 3's 1.9 mm² plane, the leg-snap tubes at
0.10–0.46 interference) and passes their fixes. PLA is taken as 39 MPa along the layers and 19.5 across (×0.5, assumed
until a coupon measures it).

#### Result

| | Value |
|---|---|
| Full check | PASS, 0 FAIL, 85 WARN; 163 s on the Mac, 126 s on Linux (CI) |
| Walk, forward | 42.7 mm/s; 25.8 mm per crank turn (the legs' stride is 28.4) |
| Largest tilt | 1.2° |
| Motor margin | 1.95 with a 70 % train |
| Contacts | only the feet touch the table; no part-part contact over a turn at 1° |
| Tests | 114 pass; they fail on leads swapped (it backs off), a quarter-strength motor (it stalls) and a fatter leg post (it touches the leg) |
| Cold rebuild of the robot | 346 s |

Every walk input is estimated: 466 g, friction 0.35, the motor curve. The speed is a prediction, not a measurement.

#### Turning sense

Forward is **counter-clockwise** seen from the robot's right side with the front to the left: the pins go down at the front.
The 2026-12-13 rule (clockwise) came from reasoning and was never verified; it is superseded in Open items, the assembly
manual and [the batch-1 entry](#robot-batch-1-the-train-jams-until-it-is-sanded). Morante's first powered test decides; swapping the
motor's two wires fixes either answer.

See the later note below: the powered test confirmed counter-clockwise.

#### Later note, 2026-12-18

- **Direction confirmed.** Powered, the robot walks forward when the cranks turn counter-clockwise seen from its right
  side, as check 21 predicted; the clockwise of 2026-12-13 was wrong (Morante: «el manual estaba equivocado y tiene que
  girar al revés para que el robot avance»). The Open item «Turning sense» is closed.
- **Masses computed, not estimated.** Printed parts: grams of walls and infill per object from the sliced plates in
  `print/robot/` (`tools/print_report.py`); bought parts from datasheets (AG13 cell 1.85 g, N20 10 g). The robot weighs
  273 g, not 466 g (solid PLA). The base and body changed after their plates (base +66 % volume), so their mass is the
  plate's density times today's volume; a scratch re-slice gave base 24.2 g (model 30.1) and body 68.3 g (model 70.3).
- **Check 21 now:** 42.9 mm/s, 25.0 mm per crank turn, tilt 1.2°, motor margin 3.31 (was 1.95). Full check: 0 FAIL, 85 WARN.
- **The model is published** for anyone to open in MuJoCo: [`sim/mujoco/`](../sim/mujoco/), remade at each milestone;
  see [The MuJoCo model](../sim/README.md#the-mujoco-model).

<img src="../sim/images/walk.gif" width="480" alt="The robot walking in MuJoCo">

*Fig. 1 · Check 21's walk, from the published model. It advances along its front (−Y) at 42.9 mm/s.*

#### Decisions

- **Chamfer applied in code** (the Open item of batch 1): the mechanism has to be printed to measure `FIRST_LAYER`.
- **Walk and strength run only in the full check and in `verify.yml`**, not in every iteration.
- `mujoco` 3.10.0 and `coacd` 1.0.7 are pinned: newer ones have no macOS x86_64 wheel.

[↑ Contents](../build-log.md#contents)
