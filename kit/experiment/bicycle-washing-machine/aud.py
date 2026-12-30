import json,numpy as np
TL=json.load(open('tl.json'))
from scipy.signal import lfilter,butter
from scipy.io import wavfile
R=44100;D=TL['D'];N=int(D*R);M=np.zeros(N+R*3);V=M.copy();X=M.copy();rg=np.random.default_rng(4)
def add(B,t,s,g=1): i=int(t*R);s=s[:max(0,len(B)-i)];B[i:i+len(s)]+=g*s
T=lambda d:np.arange(int(d*R))/R
def res(x,f,b): r=np.exp(-np.pi*b/R);return lfilter([1-r],[1,-2*r*np.cos(2*np.pi*f/R),r*r],x)
VW=[(730,1090,2440),(530,1840,2480),(390,1990,2550),(570,840,2410),(440,1020,2240),(660,1720,2410)]
def voice(*q,**k):return
def _old(t0,t1,f0,shift=1,loud=1,rate=7.5,wob=0,rise=0):
    n=max(1,int((t1-t0)*rate));L=(t1-t0)/n
    for k in range(n):
        d=L*rg.uniform(.75,.98);t=T(d);u=t/d
        f=f0*(1+.16*rg.normal())*(1+.12*np.sin(np.pi*u))*(1+rise*k/n)*(1+wob*np.sin(2*np.pi*7*t))
        ph=np.cumsum(f)/R;src=2*(ph%1)-1;src=np.diff(src,prepend=0)*.5+src*.5+.05*rg.normal(size=len(t))
        a=VW[rg.integers(6)];y=sum(g*res(src,q*shift,b) for q,b,g in zip(a,(90,110,160),(1,.8,.45)))
        y*=np.minimum(1,t/.018)*np.minimum(1,(d-t)/.035).clip(0);y/=np.abs(y).max()+1e-9
        add(V,t0+k*L,np.tanh(y*1.6*loud),.42)
def sweep(a,b,d,e=6): t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/R)*np.exp(-e*t/d)*np.minimum(1,t/.004)
def noise(d,lo,hi,e): t=T(d);b,a=butter(2,[lo,hi],'band',fs=R);return lfilter(b,a,rg.normal(size=len(t)))*np.exp(-e*t/d)
def whoosh(d=.35): t=T(d);b,a=butter(2,[500,3500],'band',fs=R);return lfilter(b,a,rg.normal(size=len(t)))*np.sin(np.pi*t/d)**2

def bellt(f,d=1): t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-6*t)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-14*t))*np.exp(-4*t)
A=[p['a'] for p in TL['P']]

E=[p['b'] for p in TL['P']]
def motor(t0,t1,f=95,g=.2,up=.25):
    d=t1-t0;t=T(d);fr=f*(1-.5*np.exp(-t/up));ph=np.cumsum(fr)/R
    b,a=butter(2,[400,3200],'band',fs=R);x=.35*np.sin(2*np.pi*ph)+.25*np.sin(4*np.pi*ph)+.6*lfilter(b,a,rg.normal(size=len(t)))
    x*=np.minimum(1,t/.12)*np.minimum(1,(d-t)/.12);add(X,t0,x,g)
def creak(t0,n=4):
    for k in range(n):add(X,t0+k*.13,sweep(300+rg.integers(80),180,.1,3),.2)
def clack(t0,t1,r=9):
    t=t0
    while t<t1:add(X,t,noise(.045,700,2600,7)+.5*sweep(420,260,.045,5),.22*rg.uniform(.7,1.1));t+=1/r
def squeak(t0,n=3):
    for k in range(n):add(X,t0+k*.28,sweep(1500,2300,.13,2)+.5*sweep(2900,3600,.13,2),.13)
def cling(t0,g=.2):f=rg.uniform(1700,3400);t=T(.35);add(X,t0,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.51*t))*np.exp(-13*t),g)
W=lambda i,k:TL['P'][i]['w'][k][1]
for z in(2,4,6,8,10,12,13,15,18,20,22,24):add(X,A[z]-.16,whoosh(.3),.24)
def splash(t0,g=.6):add(X,t0,noise(.45,500,5000,5),g);add(X,t0+.04,sweep(300,900,.12,3),.25*g)
def plop(t0,g=.3):add(X,t0,sweep(320,980,.09,3),g)
def slosh(t0,t1,r=1.6,g=.22):
    t=t0
    while t<t1-.2:d=.42;q=T(d);b,a=butter(2,[250,1800],'band',fs=R);add(X,t,lfilter(b,a,rg.normal(size=len(q)))*np.sin(np.pi*q/d)**2,g*1.6);plop(t+.3,g*.6);t+=1/r
