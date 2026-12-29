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
pan={'MIA':.12,'MOM':-.12,'DAD':0,'DOOR':0,'CALL':0}
for r in Z.files:
    x=lvl(fit(Z[r]))
    if r=='DOOR':x=lvl(np.tanh(2.2*hp(lp(x,3800,3),260,2)/.3)*.3+.12*x);w=rev(x,1.1,5,300,3500);x=np.stack([x,x],1)*.98+.34*w
    elif r=='CALL':x=lvl(np.tanh(2*hp(lp(x,3400,4),350,3)/.3)*.3);x=np.stack([x,x],1)*.95
    else:
        q=pan[r];w=rev(x,.45,13,250,6000);x=np.stack([x*np.cos((q+1)*np.pi/4)*1.41,x*np.sin((q+1)*np.pi/4)*1.41],1)+.13*w
    V+=x
# ---- ambience: outside level per time
out=[(0,A[1]-.2),(B[12]+.25,A[15]-.3),(B[17]+.2,A[19]-.25),(B[19]+.45,A[21]-.25)];t=T(D+4);g=np.full(len(t),.3)
for a,b in out:g[(t>=a)&(t<b)]=1
k=np.ones(1500)/1500;g=np.convolve(g,k,'same')
for c in(0,1):
    n=rg.normal(size=len(t));rn=bp(n,900,9000,1)*.05+bp(rg.normal(size=len(t)),200,900,1)*.05;ins=lp(rn,700)*1.6;X[:,c]+=rn*np.clip((g-.3)/.7,0,1)*1.1+ins*.35
    w=bp(rg.normal(size=len(t)),250,520,1)*(.5+.5*np.sin(2*np.pi*.11*t+c))**2;X[:,c]+=w*.05
def swell(a,b,s):n=int(a*R);m=min(len(X)-n,int((b-a)*R));e=np.minimum(1,np.arange(m)/R/.8)*np.minimum(1,(m-np.arange(m))/R/.5);X[n:n+m]+=(s[:m]*e)[:,None]
def drone(a,b,f,g):
    tt=T(b-a);s=sum(np.sin(2*np.pi*f*q*tt+q)*h for q,h in((1,1),(1.006,.8),(1.5,.35),(2.01,.4),(3.02,.15)));swell(a,b,s*g*(.8+.2*np.sin(2*np.pi*.3*tt)))
drone(0,A[6]-.4,55,.035);drone(A[7]-.3,A[17]-.1,49,.045);drone(A[17],A[19],58,.05);drone(B[19]+.3,B[21]+.9,55,.05)
def tense(a,b,g):  # high strings, minor second
    tt=T(b-a);s=0
    for f in(622,659,933):s=s+np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*5.5*tt+f))*(.5+.5*np.sin(2*np.pi*11*tt))
    swell(a,b,s*g*np.linspace(.15,1,len(tt))**1.5)
tense(A[4],B[5]+.35,.022);tense(A[8],A[10],.014);tense(B[12],A[14]+1.4,.022);tense(A[20],B[21]+.8,.014)
def beat(a,b,bpm,g):
    q=a
    while q<b:
        for d,h in((0,1),(.17,.7)):tt=T(.25);add(q+d,np.sin(2*np.pi*(48*tt+14*(1-np.exp(-18*tt))/18*3))*np.exp(-16*tt)*np.minimum(1,tt/.004),g*h)
        q+=60/bpm
beat(A[3],B[5],72,.32);beat(A[7],A[12],84,.3);beat(B[12]+.3,A[15],100,.34);beat(B[19]+.5,B[21]+.7,92,.32)
def boom(q,g=.6):tt=T(1.8);add(q,np.sin(2*np.pi*(38*tt+20*(1-np.exp(-9*tt))/9*3))*np.exp(-3*tt)+.3*lp(rg.normal(size=len(tt)),300)*np.exp(-4*tt),g)
def sting(q,g=.12):
    tt=T(1.7)
    for i,f in enumerate((311,330,466,622,659,988)):add(q,(np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*f*tt))*np.exp(-2.6*tt)*np.minimum(1,tt/.008)*(1+.3*np.sin(2*np.pi*13*tt))),g*.45,(i-2.5)/4)
    boom(q,g*4.5)
