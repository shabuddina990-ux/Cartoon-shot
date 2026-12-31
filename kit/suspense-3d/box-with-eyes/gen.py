# builds s.html from the two older sets (header, person() from hotel-tv, mkCar from flat-tire-car) plus this story's set and shots
import re,sys,os
K=sys.argv[1] if len(sys.argv)>1 else '..'
h=open(K+'/hotel-tv/s.html').read();f=open(K+'/flat-tire-car/s.html').read()
head=h[:h.index('/* ---- live picture for both TVs')]
if 'const pool=' not in head: head+=f[f.index('const pool='):f.index('function mkCar')]
car=f[f.index('function mkCar'):f.index("const car=mkCar")]
per=h[h.index('const seg='):h.index("const ava=person")]
per=per.replace("const arms=[-1,1]","""if(o.beanie){const bm=M(o.beanie,{roughness:1});const q=mesh(new T.SphereGeometry(r*1.13,36,20,0,6.283,0,1.45),bm,hd,0,.035,-.008);q.rotation.x=-.2;q.scale.set(1,1.12,1);const bd=mesh(new T.TorusGeometry(r*1.05,.036,12,40),bm,hd,0,.075,-.012);bd.rotation.x=1.371;sph(.06,M('#f4f4f4',{roughness:1}),hd,0,.31,-.05);for(const s of [-1,1])sph(.05,hr,hd,s*.19,.0,.02,.5,1.1,.9)}
 if(o.scarf){const sm=M(o.scarf,{roughness:1});const q=mesh(new T.TorusGeometry(.115,.052,12,30),sm,body,0,1.13*h,.01);q.rotation.x=1.45;const e=cap(.045,.2,sm,body,.07,.98*h,.17);e.rotation.z=.1;e.scale.set(1,1,.5)}
 if(o.muffs){const mm=M(o.muffs,{roughness:1});const q=mesh(new T.TorusGeometry(r*1.13,.016,10,40,Math.PI),M('#ffffff'),hd,0,.02,-.02);for(const s of [-1,1])sph(.075,mm,hd,s*.235,-.01,-.01,.62,1,1)}
 if(o.stub){const bd=mesh(new T.SphereGeometry(r*.8,30,16,0,Math.PI,1.72,1.0),hr,hd,0,-.068,.02,0);bd.scale.set(1.1,.98,1.0)}
 const arms=[-1,1]""")
per=per.replace("const lid=mesh(new T.SphereGeometry(.053,24,12,0,6.283,0,1.571),sk,e,0,.002,0,0);lid.scale.set(.96,1.14,.72);","const lg=new T.Group();e.add(lg);lg.scale.set(.95,1.15,.66);const lid=mesh(new T.SphereGeometry(.053,24,12,0,6.283,0,1.571),sk,lg,0,0,0,0);")
per=per.replace("hd,0,.035,-.008);q.rotation.x=-.2","hd,0,.06,-.012);q.rotation.x=-.34").replace("hd,0,.075,-.012);bd.rotation.x=1.371","hd,0,.122,-.02);bd.rotation.x=1.3")
head=head.replace('<html>','<html><meta charset=utf-8>',1)
lights="""const oc=document.getElementById('o'),x2=oc.getContext('2d');
"""+h[h.index("const E=t=>"):h.index("let UI={}")]
body=open('story.js').read()
pillbig=h[h.index("const CH=[]"):h.index("function over(t)")]
cap=h[h.index("let q=null;for(const h of CH)"):h.index("window.shot=")]
a,b=body.split('//@@SET'); 
sett,shots=b.split('//@@SHOTS');shots,over=shots.split('//@@OVER');over,shot=over.split('//@@SHOT')
end="await Promise.all(['bold 50px Poppins','900 80px Montserrat','bold 40px Montserrat'].map(f=>document.fonts.load(f)));window.ready=1;\n</script></body></html>"
open('s.html','w').write(head+car+per+a+lights+sett+shots+pillbig+over+cap+shot+end)
