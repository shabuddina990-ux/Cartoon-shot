import os,sys;os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('v',exist_ok=True)
import numpy as np,onnxruntime as ort,soundfile as sf,subprocess,json,re,importlib,scipy.signal as ss
from kokoro_onnx.config import DEFAULT_VOCAB as V
from kokoro_onnx.tokenizer import Tokenizer
EP=importlib.import_module(os.environ.get('EP','episode'))
S=ort.InferenceSession('kokoro-v1.0.onnx',providers=['CPUExecutionProvider']);Z=np.load('voices-v1.0.bin');TK=Tokenizer()
mix=lambda **k:sum(Z[n]*w for n,w in k.items())
VO={'dog':(mix(am_onyx=.55,bm_george=.45),-1.6,.98),'cat':(mix(af_bella=.45,bf_emma=.55),.4,1.0),'ham':(mix(am_puck=.6,bm_fable=.4),4.2,1.02)}
FIX=[('eɪ','eː'),('oʊ','oː'),('əʊ','oː'),('aɪ','I'),('aʊ','W'),('ɔɪ','Y'),('tʃ','ʧ'),('dʒ','ʤ'),('ð','d'),('θ','t'),('ʌ','ɔ'),('æ','a'),('ɚ','ər'),('ɝ','ɜr'),('ɐ','a'),('ɾ','t'),('ᵻ','ɪ'),('ʔ','t')]
def accent(t):
    "plain English in, light Jamaican pronunciation out"
    p=TK.phonemize(t,'en-us')
    for a,b in FIX:p=p.replace(a,b)
    return ''.join(c for c in p if c in V)
def words(m,a):
    s,_=m.transcribe(ss.resample_poly(a,1,3).astype('float32'),beam_size=5,word_timestamps=True);return [w for x in s for w in x.words]
from faster_whisper import WhisperModel
M=WhisperModel('small.en',device='cpu',compute_type='int8')
times={};tot=0
for i,l in enumerate(EP.LINES):
    k=f'l{i:02d}';ph=l.get('ph') or accent(l['say']);bad=[c for c in ph if c not in V];assert not bad,(k,bad)
    st,semi,s0=VO[l['who']];t=[V[c] for c in ph];nm=[x.name for x in S.get_inputs()]
    a=S.run(None,{nm[0]:np.array([[0,*t,0]],np.int64),'style':st[len(t)].astype(np.float32).reshape(1,256),'speed':np.array([l.get('speed',1)*s0],np.float32)})[0].ravel()
    sf.write('v/_.wav',a,24000)
    f=f"rubberband=pitch={2**(semi/12)}:formant=shifted," if semi else "";eq="equalizer=f=110:t=q:w=1:g=2," if l['who']=='dog' else ""
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','v/_.wav','-af',f+eq+"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=70,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000",'-ac','1',f'v/{k}.wav'],check=True)
    a,_=sf.read(f'v/{k}.wav',dtype='float32');w=words(M,a);d=len(a)/48000;tot+=d
    n=lambda s:len(re.sub(r'\W','',s));T=sum(n(x.word) for x in w) or 1;C=sum(n(c) for c in l['cap']);q=0;out=[]
    for j,c in enumerate(l['cap']):
        r=q/C;acc=0;best=(9,0)
        for x in w:
            if abs(acc/T-r)<best[0]:best=(abs(acc/T-r),x.start)
            acc+=n(x.word)
        out.append(0 if j==0 else round(max(best[1],out[-1]+.25),2));q+=n(c)
    times[k]=out;print(k,l['who'],f'{d:.2f}s','| heard:',''.join(x.word for x in w).strip(),'|',out)
json.dump(times,open('v/times.json','w'));print('speech total',round(tot,1),'s (aim 26-36)')
