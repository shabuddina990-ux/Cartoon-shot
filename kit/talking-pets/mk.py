import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import json,importlib
EP=importlib.import_module(os.environ.get('EP','episode'))
import numpy as np,cv2,ctypes,soundfile as sf,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont
W,H,F=1080,1920,30; K=2.5; PY=260
lib=ctypes.CDLL('./r.so'); fp=ctypes.POINTER(ctypes.c_float)
def A(x):return np.ascontiguousarray(np.array(x,np.float32))
STK=Image.open('img/cantina_sticker.png').convert('RGBA'); STK=STK.crop(STK.getchannel('A').getbbox())
def load(n):
    a=cv2.imread(f'img/{n}.jpg')[:,:,::-1]; p=int(PY*K)
    if n=='dog':
        a=a.copy(); ih,iw=a.shape[:2]
        # clean blank board, shorter, with wooden planks under it
        x0,x1=182,1863; top=2448; bot=3085
        g=np.linspace(0,1,bot-top)[:,None,None]; h=np.linspace(0,1,x1-x0)[None,:,None]
        c=np.array([214,226,234.])-14*g-10*h; a[top:bot,x0:x1]=c
        a[top:top+14,x0:x1]=(a[top:top+14,x0:x1]*np.linspace(.6,1,14)[:,None,None]).astype(np.uint8)
        rail=a[2150+2*72:2150+2*143,730:1190]; rail=np.concatenate([rail,rail[:,::-1]],1); rh=rail.shape[0]
        row=np.tile(rail,(1,4,1))[:,:x1-x0]
        out=np.concatenate([a,np.zeros((p,iw,3),np.uint8)],0)
        out[bot:bot+rh,x0:x1]=row; out[bot:bot+6,x0:x1]=out[bot:bot+6,x0:x1]//2
        y=bot+rh; k=0; full=np.tile(rail,(1,4,1))
        while y<out.shape[0]:
            q=min(170,out.shape[0]-y); pl=cv2.resize(np.roll(full,137*k,1)[:,:iw],(iw,170)); pl=(pl*(.52-.03*k)).astype(np.uint8); pl[:8]//=3
            out[y:y+q]=pl[:q]; y+=q;k+=1
        a=out; t=cv2.copyMakeBorder(a,p,0,0,0,cv2.BORDER_REPLICATE)
    else: t=cv2.copyMakeBorder(a,p,p,0,0,cv2.BORDER_REPLICATE)
    m=cv2.GaussianBlur(cv2.resize(t[:p],None,fx=.25,fy=.25),(0,0),6); t[:p-30]=cv2.resize(m,(t.shape[1],p))[:p-30]
    return np.ascontiguousarray(t)
C={
'dog':dict(im=load('dog'),h=[355,450,150,190,355,620],e=[278,427,18,13,436,426,19,13],l=[(305,582),(310,564),(320,548),(336,534),(352,527),(368,534),(388,552),(400,568),(409,594)],O=44,jd=100,col=[205,96,104],ey=427,cx=356),
'cat':dict(im=load('cat'),h=[385,350,270,290,385,600],e=[293,356,36,29,476,353,36,29],l=[(322,521),(350,516),(370,504),(387,494),(405,504),(425,514),(443,521)],O=42,jd=90,col=[226,120,128],ey=355,cx=386),
'ham':dict(im=load('ham'),h=[370,440,270,300,370,720],e=[264,369,26,28,469,366,25,28],l=[(318,567),(345,564),(375,563),(405,563),(434,567)],O=40,jd=95,col=[222,112,122],ey=368,cx=375)}
# timeline comes from episode.py and the caption times that vo.py measured
CT=json.load(open('v/times.json'))
Z={('dog',0):1.95,('dog',1):2.45,('cat',0):1.5,('cat',1):1.95,('ham',0):1.55,('ham',1):2.1,('sign',0):1.41,('sign',1):1.41}
SEG=[];MO={};WHO={}
for i,l in enumerate(EP.LINES):
    k=f'l{i:02d}'; c=l.get('show',l['who']); MO[k]=set(l.get('mood','').split()); WHO[k]=l['who']
    SEG.append((k,c,l.get('gap',.28),Z[(c,1 if l.get('close') else 0)],list(zip(CT[k],l['cap']))))
CTA=[g[0] for g in SEG if g[1]=='sign']; assert CTA,'the last lines need show=sign (he holds the Cantina board)'
t=0;T=[]
for n,c,g,s,cap in SEG:
    t+=g; a,_=sf.read(f'v/{n}.wav',dtype='float32'); T.append((n,c,t,t+len(a)/48000,s,cap,a)); t+=len(a)/48000
