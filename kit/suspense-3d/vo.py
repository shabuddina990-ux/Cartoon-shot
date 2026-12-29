import re,json,subprocess,difflib,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
R=44100;import os;T0=os.path.expanduser('~/tts/');os.makedirs('vo',exist_ok=True)
vs={v:np.fromfile(T0+v+'.bin',np.float32).reshape(-1,1,256) for v in('af_heart','af_bella','am_michael','af_sarah','af_nova')}
np.savez('voices.npz',**vs);K=Kokoro(T0+'model.onnx','voices.npz')
# role: voice, speed, pitch
RO=dict(MIA=('af_bella',1.02,1.07),MOM=('af_heart',1.03,.97),DAD=('am_michael',1.0,.95),DOOR=('am_michael',.92,.95),CALL=('af_sarah',1.08,1.0))
L=[('DOOR',"Hey honey, it's Dad. I forgot my keys. Open the door.",.5),
('MIA',"Mom. Dad is outside.",.35),('MOM',"At three in the morning? I'll get it.",.25),('MIA',"Wait! Don't touch the lock.",.3),
('MOM',"Mia, it's freezing out there!",.45),('MIA',"Mom. Look behind you.",.75),('DAD',"Why is everybody awake?",.7),
('MOM',"If you're here, then who is outside?",.6),('DOOR',"Hey honey, it's Dad. I forgot my keys. Open the door.",.5),
('MIA',"It's the same words. The exact same way.",.35),('DAD',"That's my voice. But I never said that.",.4),
('MIA',"Somebody copied it with A.I.",.4),('MOM',"Check the camera.",.45),('MIA',"Nobody is at the door. It's just a speaker.",.55),
('MIA',"And two people are hiding behind our car!",.6),('DAD',"Get away from the door. I'm calling 911.",.35),
('CALL',"Stay inside and keep the doors locked. Officers are on the way.",.35),('DAD',"Mia, turn on every light!",.8),
('MOM',"They're running away!",.55),('MIA',"A voice can be faked. So now, our family has a secret code word.",.9),
('DOOR',"Hey honey, it's Dad.",.6),('MIA',"What's the code word?",2.0),('MIA',"Does your family have one?",1.1)]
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
t=1.1;P=[];tr=[]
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
