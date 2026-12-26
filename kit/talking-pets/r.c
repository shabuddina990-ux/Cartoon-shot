#include <math.h>
#define CL(x,a,b) ((x)<(a)?(a):(x)>(b)?(b):(x))
static float ss(float a,float b,float x){x=CL((x-a)/(b-a),0,1);return x*x*(3-2*x);}
/* src RGB at K px per unit; all params in units. h: hx,hy,rx,ry,pivx,pivy,dx,dy,ang  eyes:4 each  lip n pts */
void render(const unsigned char*s,int sw,int sh,float K,float py,unsigned char*o,int W,int H,float vx,float vy,float sc,
 const float*h,const float*e,float bl,float brow,const float*lx,const float*ly,int n,float O,float narrow,float jd,const float*col){
 float ca=cosf(h[8]),sa=sinf(h[8]);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
  float x=vx+i/sc,y=vy+j/sc;
  float a=(x-h[0])/h[2],b=(y-h[1])/h[3],r=sqrtf(a*a+b*b),w=1-ss(.75f,1.6f,r);
  if(w>0){float qx=x-h[6]-h[4],qy=y-h[7]-h[5];float tx=ca*qx+sa*qy+h[4],ty=-sa*qx+ca*qy+h[5];x+=w*(tx-x);y+=w*(ty-y);}
  float dark=1,mix=0,mr=0,mg=0,mb=0;
  for(int k=0;k<2;k++){const float*q=e+4*k;float u=(x-q[0])/q[2],v=(y-q[1])/q[3];
   float g=u*u*.35f+(v+2.1f)*(v+2.1f)*.8f; y+=brow*expf(-g*1.2f);
   v=(y-q[1])/q[3];
   if(fabsf(u)<1.15f&&bl>0){float hh=sqrtf(fmaxf(0,1-u*u/1.3225f))*1.12f;float vl=-hh+2*hh*bl,top=-hh-1.6f;
    if(v>top&&v<vl){float t=(v-top)/(vl-top);y=q[1]+q[3]*(top+t*(-hh-top));dark*=1-.22f*bl*ss(0,1,t);}
    float d=fabsf(v-vl)*q[3]*sc;if(d<4*sc&&hh>.15f)dark*=1-.6f*bl*expf(-d*d/(5*sc*sc));}
  }
  if(O>.2f&&x>lx[0]&&x<lx[n-1]){int k=0;while(k<n-2&&x>lx[k+1])k++;float f=(x-lx[k])/(lx[k+1]-lx[k]);
   float L=ly[k]+f*(ly[k+1]-ly[k]);float t=(x-lx[0])/(lx[n-1]-lx[0]);
   float u=(t-.5f)*2/(1-narrow*.3f);float pr=u*u<1?powf(1-u*u,.75f):0;
   float g=O*pr,ul=.18f*g,ld=.82f*g,yy=y;
   if(yy<L-ul){float d=(L-ul-yy)/(jd*.5f);y=yy+ul*(1-ss(0,1,d));}
   else if(yy>L+ld){float d=(yy-L-ld)/jd;y=yy-ld*(1-ss(0,1,d));}
   if(g>.3f){float p=.8f/sc,ed=ss(-p,p*1.6f,yy-(L-ul))*ss(-p,p*1.6f,(L+ld)-yy);
    if(ed>0){float v=CL((yy-L+ul)/(g+.01f),0,1);
     float c0=58-26*v*(1-v)*2,c1=14,c2=18;                       /* cavity */
     float tu=(t-.5f)/.34f,ty=(v-1.02f)/.52f,T=1-ss(.8f,1.05f,sqrtf(tu*tu+ty*ty));T*=ss(2,7,g);
     float sh=.72f+.35f*(v-.4f)-.16f*expf(-tu*tu*60);
     mr=c0+(col[0]*sh-c0)*T;mg=c1+(col[1]*sh-c1)*T;mb=c2+(col[2]*sh-c2)*T;
     float sd=.45f+.55f*ss(0,.4f,v);mr*=sd;mg*=sd;mb*=sd;mix=ed;}
    float rim=yy-(L+ld);if(rim>0)dark*=1-.35f*expf(-rim*rim/3.f)*ss(1,6,g);}
  }
  float X=CL(x*K,0,sw-1.01f),Y=CL((y+py)*K,0,sh-1.01f);int xi=X,yi=Y;float fx=X-xi,fy=Y-yi;const unsigned char*p=s+3*(yi*sw+xi);
  float M[3]={mr,mg,mb};
  for(int c=0;c<3;c++){float v=(p[c]*(1-fx)+p[c+3]*fx)*(1-fy)+(p[c+3*sw]*(1-fx)+p[c+3*sw+3]*fx)*fy;v*=dark;v+=mix*(M[c]-v);o[3*(j*W+i)+c]=CL(v+.5f,0,255);}
 }}
