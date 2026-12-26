from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, textwrap
W,H=1080,1350
B='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
BN='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
R='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
GOLD=(232,178,60); WHITE=(255,255,255)
def f(p,s): return ImageFont.truetype(p,s)
def bg(seed,c1,c2):
    random.seed(seed)
    im=Image.new('RGB',(W,H))
    px=im.load()
    d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H
        d.line([(0,y),(W,y)],fill=tuple(int(c1[i]*(1-t)+c2[i]*t) for i in range(3)))
    # soft light blobs
    ov=Image.new('RGB',(W,H),(0,0,0)); od=ImageDraw.Draw(ov)
    for _ in range(4):
        x=random.randint(0,W); y=random.randint(0,int(H*0.6)); r=random.randint(250,450)
        col=random.choice([(90,60,20),(20,50,90),(70,20,40)])
        od.ellipse([x-r,y-r,x+r,y+r],fill=col)
    ov=ov.filter(ImageFilter.GaussianBlur(160))
    from PIL import ImageChops
    im=ImageChops.add(im,ov)
    # grain
    g=Image.effect_noise((W,H),18).convert('RGB')
    im=Image.blend(im,ImageChops.multiply(im,g),0.0)
    return im
def wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
TOTAL=4
def chrome(d,n,total,page):
    d.text((W-60,56),page.upper(),font=f(BN,34),fill=WHITE,anchor='ra')
    # dots
    x0=W//2-(total*26)//2
    for i in range(total):
        d.ellipse([x0+i*26,H-44,x0+i*26+12,H-32],fill=GOLD if i==n else (110,110,120))
def slide(n,kicker,head_white,head_gold,body,page,out,big=None,swipe=True,seed=1):
    im=bg(seed,(10,12,22),(4,5,10)); d=ImageDraw.Draw(im)
    chrome(d,n,TOTAL,page)
    if big:
        d.text((60,200),big[0],font=f(B,230),fill=(255,255,255))
        d.text((66,440),big[1],font=f(BN,52),fill=GOLD)
    # text block anchored from bottom
    y=H-120
    bodyf=f(R,32)
    blines=[]
    if body:
        for i,para in enumerate(body):
            if i: blines.append('')
            blines+=wrap(d,para,bodyf,W-120)
    y-=sum(46 if l else 24 for l in blines)+(30 if blines else 0)
    hf=f(B,76 if n else 70)
    hl=[]
    for t,c in ((head_white,WHITE),(head_gold,GOLD)):
        if t:
            for l in wrap(d,t.upper() if n==0 else t,hf,W-120): hl.append((l,c))
    y-=len(hl)*(84)+60
    d.rectangle([60,y-6,130,y],fill=GOLD)
    d.text((60,y-56),kicker.upper(),font=f(BN,32),fill=GOLD)
    y+=36
    for l,c in hl:
        d.text((60,y),l,font=hf,fill=c); y+=84
    y+=26
    for l in blines:
        if l: d.text((60,y),l,font=bodyf,fill=(225,225,230))
        y+=46 if l else 24
    if swipe and n<3:
        d.text((W-60,H-110),f"{n+1}/4  SWIPE ›",font=f(BN,30),fill=(170,170,180),anchor='ra')
    im.convert('RGB').save(out,quality=93)

import json,sys,os
spec=json.load(open(sys.argv[1])); outdir=sys.argv[2]; os.makedirs(outdir,exist_ok=True)
page=spec["page"]; sl=spec["slides"]
for i,s in enumerate(sl):
    slide(i,s["kicker"],s["white"],s.get("gold",""),s.get("body"),page,os.path.join(outdir,f"s{i+1}.jpg"),
          big=tuple(s["big"]) if s.get("big") else None,swipe=(i<len(sl)-1),seed=3+i*2)
print("ok",len(sl))
