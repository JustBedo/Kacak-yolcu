// Işık haritası pişirici: fırça tabanlı yol izleyici. gcc -O3 -march=native -ffast-math pisir.c -lpthread -lm
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#include <stdint.h>
typedef struct { float x,y,z; } V;
static inline V v(float x,float y,float z){V a={x,y,z};return a;}
static inline V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sb(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V ml(V a,float s){return v(a.x*s,a.y*s,a.z*s);} static inline V mv(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);} static inline float dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline int kotu(V a){union{float f;uint32_t u;}x={a.x},y={a.y},z={a.z};return (x.u&0x7f800000u)==0x7f800000u||(y.u&0x7f800000u)==0x7f800000u||(z.u&0x7f800000u)==0x7f800000u;}
static inline V nr(V a){return ml(a,1.f/sqrtf(dt(a,a)));} static inline V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
typedef struct { V n; float d; V alb,e; } Pl; typedef struct { V a,b; int np; Pl*p; } Br;
typedef struct { int px,py,nw,nh; V P,T,B,n,eg,e; int np; float st[24]; } Fc;
typedef struct { V a,b; int l,r,s,n; } Nd;
static Br*br;static int nb;static Fc*fc;static int nf,W,H,ns;static V sun,sunc,zen,ufk,yerr;static float sunr;static int kap;static Nd*nd;static int nn;static int*ix;static V*sonda;
static Fc**lm;static float*lcdf;static int nl;static float ltop;static float*out,*dir_,*sout;static unsigned char*gec;static int SPP=96,SDIR=24;
typedef struct{uint64_t s;} R; static inline float rf(R*r){r->s=r->s*6364136223846793005ull+1442695040888963407ull;uint32_t x=((r->s>>18)^r->s)>>27,q=r->s>>59;x=(x>>q)|(x<<((-q)&31));return (x>>8)*(1.f/16777216.f);}
static int kur(int s,int n){int id=nn++;Nd*N=&nd[id];V a=v(1e9,1e9,1e9),b=v(-1e9,-1e9,-1e9),ca=a,cb=b;for(int i=s;i<s+n;i++){Br*q=&br[ix[i]];
#define M(f,k) a.k=fminf(a.k,q->a.k);b.k=fmaxf(b.k,q->b.k);{float c=(q->a.k+q->b.k)/2;ca.k=fminf(ca.k,c);cb.k=fmaxf(cb.k,c);}
 M(0,x)M(0,y)M(0,z)}
 N->a=a;N->b=b;N->s=s;N->n=n;N->l=N->r=-1;if(n<=3)return id;V e=sb(cb,ca);int ax=e.x>e.y?(e.x>e.z?0:2):(e.y>e.z?1:2);
 // SAH benzeri: 12 dilim
 float be=1e30;int bi=-1;float lo=ax==0?ca.x:ax==1?ca.y:ca.z,hi=ax==0?cb.x:ax==1?cb.y:cb.z;if(hi-lo<1e-5)return id;
 #define C(i) ({Br*q=&br[ix[i]];ax==0?(q->a.x+q->b.x)/2:ax==1?(q->a.y+q->b.y)/2:(q->a.z+q->b.z)/2;})
 for(int k=1;k<12;k++){float sp=lo+(hi-lo)*k/12;V la=v(1e9,1e9,1e9),lb=v(-1e9,-1e9,-1e9),ra=la,rb=lb;int nlv=0,nrv=0;for(int i=s;i<s+n;i++){Br*q=&br[ix[i]];if(C(i)<sp){nlv++;la.x=fminf(la.x,q->a.x);la.y=fminf(la.y,q->a.y);la.z=fminf(la.z,q->a.z);lb.x=fmaxf(lb.x,q->b.x);lb.y=fmaxf(lb.y,q->b.y);lb.z=fmaxf(lb.z,q->b.z);}else{nrv++;ra.x=fminf(ra.x,q->a.x);ra.y=fminf(ra.y,q->a.y);ra.z=fminf(ra.z,q->a.z);rb.x=fmaxf(rb.x,q->b.x);rb.y=fmaxf(rb.y,q->b.y);rb.z=fmaxf(rb.z,q->b.z);}}
  if(!nlv||!nrv)continue;V x=sb(lb,la),y=sb(rb,ra);float c=nlv*(x.x*x.y+x.y*x.z+x.z*x.x)+nrv*(y.x*y.y+y.y*y.z+y.z*y.x);if(c<be){be=c;bi=k;}}
 if(bi<0)return id;float sp=lo+(hi-lo)*bi/12;int i=s,j=s+n-1;while(i<=j){if(C(i)<sp)i++;else{int t=ix[i];ix[i]=ix[j];ix[j]=t;j--;}}int m=i-s;if(!m||m==n)return id;int l=kur(s,m),r=kur(s+m,n-m);nd[id].l=l;nd[id].r=r;return id;}
