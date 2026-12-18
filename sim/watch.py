"""Watch the Spider-Bot walk in MuJoCo: the published model, sim/mujoco/spider-bot.xml, with the motor on.

The first run downloads the model CI published for the latest CAD (release «mujoco-latest») into sim/mujoco/; --fetch
downloads it again. To see uncommitted CAD changes, make it locally instead:
uv run python tools/mjcf_export.py cad/robot/verify.py --publish sim/mujoco

    uv run python sim/watch.py                      # MuJoCo's viewer, interactive (a window opens)
    uv run python sim/watch.py --gif sim/images/walk.gif [--seconds 6]   # a clip seen from the follow camera

In the viewer: the robot starts walking at once (the keyframe «walk»: motor at full voltage, the walking turn).
Space pauses, Backspace restarts (then Simulation → Load key to switch the motor on again). Camera: Rendering →
Camera → «follow» keeps the robot in view; with the free camera, double-click a part to centre on it, right-drag to
turn, scroll to zoom. Rendering → Model elements → Group 3 shows the convex hulls the physics uses.

The walk check on the same physics is tools/walk.py (cad_verify check 21).
"""
import argparse
import os

import mujoco

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, "mujoco", "spider-bot.xml")
RELEASE = ("https://github.com/Morante-robotics/spider-bot-replica/releases/download/mujoco-latest/"
           "spider-bot-mujoco.zip")


def fetch(dest=os.path.dirname(MODEL)):
    """Download and unpack the model CI published (spider-bot.xml, meshes/, masses.json) into dest."""
    import io
    import urllib.request
    import zipfile
    print(f"downloading {RELEASE}")
    with urllib.request.urlopen(RELEASE, timeout=60) as r:
        zipfile.ZipFile(io.BytesIO(r.read())).extractall(dest)


def clip(model, path, seconds, fps=15, size=(300, 450)):
    from PIL import Image
    data = mujoco.MjData(model)
    mujoco.mj_resetDataKeyframe(model, data, 0)
    r = mujoco.Renderer(model, *size)
    every = max(1, int(round(1.0 / (fps * model.opt.timestep))))
    frames, step = [], 0
    while data.time < seconds:
        mujoco.mj_step(model, data)
        step += 1
        if step % every == 0:
            r.update_scene(data, camera="follow")
            frames.append(Image.fromarray(r.render()).convert("P", palette=Image.ADAPTIVE, colors=64))
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=int(1000 / fps), loop=0, optimize=True)
    fwd = -data.qpos[1] * 1000                       # forward is -Y (cad/README.md)
    print(f"{path}: {len(frames)} frames, {seconds:g} s simulated, {fwd:.0f} mm forward "
          f"({fwd / seconds:.1f} mm/s)")


def screen_asleep():
    """macOS only: True when the main display sleeps (GLFW then finds no monitor and the viewer segfaults)."""
    import sys
    if sys.platform != "darwin":
        return False
    import ctypes
    cg = ctypes.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
    cg.CGMainDisplayID.restype = ctypes.c_uint32
    cg.CGDisplayIsAsleep.argtypes = [ctypes.c_uint32]
    return bool(cg.CGDisplayIsAsleep(cg.CGMainDisplayID()))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--gif", help="write a clip here instead of opening the viewer")
    ap.add_argument("--seconds", type=float, default=6.0)
    ap.add_argument("--fetch", action="store_true", help="download the published model again")
    a = ap.parse_args()
    if a.fetch or not os.path.exists(MODEL):
        fetch()
    model = mujoco.MjModel.from_xml_path(MODEL)
    if a.gif:
        clip(model, a.gif, a.seconds)
        return
    if screen_asleep():
        raise SystemExit("the screen is asleep or locked: MuJoCo's viewer needs it awake (it crashes otherwise). "
                         "Wake it, or make a clip with --gif.")
    from mujoco import viewer
    data = mujoco.MjData(model)
    mujoco.mj_resetDataKeyframe(model, data, 0)
    viewer.launch(model, data)


if __name__ == "__main__":
    main()
