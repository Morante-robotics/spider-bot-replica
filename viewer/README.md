# Whole-robot viewer

The whole robot in 3D, running live: the robot's MuJoCo model (the one check 21 walks, `tools/mjcf_export.py`)
simulated in the browser by the official WebAssembly build of MuJoCo (`@mujoco/mujoco` 3.10.0, the Python pin's
version), every part drawn from its real STL, and the warnings of cad_verify's report marked on their parts. It walks,
it can be pushed, slowed down, run on another floor or battery voltage, and stopped at any of the 24 crank poses.

**Open it:** **https://morante-robotics.github.io/spider-bot-replica/** (any recent browser, phone included). It is
not kept in git: on every push to `main` that changes the CAD or the page, `verify.yml` builds the robot, runs the
full check, builds the viewer from that run (`src/build.py`, its warnings from that run's report), checks its physics
(`src/smoke.mjs`) and uploads it as `viewer-dist.zip` to the release
[`mujoco-latest`](https://github.com/Morante-robotics/spider-bot-replica/releases/tag/mujoco-latest); `viewer.yml`
then deploys it on GitHub Pages with `kits/` under `/kits/`. A failing check leaves the last good viewer online.

**Run it locally** (to see a change before pushing it):

```bash
uv run python viewer/src/build.py --out viewer/dist [--model sim/mujoco]   # ≈ 25 s with the hulls cached
python3 -m http.server 8766 --bind 127.0.0.1 --directory viewer/dist    # then open http://127.0.0.1:8766/
node viewer/src/smoke.mjs                                               # the physics without a browser
```

The page needs http: opened from disk it cannot fetch its model, and says so.

## What build.py makes

Into `viewer/dist/` (git-ignored): `spider-bot.xml` and `meshes/` (the published model with timestep 1 ms and the
motor's `ctrlrange` −1..1: ctrl = battery voltage / 3 V, negative = leads swapped; check 21 keeps 0.25 ms, and the
4 s walk differs by 4 %, `tools/tests/test_viewer_build.py`), `viewer.json`, `index.html` (a copy of `src/web.html`),
`three-r147.js`, and `mujoco.js` / `mujoco.wasm` (downloaded by `src/vendor.sh mujoco`, sha256-checked, when missing).

`viewer.json` keys: `geoms` (per visual geom: part, body, group, English label, moving, bought), `floor` (geom name,
friction), `motor` (actuator, nominal voltage, keyframe), `crank` (qpos of every joint but the free one at every 1° of
crank, so the slider sets a pose without physics), `warnings` (cad_verify's, each anchored to a part's body with the
point in that body's frame, metres), `report` (header, date), `model`, `mujoco`.

## The page

`web.html` is one file: three.js r147 (classic script) draws, MuJoCo (module script, `./mujoco.js`) simulates, and it keeps the look and tools of the first viewer: part groups with a checkbox per part, «See inside», «See-through shells», numbered warning markers and the warnings list, spin, reset view, the crank-pose slider. What the live physics adds, and where each value comes from:

| Control | What it does | Value from |
|---|---|---|
| Walk / Pause, Restart | steps `mj_step` to the wall clock (≤ 25 ms of physics per frame); Restart = `mj_resetDataKeyframe` | `motor.keyframe` (0, «walk») |
| Speed ×1 / ×0.5 / ×0.25 | sim seconds per wall second; a device that delivers < 90 % of what was asked for a second drops to the next speed by itself and says so | the page |
| Battery voltage 0–3 V, Reverse motor | `data.ctrl[0] = ±V / 3` | `motor.nominal_voltage`, `motor.ctrl_range` |
| Floor: wood, glass, carpet | sliding μ 0.35 (the model's), 0.2, 0.8 (the last two estimated from literature, not measured). MuJoCo uses the larger μ of the two geoms in contact, so the value is set on the floor geom and on every robot contact geom (`contype` 2), which carry the same μ in the model | `floor.friction`, the page |
| Push | drag a part (mouse or finger) while it walks: a spring-damper pulls the grabbed point to the pointer through `data.xfrc_applied` of that body (force and the torque of the offset), capped at 0.6 × the robot's weight, released on pointer up. Dragging the background turns the camera | the page |
| Crank pose slider | pauses the physics, sets `data.qpos` from the crank table, `mj_forward` | `crank` |
| Follow robot | the camera moves with the chassis, keeping the user's angle and distance | the page |
| Readout | sim time; distance forward (−Y, mm) from the last Restart or pose; speed over the last crank turn if it took < 2 s, else the last 2 s; the pinion's speed | `data` |

A warning the page has no plain words for shows its part names: add its English title and description to `words()`
in `src/web.html`.

`src/smoke.mjs` (node, no browser) loads `dist/mujoco.js` and the model from disk as the page does and checks: the 4 s walk at ctrl 1 (166 ± 2 mm), the crank table's pose against the leg's position from Python's MuJoCo, a 1 N push moving the chassis, a lower μ letting a push slide further, and `viewer.json` against the model. It also runs on node 14 (patched copy of `mujoco.js`, restarts itself with `--experimental-wasm-bigint`). The gait hardly depends on μ (the crank drives the legs; 4 s on glass is ≈ 2 mm short of wood): the floors differ when the robot is pushed or slips.

## Files

| File | What it is |
|---|---|
| `src/web.html` | The page: layout, texts, colours, the 3D scene, the simulation loop and the controls |
| `src/build.py` | Writes `dist/` (above) |
| `src/smoke.mjs` | The page's physics checked in node, without a browser |
| `src/vendor.sh` | Downloads `three-r147.js` again (no argument), or MuJoCo's WebAssembly build (`mujoco [DIR]`) |
| `three-r147.js` | three.js r147 with OrbitControls, GLTFLoader, RoomEnvironment and BufferGeometryUtils (MIT) |
| `turntable.gif` | The preview at the top of the repo's README: one turn of the camera while the legs walk |

## The preview GIF

`turntable.gif` was made from the first viewer (2026-12-18): the camera once round the robot at the home view's
height while the crank steps through its poses (72 frames, 12 fps, 480 px wide, 128 colours with ffmpeg). Make it
again by hand from the page (frames saved from its canvas while it walks) when the robot looks different.
