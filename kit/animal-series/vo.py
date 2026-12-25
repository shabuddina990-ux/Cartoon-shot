import os;os.makedirs('vo',exist_ok=True)
import subprocess,json,numpy as np
from scipy.io import wavfile
R=44100
# scene, text on screen, gap after
L=[(0,"This penguin has been carrying one rock",.03),(0,"for hours.",.28),
(1,"You think he's hungry,",.1),(1,"so you offer him a fish.",.22),(1,"Wrong.",.35),
(2,"He's not hungry.",.18),(2,"He's shopping.",.32),
(3,"Too big.",.2),(4,"Too pointy.",.2),(5,"Too ugly.",.35),
(6,"Then he finds it.",.2),(6,"The perfect one.",.35),
(7,"He walks straight to her,",.1),(7,"drops it at her feet,",.1),(7,"and bows.",.35),
(8,"That's not a rock.",.2),(8,"That's a proposal.",.35),
(9,"If she takes it, they build a nest together,",.1),(9,"one stone at a time.",.32),
(10,"She looks at the rock.",.18),(10,"She looks at him.",.4),(11,"She said yes!",.5),
(12,"But right behind them,",.15),(12,"somebody is stealing their rocks.",.35),
(13,"Part two is next.",.9)]
def synth(tx,i):
    # Narrator. When a natural neural voice works, write its speech for tx to vo/{i}r.wav (44.1 kHz mono) here instead.
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'flite=textfile=vo/{i}.txt:voice=rms','-ar',str(R),'-ac','1',f'vo/{i}r.wav'],check=True)
t=.12;parts=[];P=[]
for i,(sc,tx,g) in enumerate(L):
    open(f'vo/{i}.txt','w').write(tx)
    synth(tx,i)
    x=wavfile.read(f'vo/{i}r.wav')[1]/32768.;k=np.where(np.abs(x)>.012)[0]
    pit=1.1+(.05 if tx[-1]=='!' else 0)-(.03 if tx in("Wrong.","Too ugly.") else 0)
    af=(f'atrim={max(0,k[0]/R-.02)}:{k[-1]/R+.05},asetpts=PTS-STARTPTS,afftdn=nr=8:nf=-48,rubberband=pitch={pit}:tempo=1.0:formant=preserved:pitchq=quality:transients=smooth,'
     'highpass=f=80,equalizer=f=280:t=q:w=1:g=-5,equalizer=f=1100:t=q:w=.8:g=4.5,equalizer=f=3000:t=q:w=1.2:g=2,aexciter=amount=1:drive=3:freq=5000:ceil=15000,highshelf=f=7500:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=110:makeup=2')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'vo/{i}r.wav','-af',af,'-ar',str(R),f'vo/{i}.wav'],check=True)
    x=wavfile.read(f'vo/{i}.wav')[1];x=(x if x.ndim==1 else x[:,0])/32768.
    x*=.17/np.sqrt((x[np.abs(x)>.02]**2).mean());pk=np.abs(x);x=np.where(pk>.7,np.sign(x)*(.7+.25*np.tanh((pk-.7)/.25)),x)
    n=int(.01*R);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    d=len(x)/R;w=tx.split();ln=np.array([len(q.strip('.,!'))+1.6 for q in w],float);c=np.concatenate([[0],np.cumsum(ln)/ln.sum()])*(d-.05)
    P.append(dict(sc=sc,a=round(t,3),b=round(t+d,3),w=[[q.strip('.,'),round(t+c[j],3)] for j,q in enumerate(w)]));parts.append((t,x));t+=d+g
D=round(t+.05,2);out=np.zeros(int(D*R)+R)
for a,x in parts:s=int(a*R);out[s:s+len(x)]+=x
np.save('vo.npy',out[:int(D*R)]);json.dump(dict(D=D,P=P),open('tl.json','w'));print(D);print([(p['sc'],p['a']) for p in P])
