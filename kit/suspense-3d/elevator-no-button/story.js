const tess=person({skin:'#f0bd9b',hair:'#a8431c',cloth:'#18a596',pocket:'#0f8074',pants:'#2c3350',eye:'#3f9a5a',style:'mia',hood:1,h:1,w:1.03,sd:1,lip:'#c4545a',cheek:'#e8705c'});
const ruth=person({skin:'#7a4a30',hair:'#33241f',cloth:'#2b4fa8',pants:'#1c2338',eye:'#3a2415',style:'mom',h:1.02,w:1.12,sd:2.2,lip:'#a0484c',cheek:'#a8483a',shoe:'#15171d'});
{const b=ruth.children[0];const s=mesh(new T.CylinderGeometry(.034,.034,.014,6),M('#ffd24a',{metalness:.6,roughness:.3}),b,.09,.97,.155,0);s.rotation.x=1.4;const n=box(.1,.03,.012,M('#fff'),b,-.085,.98,.158,0);n.rotation.x=-.18;box(.4,.05,.34,M('#14161e'),b,0,.62,0);sph(.03,M('#e8c04a',{metalness:.7}),b,0,.62,.17,1,1,.4)}
const man=person({skin:'#c9cbb4',hair:'#1a1c18',cloth:'#7a1f2b',pants:'#14161c',eye:'#b8d23a',style:'x',h:1.12,w:1.2,sd:.4,lip:'#7c4a50',cheek:'#8a8a78',brow:'#1a1c18',scarf:'#5c1520',shoe:'#0c0d11'});
{const H=man.children.find(q=>q.type=='Group'&&q.position.y>1),hd=H.children[0],m=M('#7a1f2b',{roughness:.9,side:T.DoubleSide});const g=mesh(new T.SphereGeometry(.262,48,28,PI0(),6.283-1.9,0,2.5),m,hd,0,.02,-.02);g.scale.set(1,1.16,1);const e=mesh(new T.TorusGeometry(.215,.028,12,44),m,hd,0,.02,.135);e.scale.set(1,1.2,1);}
{const hd=man.children.find(q=>q.type=='Group'&&q.position.y>1).children[0],r=.215,zf=(X,y,d)=>{const y0=y/1.13,lo=cl(-y0/r),q=1+.09*S(lo*2.6)-.1*lo*lo*lo,x=X/q;return Math.sqrt(Math.max(0,r*r-x*x-y0*y0))*(.96+.07*S(lo*3))+d};
 const cres=(w,u0,h,d,m)=>{const p=[],uv=[],ix=[],n=30;for(let i=0;i<=n;i++)for(let j=0;j<=6;j++){const u=i/n*2-1,x=w*u,top=-.108+.045*u*u*1.0+u0,y=top-h*(1-u*u)*j/6-(j-3)*.0-(1-Math.abs(u))*0;p.push(x,y,zf(x,y,d));uv.push(i/n,1-j/6);if(i<n&&j<6){const a=i*7+j;ix.push(a,a+1,a+7,a+1,a+8,a+7)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return mesh(g,m,G,0,0,0,0)};
 const G=new T.Group();hd.add(G);const o=o=>({side:T.DoubleSide,...o});cres(.112,.012,.075,.0035,new T.MeshBasicMaterial(o({color:'#3a0d14'})));cres(.1,.005,.056,.0065,new T.MeshBasicMaterial(o({map:tx(512,128,(c,w,h)=>{c.fillStyle='#f3efda';c.fillRect(0,0,w,h);c.strokeStyle='#6b5a48';c.lineWidth=5;for(let i=1;i<11;i++){c.beginPath();c.moveTo(i*w/11,0);c.lineTo(i*w/11,h);c.stroke()}c.beginPath();c.moveTo(0,h*.52);c.lineTo(w,h*.52);c.stroke()})})));
 const mo=hd.children.find(q=>q.type=='Group'&&Math.abs(q.position.y+.112)<.001),ps=man.pose;man.pose=p=>{ps(p);const g=p.grin===undefined?1:p.grin,on=g&&(p.m||0)<.16;G.visible=!!on;mo.visible=!on}}
function PI0(){return Math.PI/2+.95}
const amb=new T.HemisphereLight('#dfe6f5','#6e6468',1.0);sc.add(amb);
const key=new T.SpotLight('#fff',10,30,.75,.6,1.5);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0006;key.shadow.normalBias=.02;key.shadow.radius=5;sc.add(key,key.target);const rim=new T.SpotLight('#6fa8ff',9,16,.9,.8,1.5);sc.add(rim,rim.target);
//@@SET
/* ---- elevator: doors in the plane z=0, cabin z 0..2.3, garage or lobby behind the doors (z<0) ---- */
sc.background=new T.Color('#1a2130');
const wood=tx(512,512,(c,w,h)=>{c.fillStyle='#a8683a';c.fillRect(0,0,w,h);for(let i=0;i<260;i++){c.fillStyle=i%2?'rgba(255,210,150,.07)':'rgba(60,25,5,.09)';c.fillRect(rnd(i)*w,0,1+rnd(i+5)*5,h)}c.strokeStyle='#6e3f1e';c.lineWidth=7;c.strokeRect(4,4,w-8,h-8)},3,2),st=M('#b9c3d2',{metalness:.45,roughness:.35}),st2=M('#8e9aac',{metalness:.45,roughness:.4});
const CB=new T.Group(),BW=new T.Group(),SW=new T.Group();sc.add(CB);CB.add(BW,SW);
{const wm=M('#fff',{map:wood,roughness:.55});for(const s of [-1,1]){box(.05,2.5,2.3,wm,SW,s*1.02,1.25,1.15);const r=cyl(.022,.022,2,st,SW,s*.93,.95,1.15);r.rotation.x=1.571;box(.02,.12,2.3,st,SW,s*.99,.06,1.15,0)}
 box(2.05,2.5,.05,wm,BW,0,1.25,2.32);const r=cyl(.022,.022,1.8,st,BW,0,.95,2.22);r.rotation.z=1.571;box(1.5,1.05,.02,M('#9fb4cc',{metalness:.5,roughness:.2}),BW,0,1.72,2.285,0);
 const f=mesh(new T.PlaneGeometry(2.05,2.3),M('#fff',{roughness:.5,map:tx(256,256,(c,w,h)=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){c.fillStyle=(i+j)%2?'#4b5468':'#c8cedb';c.fillRect(i*64,j*64,64,64)}},2,2)}),CB,0,.005,1.15);f.rotation.x=-PIh();
 const c=mesh(new T.PlaneGeometry(2.05,2.3),M('#dfe4ee'),CB,0,2.5,1.15,0);c.rotation.x=PIh();for(const x of [-.5,.5])box(.3,.02,1.7,new T.MeshBasicMaterial({color:'#fffaf0',toneMapped:false}),CB,x,2.485,1.15,0);
 for(const s of [-1,1])box(.47,2.5,.06,st,CB,s*.785,1.25,0);box(1.1,.4,.06,st,CB,0,2.3,0)}
