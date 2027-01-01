#!/bin/sh
# py3d.sh szenen.py probe ... ; Blender + OpenGL ohne Grafikkarte
LP_NUM_THREADS=${KERNE:-2} exec uv run -q --python 3.13 --with bpy --with moderngl --with opencv-python-headless python -W ignore "$@"
