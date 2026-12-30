# Capstone 1 · Spider-Bot

Part of my [robotics capstones](https://github.com/Morante-robotics#the-path), my path to building robots,
one robot at a time.

Replica of the Spider-Bot from Avengers Campus: 8 legs moved by a single motor, LED eyes, and it walks as soon
as it is switched on (no remote control). It starts from [Spidey-Bot by jenscolt](https://www.thingiverse.com/thing:5196618),
a static display model, rebuilt as parametric CAD at full size (S 1.0) with the mechanism fitted inside.

**Hardware:** no microcontroller. One N20 gear motor turns four crankshafts that move the eight legs, six button
cells (AG13) power it, and two 5 mm LEDs light the eyes. Full list: [`hardware.md`](hardware.md).

<a href="https://morante-robotics.github.io/spider-bot-replica/"><img src="build-log/images/turntable.gif" width="480" alt="The whole robot as it stands today, turning while the legs walk through the 24 crank poses"></a>

*The robot as it stands today. **[Open it in 3D](https://morante-robotics.github.io/spider-bot-replica/)** in the
browser: turn it, look inside, step the legs, see the check's warnings where they happen.*

## Start here

1. **[See it in 3D](https://morante-robotics.github.io/spider-bot-replica/)**: the robot as it stands today.
2. **[Build it](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html)**: the assembly
   manual, from the print plates to the first run, one picture per step.
3. **[Follow the build](build-log.md)**: the story step by step, dead ends included, so it can be repeated; its
   **Open items** list what is left. The [AI log](ai-log.md) records what was designed with AI help and how it was
   checked.

CI builds the viewer from the CAD on every push to `main`, and refuses a milestone that leaves the manual behind.

## How it works

One N20 gear motor drives a small gear train that turns four crankshafts, one per pair of legs. Each leg rides on a
crank pin at its root and slides on a post at the base's edge, so as the crank turns, the foot lifts, swings forward
and pushes back. The legs move in two groups of four, half a turn apart, so four feet are always on the ground. Six
AG13 button cells (3 V) power the motor and the two LED eyes through a switch.

<img src="sim/images/walk.gif" width="480" alt="The whole robot walking in the MuJoCo physics simulation">

*The robot walking in MuJoCo, the physics check every design passes before it is printed
([the model](sim/README.md#the-mujoco-model-and-the-viewer)).*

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

Once per clone, `git config core.hooksPath .githooks` turns on the check that a commit does not leave the manual behind.

## License

Code is licensed under the [MIT License](LICENSE). Texts, photos, videos and designs are licensed under
[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/),
except the carcass files based on [Spidey-Bot by jenscolt](https://www.thingiverse.com/thing:5196618) and everything
derived from them (the robot's shells and legs), which are CC BY-NC-SA like the original
([`LICENSE.txt`](cad/carcass-jenscolt/LICENSE.txt)).
