#!/usr/bin/env bash
# Komplettes 2D-Dialogvideo: toon/make.sh stories/<name> [--draft]
set -e; cd "$(dirname "$0")/.."
uv run -q --with edge-tts --with numpy --with scipy python toon/voice.py "$1"
uv run -q --with numpy --with scipy python toon/mix.py "$1"
node toon/render.mjs "$1" sheet
node toon/render.mjs "$1" video ${2:-}
