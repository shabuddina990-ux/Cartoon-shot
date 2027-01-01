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
pan={'LILY':-.05,'BEN':.12,'GLASS':0,'CALL':.1}
for r in Z.files:
    x=fit(Z[r])
    if r=='CALL':x=.8*np.tanh(1.7*lvl(hp(lp(x,3400,3),380,2))/.3)*.3
    if r=='GLASS':
        x=lvl(x);tt=np.arange(N)/R;d=int(.012*R);e=np.zeros(N);e[d:]=x[:-d];x=.75*x+.3*e+.25*lp(x,400)+.18*x*np.sin(2*np.pi*70*tt)
    x=lvl(x)
    q=pan[r];w=rev(x,.35,16,250,6000);V+=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.1*w
t=T(D+4);n0=len(t);W=lambda i,k:P[i]['w'][k][1];FIN=B[13]+.22;MI=W(12,1)-.05;GRIN=W(0,2)+.42
gust=.6+.4*np.sin(2*np.pi*.13*t)*np.sin(2*np.pi*.31*t+1)
for c in(0,1):X[:,c]+=bp(rg.normal(size=n0),180,650,1)*.035*gust+(rg.random(n0)>.99985)*rg.normal(size=n0)*.12*(t<A[9]-.25)+lp(rg.normal(size=n0),200)*.03
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[4],55,.055);drone(A[4],A[7]-.2,49,.06);drone(A[7]-.2,B[8]+.5,43,.085);drone(A[9],A[10],58,.045);drone(A[12]-.2,D+.4,43,.085)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(0,B[0]+.3,.02);tense(A[3]-.4,B[3]+.2,.02);tense(A[6],B[7]+.3,.026);tense(A[8]-.1,B[8]+.5,.024);tense(MI,D,.026)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(A[1],A[6]-.2,88,.28);beat(A[6]-.2,A[8]-.2,112,.36);beat(A[8]-.2,A[9]-.3,150,.42);beat(A[12]-.2,D-.4,96,.36)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
def horn(q,d,g):tt=T(d);add(q,np.tanh(1.5*(np.sin(2*np.pi*392*tt)+np.sin(2*np.pi*494*tt)))*np.minimum(1,tt/.015)*np.minimum(1,(d-tt)/.04),g,-.3)
sting(.02,.15);sting(GRIN,.09);boom(A[2]-.15,.35)
def glitch(q,d,g):
    tt=T(d);s=np.repeat(rg.normal(size=int(d*90)+2),R//90)[:len(tt)];add(q,np.tanh(np.sin(2*np.pi*np.cumsum(500+420*s)/R)*2+rg.normal(size=len(tt))*.4)*(s>-.2),g,-.1)
HI=W(2,2)-.05+.7;rise(HI,.35,.06);sting(HI,.11);sting(A[5]-.05,.08);rise(W(6,4)+.3,.5,.06);sting(W(6,4)+.35,.14)
glitch(A[7]-.28,.3,.07);glitch(B[7]+.05,.3,.09);boom(A[7]-.28,.6);boom(A[8]-.18,.6);rise(MI,.3,.05);sting(MI,.12);rise(FIN,.3,.07);sting(FIN,.17);boom(FIN+.9,.7)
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
for k in range(8):step(A[8]-.1+k*.21,.16);step(A[8]+.0+k*.21,.11)
slide(A[4]-.05,.25,.06);click(WD0:=W(4,4)-.1,.2);ding(A[5],.05)
click(A[9]-.28,.4);boom(A[9]-.28,.45);beep(A[9]-.22,880,.1,.04);click(W(9,5)-.1,.35)
def siren(a,b,g):
    tt=T(b-a);f=700+260*np.sin(2*np.pi*.45*tt);swell(a,b,lp(np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f)/R)),1400)*g*np.linspace(.3,1,len(tt)))
siren(W(9,5),A[10]+1,.01)
for k in(5,8,10):beep(W(10,k)-.05,1568,.09,.05)
pad(A[10]-.2,A[11],(53,60,65,69),.018);pad(A[11]-.1,B[11]+.3,(55,59,62,67),.022)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.8;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.8)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
