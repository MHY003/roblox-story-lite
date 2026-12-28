#!/bin/sh
# Standbilder je Szene (Mitte + kurz vor Schluss) -> $1
AT=$(node -e 'const p=require("./assets/plan.json").scenes;console.log(p.flatMap(s=>[s.t0+s.d*.45,s.t0+s.d-.12].map(x=>x.toFixed(2))).join(","))')
hyperframes snapshot . --at "$AT" --no-end --keep -o "$1"