function PIh(){return Math.PI/2}
const DL=box(.55,2.1,.03,st2,CB,-.275,1.05,-.02),DR=box(.55,2.1,.03,st2,CB,.275,1.05,-.02);for(const [d,s] of [[DL,1],[DR,-1]]){box(.012,2.1,.034,M('#4a5464'),d,s*.27,0,0,0);box(.03,1.9,.034,M('#d9e0ea',{metalness:.4}),d,-s*.05,0,0,0)}
const doors=g=>{DL.position.x=-.275-g*.52;DR.position.x=.275+g*.52;DL.visible=DR.visible=g<.97};
const ind=s=>tx(420,130,(c,w,h)=>{c.fillStyle='#10131c';c.fillRect(0,0,w,h);c.fillStyle='#ffae3a';c.textAlign='center';c.font='900 96px Montserrat';c.fillText(s,w/2,100)});const IN={};for(const s of ['▲ P2','▲ P1','LOBBY','▲ 14'])IN[s]=ind(s);
const IP=mesh(new T.PlaneGeometry(.52,.16),new T.MeshBasicMaterial({map:IN['▲ P2'],toneMapped:false}),CB,0,2.27,.034,0),IP2=mesh(new T.PlaneGeometry(.52,.16),IP.material,CB,0,2.27,-.034,0);IP2.rotation.y=Math.PI;
/* button panel */
const BT=[['14',0,0],['12',1,0],['10',0,1],['8',1,1],['6',0,2],['4',1,2],['L',0,3],['P1',1,3]];
const panT=(lit,red)=>tx(560,1120,(c,w,h)=>{const g=c.createLinearGradient(0,0,w,h);g.addColorStop(0,'#e3e8f0');g.addColorStop(1,'#a7b1c0');c.fillStyle=g;c.fillRect(0,0,w,h);for(const [s,i,j] of BT){const x=155+i*250,y=130+j*205,on=s==lit;c.beginPath();c.arc(x,y,88,0,7);c.fillStyle=on?'#fff3c4':'#2b3242';c.fill();c.lineWidth=on?20:10;c.strokeStyle=on?'#ff9d1e':'#5c6678';c.stroke();c.fillStyle=on?'#c25a00':'#fff';c.textAlign='center';c.font='900 84px Montserrat';c.fillText(s,x,y+30)}
 c.beginPath();c.roundRect(60,920,w-120,160,60);c.fillStyle=red?'#ff2438':'#b81c2c';c.fill();c.lineWidth=red?20:8;c.strokeStyle=red?'#ffd9a0':'#7a0f1b';c.stroke();c.fillStyle='#fff';c.font='900 72px Montserrat';c.fillText('CALL HELP',w/2,1026,w-160)});