static inline float kt(V a,V b,V o,V id,float tm){float x0=(a.x-o.x)*id.x,x1=(b.x-o.x)*id.x,y0=(a.y-o.y)*id.y,y1=(b.y-o.y)*id.y,z0=(a.z-o.z)*id.z,z1=(b.z-o.z)*id.z;float n=fmaxf(fmaxf(fminf(x0,x1),fminf(y0,y1)),fmaxf(fminf(z0,z1),0)),f=fminf(fminf(fmaxf(x0,x1),fmaxf(y0,y1)),fminf(fmaxf(z0,z1),tm));return n<=f?n:1e30f;}
// any=1: gölge ışını
static int iz(V o,V d,float tm,int any,float*t,Pl**pl){V id=v(1/(fabsf(d.x)<1e-9f?1e-9f:d.x),1/(fabsf(d.y)<1e-9f?1e-9f:d.y),1/(fabsf(d.z)<1e-9f?1e-9f:d.z));int st[64],sp=0;st[sp++]=0;float best=tm;Pl*bp=0;
 while(sp){Nd*N=&nd[st[--sp]];if(kt(N->a,N->b,o,id,best)>=1e29f)continue;if(N->l<0){for(int i=N->s;i<N->s+N->n;i++){Br*b=&br[ix[i]];if(kt(b->a,b->b,o,id,best)>=1e29f)continue;float en=-1e30f,ex=best;Pl*ep=0;int ok=1;for(int k=0;k<b->np;k++){Pl*p=&b->p[k];float dn=dt(p->n,d),ds=p->d-dt(p->n,o);if(fabsf(dn)<1e-9f){if(ds<0){ok=0;break;}continue;}float q=ds/dn;if(dn<0){if(q>en){en=q;ep=p;}}else if(q<ex)ex=q;if(en>ex){ok=0;break;}}
   if(ok&&ep&&en>1e-4f&&en<best){if(any)return 1;best=en;bp=ep;}}}
  else{float a=kt(nd[N->l].a,nd[N->l].b,o,id,best),b=kt(nd[N->r].a,nd[N->r].b,o,id,best);if(a<b){if(b<1e29f)st[sp++]=N->r;if(a<1e29f)st[sp++]=N->l;}else{if(a<1e29f)st[sp++]=N->l;if(b<1e29f)st[sp++]=N->r;}}}
 if(!bp)return 0;*t=best;*pl=bp;return 1;}
