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
pan={'MAYA':0,'BOX':.15,'COP':-.15}
for r in Z.files:
    x=fit(Z[r])
    if r=='BOX':  # phone until line 6, then muffled inside the cardboard
        n=int((A[7]-.2)*R);x1=x.copy();x1[n:]=0;x2=x.copy();x2[:n]=0
        x=lvl(.85*np.tanh(1.7*hp(lp(x1,3500,3),330,2)/.3)*.3+.15*x1)+lvl(.6*lp(x2,1800,1)+.4*x2)
    x=lvl(x)
    q=pan[r];w=rev(x,.3,18,250,5000);V+=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.05*w
t=T(D+4);n0=len(t);W=lambda i,k:P[i]['w'][k][1];FIN=W(12,5)
for c in(0,1):X[:,c]+=lp(rg.normal(size=n0),260)*.03+bp(rg.normal(size=n0),2500,7000,1)*.003+.0035*np.sin(2*np.pi*(4300+90*c)*t)*(np.sin(2*np.pi*22*t)>0)*(np.sin(2*np.pi*(.9+.2*c)*t)>.1)
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[4],52,.055);drone(A[4],A[7]-.3,47,.065);drone(A[12]-.4,D+.4,43,.085)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(0,B[0]+.3,.02);tense(A[4]-.2,A[6],.026);tense(A[7],A[8],.018);tense(A[12]-.3,D,.028)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(A[1],A[4]-.2,90,.28);beat(A[4],A[7]-.4,120,.36);beat(A[7]-.2,A[8]-.1,150,.38);beat(A[12]-.2,D-.4,98,.36)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
def horn(q,d,g):tt=T(d);add(q,np.tanh(1.5*(np.sin(2*np.pi*392*tt)+np.sin(2*np.pi*494*tt)))*np.minimum(1,tt/.015)*np.minimum(1,(d-tt)/.04),g,-.3)
sting(.02,.15);boom(A[3]-.12,.35);boom(A[4]-.12,.4);sting(W(4,4)-.05,.14);rise(A[7]-.05,.5,.07);sting(W(8,1)+.1,.09)
def glitch(q,d,g):
    tt=T(d);s=np.repeat(rg.normal(size=int(d*90)+2),R//90)[:len(tt)];add(q,np.tanh(np.sin(2*np.pi*np.cumsum(500+420*s)/R)*2+rg.normal(size=len(tt))*.4)*(s>-.2),g,-.1)
rise(FIN+.02,.6,.07);sting(FIN+.04,.16);boom(FIN+1.1,.6)
def click(q,g=.25):tt=T(.05);add(q,bp(rg.normal(size=len(tt)),1500,6000,1)*np.exp(-90*tt),g)
def beep(q,f,d,g):tt=T(d);add(q,np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.005)*np.minimum(1,(d-tt)/.01),g)
def pad(a,b,ns,g):
    tt=T(b-a);s=0
    for m in ns:f=440*2**((m-69)/12);s=s+np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+.5)+.6*np.sin(2*np.pi*f*1.004*tt)
    swell(a,b,s*g)
def thump(q,g=.3):
    tt=T(.2);add(q,lp(rg.normal(size=len(tt)),500)*np.exp(-22*tt)*1.2+np.sin(2*np.pi*85*tt)*np.exp(-20*tt),g)
for q in(.3,.6,W(0,7)+.15,W(0,7)+.45):thump(q)
def ring(q):
    tt=T(.42);add(q,(np.sin(2*np.pi*1320*tt)+np.sin(2*np.pi*1056*tt))*(np.sin(2*np.pi*20*tt)>-.2)*np.minimum(1,tt/.01)*np.minimum(1,(.42-tt)/.02),.05)
ring(A[1]-.3);beep(B[1]+.05,480,.12,.04);beep(W(2,3)-.05,320,.22,.07);beep(W(2,3)+.2,250,.3,.07)
for k in range(5):thump(A[5]+k*.26,.2)
hS=W(6,5)-.02;click(hS,.35);beep(hS+.03,1175,.1,.05);beep(hS+.12,1568,.14,.05)
tt=T(A[8]-hS-.1);sp=bp(rg.normal(size=len(tt)),2200,9000,1)*(.55+.45*np.sign(np.sin(2*np.pi*7.5*tt)))*np.minimum(1,tt/.4)*np.minimum(1,(tt[-1]-tt)/.4);add(hS+.1,sp,.05)
for k in range(7):thump(B[7]-.05+k*.15,.3)
tt=T(1.1);wf=700+650*np.sin(np.pi*np.minimum(1,tt/.55)*1.0)*(tt<.55)+650*np.sin(np.pi*np.clip((tt-.55)/.55,0,1));add(A[8]-.55,np.tanh(2*np.sin(2*np.pi*np.cumsum(wf)/R))*np.minimum(1,tt/.03)*np.minimum(1,(1.1-tt)/.1),.05)
for k in(2,5,8):beep(W(10,k)-.05,1568,.09,.05)
pad(A[10]-.2,A[11],(53,60,65,69),.018);pad(A[11]-.1,B[11]+.4,(55,59,62,67),.022)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.8;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.8)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