const PT={n:panT('',0),L:panT('L',0),R:panT('L',1),F:panT('14',0)};
box(.33,.65,.03,M('#6b7688'),CB,.775,1.3,.035,0);const PP=mesh(new T.PlaneGeometry(.31,.62),new T.MeshBasicMaterial({map:PT.n,toneMapped:false}),CB,.775,1.3,.0525,0);
const btn=(i,j)=>[.62+(155+i*250)/560*.31,1.61-(130+j*205)/1120*.62];
/* loose hand for the button close-ups */
const mkH=(skin,cl)=>{const g=new T.Group(),k=M(skin,{roughness:.6}),q=M(cl,{roughness:.9});sc.add(g);const a=(r,l,m,x,y,z,rx,rz=0)=>{const c=cap(r,l,m,g,x,y,z);c.rotation.x=rx;c.rotation.z=rz;return c};a(.0135,.1,k,0,-.004,.055,1.45);sph(.032,k,g,.004,-.03,.13,1,.85,1.25);for(let i=0;i<3;i++)a(.0125,.03,k,-.014+i*.017,-.04,.1,1.2);a(.013,.04,k,-.032,-.016,.11,1.3,-.4);a(.043,.3,q,.03,-.12,.29,1.15);return g};
const hT=mkH('#f0bd9b','#18a596'),hX=mkH('#14151b','#3a3f4c');
const press=(H,i,j,t,c)=>{const [x,y]=btn(i,j),k=t<c?eo(P(t,c-.35,c)):1-eo(P(t,c+.12,c+.6));H.visible=true;H.position.set(x+.02*(1-k),y-.05*(1-k),.056+.17*(1-k))};
/* card with her name */
const CD=new T.Group();sc.add(CD);{box(.3,.2,.008,M('#fff'),CD,0,0,0);mesh(new T.PlaneGeometry(.3,.2),new T.MeshBasicMaterial({toneMapped:false,map:tx(600,400,(c,w,h)=>{c.fillStyle='#fff4d2';c.fillRect(0,0,w,h);c.textAlign='center';c.fillStyle='#c3162e';c.font='900 190px Montserrat';c.fillText('TESS',w/2,190,w-50);c.fillStyle='#1c2440';c.font='900 120px Montserrat';c.fillText('DOOR 14B',w/2,335,w-60)})}),CD,0,0,.0045,0)}
/* garage P2 */
const GA=new T.Group(),LO=new T.Group();sc.add(GA,LO);
{const cn=tx(256,256,(c,w,h)=>{c.fillStyle='#7f8b94';c.fillRect(0,0,w,h);for(let i=0;i<500;i++){c.fillStyle=i%2?'rgba(255,255,255,.05)':'rgba(0,0,0,.07)';c.fillRect(rnd(i)*w,rnd(i+60)*h,5,5)}},4,4),cm=M('#fff',{map:cn});const f=mesh(new T.PlaneGeometry(14,12),cm,GA,0,0,-6);f.rotation.x=-PIh();mesh(new T.PlaneGeometry(14,3.2),cm,GA,0,1.6,-9);const c=mesh(new T.PlaneGeometry(14,12),M('#59636c'),GA,0,3,-6,0);c.rotation.x=PIh();
 for(const x of [-2.4,2.2])for(const z of [-2.8,-6]){box(.5,3,.5,cm,GA,x,1.5,z);box(.52,.5,.52,M('#ffc21a'),GA,x,1.1,z)}for(const z of [-1.6,-4.2,-7])box(2.6,.05,.16,new T.MeshBasicMaterial({color:'#d8ffe6',toneMapped:false}),GA,0,2.93,z,0);
 const s=mesh(new T.PlaneGeometry(1.6,1),new T.MeshBasicMaterial({toneMapped:false,map:tx(320,200,(c,w,h)=>{c.fillStyle='#ffc21a';c.fillRect(0,0,w,h);c.fillStyle='#10131c';c.textAlign='center';c.font='900 150px Montserrat';c.fillText('P2',w/2,155)})}),GA,0,1.9,-8.9,0);
 const l=new T.PointLight('#c8ffe0',26,12,1.4);l.position.set(0,2.6,-3);GA.add(l);const k=mkCar('#2f5fae');GA.add(k);k.position.set(-1.1,0,-6);k.rotation.y=.5;k.lights(.4,1)}
