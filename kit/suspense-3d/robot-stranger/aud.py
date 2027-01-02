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
pan={'KATE':-.08,'LEO':.1,'MAN':0,'COP':.2,'BOT':0}
for r in Z.files:
    x=fit(Z[r])
    if r=='COP':x=.85*np.tanh(1.3*lvl(hp(lp(x,3800,2),220,2))/.3)*.3
    if r in('MAN','BOT'):
        x=.85*np.tanh(1.5*lvl(hp(lp(x,4200,3),300,2))/.3)*.3;tt=np.arange(N)/R;d=int(.012*R);e=np.zeros(N);e[d:]=x[:-d];x=.8*x+.28*e+(.5 if r=='BOT' else .1)*x*np.sin(2*np.pi*(55 if r=='BOT' else 70)*tt)
    x=lvl(x)
    q=pan[r];w=rev(x,.35,16,250,6000);V+=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.1*w
t=T(D+4);n0=len(t);W=lambda i,k:P[i]['w'][k][1];C1=W(0,5)-.05;FIN=W(13,3)-.05;OFF=B[8]+.04;WAKE=B[12]+.02;LKT=W(5,5)+.2;BLT=W(6,4)+.2;PLUG=B[7]-.2
gust=.6+.4*np.sin(2*np.pi*.13*t)*np.sin(2*np.pi*.31*t+1)
for c in(0,1):X[:,c]+=bp(rg.normal(size=n0),180,650,1)*.035*gust+(rg.random(n0)>.99985)*rg.normal(size=n0)*.12*0+lp(rg.normal(size=n0),200)*.03
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[1],55,.055);drone(A[1],A[2]-.1,65,.03);drone(A[2]-.1,A[4],49,.065);drone(A[4],A[5]-.3,58,.05);drone(A[5]-.3,OFF,43,.085);drone(A[9]-.3,A[10],58,.045);drone(WAKE,D+.4,43,.09)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(0,A[1],.02);tense(A[2],B[3],.02);tense(W(4,1),A[5],.024);tense(LKT-.3,OFF,.027);tense(WAKE,D,.026)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(A[2],A[5]-.3,96,.28);beat(A[5]-.3,A[7]-.2,124,.38);beat(A[7]-.2,OFF,150,.42);beat(WAKE,D-.4,96,.36)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
def horn(q,d,g):tt=T(d);add(q,np.tanh(1.5*(np.sin(2*np.pi*392*tt)+np.sin(2*np.pi*494*tt)))*np.minimum(1,tt/.015)*np.minimum(1,(d-tt)/.04),g,-.3)
sting(.02,.15);sting(C1,.1)
def glitch(q,d,g):
    tt=T(d);s=np.repeat(rg.normal(size=int(d*90)+2),R//90)[:len(tt)];add(q,np.tanh(np.sin(2*np.pi*np.cumsum(500+420*s)/R)*2+rg.normal(size=len(tt))*.4)*(s>-.2),g,-.1)
glitch(C1-.02,.12,.04);glitch(A[2]-.14,.14,.05);sting(W(2,5)-.06,.07);boom(W(3,4)-.06,.45);rise(W(4,4)-.06,.4,.05);sting(W(4,4)-.06,.13);sting(A[5]-.3,.14);boom(LKT,.5);sting(A[6]-.28,.12);glitch(A[8]-.12,.14,.06);glitch(B[8]-.12,.16,.09);boom(OFF,.75);glitch(WAKE,.3,.05);sting(WAKE+.3,.13);rise(FIN,.5,.07);sting(FIN,.17);boom(B[13]+.5,.6);glitch(D-.2,.15,.07)
def click(q,g=.25):tt=T(.05);add(q,bp(rg.normal(size=len(tt)),1500,6000,1)*np.exp(-90*tt),g)
def beep(q,f,d,g):tt=T(d);add(q,np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.005)*np.minimum(1,(d-tt)/.01),g)
def pad(a,b,ns,g):
    tt=T(b-a);s=0
    for m in ns:f=440*2**((m-69)/12);s=s+np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+.5)+.6*np.sin(2*np.pi*f*1.004*tt)
    swell(a,b,s*g)
def ding(q,g=.09):
    tt=T(1.1)
    for f,h in((1046,1),(2093,.4),(3140,.18)):add(q,np.sin(2*np.pi*f*tt)*np.exp(-4.5*tt)*np.minimum(1,tt/.003)*h,g)
def slide(q,d,g):tt=T(d);add(q,(bp(rg.normal(size=len(tt)),200,1400,1)+.3*np.sin(2*np.pi*70*tt))*np.sin(np.pi*tt/d)**.7,g)
def step(q,g):tt=T(.14);add(q,lp(rg.normal(size=len(tt)),500)*np.exp(-30*tt)*3,g)
def ring(q,g,ns=(1318,1661,1976,1661)):  # own ringtone
    for k,f in enumerate(ns):tt=T(.16);add(q+k*.11,(np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/.004)*np.exp(-9*tt),g)
def vib(q,d,g):tt=T(d);add(q,lp(np.tanh(3*np.sin(2*np.pi*150*tt)),900)*np.minimum(1,tt/.02)*np.minimum(1,(d-tt)/.03),g)
def servo(q,d,f0,f1,g):tt=T(d);f=np.linspace(f0,f1,len(tt));p=2*np.pi*np.cumsum(f)/R;add(q,lp(np.tanh(2*np.sin(p))+.4*np.sin(2.02*p),2600)*np.sin(np.pi*tt/d)**.5,g)
servo(0,.5,240,420,.035);servo(W(3,4)-.06,.5,300,620,.04);servo(A[2]-.1,.35,380,260,.03);servo(FIN,1.0,180,420,.045);servo(WAKE+.1,.5,160,330,.04)
for k,f in enumerate((1046,1318,1568,2093)):beep(A[1]-.1+k*.09,f,.11,.045)
beep(LKT-.28,1400,.07,.06);slide(LKT-.25,.3,.2);click(LKT,.7);beep(LKT+.05,1900,.14,.06)
for q in(A[6]-.1,A[6]+.35,A[7]-.1,A[7]+.28,A[7]+.66):
    tt=T(.3);add(q,lp(rg.normal(size=len(tt)),420)*np.exp(-20*tt)*2.4,.3,.35);click(q+.03,.25)
slide(BLT-.1,.25,.3);click(BLT+.12,.9);step(BLT+.12,.5)
click(PLUG,.8);step(PLUG,.35);servo(OFF,.6,420,60,.06)
for k,f in enumerate((392,330,262)):beep(WAKE+.02+k*.1,f,.12,.05)
def siren(a,b,g):
    tt=T(b-a);f=700+260*np.sin(2*np.pi*.45*tt);swell(a,b,lp(np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f)/R)),1400)*g*np.linspace(.3,1,len(tt)))
siren(A[9]-.5,A[10]+.6,.014)
for q in(W(10,5)-.06,W(10,11)-.1,B[10]-.1):beep(q,1568,.09,.05)
pad(A[10]-.2,A[11],(53,60,65,69),.018);pad(A[11]-.1,B[11]+.3,(55,59,62,67),.022)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.72;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.72)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
