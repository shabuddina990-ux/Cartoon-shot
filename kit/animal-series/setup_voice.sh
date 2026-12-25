#!/bin/bash
# Installs the natural voice (Kokoro, stock voices) and the word timer (Whisper). Needs pypi.org, files.pythonhosted.org, huggingface.co and us.aws.cdn.hf.co allowed.
set -e
pip install -q --break-system-packages kokoro-onnx faster-whisper
D=${1:-$HOME/tts}; mkdir -p "$D"; cd "$D"; B=https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main
[ -s model.onnx ] || { curl -fL -sS -m 400 -o m.part $B/onnx/model.onnx; mv m.part model.onnx; }
for v in am_fenrir am_michael am_puck af_heart; do [ -s $v.bin ] || curl -fL -sS -m 60 -o $v.bin $B/voices/$v.bin; done
python3 -c "
import numpy as np,glob
np.savez('voices.npz',**{f[:-4]:np.fromfile(f,np.float32).reshape(-1,1,256) for f in glob.glob('a*_*.bin')})"
echo "voice ready in $D"
