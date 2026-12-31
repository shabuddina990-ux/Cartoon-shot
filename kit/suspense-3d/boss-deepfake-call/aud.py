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
pan={'NINA':0,'FAKE':-.12,'BOSS':.35,'NINA2':-.12}
for r in Z.files:
    x=fit(Z[r])
    if r=='FAKE':
        # the screen voice: small speaker, and digital stutter while the face breaks
        g0=int((A[7]+.45)*R);n=int(.06*R)
        for q in range(g0,int(B[7]*R)-2*n,5*n):x[q+n:q+2*n]=x[q:q+n]
    x=lvl(x)
    if r in('FAKE','NINA2'):x=lvl(.75*np.tanh(1.6*hp(lp(x,4600,3),230,2)/.3)*.3+.25*x)
    q=pan[r];w=rev(x,.4,14,250,6000);V+=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.09*w
t=T(D+4);n0=len(t);W=lambda i,k:P[i]['w'][k][1];REV=B[8]+.12;END=A[9]-.42
for c in(0,1):X[:,c]+=lp(rg.normal(size=n0),260)*.045+bp(rg.normal(size=n0),2500,7000,1)*.004+.004*np.sin(2*np.pi*120*t)
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[4],55,.05);drone(A[4],A[8],49,.055);drone(REV,END,41,.09);drone(A[11]-.3,D+.4,46,.065)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(0,B[0]+.3,.018);tense(A[3],B[3]+.2,.02);tense(A[6],B[7],.022);tense(A[11],D,.026)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(A[1],A[4]-.2,88,.28);beat(A[4],A[8]-.2,108,.34);beat(A[11]-.2,D-.4,96,.36)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
def horn(q,d,g):tt=T(d);add(q,np.tanh(1.5*(np.sin(2*np.pi*392*tt)+np.sin(2*np.pi*494*tt)))*np.minimum(1,tt/.015)*np.minimum(1,(d-tt)/.04),g,-.3)
sting(.02,.14);boom(W(0,6)-.08,.45);boom(A[1]-.14,.3);boom(A[2]-.14,.3);boom(A[3]-.16,.45);boom(A[4]-.15,.35)
def glitch(q,d,g):
    tt=T(d);s=np.repeat(rg.normal(size=int(d*90)+2),R//90)[:len(tt)];add(q,np.tanh(np.sin(2*np.pi*np.cumsum(500+420*s)/R)*2+rg.normal(size=len(tt))*.4)*(s>-.2),g,-.1)
rise(A[7]+.1,.8,.08);glitch(A[7]+.1,B[7]-A[7]-.05,.05);sting(A[7]+.12,.12)
rise(REV+.03,.5,.08);glitch(REV,.3,.08);sting(REV+.03,.17);glitch(A[11]-.32,.35,.07);sting(A[11]-.28,.12)
cut=B[12]+.1;sting(cut+.02,.14);glitch(cut+.1,.12,.05);glitch(cut+.7,.12,.05)
def click(q,g=.25):tt=T(.05);add(q,bp(rg.normal(size=len(tt)),1500,6000,1)*np.exp(-90*tt),g)
def beep(q,f,d,g):tt=T(d);add(q,np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.005)*np.minimum(1,(d-tt)/.01),g)
def pad(a,b,ns,g):
    tt=T(b-a);s=0
    for m in ns:f=440*2**((m-69)/12);s=s+np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+.5)+.6*np.sin(2*np.pi*f*1.004*tt)
    swell(a,b,s*g)
for q in(A[3]+.6,A[3]+.8,A[3]+1.0):beep(q,988,.08,.05)
beep(A[6]+.9,1320,.08,.05);beep(A[6]+1.0,1760,.12,.05)
for q,f in((END,660),(END+.13,494)):beep(q,f,.12,.08)
for k in(6,8):beep(W(9,k)-.05,1568,.09,.05)
for q in(W(5,3),W(5,6),A[6]+.2,A[6]+.6,.35,.75):tt=T(.22);add(q,bp(rg.normal(size=len(tt)),900,4000,1)*np.sin(np.pi*tt/.22)**2,.05)
for d in(0,.2):beep(A[11]-.6+d,587+d*700,.16,.06)
pad(A[9]-.2,A[10],(53,60,65,69),.018);pad(A[10]-.1,B[10]+.4,(55,59,62,67),.022)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.88;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.88)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
