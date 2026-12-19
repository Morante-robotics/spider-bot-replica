#!/bin/bash
# three.js r147, the last release with classic (non-module) scripts: one file the page loads with a plain
# <script src>, so index.html opens from disk (file://) in Safari, Firefox and Chrome, offline.
# `vendor.sh` alone: that; `vendor.sh mujoco [DIR]`: MuJoCo for the browser (below).
set -e
B=https://cdn.jsdelivr.net/npm/three@0.147.0
cd "$(dirname "$0")/.."
if [ "$1" != "mujoco" ]; then
for f in build/three.min.js examples/js/controls/OrbitControls.js examples/js/loaders/GLTFLoader.js \
         examples/js/environments/RoomEnvironment.js examples/js/utils/BufferGeometryUtils.js; do
  curl -sfL "$B/$f"; echo
done > three-r147.js
fi

# MuJoCo for the browser (the live viewer, viewer/src/build.py): the official WebAssembly build, npm @mujoco/mujoco, the
# same version as the Python pin in pyproject.toml. Not committed: `vendor.sh mujoco [DIR]` (default viewer/dist) puts
# mujoco.js and mujoco.wasm (the single-thread build, not mt/) there, after checking the tarball's sha256.
if [ "$1" = "mujoco" ]; then
  VER=3.10.0
  SHA=eb244d819def9486f01d319ccdfedaec9038963001887faeabe437ac4695eef5
  DEST="${2:-dist}"; mkdir -p "$DEST"; DEST="$(cd "$DEST" && pwd)"
  T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
  curl -sfL "https://registry.npmjs.org/@mujoco/mujoco/-/mujoco-$VER.tgz" -o "$T/mujoco.tgz"
  GOT="$(shasum -a 256 "$T/mujoco.tgz" | cut -d' ' -f1)"
  [ "$GOT" = "$SHA" ] || { echo "mujoco-$VER.tgz: sha256 $GOT, expected $SHA" >&2; exit 1; }
  tar xzf "$T/mujoco.tgz" -C "$T" package/mujoco.js package/mujoco.wasm
  cp "$T/package/mujoco.js" "$T/package/mujoco.wasm" "$DEST/"
  echo "mujoco $VER -> $DEST"
fi
