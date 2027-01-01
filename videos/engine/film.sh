#!/bin/sh
# film.sh name.mp4 [Prozesse] : ganzen Film zeichnen (fehlende Bilder), Ton mischen, zusammensetzen
E=$(dirname "$0"); N=${2:-4}; i=0; "$E"/py3d.sh szenen.py plan >/dev/null 2>&1
while [ $i -lt $N ]; do KERNE=1 "$E"/py3d.sh szenen.py film $i/$N 2>&1 | grep -v cycles & i=$((i+1)); done; wait
uv run -q --with numpy python ton.py && uv run -q --python 3.12 --with opencv-python-headless --with pillow --with numpy python "$E"/fertig3d.py "$1"
