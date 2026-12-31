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
pan={'ZOE':0,'LEFT':-.3,'RIGHT':.3}
for r in Z.files:
    x=lvl(fit(Z[r]));q=pan[r];w=rev(x,.35,16,250,6000)
    V+=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.07*w
t=T(D+4);n0=len(t);W=lambda i,k:P[i]['w'][k][1];GO=W(8,5)-.1
# winter street: wind and two idling engines
for c in(0,1):X[:,c]+=lp(rg.normal(size=n0),420)*.045*(1+.5*np.sin(2*np.pi*.17*t+c))+lp(np.sign(np.sin(2*np.pi*31*t))*.5+rg.normal(size=n0)*.3,140)*.02
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[4]-.1,55,.05);drone(A[4],A[8]-.2,49,.055);drone(A[11]-.2,D+.4,46,.065)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(0,B[0]+.3,.018);tense(A[5],A[8]-.2,.02);tense(A[11],D,.026)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(A[3],A[5]-.2,88,.28);beat(A[5],A[8]-.3,108,.34);beat(A[11]-.2,D-.4,96,.36)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
def horn(q,d,g):tt=T(d);add(q,np.tanh(1.5*(np.sin(2*np.pi*392*tt)+np.sin(2*np.pi*494*tt)))*np.minimum(1,tt/.015)*np.minimum(1,(d-tt)/.04),g,-.3)
sting(.02,.14);boom(W(0,3)-.06,.4);boom(A[1]-.13,.3);boom(A[2]-.11,.35);boom(W(3,4)-.1,.35)
rise(A[6]-.1,.7,.05);boom(A[6]-.2,.5);rise(A[8]-.3,.5,.07);sting(A[8]-.28,.13);sting(A[11]+.7,.08)
cut=W(12,3)-.1;rise(cut+.25,.6,.08);sting(cut+.27,.16)
def step(q,g,f=130):tt=T(.13);add(q,np.sin(2*np.pi*f*tt*(1-tt*2))*np.exp(-38*tt)+.3*bp(rg.normal(size=len(tt)),300,1800,1)*np.exp(-45*tt),g)
def click(q,g=.25):tt=T(.05);add(q,bp(rg.normal(size=len(tt)),1500,6000,1)*np.exp(-90*tt),g)
def beep(q,f,d,g):tt=T(d);add(q,np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.005)*np.minimum(1,(d-tt)/.01),g)
def pad(a,b,ns,g):
    tt=T(b-a);s=0
    for m in ns:f=440*2**((m-69)/12);s=s+np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+.5)+.6*np.sin(2*np.pi*f*1.004*tt)
    swell(a,b,s*g)
# tablet: wrong PIN buzzer, phone tick, checks
def buz(q,g):
    for d in(0,.17):tt=T(.13);add(q+d,np.tanh(2*np.sin(2*np.pi*196*tt))*np.minimum(1,tt/.005)*np.minimum(1,(.13-tt)/.02),g,.25)
buz(A[7]+.35,.1);beep(W(4,4),1320,.07,.06);beep(W(4,4)+.1,1760,.1,.06)
for q in(W(9,6)-.05,W(9,9)-.05,A[9]+.1):beep(q,1568,.09,.05)
beep(A[11]+.5,880,.12,.06);beep(A[11]+.66,660,.18,.06)
for q in(W(5,k) for k in(4,5,6,7)):click(q-.03,.14)
# honks at the start, car reverses away, crunch of snow
horn(.05,.13,.05);horn(.25,.16,.05)
d=A[9]-GO+.2;tt=T(d);f=70+130*(tt/d)**.6;add(GO,lp(np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/R))+.4*rg.normal(size=len(tt)),900)*np.minimum(1,tt/.1)*(1-tt/d)**.8,.17,-.35)
for q in(.7,.95,A[12]-.25,A[12]-.02):tt=T(.16);add(q,bp(rg.normal(size=len(tt)),1200,5000,1)*np.sin(np.pi*tt/.16)**2,.07)
click(cut+.25,.6)
pad(A[8],A[10]-.1,(53,60,65,69),.018);pad(A[10]-.1,B[10]+.5,(55,59,62,67),.022)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.88;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.88)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
