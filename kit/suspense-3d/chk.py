import numpy as np,subprocess,os,glob
from faster_whisper import WhisperModel
x=np.frombuffer(subprocess.run('ffmpeg -v error -i a2.wav -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout,np.float32)
c=glob.glob(os.path.expanduser('~/.cache/huggingface/hub/*whisper*/snapshots/*/model.bin'));print(c)
s,_=WhisperModel(os.path.dirname(c[0]),compute_type='int8').transcribe(x)
for q in s:print(round(q.start,1),q.text)
