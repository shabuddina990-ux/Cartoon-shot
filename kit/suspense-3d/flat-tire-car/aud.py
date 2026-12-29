import json,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
TL=json.load(open('tl.json'));P=TL['P'];R=44100;D=TL['D'];N=int(D*R);rg=np.random.default_rng(5);A=[p['a'] for p in P];B=[p['b'] for p in P]
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=R,output='sos'),x)
lp=lambda x,f,o=2:sosfilt(butter(o,f,fs=R,output='sos'),x);hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=R,output='sos'),x)
T=lambda d:np.arange(int(d*R))/R
X=np.zeros((N+4*R,2))
def add(t,s,g=1,pan=0):
    i=max(0,int(t*R));s=s[:len(X)-i];X[i:i+len(s),0]+=g*s*np.cos((pan+1)*np.pi/4)*1.41;X[i:i+len(s),1]+=g*s*np.sin((pan+1)*np.pi/4)*1.41
def ir(d,dec,lo,hi,s): 
    r=np.random.default_rng(s);t=T(d);x=bp(r.normal(size=len(t)),lo,hi)*np.exp(-dec*t);return x/np.sqrt((x**2).sum())
def rev(x,d,dec,lo,hi):return np.stack([fftconvolve(x,ir(d,dec,lo,hi,s))[:len(x)] for s in(1,2)],1)
# ---- voices
Z=np.load('st.npz');fit=lambda x:np.pad(x,(0,max(0,N-len(x))))[:N].astype(float)
V=np.zeros((N,2));lvl=lambda x:x/(np.sqrt((x[np.abs(x)>.02]**2).mean())+1e-9)*.17
pan={'MIA':-.14,'MOM':.14,'MAN':0,'CALL':0}
for r in Z.files:
    x=lvl(fit(Z[r]))
    if r=='MAN':x=lvl(hp(lp(x,4200,2),170,2));w=rev(x,1.0,5,250,3500);x=np.stack([x,x],1)*1.0+.28*w
    elif r=='CALL':x=lvl(np.tanh(2*hp(lp(x,3400,4),350,3)/.3)*.3);x=np.stack([x,x],1)*.95
    else:
        q=pan[r];w=rev(x,.45,13,250,6000);x=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.13*w
    V+=x
# ---- car: engine, tires, wind
SO=[(A[7]-.2,B[7]+.3),(A[10]-.25,B[10]+.15),(A[16]-.5,A[17]-.2),(A[19]-.35,D+3)];t=T(D+4);n0=len(t);out=np.zeros(n0)
for u,v in SO:out[(t>=u)&(t<v)]=1
out=np.convolve(out,np.ones(1200)/1200,'same');STOP=A[16]-.5;mo=np.clip((STOP+.1-t)/1.8,0,1)**.6;idle=.35*(t>STOP)*np.clip((A[17]-.1-t)/.2,0,1)
f=38+34*mo+3*np.sin(2*np.pi*.13*t);ph=2*np.pi*np.cumsum(f)/R;eng=(np.sin(ph)+.6*np.sin(2*ph+.4)+.3*np.sin(3*ph)+.18*np.sin(4*ph))*.035*np.maximum(mo,idle)
for c in(0,1):
    n=rg.normal(size=n0);X[:,c]+=eng+lp(n,420)*.11*mo*(1-.4*out)+bp(rg.normal(size=n0),500,2600,1)*.035*mo*(.35+out)
    k=np.clip((t-STOP)/.6,0,1);X[:,c]+=k*(bp(rg.normal(size=n0),2800,5200,2)*(.5+.5*np.sin(2*np.pi*(17+c)*t))*.012+.006*np.sin(2*np.pi*120*t))
