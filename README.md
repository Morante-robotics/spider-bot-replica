# Capstone 1 · Spider-Bot

Part of [Robotics Capstones](https://github.com/Morante-robotics/robotics-capstones), my path to building robots,
one robot at a time.

Replica of the Spider-Bot from Avengers Campus: 8 legs moved by a single motor, LED eyes, and it walks as soon
as it is switched on (no remote control). It starts from [Spidey-Bot by jenscolt](https://www.thingiverse.com/thing:5196618),
a static display model, rebuilt as parametric CAD at full size (S 1.0) with the mechanism fitted inside.

**Hardware:** no microcontroller. One N20 gear motor turns four crankshafts that move the eight legs, six button
cells (AG13) power it, and two 5 mm LEDs light the eyes. Full list: [`hardware.md`](hardware.md).

<a href="https://morante-robotics.github.io/spider-bot-replica/"><img src="viewer/turntable.gif" width="480" alt="The whole robot as it stands today, turning while the legs walk through the 24 crank poses"></a>

*The robot as it stands today. **[Open it in 3D](https://morante-robotics.github.io/spider-bot-replica/)** in the
browser: turn it, look inside, step the legs, see the check's warnings where they happen.*

## Start here

1. **[See it in 3D](https://morante-robotics.github.io/spider-bot-replica/)**: the robot as it stands today.
2. **[Build it](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html)**: the assembly
   manual, from the print plates to the first run, one picture per step.
3. **[Follow the build](build-log.md)**: the story step by step, dead ends included, so it can be repeated; its
   **Open items** list what is left. The [AI log](ai-log.md) records what was designed with AI help and how it was
   checked.

The viewer runs the robot's MuJoCo model live in the browser; CI builds it from the CAD on every change. The
manual is made from the CAD and the plates, and CI refuses a change that leaves it behind
([`tools/fresh.py`](tools/fresh.py)).

## How it works

One N20 gear motor drives a small gear train that turns four crankshafts, one per pair of legs. Each leg rides on a
crank pin at its root and slides on a post at the base's edge, so as the crank turns, the foot lifts, swings forward
and pushes back. The legs move in two groups of four, half a turn apart, so four feet are always on the ground. Six
AG13 button cells (3 V) power the motor and the two LED eyes through a switch.

<img src="sim/images/walk.gif" width="480" alt="The whole robot walking in the MuJoCo physics simulation">

*The robot walking in MuJoCo, the physics check every design passes before it is printed
([the model](sim/README.md#the-mujoco-model)).*

## Phases

| # | Phase | What it covers |
|---|---|---|
| 0 | Workshop | Printer and tools ready |
| 1 | Soldering and measuring | Soldering and multimeter practice |
| 2 | CAD and 3D printing | The carcass, parametric CAD, print settings |
| 3 | Mechanisms and legs | The legs and the drive from one motor |
| 4 | Motors, power and lights | The N20 motor and its gears, the button cells, the LED eyes |
| 5 | Final build | Printing, assembly and the whole robot walking |

## Contents

| Folder | What |
|---|---|
| [cad/robot/](cad/robot/) | **The robot**: shells, legs, drive and power at S 1.0, with its full check and datasheet |
| [cad/legs/](cad/legs/), [eyes/](cad/eyes/), [base/](cad/base/), [body/](cad/body/) | jenscolt's parts rebuilt as parameters (build123d), each checked against its mesh; `cad/robot` builds the printed parts from them |
| [cad/carcass-jenscolt/](cad/carcass-jenscolt/) | jenscolt's model, unmodified (CC BY-NC-SA): the looks reference the conversions are measured against |
| [cad/](cad/) | The conventions every design follows and [how a design is made and checked](cad/METHOD.md); [`_template/`](cad/_template/) to start a new design |
| [cad/motion.py](cad/motion.py), [cad/fits.py](cad/fits.py) | The approved leg motion over a crank turn, and the measured clearances every design takes its holes and gaps from |
| [print/](print/) | Print plates: `robot/` (one per colour; pick single parts in Bambu Studio) and the printed `coupons/` batches, with the standard print settings |
| [kits/](kits/) | The [assembly manual](kits/assembly-manual/) of the whole robot, and the [archived step kits](kits/README.md) of the coupon and test prints |
| [viewer/](viewer/) | The whole robot in 3D, walking live in MuJoCo: [open it in the browser](https://morante-robotics.github.io/spider-bot-replica/) |
| [hardware.md](hardware.md) | The shopping list: motor, cells, springs, switch, connector, screws, LEDs |
| [measurements.csv](measurements.csv) | Every caliper measurement of a printed part, the source of the fits |
| [sim/](sim/) | The leg simulators that chose the toy leg, and the robot walking in MuJoCo (check 21; the model is a [download](sim/README.md#the-mujoco-model)) |
| [tools/](tools/) | Scripts: `cad_verify.py` checks a mechanism before printing, `fresh.py` keeps the manual current, `rounds.py` runs a design in rounds, `mesh_ref.py` measures a part against its mesh, `bambu_plate.py` lays out and slices plates, `figures.py` and `workshop_kit.py` make the assembly sheets; `tests/` keeps them honest |

## Run the code

Install [uv](https://docs.astral.sh/uv/), then run `uv sync` here: it sets up Python 3.12 and every library at the
versions in `uv.lock`. Then `uv run python tools/<script>.py --help`, or `uv run python build.py` in a CAD folder.

Once per clone, turn on the pre-commit check that the manual is current in every milestone
commit (one that touches a plate, a kit or the build log; CAD changes in between may leave it for later):
`git config core.hooksPath .githooks`. `python3 tools/fresh.py check` names what is stale and the command that
makes it again.

## License

Code is licensed under the [MIT License](LICENSE). Texts, photos, videos and designs are licensed under
[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/),
except the carcass files based on [Spidey-Bot by jenscolt](https://www.thingiverse.com/thing:5196618) and everything
derived from them (the robot's shells and legs, and the [assembly manual](kits/assembly-manual/), which shows them), which are CC BY-NC-SA like the original
([`LICENSE.txt`](cad/carcass-jenscolt/LICENSE.txt)).
