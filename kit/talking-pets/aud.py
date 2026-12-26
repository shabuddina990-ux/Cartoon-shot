import os,sys;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np,soundfile as sf
sys.argv=['x','no']
import mk
from scipy.signal import butter,sosfilt
R=48000;N=int(mk.END*R);T=mk.T;st={g[0]:g[2] for g in T};en={g[0]:g[3] for g in T}
rng=np.random.default_rng(3)
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=R,output='sos'),x);hp=lambda x,f:sosfilt(butter(2,f,'high',fs=R,output='sos'),x)
def tn(f,d,h=(1,.4,.2,.1),dec=6):
    t=np.arange(int(d*R))/R;return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-dec*t)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.01)
M=np.zeros(N+R*2)
def put(b,x,t,g=1):
    i=int(t*R)
    if i<0 or i>=len(b):return
    x=x[:len(b)-i];b[i:i+len(x)]+=x*g
bt=60/78; mid=lambda m:440*2**((m-69)/12)
ch=[(48,(60,64,67)),(53,(60,65,69)),(55,(59,62,67)),(48,(60,64,67))]
bar=0;t=0
while t<mk.END:
    r,c=ch[bar%4]
    for b in range(4):
        for o in (.5,.5+1/4*(b%2)): # offbeat organ skank
            put(M,sum(tn(mid(m+12),.11,(1,.5,.35,.15,.1),9) for m in c),t+(b+o)*bt,.10 if o==.5 else .05)
        put(M,hp(rng.standard_normal(int(.05*R)),7000)*np.exp(-np.arange(int(.05*R))/R*90),t+(b+.5)*bt,.07)
    q=np.arange(int(.25*R))/R
    put(M,np.sin(2*np.pi*(52*q+4*(1-np.exp(-q*30))))*np.exp(-q*12),t+2*bt,.6); put(M,np.sin(2*np.pi*(52*q+4*(1-np.exp(-q*30))))*np.exp(-q*12),t,.35)
    put(M,(np.sin(2*np.pi*820*q)+.5*np.sin(2*np.pi*1350*q))*np.exp(-q*60),t+2*bt,.18)
    for o,n,d in ((0,0,.6),(.75,0,.3),(1.5,7,.4),(2.5,4 if bar%2 else 7,.4),(3.25,0,.5)): put(M,tn(mid(r+n-12),d*bt*1.1,(1,.35,.08),2.5),t+o*bt,.34)
    t+=4*bt;bar+=1
M=lp(M[:N],9000)
tt=np.arange(N)/R; g=np.ones(N)
def mute(a,b,v=0):
    global g; g=np.minimum(g,np.interp(tt,[a-.04,a,b,b+.08],[1,v,v,1]))
K=[g[0] for g in T]
for i,k in enumerate(K):
    if 'silence' in mk.MO[k]: mute((en[K[i-1]]+.05) if i else 0,en[k]+.15)
    if 'night' in mk.MO[k]: mute(st[k]-.05,en[k]+.1)
M*=g; X=np.zeros(N+R)
def crick(t):
    for k in range(3):
        q=np.arange(int(.035*R))/R; put(X,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.035),t+k*.055,.05)
for i,k in enumerate(K):
    if 'silence' in mk.MO[k] and i: crick(en[K[i-1]]+.12); crick(en[k]+.02)
    if 'night' in mk.MO[k]: crick(st[k]+.5); crick(en[k]+.03)
def whoosh(t):
    n=int(.28*R);x=hp(lp(rng.standard_normal(n),3500),500)*np.sin(np.pi*np.arange(n)/n)**2;put(X,x,t-.16,.16)
for i,k in enumerate(K):
    if i and T[i][1]!=T[i-1][1]: whoosh(st[k])
def pop(t,f=500): q=np.arange(int(.09*R))/R;put(X,np.sin(2*np.pi*(f*q+2200*q*q))*np.exp(-q*40),t,.28)
for k in mk.TAGS:pop(st[k]+.1)
for i,m in enumerate((72,76,79,84)):put(X,tn(mid(m+12),.5,(1,.3,.2),7),st[mk.CTA[0]]+.28+i*.06,.10)
def boom(t): q=np.arange(int(.5*R))/R;put(X,np.sin(2*np.pi*(45*q+5*(1-np.exp(-q*25))))*np.exp(-q*7),t,.5)
for k in [k for k in K if mk.MO[k]&{'deadpan','stare','silence'}]:boom(st[k]+.02)
for i,m in enumerate((67,72,76,79,84)):put(X,tn(mid(m),.7,(1,.4,.2),4),en[K[-1]]+.12+i*.07,.13)
n=int(.012*R);V=mk.VOX[:N]; env=np.sqrt(np.convolve(V**2,np.ones(4800)/4800,'same')); duck=1/(1+7*env)
mix=V*1.0+(M*.42*duck)+X[:N]*.9
mix[-int(.35*R):]*=np.linspace(1,0,int(.35*R)); sf.write('mix.wav',(mix/max(1,abs(mix).max())*.95).astype(np.float32),R)
