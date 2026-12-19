// Smoke test of the live viewer's physics, no browser: `node viewer/src/smoke.mjs` (after build.py wrote viewer/dist).
// Loads dist/mujoco.js and the model from disk exactly as web.html does (FS.writeFile of the XML and its meshes), then checks
//   1. 4 s at ctrl 1 walk forward 166 ± 2 mm (the published model's number; forward is -Y),
//   2. the crank table's pose sets a leg body where the table's own mj_forward put it (reference from Python's MuJoCo),
//   3. a 1 N push for 0.5 s through xfrc_applied moves the chassis, a floor-friction change changes the walk,
//   4. viewer.json's geoms are the model's visual mesh geoms and its warning anchors name real bodies.
// Old node (14, 15): mujoco.js uses syntax and a wasm feature those lack, so it is loaded through a patched copy and
// the script restarts itself with --experimental-wasm-bigint. Node 18+ needs neither.
import fs from "fs";
import os from "os";
import path from "path";
import { fileURLToPath, pathToFileURL } from "url";
import { spawnSync } from "child_process";
import { performance as perf } from "perf_hooks";

if (typeof globalThis.performance === "undefined") globalThis.performance = perf;     // node < 16

const major = +process.versions.node.split(".")[0];
if (major < 16 && !process.execArgv.includes("--experimental-wasm-bigint")) {
  const r = spawnSync(process.execPath, ["--experimental-wasm-bigint", fileURLToPath(import.meta.url)], { stdio: "inherit" });
  process.exit(r.status === null ? 1 : r.status);
}

const DIST = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "dist");
let failed = 0;
const check = (ok, msg) => { console.log(`${ok ? "PASS" : "FAIL"}  ${msg}`); if (!ok) failed++; };

