# Capstone 1 · Spider-Bot

**A 3D-printed walking spider robot with eight legs, one motor and no microcontroller.**

<img src="build-log/images/mark-1-walk-front.gif" width="480" alt="The finished robot walking on a wood floor, eyes lit">

**Mark I · finished 2026-12-30**

- **[Build it](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html)**: the assembly manual, from the print plates to the first run, one picture per step.
- **[See it in 3D](https://morante-robotics.github.io/spider-bot-replica/)**: turn it, look inside, step the legs.
- **[Release v1.0](https://github.com/Morante-robotics/spider-bot-replica/releases/tag/v1.0)**: the print plates, the STL and STEP files and the manual, to download.
- **[Build log](build-log.md)**: the story step by step, dead ends included; its **[Open items](build-log.md#open-items)**
  are for a Mark II. The [AI log](ai-log.md) records what was designed with AI help and how it was checked.

| | |
|---|---|
| Size | 225 mm across |
| Drive | 8 legs, 1 N20 gear motor, no microcontroller: it walks when switched on |
| Power | 6 × SR44W / 357 silver-oxide button cells |
| Print | 4 plates, 12 h 39 min, 247 g of PLA |
| Parts | ≈ 83–92 €, buying whole packs ([`hardware.md`](hardware.md)) |
| Speed | ≈ 2 cm/s on a wood floor |

A replica of the Spider-Bot from Avengers Campus. It starts from
[Spidey-Bot by jenscolt](https://www.thingiverse.com/thing:5196618), a static display model, rebuilt as parametric CAD
at full size with the mechanism fitted inside. Part of my
[robotics capstones](https://github.com/Morante-robotics#the-path), my path to building robots, one robot at a time.

## Known limits

- The body in the CAD and on the red plate 1 (lighter, wider switch opening) has not been printed. The robot shown has the
  [earlier body](https://github.com/Morante-robotics/spider-bot-replica/blob/0777ea1/print/robot/robot-red-1.3mf), its switch opening scraped wider by hand.
- Battery life has not been measured.
- It needs SR44W / 357 cells: on LR44 (AG13) it stops on the floor.
- The body comes off with two screws to change the cells.

## How it works

One N20 gear motor drives a small gear train that turns four crankshafts, one per pair of legs. Each leg rides on a
crank pin at its root and slides on a post at the base's edge, so as the crank turns, the foot lifts, swings forward
and pushes back. The legs move in two groups of four, half a turn apart, so four feet are always on the ground. Six
SR44W button cells (3.1 V) power the motor and the two LED eyes through a switch.

<a href="https://morante-robotics.github.io/spider-bot-replica/"><img src="build-log/images/turntable.gif" width="480" alt="The CAD model turning while the legs walk through the 24 crank poses"></a>

*The CAD model. **[Open it in 3D](https://morante-robotics.github.io/spider-bot-replica/)**.*

<img src="sim/images/walk.gif" width="480" alt="The whole robot walking in the MuJoCo physics simulation">

*The robot walking in MuJoCo, the physics check of the design
([the model](sim/README.md#the-mujoco-model-and-the-viewer)).*

## Contents

| Folder | What |
|---|---|
| [cad/](cad/) | The CAD in code. [`robot/`](cad/robot/) is **the robot**; [`legs/`](cad/legs/), [`eyes/`](cad/eyes/), [`base/`](cad/base/) and [`body/`](cad/body/) are jenscolt's parts rebuilt as parameters from [his model](cad/carcass-jenscolt/) |
| [print/](print/) | The print plates, one per colour, and their settings |
| [kits/](kits/) | The [assembly manual](kits/assembly-manual/) and the archived kits of the test prints |
| [sim/](sim/) | The robot walking in MuJoCo, and the leg simulators |
| [hardware.md](hardware.md) | The shopping list |
| [measurements.csv](measurements.csv) | Every caliper measurement of a printed part, the source of the fits |
| [tests/](tests/) | The project's own tests |

## Run the code

Install [uv](https://docs.astral.sh/uv/) and run `uv sync` here: it sets up Python, the libraries and
[robotics-harness](https://github.com/Morante-robotics/robotics-harness), whose `rh` tools check a design before printing, lay
out plates and make the manual and the viewer. Then `uv run rh --help`, or `uv run python build.py` in a CAD folder.

CI builds the viewer from the CAD on every push to `main`, and refuses a milestone that leaves the manual behind.

Once per clone, `git config core.hooksPath .githooks` turns on the check that a commit does not leave the manual behind.

## License

Code is licensed under the [MIT License](LICENSE). Texts, photos, videos and designs are licensed under
[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/),
except the carcass files based on [Spidey-Bot by jenscolt](https://www.thingiverse.com/thing:5196618) and everything
derived from them (the robot's shells and legs), which are CC BY-NC-SA like the original
([`LICENSE.txt`](cad/carcass-jenscolt/LICENSE.txt)). A printed robot contains those parts, so **the whole robot is
non-commercial**.

This is an unofficial fan-made replica, not affiliated with or endorsed by Disney or Marvel.
