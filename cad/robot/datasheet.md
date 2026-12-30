# Robot datasheet

Read first: where the robot stands, what other work needs to know and where each topic lives. Sizes and fits are in the code
named next to each topic, with their reasons; this page does not copy them. How it got here:
[build log](../../build-log.md); what is left: [Open items](../../build-log.md#open-items). The
[longer version](https://github.com/Morante-robotics/spider-bot-replica/blob/645b80f/cad/robot/datasheet.md) of this page, with
the session notes, is in git.

## 0. Decided, not planned yet

| Date | Decided | The owner's words | What follows |
|---|---|---|---|
| 2026-12-30 | SR44W / 357 cells first; if they fall short, three AAA inside in the LR44 holder's place | «Primero las sr44, luego si no funciona, meter el portapilas aaa dentro quitando el existente para tener más hueco» | Section 3 |

## 1. Status (2026-12-30)

| What | State |
|---|---|
| Robot | printed and closed; the legs turn in the air, on the floor it stops ([entry](../../build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed)) |
| Body in CAD | newer than the printed one: lighter (51.6 g, was 68.8) and with a wider switch opening. On its plate, not printed |
| Printed parts that stay | the pinion and the crank gears work, so they keep the fits they were printed with; the CAD's are newer |
| Last full check | [`verify-result.txt`](verify-result.txt), with the lighter body: PASS, 0 FAIL, 96 WARN |

The check's walk (margin 3.09 on the cells) does not foresee the stop on the floor: how far the real cells sag and what the
motor draws are not measured.

## 2. Where to read, by task

| Task | Read |
|---|---|
| Parts, joints, assembly order | `plan.json` (as tables: `design-plan.md`); the order with its paths in `verify.py` and `drive_verify.py` |
| Gears, cranks, spine, caps, motor holder | `drive.py`; how the train was chosen: [`cad/train`](../train/) |
| Cells, holder and lid, switch, LEDs, connector | `power.py` |
| Body on base: pins, seats, hooks, two M3 × 6 | `joint.py`; the snap itself: `shells.snap_geometry` |
| Leg posts and their cups | `legguide.py` |
| Shells, legs, leg on its crank pin, switch opening | `shells.py`; clearances for the legs' sweep: `cutters.py` |
| Fits and printable minimums (wall 2.0, gear module 1.0) | [`fits.py`](../fits.py), all measured but `FIRST_LAYER`; `MINIMUMS` in the `*_verify.py` files |
| Print orientations, plates, settings | [`print/README.md`](../../print/README.md); in the check: `PRINT_ORIENT` and `_LEG_ORIENT` in `verify.py`, by hand |
| Bought parts and screws | [`hardware.md`](../../hardware.md), [`cots/`](../cots/) |
| Pre-print reviews | `design-review.md` |

## 3. What the code does not say

**Train.** Greased with petroleum jelly: dry it takes 24 N mm at the motor, greased 6–9 (estimated, 2026-12-29). Teeth, simulated:
safety factor 1.7 dry and 1.3 with the motor stalled at 3 V. At 4.5 V that is about 0.9 (scaled, not run): never hold the
motor stalled on three AAA. Ruled out: cranks meshing each other (the robot does not walk), and no idler 2 (40 % less torque).

**Cells.** Six AG13 in three columns of two, 3 V. A fresh cell has 3–9 Ω inside, an AAA 0.15–0.3. On the floor the red eyes
go out, so the voltage falls under about 1.8 V; that this is the only cause is not proved. Red or yellow LEDs only (blue
need about 3.2 V); 220 Ω resistors at 4.5 V.

- **SR44W / 357**, not SR44SW / 303, which is not made for high drain. It gives 1.55 V nearly flat; its resistance is 2–8 Ω
  by its maker, against 1–5 for the same maker's LR44, so only trying tells how far it sags.
- **Force on the floor against today's** (estimated, the motor's current is not measured): SR44W × 1.1–1.6, three AAA × 2.2–2.5 with
  23 g more, fresh LR44 or CR1/3N × 0.9–1.5. A slower motor is the last resort.
- **If AAA:** first Morante's own holder (63 × 37 × 16, it goes in) held with a rubber band, the LR44 holder out and never both
  connected. If it walks, a printed one on the same M3 × 6 and rear-cap groove, with the robot's switch. Room with the
  body's way on: 54 × 35 × 13 flat, leaning back, or 54 × 25 × 23 with two below and one on top.

**Cell lid.** It opens by pulling its leg ends outward, never up: 20 N up overloads the root of the holder's tab.

**Switch.** The pocket is right as printed. The opening's lands (0.72–0.96) cannot be thicker, or the flare meets the finger of
check 23.

**Body.** A thinner wall does not make it lighter: at 2.0 it prints solid (67.5 g). It stays open only as a way to more room
inside. On the first print of the light body look at the roof under a thumb, the dome near the crown and the two front clicks.

**Leg on its crank pin.** The pin tilts to one side only, so each leg's tube follows its own cone (`shells.CONE_AXIS`); walking
takes 8.5° of the 11–13.5° it has free. Only the end tube is asked for 2.0 of wall; the rest of the leg is jenscolt's looks.

**Leg guide.** Legs 3 and 7 leave their line by 10.2° and 10.3° (limit 10°): accepted by Morante, judged at the first walk of
the closed robot.

**Base.** Printed tilted 50°, so its cups, pin sockets and rib catches have their layers in a direction coupons c15 and g5
did not test. The two front screws' heads stand up to 1.24 below the skin («(a) Que asomen 1.2 mm»). The leg-post cups show
as a flat strip under the mouth, accepted («Tal cual»).

## Leg snap push-on interference (closed)

The bead is 0.05 inside the pin (`shells.snap_bead_r`, `fits.SNAP_PIN`), but a tube that goes on tilted meets more. Each leg goes on
at the crank pose of `cutters.ASM_POSE`: legs 0, 1, 3 and 6 after half a turn (pose 12), the others at pose 0.

| Leg | Tilt there | Push-on interference |
|---|---|---|
| 0, 4 | 12.88° | 0.184 |
| 1, 2, 3, 5, 6, 7 | 0 | 0.050 |

Legs 0 and 4 have no straight pose that clears the base. Closed by Morante (2026-12-10): on coupon c1 the tube went on by hand
both ways, and he files the bead if one sticks.

## 4. Check

From `cad/robot/`:

```bash
uv run python build.py                       # every part into out/; --part <name> for one
uv run rh verify verify.py --smoke           # rest pose only, seconds; --only <part> for one
uv run rh verify verify.py --out verify-result.txt --render images/verify --jobs 4   # full: 26 min, the scenarios 20 of them
```

- Rebuild `out/` after switching branches and before any check: stale STLs gave false failures.
- A spec must not join meshes when it loads: it hangs the full check with more than one job.
- One motion module: import `SH.motion` or `FE.motion`, never `cad.motion`.
- Each check asks its pair's own fit (leg on crank `TURN`, leg to anything else `MOVING_PATH`), not one gap for all.
- Read a feature's comment before deleting it: removing the `END_REL` recess brought back the failure it was made for.
- After a re-slice that turns a part, change its orientation in `verify.py` too: checks 6, 19, 20 and 21 read it there.

## 5. Open in the model

- A sliver on the body, 0.2 mm² in section at (−40.2, −1.0), z 24.5–26.5, seen on 2026-12-20: not traced.

**Harness lessons not sent yet:**

1. `rh rounds ready` compared r01 with a round of an older design and proposed to restore it: a round belongs to the design it
   scored.
2. `--owner-looks` counts every «visual» must as the owner's word, also screw lengths, wire paths and walls.
3. The owner's looks approval always comes with the current round's views and the walk viewer.
4. The check should read the print orientations from the sliced plates, or fail when they differ.
5. The score leaves «pending» or «failed» some musts that the full check already carries.
