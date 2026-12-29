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
S0=A
def click(t0,t1,r=14,g=.16):
    t=t0
    while t<t1:add(X,t,noise(.02,1500,5000,6)+.4*sweep(900,600,.02,4),g*rg.uniform(.7,1.1));t+=1/r
def boing(t0,g=.3):_t=T(.45);t=_t;add(X,t0,np.sin(2*np.pi*(240*t+18*np.sin(2*np.pi*13*t)/13))*np.exp(-7*t),g)
squeak=lambda t0,g=.3:(add(X,t0,sweep(700,1300,.09,2),g),add(X,t0+.1,sweep(1300,800,.12,3),g))
def roll(t0,t1,g=.12):motor(t0,t1,58,g,.1);click(t0,t1,9,.1)
for q in(2,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,21,22,23,25,26,27):add(X,A[q]-.16,whoosh(.3),.24)
splosh=lambda t0,g=.3:(add(X,t0,noise(.35,200,1400,4),g),add(X,t0+.03,sweep(260,120,.25,3),g))
def churn(t0,t1,r=5,g=.2):
    t=t0
    while t<t1-.1:add(X,t,noise(.16,220,1100,3)+.35*sweep(300,170,.16,3),g*rg.uniform(.7,1.1));t+=1/r
churn(.05,A[2]-.1,5,.17)
for k,f in enumerate((1047,1319,1568,2093)):add(X,A[1]+.05+k*.06,bellt(f,1.),.15);add(X,A[18]+.75+k*.06,bellt(f,1.2),.17);add(X,A[20]+k*.06,bellt(f,1.3),.2);add(X,A[21]+.25+k*.05,bellt(f*.75,.9),.1)
for k in range(5):squeak(A[2]+.15+k*.3,.13)
add(X,A[3]+.42,sweep(900,260,A[4]-A[3]-.45,.8),.22);add(X,A[4]-.03,sweep(150,45,.35,4),.95);add(X,A[4]-.03,noise(.3,300,5000,5),.45);boing(A[4]+.22,.22)
for k in range(5):add(X,A[5]+.05+k*.24,noise(.02,2500,7000,6),.35)
click(A[6],A[6]+.75,26,.14);add(X,A[6]+.8,bellt(1568,.7),.18)
for k in range(5):add(X,A[7]+[0,.24,.48,.72,.96][k],sweep(300+90*k,200+60*k,.14,3),.3)
add(X,A[8]+.62,sweep(190,80,.2,4),.6);squeak(A[8]+.75,.16);creak(A[9]+.2,3)
add(X,A[10],sweep(300,1200,1.3,.4),.12);add(X,A[11]+.25,sweep(500,900,.12,3),.3)
for k in range(10):add(X,A[12]-.03+k*.075,sweep(500+70*k,900+90*k,.06,3),.26)
splosh(TL['P'][12]['w'][4][1],.4)
churn(A[13],A[14]-.1,4,.22);churn(A[14],A[16]-.1,9,.24);churn(A[16],A[18]-.1,4,.17)
for k in range(19):add(X,A[18]+.03+k*.052,bellt(1200+60*k,.15),.07)
for k,w in enumerate(TL['P'][19]['w']):add(X,w[1],bellt(784,.5),.3);add(X,w[1],sweep(130,55,.2,4),.5)
add(X,A[20],noise(1.1,2500,9000,3),.22);add(X,A[20],sweep(140,45,.4,4),.8)
for k in range(4):add(X,A[20]+.12+k*.22,noise(.09,500,3000,5),.3)
add(X,A[22]+.02,sweep(110,40,.4,3),.8);add(X,A[22]+.45,sweep(420,760,.18,1)+.6*sweep(640,1150,.18,1),.15)
motor(A[23],A[25]-.1,62,.13);add(X,A[23]+.25,bellt(988,.7),.18);add(X,A[24]+.1,sweep(150,60,.2,4),.5)
add(X,A[25]+.3,sweep(500,260,.5,2),.2)
for k in range(5):add(X,A[26]+.05+k*.17,noise(.07,300,1500,4)+.3*sweep(420,240,.07,3),.26)
click(A[27],TL['D']-.2,24,.2)
for k in range(2):add(X,A[27]+k*.8,sweep(1000,300,.75,.6),.17)
# music: sneaky pizzicato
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

ML=[(76,1),(76,1),(79,1),(84,1),(81,1),(79,1),(76,2),(77,1),(77,1),(81,1),(84,1),(83,1),(81,1),(79,2),(76,1),(79,1),(84,1),(88,1),(86,2),(84,2),(81,1),(83,1),(84,1),(79,1),(84,4)]
# Auld Lang Syne, traditional, 1700s (public domain)
AL=[(72,3),(72,1),(72,2),(76,2),(74,3),(72,1),(74,2),(76,2),(72,3),(72,1),(76,2),(79,2),(81,6),(81,2),(79,3),(76,1),(76,2),(72,2),(74,3),(72,1),(74,2),(76,2),(72,3),(69,1),(69,2),(67,2),(72,8)]
BS=(48,52,55,52,43,47,50,47,48,52,55,52,53,57,60,57)
tune(0,A[2]-.1,176,AL,0,.2,BS)
groove(A[2],A[4]-.1,112,[45,0,52,0,45,0,51,50],[0,69,0,72,0,71,69,0],.8,0);groove(A[5],A[7]-.1,112,[40,0,47,0,43,0,47,0],[0],.8,0)
tune(A[7],A[10]-.05,124,ML,-12,.18,(45,52,48,52));groove(A[10],A[12]-.05,112,[45,0,52,0,51,0,50,0],[0],.8,0)
tune(A[12],A[14]-.1,124,ML,-12,.18,(48,55,53,55));groove(A[14],A[16]-.1,140,[48,48,55,48,50,50,57,50,52,52,59,52,53,55,57,59],[0],.8)
tune(A[16],A[19]-.1,124,ML,-12,.18,(48,55,53,55))
tune(A[20],A[25]-.1,176,AL,0,.22,BS)
groove(A[25],A[26]-.05,90,[45,0,44,0,43,0,42,0],[0],.8,0);groove(A[26],TL['D']-.4,168,[40,40,52,40,41,41,53,41],[0],.9)
v=np.load('vo.npy');V[:len(v)]+=v[:len(V)];b,a=butter(1,5,fs=R);env=np.clip(lfilter(b,a,np.abs(V))*9,0,1)
b,a=butter(2,[1000,4500],'bandstop',fs=R);Mc=lfilter(b,a,M)
y=(.27*(M*(1-env)+Mc*env)*(1-.6*env)+1.35*V+.38*X*(1-.45*env))[:N]
pk=np.abs(y);y=np.where(pk>.8,np.sign(y)*(.8+.18*np.tanh((pk-.8)/.18)),y);y[-2200:]*=np.linspace(1,0,2200)
wavfile.write('a.wav',R,(np.stack([y,y],1)*32767).astype(np.int16))
rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);g=np.repeat(env[:N]>.3,1);print('voice over rest dB',round(rm(1.35*V[:N][g])-rm((y-1.35*V[:N])[g]),1))