static int ici(V p){int st[64],sp=0;st[sp++]=0;while(sp){Nd*N=&nd[st[--sp]];if(p.x<N->a.x||p.x>N->b.x||p.y<N->a.y||p.y>N->b.y||p.z<N->a.z||p.z>N->b.z)continue;if(N->l<0){for(int i=N->s;i<N->s+N->n;i++){Br*b=&br[ix[i]];int in=1;for(int k=0;k<b->np;k++)if(dt(b->p[k].n,p)>b->p[k].d-1e-4f){in=0;break;}if(in)return 1;}}else{st[sp++]=N->l;st[sp++]=N->r;}}return 0;}
static inline V sky(V d){if(kap)return v(0,0,0);if(d.y<0)return yerr;float k=powf(1-d.y,3.2f);V c=ad(ml(zen,1-k),ml(ufk,k));float s=dt(d,sun);if(s>0.6f){float g=powf((s-0.6f)/0.4f,4)*0.5f;c=ad(c,ml(sunc,g*0.12f));}return c;}
static void taban(V n,V*a,V*b){*a=fabsf(n.x)>0.8f?nr(cr(v(0,1,0),n)):nr(cr(v(1,0,0),n));*b=cr(n,*a);}
static V cosd(V n,R*r){V a,b;taban(n,&a,&b);float u=rf(r),f=6.2831853f*rf(r),s=sqrtf(u);return nr(ad(ad(ml(a,cosf(f)*s),ml(b,sinf(f)*s)),ml(n,sqrtf(1-u))));}
static V gunis(V p,V n,R*r){if(kap)return v(0,0,0);V a,b;taban(sun,&a,&b);float u=sqrtf(rf(r))*sunr,f=6.2831853f*rf(r);V d=nr(ad(sun,ad(ml(a,cosf(f)*u),ml(b,sinf(f)*u))));float c=dt(n,d);if(c<=0)return v(0,0,0);float t;Pl*q;if(iz(p,d,1e3,1,&t,&q))return v(0,0,0);return ml(sunc,c);}
static float *lA;static V *lC;
static inline float tah(int i,V p,V n,int yuz){V d=sb(lC[i],p);float D2=dt(d,d),D=sqrtf(D2)+1e-4f;d=ml(d,1/D);float cl=-dt(lm[i]->n,d),c=yuz?dt(n,d):1;float w=(lcdf[i]-(i?lcdf[i-1]:0));float r2=lA[i]*.25f;float k=fmaxf(c,0)*fmaxf(cl,0)+(D2<lA[i]*4+.2f?.25f:.004f);return w*k/(D2+r2+.02f);}
static V lorn(int l_,V p,V n,R*r,V*yon){Fc*l=lm[l_];V q=ad(l->P,ad(ml(l->T,rf(r)),ml(l->B,rf(r))));q=ad(q,ml(l->n,0.004f));V d=sb(q,p);float D2=dt(d,d),D=sqrtf(D2);d=ml(d,1/D);float c=yon?1:dt(n,d),cl=-dt(l->n,d);if(yon)*yon=d;if(c<=0||cl<=0)return v(0,0,0);float t;Pl*z;if(iz(p,d,D-0.01f,1,&t,&z))return v(0,0,0);return ml(l->e,c*cl*lA[l_]/fmaxf(D2,0.01f)/3.14159265f);}
static int lsec(R*r){float u=rf(r)*ltop;int lo=0,hi=nl-1;while(lo<hi){int m=(lo+hi)/2;if(lcdf[m]<u)lo=m+1;else hi=m;}return lo;}
// yeniden örneklemeli önem seçimi
static V lamba(V p,V n,R*r,V*yon){if(!nl)return v(0,0,0);float sw=0,sec_w=0;int sec=-1;const int M=10;for(int k=0;k<M;k++){int i=lsec(r);float pw=(lcdf[i]-(i?lcdf[i-1]:0))/ltop,g=tah(i,p,n,!yon),w=g/pw;sw+=w;if(rf(r)*sw<w){sec=i;sec_w=g;}}if(sec<0||sec_w<=0)return v(0,0,0);return ml(lorn(sec,p,n,r,yon),sw/M/sec_w);}
static V yol(V o,V d,R*r){V L=v(0,0,0),T=v(1,1,1);for(int b=0;b<5;b++){float t;Pl*p;if(!iz(o,d,1e3,0,&t,&p)){L=ad(L,mv(T,sky(d)));break;}T=mv(T,p->alb);o=ad(ad(o,ml(d,t)),ml(p->n,0.002f));V s=ad(gunis(o,p->n,r),lamba(o,p->n,r,0));float m=fmaxf(s.x,fmaxf(s.y,s.z));if(m>12)s=ml(s,12/m);L=ad(L,mv(T,s));if(b>1){float q=fmaxf(T.x,fmaxf(T.y,T.z));if(q<1e-5f||rf(r)>=q)break;T=ml(T,1/q);}d=cosd(p->n,r);}return L;}
static int cic(Fc*f,float x,float y){int c=0;for(int i=0,j=f->np-1;i<f->np;j=i++){float xi=f->st[i*2],yi=f->st[i*2+1],xj=f->st[j*2],yj=f->st[j*2+1];if((yi>y)!=(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c;}return c;}
static int sira=0,ssira=0;static pthread_mutex_t mt=PTHREAD_MUTEX_INITIALIZER;
static void yuz(Fc*f,int fi){R r={0x9E3779B97F4A7C15ull*(fi+1)};int n=f->nw*f->nh;V*ind=calloc(n,sizeof(V)),*dr=calloc(n,sizeof(V)),*tmp=calloc(n,sizeof(V));unsigned char*g=calloc(n,1);float*cd=malloc(nl*4+4);
 for(int j=0;j<f->nh;j++)for(int i=0;i<f->nw;i++){int k=j*f->nw+i;V I=v(0,0,0);int ni=0;
  int top=SPP;for(int s=0;s<top;s++){float u=(i+rf(&r))/f->nw,w=(j+rf(&r))/f->nh;if(f->np!=4||1){if(!cic(f,u,w)){continue;}}V p=ad(ad(f->P,ad(ml(f->T,u),ml(f->B,w))),ml(f->n,0.004f));if(ici(p))continue;
    V L=yol(p,cosd(f->n,&r),&r);if(kotu(L))continue;float m=fmaxf(L.x,fmaxf(L.y,L.z));if(m>10)L=ml(L,10/m);I=ad(I,L);ni++;}
  if(ni>=SPP/8){g[k]=1;ind[k]=ml(I,1.f/ni);
    // güneş ve lamba ayrı ortalama: yeniden hesapla
    V G=v(0,0,0),Lm=v(0,0,0);int ng=0;for(int s=0;s<SDIR;s++){float u=(i+rf(&r))/f->nw,w=(j+rf(&r))/f->nh;if(!cic(f,u,w))continue;V p=ad(ad(f->P,ad(ml(f->T,u),ml(f->B,w))),ml(f->n,0.004f));if(ici(p))continue;V gg=gunis(p,f->n,&r);if(kotu(gg))continue;G=ad(G,gg);ng++;}
    if(ng)G=ml(G,1.f/ng);if(nl){V pc=ad(ad(f->P,ad(ml(f->T,(i+.5f)/f->nw),ml(f->B,(j+.5f)/f->nh))),ml(f->n,0.004f));float tp=0;for(int q=0;q<nl;q++){tp+=tah(q,pc,f->n,1);cd[q]=tp;}int NS=SPP*3/2,m=0;for(int s=0;s<NS;s++){float u=(i+rf(&r))/f->nw,w=(j+rf(&r))/f->nh;if(!cic(f,u,w))continue;V p=ad(ad(f->P,ad(ml(f->T,u),ml(f->B,w))),ml(f->n,0.004f));if(ici(p))continue;m++;if(tp<=0)continue;float z=(s+rf(&r))/NS*tp;int lo=0,hi=nl-1;while(lo<hi){int o=(lo+hi)/2;if(cd[o]<z)lo=o+1;else hi=o;}float pr=(cd[lo]-(lo?cd[lo-1]:0))/tp;if(pr<=0)continue;Lm=ad(Lm,ml(lorn(lo,p,f->n,&r,0),1/pr));}if(m)Lm=ml(Lm,1.f/m);}
    if(kotu(Lm))Lm=v(0,0,0);dr[k]=G;ind[k]=ad(ind[k],Lm);}
 }
 // dolaylı ışığı yumuşat (3 geçiş, komşu farkına duyarlı)
 for(int pas=0;pas<4;pas++){int st=1<<(pas>2?2:pas);for(int j=0;j<f->nh;j++)for(int i=0;i<f->nw;i++){int k=j*f->nw+i;if(!g[k]){tmp[k]=ind[k];continue;}float sw=0;V s=v(0,0,0);float lk=ind[k].x+ind[k].y+ind[k].z+0.02f;for(int b=-2;b<=2;b++)for(int a=-2;a<=2;a++){int x=i+a*st,y=j+b*st;if(x<0||y<0||x>=f->nw||y>=f->nh)continue;int q=y*f->nw+x;if(!g[q])continue;float lq=ind[q].x+ind[q].y+ind[q].z+0.02f,dl=(lq-lk)/(lk+lq);float w=expf(-(a*a+b*b)*0.35f-dl*dl*(nl?22.f:9.f));s=ad(s,ml(ind[q],w));sw+=w;}tmp[k]=ml(s,1/sw);}V*z=ind;ind=tmp;tmp=z;}
 for(int j=0;j<f->nh;j++)for(int i=0;i<f->nw;i++){int k=j*f->nw+i,q=((f->py+j)*W+f->px+i);V c=ad(ad(ind[k],dr[k]),f->eg);if(g[k]){out[q*3]=c.x;out[q*3+1]=c.y;out[q*3+2]=c.z;gec[q]=1;}}
 // yüz içi geçersizleri doldur + kenar payı
 int say=0,PAD=2,x0=f->px-PAD,y0=f->py-PAD,x1=f->px+f->nw+PAD,y1=f->py+f->nh+PAD;for(int it=0;it<4000;it++){int de=0;static __thread int*dl=0,dc=0;int nd2=0;for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){if(x<0||y<0||x>=W||y>=H)continue;int q=y*W+x;if(gec[q])continue;float s[3]={0,0,0};int c=0;for(int b=-1;b<=1;b++)for(int a=-1;a<=1;a++){int X=x+a,Y=y+b;if(X<x0||Y<y0||X>=x1||Y>=y1||X<0||Y<0||X>=W||Y>=H)continue;int p=Y*W+X;if(gec[p]==1){for(int m=0;m<3;m++)s[m]+=out[p*3+m];c++;}}if(c){for(int m=0;m<3;m++)out[q*3+m]=s[m]/c;if(nd2>=dc){dc=dc?dc*2:4096;dl=realloc(dl,dc*4);}dl[nd2++]=q;}}
  for(int a=0;a<nd2;a++)gec[dl[a]]=1;de=nd2;say+=de;if(!de)break;}
 free(ind);free(dr);free(tmp);free(g);free(cd);}
static void sond(int i){R r={0xD1B54A32D192ED03ull*(i+7)};V p=sonda[i];float*o=&sout[i*8];if(ici(p)){o[7]=0;return;}V U=v(0,0,0),D=U,LU=U,LD=U;int nu=0,nd_=0;for(int s=0;s<320;s++){float z=rf(&r)*2-1,f=6.2831853f*rf(&r),q=sqrtf(1-z*z);V d=v(cosf(f)*q,z,sinf(f)*q);V L=yol(p,d,&r);if(kotu(L))L=v(0,0,0);float m=fmaxf(L.x,fmaxf(L.y,L.z));if(m>8)L=ml(L,8/m);if(z>0){U=ad(U,L);nu++;}else{D=ad(D,L);nd_++;}
   if(nl){V y;V l=lamba(p,p,&r,&y);if(y.y>0)LU=ad(LU,l);else LD=ad(LD,l);}}
 U=ad(ml(U,1.f/nu),ml(LU,0.6f/320));D=ad(ml(D,1.f/nd_),ml(LD,0.6f/320));float sv=0;for(int s=0;s<24;s++){V a,b;taban(sun,&a,&b);float u=sqrtf(rf(&r))*sunr*2,f=6.2831853f*rf(&r);V d=nr(ad(sun,ad(ml(a,cosf(f)*u),ml(b,sinf(f)*u))));V pp=ad(p,v((rf(&r)-.5f)*.3f,(rf(&r)-.5f)*.5f,(rf(&r)-.5f)*.3f));float t;Pl*q;if(!iz(pp,d,1e3,1,&t,&q))sv+=1;}
 o[0]=U.x;o[1]=U.y;o[2]=U.z;o[3]=D.x;o[4]=D.y;o[5]=D.z;o[6]=kap?0:sv/24;o[7]=1;}
static void*is(void*a){for(;;){pthread_mutex_lock(&mt);int i=sira++;pthread_mutex_unlock(&mt);if(i>=nf)break;yuz(&fc[i],i);if(i%800==0)fprintf(stderr,"\r%d/%d",i,nf);}for(;;){pthread_mutex_lock(&mt);int i=ssira;ssira+=64;pthread_mutex_unlock(&mt);if(i>=ns)break;for(int k=i;k<i+64&&k<ns;k++)sond(k);}return 0;}
static int cmp(const void*a,const void*b){Fc*x=(Fc*)a,*y=(Fc*)b;return y->nw*y->nh-x->nw*x->nh;}
int main(int c,char**a){FILE*f=fopen(a[1],"rb");fseek(f,0,2);long sz=ftell(f);rewind(f);float*d=malloc(sz);if(fread(d,1,sz,f)!=sz)return 1;fclose(f);if(c>3){SPP=atoi(a[3]);SDIR=SPP<24?SPP:24;}
 float*p=d;nb=*p++;nf=*p++;W=*p++;H=*p++;ns=*p++;
 #define RV(q) q=v(p[0],p[1],p[2]);p+=3;
 RV(sun)sun=nr(sun);RV(sunc)sunr=*p++*3.14159f/180;RV(zen)RV(ufk)RV(yerr)kap=*p++;
 br=malloc(nb*sizeof(Br));for(int i=0;i<nb;i++){Br*b=&br[i];RV(b->a)RV(b->b)b->np=*p++;b->p=malloc(b->np*sizeof(Pl));for(int k=0;k<b->np;k++){RV(b->p[k].n)b->p[k].d=*p++;RV(b->p[k].alb)RV(b->p[k].e)}}
 fc=calloc(nf,sizeof(Fc));lm=malloc(nf*sizeof(void*));lcdf=malloc(nf*4);lA=malloc(nf*4);lC=malloc(nf*sizeof(V));for(int i=0;i<nf;i++){Fc*q=&fc[i];q->px=*p++;q->py=*p++;q->nw=*p++;q->nh=*p++;RV(q->P)RV(q->T)RV(q->B)RV(q->n)RV(q->eg)RV(q->e)q->np=*p++;for(int k=0;k<q->np*2;k++)if(k<24)q->st[k]=*p++;else p++;if(q->np>12)q->np=12;}
 qsort(fc,nf,sizeof(Fc),cmp);for(int i=0;i<nf;i++){Fc*q=&fc[i];if(q->e.x+q->e.y+q->e.z>0){V z=cr(q->T,q->B);lA[nl]=sqrtf(dt(z,z));lC[nl]=ad(q->P,ml(ad(q->T,q->B),.5f));ltop+=(q->e.x+q->e.y+q->e.z)*lA[nl];lcdf[nl]=ltop;lm[nl++]=q;}}
 sonda=malloc(ns*sizeof(V)+1);for(int i=0;i<ns;i++){RV(sonda[i])}
 ix=malloc(nb*4);for(int i=0;i<nb;i++)ix[i]=i;nd=malloc(nb*2*sizeof(Nd)+sizeof(Nd));kur(0,nb);
 out=calloc(W*H*3,4);gec=calloc(W*H,1);sout=calloc(ns*8+1,4);pthread_t t[8];int T=2;for(int i=0;i<T;i++)pthread_create(&t[i],0,is,0);for(int i=0;i<T;i++)pthread_join(t[i],0);
 f=fopen(a[2],"wb");int h[3]={W,H,ns};fwrite(h,4,3,f);fwrite(out,4,W*H*3,f);fwrite(sout,4,ns*8,f);fclose(f);fprintf(stderr,"\rtamam %d lamba %d düğüm\n",nl,nn);return 0;}