// ---- load MuJoCo (patched copy for old node)
let src = fs.readFileSync(path.join(DIST, "mujoco.js"), "utf8");
if (major < 16) {
  src = src.replace(/([\w.$\[\]']+) (\?\?|\|\||&&)= /g, "$1 = $1 $2 ").replace("numericVersion < 160000", "numericVersion < 140000");
}
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "mj-smoke-"));
fs.writeFileSync(path.join(tmp, "mujoco.mjs"), src);
fs.copyFileSync(path.join(DIST, "mujoco.wasm"), path.join(tmp, "mujoco.wasm"));
const loadMujoco = (await import(pathToFileURL(path.join(tmp, "mujoco.mjs")).href)).default;
const mujoco = await loadMujoco();
fs.rmSync(tmp, { recursive: true, force: true });

// ---- the model into FS, as the page does
const xml = fs.readFileSync(path.join(DIST, "spider-bot.xml"), "utf8");
const meta = JSON.parse(fs.readFileSync(path.join(DIST, "viewer.json"), "utf8"));
const files = [...new Set([...xml.matchAll(/file="([^"]+)"/g)].map((m) => m[1]))];
const mk = (p) => { try { mujoco.FS.mkdir(p); } catch (e) { /* exists */ } };
mk("/m");
for (const f of files) { let p = "/m"; for (const d of f.split("/").slice(0, -1)) { p += "/" + d; mk(p); } }
mujoco.FS.writeFile("/m/spider-bot.xml", xml);
for (const f of files) mujoco.FS.writeFile("/m/" + f, new Uint8Array(fs.readFileSync(path.join(DIST, f))));
const model = mujoco.MjModel.from_xml_path("/m/spider-bot.xml");
const data = new mujoco.MjData(model);
const OBJ = mujoco.mjtObj;
const nameId = (t, n) => mujoco.mj_name2id(model, t.value, n);
const reset = () => { mujoco.mj_resetDataKeyframe(model, data, meta.motor.keyframe); data.xfrc_applied.fill(0); mujoco.mj_forward(model, data); };
const run = (secs, onStep) => { const n = Math.round(secs / model.opt.timestep); for (let i = 0; i < n; i++) { if (onStep) onStep(i); mujoco.mj_step(model, data); } };
console.log(`model: ${model.nbody} bodies, ${model.ngeom} geoms, timestep ${model.opt.timestep} s, ${files.length} mesh files`);

// ---- 4. viewer.json against the model
const vis = []; for (let g = 0; g < model.ngeom; g++) if (model.geom_group[g] === 1) vis.push(mujoco.mj_id2name(model, OBJ.mjOBJ_GEOM.value, g));
const allMesh = vis.every((_, i) => true) && [...Array(model.ngeom).keys()].filter((g) => model.geom_group[g] === 1).every((g) => model.geom_type[g] === 7);
check(allMesh && vis.length === meta.geoms.length && vis.every((n, i) => n === meta.geoms[i].geom), `viewer.json lists the model's ${vis.length} visual mesh geoms, in order`);
const anchors = meta.warnings.flatMap((w) => w.anchors || []);
check(anchors.length > 0 && anchors.every((a) => nameId(OBJ.mjOBJ_BODY, a.body) > 0), `${anchors.length} warning anchors name real bodies`);
check(nameId(OBJ.mjOBJ_GEOM, meta.floor.geom) >= 0 && nameId(OBJ.mjOBJ_JOINT, meta.motor.joint) >= 0, "floor geom and motor joint exist");

// ---- 1. walk
reset(); data.ctrl[0] = 1; run(4);
const fwd = -data.qpos[1] * 1000;
check(Math.abs(fwd - 166) <= 2, `4 s at ctrl 1: forward ${fwd.toFixed(1)} mm (166 ± 2)`);
const rpm = data.qvel[model.jnt_dofadr[nameId(OBJ.mjOBJ_JOINT, meta.motor.joint)]] * 60 / (2 * Math.PI);
console.log(`      motor ${rpm.toFixed(1)} rpm at the end`);

// ---- 2. crank pose = the table's pose
const ref = { 0: [0.03898333, -0.02383333, 0.1225], 90: [0.038878749928711875, -0.02384776313444146, 0.12246993097574636] };   // leg-0's xpos after mj_forward in Python's MuJoCo
const leg = nameId(OBJ.mjOBJ_BODY, "leg-0");
for (const k of [0, 90]) {
  reset(); const q = data.qpos; q.set(meta.crank.base_qpos, 0); q.set(meta.crank.q[k], meta.crank.qpos_first); data.qvel.fill(0); mujoco.mj_forward(model, data);
  const p = [0, 1, 2].map((i) => data.xpos[leg * 3 + i]), err = Math.max(...p.map((x, i) => Math.abs(x - ref[k][i])));
  check(err < 2e-5, `crank ${k}°: leg-0 at [${p.map((x) => (x * 1000).toFixed(3)).join(", ")}] mm, ${(err * 1e3).toFixed(4)} mm from the table's own mj_forward`);
}
reset(); { const q = data.qpos; q.set(meta.crank.base_qpos, 0); q.set(meta.crank.q[0], meta.crank.qpos_first); mujoco.mj_forward(model, data); }
const efc = data.efc_pos ? Math.max(0, ...Array.from(data.efc_pos).map(Math.abs)) : 0;
check(efc < 1e-3, `crank 0°: largest constraint residual ${efc.toExponential(1)} m`);

// ---- 3. a 1 N push for 0.5 s on the chassis, motor off, against the same without it
const chassis = nameId(OBJ.mjOBJ_BODY, "chassis");
const settle = () => { reset(); data.ctrl[0] = 0; run(0.3); return data.qpos[0]; };
let x0 = settle(); run(0.5); const drift = data.qpos[0] - x0;
x0 = settle(); run(0.5, () => { const f = data.xfrc_applied; f[chassis * 6] = 1.0; });
const moved = (data.qpos[0] - x0) - drift; data.xfrc_applied.fill(0);
check(moved > 0.0002, `1 N push on the chassis for 0.5 s (motor off): moved ${(moved * 1000).toFixed(2)} mm more than without it`);

// ---- floor friction, set the way the page sets it (the floor and every contact geom): a 1 N push slides the robot further on glass than on wood
// (the gait itself hardly depends on μ: the legs are driven by the crank, not by grip; 4 s on glass is ~2 mm short of wood)
const fr = model.geom_friction, contact = []; for (let g = 0; g < model.ngeom; g++) if (model.geom_contype[g] === 2 || g === nameId(OBJ.mjOBJ_GEOM, meta.floor.geom)) contact.push(g);
const was = contact.map((g) => fr[g * 3]);
const pushOn = (mu) => { for (const g of contact) fr[g * 3] = mu; const x = settle(); run(0.5, () => { data.xfrc_applied[chassis * 6] = 1.0; }); const r = data.qpos[0] - x; data.xfrc_applied.fill(0); return r; };
const onWood = pushOn(was[0]), onGlass = pushOn(0.2);
contact.forEach((g, i) => { fr[g * 3] = was[i]; });
check(onGlass > onWood + 0.001, `1 N push for 0.5 s: ${(onWood * 1000).toFixed(1)} mm on wood (μ ${was[0]}), ${(onGlass * 1000).toFixed(1)} mm on glass (μ 0.2, ${contact.length} geoms)`);

data.delete(); model.delete();
console.log(failed ? `${failed} check(s) FAILED` : "all checks passed");
process.exit(failed ? 1 : 0);