def bub(t0,t1,r=9,g=.1):
    t=t0
    while t<t1:f=rg.uniform(500,1300);add(X,t,sweep(f,f*1.7,.05,3),g);t+=rg.uniform(.5,1.5)/r
def tick(t0,t1,r0,r1):
    t=t0
    while t<t1:k=(t-t0)/(t1-t0);add(X,t,noise(.02,2500,8000,6),.2);t+=1/(r0+(r1-r0)*k)
def thump(t0,t1,r=4.8,g=.6):
    t=t0
    while t<t1:add(X,t,sweep(130,50,.16,4),g);add(X,t,noise(.07,300,2200,6),g*.5);t+=1/r
bub(.05,A[2]-.1,12);motor(.05,A[2]-.1,75,.1);tick(.05,A[2]-.1,14,14)
for k in range(5):plop(A[2]+.6+k*.16,.35);splash(A[2]+.64+k*.16,.16)
add(X,A[3]+.05,sweep(220,110,.4,2)+.5*sweep(233,116,.4,2),.35)
for k in range(3):plop(A[3]+.4+k*.33,.2)
bub(A[4]+.2,A[5]-.1,16,.16)
for k in range(6):add(X,A[5]+.5+k*.16,whoosh(.15),.35)
for k in range(5):add(X,A[5]+.8+k*.1,sweep(500,1100,.1,2),.2)
add(X,A[6]+.35,whoosh(.6),.4);add(X,A[6]+1.05,sweep(160,60,.2,4),.7)
for k in range(3):add(X,A[7]+.4+k*.3,noise(.05,700,2600,7)+.5*sweep(420,260,.05,5),.6)
slosh(A[8],W(9,4)-.1,1.7);bub(A[8],A[10]-.1,8);splash(W(9,4),1)
plop(A[10]+.6,.3)
tick(A[11],A[12]-.1,7,7);add(X,W(11,4),whoosh(.3),.4);add(X,W(11,6)-.05,sweep(160,60,.2,4),.7);cling(W(11,6),.3)
slosh(A[12],W(12,2),1.9);bub(A[12],W(12,2),12)
for k,f in enumerate((1047,1319,1568,2093)):add(X,W(12,2)+k*.07,bellt(f,1.1),.17)
for k in range(8):plop(A[13]+.1+k*.17,.2)
tick(A[14],A[15]-.1,6,22);motor(A[14],A[15]-.1,90,.12,1)
add(X,A[15]+.35,whoosh(.5),.4);cling(A[15]+.95,.25);add(X,W(15,6),sweep(420,900,.14,2),.35);cling(W(15,6)+.05,.25)
tick(A[16]+.1,E[17]-.1,9,9)
for k in range(5):add(X,A[16]+.1+(E[17]-A[16]-.2)*(k+1)/4.8*.98,bellt(880*2**(k*2/12),.4),.12)
motor(A[18],A[20]-.1,130,.13,.5);splash(A[19]+.1,.35)
t0=A[19]
while t0<A[20]-.15:plop(t0,.1);add(X,t0,noise(.06,2000,7000,6),.18);t0+=.07
motor(A[20],A[21]-.05,85,.12);motor(A[21],A[22]-.1,120,.16,.6);add(X,A[21],sweep(150,700,1.1,1),.1)
thump(A[22]+.1,A[23]-.1,4.8,.6);creak(A[23]+.3,3);thump(A[23],A[24]-.1,.8,.6)
thump(A[24],D-.4,2.86,.8);motor(A[24],D-.1,95,.09);tick(A[24],D-.2,16,16);bub(A[24],D-.2,8)
for k in range(5):add(X,A[25]+.1+k*.18,sweep(350,900,.16,2),.22)
# music
def pl(f,d=.4): t=T(d);return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-9*t)+.2*np.sin(6*np.pi*f*t)*np.exp(-14*t))*np.exp(-8*t)*np.minimum(1,t/.003)
hz=lambda m:440*2**((m-69)/12)
def groove(t0,t1,bpm,bass,mel,g=1,dr=1):
    b=60/bpm/2;i=0;t=t0
    while t<t1-.02:
        m=bass[i%len(bass)];m and add(M,t,pl(hz(m),.45),.5*g)
        m=mel[i%len(mel)];m and add(M,t,pl(hz(m),.3),.22*g)
        if dr:
            if i%4==0:add(M,t,sweep(120,45,.16,5),.5*g)
            if i%4==2:add(M,t,noise(.09,1500,6000,6),.18*g)
            add(M,t,noise(.03,6000,12000,5),.12*g)
        i+=1;t+=b
