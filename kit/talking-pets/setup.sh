#!/bin/bash
# installs the voice engine and libraries, compiles the renderer
set -e; cd "$(dirname "$0")"
pip install --break-system-packages -q numpy scipy soundfile pillow opencv-python-headless onnxruntime kokoro-onnx faster-whisper huggingface_hub 2>&1 | grep -i "^error" || true
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $f ] || curl -fsSL -m 400 -o $f $B/$f; done
gcc -O3 -march=native -ffast-math -shared -fPIC r.c -o r.so -lm
python3 -c "import cv2,soundfile,kokoro_onnx,faster_whisper; print('setup ready')"
