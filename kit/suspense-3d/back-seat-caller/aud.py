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
pan={'NORA':-.05,'GUARD':.1,'VOICE':0}
for r in Z.files:
    x=fit(Z[r])
    if r=='VOICE':x=.8*np.tanh(1.7*lvl(hp(lp(x,3400,3),380,2))/.3)*.3
    x=lvl(x)
    q=pan[r];w=rev(x,.35,16,250,6000);V+=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.1*w
t=T(D+4);n0=len(t);W=lambda i,k:P[i]['w'][k][1];C1=W(0,3)-.06;MIR=A[3]-.14;OUT=W(4,3)-.06;ALM=B[9]+.02;FIN=A[14]-.16;WAV=W(14,2)-.1
gust=.6+.4*np.sin(2*np.pi*.13*t)*np.sin(2*np.pi*.31*t+1)
for c in(0,1):X[:,c]+=bp(rg.normal(size=n0),180,650,1)*.035*gust+(rg.random(n0)>.99985)*rg.normal(size=n0)*.12*0+lp(rg.normal(size=n0),200)*.03
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[3]-.2,49,.075);drone(A[3]-.2,OUT,43,.085);drone(OUT,A[5]-.1,62,.06);drone(A[5],A[7]-.2,55,.045);drone(A[7]-.2,ALM,46,.07);drone(ALM,A[10],65,.05);drone(A[12]-.3,D+.4,43,.09)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(0,B[0]+.2,.024);tense(A[2],B[3]+.1,.022);tense(A[7]-.2,B[7]+.3,.026);tense(A[12],D,.028)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(.1,A[3]-.2,104,.32);beat(A[3]-.2,OUT,120,.38);beat(OUT,A[5]-.2,158,.4);beat(A[7]-.2,A[9]-.1,112,.32);beat(A[12]-.3,D-.4,96,.36)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
def horn(q,d,g):tt=T(d);add(q,np.tanh(1.5*(np.sin(2*np.pi*392*tt)+np.sin(2*np.pi*494*tt)))*np.minimum(1,tt/.015)*np.minimum(1,(d-tt)/.04),g,-.3)
sting(.0,.17);sting(C1,.13)
def glitch(q,d,g):
    tt=T(d);s=np.repeat(rg.normal(size=int(d*90)+2),R//90)[:len(tt)];add(q,np.tanh(np.sin(2*np.pi*np.cumsum(500+420*s)/R)*2+rg.normal(size=len(tt))*.4)*(s>-.2),g,-.1)
boom(W(2,4)-.08,.5);sting(MIR,.11);boom(OUT,.5);sting(W(6,1)-.06,.08);rise(W(7,1)-.06,.4,.06);sting(W(7,1)-.06,.13);glitch(W(7,1)-.06,.12,.04);glitch(W(8,4)-.08,.12,.04);boom(W(8,9)-.06,.5)
rise(FIN,.45,.07);glitch(FIN,.14,.05);rise(WAV,.4,.06);sting(WAV,.19);boom(WAV+.5,.7);glitch(D-.2,.15,.07)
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
click(.03,.15);vib(A[2]-.12,.4,.05)
def keys(q,g=.06,n=5):
    for k in range(n):
        tt=T(.18)
        for f in(3900+370*k,5300+210*k,7100):add(q+k*.07,np.sin(2*np.pi*f*tt)*np.exp(-32*tt),g*(.6+.4*(k%2))/2)
keys(W(2,4)-.05);keys(W(4,5),.05,7);keys(A[8],.03);keys(W(9,3)-.05,.05);keys(W(10,7),.05)
slide(OUT-.2,.25,.15);click(OUT-.02,.5);boom(OUT+.02,.35)
for k in range(int((A[5]-.15-OUT)/.285)):step(OUT+.15+k*.285,.5)
for k in(0,.3):beep(B[4]+.12+k,1250,.07,.07)
slide(A[5]-.25,.3,.12)
for k in(0,.28,.55):click(W(7,1)+.35+k,.3)
click(ALM-.06,.5)
k=ALM
while k<A[10]+.2:horn(k,.2,.13);k+=.34
for k in range(6):step(ALM+.15+k*.16,.5)
def siren(a,b,g):
    tt=T(b-a);f=700+260*np.sin(2*np.pi*.45*tt);swell(a,b,lp(np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f)/R)),1400)*g*np.linspace(.3,1,len(tt)))
siren(A[10]+1.5,B[11]+.3,.01)
for k in(7,9,12):beep(W(10,k)-.05,1568,.09,.05)
pad(A[10]-.2,A[11],(53,60,65,69),.018);pad(A[11]-.1,B[11]+.3,(55,59,62,67),.022)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.65;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.65)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
