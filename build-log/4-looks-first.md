# Spider-Bot · Looks first

Part of the [build log](../build-log.md): its [contents](../build-log.md#contents), [open items](../build-log.md#open-items) and [glossary](../build-log.md#glossary).

## Looks first

The second design, started on 2026-11-17 because the first ([Legs and drive](3-legs-and-drive.md)) had drifted away from
the toy. Here the looks come first and the mechanism is fitted inside them. It went from a mock-up in simple shapes to
the real parts, rebuilt as parameters because the downloaded meshes could not be edited. The first print, at 70 % of
jenscolt's size, failed: the mechanism was too fine for the printer. So the robot was designed again from the top down
at full size (S 1.0): first the size, then the motion, then what could be simplified. Small test prints (coupons) then
set the fits. The robot itself is printed in [Final assembly](5-final-assembly.md).

These entries are shortened; the older ones link to their full text, and the rest are in this file's
[longer version](https://github.com/Morante-robotics/spider-bot-replica/blob/66a31c5/build-log/4-looks-first.md).

### Redesign: looks first

**Phase 3 · Mechanisms · 2026-11-17** · Status: ✅ done; carried out by the entries below

> **In short.** The robot had drifted away from the toy: the dome sat on a tall black base with the gear box under it,
> and the legs hung like stilts. Every design change also took days, because the checks chased under a millimetre and
> a degree on shapes that were not yet decided. So the design restarts looks-first, with three levels of detail so a
> change costs seconds, and the size is worked out again from the smallest motor and the button cells that can feed
> it. A coarse estimate puts the scale at 60 to 80 %, not 120 %. The next step is to measure the original toy.

<img src="https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/cad/chassis/images/plan-e.png?raw=true" alt="Part E mock-up of the robot, archived">

*Fig. 1 · The archived Part E mock-up. Look at the tall black base under the dome and at the thin legs: this is what
the redesign leaves behind.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/14d512996da3c506c01acb43c4fcb56bd19c3970/build-log/3-legs-and-drive.md#redesign-looks-first) (archived text, with steps, figures and data).

### N0 mock-up: the looks robot in simple shapes

**Phase 3 · Mechanisms · 2026-11-18** · Status: ✅ N0 look approved, N1 next

> **In short.** The first level of the redesign is built: a mock-up of the whole robot in simple shapes, with
> jenscolt's body and base at 60 %, eight legs shaped like his, the toy leg's motion, and the motor, six button cells
> and switch inside. One run draws four views and checks 24 crank poses in about 2 seconds. Every check is inside the
> 5 mm tolerance of this level, and the robot reads as the toy: the legs are thick and curved, the body sits low.
> Next is N1, the real looking parts as light meshes.

<img src="https://github.com/Morante-robotics/spider-bot-replica/blob/n2-on-meshes-2026-11-20/cad/mockup/images/n0-mockup.png?raw=true" alt="The N0 mock-up from four views: three-quarter, front, side and from below">

*Fig. 1 · The mock-up, default parameters, crank pose 0. Look at the thick legs rising level from the base and then
bending up to the knee, the blade coming down to the foot, and the base standing clear of the ground. The grey frame
is the ground plane.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/14d512996da3c506c01acb43c4fcb56bd19c3970/build-log/3-legs-and-drive.md#n0-mock-up-the-looks-robot-in-simple-shapes) (archived text, with steps, figures and data).

### N1 form: the real looking parts as light meshes

**Phase 3 · Mechanisms · 2026-11-19** · Status: ✅ N1 look approved, N2 next

> **In short.** The second level of the redesign is built: jenscolt's real body, eyes, base and legs at 60 %, simplified
> to light meshes, moving on the N0 motion with the motor, cells and switch inside. The legs are his own, stretched to
> reach N0's knee path, and each leg root has a window in the body and base. The 24-pose check passes within 1 mm
> (the legs graze the base by 0.4 mm), a run takes about 10 seconds, and Morante compared the views with his photo of
> the toy and approved the look. Next is N2, the print detail.

<img src="https://github.com/Morante-robotics/spider-bot-replica/blob/n2-on-meshes-2026-11-20/cad/mockup/images/n1-mockup.png?raw=true" alt="The N1 mock-up from four views: three-quarter, front, side and from below">

*Fig. 1 · The N1 mock-up, crank pose 0. Look at the real dome with its two eyes, two small eyes and front dome, at
the thick curved legs that now have jenscolt's shape, and at the base standing 12 mm off the ground. The windows are
hidden behind the legs. The grey frame is the ground plane.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/14d512996da3c506c01acb43c4fcb56bd19c3970/build-log/3-legs-and-drive.md#n1-form-the-real-looking-parts-as-light-meshes) (archived text, with steps, figures and data).

### N2 rev 5: the inside does not fit at 65 %

**Phase 3 · Mechanisms · 2026-11-19** · Status: ↩️ restarted from scratch ([Only the parametric parts measure](#only-the-parametric-parts-measure))

> **In short.** The N2 robot now runs on the design-rounds harness, and its plan was laid out again inside the
> unchanged look at 65 %. Nine layouts were tried and none fits: the best has its tightest pair 1.75 mm too close, and
> with real shapes instead of boxes 20 pairs still overlap. A sweep for the one scale at which everything fits and can
> be assembled found a second problem at 65 %: the motor sits over the spine cap, so the cap, its screws and the
> crankshafts cannot go in after it. Scale does not fix that, so N2 is paused until Morante decides how to change
> the assembly order.

<img src="https://github.com/Morante-robotics/spider-bot-replica/blob/n2-on-meshes-2026-11-20/cad/robot/images/plan-exploded.png?raw=true" alt="Exploded view of the N2 plan, rev 5: body, eyes, base, motor, gears, cell holders, switch and legs, with numbered labels (Spanish)">

*Fig. 1 · The plan, rev 5, exploded (labels in Spanish). Coloured blocks are parts not yet modelled; the grey bowl is
the base and the yellow shapes the legs. Look at the purple and green blocks crowded between the crankshafts and the
dome: that is where the fit fails.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/14d512996da3c506c01acb43c4fcb56bd19c3970/build-log/3-legs-and-drive.md#n2-rev-5-the-inside-does-not-fit-at-65-) (archived text, with steps, figures and data).

### Meshes become parameters

**Phase 3 · Mechanisms · 2026-11-20** · Status: ✅ parts converted

> **In short.** Building on jenscolt's STL meshes stopped working: the legs came out warped, the body is 102k
> triangles, a STEP sewn from a mesh weighs 50–180 MB, and scale and wall thickness cannot be changed apart.
> Morante decided to stay on build123d and convert every mesh into parameters once, keeping the meshes only as
> references. A new tool measures how far a rebuild is from its reference, and the eyes, base, body and legs are
> converted and pass (0.92, 0.83, 0.69, 0.89). N1 has to be rebuilt on these parts next.

<img src="../cad/carcass-jenscolt/images/conversions-vs-reference.png" width="640" alt="Four rows, each with jenscolt's mesh in grey on the left and the parametric rebuild in colour on the right: body, base, leg, eyes">

*Fig. 1 · Reference (grey) and rebuild (colour) of the body, the base seen from below, one leg (blade and arm) and the
three eyes, same view for both. The reference's scribbles and spikes are mesh noise; the rebuild is smooth. Look at the
body: the rebuild has the eye barrels, side scoop and rear lip but not the curved panel lines on top.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/14d512996da3c506c01acb43c4fcb56bd19c3970/build-log/3-legs-and-drive.md#meshes-become-parameters) (archived text, with steps, figures and data).

### Only the parametric parts measure

**Phase 3 · Mechanisms · 2026-11-20** · Status: ✅ done; N2 continues in [N2 round r00](#n2-round-r00-the-inside-and-the-leg-hold)

> **In short.** After the conversion, the N0 and N1 mock-ups and every N2 fit probe still measured jenscolt's
> meshes. They were removed, and N2 starts again from scratch on the four parametric parts; the approved motion
> (scale, crank, leg path) moved to a small module that reads no mesh. Checks now refuse an STL older than the model
> it was exported from, the fidelity limit grows with the part's size, and a part departs from a rule only through an
> exception Morante approves. Under the new limit the eyes and the leg blade pass; the leg arm and the base do not yet.

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/14d512996da3c506c01acb43c4fcb56bd19c3970/build-log/3-legs-and-drive.md#only-the-parametric-parts-measure) (archived text, with steps, figures and data).

### N2 round r00: the inside and the leg hold

**Phase 3 · Mechanisms · 2026-11-23** · Status: ✅ r00 is the robot, printing next

> **In short.** The robot's shells had taken 71 minutes to build and its fit check 19, and the design was stuck on
> tolerances of a few tenths of a millimetre in places that are not critical. Morante asked to relax them; with that,
> the inside (drive and power) was designed for the first time and the whole-robot check came out with 0 failing and
> 4 at tolerance of 318. The smoke check found one real fault: with the body on, a leg could slide outward along its
> crank pin and come off; a snap groove on the pin fixed it. The full `cad_verify` of the whole robot then passed
> with 0 failing, the looks judge gave 0.66 (threshold 0.6) and Morante said «se parece»: r00 is the robot, with no
> refine round, and he goes straight to printing it.

<img src="images/leg-x-hold-pin.png" alt="Three views of the real CAD: the robot without its body with one leg in orange, the leg's tube on its crank pin, and the leg slid off the pin">

*Fig. 1 · The leg hold. Left: the robot without the body, crankshafts in blue and one leg in orange. Middle: the
leg's tube seated on its crank pin, as it should be. Right: the same tube slid 6 mm outward and off the pin, which
nothing stops once the body is on. Real CAD, rendered from the exported parts.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/0900d34/build-log/4-looks-first.md#n2-round-r00-the-inside-and-the-leg-hold) (archived text, with steps, figures and data).

### Fast shells: clearances designed, not computed

**Phase 3 · Mechanisms · 2026-11-23** · Status: ✅ every build and check under 40 s, whole-robot check 0 FAIL

> **In short.** The base took 28 minutes to build and the body about an hour, because the room each leg needs was
> computed: hundreds of convex hulls around sampled leg points, cut one by one from curved skins. Each leg's room is
> now one simple prism whose outline is measured from the leg's motion, and each shell is one fuse and one cut. The
> base builds in 22 s, the body in 28 s and the check of the whole robot runs in 37 s with 0 failures (5 before).
> Morante chose the shapes on three comparison sheets.

<img src="images/speed-1-windows.png" alt="Base from four sides and a close-up: jenscolt's reference, the base with computed windows, the base with designed windows" width="720">

*Fig. 1 · Decision 1, the base windows: reference, computed (before), designed (accepted). The floors stay at the
same height; the thin posts the old pads left above the rim are gone.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/0900d34/build-log/4-looks-first.md#fast-shells-clearances-designed-not-computed) (archived text, with steps, figures and data).

### Front sensor removed, mouth closed

**Phase 3 · Mechanisms · 2026-11-24** · Status: ✅ done, before plating

> **In short.** jenscolt's front «sensor» (a ball on a stem hanging in the mouth) does nothing in the toy, so it is
> no longer placed. The mouth is now closed at the front face by a 1.2 mm panel flush with the body's skin, which also
> hides the body's two front snap fingers. Body valid, whole-robot check still PASS, 0 FAIL.

<img src="images/mouth-closed.png" alt="Front of the robot before and after">

*Fig. 1 · Left: before, with the stem and ball and the open mouth. Right: after (closer view), the panel closes the
front down to the base. The two views are at different zoom.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/0900d34/build-log/4-looks-first.md#front-sensor-removed-mouth-closed) (archived text, with steps, figures and data).

### Print plates by colour

**Phase 5 · Final build · 2026-11-24** · Status: ✅ plates made; batch 1 was printed, see [Batch 1 result](#batch-1-result-the-mechanism-is-not-printable-at-this-size)

> **In short.** The robot is printed in three colours, so the parts are split into one plate per colour: red for the
> body and the eight legs, yellow for the inner mechanisms, blue for the base. Every part is its own object, so
> Morante chooses in Bambu Studio which ones to print. The first batch is the test: the blue and yellow plates whole
> and only leg 4 from the red one, to see that the leg snaps onto its crank pin and that the M2 screws bite in
> their pilot holes. The rest of the red plate follows when leg 4 works.

<img src="https://raw.githubusercontent.com/Morante-robotics/spider-bot-replica/7ed087a/print/images/robot-yellow-inner.png" width="440" alt="Yellow plate: 17 inner parts">

*Fig. 1 · Yellow: the 17 inner parts, each labelled.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/0900d34/build-log/4-looks-first.md#print-plates-by-colour) (archived text, with steps, figures and data).

### Batch 1 result: the mechanism is not printable at this size

**Phase 5 · Final build · 2026-11-24** · Status: ❌ batch 1 failed as a robot; answered by the [top-down redesign](#top-down-redesign-phase-1-size-s-10)

> **In short.** Morante printed batch 1 (the blue base, the yellow inner plate and leg 3) at scale 0.70 and tried to
> assemble it. Two parts broke while he removed the support, and after two fixes the assembly still failed on five
> counts: no marks can be seen, the parts are tiny, they snap when touched, no gear turns and no screw or pin goes
> through its hole. Almost every size the design asks for is within one or two lines of the 0.4 mm nozzle, and the
> fits for it were assumed, never printed on a test piece. The next step is open: Morante chooses how to make the
> mechanism printable.

<img src="images/batch1-result-1.jpg" width="440" alt="The yellow inner parts assembled on the spine, seen from above">

*Fig. 1 · The inner assembly on the spine. The gears are there, but they do not turn.*

[Full entry](https://github.com/Morante-robotics/spider-bot-replica/blob/0900d34/build-log/4-looks-first.md#batch-1-result-the-mechanism-is-not-printable-at-this-size) (archived text, with steps, figures and data).

### Top-down redesign, phase 1: size S 1.0

**Phase 5 · Final build · 2026-11-26** · Status: ✅ S 1.0 chosen

> **In short.** After batch 1 failed, two attempts to thicken the mechanism part by part led nowhere. Morante stopped them
> and asked for a top-down approach: first how big the robot must be, then where everything goes, then what can be
> simplified. Phase 1 took the smallest features the printer had made well and scaled the robot to reach them. That needs
> 1.17 times jenscolt's size; Morante capped it at **1.0** (225 mm across the legs), and the rest is made up by thicker
> walls and gears with fewer, larger teeth.

His reason: «falta razonamiento espacial y te centras en solucionar problemas pequeños antes de saber qué tenemos que
hacer. Yo quiero una aproximación Top-down» (the work sits on small problems before knowing what has to be done).

#### Result

Scale S is the fraction of jenscolt's size; batch 1 was printed at 0.70.

| Feature | At S 0.70 | Smallest that printed well | Needs |
|---|---|---|---|
| Gear module (tooth size) | 0.6 | 1.0 | ×1.67 |
| Wall or plate | 1.2 mm, thinner in places | 2.0 mm | ×1.67 |
| Crank journal | Ø3 | Ø4 | ×1.33 |
| Screw | M2 | M3 | ×1.5 |
| Marks | dots Ø0.7 | engraved numbers, about 3 mm (not measured) | new type |

- What is thin is the mechanism and the base bowl; the legs and the body were already close to the minimum.
- Scaling alone reaches every minimum only at S 1.17–1.2: 271 mm across the legs and five times the weight.
- At S 1.0 the robot weighs 2.9 times what it did at 0.70 and the cranks need 4.2 times the torque. Below 1.0 the crank
  gears lose too many teeth, so 1.0 is also the floor.

#### Decisions

- **S 1.0**, Morante's cap. Whether everything fits is for phase 2.
- **The printable minimums become a check:** the 0.70 design fails it 28 times.

### Top-down redesign, phase 2: the whole mechanism turns at S 1.0

**Phase 5 · Final build · 2026-11-26** · Status: ✅ it turns, nothing had to move

> **In short.** The whole robot was rebuilt at S 1.0 with the printable minimums, without the small adjustments made at
> 0.70, and moved through 24 positions of the crank. No leg touches a shell or another leg, and what still overlaps does
> so by 0.40 mm at most. Nothing had to change place; those small overlaps are left for phase 3.

<img src="../cad/robot/images/phase2/top.png" alt="Top view of the robot with the swept volume of legs, cranks and gears over 24 poses">

*Fig. 1 · From above, cut at the motor axis. Light blue: where the legs go over a whole turn; the black outline is
the base and body. Notice that the motor (green), the cells and holder (purple) and the gears (orange) sit inside the
shells, clear of the leg sweep.*

<img src="../cad/robot/images/phase2/side.png" alt="Side view of the same sweep, with the motor above the gear train">

*Fig. 2 · The same from the side, cut at x = 0. The motor (green) is the top gear's neighbour; the cranks and gears
turn in the lower half, the cells and the switch toward the front (+y).*

#### Result

| | Value |
|---|---|
| Legs against shells and other legs | no overlap |
| Other overlaps | 0.40 mm at most, around the cranks and the axle screws |
| Weight | about 225 g printed, 255 g with hardware |
| Torque to lift the whole weight | about 0.09 kg·cm |
| Free room at the motor | 22 mm behind it, 17 mm above |
| Parts and steps going into phase 3 | 27 printed parts, 37 assembly steps |

#### Decisions

- **No large move:** deciding the size first made the room, and no fine adjustment was needed to get a mechanism that
  turns.
- The motor must give at least about 0.3 kg·cm at 3 V, and there is room for a larger one (N20) if needed.

### Top-down redesign, phase 3: simplify, and the leg joint

**Phase 5 · Final build · 2026-11-28** · Status: ✅ design passes the full check

> **In short.** Phase 3 cut the mechanism down to what a 0.4 mm nozzle prints well: three flat parts carry the drive with
> no support, every screw is M3 and the printed sleeves are gone. The one real problem left was the joint between each leg
> and its crank, solved by shaping the leg's end tube to the way the pin really tilts. The robot passes the full check, but
> nothing is printed at S 1.0 yet, so coupons come before the plates.

#### Steps

1. **Count:** 27 printed parts, 37 assembly steps, and 18 parts that need support.
2. **Simplify**, from a list Morante picked from: the drive as three flat parts screwed together, the gears straight on M3
   screws, and the cell holder free to come out without loosening a crank.
3. **Try without the double gear:** a pinion straight on an idler clears the body by 0.47 mm, but only if the gearbox face
   alone holds the motor. The double gear stays.
4. **Screws and marks:** button-head M3 screws where there is no room for a printed rim, and the numbers 1–4 engraved on
   the cranks.
5. **The leg joint.** The leg leans 12.5–17.9° on its crank pin, so the tube at its end has to flare, and neighbouring legs
   touched there (0.06 mm). Two attempts to repair the snap that broke in batch 1 made it worse, and Morante parked it.
   When he reopened it he picked a new shape (option D): the tube follows the pin's own tilt.
6. **Fit the tube to the real motion.** Measured over a whole turn, the pin tilts to one side only, so the old symmetric
   tube was up to 1.1 mm fatter than it needed to be. Each leg now has its own angle.

#### Result

| Gap | Value |
|---|---|
| Legs to base | at least 0.49 mm |
| Legs to body and gears | at least 0.60 mm |
| Leg on its crank pin | 0.25–0.26 mm |
| Wall of the leg's tube | at least 2.0 mm |

#### Decisions

- **Three-part flat drive, M3 screws only.**
- **Leg joint, option D:** a 6.3 mm grip on the pin and 2.0 mm walls.

### Pre-print review: spine stubs, a dropped snap and the kit

**Phase 5 · Final build · 2026-11-28** · Status: ✅ plates approved; the coupons print first

> **In short.** Before anything was printed, a second reader went over the plates. The review found two problems the full
> check had missed: three thin stubs on the spine, and a snap between base and body that had silently disappeared at S 1.0
> while every check passed. Both are fixed, and a new check fails on the old files. Morante judged the looks against the
> toy and accepted them.

#### Steps

1. **The mouth.** Its front panel came out empty, because one measure was still the 0.70 one. Fixed, with a check that the
   mouth is closed.
2. **Looks** (Fig. 1). Morante: «Se parece, adelante con lo siguiente». The legs splay wider than the toy's, the dome is
   smoother, the eyes flatter and the mouth wider.
3. **Spine stubs.** Three thin stubs could break. They were grown where the base leaves room; two on one side reach only
   59 % of the size asked for, so the spine is handled with care.
4. **The lost snap.** The code that places the base's snap ribs searched for the wall where it was at 0.70, missed it, and
   the ribs vanished. Every check measured the parts that were left. Now one check asks for each snap by name.
5. **Plates.** Six plates, 11 h 25 min in all. The base needs 33 % support, above the 20–30 % aimed for: «Acepto el 33%».

<img src="../cad/robot/images/phase3/looks-s1.png" alt="Jenscolt's toy above and the robot below in the same four views">

*Fig. 1 · Same four views, same frame. Top: jenscolt's toy. Bottom: the robot at S 1.0. Look at the wider leg splay, the smoother dome and the flatter eyes.*

#### Decisions

- **Spine stubs and base support** accepted as they are.
- **Print order:** the coupons first, the body–base snap before the others, then the robot
  ([kit 02](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/02-s1-coupons-and-plates)).

### Motor change: N10 07 to GA12-N20 3 V 100:1

**Phase 5 · Final build · 2026-12-01** · Status: ✅ model updated

> **In short.** The N10 motor the design was drawn for could not be found in its long 12 × 10 mm body: shops only had
> wider ones. Morante chose the GA12-N20 3 V 100:1, with the same section and shaft but 3 mm longer. The model was changed
> and still passes the full check.

#### Result

Sellers' figures at 3 V; current and speed are estimates at the robot's load of about 0.09 kg·cm.

| Option | Stall torque | Speed | Current | Verdict |
|---|---|---|---|---|
| N10 07 100:1 | 0.4 kg·cm | ≈ 74 rpm | ≈ 0.10 A | not found in shops |
| **GA12-N20 3 V 100:1** | 1.2 kg·cm | ≈ 90 rpm | ≈ 0.06 A | **chosen**: 24 mm long instead of 21 |
| Pololu LP 6 V 100:1 at 3 V | ≈ 0.37 kg·cm | ≈ 65 rpm, no load | ≈ 0.07 A | less margin |

A 50:1 gearbox has too little torque, and 210:1 or more is under 40 rpm.

#### Decisions

- **GA12-N20 3 V 100:1:** the only one in shops with margin on both torque and speed. Its extra length goes into free room,
  so no other part changes.

### Where to buy: AliExpress dropped, EU shops only

**Phase 5 · Final build · 2026-12-03** · Status: ✅ everything bought (2026-12-18)

> **In short.** Customs fees on AliExpress parcels into Spain, and a motor at 18.71 € on Amazon.es, made the first shopping
> list the dearest (over 97 €). Every item now comes from an EU shop, for about 66 or 79 €, and the design does not change.
> The list is in [`hardware.md`](../hardware.md).

#### Result

| Item | Before | Now |
|---|---|---|
| N20 motor, 3 V, 100 rpm | 18.71 € for one | pack of 2, 17.99 € |
| Conical springs, Ø7 to Ø4 | AliExpress | a kit of 10 sizes, 9.99 €: no EU shop sells the size alone |
| M3 screws | two packs, 14.90 € shipping | a kit of 4–20 mm, 11.99 € |
| Switch, connectors and cells | large packs | Leantec, one by one |

The gearbox ratio that gives 100 rpm at 3 V differs between makers (100:1, 150:1), so what counts is the speed, the 12 × 10 mm
body no longer than 26 mm and the Ø3 D-shaft.

#### Decisions

- **EU shops only.** Every substitute fits the model as it is.

### Coupons batch 1: results and the motor

**Phase 5 · Final build · 2026-12-10** · Status: ✅ fits set, except the leg snap ([batch 2](#coupons-batch-2-results))

> **In short.** Each coupon is one joint of the robot in the planned size and a step either side, so a fit is chosen by hand
> and not guessed. The body snap, leg turn, leg window and neighbour gap gave their numbers; the leg snap did not snap at
> any size, and the cell lid could not be tried. The N20 motor arrived, matches the model, and set its seat and its shaft
> hole.

#### Result

Gaps in mm on each side ([`measurements.csv`](../measurements.csv)).

| Coupon | Tried | By hand | Set |
|---|---|---|---|
| c11 body–base snap | rib 1.09 / 1.29 / 1.49 deep | all snap; the deepest holds best | 1.49 |
| c1 leg snap | three tubes, 0.29–0.46 of interference | none goes over the pin | batch 2 |
| c7 leg turning on its pin | 0.15 / 0.25 / 0.35 | rubs; turns; very loose | 0.25 |
| c9 leg window | 0.4 / 0.5 / 0.6 | none rubs | 0.5 |
| c8 gap between neighbours | 0.05 / 0.10 / 0.15 | only 0.15 comes apart | 0.15 |
| c6 engraved numbers | 0.3 / 0.5 / 0.7 deep | readable only at 0.7 | dots instead |
| c12 cell lid | lip 0.3 / 0.4 / 0.5 | could not be tried | batch 2 |
| c2 motor seat | 0.1 / 0.2 / 0.3 | 0.1 drops in and hardly rattles | 0.1 |
| c10 hole for the motor shaft | −0.10 / 0 / +0.10 | only +0.10 goes on, with a firm press | +0.1 |

<table><tr>
<td width="50%"><img src="images/s1-coupons-motor-1.jpg" width="400" alt="Gear 3 of coupon c10 pressed on the N20 shaft"></td>
<td width="50%"><img src="images/s1-coupons-motor-2.jpg" width="400" alt="N20 in the U 1 of coupon c2 with the gear on"></td>
</tr><tr>
<td><em>Fig. 1a · Coupon c10, gear 3 (+0.10) pressed on the N20's D-shaft; it stayed fixed.</em></td>
<td><em>Fig. 1b · Coupon c2, the N20 in U 1 (0.10 a side) with the gear on.</em></td>
</tr></table>

The motor measures as modelled: body 12.0 × 10.0 × 24.0 mm, shaft Ø3.0 and 10.0 long.

#### Decisions

- The robot is rebuilt with these fits and passes the full check.
- **The cranks are marked with dots,** one to four, because numbers blur at that depth.

### Coupons batch 2 results

**Phase 5 · Final build · 2026-12-10** · Status: ✅ leg snap set

> **In short.** Of four leg-snap tubes only the loosest (0.05 mm of interference) went on its pin; it holds and turns, so
> every leg uses it. The M3 screws did not go into any test hole, so the holes grow. Two risks were found on the way: some
> legs go on tilted, and the cell lid could not snap as designed.

#### Result

| Coupon | Tried | By hand | Set |
|---|---|---|---|
| c1 leg snap | interference 0.20 / 0.15 / 0.10 / 0.05 | only 0.05 goes on; it does not come off and turns freely | 0.05 |
| c11 body–base snap | rib 1.29 / 1.49 / 1.69 deep | the first pops off; the others hold | 1.49 |
| c3 room at the gear tips | 0.25 / 0.40 / 0.50 | jams; turns freely; rattles | 0.40 |
| c4 holes for M3 screws | Ø2.4–2.6 | no screw goes in | Ø2.8 (below) |
| c5 screw seats | Ø3.1 / 3.3 / 3.5 | passes from Ø3.3; the seats came out filled with support | Ø3.3 |

<table><tr>
<td width="50%"><img src="images/s1-coupons-batch-2-1.jpg" width="480" alt="Coupon c3 with two 10-tooth gears in pocket 2 and an M3 screw in one of them"></td>
</tr><tr>
<td><em>Fig. 1 · Coupon c3, pocket 2 (0.40): its two gears, one on an M3 screw, turn freely.</em></td>
</tr></table>

<table><tr>
<td width="50%"><img src="images/s1-coupons-batch-2-2.jpg" width="400" alt="Coupon c1 tube 4 on its crank pin"></td>
</tr><tr>
<td><em>Fig. 2 · Coupon c1 v2, tube 4 (0.05) on its pin: it went on, does not come off and turns freely.</em></td>
</tr></table>

#### Open risk: the snap on a tilted pin

The coupon was pushed on straight, but four legs reach their pin tilted 11–13°, which raises the interference to
0.157–0.184: more than the 0.10 that did not go on. Legs 1 and 6 can go on half a crank turn later, where they are
straight. Legs 0 and 4 cannot, because there the tube meets the base (Fig. 3). Morante had put the coupon's tube on
tilted by hand, so those two stay as they are, and he files the snap if one sticks.

<img src="images/s1-leg0-straight-push.png" alt="Leg 0 slid off its pin at crank pose 12 (tilted, clear) and at pose 0 (straight, the tube cuts into the base front in red)">

*Fig. 3 · Leg 0 near the base front, as it slides off its pin. Left: at crank pose 12, tilted 12.9°, clear. Right: at pose 0,
straight on its pin, its tube cuts into the base front (red).*

#### Decisions

- **Screw holes Ø2.8:** printed holes come out about 0.2 mm small, so a Ø2.5 hole was too narrow for an M3 to bite.
- **Cell lid:** both of its snaps pointed the same way, so a small shift freed them. Now they face each other. It is tried
  on the robot itself, with no third batch.

[↑ Contents](../build-log.md#contents)