def sleigh(t0,t1,bpm,g=.1):
    b=60/bpm/2;t=t0;i=0
    while t<t1-.02:add(M,t,noise(.09,5500,11000,5),g*(1.5 if i%2==0 else 1));t+=b;i+=1
def tune(t0,t1,bpm,notes,oc=0,g=.24,bass=(48,55,52,55),dr=1): # notes:(midi,8ths)
    b=60/bpm/2;t=t0;k=0
    while t<t1-.05:
        m,l=notes[k%len(notes)];m and add(M,t,(pl(hz(m+oc),.5)+.35*bellt(hz(m+oc+12),.5)[:int(.5*R)]),g);t+=l*b;k+=1
    t=t0;i=0
    while t<t1-.05:
        add(M,t,pl(hz(bass[i%len(bass)]),.45),.45)
        if dr:add(M,t,sweep(115,45,.15,5),.35 if i%2==0 else 0);add(M,t,noise(.08,1500,6000,6),.13 if i%2 else 0)
        t+=2*b;i+=1

ML=[(67,1),(72,1),(74,1),(76,2),(74,1),(72,1),(69,1),(72,2),(69,1),(67,1),(64,2),(67,2),(69,1),(72,1),(76,1),(79,2),(76,1),(74,1),(72,1),(74,2),(76,1),(74,1),(72,4)]
BS=(48,52,55,57,53,57,55,55)
tune(0,A[2]-.1,144,ML,0,.2,BS)
groove(A[2],A[4]-.1,108,[45,0,52,0,50,0,52,51],[0,69,0,72,0,71,67,0],.8,0);groove(A[4],A[6]-.1,116,[48,0,55,0,53,0,55,0],[0,0,76,0,0,79,0,0],.8,0)
groove(A[6],A[8]-.05,122,[48,50,52,53,55,57,59,60],[0,0,72,0],.8);tune(A[8],A[10]-.1,120,ML,-12,.18,BS)
groove(A[10],A[11]-.05,100,[45,0,52,0,51,0,50,0],[0],.7,0);groove(A[11],A[12]-.1,126,[48,48,55,48,53,53,57,53],[0,0,72,0,0,74,0,76],.8)
tune(A[12],A[13]-.05,144,ML,0,.2,BS);groove(A[13],A[14]-.05,90,[45,0,44,0,43,0,42,0],[0],.8,0)
groove(A[14],A[18]-.1,134,[48,48,55,48,50,50,57,50,52,52,59,52,53,55,57,59],[0,0,72,0,0,74,0,76],.8)
tune(A[18],A[22]-.1,148,ML,0,.19,BS)
groove(A[22],A[24]-.05,92,[45,0,44,0,43,0,42,0],[0],.8,0);groove(A[24],D-.4,172,[40,40,52,40,41,41,53,41],[0],.9)
v=np.load('vo.npy');V[:len(v)]+=v[:len(V)];b,a=butter(1,5,fs=R);env=np.clip(lfilter(b,a,np.abs(V))*9,0,1)
b,a=butter(2,[1000,4500],'bandstop',fs=R);Mc=lfilter(b,a,M)
y=(.27*(M*(1-env)+Mc*env)*(1-.6*env)+1.35*V+.38*X*(1-.45*env))[:N]
pk=np.abs(y);y=np.where(pk>.8,np.sign(y)*(.8+.18*np.tanh((pk-.8)/.18)),y);y[-2200:]*=np.linspace(1,0,2200)
wavfile.write('a.wav',R,(np.stack([y,y],1)*32767).astype(np.int16))
rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);g=np.repeat(env[:N]>.3,1);print('voice over rest dB',round(rm(1.35*V[:N][g])-rm((y-1.35*V[:N])[g]),1))
