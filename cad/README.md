# Spider-Bot CAD

Every part of the robot is modelled in code ([build123d](https://github.com/gumyr/build123d)), one folder per
design; no printed part is a mesh. The whole robot is [`robot/`](robot/): it places every design in one frame and fits
the drive and power inside. [`legs/`](legs/), [`body/`](body/), [`base/`](base/) and [`eyes/`](eyes/) are jenscolt's
parts rebuilt as parameters; [`coupons/`](coupons/) are the small test prints. How a design is made and checked
(rounds, the checks, bought parts, strength, walking): [`METHOD.md`](METHOD.md).

## Conventions

| What | Rule |
|---|---|
| Units | Millimetres, degrees in arguments, radians inside the maths |
| Axes | As [`motion.py`](motion.py) and the [simulator](../sim/): **Z up**, **forward = −Y**, **+X = the robot's right** (the right legs' side) |
| Origin | On the body's axis, z = 0 at the base's bottom, at S 1.0 (jenscolt's size); each part is exported in its own print frame |
| Crank angle | 0° = every crank level; it turns positive about +X |
| Left and right | Seen from behind the robot, looking forward: as the robot's own right and left |
| Clearances | Only from [`fits.py`](fits.py), measured on real prints |
| Names | kebab-case, numbered front to rear (`crank-1` in front; legs 0–3 right, 4–7 left) |

## A design folder

Copy [`_template/`](_template/) to start one. Every design has the same files:

| File | What it is |
|---|---|
| `datasheet.md` | Read first: where it stands, the numbers other work needs, the commands |
| `README.md` | What it is, its parts, how to print and assemble it |
| `spec.json` | The request: purpose, must-haves, dimensions and their sources ([rounds](METHOD.md#rounds)) |
| `plan.json` | The plan: parts, joints, assembly, alternatives, acceptance tests; checked by `rounds.py validate` |
| `design-plan.md` | The plan as tables, generated from `plan.json` |
| `build.py` | The parametric model, parameters at the top with their sources |
| `out/` | STEP and STL of every part, written by `build.py` |
| `verify.py` | The [`cad_verify`](../tools/cad_verify.py) spec: parts, motion, joints, assembly, strength, walking |
| `verify-result.txt` | The last full verification (`PASS`, not `PARTIAL`) |
| `design-review.md` | The reviewer's pre-print check, each point with its number or picture |
| `images/` | Figures made by scripts ([`tools/figures.py`](../tools/figures.py), `cad_verify --render`) |

## Build and check

Set up the environment once from the repo root with `uv sync`. From a design folder:

```bash
../../.venv/bin/python build.py                     # every part into out/ (coarse STL; --fine for the printed one)
../../.venv/bin/python ../../tools/cad_verify.py verify.py --smoke --only <part>   # after every fix: seconds
VERIFY_STEP=30 ../../.venv/bin/python ../../tools/cad_verify.py verify.py --quick --only <part>   # a moving part changed
../../.venv/bin/python ../../tools/cad_verify.py verify.py --out verify-result.txt --render images/verify   # once, at the end
../../.venv/bin/python ../../tools/figures.py verify.py images --lang es
```

## What is printed and kept in git

- STL and STEP of a part are committed when that version is printed, and at milestones.
- A print plate (`../print/*.3mf`) is committed once, for the version that was printed.
- Generated helper meshes (assemblies, lifted bodies) are not committed: the script that writes them is.
