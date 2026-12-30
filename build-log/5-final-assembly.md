# Spider-Bot · Final assembly

Part of the [build log](../build-log.md): its [contents](../build-log.md#contents), [open items](../build-log.md#open-items) and [glossary](../build-log.md#glossary).

## Final assembly

The robot printed and put together, once the coupons had set its fits. The gear train jammed until it was sanded; then
the body rocked on its base and the legs spun about their pins, so both joints were redesigned and proved on coupons.
With everything in, the train jammed again and was replaced by a new one with bigger, slanted teeth. Closed on alkaline
cells it stopped on the floor; on silver-oxide cells it walks. That robot is **Mark I**, finished on 2026-12-30.

The [assembly manual](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html) and the
[3D viewer](https://morante-robotics.github.io/spider-bot-replica/) show the robot with the lighter body, which has not
been printed ([Mark I](#mark-i-silver-oxide-cells-and-it-walks)). These entries are
shortened; the [longer version](https://github.com/Morante-robotics/spider-bot-replica/blob/66a31c5/build-log/5-final-assembly.md)
is in git.

### Robot batch 1: the train jams until it is sanded

**Phase 5 · Final build · 2026-12-13** · Status: ✅ works after sanding

> **In short.** Morante printed the base, the mechanism and leg 0, and assembled them. The gear train was stiff and
> jammed often: the first printed layer comes out wider than the model, so the faces that lay on the bed rub. Once sanded,
> it turns by hand and the N20 motor turns it on 3 V. Leg 0 snaps on, turns and stays on.

#### Steps

1. Print the three plates and assemble the mechanism with leg 0
   ([kit 04](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/04-s1-robot-batch-1)).
2. Turn the train by hand: stiff, and it jams.
3. Rule out the assembly: the three idlers are identical, and a crank one tooth off (36°) still turns freely.
4. Take it apart and sand the gear faces, the teeth, the crank journals and the spine's slots, and clear the support left
   in one gear (Fig. 1).
5. Put it back: by hand (Fig. 2), then with the motor at 3 V and leg 0 on (Fig. 3).

#### Result

_Fig. 1a · Sanding a gear face and the teeth._

https://github.com/user-attachments/assets/5c7cf2b8-ccd1-4a05-8b02-cf9eb52f1707

_Fig. 1b · Sanding the crank journals and the spine slots._

https://github.com/user-attachments/assets/8d15bc6a-25e8-450a-a8aa-f7fc02d5d04c

_Fig. 2 · The sanded train turned by hand in the base: smooth._

https://github.com/user-attachments/assets/5d0409a8-e37a-4f10-bb64-bd43960fb323

_Fig. 3 · The N20 at 3 V turns the train, leg 0 on._

https://github.com/user-attachments/assets/faed2cda-252a-4be7-82f5-22504f14cc46

| Works if | Result |
|---|---|
| Leg 0 snaps on, turns, does not fall off | yes |
| Both keel screws bite their Ø2.8 holes | yes |
| The train turns by hand, motor out | only after sanding |
| The motor turns the train | yes, at 3 V |

**A mistake in the kit:** it asked to turn a crank by hand with the motor in, which forces the motor's 100:1 gearbox
backwards. The hand test now comes before the motor.

#### Decisions

- The next gears get a 0.4 mm chamfer on the edges that touch the bed, so they need no sanding.
- Leg 0 works, so the body and the other seven legs are printed next.

### Robot batch 1b: body and legs on the base

**Phase 5 · Final build · 2026-12-15** · Status: ❌ body rocks, legs spin; fixed in [c15 and g5](#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)

> **In short.** With the body and all the legs on, five faults showed up. The worst: the body does not hold on the base,
> and the legs spin about their crank pins because nothing guides them. The design checks had passed all of it, so the
> checks were extended, and the body joint and the legs' guide were redesigned.

#### Result

1. **No opening for the LEDs:** the eyes are closed domes (Fig. 1c).
2. **Two holes beside the eyes** do nothing (Fig. 1a, 1c).
3. **Two holes in the top** have nothing under them to screw into (Fig. 1d).
4. **The body rocks:** its two front snap fingers do not catch (Fig. 1b and the video).
5. **The legs spin about their crank pins** (Fig. 2a, 2b).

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

**Why the checks passed it.** A part counted as held by any neighbour it touched, nobody asked what each hole was for or
whether the LEDs could be seen, and plastic thinner than one nozzle line (0.4 mm) was allowed. Each of these is now a
check.

#### Decisions

- **New body joint:** two Ø4 pins, three flat seats so it cannot rock, and a hook at the back. The LED openings are made
  and the useless holes closed.
- **Leg guide:** eight printed posts, one per leg, screwed to the base from below; each leg slides on its post.
- The joint is tested on a coupon before the body and base are printed again.

### Coupon c14: the body-base joint

**Phase 5 · Final build · 2026-12-16** · Status: ❌ too weak at the front; fixed in [c15](#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)

> **In short.** Coupon c14 is the new joint cut from the real body and base as two rings (1 h 04, 23.5 g). It does not
> hold: «engancha muy suavemente y se mueve ante cualquier fuerza» (it catches very softly and moves under any force).

#### Result

The body ring comes off at the front with one finger:

https://github.com/user-attachments/assets/a8cd8d8b-1ec1-4a79-89d7-49a46324082b

The front hooks are too thin (1.1 mm thick, 22 mm long: about 0.6 N bends them), and the face that catches prints in the
air and comes out rounded, so it lets go at 1–2 N. The other tests of the coupon were not reported.

#### Decisions

- **Thicker hooks:** 2.0 mm, with the catching face at 45°, which prints clean.
- **Two M3×6 screws from below** clamp the body to the base. M3 because it is already in the workshop.
- The coupon was retired on 2026-12-20: the joint it was cut from no longer exists.

### Process: lessons from a physics-verified robot

**Phase 5 · Final build · 2026-12-18** · Status: ✅ walks in simulation; real speed in [Mark I](#mark-i-silver-oxide-cells-and-it-walks)

> **In short.** DeepMind's write-up of its pumpkin robot («[Beyond Generating CAD: Building Physics-Verified Robots with
> Gemini and Antigravity](https://www.linkedin.com/pulse/beyond-generating-cad-building-physics-verified-robots-aaron-saunders-9zuic/)»)
> turned 43 of 65 human fixes into automatic checks. The same was done here: the design is now checked for strength and
> made to walk in a physics simulator (MuJoCo) before it is printed. The simulation also showed that the cranks turn the
> opposite way to what this log said, and the real robot agreed.

#### What is checked now

- **Bought parts:** every one has a shop that sells it, and is modelled once with its real size.
- **Printing:** gear faces that lie on the bed have their chamfer. The train that had to be sanded fails this.
- **Strength:** snaps, teeth and thin sections under load. The parts that really broke fail it, and their fixes pass.
- **Walking:** speed, tilt, the motor's margin and parts that touch.

#### Result

| In simulation | Value |
|---|---|
| Speed, forward | 42.9 mm/s, 25.0 mm per crank turn |
| Largest tilt | 1.2° |
| Motor margin | 3.31 |
| Weight, computed from the print plates | 273 g |

<img src="../sim/images/walk.gif" width="480" alt="The robot walking in MuJoCo">

*Fig. 1 · The walk in simulation. The friction (0.35) and the motor's curve are estimates, so the speed is a prediction.*

- **Turning sense:** the robot walks forward with the cranks turning counter-clockwise, seen from its right side.
- **Joints, simulated on 2026-12-21:** leg 3 can turn 10.2° on its post, just over the 10° limit; Morante accepted it until
  the first walk, which showed [no trouble](#mark-i-silver-oxide-cells-and-it-walks). The body stays seated under a 10 N push, as long as its screws and rim hold, which only the print can
  show.
- The model can be [downloaded](../sim/README.md#the-mujoco-model-and-the-viewer) and opened in MuJoCo.

### Coupons c15 and g5: the joint front and the leg guide

**Phase 5 · Final build · 2026-12-20** · Status: ✅ all 15 tests pass

> **In short.** One plate (58 min, 18.0 g) with two coupons cut from the real parts: c15, the new front of the body joint
> with its thicker hooks and two screws, and g5, a leg post with a piece of leg that slides on it. All 15 tests pass:
> «Las pruebas salen bien». Both designs can go into the new body and base.

#### Result

| Coupon | What was tried | Passes if |
|---|---|---|
| c15 | click on, screw, pull, push sideways | two clicks; no gap at the seats; screws in and out 10 of 10; holds 2 kg at the rim; comes off by hand only when unscrewed; shifts 0.1 mm or less under 10 N |
| g5 | seat, screw, slide, twist, load | the post seats in its cup; screws 5 of 5; the leg slides freely and stops within ±10°; 2 kg for 1 minute with no crack |

Only pass or fail was noted: no forces, angles or photos.

#### Decisions

- The new body and base are printed with this joint and this leg guide.
- The motor, spring and screw heads were not measured: their design values are taken as good, and the first assembled
  robot is the check.

### The jam, the new drive train and the whole robot closed

**Phase 5 · Final build · 2026-12-30** · Status: ✅ jam fixed; the stop on the floor fixed in [Mark I](#mark-i-silver-oxide-cells-and-it-walks)

> **In short.** With the whole mechanism in, the robot moved in jerks or not at all. A new motor clamp did not cure it;
> tests on the bench put the jam in the gear train, which was redesigned: the motor straight onto the train, bigger
> slanted teeth. Greased, it turns without a jam and the robot walked straight without its body. Closed and complete,
> on its six LR44 cells the legs turned in the air, but **on the floor it stopped and the red eyes went out**. Silver-oxide
> cells fixed that ([Mark I](#mark-i-silver-oxide-cells-and-it-walks)).

The six LR44 button cells give 3 V. Three AAA cells outside the robot, on leads, were the firmer supply for tests (4.5 V).
Crank speed is how fast the legs cycle, in turns per minute (rpm), counted on video.

#### Steps

1. **Motor clamp (2026-12-24).** The motor tilted in its seat, and held straight with a finger it ran well. A new clamp
   wraps it, but the robot still jerked and jammed, even on 4.5 V.
2. **Finding the jam (2026-12-28).** At 3 V outside, the motor still saw 2.5 to 3.0 V while it jerked, always worst in one
   stretch of each turn: friction, not the supply. With the train jammed every leg moved freely and the cranks were hard to
   turn: **the jam was in the train**. The simulation had blamed the legs; that was an error of the simulator, since fixed.
3. **The cause.** A crank gear and an idler wedge when their axes come 0.4 mm closer, which is as much as their own play
   allows. Both had 10 teeth, so the same pair met every turn.
4. **New train** (Fig. 1). A pinion on the motor drives an idler directly, with no double gear between. The teeth are larger
   and slanted at 40° (helical), and the counts differ: cranks 10, idlers 9, pinion 8. Each crank and its gear are two
   parts, so the teeth print upright without support. In the simulator at 3 V the old train stopped within 0.3 turns; the
   new one made 10 turns each way.

<img src="../cad/train/images/plan-exploded.png" alt="Exploded view of the new train: spine, cranks and their gears, idlers, screws, caps, and motor, holder and pinion as one unit">

*Fig. 1 · The new train, numbered in assembly order. The motor's pinion (blue) meshes with an idler (green); there is no
double gear.*

<table>
<tr>
<td width="50%"><img src="images/train-crank-rub.jpg" width="400" alt="Close-up of the old train: axle screw heads next to the leg roots"></td>
<td width="50%"><img src="images/front-cap-broken-ear.jpg" width="400" alt="Front cap of the new train with one ear broken off at its root, still on its screw"></td>
</tr>
<tr>
<td><em>Fig. 2a · The old train by hand: a crank seemed to rub near the axle screws, but the gears were the cause.</em></td>
<td><em>Fig. 2b · New train: the front cap's ear broke at its root and hangs on its screw.</em></td>
</tr>
<tr>
<td width="50%"><img src="images/old-cell-holder.jpg" width="400" alt="Old cell holder with six LR44 cells, springs and soldered strips"></td>
<td width="50%"><img src="images/old-train-rebuild.gif" width="400" alt="Time-lapse from above: hands take the robot's mechanism apart and put it back together on the bench"></td>
</tr>
<tr>
<td><em>Fig. 2c · The old holder: six LR44 in three columns of two.</em></td>
<td><em>Fig. 2d · The old train taken apart and put back, in time-lapse.</em></td>
</tr>
</table>

5. **On the bench (2026-12-29).** The new train turned without a jam. Dry, it braked the motor hard; greased with petroleum
   jelly it turned much faster on the same cells:

   | Six LR44, no legs | Crank speed |
   |---|---|
   | Motor alone, out of the train (motor speed) | 87 rpm |
   | Train dry (motor at 48 rpm) | 38 rpm |
   | Train greased, one way / the other | 62 / 58 rpm |
   | Train dry, three AAA outside (4.5 V) | 86 rpm |

6. **Three fixes.** The caps' ears are thicker, after one broke (Fig. 2b). The pinion's hole is 3.3 mm wide with a short
   3.2 mm stretch that grips, because it was very hard to press onto the motor. The cell holder has more room for its
   springs, and its lid closes with two legs instead of the thin lips that broke twice; open it by pulling the legs
   outward, never up.
7. **The robot without its body (2026-12-29),** greased: it walks straight and does not stop. One column of cells first
   made no contact.

   | Whole robot, no body | Crank speed |
   |---|---|
   | Three AAA outside (4.5 V) | 79 rpm, steady |
   | Six LR44, one column without contact | 28 to 29 rpm, hardly advances |
   | Six LR44, contact repaired (about 2.8 V) | 38 falling to 32 rpm in 17 s |

8. **Closed (2026-12-30):** electronics, eyes and body on.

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
<td><em>Fig. 3e · Closed, on the floor: the legs move for a moment, then it stops and the eyes go out.</em></td>
<td></td>
</tr>
</table>

| Expected | Got |
|---|---|
| The legs turn without jamming | yes, in the air and, without the body, on the floor |
| It walks closed and complete | **no, on LR44: on the floor it stopped and the eyes went out**; yes in [Mark I](#mark-i-silver-oxide-cells-and-it-walks) |

The eyes going out showed that the cells' voltage sagged under load. The motor's current was not measured.

**The switch** could hardly be reached from outside, and its opening had to be scraped wider by hand. The next body has a
wider, flared opening, and a new check tries it with a finger from outside. That body has not been printed ([Open items](../build-log.md#open-items)).

#### Decisions

- **New drive train** in place of the double gear, greased with petroleum jelly.
- **Cells next:** SR44W (also sold as 357) in the same holder, a silver-oxide cell of the same size made for higher
  current. Done, and enough: [Mark I](#mark-i-silver-oxide-cells-and-it-walks).

### Mark I: silver-oxide cells, and it walks

**Phase 5 · Final build · 2026-12-30** · Status: ✅ walks, Mark I closed

> **In short.** On six LR44 cells the closed robot stopped on the floor. With six Renata 357 (SR44W, silver oxide, 1.55 V)
> in the same holder it walks, closed and complete, eyes lit, on a wood floor and on a foam mat: «Todo funciona
> correctamente» (everything works). It walks more than 1 m in a straight line, unaided. This closes the robot as Mark I
> ([release v1.0](https://github.com/Morante-robotics/spider-bot-replica/releases/tag/v1.0)).

#### Steps

1. Take the body off (two screws) and put six SR44W / 357 cells in the holder, in place of the LR44.
2. Close it, switch it on, and film it on the floor and on the mat.

#### Result

<table>
<tr>
<td width="50%"><img src="images/mark-1-walk-front.gif" width="380" alt="The finished robot walking towards the camera on a wood floor, eyes lit"></td>
<td width="50%"><img src="images/mark-1-walk-top.gif" width="360" alt="The robot walking on a wood floor seen from above"></td>
</tr>
<tr>
<td><em>Fig. 1a · Wood floor, from the front: closed, complete, eyes lit.</em></td>
<td><em>Fig. 1b · From above: the eight feet, two groups of four.</em></td>
</tr>
<tr>
<td width="50%"><img src="images/mark-1-walk-behind.gif" width="380" alt="The robot walking away from the camera on a wood floor"></td>
<td width="50%"><img src="images/mark-1-walk-mat.gif" width="340" alt="The robot walking on a foam mat, eyes lit"></td>
</tr>
<tr>
<td><em>Fig. 1c · From behind.</em></td>
<td><em>Fig. 1d · On a foam mat.</em></td>
</tr>
</table>

The videos show stretches of 7 to 16 s; the run of more than 1 m is Morante's own observation.

<table>
<tr>
<td width="50%"><img src="images/mark-1-eyes.jpg" width="400" alt="Front view of the finished robot on a foam mat, both eyes lit"></td>
<td width="50%"><img src="images/mark-1-eyes-top.jpg" width="400" alt="The finished robot seen from above and in front, on a foam mat, eyes lit"></td>
</tr>
<tr>
<td><em>Fig. 2a · Mark I, eyes lit.</em></td>
<td><em>Fig. 2b · From higher up: the body and the eight legs.</em></td>
</tr>
<tr>
<td width="50%"><img src="images/mark-1-bench.jpg" width="400" alt="The finished robot on the workbench, eyes off"></td>
<td width="50%"><img src="images/mark-1-cells-box.jpg" width="400" alt="The robot on the bench with the blue Renata 357 boxes behind it"></td>
</tr>
<tr>
<td><em>Fig. 2c · On the bench, switched off: the blue base under the red body.</em></td>
<td><em>Fig. 2d · Behind it, the box of the cells that made it walk: Renata 357.</em></td>
</tr>
</table>

| Expected | Got |
|---|---|
| It walks closed and complete, eyes lit | yes, on wood and on the foam mat |
| It walks 1 m (the goal of phase 5) | yes, more than 1 m in a straight line, unaided |
| Speed: 33.4 mm/s in simulation, at 79 rpm | about 22 mm/s on wood, at about 47 rpm |
| Legs 3 and 7 may leave their line by 10.2° and 10.3° (limit 10°, simulated) | not measured; no trouble in this walk |

**Read from the videos (24 fps), against the simulation:**

| Video | Crank speed |
|---|---|
| Wood, from above | 46.5 rpm |
| Wood, from the front | 48 rpm |
| Foam mat | 41 rpm |
| [Simulation](../cad/robot/verify-result.txt) (margin 3.06) | 79 rpm, 33.4 mm/s |

The speed on wood, about 22 mm/s, is from the video from above, scaled by the robot's 225 mm width, so it is approximate.
The real robot turns slower than the model: how the cells and the motor really behave is not calibrated. Per crank turn both
advance about the same, 25 to 30 mm.

**Not measured:** the cells' voltage, the motor's current and the battery life.

**The body.** The one on this robot is the earlier, heavier one (68.8 g), with its switch opening scraped wider by hand
([its plate](https://github.com/Morante-robotics/spider-bot-replica/blob/0777ea1/print/robot/robot-red-1.3mf)). The body in the CAD and on [`robot-red-1.3mf`](../print/robot/robot-red-1.3mf) is lighter
(51.6 g) with a wider switch opening, and **has not been printed**.

#### Decisions

- **Cells: SR44W / 357.** Not LR44, which stopped on the floor. AAA cells were not needed.
- **Mark I is closed.** What is left in [Open items](../build-log.md#open-items) is for a Mark II.
- **The light body is published unprinted**, with that notice.

[↑ Contents](../build-log.md#contents)