END=t+1.1; assert END<59,END; NF=int(END*F)
VOX=np.zeros(int(END*48000)+48000,np.float32)
OP={k:np.zeros(NF+5) for k in C}; BR=np.zeros(NF+5)
for n,c,s,e,_,_,a in T:
    i=int(s*48000);VOX[i:i+len(a)]+=a
    who=WHO[n]; hop=1600
    r=np.array([np.sqrt((a[max(0,j*hop-500):j*hop+1300]**2).mean()) for j in range(len(a)//hop+1)])
    r=np.clip(r/np.percentile(r,92),0,1.1)**.8; r[r<.14]=0
    f0=round(s*F)
    for j,v in enumerate(r):
        if f0+j<NF: OP[who][f0+j]=max(OP[who][f0+j],v)
for k in OP: OP[k]=np.convolve(OP[k],[.2,.6,.2],'same')
def font(z): return ImageFont.truetype(FONT,z)
import glob
FONT='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
for q in ('*oppins-ExtraBold.ttf','*oppins-Black.ttf','LilitaOne*.ttf','LuckiestGuy*.ttf'):
    g=glob.glob('/usr/share/fonts/truetype/google-fonts/**/'+q,recursive=True)
    if g: FONT=g[0]
def text(lines,size,cols,stroke=10,maxw=960):
    while True:
        f=font(size); ws=[f.getlength(l) for l in lines]
        if max(ws)+2*stroke<=maxw: break
        size-=2
    lh=int(size*1.16); im=Image.new('RGBA',(int(max(ws))+2*stroke+8,lh*len(lines)+2*stroke+20),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(lines): d.text(((im.width-ws[i])/2,stroke+i*lh),l,font=f,fill=cols[i],stroke_width=stroke,stroke_fill=(0,0,0,255))
    return im.crop(im.getbbox())
def tag(a,b):
    f=font(46);g=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',32); w=int(max(f.getlength(a),g.getlength(b)))+60
    im=Image.new('RGBA',(w,136),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,135),26,fill=(0,0,0,215));d.rounded_rectangle((0,0,12,135),6,fill=(0,230,205,255))
    d.text((32,14),a,font=f,fill='white');d.text((32,78),b,font=g,fill=(92,245,225));return im
def paste(fr,im,cx,cy,s=1,al=1):
    if s!=1: im=im.resize((max(2,round(im.width*s)),max(2,round(im.height*s))),Image.LANCZOS if s<.6 else Image.BILINEAR)
    a=np.asarray(im);x=round(cx-im.width/2);y=round(cy-im.height/2)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+im.width,W),min(y+im.height,H)
    if x1<=x0 or y1<=y0:return
    a=a[y0-y:y1-y,x0-x:x1-x]; m=a[:,:,3:].astype(np.float32)/255*al; R=fr[y0:y1,x0:x1]; R[:]=(R*(1-m)+a[:,:,:3]*m+.5).astype(np.uint8)
HOOK=text(EP.HOOK,84,['white',(255,221,0)],11,1000)
TAGS={}
for w,(p,q) in EP.TAGS.items():
    k=[g[0] for g in SEG if g[1]==w]
    if k: TAGS[k[0]]=tag(p,q)
YEL=(255,221,0)
CAP={n:[(x,text([s],88 if any(w.isupper() and len(w)>2 for w in s.split()) else 78,[YEL if any(w.isupper() and len(w)>2 for w in s.split()) else 'white'],11)) for x,s in cap] for n,_,_,_,_,cap,_ in T}
S1=STK.resize((420,round(420*STK.height/STK.width)),Image.LANCZOS)
S2=STK.resize((860,round(860*STK.height/STK.width)),Image.LANCZOS)
ease=lambda x:1-(1-min(max(x,0),1))**3
def back(x): x=min(max(x,0),1);return 1+2.2*(x-1)**3+1.2*(x-1)**2
def frame(f):
    t=f/F; k=0
    for i,g in enumerate(T):
        if t>=g[2]-(.12 if i else 9): k=i
    n,cs,s,e,sc,_,_=T[k]; c=C['dog' if cs=='sign' else cs]; who='dog' if cs=='sign' else cs
    lt=t-s; op=OP[who][f]
    zoom=sc*(1+.012*max(lt,0)) if cs!='sign' else sc*(1+.004*max(lt,0))
    if cs=='sign': zoom=1.41+.05*ease((t-[g for g in T if g[0]==CTA[0]][0][2])/6)
    punch=1+.05*(1-ease((lt+.12)/.25)); z=zoom*punch
    m=MO[n]
    vx=c['cx']-540/z
    if cs=='sign': vx=(1022/2.5)-540/z; vy=1107-1290/z
    else: vy=c['ey']-(790 if z<1.9 or who=='dog' and z<2.3 else 700)/z
    vx=min(max(vx,0),768-1080/z)
    # hand-held drift
    vx+=0 if cs=='sign' else 1.2*math.sin(t*1.7); vy+=1.2*math.sin(t*1.3+1)
    talk=OP[who][max(0,f-2):f+3].mean()
    sd={'dog':0,'cat':2,'ham':4}[who]; am={'dog':1,'cat':.8,'ham':1.5}[who]
    dx=am*(2.6*math.sin(t*2.1+sd)+1.4*math.sin(t*4.7+sd)); dy=am*(1.5*math.sin(t*2.9+sd)-5*talk*abs(math.sin(t*7+sd)))
    an=am*(.018*math.sin(t*1.6+sd)+.02*talk*math.sin(t*5.3+sd))
    if 'stare' in m: an=.05*ease(lt/.5); dy=0
    if 'deadpan' in m: an=.05*ease(lt/.4); dy*=.4
    bt=(t*1.0+sd*.7)%2.9; bl=max(0,1-abs(bt-.12)/.11)
    if 'stare' in m: bl=.45+.5*max(0,1-abs(lt-.85)/.3)        # slow judging stare
    if 'deadpan' in m: bl=0
    if 'squint' in m: bl=max(bl,.22)
    brow=(-4 if who!='ham' else -3)*talk*(-.9 if 'squint' in m or 'angry' in m else 1)
    out=np.empty((H,W,3),np.uint8); im=c['im']; l=c['l']
    p=lambda a:A(a).ctypes.data_as(fp)
    ar=[A(c['h']+[dx,dy,an]),A(c['e']),A([q[0] for q in l]),A([q[1] for q in l]),A(c['col'])]; q=[a.ctypes.data_as(fp) for a in ar]
    fl=ctypes.c_float
    lib.render(im.ctypes.data_as(ctypes.c_char_p),im.shape[1],im.shape[0],fl(K),fl(PY),out.ctypes.data_as(ctypes.c_char_p),W,H,fl(vx),fl(vy),fl(z),q[0],q[1],fl(bl),fl(brow),q[2],q[3],len(l),fl(op*c['O']),fl(.5+.5*math.sin(t*9)),fl(c['jd']),q[4])
    if 'night' in m: out=GR[out,np.arange(3)[None,None]] ; out=(out*VIG).astype(np.uint8)
    # sticker: always on screen, then lands on the board he holds
    bx=(1022/2.5-vx)*z; by=(1107-vy)*z
    if cs=='sign':
        u=ease((lt+.12)/.45) if n==CTA[0] else 1
        w=(420+(1390/2.5*z-420)*u)
        paste(out,S2,540+(bx-540)*u,300+(by-300)*u,w/860)
    else: paste(out,S1,540,300)
    if t<3.2: paste(out,HOOK,540,490,back(t/.3+.55),1-ease((t-2.95)/.25))
    if n in TAGS and lt>-.05:
        u=ease(lt/.3)*(1-ease((lt-2.3)/.25)); g=TAGS[n]; paste(out,g,40+g.width/2-(1-u)*(g.width+60),1245)
    if lt>=-.02 and t<e+.35 or k==len(T)-1:
        cur=None
        for x,g in CAP[n]:
            if lt>=x-.03: cur=(x,g)
        if cur: paste(out,cur[1],540,880 if cs=='sign' else 1415,.82+.18*back((lt-cur[0]+.03)/.14))
    return out
x=np.arange(256)/255.; GR=np.stack([(x**1.25*.50*255),(x**1.2*.58*255),(x**1.05*.86*255)],1).clip(0,255).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W]; VIG=np.clip(1.3-.85*np.hypot((xx-540)/900,(yy-950)/1100),.35,1.15)[:,:,None].astype(np.float32)
if __name__=='__main__':
    print('hook to',[(g[0],round(g[2],2),round(g[3],2)) for g in T],END,FONT)
    if sys.argv[1]=='still':
        L=[Image.fromarray(frame(min(int(float(q)*F),NF-1))).resize((432,768)) for q in sys.argv[2:]]
        im=Image.new('RGB',(432*min(5,len(L)),768*((len(L)+4)//5)))
        for i,l in enumerate(L): im.paste(l,(i%5*432,i//5*768))
        im.save('still.jpg',quality=90)
    else:
        a,b=int(sys.argv[2]),min(int(sys.argv[3]),NF); o=sys.argv[4]
        pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1',o],stdin=subprocess.PIPE)
        for f in range(a,b): pr.stdin.write(frame(f).tobytes())
        pr.stdin.close(); sys.exit(pr.wait())
