# Robot

The whole Spider-Bot as one assembly, at jenscolt's size (S 1.0): the shells and legs converted in
[`../base/`](../base/), [`../body/`](../body/), [`../eyes/`](../eyes/) and [`../legs/`](../legs/), placed with
[`../motion.py`](../motion.py), and the drive and power fitted inside them. Level N2: these are the printed parts.
State, numbers and decisions: [`datasheet.md`](datasheet.md).

**License:** the shells and legs are derived from jenscolt's [Spidey-Bot](https://www.thingiverse.com/thing:5196618),
so [CC BY-NC-SA](../carcass-jenscolt/LICENSE.txt); the drive and power parts are CC BY-SA like the rest of the repo.

<img src="images/verify/assembly.png" alt="Exploded view of the robot, every part labelled with its assembly step">

*The robot pulled apart, each part numbered by its assembly step (`cad_verify --render`).*

## Parts

| Part (`out/`) | What it is | Colour |
|---|---|---|
| `body` | The top shell with the eyes, the front panel and the snap fingers | red |
| `leg-0` … `leg-7` | The eight legs: 0–3 on the right, front to rear, 4–7 their mirrors on the left; each snaps onto its crank pin | red |
| `base` | The bottom bowl with the leg windows and the keel | blue |
| `leg-post-0` … `leg-post-7` | The posts the legs slide on, screwed to the base from below | blue |
| `spine` | The beam that carries the cranks and the idlers | yellow |
| `crank-1` … `crank-4` | The cranks, each with the pins of one pair of legs | yellow |
| `crank-gear-1` … `crank-gear-4` | The gear of each crank (10 teeth), slid on beside it | yellow |
| `idler-1` … `idler-3` | The gears between the cranks (9 teeth, identical) | yellow |
| `pinion` | The gear on the motor's shaft (8 teeth); it drives idler 2 | yellow |
| `motor-holder` | Holds the N20; motor, holder and pinion go in as one unit | yellow |
| `front-cap`, `rear-cap` | Hold the cranks down in the spine's slots | yellow |
| `cell-holder`, `cell-lid` | Six SR44W / 357 cells (3.1 V), with a snap lid | yellow |

Hardware (N20 motor, cells, springs, nickel strip, switch, JST-XH, LEDs, M3 screws): [`../../hardware.md`](../../hardware.md).
`out/` is not in git: `build.py` writes it. The STLs to print go on the [print plates](../../print/README.md#robot-plates).

| File | What it is |
|---|---|
| `build.py` | Builds every part into `out/` (`--part <name>` one part, `--fine` the printed STL) |
| `shells.py`, `cutters.py` | The shells and legs in the robot frame, and the designed cutters that clear the legs' sweeps |
| `drive.py`, `power.py`, `interior.py` | The drive, the power parts, and the module that merges them |
| `verify.py`, `drive_verify.py`, `power_verify.py`, `interior_verify.py` | The `cad_verify` spec of the whole robot: parts, 24 crank poses, joints, retention, assembly, access |
| `joint.py`, `legguide.py` | The body-on-base joint, and the posts that guide the legs |
| `verify-result.txt` | The last full check |
| `views.py` | The judge's views: the robot and jenscolt's assembled model in the same four views |
| `spec.json`, `plan.json`, `design-plan.md` | The request, the plan and the plan as tables |
| `layout.py` | The layout numbers every shell and the drive take |

## Print

One plate per colour in `print/robot/`: [`../../print/README.md`](../../print/README.md#robot-plates).

## Assemble

The [assembly manual](../../kits/assembly-manual/) gives every step with its picture, made from `verify.py`'s
assembly order. The robot walks forward with the poses running backward (k 23, 22, …), so the motor's leads must turn
the cranks that way.

## Rebuild and check

From this folder (each under 60 s, the full check excepted):

```bash
uv run python build.py
uv run rh verify verify.py --smoke
uv run rh verify verify.py --out verify-result.txt --render images/verify
```

Then make the manual again ([`kits/README.md`](../../kits/README.md)); `uv run rh fresh check` says when it is stale. CI
publishes the 3D viewer on every push to `main`. Rules: [the CAD rules](../README.md#a-design-folder).
