#!/bin/bash
# Run inside your copy of this folder. Voices (Kokoro stock voices), Whisper, three.js.
set -e
H=$(pwd); bash ${1:-../experiment}/setup_voice.sh; cd ~/tts; B=https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main
for v in af_bella af_sarah af_nova am_eric am_adam; do [ -s $v.bin ] || curl -fL -sS -m 60 -o $v.bin $B/voices/$v.bin; done
cd "$H"; [ -d node_modules/three ] || npm i --silent three@0.170; echo "3d kit ready"
