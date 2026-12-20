# Leg simulator

The studies that chose the robot's leg: the toy leg on four lateral crankshafts. They were made for the first design
(120 % of jenscolt's model, archived); the robot today still takes its leg from them:
[`../cad/motion.py`](../cad/motion.py) reads the geometry in [`toy_leg_3d_rows_cad.json`](toy_leg_3d_rows_cad.json)
and the notches, centre and gait groups in [`toy_leg_3d.py`](toy_leg_3d.py), and scales them to the robot.

[`legs.py`](legs.py) simulates three walking legs driven by one crank (toy crank + sliding leg, Klann, Jansen),
scaled so the crank axle is 55 mm above the ground, and prints the numbers used to choose one. It also checks the
Grashof condition of a four-bar. It is 2D: the toy leg (the one chosen) moves in 3D, so its numbers here
under-rate it; the 3D model is [`toy_leg_3d.py`](toy_leg_3d.py), below. How it was used and the results: [build log](../build-log/3-legs-and-drive.md#leg-simulator-and-comparison).

```
uv run python legs.py --png images/foot-paths.png --gif images/legs.gif   # --hip 60 for another axle height
```

From this folder; `uv sync` at the repo root installs numpy, matplotlib and pillow.

![Foot paths](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/images/foot-paths.png?raw=true)

![Legs animated](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/images/legs.gif?raw=true)

## Toy leg in 3D

[`toy_leg_3d.py`](toy_leg_3d.py) models the toy leg on the whole robot: 8 legs in the base rim notches of the 120 %
carcass, two gait groups, a quasi-static walk over one crank turn. It compares 3 crank axle directions × 2 joint types
(the leg slides at the crank pin or at the body pivot), each searched for its best geometry, and measures stride, bob,
step height, foot slip, stability, gap between legs, ground clearance and footprint. Best geometries:
[`toy_leg_3d.json`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/toy_leg_3d.json). Results: [build log](../build-log/3-legs-and-drive.md#toy-leg-in-3d).

`--strict` adds 6 mm between every pair of legs (inner arms too) and a minimum footprint; the `shaft` axle (archived, see
above) put all 8 cranks on one lateral crankshaft inside the base. Results:
[toy_leg_3d_strict.json](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/toy_leg_3d_strict.json), [build log](../build-log/3-legs-and-drive.md#toy-leg-on-one-crankshaft). With a
crankshaft, `--strict` also keeps every inner arm 1 mm clear of the cranks and shaft it does not ride on; no layout
passes ([toy_leg_3d_shaft_check.json](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/toy_leg_3d_shaft_check.json),
[build log](../build-log/3-legs-and-drive.md#crankshaft-against-real-parts)). `--only sides/crank` puts the cranks on two
front-to-back shafts, one per side: they fit, but the feet move sideways
([toy_leg_3d_sides.json](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/toy_leg_3d_sides.json), [build log](../build-log/3-legs-and-drive.md#two-side-crankshafts)). `--only rows/crank` puts one lateral shaft under each pair
of legs: it fits and walks, with a short stride ([toy_leg_3d_rows.json](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/toy_leg_3d_rows.json),
[build log](../build-log/3-legs-and-drive.md#four-lateral-crankshafts)). With the limits that make it buildable (XC ≥ 12, shafts 8 mm under
the rim), the geometry used for the CAD is [toy_leg_3d_rows_cad.json](toy_leg_3d_rows_cad.json)
([build log](../build-log/3-legs-and-drive.md#legs-and-drive-in-cad), parts in [../cad/legs/](https://github.com/Morante-robotics/spider-bot-replica/tree/pre-redesign-2026-11-17/cad/legs) and [../cad/crankshafts/](https://github.com/Morante-robotics/spider-bot-replica/tree/pre-redesign-2026-11-17/cad/crankshafts)).

```
uv run python toy_leg_3d.py --search 3000 --only lateral/crank --json lateral-crank.json   # search one combination
uv run python toy_leg_3d.py --params toy_leg_3d.json --png images/toy-3d-comparison.png --gif images/toy-3d.gif
```

`uv sync` installs numpy, scipy, matplotlib and pillow. The `shaft` axle (one crankshaft for all 8 legs) and the check that the
cranks stay inside the base read the 120 % carcass mesh and are archived at
[pre-redesign-2026-11-17](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/toy_leg_3d.py): that fit is N2's, on the parametric parts.

![Toy leg in 3D](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/images/toy-3d-comparison.png?raw=true)

![Toy leg in 3D, animated](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/images/toy-3d.gif?raw=true)

## Walking in MuJoCo (check 21)

`rh mjcf` turns today's robot (the STLs of `cad/robot/out` and the mechanism in `cad/robot/verify.py` `WALK`) into a
MuJoCo model; `rh walk` lets it walk 4 s on a table and reports what the 24-pose sweep of `rh verify` cannot see. It is
check 21 of `rh verify` (full check only; GitHub Actions runs it on every push, `verify.yml`). How the model is made:
the harness's [simulation method](https://github.com/Morante-robotics/robotics-harness/blob/main/docs/method/simulation.md).

- **Model.** Every part that never moves is one body on a free joint. The 4 cranks, 3 idlers, the transfer and the
  pinion are hinges tied by the real tooth counts (`drive.RATIO`). Each leg hangs on a gimbal at its pivot (yaw, and
  pitch about a level sideways axis), slides along itself, and keeps its pin point on its crank pin: the motion of
  `shells.leg_frame`, matched to 0.001 mm at the 24 poses by the tests. The N20 drives the pinion with its
  torque–speed line (stall 1.2 kg cm, 100 rpm free). Collision: each part's convex hull, or a CoACD decomposition where
  one hull is too coarse (cached in `cad/robot/out/mjcf/hulls`, ~3 min the first time on the Mac).
- **What it answers.** Forward speed and stride per crank turn, against the legs' own quasi-static stride and against
  `WALK["reference_stride"]`: 16.1 mm a turn, `toy_leg_3d.py`'s CAD geometry scaled to the robot; whether it tips
  over; the motor's torque margin at the worst moment; parts touching the table besides the feet; parts touching each
  other at any degree of the crank turn (convex hulls first, then confirmed on the real meshes).
- **Computed, not measured.** The robot's mass (273 g): each printed part weighs what the slicer lays down for it
  (walls and infill, no support) in the plates of [`../print/robot/`](../print/robot/), as `rh print-report` reads
  them; a part changed since its plate carries that plate's density over today's volume, and says so. The bought parts
  weigh what their makers' datasheets say (`cad/cots/`: the N20 10 g, an LR44 cell 1.85 g). The foot–table friction
  (0.35, PLA on wood) and the printed train's efficiency (70 %) are literature values; the N20's line is its sellers'
  (stall 1.2 kg cm, 100 rpm free).
- **Direction.** The robot walks forward when the cranks turn counter-clockwise seen from its right side (the pins go
  down at the front): the opposite of `motion.py`'s pose order. The real robot does (motor powered, 2026-12-18). If
  it backs off, swap the N20's two leads.

```
uv run rh mjcf cad/robot/verify.py                     # writes cad/robot/out/mjcf/robot.xml, prints the masses
uv run rh walk cad/robot/verify.py --json walk.json    # the check alone (~45 s); --reverse: leads swapped
```

![The Spider-Bot walking in MuJoCo](images/walk.gif)

## The MuJoCo model and the viewer

**[Open it in the browser](https://morante-robotics.github.io/spider-bot-replica/)**: the robot as check 21 simulates
it, walking live (`rh viewer`). Push it, slow it down, put it on another floor, stop it at any crank pose, show each
group of parts or the inside.

**[Download the model](https://github.com/Morante-robotics/spider-bot-replica/releases/download/mujoco-latest/mujoco-model.zip)**
(release [`mujoco-latest`](https://github.com/Morante-robotics/spider-bot-replica/releases/tag/mujoco-latest)): ready to
open in MuJoCo. `robot.xml` has the same bodies, joints, masses, motor and collision hulls, with the real printed parts
shown (`meshes/`, one STL per part in its body's frame) and the hulls hidden in geom group 3; `masses.json` lists every
part's mass and where it comes from. CI makes both from the CAD on every push to `main` (`verify.yml`); they are not
kept in git. Units SI; forward is −Y, up +Z.

```
uv run rh mjcf cad/robot/verify.py --publish sim/mujoco          # the model of CAD changes not yet pushed
uv run python -m mujoco.viewer --mjcf=sim/mujoco/robot.xml       # MuJoCo's own viewer; then Simulation → Load key
uv run rh viewer cad/robot/verify.py --model sim/mujoco          # the browser viewer, in cad/robot/out/viewer
```

In MuJoCo's viewer: Space pauses; Backspace resets (then **Simulation → Load key** turns the motor on again);
**Rendering → Camera → follow** keeps the robot in frame; **Rendering → Group 3** shows the convex hulls that collide.

## Motor sizing (archived)

The first design's N20 sizing (`motor_sizing.py`) weighed the robot from meshes and designs that no longer exist
([script](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/motor_sizing.py), [result](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/motor-sizing-result.txt),
[build log](../build-log/3-legs-and-drive.md#whole-robot-first-motor-sizing-and-chassis-plan)). The robot today uses
an N20 (GA12-N20, 3 V, 100:1) and six AG13 cells, sized by
[`sizing.py`](https://github.com/Morante-robotics/spider-bot-replica/blob/n2-on-meshes-2026-11-20/cad/mockup/sizing.py)
([build log](../build-log/4-looks-first.md#redesign-looks-first)); the motor is measured once it is bought.

![N20 candidates](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/images/motor-sizing.png?raw=true)
