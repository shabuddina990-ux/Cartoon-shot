import os,sys,re,json,subprocess,difflib,numpy as np
from scipy.io import wavfile
from kokoro_onnx import Kokoro
os.makedirs('vo',exist_ok=True)
R=44100;VOICE='am_fenrir';SPEED=1.06;TTS=os.environ.get('TTS_DIR',os.path.expanduser('~/tts'))
# (scene, words on screen and spoken, pause after)
L=[(0,"Let's turn this bunk bed",.03),(0,"into a giant claw machine.",.3),
(1,"First, try a hook.",.25),(1,"It slips right off.",.3),
(2,"A round toy has nothing to hook.",.15),(2,"But squeeze it, and friction holds on.",.32),
(3,"So we take two salad tongs,",.05),(3,"and hang them from a string.",.3),
(4,"Nope!",.22),(4,"They just stay open.",.32),
(5,"So we add a ring,",.05),(5,"made from a roll of tape.",.32),
(6,"Now pull the string.",.15),(6,"The tongs slide up into the ring,",.05),(6,"and the ring squeezes them shut!",.3),
(7,"We got one!",.4),
(8,"But it only reaches one spot.",.18),(8,"So we hang it from a roller skate.",.32),
(9,"The skate rolls left and right,",.05),(9,"and the bar rolls front and back.",.3),
(10,"Now it can reach every toy,",.05),(10,"in the whole bed.",.32),
(11,"Cranes at shipping ports move the same way,",.05),(11,"with boxes as long as a bus.",.35),
(12,"There's just one problem.",.35),(12,"It won't let go.",.4),
(13,"Part two is next.",.9)]

K=Kokoro(TTS+'/model.onnx',TTS+'/voices.npz')
def clean(i,x,sr):
    wavfile.write(f'vo/{i}r.wav',sr,(x/np.abs(x).max()*30000).astype(np.int16))
    af='aresample=44100,highpass=f=75,equalizer=f=240:t=q:w=1:g=-2,equalizer=f=1500:t=q:w=1:g=1,equalizer=f=3400:t=q:w=1.1:g=3,aexciter=amount=1.3:drive=4:freq=7000:ceil=16000,highshelf=f=9000:g=4,deesser=i=0.25:m=0.4:f=0.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'vo/{i}r.wav','-af',af,'-ar',str(R),'-ac','1',f'vo/{i}.wav'],check=True)
    x=wavfile.read(f'vo/{i}.wav')[1]/32768.;k=np.where(np.abs(x)>.012)[0];x=x[max(0,k[0]-900):k[-1]+2600]
    x=x*(.17/np.sqrt((x[np.abs(x)>.02]**2).mean()));p=np.abs(x);x=np.where(p>.7,np.sign(x)*(.7+.25*np.tanh((p-.7)/.25)),x)
    n=int(.01*R);x[:n]*=np.linspace(0,1,n);x[-n*2:]*=np.linspace(1,0,n*2);return x
# lines that belong to one sentence are spoken in one breath, for natural melody
G=[];cur=[]
for n,l in enumerate(L):
    cur.append(n)
    if l[1][-1] in '.!?':G.append(cur);cur=[]
t=.12;parts=[]
for g in G:
    x,sr=K.create(' '.join(L[n][1] for n in g),voice=VOICE,speed=SPEED,lang='en-us');x=clean(g[0],x,sr);parts.append((t,x));t+=len(x)/R+L[g[-1]][2]
D=round(t+.05,2);out=np.zeros(int(D*R)+R)
for a,x in parts:s=int(a*R);out[s:s+len(x)]+=x
out=out[:int(D*R)];np.save('vo.npy',out);wavfile.write('vo/all.wav',R,(np.clip(out,-1,1)*32767).astype(np.int16))
# real word times from speech recognition, which also checks that the words can be understood
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
A16=resample_poly(out,160,441).astype(np.float32)
W=[w for q in WhisperModel('base.en',device='cpu',compute_type='int8').transcribe(A16,word_timestamps=True,beam_size=5)[0] for w in q.words]
nz=lambda s:re.sub(r"[^a-z0-9]",'',s.lower());say=[(n,w) for n,l in enumerate(L) for w in l[1].split()]
m=difflib.SequenceMatcher(None,[nz(w) for _,w in say],[nz(w.word) for w in W],autojunk=False);T=[None]*len(say)
for b in m.get_matching_blocks():
    for k in range(b.size):T[b.a+k]=(W[b.b+k].start,W[b.b+k].end)
hit=sum(q is not None for q in T);print('heard:',' '.join(w.word.strip() for w in W));print(f'understood {hit}/{len(say)} words')
ends=[(a,a+len(x)/R) for a,x in parts];gi={n:k for k,g in enumerate(G) for n in g}
for k,(n,w) in enumerate(say):
    if T[k] is None:
        lo=T[k-1][1] if k and T[k-1] else ends[gi[n]][0];nx=next((T[q][0] for q in range(k+1,len(say)) if T[q]),D);r=next((q for q in range(k,len(say)) if T[q]),len(say))-k+1;T[k]=(lo,lo+(nx-lo)/r)
P=[];k=0
for n,l in enumerate(L):
    ws=l[1].split();q=T[k:k+len(ws)];a0,b0=ends[gi[n]];st=max(a0,q[0][0]) if n!=G[gi[n]][0] else a0
    q=[list(z) for z in q];q[0][0]=st
    for j in range(1,len(q)):q[j][0]=max(q[j][0],q[j-1][0]+.11)
    P.append(dict(sc=l[0],a=round(float(st),3),b=round(float(max(q[-1][0]+.25,min(b0,q[-1][1]+.15))),3),w=[[w.strip('.,'),round(float(z[0]),3)] for w,z in zip(ws,q)]));k+=len(ws)
json.dump(dict(D=D,P=P),open('tl.json','w'));print('length',D,[(p['sc'],p['a']) for p in P])
