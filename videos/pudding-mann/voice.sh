#!/bin/sh
# Stimme je Satz + Wortzeiten: ./voice.sh  (Microsoft Edge Neural, kostenlos)
mkdir -p voice; uv run -q --with edge-tts python voice.py