# the other car: a rougher engine that comes closer
g2=np.interp(t,[0,.9,2.8,4,A[7],A[8],A[10],A[14],A[15],A[16],A[17]],[0,.9,.9,.25,.3,.5,1,.8,.6,.7,0]);p2=2*np.pi*np.cumsum(47+6*np.sin(2*np.pi*.4*t)+22*np.clip((t-A[16])/1.5,0,1))/R
X+=(np.tanh(2*(np.sin(p2)+.7*np.sin(2*p2+1)+.5*np.sin(3.01*p2)))*.045*g2)[:,None]
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[4],55,.03);drone(A[6]-.1,A[13]-.2,49,.042);drone(A[13]-.3,A[15]-.3,46,.055);drone(A[19]-.3,D+.4,52,.05)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(A[8],B[9],.014);tense(A[13]-.2,B[14]+.4,.024);tense(A[19]-.2,B[19]+.4,.02)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(A[6],A[8],76,.28);beat(A[8],A[13],92,.32);beat(A[13],A[15]-.4,112,.36);beat(A[19],B[19]+.4,88,.32)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
def horn(q,d,g):tt=T(d);add(q,np.tanh(1.5*(np.sin(2*np.pi*392*tt)+np.sin(2*np.pi*494*tt)))*np.minimum(1,tt/.015)*np.minimum(1,(d-tt)/.04),g,-.3)
horn(.12,.22,.12);horn(.45,.4,.12);horn(A[8]-.2,.16,.05)
boom(A[6]-.1,.4);sting(A[8]-.25,.09);rise(A[13]-.3,.9,.08);boom(A[13]-.3,.5);sting(B[13]-.35,.12);boom(A[14]-.1,.4)
tt=T(.8);add(A[14]+.05,bp(rg.normal(size=len(tt)),300,2500,1)*np.sin(np.pi*tt/.8)**3,.4,.6)
tt=T(1.0);add(A[16]-1.2,(np.sin(2*np.pi*(1150-120*tt)*tt)*.25+bp(rg.normal(size=len(tt)),900,2600,1)*.5)*np.sin(np.pi*tt/1.0)**2,.1)
tt=T(1.3);add(B[16]-.7,bp(rg.normal(size=len(tt)),700,2400,1)*np.sin(np.pi*tt/1.3)**2,.16,.5)
for q in(A[5]-.12,A[5]+.02):
    tt=T(.5);add(q,np.sin(2*np.pi*(1320 if q<A[5]-.05 else 1760)*tt)*np.exp(-9*tt),.08)
sting(B[19]+.15,.14)
q=A[19]
while q<D-.1:tt=T(.09);add(q,np.sin(2*np.pi*2100*tt)*np.minimum(1,tt/.004)*np.minimum(1,(.09-tt)/.01),.055);q+=.625
def step(q,g,f=130):tt=T(.13);add(q,np.sin(2*np.pi*f*tt*(1-tt*2))*np.exp(-38*tt)+.3*bp(rg.normal(size=len(tt)),300,1800,1)*np.exp(-45*tt),g)
def click(q,g=.25):tt=T(.05);add(q,bp(rg.normal(size=len(tt)),1500,6000,1)*np.exp(-90*tt),g)
for q in(A[9]+.38,A[9]+.41):click(q,.7);step(q,.35,120)
def beep(q,f,d,g):tt=T(d);add(q,np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.005)*np.minimum(1,(d-tt)/.01),g)
for i,f in enumerate((941,697,697)):beep(B[9]-.05+i*.11,f,.07,.05);beep(B[9]-.05+i*.11,f*1.8,.07,.03)
def pad(a,b,ns,g):
    tt=T(b-a);s=0
    for m in ns:f=440*2**((m-69)/12);s=s+np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+.5)+.6*np.sin(2*np.pi*f*1.004*tt)
    swell(a,b,s*g)
pad(A[15]-.4,A[16]+.6,(53,60,65,69),.024);pad(A[17]-.3,A[17]+2.6,(50,57,62,66),.022);pad(A[17]+2.2,B[18]+.3,(55,59,62,67),.022)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.95;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.95)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
