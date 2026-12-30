# Simulation

The robot walking in physics, and the leg studies that chose its legs.

## Walking in MuJoCo

`rh mjcf` turns today's robot (the STLs of `cad/robot/out` and the mechanism in `cad/robot/verify.py` `WALK`) into a MuJoCo
model, and `rh walk` lets it walk 4 s on a table. It is check 21 of `rh verify`, and CI runs it on every push. How the
model is made: the harness's [simulation method](https://github.com/Morante-robotics/robotics-harness/blob/main/rules/simulation.md).

![The Spider-Bot walking in MuJoCo](images/walk.gif)

- **What it answers:** speed and stride, whether it tips over, the motor's margin at the worst moment, and parts that touch
  each other or the table. Today's numbers: [`verify-result.txt`](../cad/robot/verify-result.txt).
- **How it moves:** the cranks, gears and pinion are hinges tied by their real tooth counts, each leg follows its crank pin,
  and the N20 drives the pinion with its torque–speed line.
- **What is estimated:** the friction with the table, the motor's line (sellers' figures) and the train's efficiency. Printed
  parts weigh what the slicer lays down for them, bought parts what their data sheets say.
- **Direction:** it walks forward when the cranks turn counter-clockwise seen from its right side. If the real one backs off,
  swap the motor's two leads.

```
uv run rh mjcf cad/robot/verify.py                     # writes cad/robot/out/mjcf/robot.xml, prints the masses
uv run rh walk cad/robot/verify.py --json walk.json    # the check alone (~45 s); --reverse: leads swapped
```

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

## The leg studies

They were made for the first design and chose the robot's leg: the toy leg on four crankshafts across the body. The robot
still takes its leg from them: [`../cad/motion.py`](../cad/motion.py) reads the geometry in
[`toy_leg_3d_rows_cad.json`](toy_leg_3d_rows_cad.json) and scales it. What was tried and why it was dropped is in the
[build log](../build-log/3-legs-and-drive.md#leg-simulator-and-comparison).

| File | What it does |
|---|---|
| [`legs.py`](legs.py) | Compares three walking legs driven by one crank (toy, Klann, Jansen) in 2D |
| [`toy_leg_3d.py`](toy_leg_3d.py) | The toy leg on the whole robot in 3D: searches for the best geometry and measures stride, bob, slip, stability and gaps |

From this folder:

```
uv run python legs.py --png images/foot-paths.png --gif images/legs.gif   # --hip 60 for another axle height
uv run python toy_leg_3d.py --search 3000 --only lateral/crank --json lateral-crank.json   # search one combination
uv run python toy_leg_3d.py --params lateral-crank.json --png images/toy-3d-comparison.png --gif images/toy-3d.gif
```

![Legs animated](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/sim/images/legs.gif?raw=true)

The searches with one shared crankshaft, their results and the first design's motor sizing are in the
[archive](https://github.com/Morante-robotics/spider-bot-replica/tree/pre-redesign-2026-11-17/sim).
