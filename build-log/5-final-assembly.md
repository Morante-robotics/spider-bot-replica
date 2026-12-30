# Spider-Bot · Final assembly

Part of the [build log](../build-log.md): its [contents](../build-log.md#contents), [open items](../build-log.md#open-items) and [glossary](../build-log.md#glossary).

## Final assembly

The robot as it is printed and put together, once the coupons had set its fits ([Looks first](4-looks-first.md#coupons-batch-2-results)).
Each step follows the public [assembly manual](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html),
which is made again with every design change, and the [3D viewer](https://morante-robotics.github.io/spider-bot-replica/)
shows the robot as it stands. The first robot plates (base, mechanism and leg 0) printed and went together, but the gear
train only turned after its bed-side faces were sanded by hand: the first layer prints wider than the model. Leg 0 snaps
on and the N20 motor turns the train. The body and legs printed next did not hold: the body rocks on the base, the LED has no opening and the legs spin about their crank pins ([batch 1b](#robot-batch-1b-body-and-legs-on-the-base)). The joint and the leg guide were redesigned and tested on coupon c14, whose front was too weak ([c14](#coupon-c14-the-body-base-joint)); the fix, thicker hooks and two M3 screws, was modelled and, with the leg guide, passed all 15 tests of its coupons ([c15 and g5](#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)). On 2026-12-18 the design checks were extended with strength and walking simulations ([Process](#process-lessons-from-a-physics-verified-robot)). On 2026-12-20 the project moved to robotics-harness v0.4.0 with the same check numbers, and coupon c14 was retired ([harness move](#process-the-project-moves-to-robotics-harness-v040)); the same day it moved on to v0.5.0 with the same numbers ([v0.5.0](#process-the-project-moves-to-robotics-harness-v050)). On 2026-12-21 it moved to v0.6.0, whose `rh sim` check shows the body seated and leg 3 at 10.2° ([v0.6.0](#process-the-project-moves-to-robotics-harness-v060)), and to v0.7.1 so that the full check passes ([v0.7.1](#process-the-project-moves-to-robotics-harness-v071)). The whole robot then jammed: the gear train was redesigned, greased, and the robot walked without its body. Closed and complete (2026-12-30), its legs turn in the air but it stops on the floor on its six button cells; stronger cells are next ([the new train](#the-jam-the-new-drive-train-and-the-whole-robot-closed)).

### Robot batch 1: the train jams until it is sanded

**Phase 5 · Final build · 2026-12-13** · Status: ✅ leg 0 and the motor work after sanding

> **In short.** Morante printed the three batch-1 plates (base, mechanism, leg 0) and assembled steps 1–18, 23, 27–32 and 36
> of [kit 04](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/04-s1-robot-batch-1). The gear train was hard to turn and jammed often. He took it apart and
> sanded the gear faces, the teeth, the crank journals, the spine slots and the support left in the transfer gear; after
> that it turns by hand and the N20 motor on 3 V turns it. Leg 0 snaps on, turns and stays on. Every bed-side gear face and
> journal needed sanding, so the first-layer flare is real.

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
| Turning sense | not verified then; counter-clockwise, confirmed 2026-12-18 ([Process](#process-lessons-from-a-physics-verified-robot)) |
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

### Robot batch 1b: body and legs on the base

**Phase 5 · Final build · 2026-12-15** · Status: 🔄 the body does not hold and the legs spin; joint and leg guide redesigned in code, not printed

> **In short.** Morante printed the body and the legs and put them on the base. The body does not hold: the two front snap
> fingers do not catch and it rocks. The LED has no opening behind the eyes, four holes in the body do nothing, and the legs
> spin about their crank pins. Every one of these passed the checks, so the checks were extended and the joint and the leg
> guide were redesigned ([4f62b80](https://github.com/Morante-robotics/spider-bot-replica/commit/4f62b80)); nothing is
> reprinted yet.

#### What Morante found

1. **No opening for the LED head in the eyes** (Fig. 1c): the eyes are closed domes.
2. **Two holes beside the eyes** go inside and do nothing (Fig. 1a, 1c).
3. **Two pin holes from the top** with nothing in the base to screw into (Fig. 1d).
4. **The body does not hold on the base**: the two front fingers do not catch and it rocks (Fig. 1b and the video).
5. **The legs spin about their crank pins** (Fig. 2a, 2b): nothing guides them.

<table>
<tr><td width="50%"><img src="images/robot-batch-1b-body-on-base-1.jpg" width="400" alt="The body on the base seen from the front: the eye domes and a hole beside them"></td>
<td width="50%"><img src="images/robot-batch-1b-body-on-base-2.jpg" width="400" alt="The body on the base seen from behind, the front edge standing off the base"></td></tr>
<tr><td><em>Fig. 1a · Body on the base: closed eye domes and a hole beside them.</em></td>
<td><em>Fig. 1b · Seen from behind, the body on the base.</em></td></tr>
<tr><td width="50%"><img src="images/robot-batch-1b-body-on-base-3.jpg" width="480" alt="Front of the body: two closed eye domes with a tube beside each"></td>
<td width="50%"><img src="images/robot-batch-1b-body-on-base-4.jpg" width="480" alt="The body seen from above: two round pin holes in its top"></td></tr>
<tr><td><em>Fig. 1c · Front: no opening for the LED, a tube beside each eye.</em></td>
<td><em>Fig. 1d · From above: two pin holes with nothing in the base under them.</em></td></tr>
<tr><td width="50%"><img src="images/robot-batch-1b-legs-hanging.jpg" width="400" alt="The legs hanging under the body"></td>
<td width="50%"><img src="images/robot-batch-1b-legs-on-mechanism.jpg" width="480" alt="The legs on the mechanism in the base, seen from above"></td></tr>
<tr><td><em>Fig. 2a · The legs hang under the body: they turn about their crank pins.</em></td>
<td><em>Fig. 2b · The legs on the mechanism, body off.</em></td></tr>
</table>

Video, body on the base (it rocks):

https://github.com/user-attachments/assets/b13e85ac-4c13-4cab-9756-4449ba1bb659

#### Why the checks passed it

| Fault | Why it passed |
|---|---|
| Body rocks, fingers do not catch | A part counted as held by a neighbour it only touched; nothing asked for fixed parts to sit on flat faces; the way on and off was checked as one straight move, not the tilt, slide and lift it is |
| LED hidden, holes with no function | No check asked what an opening is for, or whether an LED is seen |
| Thin plastic | Regions thinner than one nozzle line (0.4 mm) passed |

#### Decisions

- **New checks** (`verify.py`): RETAIN «by» in check 4 (a part is held only by the named part, within 0.3 mm / 1.0°); SEAT 16
  (fixed parts touch and do not interpenetrate: 0.002 mm³ outside the snap boxes, limit 0.05); OPENINGS / LED_VISIBLE 17
  (every opening is inside a declared one, 13 of 13; both big-eye LEDs are hit first by a ray from the front); NOZZLE 18 (no
  region over 5 mm² thinner than 0.4 mm); the rotation assembly paths (`joint.way_on_path()`).
- **Body-on-base joint** (`joint.py`): two Ø4 pins on the body at ±27° into sockets on the base, three flat seats (the two pin
  shoulders and a back pad), a back hook under a rib; the LED seat made and the useless holes closed. Numbers:
  [datasheet §0](../cad/robot/datasheet.md).
- **Leg guide** (`legguide.py`): 8 printed posts, one per leg, screwed from below into cups on the base, wedge supports under
  the cups, the body's leg notches raised. Approved by Morante at round r00; full check PASS, 0 FAIL; not reviewed yet.
- **Coupon c14** tests the joint before the body and base are printed again: [next entry](#coupon-c14-the-body-base-joint).

### Coupon c14: the body-base joint

**Phase 5 · Final build · 2026-12-16** · Status: ❌ the joint's front is too weak; fixed by A + C, proved in [c15](#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)

> **In short.** Coupon c14 cut the new joint from the real body and base into rings, printed in 1 h 04 (23.5 g). Morante:
> «engancha muy suavemente y se mueve ante cualquier fuerza»; in the video the body ring comes off at the front with one
> finger. The front hooks are too thin and their catch face prints rounded. The fix is thicker hooks with a 45° catch (A) plus
> two M3×6 screws from below (C); it is not modelled yet. Test 5, the pin without play, was not reported.

The coupon has five tests: put on tilted with
two clicks, no rocking, three stops, off by hand ten times, and the pin in the socket bar (rows 20 and 25 = 0.20 and 0.25 mm a
side). The pieces: a body ring, a base ring, a socket bar and a loose Ø4 pin.

#### Result

| Test | Result |
|---|---|
| 1 Put on tilted, two clicks | catches «very softly» and moves under any force |
| 2 Seats, no rocking | not reported |
| 3 Three stops | not reported |
| 4 Off by hand, 10 times | in the video the body ring comes off at the front with one finger; cycles not reported |
| 5 Pin in the socket bar (row 20 or 25) | not reported |

Video, the body ring coming off at the front:

https://github.com/user-attachments/assets/a8cd8d8b-1ec1-4a79-89d7-49a46324082b

Causes found in the design: the front hooks are 1.1 mm thick and 22 mm long and bend at about 0.6 N; their catch face prints in
the air and comes out rounded, so it lets go at 1–2 N (c11's printed sharp); nothing clamps the pins' 0.25 mm a side; and the
base's front rib is detached from the wall over a stretch.

#### Decisions

- **A + C** (Morante, 2026-12-16): **A** front hooks 2.0 thick with the catch face at 45°, which prints straight; **C** two M3×6
  screws from below that clamp the body to the base (M3 and not M2×6: nothing new to buy). An M3 does not fit inside a 4 mm
  finger: thicker fingers, or two bosses of their own at the front, put to Morante with a picture if neither fits. The base's
  front rib is joined to the wall along its length. The back tab (B) stays.
- Details: [datasheet §0](../cad/robot/datasheet.md).

### Process: lessons from a physics-verified robot

**Phase 5 · Final build · 2026-12-18** · Status: ✅ new checks pass; direction confirmed on the robot; speed still to film

> **In short.** DeepMind's write-up of its pumpkin robot («[Beyond Generating CAD: Building Physics-Verified Robots with
> Gemini and Antigravity](https://www.linkedin.com/pulse/beyond-generating-cad-building-physics-verified-robots-aaron-saunders-9zuic/)», Shlens and Saunders, LinkedIn, 2026-12-17) turned 43 of 65 human fixes into automatic checks.
> The same was done here: a library of the bought parts, a printability rule, a strength check and a walking check in a
> physics simulator, all run on every release. The robot passes them. In simulation it walks forward at 42.9 mm/s, and
> the simulation said the cranks turn the opposite way to what was written on 2026-12-13. Morante's powered test agreed.

#### What was added

- **Bought parts must have a shop.** A plan that uses a part no shop sells is refused. The first motor chosen had none and
  cost a redesign (2026-12-01).
- **Bought parts are modelled once** (`cad/cots/`: motor, cells, switch, screws, connector, LED), with their size, the space
  they need and where to buy them.
- **Printability.** Gear faces and journals that touch the bed get a 0.4 mm chamfer; the old gear train fails this rule
  (the first-layer flare Morante sanded off) and the new one passes.
- **Strength.** Snaps, gear teeth and thin sections are checked, and a finite-element run loads the parts. It fails the
  real past failures (the 1.2 mm motor plate, leg 3's thin plane, the leg-snap tubes) and passes their fixes. Six warnings
  remain: legs 2, 3, 6, 7 and the body fingers bend across the layers unlike their coupons, the cell-lid lips have no
  coupon, and two small gears are safe only below a stall. PLA is taken as 39 MPa along the layers and 19.5 across
  (assumed until a coupon measures it).
- **Walk.** MuJoCo drives the model with the motor's real torque-speed line and reports speed, tilt and contacts.
- **Viewer and manual** are remade at each milestone, not at each CAD change.

<details><summary>Commits and check numbers</summary>

| Commit | What | Check |
|---|---|---|
| 0d43578 | `rounds.py validate` refuses a bought part without a shop listing | plan |
| 3b1d9c9 | viewer and manual per milestone (`tools/fresh.py gate`) | |
| 6ab254f | `cad/cots/`, `cad/dfm.py` | 19 «bed chamfer»: crank 3 was 0.19 mm from the motor mount, now 0.20 |
| 57ee29d, 5868055 | strength (scikit-fem, gmsh) and `verify.yml` (CI) | 20 «strength»: 6 new WARN |
| 6aa818d | MuJoCo walk | 21 «walk» |

</details>

#### Result

| | Value |
|---|---|
| Full check | PASS, 0 FAIL, 85 WARN; 163 s on the Mac, 126 s on Linux (CI) |
| Walk, forward | 42.9 mm/s; 25.0 mm per crank turn (the legs' stride is 28.4) |
| Largest tilt | 1.2° |
| Motor margin | 3.31 with a 70 % train |
| Contacts | only the feet touch the table; no part-part contact over a turn at 1° |
| Tests | 114 pass; they fail on leads swapped (it backs off), a quarter-strength motor (it stalls) and a fatter leg post (it touches the leg) |
| Cold rebuild of the robot | 346 s |

- **Turning sense: counter-clockwise** seen from the robot's right side with the front to the left (the pins go down at
  the front). The 2026-12-13 rule (clockwise) came from reasoning and was never verified. Powered, the robot walks forward
  that way, as the walk check predicted (Morante: «el manual estaba equivocado y tiene que girar al revés para que el robot
  avance»). Open items, the assembly manual and [the batch-1 entry](#robot-batch-1-the-train-jams-until-it-is-sanded) are
  corrected.
- **Masses computed, not estimated.** Printed parts: grams of walls and infill per object from the sliced plates in
  `print/robot/` (`tools/print_report.py`); bought parts from datasheets (AG13 cell 1.85 g, N20 10 g). The robot weighs
  273 g, not the 466 g first estimated. The base and body changed after their plates (base +66 % volume), so their mass is
  the plate's density times today's volume; a scratch re-slice gave base 24.2 g (model 30.1) and body 68.3 g (model 70.3).
- The speed is still a prediction: friction 0.35 and the motor curve are estimated.
- **The model is published** for anyone to open in MuJoCo: a [download](https://github.com/Morante-robotics/spider-bot-replica/releases/download/mujoco-latest/spider-bot-mujoco.zip) that CI remakes with every CAD change; see
  [The MuJoCo model](../sim/README.md#the-mujoco-model).

<img src="../sim/images/walk.gif" width="480" alt="The robot walking in MuJoCo">

*Fig. 1 · The walk check, from the published model. It advances along its front (−Y) at 42.9 mm/s.*

#### Decisions

- **Chamfer applied in code** (the Open item of batch 1): the mechanism has to be printed to measure `FIRST_LAYER`.
- **Walk and strength run only in the full check and in `verify.yml`**, not in every iteration.
- `mujoco` 3.10.0 and `coacd` 1.0.7 are pinned: newer ones have no macOS x86_64 wheel.

### Coupons c15 and g5: the joint front and the leg guide

**Phase 5 · Final build · 2026-12-20** · Status: ✅ all 15 tests pass; motor, spring and screw heads taken at their design values

> **In short.** One plate, c15 (the new front of the body-on-base joint: 2.0 mm hooks with a 45° catch and two M3×6
> screws from below) and g5 (the leg guide: a screwed post and a sliding leg stub), printed in 58 min (18.0 g). Morante
> ran its 15 tests: «Las pruebas salen bien».
> Every test passes its criterion. He wrote down no readings and took no photos or video, so the log has only
> pass. The joint and the leg guide can go into the new body and base.

Coupon c14 came off with one finger ([c14](#coupon-c14-the-body-base-joint)); [datasheet §0](../cad/robot/datasheet.md)
holds the redesign and its numbers. c15 is cut from the real body and base, g5 from the real post, cup and leg. The kit
also asked for a caliper step (the motor, a spring and a screw head), which was not done (Decisions).

#### Result

| Coupon | Tests | Passes if |
|---|---|---|
| c15 | 7 | two clicks; the 0.1 feeler enters under none of the 4 seats; screws in and out 10 of 10 with no crack; 2 kg at the rim and the 0.2 feeler stays out; off by hand only when unscrewed; the feeler enters at no rib; the seam shifts 0.1 or less under 10 N in four directions |
| g5 | 8 | post seats on its cone in both cups; screws 5 of 5 with no crack; the stub stops within ±10° and rolls 0.084 × distance or less; it slides free; cap gap 0.6–1.0; 2 kg for 1 minute with no crack and no give |

All 15 pass (Morante, 2026-12-20). Not recorded: forces, angles, the cap gap in mm, the sag of the slot bridge and of the
left cup's roof, or the number of cycles.

#### Decisions

- **Joint A + C and the leg guide are proved on coupons**; the next print is the new body and base ([Open items](../build-log.md#open-items)).
- **No photos** for these coupons (Morante: «No hace falta fotos para esta probeta»).
- **The motor, spring and screw-head readings are the design values** (Morante: «Cerramos el paso sin ellos y damos las medidas por buenas»):
  N20 12 × 10 with a Ø3 D-shaft 10 long, conical spring Ø7 → Ø4 flat at 2.0, ISO 7380 M3 head Ø5.7 × 1.65. The first
  assembled robot is the check. He has all the hardware ([hardware.md](../hardware.md)).
- **Lesson, the pieces picture:** the first version of the kit drew the pieces top-down in robot orientation under «as printed», and
  Morante could not match them to his parts. `pieces()` in `make_figures.py` now renders them from the plate's 3MF in bed
  orientation; the kit was rebuilt in both languages.

[↑ Contents](../build-log.md#contents)

### Process: the project moves to robotics-harness v0.4.0

**Phase 5 · Final build · 2026-12-20** · Status: ✅ full check passes with the same numbers; coupon c14 retired

> **In short.** The project's own tools now come from [robotics-harness](https://github.com/Morante-robotics/robotics-harness)
> v0.4.0 (the `rh` commands, agents and skills). The full check of the robot gives the same numbers as before: 274 g,
> 42.9 mm/s forward, 25.0 mm per crank turn, torque margin 3.30. The move found one silent fault: a stale import had
> dropped the nine power parts from the check, and it still passed. Coupon c14 is retired so the coupons build again.

#### What changed

- **The harness replaces the project's copies** (`tools/`, `cad/common.py`, `cad/METHOD.md`, `viewer/`, `sim/watch.py`,
  the step kits' `make_figures.py`); git history keeps them. The template's shared files are copied as they are (hooks,
  CI workflows, `.gitignore`, `AGENTS.md`, `cad/_template`, `build-log/STYLE.md`). The project adapts to the harness,
  never the other way round; only what any project would want goes upstream.
- **Upstream from here:** the live viewer is now `rh viewer` in the harness. CI publishes it on
  [Pages](https://morante-robotics.github.io/spider-bot-replica/), and the README's «Start here» still reads right. Two
  more lessons are in [a pull request](https://github.com/Morante-robotics/robotics-harness/pull/13) for the next
  release: every option reaches the owner's choice and none is dropped on a test that cannot represent it; a stale STL is
  decided by its sources' contents, not by file dates (a merge had made every STL look stale).
- **Kits and the assembly manual are English only**; the Spanish copies are gone. The manual was remade with `rh kit`
  and reads the same (58 steps, same text); the wiring picture and five glossary terms moved into
  `kits/assembly-manual/notes.json`.
- **The MuJoCo model download** is now `mujoco-model.zip` (`robot.xml`) in the `mujoco-latest` release
  ([sim/README.md](../sim/README.md#the-mujoco-model)).

<img src="../sim/images/walk.gif" width="480" alt="The robot walking in MuJoCo">

*Fig. 1 · The robot walking in MuJoCo (the clip of 2026-12-18); the check after the move gives the same 42.9 mm/s.*

#### Result

| | Before | After |
|---|---|---|
| Full check, `cad/robot` | PASS, 0 FAIL, 93 WARN | PASS, 0 FAIL, 93 WARN |
| Mass | 274 g | 274 g |
| Walk, forward | 42.9 mm/s | 42.9 mm/s |
| Per crank turn | 25.0 mm | 25.0 mm |
| Motor margin | 3.30 | 3.30 |

- **The silent fault.** A stale import dropped the nine power parts from the check: it read 250 g and still passed.
  Found by comparing the two reports. A broken import inside a spec now fails the run instead of being skipped.
- `WALK["reference_stride"]` is 16.08 mm a turn (the toy leg at this scale) and replaces the old comparison.
- **Coupon c14 retired.** It was the first body-on-base joint (printed and tested 2026-12-16; it taught
  `fits.PIN_SOCKET`). The joint changed to A + C ([c15](#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)) and c14 no
  longer cut from today's body, so `cad/coupons` could not build (already so on `main` before the move). Without it the
  coupons build and `rh verify cad/coupons/verify.py` passes (0 failures, 25 warnings); CI now checks «robot coupons».

#### Decisions

- **The optimizer's four speed proposals were discarded** (Morante): three went against the harness's method or
  template, one only hid slowness.
- **The build time limit is off on this computer** (`harness.local.toml`, `[compute] budget_s = 0`, a harness setting);
  the base builds in about 284 s.

[↑ Contents](../build-log.md#contents)

### Process: the project moves to robotics-harness v0.5.0

**Phase 5 · Final build · 2026-12-20** · Status: ✅ same numbers; nothing printed

> **In short.** The project's tools now come from [robotics-harness v0.5.0](https://github.com/Morante-robotics/robotics-harness/releases/tag/v0.5.0)
> (`pyproject.toml` pin, `uv sync`) and the Claude Code plugin is 0.5.0 too: `rh doctor` passes with no warning. The
> plugin's update first failed (it fetched GitHub over SSH, with no key on this computer) and now goes over HTTPS. The
> numbers did not move.

#### What changed

- **STLs are judged stale by their sources' contents, not by dates**: each STL has `out/<part>.sources.json`. The robot
  and the coupons were rebuilt once (40 and 15 stamps, 171 s and 70 s).
- **After assembly, tests in stages**, each with its «stop if»: unpowered, first power off the table, first walk.
  Calibrating the simulation on the real robot (`WALK["measured"]`, `rh walk --compare`) is optional and offered once,
  after the first walk.
- The harness roadmap now lists what DeepMind's robotics plugins offer the domains to come (electronics, servo safety,
  locomotion).

#### Result

| | v0.4.0 | v0.5.0 |
|---|---|---|
| `rh walk cad/robot/verify.py` mass (computed) | 274.3 g | 274.3 g |
| Walk, forward | 42.9 mm/s | 42.9 mm/s |
| Per crank turn | 25.0 mm | 25.0 mm |
| Motor margin | 3.30 | 3.30 |
| `rh verify --smoke` | | PARTIAL PASS, 0 failures, 36 warnings |

#### Decisions

- **Calibrating stays optional** for this robot (Morante); no other plugin idea is applied now.

[↑ Contents](../build-log.md#contents)

### Process: the project moves to robotics-harness v0.6.0

**Phase 5 · Final build · 2026-12-21** · Status: ✅ behaviour simulated; leg 3 play judged at the first walk

> **In short.** In ten sessions (2026-12-04 to 20) Morante was asked about 44 questions, about half of them engineering the
> coordinator could decide, and coupons c14, c15 and g5 tested behaviour a simulation can show.
> [robotics-harness v0.6.0](https://github.com/Morante-robotics/robotics-harness/releases/tag/v0.6.0) changes both, and
> the project now uses it. A new check simulates the robot with parts held by contact only: the body stays seated under a
> 10 N push, and leg 3 turns 10.2° on its post, which Morante accepts until the first walk.

#### What changed

- **Harness v0.6.0** ([PR #16](https://github.com/Morante-robotics/robotics-harness/pull/16)): a product brief
  (`harness.toml` `[product]`, from an interview); only four kinds of question reach the owner (buy, looks, result,
  scope), engineering is decided and listed as «Decided»; two approvals per step (the plan, in plan mode, and the final
  shape); coupons only for questions that depend on the print (`why_print`); check 22, `rh sim`, runs behaviour scenarios
  with parts held by contact only.
- **This repo** (commit ddeb60f, then the pin): `[product]` filled from Morante's decisions and the 2026-12-21 interview;
  `pyproject.toml` pins v0.6.0 (`uv.lock` updated); `rh doctor` gives 0 FAIL, 0 WARN. `cad/robot/verify.py` has a SIM
  section with four scenarios; contacts are modelled within 0.2 mm of the real surface, and a run takes about 9 min with
  the hull cache in `cad/robot/out/mjcf/hulls` (not in git).

#### Result

| Scenario | Result | Limit |
|---|---|---|
| Legs guided while walking, each with its post only | 3.8–7.6°; leg 3 11.8° | 10° (WARN, leg 3) |
| Corner legs as built (post + body + base) | leg 0 3.9°; leg 3 10.2° | 10° (WARN, leg 3) |
| Body on the base upside down, 10 N at the front | moves 0.14 mm / 0.1°; seated 0.23 mm from design | 0.3 mm / 1° |

A 10° turn is about 16 mm at the foot.

- **Caveats.** The front screws are rigid in the model, so their thread grip stays the question of c15's coupon. Batch 1b's
  failure is not reproduced on today's geometry (body and base were redesigned since); without the posts legs 0 and 3
  stay at 9.5° and 12.0°. The harness's synthetic test shows a leg with no guide spinning (134°).

#### Decisions

- **Product brief (Morante):** hidden faces are free for engineering; screw heads show underneath and on the sides, none
  from above; tools are fingers, a 2 mm hex key or screwdriver and a soldering iron, no glue; leg play of 10° is judged at
  the first walk.
- **Leg 3 stays at 10.2° (WARN)**, accepted by Morante until the first walk.

[↑ Contents](../build-log.md#contents)

### Process: the project moves to robotics-harness v0.7.1

**Phase 5 · Final build · 2026-12-21** · Status: ✅ full verify passes in CI's terms (0 failures)

> **In short.** The first CI run of the new behaviour check failed five times on a model artefact, not on the robot. Each
> front screw overlaps its Ø2.8 pilot by design (the thread it cuts), and rigid contact turned that overlap into some
> 30 N pressing on the body. [robotics-harness v0.7.1](https://github.com/Morante-robotics/robotics-harness/releases/tag/v0.7.1)
> fastens such a designed overlap where it was designed, and the full `rh verify` passes.

#### What happened

- CI's full `rh verify` (the local runs had been `rh sim` and the smoke check, which do not turn contact forces into
  section loads) gave 5 failures: four body sections at the front fingers under «33.1 N» from the front screws
  (44.5 MPa against 20 allowed), and the body moving 0.31 mm under the 10 N push (limit 0.3; 0.14 mm on the Mac). The
  force was the same upside down and pushed: a preload from the overlap, not a load.
- Harness v0.7.1 ([PR #18](https://github.com/Morante-robotics/robotics-harness/pull/18)): a pair declared in
  `ALLOWED_CONTACT` that overlaps at the design pose is welded where it was designed instead of touching. Here that is
  the two front screws in the body (0.18 mm) and the body rim on the base ledge (0.10 mm, the press fit of coupon c1).
- This repo: pin v0.7.1 (with 0.7.0 in between); `[owner] chat_language` and `docs_language` removed, since the
  harness no longer reads them; `rh doctor` 0 FAIL, 0 WARN; tests 16 passed.

#### Result

| Check | Before (v0.6.0, CI) | Now (v0.7.1) |
|---|---|---|
| Full `rh verify` | FAIL, 5 failures | PASS, 0 failures (92 warnings) |
| Body on the base, upside down | ok | stays put, fastened at its screws and rim |
| Body on the base, pushed 10 N | 0.31 mm, FAIL | 0.15 mm / 0.1° |
| Legs walking | leg 3 10.2° (accepted) | unchanged |

- **Caveat.** With the body fastened at its screws and rim, the two body scenarios now say only that the body stays if
  those fits hold. Whether they hold depends on the print: coupons c1 and c15 answered that, and the robot will.
- The body numbers in the [v0.6.0 entry](#process-the-project-moves-to-robotics-harness-v060) (seated 0.23 mm, moves
  0.14 mm) came from that preload; this entry replaces them.

[↑ Contents](../build-log.md#contents)

### The jam, the new drive train and the whole robot closed

**Phase 5 · Final build · 2026-12-30** · Status: 🔄 closed and complete; the legs turn in the air, on the floor it stops

> **In short.** With the whole mechanism in, the robot moved in jerks or not at all. A new motor clamp did not cure it;
> tests on the bench put the jam in the gear train, which was redesigned: the motor straight onto the train, bigger
> slanted teeth. Greased, it turns without a jam and the robot walked straight without its body. Closed and complete,
> on its six LR44 cells the legs turn in the air, but **on the floor it stops and the red eyes go out**.

**Words used here.** LR44 (also sold as AG13) is a 1.5 V button cell; the robot carries six, giving 3 V. The crank speed
is how fast the legs cycle, counted in turns per minute (rpm) on video. AAA cells were used outside the robot, on leads,
as a firmer supply for tests.

#### Steps

1. **Motor clamp (2026-12-24).** The N20 motor tilted in its U-shaped seat; held straight with a finger it ran well. One
   part was redesigned to wrap the motor, with the same screw. With it, and three AAA cells outside (4.5 V), the robot
   still jerked and jammed. Fig. 2d shows the work on the bench.
2. **A second cell holder, never printed (2026-12-27).** The six cells gave 2.4 to 2.7 V and did not move the legs, so a
   holder for nine was modelled. It waited for the jam and was dropped with the new train.
3. **Jam tests (2026-12-28).** At 3 V outside, the motor saw 2.5 to 3.0 V while it jerked, worst in one stretch of each
   turn: friction, not the supply. A loose clamp changed nothing. Without four of the leg posts the legs caught each
   other, so those two tests said nothing. By hand, motor out, one stretch blocked. With the train jammed every leg moved
   freely and the cranks were hard to turn: **the jam was in the train**. The simulation had
   blamed the legs on their posts; that was an error of the simulator, fixed since (robotics-harness 0.10.0).
4. **The cause in the design.** A crank gear and an idler wedge when their axes come 0.4 mm closer, which is as much as
   their own play allows. Both had 10 teeth, so the same pair met every turn. The cranks printed lying down, with support
   on their teeth.
5. **New train.** The double gear is gone: a pinion on the motor drives the second idler directly (Fig. 1). Cranks have 10
   teeth, the three idlers 9, the pinion 8, all slanted (helical) at 40° and larger (module 1.4, the usual measure of
   tooth size). Each crank and its gear are two parts, so the teeth print upright without support. Motor, holder and
   pinion go in as one unit. In the simulator at 3 V the old train stopped within 0.3 turns, the new one made 10 turns
   each way.

<img src="../cad/train/images/plan-exploded.png" alt="Exploded view of the new train: spine, cranks and their gears, idlers, screws, caps, and motor, holder and pinion as one unit">

*Fig. 1 · The new train, numbered in assembly order. The motor's pinion (blue) meshes with an idler (green); there is no
double gear. The caps are drawn as planned, before their ears were thickened.*

<table>
<tr>
<td width="50%"><img src="images/train-crank-rub.jpg" width="400" alt="Close-up of the old train: axle screw heads next to the leg roots"></td>
<td width="50%"><img src="images/front-cap-broken-ear.jpg" width="400" alt="Front cap of the new train with one ear broken off at its root, still on its screw"></td>
</tr>
<tr>
<td><em>Fig. 2a · The hand test on the old train: a crank seemed to rub near the axle screws. After looking closer, the
screws were ruled out and the gears taken as the cause.</em></td>
<td><em>Fig. 2b · New train: the front cap's ear broke straight across a layer at its root and hangs on its screw.</em></td>
</tr>
<tr>
<td width="50%"><img src="images/old-cell-holder.jpg" width="400" alt="Old cell holder with six LR44 cells, springs and soldered strips"></td>
<td width="50%"><img src="images/old-train-rebuild.gif" width="400" alt="Time-lapse from above: hands take the robot's mechanism apart and put it back together on the bench"></td>
</tr>
<tr>
<td><em>Fig. 2c · The old holder used on the bench: six LR44 in three columns of two. The springs had to be trimmed and
the cells pushed in with a lever.</em></td>
<td><em>Fig. 2d · The old train taken apart and put back, in time-lapse. The base comes off with the legs still on
their cranks; at the end the motor is wired to the three AAA cells outside.</em></td>
</tr>
</table>

6. **On the bench (2026-12-29).** The new train turned without a jam. Dry, it braked the motor hard; greased with
   petroleum jelly it turned much faster, on the same cells and the old holder:

   | Six LR44, no legs | Crank speed |
   |---|---|
   | Motor alone, out of the train (motor speed) | 87 rpm |
   | Train dry (motor at 48 rpm) | 38 rpm |
   | Train greased, one way / the other | 62 / 58 rpm |
   | Train dry, three AAA outside (4.5 V) | 86 rpm |

7. **Three fixes in the design.** The broken ear: both caps got thicker ears, wider at the root, with a lead-in for the
   screw tip. The pinion was very hard to press onto the motor shaft: its bore is now 3.3 mm with a short 3.2 mm land.
   The cell holder's tab was made thicker, its room for the springs 2.8 mm, and its lid now closes with two legs that
   run along the print layers (the old thin lips broke twice). Lid ends are opened by pulling them outward, never up. The new caps, holder
   and lid were printed and fitted; the pinion already on the motor stayed.
8. **The robot without its body (2026-12-29),** greased, with the new holder and lid: it walks straight and does not stop.
   One column of cells first made no contact; repaired, the six gave about 2.8 V in the holder.

   | Whole robot, no body | Crank speed |
   |---|---|
   | Three AAA outside (4.5 V, not the same voltage as the cells) | 79 rpm, steady |
   | Six LR44, one column without contact | 28 to 29 rpm, hardly advances |
   | Six LR44, contact repaired | 38 falling to 32 rpm in 17 s |

9. **Closed (2026-12-30):** electronics, eyes and body on.

#### Result

<table>
<tr>
<td width="50%"><img src="images/train-greased.gif" width="320" alt="The greased new train turning on the bench"></td>
<td width="50%"><img src="images/walk-open-3aaa.gif" width="420" alt="Robot without body walking on an external AAA holder"></td>
</tr>
<tr>
<td><em>Fig. 3a · The new train greased, on six LR44, no legs.</em></td>
<td><em>Fig. 3b · Without the body, walking on three AAA outside (4.5 V).</em></td>
</tr>
<tr>
<td width="50%"><img src="images/walk-open-lr44.gif" width="340" alt="Robot without body walking on its own six LR44 cells"></td>
<td width="50%"><img src="images/closed-in-air.gif" width="320" alt="Closed robot held in the hand, legs turning and red eyes lit"></td>
</tr>
<tr>
<td><em>Fig. 3c · Without the body, walking on its own six LR44.</em></td>
<td><em>Fig. 3d · Closed, held in the hand: the legs turn and the eyes light.</em></td>
</tr>
<tr>
<td width="50%"><img src="images/closed-on-floor.gif" width="320" alt="Closed robot on the floor: it stops and its eyes go out"></td>
<td width="50%"></td>
</tr>
<tr>
<td><em>Fig. 3e · Closed, on the floor. The eyes are lit while it is lifted; set down, the legs move for a moment, then it
stops and the eyes are out.</em></td>
<td></td>
</tr>
</table>

| Expected | Got |
|---|---|
| The legs turn without jamming | yes, in the air and, without the body, on the floor |
| It walks closed and complete | **no: on the floor it stops and the eyes go out** |
| It walks 1 m (the goal of phase 5) | not reached: phase 5 stays open |

The eyes going out shows that the cells' voltage sags under load. That this is the only cause is not proved: the motor's
current has not been measured.

The switch could also hardly be reached from outside: the pocket inside holds it well, but the opening in the body had to
be scraped wider by hand. For the next print the opening is 6.6 mm wide at the switch and flares to between 12 and 16 mm at the
skin, so a finger reaches the lever from either side; the pocket stays the same. The check only tried a finger from inside, so it
had passed: now it also tries one from outside, and the old body fails it. Not printed yet.

#### Decisions

- **New drive train** in place of the double gear, and grease on it (petroleum jelly).
- **Cells next:** SR44W (also sold as 357) in the same holder, a silver-oxide cell of the same size made for higher
  current. If they fall short, three AAA cells inside the body in place of the LR44 holder.

[↑ Contents](../build-log.md#contents)