def rise(q,d,g):tt=T(d);add(q-d,bp(rg.normal(size=len(tt)),600,5000,1)*(tt/d)**3+.3*np.sin(2*np.pi*np.cumsum(180*(5**(tt/d)))/R)*(tt/d)**3,g)
sting(B[5]+.3,.13);rise(B[5]+.3,1,.12);sting(A[7]-.3,.07);boom(A[10]-.15,.4);boom(A[11]-.1,.35);rise(A[14]+1.5,.9,.1);sting(A[14]+1.5,.13);boom(A[15]-.3,.45);boom(B[21]+.95,.45)
def bell(q,g=.13):
    for d,f in((0,659),(.42,523)):tt=T(1.6);add(q+d,(np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*f*2.01*tt)*np.exp(-3*tt)+.12*np.sin(2*np.pi*f*4.2*tt)*np.exp(-9*tt))*np.exp(-3.2*tt)*np.minimum(1,tt/.003),g)
bell(.12);bell(A[8]-.75,.09);bell(A[20]-.75,.13)
def thunder(q,g):tt=T(2.6);n=rg.normal(size=len(tt));add(q,lp(n,170)*np.exp(-1.5*tt)*(1+.6*np.sin(2*np.pi*3.1*tt))*np.minimum(1,tt/.02)*3+bp(n,300,2500,1)*np.exp(-9*tt)*.5,g,rg.uniform(-.5,.5))
for q,gg in((.35,.26),(5.5,.1),(14.9,.12),(18.1,.13),(36.9,.2),(49.4,.24),(56.2,.2)):thunder(q+.12,gg)
def step(q,g,f=130):tt=T(.13);add(q,np.sin(2*np.pi*f*tt*(1-tt*2))*np.exp(-38*tt)+.3*bp(rg.normal(size=len(tt)),300,1800,1)*np.exp(-45*tt),g)
for q in(7.45,7.95,8.5,9.05):step(q,.22)
for q in(15.0,15.32):step(q,.25,90)
for i in range(10):step(B[17]+.35+i*.24,.2*(1-i*.06),170);step(B[17]+.45+i*.25,.17*(1-i*.06),150)
def click(q,g=.25):tt=T(.05);add(q,bp(rg.normal(size=len(tt)),1500,6000,1)*np.exp(-90*tt),g)
for q in(B[17]-.1,B[17]-.02,B[17]+.1):click(q,.5)
def beep(q,f,d,g):tt=T(d);add(q,np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.005)*np.minimum(1,(d-tt)/.01),g)
for i,f in enumerate((941,697,697)):beep(B[15]-.05+i*.1,f,.07,.05);beep(B[15]-.05+i*.1,f*1.8,.07,.03)
beep(B[12]+.27,1400,.08,.05);beep(B[12]+.38,1800,.1,.05)
def pad(a,b,ns,g):
    tt=T(b-a);s=0
    for m in ns:f=440*2**((m-69)/12);s=s+np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt+.5)+.6*np.sin(2*np.pi*f*1.004*tt)
    swell(a,b,s*g)
pad(A[19]-.3,A[19]+2.1,(50,57,62,65),.022);pad(A[19]+1.7,B[19]+.6,(46,53,58,62),.022);pad(B[21]+1,D+.5,(50,57,62,69),.025)
tt=T(1);add(B[21]+.72,np.sin(2*np.pi*np.cumsum(700*(.15**(tt/.5).clip(0,2)))/R)*np.exp(-5*tt),.12)
X=X[:N];X+= .12*np.stack([fftconvolve(X[:,c],ir(1.2,4,200,5000,7+c))[:N] for c in(0,1)],1)
e=np.abs(V).max(1);e=np.convolve(e,np.ones(3500)/3500,'same');duck=1-.62*np.clip(e/.05,0,1)
Y=V*1.25+X*duck[:,None]*.95;m=e>.03;rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('voice over rest dB',round(rm(V[m]*1.25)-rm((X*duck[:,None]*.95)[m]),1))
Y*=.9/np.percentile(np.abs(Y),99.95);pk=np.abs(Y);Y=np.where(pk>.75,np.sign(Y)*(.75+.2*np.tanh((pk-.75)/.2)),Y);n=int(.3*R);Y[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write('a.wav',R,(Y*32767).astype(np.int16))
