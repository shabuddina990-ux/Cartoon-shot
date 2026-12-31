const suit={skin:'#dba583',hair:'#c9cdd6',cloth:'#24365f',belt:'#24365f',pants:'#1d2338',eye:'#4a6a8a',style:'dad',h:1.07,w:1.16,sd:1.7,shoe:'#20222a',lip:'#b0605a',cheek:'#cf6a58'};
const tie=p=>{const w=M('#f4f6fa'),b=p.children[0];const s=box(.15,.3,.03,w,b,0,1.0,.166,0);s.rotation.x=-.2;const q=box(.05,.3,.02,M('#c42f3f'),b,0,.98,.186,0);q.rotation.x=-.2;return p};
const nina=person({skin:'#8a5638',hair:'#1d120f',cloth:'#e8b23a',pants:'#3a3550',eye:'#4a2a18',style:'mom',h:.98,w:1.05,sd:1,lip:'#a8484c',cheek:'#a8483a'});
const boss=tie(person(suit)),fake=tie(person({...suit,sd:2}));
const nin2=person({skin:'#8a5638',hair:'#1d120f',cloth:'#e8b23a',pants:'#3a3550',eye:'#4a2a18',style:'mom',h:.98,w:1.05,sd:1.6,lip:'#a8484c',cheek:'#a8483a'});
const strg=person({skin:'#6d7a86',hair:'#0c0d12',cloth:'#14161e',pocket:'#14161e',pants:'#111',eye:'#ff4030',style:'x',hood:1,h:1.03,w:1.25,sd:.4,beanie:'#14161e',scarf:'#14161e'});
{const H=strg.children.find(q=>q.type=='Group'&&q.position.y>1),m=M('#0d0f15',{roughness:.7});sph(.2,m,H,0,.06,.045,1.05,.72,1)}
const amb=new T.HemisphereLight('#c9d6f5','#5e5468',1.0);sc.add(amb);
const key=new T.SpotLight('#fff',10,30,.75,.6,1.5);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0006;key.shadow.normalBias=.02;key.shadow.radius=5;sc.add(key,key.target);const rim=new T.SpotLight('#6fa8ff',9,16,.9,.8,1.5);sc.add(rim,rim.target);
//@@SET
/* ---- office meeting room at night: screen wall z=0 with the door on the right, city window at the back ---- */
sc.background=new T.Color('#141a30');
{const f=mesh(new T.PlaneGeometry(8,8),M('#fff',{roughness:.9,map:tx(256,256,(c,w,h)=>{c.fillStyle='#4d5a78';c.fillRect(0,0,w,h);for(let i=0;i<700;i++){c.fillStyle=i%2?'rgba(255,255,255,.05)':'rgba(0,0,0,.08)';c.fillRect(rnd(i)*w,rnd(i+77)*h,4,4)}c.strokeStyle='#42506e';c.lineWidth=4;c.strokeRect(0,0,w,h)},6,6)}),sc,0,0,3,0);f.rotation.x=-Math.PI/2;
 const w=M('#7487a8',{roughness:.9});const wl=(a,h,x,y,z,ry)=>{const q=mesh(new T.PlaneGeometry(a,h),w,sc,x,y,z,0);q.rotation.y=ry};wl(3.45,3,-1.225,1.5,0,0);wl(1.6,3,2.4,1.5,0,0);wl(1.15,.8,1.05,2.6,0,0);wl(7,3,-2.95,1.5,3,Math.PI/2);wl(7,3,3.2,1.5,3,-Math.PI/2);const c=mesh(new T.PlaneGeometry(8,8),M('#d5dae4'),sc,0,3,3,0);c.rotation.x=Math.PI/2;
 for(const z of [1.4,3.6])box(2.6,.03,.3,new T.MeshBasicMaterial({color:'#f4f8ff',toneMapped:false}),sc,0,2.98,z,0);
 const fr=M('#e6eaf2',{roughness:.4});for(const x of [.5,1.6])box(.07,2.25,.12,fr,sc,x,1.12,0,0);box(1.17,.07,.12,fr,sc,1.05,2.24,0,0);box(7,.12,.04,fr,sc,-1.3,.06,.02,0).scale.x=.51;
 // corridor behind the door
 const wc=M('#d99a4e',{roughness:.9});const q=mesh(new T.PlaneGeometry(5,3),wc,sc,1.05,1.5,-2,0);mesh(new T.PlaneGeometry(5,2),M('#8a6a52'),sc,1.05,.0,-1,0).rotation.x=-Math.PI/2;box(.5,.35,.03,M('#2b3a5c'),sc,1.05,1.95,-1.95,0);const dl=new T.PointLight('#ffc070',7,4,1.4);dl.position.set(1.05,2.3,-1);sc.add(dl);
 const d=box(.05,2.15,1.05,M('#a8764a',{roughness:.5}),sc,1.62,1.08,-.55,0);
 // window with city at the back
 const cw=mesh(new T.PlaneGeometry(5.4,2.1),new T.MeshBasicMaterial({toneMapped:false,map:tx(1080,420,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#16224e');g.addColorStop(1,'#5a4a8c');c.fillStyle=g;c.fillRect(0,0,w,h);for(let i=0;i<16;i++){const x=i*70-10,b=110+rnd(i)*230;c.fillStyle=i%2?'#0e1530':'#141d40';c.fillRect(x,h-b,64,b);for(let j=0;j<b/22-1;j++)for(let k=0;k<4;k++)if(rnd(i*31+j*7+k)>.5){c.fillStyle=rnd(j+k+i)>.4?'#ffd98a':'#9fd0ff';c.fillRect(x+7+k*14,h-b+10+j*22,8,11)}}c.fillStyle='#dfe5f0';for(const x of [0,w/2-6,w-12])c.fillRect(x,0,12,h);c.fillRect(0,0,w,12);c.fillRect(0,h-12,w,12)})}),sc,0,1.6,6.2,0);cw.rotation.y=Math.PI;wl(8,3,0,1.5,6.3,Math.PI);
 cyl(.2,.15,.4,M('#c9553f'),sc,-2.4,.2,.5);for(let i=0;i<9;i++){const a=i*.7,q=cap(.045,.75,M(i%2?'#2f7a4c':'#3d9159'),sc,-2.4+S(a)*.16,.9,.5+C(a)*.16);q.rotation.z=-S(a)*.45;q.rotation.x=C(a)*.45}}
/* meeting table with a laptop */
const TB=new T.Group();sc.add(TB);{box(2.3,.06,.8,M('#8a5a38',{roughness:.4}),TB,0,.74,0);for(const x of [-.95,.95])box(.08,.72,.6,M('#2c303c'),TB,x,.36,0)}
const LP=new T.Group();sc.add(LP);const pay=k=>tx(720,480,(c,w,h)=>{c.fillStyle='#f2f5fb';c.fillRect(0,0,w,h);c.fillStyle='#24365f';c.fillRect(0,0,w,74);c.fillStyle='#fff';c.font='900 40px Montserrat';c.textAlign='center';c.fillText('PAYMENT',w/2,52);c.fillStyle='#1c2440';c.font='900 118px Montserrat';c.fillText('$48,000',w/2,212);c.fillStyle=k?'#ff2d43':'#e2475a';c.beginPath();c.roundRect(130,280,w-260,140,40);c.fill();c.fillStyle='#fff';c.font='900 70px Montserrat';c.fillText('SEND NOW',w/2,375)});const p0=pay(0),p1=pay(1);
{const g=M('#c3c9d4',{metalness:.5,roughness:.35});box(.62,.025,.42,g,LP,0,0,.2);for(let j=0;j<4;j++)for(let i=0;i<11;i++)box(.042,.012,.05,M('#262a35'),LP,-.25+i*.05,.016,.06+j*.062,0);const s=new T.Group();s.position.set(0,.01,0);s.rotation.x=-.24;LP.add(s);box(.62,.43,.02,g,s,0,.215,-.012);LP.s=mesh(new T.PlaneGeometry(.585,.39),new T.MeshBasicMaterial({map:p0,toneMapped:false}),s,0,.218,.001,0)}
/* ---- "studio": what the screen shows, far away from the room ---- */
const ST=[50,60,70],bgT=(a,b,sh)=>tx(640,400,(c,w,h)=>{const g=c.createLinearGradient(0,0,w,h);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(0,0,w,h);if(sh)for(let j=0;j<3;j++){c.fillStyle='#5a3a26';c.fillRect(0,110+j*120,w,12);for(let i=0;i<24;i++){c.fillStyle=['#c9553f','#3f7fa8','#e0b04a','#5d9a6a','#d8dce6'][Math.floor(rnd(i+j*9)*5)];const q=50+rnd(i*3+j)*38;c.fillRect(6+i*27,110+j*120-q,20,q)}}});
ST.forEach((x,i)=>{mesh(new T.PlaneGeometry(4.4,2.8),new T.MeshBasicMaterial({map:i==0?bgT('#8a5e40','#a87650',1):i==1?bgT('#3a0a14','#0c0408',0):bgT('#8a5e40','#a87650',1),toneMapped:false}),sc,x,1.45,-1.1,0);const l=new T.PointLight(i==1?'#ff3b48':'#fff0dc',i==1?6.5:5.5,4,1.5);l.position.set(x-.6,1.9,1.1);sc.add(l)});
const mkRT=()=>new T.WebGLRenderTarget(1360,840,{type:T.HalfFloatType,samples:4});const RA=mkRT(),RB=mkRT(),spy=new T.PerspectiveCamera(34,680/420,.05,12);
const tvM=new T.ShaderMaterial({uniforms:{a:{value:RA.texture},b:{value:RB.texture},g:{value:0},m:{value:0},s:{value:0},off:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:`varying vec2 u;uniform sampler2D a,b;uniform float g,m,s,off;float h(float x){return fract(sin(x*127.1+s*31.7)*43758.5);}
void main(){float r=floor(u.y*17.),q=h(r),e=(h(r+40.)-.5)*.34*g*step(.35,q);vec2 v=vec2(clamp(u.x+e,0.,1.),u.y);float d=.012*g;vec3 A=vec3(texture2D(a,v+vec2(d,0.)).r,texture2D(a,v).g,texture2D(a,v-vec2(d,0.)).b),B=vec3(texture2D(b,v+vec2(d,0.)).r,texture2D(b,v).g,texture2D(b,v-vec2(d,0.)).b);
float k=step(h(floor(u.y*23.)+9.),m);vec3 c=mix(A,B*1.7,k)*1.15;c*=.93+.07*sin(u.y*700.);c+=g*.25*step(.93,h(r+80.))*vec3(.3,1.,.9);c=mix(c,vec3(.01,.012,.025),off);gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`,toneMapped:false});
const TVX=-.62,TVY=1.86,TW=1.86,TH=1.15;const TV=new T.Group();TV.position.set(TVX,TVY,.05);sc.add(TV);box(TW+.09,TH+.09,.06,M('#0a0b10',{roughness:.3}),TV,0,0,0);mesh(new T.PlaneGeometry(TW,TH),tvM,TV,0,0,.034,0);
const lab=tx(680,420,(c,w,h)=>{c.clearRect(0,0,w,h);c.fillStyle='rgba(8,10,18,.7)';c.beginPath();c.roundRect(18,h-66,250,50,14);c.fill();c.fillStyle='#fff';c.font='900 32px Montserrat';c.fillText('MR. REED',42,h-30);c.fillStyle='#ff3040';c.beginPath();c.arc(w-130,38,11,0,7);c.fill();c.fillStyle='#fff';c.fillText('LIVE',w-110,50)}),lab2=tx(680,420,(c,w,h)=>{c.clearRect(0,0,w,h);c.fillStyle='rgba(8,10,18,.7)';c.beginPath();c.roundRect(18,h-66,150,50,14);c.fill();c.fillStyle='#fff';c.font='900 32px Montserrat';c.fillText('NINA',42,h-30);c.fillStyle='#ff3040';c.beginPath();c.arc(w-130,38,11,0,7);c.fill();c.fillStyle='#fff';c.fillText('LIVE',w-110,50)}),lab3=tx(680,420,(c,w,h)=>{c.clearRect(0,0,w,h);c.fillStyle='#8b93a8';c.textAlign='center';c.font='900 54px Montserrat';c.fillText('CALL ENDED',w/2,h/2+18)});
const lbP=mesh(new T.PlaneGeometry(TW,TH),new T.MeshBasicMaterial({map:lab,transparent:true,toneMapped:false}),TV,0,0,.038,0);const tvG=new T.PointLight('#9fc8ff',4,4,1.6);tvG.position.set(TVX,TVY,.7);sc.add(tvG);
const mug=new T.Group();sc.add(mug);cyl(.05,.043,.11,M('#f4f6fa',{roughness:.3}),mug,0,0,0);mesh(new T.TorusGeometry(.032,.009,8,18),M('#f4f6fa'),mug,.06,0,0);
//@@SHOTS
let UI={};const PI=Math.PI,tk=talk,WD=(i,k)=>PH[i].w[k][1];
const hide=()=>{[nina,boss,fake,nin2,strg].forEach(q=>q.visible=false);mug.visible=false;LP.visible=TB.visible=true;TB.position.set(0,0,1.45);LP.position.set(.05,.785,1.4);LP.rotation.y=0;LP.s.material.map=p0;key.intensity=rim.intensity=0;const u=tvM.uniforms;u.g.value=u.m.value=u.off.value=0;lbP.material.map=lab;UI.st=0;amb.intensity=1.15;tvG.intensity=4};
const FK=(t,o={})=>fake.pose({t,x:ST[0],z:0,ry:0,m:tk(t,'FAKE'),...o});
const NB=(t,o={})=>nina.pose({t,x:0,z:2.35,ry:PI,m:tk(t,'NINA'),...o});
const BO=(t,o={},c=1)=>{const x=o.x??1.05,z=o.z??.12;boss.pose({t,x,z,ry:0,m:tk(t,'BOSS'),al:[-.17,.93,.3],...o});if(c){mug.visible=true;mug.position.set(x-.15,1.0,z+.36)}};
const front=(i=15)=>{kl([.7,1.95,.75],[0,1.25,2.35],'#e8f0ff',i);rl([-1.3,2.5,4],[0,1.3,2.35],'#ffb060',26)};
const door=(i=13)=>{kl([.45,2,1.7],[1.05,1.2,.1],'#fff0dc',i);rl([1.9,2.5,-1.2],[1.05,1.4,.1],'#ffb060',14)};
const tvC=(t,k,z0,z1,f=46)=>{setC([TVX,TVY,lerp(z0,z1,k)],[TVX,TVY-.02,0],f,t,.006);nina.visible=false};
const wide=(t,o={},b={},c=1)=>{TB.visible=LP.visible=false;nina.pose({t,x:-.08,z:2.7,ry:0,m:tk(t,'NINA'),...o});BO(t,{z:.35,...b},c);kl([-.7,2.7,4.8],[.1,1.2,1.4],'#fff2e0',42);rl([.2,2.9,.4],[0,1.3,2.7],'#9fc8ff',16)};
const SH=[
[0,t=>{const r=eo(P(t,0,.62)),b=Math.abs(S(t*15))*.06;FK(t,{mad:.8,m:.35+.35*S(t*17),lean:.12,ar:[.34,1.36+.05*S(t*20),.3]});TB.visible=LP.visible=false;
 nina.pose({t,x:-.05,z:2.75,ry:0,m:Math.max(.5,tk(t,'NINA')),fear:1,lx:S(t*15)*.9,hz:.06*S(t*22),al:[-.24,1.14,.2],ar:[.24,1.14,.2]});BO(t,{x:lerp(1.05,.62,r),z:lerp(.25,1.7,r),y:b,ry:-.15,m:.7,mad:.4,lean:.16,ar:[.3,1.36,.42],al:[-.3,1.0,.3]},0);setC([.02*S(t*31),1.6,lerp(4.35,3.95,r)],[.05,1.27,2.4],60,t,.02);kl([-.7,2.4,4.7],[.1,1.25,2],'#fff2e0',34);rl([.2,2.9,.6],[0,1.3,2.6],'#ff7a6a',34)}],
[WD(0,3)-.06,t=>{const c=WD(0,3)-.06,k=eo(P(t,c,c+.35)),u=tvM.uniforms,b=Math.floor(t*15);u.s.value=b%50;u.g.value=t<c+.16?.9:(rnd(b)>.8?.3:0);FK(t,{mad:.7,m:.35+.4*S(t*17),lean:.14*k,lx:S(t*7)*.4});tvC(t,k,1.6,1.15,48);cam.lookAt(TVX,TVY+.11,0)}],
[WD(0,6)-.08,t=>{const c=WD(0,6)-.08,r=eo(P(t,c,c+.6)),b=Math.abs(S(t*15))*.06;FK(t,{sm:1,lx:.8,hy:.2});TB.visible=LP.visible=false;BO(t,{x:lerp(1.05,.55,r),z:lerp(-.9,1.1,r),y:b*(1-P(t,c+.5,c+.8)),ry:-.1,m:.55,up:.9,fear:.4,lean:.12,ar:[.32,1.36+.05*S(t*18),.34],al:[-.3,1.0,.3]},0);setC([.2,1.56,lerp(2.75,2.2,r)],[lerp(.85,.52,r),1.2,lerp(0,1,r)],58,t,.018);kl([0,2.3,3],[.6,1.25,.8],'#fff2e0',24);rl([1.7,2.5,-.8],[.7,1.4,.6],'#ffb060',26)}],
[A(1)-.14,t=>{const g=t>WD(1,4)-.05;FK(t,{mad:.35,fear:.1,lx:g?.9:0,hy:g?.16:0,lean:.05});tvC(t,P(t,A(1),B(1)),1.55,1.2)}],
[A(2)-.14,t=>{BO(t,{up:.7,fear:.15,lx:-.3,hz:.06});setC([.9,1.55,lerp(1.42,1.28,P(t,A(2),B(2)))],[1.05,1.22,.1],54,t,.01);door()}],
[A(3)-.16,t=>{const c=WD(3,5)-.05;FK(t,{mad:1,lean:.1});if(t<c&&t>A(3)+.55){UI.nc=0;LP.s.material.map=(t*5%1)<.5?p1:p0;const k=P(t,A(3)+.55,c);NB(t,{z:2.3});nina.visible=false;setC([.05,1.2,lerp(2.62,2.45,k)],[.05,.88,1.4],46,t,.008);kl([-.6,2,2.4],[0,.8,1.5],'#dfeaff',10);}else{tvC(t,P(t,A(3),B(3)),1.12,.92)}}],
[A(4)-.15,t=>{UI.pick=1;const q=t<A(4)+.7?-1:t<A(4)+1.2?1:0;NB(t,{fear:.8,lx:q*.9,hy:q*.35,mad:t>WD(4,5)?.4:0});TB.visible=LP.visible=false;setC([0,1.52,lerp(1.2,1.4,P(t,A(4),B(4)))],[0,1.24,2.35],56,t,.01);front()}],
[A(5)-.14,t=>{const k=P(t,WD(5,3),WD(5,8));TB.visible=LP.visible=false;NB(t,{mad:.4,al:t>WD(5,3)-.2?[lerp(-.3,.16,io(k)),1.36,.34]:[-.3,1.2,.3]});setC([0,1.5,1.28],[0,1.22,2.35],56,t,.008);front()}],
[A(6)-.16,t=>{const k=P(t,A(6)+.05,B(6)+.1);BO(t,{up:.6,sm:1,ar:[lerp(.32,-.12,S(k*PI*1.5)*.5+.5),1.38,.36]});setC([.95,1.55,1.4],[1.05,1.24,.1],54,t,.008);door();UI.ok=t>B(6)-.25?1:0}],
[A(7)-.28,t=>{const a=A(7)-.2,k=P(t,a,a+.75),z=t-a;FK(t,{fear:.7,lx:S(t*9)*.6,ar:[lerp(.36,-.16,io(k)),1.35,.36]});const u=tvM.uniforms;const b=Math.floor(t*15);u.s.value=b%50;u.g.value=z>.3?.5+.5*rnd(b):0;u.m.value=z>.3?lerp(.12,.55,P(t,a+.3,B(7)))*(rnd(b+5)>.25?1:.3):0;strg.pose({t,x:ST[1],z:0,ry:0,m:tk(t,'FAKE'),lx:S(t*3)*.4});tvC(t,k,1.3,1.02);UI.bad=z>.45?1:0}],
[A(8)-.17,t=>{const c=B(8)+.12;if(t<c){NB(t,{mad:.6,sm:1,al:[-.1,1.24,.46]});TB.visible=LP.visible=false;setC([.05,1.5,1.24],[0,1.23,2.35],55,t,.012);front(17)}else{const e=A(9)-.42,u=tvM.uniforms,b=Math.floor(t*15);u.s.value=b%50;const d=P(t,c,c+.22);u.m.value=1;u.g.value=.9*(1-d)+(rnd(b)>.8?.25:0);strg.pose({t,x:ST[1],z:0,ry:0,fear:.6,lx:S(t*6)*.5,hy:S(t*3)*.12});if(t>e){u.off.value=1;lbP.material.map=lab3}tvC(t,P(t,c,e),t>e?2.6:1.5,t>e?2.6:1.25);UI.str=t<e?1:0}}],
[A(9)-.15,t=>{UI.safe=1;UI.chk=t>WD(9,8)-.05?2:t>WD(9,6)-.05?1:0;tvM.uniforms.off.value=1;lbP.material.map=lab3;wide(t,{x:-.33,z:2.6,mad:.15,up:.35,al:[-.6,1.1+.05*S(t*5),.28]},{x:.42,z:2.35,ry:-.12,lx:-.5,up:.3},1);setC([0,1.62,lerp(4.75,4.6,P(t,A(9),B(9)))],[.02,1.28,2.4],50,t,.008)}],
[A(10)-.16,t=>{UI.ask=1;tvM.uniforms.off.value=1;lbP.material.map=lab3;wide(t,{x:-.33,z:2.6,up:.7,sm:1,hz:.06,ar:[-.1,1.1,.34]},{x:.42,z:2.35,ry:-.12,sm:1,up:.4},1);setC([0,1.58,4.45],[.02,1.27,2.4],50,t,.006)}],
[A(11)-.42,t=>{lbP.material.map=lab2;const on=P(t,A(11)-.3,A(11)-.05),u=tvM.uniforms,b=Math.floor(t*15);UI.st=2;u.s.value=b%50;u.g.value=(1-on)*1.0+(rnd(b)>.86?.2:0);u.off.value=t<A(11)-.3?1:0;nin2.pose({t,x:ST[2],z:0,ry:0,m:tk(t,'NINA2'),sm:1,up:.3,lx:0,hz:.07*S(t*1.8)});const c=WD(11,2)-.1;if(t<c){const g=eo(P(t,A(11)+.1,A(11)+.5));wide(t,{x:-.45,z:2.6,fear:1,hy:-.0+1.0*g,lx:.6*g,ry:.5*g},{x:.62,z:2.35,ry:-.7*g,fear:1,hy:-.7*g},0);setC([.0,1.9,4.7],[0,1.5,1.35],58,t,.01)}else tvC(t,P(t,c,B(11)),1.25,1.05)}],
[A(12)-.17,t=>{UI.end=1;lbP.material.map=lab2;UI.st=2;const c=B(12)+.1;nin2.pose({t,x:ST[2],z:0,ry:0,m:0,sm:1.2,smz:.05,up:.2,mad:.35,hz:.1*P(t,c,TL.D)});if(t<c){NB(t,{fear:1});TB.visible=LP.visible=false;setC([0,1.5,1.18],[0,1.24,2.35],55,t,.012);front(16)}else{const b=Math.floor(t*15),u=tvM.uniforms;u.s.value=b%50;u.g.value=rnd(b)>.7?.35:0;tvC(t,io(P(t,c,TL.D)),1.15,.72)}}]];
const CO={NINA:['NINA','#ffc94d'],FAKE:['BOSS ON SCREEN','#ff7a84'],BOSS:['BOSS AT THE DOOR','#6fd0ff'],NINA2:['NINA?','#ff7a84']};
//@@OVER
function over(t){const c=x2;c.drawImage(R.domElement,0,0,1080,1920);
 const g=c.createRadialGradient(540,900,600,540,960,1300);g.addColorStop(0,'rgba(5,6,14,0)');g.addColorStop(1,'rgba(5,6,14,.4)');c.fillStyle=g;c.fillRect(0,0,1080,1920);const b=c.createLinearGradient(0,1200,0,1920);b.addColorStop(0,'rgba(5,6,14,0)');b.addColorStop(1,'rgba(5,6,14,.5)');c.fillStyle=b;c.fillRect(0,1200,1080,720);
 const chip=(x,w,txt,bg,fg,y=196)=>{pill(c,x,y,w,78,39,bg);c.fillStyle=fg;c.font='bold 40px Montserrat';c.textAlign='center';c.fillText(txt,x+w/2,y+53,w-24)};
 const pop=(a,L,y)=>{const k=eo(P(t,a,a+.2));if(k>0)big(c,L,y,k,.8+.2*k)};
 if(t<2.6)big(c,[['SAME BOSS.',0,'#fff',112],['TWICE?',128,'#ffd23e',150]],290,1-P(t,2.35,2.6),t<.2?.92+.08*eo(t/.2):1);
 if(UI.pick)pop(A(4)+.1,[['SCREEN',0,'#ff7a84',104],['or DOOR?',110,'#6fd0ff',104]],320);
 if(UI.ok)chip(340,400,'✓ JUST A HAND','#45f08c','#07210f',300);
 if(UI.bad)chip(300,480,'✗ FACE IS BREAKING','#ff4a5c','#fff',300);
 if(UI.str)pop(B(8)+.3,[['FAKE FACE!',0,'#ff4a5c',138]],420);
 if(UI.safe){chip(110,400,(UI.chk>0?'✓ ':'')+'HANG UP',UI.chk>0?'#45f08c':'rgba(8,10,18,.74)',UI.chk>0?'#07210f':'#fff',250);chip(570,400,(UI.chk>1?'✓ ':'')+'CALL BACK',UI.chk>1?'#45f08c':'rgba(8,10,18,.74)',UI.chk>1?'#07210f':'#fff',250)}
 if(UI.ask)pop(A(10)+1.1,[['YES or NO?',0,'#ffd23e',124]],400);
 if(UI.end)pop(B(12)+.5,[['PART 2?',0,'#ffd23e',130]],400);
 //@@SHOT
window.shot=(t,q=.93)=>{UI={};hide();let s=SH[0];for(const h of SH)if(t>=h[0])s=h;s[1](t);
 const vis=TV.visible;TV.visible=false;const cs=key.castShadow;R.toneMappingExposure=1;spy.position.set(ST[UI.st||0],1.42,1.75);spy.lookAt(ST[UI.st||0],1.3,0);R.setRenderTarget(RA);R.render(sc,spy);if(tvM.uniforms.m.value>0){spy.position.x=ST[1];spy.lookAt(ST[1],1.3,0);R.setRenderTarget(RB);R.render(sc,spy)}R.setRenderTarget(null);TV.visible=vis;
 R.toneMappingExposure=1.08;R.render(sc,cam);over(t);return oc.toDataURL('image/jpeg',q).slice(23)};