/* lobby */
{const f=mesh(new T.PlaneGeometry(9,8),M('#fff',{roughness:.35,map:tx(256,256,(c,w,h)=>{c.fillStyle='#f0e2c8';c.fillRect(0,0,w,h);c.strokeStyle='#c9ad82';c.lineWidth=5;c.strokeRect(0,0,w,h);c.fillStyle='#d2a765';c.beginPath();c.moveTo(w/2,96);c.lineTo(160,h/2);c.lineTo(w/2,160);c.lineTo(96,h/2);c.fill()},8,7)}),LO,0,0,-4);f.rotation.x=-PIh();
 const wl=M('#2e7a78',{roughness:.9});mesh(new T.PlaneGeometry(9,3.4),wl,LO,0,1.7,-6);for(const s of [-1,1]){const q=mesh(new T.PlaneGeometry(8,3.4),wl,LO,s*3.4,1.7,-4);q.rotation.y=-s*PIh()}const c=mesh(new T.PlaneGeometry(9,8),M('#f3ead8'),LO,0,3.2,-4,0);c.rotation.x=PIh();
 box(2.6,1,.7,M('#8a4f2a',{roughness:.45}),LO,0,.5,-4.9);box(2.8,.07,.85,M('#f5efe2',{roughness:.3}),LO,0,1.03,-4.9);
 const s=LO.sg=mesh(new T.PlaneGeometry(2.6,.55),new T.MeshBasicMaterial({transparent:true,toneMapped:false,map:tx(780,165,(c,w,h)=>{c.clearRect(0,0,w,h);c.fillStyle='#ffd98a';c.textAlign='center';c.font='900 130px Montserrat';c.fillText('LOBBY',w/2,130)})}),LO,0,2.35,-5.97,0);
 for(const x of [-2.1,2.1]){cyl(.24,.18,.5,M('#e9e2d2'),LO,x,.25,-4.6);for(let i=0;i<10;i++){const a=i*.63,q=cap(.05,.8,M(i%2?'#2f8a4c':'#4aa860'),LO,x+S(a)*.2,1.0,-4.6+C(a)*.2);q.rotation.z=-S(a)*.45;q.rotation.x=C(a)*.45}}
 for(const x of [-1.3,1.3]){flare(LO,'#ffd890',x,2.7,-4,.9,.7);sph(.13,new T.MeshBasicMaterial({color:'#fff0c8',toneMapped:false}),LO,x,2.7,-4,1,1,1,0)}
 const l=new T.PointLight('#ffe2b0',30,14,1.4);l.position.set(0,2.7,-2.6);LO.add(l)}
