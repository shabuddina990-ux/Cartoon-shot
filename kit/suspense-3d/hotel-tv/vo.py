import re,json,subprocess,difflib,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
R=44100;import os;T0=os.path.expanduser('~/tts/');os.makedirs('vo',exist_ok=True)
vs={v:np.fromfile(T0+v+'.bin',np.float32).reshape(-1,1,256) for v in('af_heart','af_bella','am_michael','af_sarah','am_fenrir')}
np.savez('voices.npz',**vs);K=Kokoro(T0+'model.onnx','voices.npz')
# role: voice, speed, pitch
RO=dict(AVA=('af_bella',1.1,1.03),JAY=('am_michael',1.08,1.06),MAN=('am_fenrir',.92,.88),DESK=('af_sarah',1.08,1.0))
L=[('AVA',"Jay! Why are we on the TV?",.2),('JAY',"That's live. It just copied my wave!",.3),
('AVA',"So there's a camera in this room.",.3),('JAY',"Lights off. A lens will shine.",.55),
('AVA',"There! Inside the smoke detector.",1.5),
('MAN',"This is the front desk. Don't touch the smoke detector.",.5),
('AVA',"How does he know?",.35),('JAY',"Because he's watching us.",.45),
('AVA',"Act normal. Grab your coat. We're leaving.",.7),
('JAY',"Did you just call our room?",.25),('DESK',"No. Nobody called you. I'm calling the police.",.4),
('AVA',"If you find a hidden camera, don't touch it. Leave, and call the police.",.35),
('AVA',"Do you check your hotel room? Yes, or no?",.6),
('JAY',"Ava? Look at the lobby TV.",2.3)]
C={}
def make(i,ro,tx):
    if (ro,tx) in C:return C[ro,tx]
    v,s,p=RO[ro];x,sr=K.create(tx,voice=v,speed=s,lang='en-us');wavfile.write(f'vo/{i}r.wav',sr,(x/np.abs(x).max()*30000).astype(np.int16))
    af=f'aresample=44100,rubberband=pitch={p}:formant=preserved:pitchq=quality,highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3300:t=q:w=1.1:g=2.5,aexciter=amount=1.2:drive=4:freq=7000:ceil=16000,highshelf=f=9000:g=3,deesser=i=0.3:m=0.4:f=0.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=100:makeup=2'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'vo/{i}r.wav','-af',af,'-ar',str(R),'-ac','1',f'vo/{i}.wav'],check=True)
    x=wavfile.read(f'vo/{i}.wav')[1]/32768.;k=np.where(np.abs(x)>.012)[0];x=x[max(0,k[0]-900):k[-1]+3000]
    x=x*(.17/np.sqrt((x[np.abs(x)>.02]**2).mean()));q=np.abs(x);x=np.where(q>.7,np.sign(x)*(.7+.25*np.tanh((q-.7)/.25)),x);n=440;x[:n]*=np.linspace(0,1,n);x[-n*2:]*=np.linspace(1,0,n*2);C[ro,tx]=x;return x
from faster_whisper import WhisperModel
W=WhisperModel('base.en',device='cpu',compute_type='int8');nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
t=.14;P=[];tr=[]
for i,(ro,tx,g) in enumerate(L):
    x=make(i,ro,tx);d=len(x)/R;ws=[w for q in W.transcribe(resample_poly(x,160,441).astype(np.float32),word_timestamps=True,beam_size=5)[0] for w in q.words]
    say=tx.split();m=difflib.SequenceMatcher(None,[nz(w) for w in say],[nz(w.word) for w in ws],autojunk=False);T=[None]*len(say)
    for b in m.get_matching_blocks():
        for k in range(b.size):T[b.a+k]=ws[b.b+k].start
    if None in T:print('??',ro,tx,'| heard:',' '.join(w.word.strip() for w in ws))
    T[0]=0.0
    for k in range(len(T)):
        if T[k] is None:
            r=next((q for q in range(k,len(T)) if T[q] is not None),len(T));e=T[r] if r<len(T) else d-.15;T[k]=T[k-1]+(e-T[k-1])/(r-k+1)
        if k:T[k]=max(T[k],T[k-1]+.08)
    P.append(dict(r=ro,a=round(t,3),b=round(t+d,3),w=[[w,round(t+float(q),3)] for w,q in zip(say,T)]));tr.append((t,ro,x));t+=d+g
D=round(t,2);st={}
for ro in RO:st[ro]=np.zeros(int(D*R)+R)
for a,ro,x in tr:s=int(a*R);st[ro][s:s+len(x)]+=x
np.savez('st.npz',**st);al=sum(st.values());h=R//30
env=[np.sqrt((al[max(0,i*h-h//2):i*h+h]**2).mean()) for i in range(int(D*30)+2)];env=np.clip(np.array(env)/.22,0,1)
json.dump(dict(D=D,P=P,E=[round(float(e),2) for e in env]),open('tl.json','w'));print('length',D);print([(i,p['r'],p['a'],p['b']) for i,p in enumerate(P)])
