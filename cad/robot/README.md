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

| Part (`out/`) | What it is | Size (mm) | Colour |
|---|---|---|---|
| `body` | The top shell with the eyes, the front panel and the snap fingers | 95.7 × 111.9 × 67.6 | red |
| `leg-0` … `leg-7` | The eight legs: 0–3 on the right, front to rear, 4–7 their mirrors on the left; each snaps onto its crank pin | 74–102 × 35–66 × 100 | red |
| `base` | The bottom bowl with the leg windows and the keel | 97.0 × 86.4 × 31.2 | blue |
| `leg-post-0` … `leg-post-7` | The posts the legs slide on, screwed to the base from below | 9.2 × 21.3 × 5.4 (lying as printed) | blue |
| `spine` | The beam that carries the four crankshafts | 8.8 × 67.6 × 21.1 | yellow |
| `crank-1` … `crank-4` | The crankshafts, each with the crank pins of one pair of legs and its gear | 27.6 × 12.5 × 12 | yellow |
| `idler-1` … `idler-3` | The idler gears between the cranks (10 teeth, identical) | 3.9 × 12 × 12 | yellow |
| `transfer`, `pinion` | The compound gear from the pinion to the idlers, and the gear on the motor's shaft | 11.4 × 18.9 × 19.0, 4.3 × 16.0 × 15.9 | yellow |
| `motor-u`, `transfer-cheek` | The N20's U and its clamp (roof, sleeve round the motor's tail, arm at the transfer gear) | 10.8 × 32.3 × 35.1, 35.0 × 21.0 × 29.0 | yellow |
| `journal-cap` | Holds the four crank journals down in the spine's slots | 10.8 × 61.5 × 13.5 | yellow |
| `cell-holder`, `cell-lid` | Six AG13 cells (2S3P, 3 V), with a snap lid | 43.5 × 27.2 × 21.4, 50.3 × 14.5 × 18.9 | yellow |

Hardware (N20 motor, cells, springs, nickel strip, switch, JST-XH, LEDs, M3 screws): [`../../hardware.md`](../../hardware.md).
`out/` is not in git: `build.py` writes it. The STLs to print go on the [print plates](../../print/README.md#robot-plates).

| File | What it is |
|---|---|
| `build.py` | Builds every part into `out/` (`--part <name>` one part, `--fine` the printed STL) |
| `shells.py`, `cutters.py` | The shells and legs in the robot frame, and the designed cutters that clear the legs' sweeps |
| `drive.py`, `power.py`, `interior.py` | The drive, the power parts, and the module that merges them |
| `verify.py`, `drive_verify.py`, `power_verify.py`, `interior_verify.py` | The `cad_verify` spec of the whole robot: parts, 24 crank poses, joints, retention, assembly, access |
| `verify-result.txt` | The last full check: PASS, 0 FAIL |
| `views.py` | The judge's views: the robot and jenscolt's assembled model in the same four views |
| `spec.json`, `plan.json`, `design-plan.md` | The request, the plan and the plan as tables |
| `layout.py` | The layout numbers every shell and the drive take (from the retired pre-CAD fit check) |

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

Then, from the repo root, the manual's command ([`kits/README.md`](../../kits/README.md)) makes the manual again;
`uv run rh fresh check` says when it is stale; it is due with the next plate, kit or build-log entry. The
3D viewer (`rh viewer`) is built and published by CI on every push to `main`. Rules: [the CAD rules](../README.md#a-design-folder).