//@@SHOTS
let UI={};const PI=Math.PI,tk=talk,WD=(i,k)=>PH[i].w[k][1];
const hide=()=>{[tess,ruth,man,hT,hX,CD].forEach(q=>q.visible=false);GA.visible=true;LO.visible=false;BW.visible=true;CB.visible=SW.visible=true;doors(0);PP.material.map=PT.n;IP.material.map=IN['▲ P2'];key.intensity=rim.intensity=0;amb.intensity=1.15};
// inside, camera at the doors looking at the back wall; both stand facing the doors
const TS=(t,o={})=>tess.pose({t,x:.3,z:1.2,ry:PI,m:tk(t,'TESS'),...o});
const MN=(t,o={})=>man.pose({t,x:-.36,z:1.82,ry:PI,m:tk(t,'MAN'),sm:1.25,mad:.9,fear:.35,...o});
const inl=(i=13)=>{kl([.3,2.2,.15],[0,1.3,1.5],'#fff4e2',i);rl([-.8,2.4,2.2],[0,1.4,1.5],'#8fe0c0',12)};
const pan=(t,c0,c1,i,j)=>{const [x,y]=btn(i,j),k=eo(P(t,c0,c1));setC([lerp(x-.12,x-.05,k),lerp(y+.12,y+.06,k),lerp(.62,.5,k)],[x,y+.0,.05],46,t,.008);kl([.2,1.9,1.3],[x,y,.05],'#fff4e2',7)};
const lob=()=>{GA.visible=false;LO.visible=LO.sg.visible=true;doors(1);IP.material.map=IN['LOBBY']};
const c13=()=>WD(13,1)-.1;
const SH=[
[0,t=>{const r=eo(P(t,.05,.6)),b=Math.abs(S(t*15))*.05;BW.visible=false;doors(lerp(.62,.95,P(t,0,.2)));
 man.pose({t,x:lerp(.12,.3,r),y:b,z:lerp(.85,1.78,r),ry:-.08,m:0,mad:1,fear:.6,lean:.22,hz:-.12,al:[lerp(-.62,-.5,r),1.42,.46],ar:[lerp(.5,.42,r),1.46,.42]});
 tess.pose({t,x:-.2,z:2.55,ry:.06,m:Math.max(.55,tk(t,'TESS')),fear:1,lx:S(t*16)*.8,hz:.06*S(t*22),al:[-.25,1.15,.2],ar:[.24,1.13,.2]});setC([.02*S(t*31),1.56,lerp(4.05,3.62,r)],[.02+.015*S(t*27),1.34,2.4],54,t,.02);kl([-.6,2.3,4.6],[0,1.3,2.1],'#fff0d8',34);rl([0,2.45,.3],[.1,1.4,2.2],'#ff6a5a',30)}],
[.62,t=>{const r=eo(P(t,.62,1));BW.visible=false;doors(.75);man.pose({t,x:0,z:lerp(-.1,.45,r),ry:0,m:0,mad:1,fear:.6,lean:.2,lx:S(t*9)*.3,al:[-.44,1.4+.04*S(t*24),.3],ar:[.44,1.44+.04*S(t*21),.3]});setC([.12,1.5,lerp(1.95,1.7,r)],[0,1.42,.3],56,t,.02);kl([.3,2,2.3],[0,1.4,.2],'#fff0d8',18);rl([0,2.6,-1.6],[0,1.5,.2],'#7dffc0',26)}],
[WD(0,3)-.06,t=>{const c=WD(0,3)-.06,k=eo(P(t,c,c+.3));MN(t,{x:0,z:1.6,mad:1,fear:.5,lean:.1*k,hz:-.16*k,m:0});setC([.05,1.56,lerp(.2,.42,k)],[0,1.5,1.6],50,t,.016);kl([.4,1.6,.3],[0,1.5,1.6],'#eaffda',9);rl([-.8,2.4,2.2],[0,1.5,1.6],'#ff6a5a',18)}],
[WD(0,6)-.08,t=>{const c=WD(0,6)-.08;pan(t,c,c+.4,.5,1.4);cam.position.z+=.62;const [x,y]=btn(.5,1.4);cam.position.y-=.1;cam.lookAt(x,y-.14,.05)}],
[WD(0,8)-.06,t=>{const c=WD(0,8)-.06,k=eo(P(t,c,c+.4));TS(t,{fear:1,lx:-.8,x:.27,al:[-.2,1.1,.26],ar:[.2,1.12,.26]});MN(t,{x:-.2,z:1.72,hy:-.35,lx:.4,lean:.12*k,hz:-.1});setC([.02,1.55,lerp(.0,.14,k)],[.02,1.36,1.4],62,t,.014);inl(13)}],
[A(1)-.12,t=>{TS(t,{fear:.5,hy:.45,lx:-.7,sm:.2});MN(t,{hy:-.4,lx:.5});setC([.34,1.5,lerp(.2,.3,P(t,A(1),B(1)))],[.16,1.27,1.3],56,t,.008);inl()}],
[A(2)-.12,t=>{MN(t,{x:0,z:1.6,hy:-.12,lx:.5,up:.5,hz:-.08});setC([.1,1.52,lerp(.3,.44,P(t,A(2),B(2)))],[0,1.45,1.6],52,t,.008);kl([.4,1.7,.3],[0,1.5,1.6],'#eaffda',9);rl([-.8,2.4,2.2],[0,1.5,1.6],'#ff6a5a',16)}],
[A(3)-.2,t=>{const c=WD(3,4)-.1;if(t<c){UI.f14=1;TS(t,{x:.1,fear:.35,lx:t>WD(3,3)?.7:-.7,mad:.2});MN(t,{x:-.42,hy:-.5,lx:.5});setC([.1,1.5,lerp(.28,.36,P(t,A(3),c))],[.05,1.25,1.2],54,t,.008);inl()}else{const h=WD(3,6)+.25;press(hT,0,3,t,h);PP.material.map=t>h?PT.L:PT.n;pan(t,c,c+.5,0,3);cam.position.z+=.12;UI.nc=0}}],
[A(4)-.15,t=>{const k=eo(P(t,A(4)-.1,A(4)+.5));PP.material.map=PT.L;TS(t,{x:.28,z:1.05,fear:.95,lx:-.9});MN(t,{x:lerp(-.36,-.12,k),z:lerp(1.82,1.5,k),lean:.16*k,hy:-.3*k,hz:-.12*k,lx:.4});setC([.06,1.56,lerp(.02,.1,k)],[.05,1.38,1.3],58,t,.01);kl([.3,2.2,.1],[0,1.4,1.4],'#f0ffe0',14);rl([-.8,2.4,2.2],[0,1.5,1.5],'#ff5a5a',22)}],
[A(5)-.12,t=>{TS(t,{x:0,z:1.2,fear:1,lx:S(t*8)*.6,al:[-.2,1.14,.24]});MN(t,{x:-.5,z:1.9,hy:-.5,lx:.4});setC([0,1.48,lerp(.42,.5,P(t,A(5),B(5)))],[0,1.27,1.2],52,t,.012);inl(12)}],
[A(6)-.12,t=>{const h=WD(6,3)+.05,[x]=btn(.5,0);press(hT,.5,4.25,t,h);PP.material.map=t>h?PT.R:PT.L;IP.material.map=IN['▲ P1'];pan(t,A(6)-.1,A(6)+.5,.5,4.1);cam.position.z+=.1}],
[A(7)-.14,t=>{const k=eo(P(t,A(7)-.1,A(7)+.6));MN(t,{x:0,z:lerp(1.7,1.45,k),lean:.18*k,hz:-.12,mad:.7,sm:1.4,lx:.2});setC([.06,1.5,lerp(.3,.2,k)],[0,1.4,1.5],54,t,.012);kl([.4,1.7,.1],[0,1.5,1.5],'#ffd0c0',10);rl([-.8,2.4,2.2],[0,1.5,1.6],'#ff4a4a',24)}],
[A(8)-.2,t=>{const e=WD(8,2)-.1,g=eo(P(t,A(8)+.1,A(8)+.5));PP.material.map=PT.R;IP.material.map=IN['▲ P1'];if(t<e){MN(t,{x:0,z:1.5,grin:g<.5,mad:.8*(1-g),fear:.9*g,up:.5,hx:-.18*g,ly:.9*g,lx:S(t*10)*.3});setC([.08,1.42,.62],[0,1.46,1.5],54,t,.01);kl([.4,1.7,.1],[0,1.5,1.5],'#dff0ff',10);rl([-.8,2.4,2.2],[0,1.5,1.6],'#6fa8ff',24)}else{UI.cctv=1;SW.visible=true;TS(t,{x:.42,z:.75,hx:-.42,ly:.8,up:.7,sm:1.1,ry:PI*1.02,ar:[.1,1.1,.3]});MN(t,{x:-.35,z:1.3,hx:-.4,ly:.9,fear:1,grin:0,mad:0,ar:[-.12,.75,-.24]});tess.pose({t,x:.42,z:1.25,ry:PI,hx:-.4,ly:.8,up:.7,sm:1.1});setC([.05,2.42,.12],[.02,1.15,1.35],78,0,0);kl([0,2.4,.2],[0,1,1.4],'#e8fff0',13)}}],
[A(9)-.45,t=>{lob();const g=eo(P(t,A(9)-.42,A(9)+.02));doors(g);const e=WD(9,3)-.1;if(t<e){BW.visible=false;ruth.pose({t,x:0,z:-1.15,ry:0,m:tk(t,'RUTH'),mad:.7,ar:[.12,1.3,.42],al:[-.33,.95,.12]});setC([0,1.5,lerp(.55,.35,g)],[0,1.22,-1.1],58,t,.01);kl([.3,2.3,.6],[0,1.25,-1.1],'#fff0d8',17);rl([1.2,2.8,-2.8],[0,1.3,-1.1],'#ffd890',22)}else{const k=eo(P(t,e+.35,e+.8));MN(t,{x:0,z:1.6,grin:0,mad:0,fear:1,lx:S(t*9)*.7,ar:[.14,lerp(.8,1.27,k),lerp(-.1,.4,k)]});CD.visible=k>.05;CD.position.set(-.06,lerp(.85,1.2,k)+.05,1.6-lerp(-.1,.47,k));CD.rotation.set(0,PI,.06*S(t*18));setC([-.03,1.42,.2],[-.02,1.26,1.6],58,t,.01);kl([.4,1.9,.2],[0,1.4,1.6],'#fff4e2',10);rl([-.8,2.4,2.2],[0,1.5,1.6],'#6fa8ff',20)}}],
[A(10)-.18,t=>{lob();const c=WD(10,3)-.12;if(t<c){const k=eo(P(t,A(10)-.15,A(10)+.4));UI.nc=0;MN(t,{x:.1,z:1.75,grin:0,mad:0,fear:1,lx:S(t*9)*.7});CD.visible=true;CD.position.set(0,1.36,1.05);CD.rotation.set(-.05,PI,.05*S(t*16));setC([0,1.36,lerp(.1,.28,k)],[0,1.3,1.05],46,t,.008);kl([.4,1.9,.2],[0,1.4,1.6],'#fff4e2',9)}else{TS(t,{x:0,fear:1,al:[-.13,1.2,.2],ar:[.13,1.2,.2]});setC([0,1.48,lerp(.4,.52,P(t,c,B(10)))],[0,1.25,1.2],52,t,.012);inl(12)}}],
[A(11)-.17,t=>{lob();CB.visible=LO.sg.visible=false;UI.safe=1;UI.chk=t>WD(11,8)-.05?3:t>WD(11,4)-.05?2:t>WD(11,2)-.05?1:0;const k=P(t,A(11),B(11)),q=Math.floor((t-A(11)+.17)/1.35)%2;tess.pose({t,x:-.24,z:-1.5,ry:.08,m:tk(t,'TESS'),mad:.2,up:.35,al:[-.46,1.05+.05*S(t*5),.28],ar:[-.02,1.1+.05*S(t*5+1),.32]});ruth.pose({t,x:.38,z:-1.8,ry:-.2,hy:-.2,lx:-.5,sm:1,up:.3,hx:.05*S(t*4)});setC(q?[-.14,1.45,-.42]:[.04,1.5,lerp(.32,.2,k)],q?[-.2,1.24,-1.5]:[.04,1.2,-1.6],q?52:50,t,.008);kl([-.4,2.4,.5],[0,1.2,-1.5],'#fff0d8',20);rl([1.4,2.9,-3.2],[0,1.3,-1.5],'#ffd890',24)}],
[A(12)-.17,t=>{lob();CB.visible=LO.sg.visible=false;UI.ask=1;const k=P(t,A(12),B(12));tess.pose({t,x:-.04,z:-1.35,ry:0,m:tk(t,'TESS'),up:.8,sm:1,hz:.07*S(t*3),al:t<WD(12,6)-.1?[-.44,1.24,.22]:[-.3,.8,.1],ar:t>WD(12,6)-.1?[.44,1.24,.22]:[.3,.8,.1]});setC([0,1.5,lerp(-.1,-.22,k)],[0,1.22,-1.35],54,t,.008);kl([-.4,2.4,.5],[0,1.2,-1.4],'#fff0d8',16);rl([1.4,2.9,-3.2],[0,1.3,-1.4],'#ffd890',24)}],
[A(13)-.42,t=>{lob();const c=c13(),h=c+.55;if(t<A(13)+.0){doors(0.0);IP.material.map=IN['LOBBY'];press(hX,0,0,t,A(13)-.05);PP.material.map=t>A(13)-.07?PT.F:PT.n;pan(t,A(13)-.4,A(13)+.1,0,0);cam.position.z+=.12;doors(1)}else if(t<B(13)+.12){IP.material.map=IN['▲ 14'];tess.pose({t,x:-.05,z:-.95,ry:0,m:tk(t,'TESS'),fear:1,lx:.35,hz:.03*S(t*20)});ruth.pose({t,x:.42,z:-1.5,ry:-.1,fear:.8,m:0});setC([0,1.5,lerp(.16,.02,P(t,A(13),B(13)))],[.06,1.24,-1],54,t,.012);kl([-.4,2.3,.6],[0,1.2,-1],'#fff0d8',15);rl([1.4,2.9,-3],[0,1.3,-1],'#ff7a6a',26)}
 else{UI.end=1;BW.visible=false;const a=B(13)+.12,k=P(t,a,TL.D);IP.material.map=IN['▲ 14'];PP.material.map=PT.F;doors(1-io(P(t,a+.2,a+1.25)));tess.pose({t,x:-.05,z:-1.0,ry:0,m:.5,fear:1});ruth.pose({t,x:.42,z:-1.5,ry:-.1,fear:1,m:.3});const g=eo(P(t,a+.45,a+1));man2(t,g);setC([.05,1.62,lerp(2.75,2.6,k)],[.1,1.42,0],60,t,.014);kl([.2,2.3,2.4],[0,1.3,0],'#fff0d8',18);amb.intensity=.95}}]];
