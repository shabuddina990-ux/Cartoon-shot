import sys,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
src,cuts,out=sys.argv[1],[float(x) for x in sys.argv[2].split(',')],sys.argv[3];R=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
g=np.random.default_rng(3)
for c in cuts:
    t=np.arange(int(.16*R))/R;w=sosfilt(butter(2,[900,6000],'band',fs=R,output='sos'),g.normal(size=len(t)))*(t/.16)**2*.13
    i=max(0,int(c*R)-len(t));x[i:i+len(w)]+=w[:len(x)-i,None]
    t=np.arange(int(.35*R))/R;b=np.sin(2*np.pi*(52*t+3*(1-np.exp(-25*t))))*np.exp(-11*t)*.2;i=int(c*R);x[i:i+len(b)]+=b[:,None]
x=np.where(abs(x)>.8,np.sign(x)*(.8+.15*np.tanh((abs(x)-.8)/.15)),x);wavfile.write(out,R,(x*32767).astype(np.int16))
