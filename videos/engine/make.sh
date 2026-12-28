#!/bin/sh
# im Videoordner: ../engine/make.sh  -> Stimme, Bild, Ton  (danach shots.sh, dann hyperframes render)
set -e; D=$(dirname "$0")
uv run -q --with edge-tts python $D/voice.py | grep -v " ok " || true
node $D/build.mjs; uv run -q --with numpy python $D/sound.py; node $D/build.mjs >/dev/null