// somebody is still in there: seen from behind, rising into the picture on the left
const oth=person({skin:'#8a8f98',hair:'#14151b',cloth:'#3a3f4c',pants:'#111',style:'x',h:1.1,w:1.25,sd:3,beanie:'#22252e'});
function man2(t,g){oth.pose({t,x:lerp(-.95,-.34,g),z:1.55,ry:PI,m:0,ar:[.34,.75,.1]});}
const CO={TESS:['TESS','#3fe0cc'],MAN:['THE STRANGER','#ff7a84'],RUTH:['SECURITY','#ffc94d']};
//@@OVER
function over(t){const c=x2;c.drawImage(R.domElement,0,0,1080,1920);
 if(UI.cctv){c.fillStyle='rgba(20,90,60,.2)';c.fillRect(0,0,1080,1920);c.fillStyle='rgba(0,0,0,.13)';for(let y=(t*60)%8;y<1920;y+=8)c.fillRect(0,y,1080,3);c.strokeStyle='#fff';c.lineWidth=9;for(const [x,y,a,b] of [[60,260,1,1],[1020,260,-1,1],[60,1230,1,-1],[1020,1230,-1,-1]]){c.beginPath();c.moveTo(x+a*90,y);c.lineTo(x,y);c.lineTo(x,y+b*90);c.stroke()}c.textAlign='left';c.font='900 52px Montserrat';c.fillStyle='#fff';c.fillText('CAM 4',100,345);if(t%.8<.5){c.fillStyle='#ff3040';c.beginPath();c.arc(810,327,20,0,7);c.fill()}c.fillStyle='#fff';c.fillText('LIVE',845,345)}
 const g=c.createRadialGradient(540,900,600,540,960,1300);g.addColorStop(0,'rgba(5,6,14,0)');g.addColorStop(1,'rgba(5,6,14,.4)');c.fillStyle=g;c.fillRect(0,0,1080,1920);const b=c.createLinearGradient(0,1200,0,1920);b.addColorStop(0,'rgba(5,6,14,0)');b.addColorStop(1,'rgba(5,6,14,.5)');c.fillStyle=b;c.fillRect(0,1200,1080,720);
 const chip=(x,w,txt,bg,fg,y=196)=>{pill(c,x,y,w,70,35,bg);c.fillStyle=fg;c.font='bold 36px Montserrat';c.textAlign='center';c.fillText(txt,x+w/2,y+48,w-24)};
 const pop=(a,L,y)=>{const k=eo(P(t,a,a+.2));if(k>0)big(c,L,y,k,.8+.2*k)};
 if(t<2.5)big(c,[['WHY WON\'T HE',0,'#fff',112],['PRESS A BUTTON?',108,'#ffd23e',92]],285,1-P(t,2.25,2.5),t<.2?.92+.08*eo(t/.2):1);
 if(UI.f14)chip(290,500,'HER FLOOR: 14','#ffd23e','#1a1300',215);
 if(UI.safe)['GET OUT','BY BUTTONS','HIDE FLOOR'].forEach((s,i)=>{const on=i<UI.chk;chip(48+i*332,320,(on?'✓ ':'')+s,on?'#45f08c':'rgba(8,10,18,.74)',on?'#07210f':'#fff',280)});
 if(UI.ask)pop(A(12)+.5,[['STAIRS or',0,'#fff',112],['ELEVATOR?',118,'#ffd23e',122]],290);
 if(UI.end)pop(B(13)+.75,[['PART 2?',0,'#ffd23e',140]],660);
 //@@SHOT
window.shot=(t,q=.93)=>{UI={};hide();oth.visible=false;let s=SH[0];for(const h of SH)if(t>=h[0])s=h;s[1](t);R.toneMappingExposure=1.08;R.render(sc,cam);over(t);return oc.toDataURL('image/jpeg',q).slice(23)};
