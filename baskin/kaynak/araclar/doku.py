# Dokuları üretir (hepsi kenardan kenara döşenir). python3 araclar/doku.py
import numpy as np, json, re, sys
from PIL import Image
from scipy import ndimage as nd
rs=np.random.RandomState
MAL={}
for m in re.finditer(r"(\w+):\s*\{ s: ([\d.]+), c: \[(\d+), (\d+), (\d+)\]",open('src/malzeme.js').read()): MAL[m[1]]=(float(m[2]),np.array([int(m[3]),int(m[4]),int(m[5])],float)/255)
W='wrap'
def blur(a,s): return nd.gaussian_filter(a,s,mode=W)
def gur(n,f,seed,okt=5,kal=0.5,ax=(1,1)):
    # FFT tabanlı periyodik gürültü: f = temel frekans (döşeme başına)
    r=rs(seed);out=np.zeros((n,n));amp=1
    for o in range(okt):
        g=r.normal(size=(n,n));F=np.fft.fft2(g);k=np.fft.fftfreq(n)*n;ky,kx=np.meshgrid(k,k,indexing='ij')
        q=np.hypot(kx/ax[0],ky/ax[1]);c=f*2**o;F*=np.exp(-((q-c)/(c*0.45))**2);x=np.real(np.fft.ifft2(F));out+=amp*x/(x.std()+1e-9);amp*=kal
    return out/out.std()
def nrm(a): a=a-a.min();return a/(a.max()+1e-9)
def vor(n,k,seed,titre=0.9):
    r=rs(seed);g=k;p=(np.stack(np.meshgrid(np.arange(g),np.arange(g),indexing='ij'),-1)+0.5+(r.rand(g,g,2)-.5)*titre).reshape(-1,2)*(n/g)
    from scipy.spatial import cKDTree
    q=np.concatenate([p+[a*n,b*n] for a in(-1,0,1) for b in(-1,0,1)]);t=cKDTree(q);y,x=np.mgrid[0:n,0:n];d,i=t.query(np.stack([y.ravel(),x.ravel()],1),k=2)
    return d[:,0].reshape(n,n),d[:,1].reshape(n,n),(i[:,0]%len(p)).reshape(n,n)
def isikla(h,guc,az=(-0.55,-0.75)):
    gy=(np.roll(h,-1,0)-np.roll(h,1,0))*guc;gx=(np.roll(h,-1,1)-np.roll(h,1,1))*guc;l=1/np.sqrt(1+gx*gx+gy*gy);L=np.array([az[0],az[1],1.0]);L/=np.linalg.norm(L)
    return ((-gx*L[0]*-1*-1-gy*L[1]*-1*-1)*l+L[2]*l)/L[2]
def yaz(ad,rgb,q=84,alfa=None):
    s,c=MAL[ad];rgb=np.clip(rgb,0,None);lin=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
    for i in range(3):
        for _ in range(6): rgb[...,i]*=c[i]/np.clip(rgb[...,i],0,1).mean()
    im=Image.fromarray((np.clip(rgb,0,1)*255+0.5).astype(np.uint8));im.save(f'varlik/d_{ad}.webp',quality=q,method=6);im.resize((256,256),Image.LANCZOS).save(f'cikti/on_{ad}.png')
def renkle(g,c0,c1): g=np.clip(g,0,1)[...,None];return np.array(c0)[None,None]*(1-g)+np.array(c1)[None,None]*g
def bloklar(n,satir,seed,enaz,encok,derz,kirik=0.0,yuv=3.0):
    # sıralı taş örgü: blok kimliği + kenara uzaklık
    r=rs(seed);H=n//satir;idm=np.zeros((n,n),int);kx=np.zeros((n,n));ky=np.zeros((n,n));k=0
    for s in range(satir):
        x=r.randint(0,n);son=x+n;y0=s*H;y1=(s+1)*H if s<satir-1 else n
        while x<son-1:
            w=int(r.uniform(enaz,encok)*n);
            if son-(x+w)<enaz*n: w=son-x
            xs=np.arange(x,x+w);idm[y0:y1,xs%n]=k;kx[y0:y1,xs%n]=np.minimum(xs-x,x+w-1-xs)[None];ky[y0:y1,xs%n]=np.minimum(np.arange(y1-y0),y1-1-np.arange(y0,y1)+0)[:,None] if False else np.minimum(np.arange(y1-y0),(y1-y0-1)-np.arange(y1-y0))[:,None];k+=1;x+=w
    return idm,kx,ky,k
def tas():
    n=1024;idm,kx,ky,k=bloklar(n,8,3,0.14,0.30,4);r=rs(5);dis=gur(n,18,8,3)*1.6;kn=np.minimum(kx,ky)+dis*0.9
    h=np.clip((kn-1.5)/5.5,0,1);h=h*h*(3-2*h);yuz=gur(n,10,1,5,.6)*.05+gur(n,60,2,3,.7)*.035;keski=gur(n,40,9,2,.6,(3.2,.6))*.03
    ton=r.uniform(-1,1,k)[idm];sar=r.uniform(0,1,k)[idm];H=h*(1+ton*.12)+yuz*h+keski*h
    c=renkle(.5+ton*.3+gur(n,3,4,4)*.13,[.66,.53,.36],[.87,.77,.60]);c*=1+(sar[...,None]-.5)*np.array([.05,-.02,-.16])
    c*=(1+gur(n,90,6,3,.8)*.035)[...,None];c=c*(.60+.40*h)[...,None];leke=np.clip(gur(n,4,7,5)*.5-.35,0,1);c*=(1-leke*.22)[...,None]
    c*=np.clip(isikla(blur(H,.8),3.4),.55,1.4)[...,None];yaz('tas',c)
def siva():
    n=1024;a=gur(n,3,11,6,.55);b=gur(n,40,12,4,.7);m=gur(n,12,14,3,.6,(2.6,.7));H=b*.03+m*.05+a*.03
    c=renkle(.5+a*.16+m*.05,[.74,.62,.46],[.92,.83,.68]);d1,d2,i=vor(n,7,15);dg=(d2-d1)+gur(n,20,16,4)*3.2;cat=np.clip(1-dg/2.2,0,1)*(gur(n,2,17,3)>.7);c*=(1-cat*.45)[...,None]
    dok=np.clip((gur(n,3,18,6,.6)-1.55)*5,0,1);c=c*(1-dok[...,None])+renkle(.5+b*.12,[.60,.48,.34],[.72,.60,.44])*dok[...,None];H-=dok*.6
    c*=np.clip(isikla(blur(H,.8),4.5),.6,1.35)[...,None];c*=(1+gur(n,150,19,2)*.02)[...,None];yaz('siva',c)
def parke():
    n=1024;idm,kx,ky,k=bloklar(n,7,23,0.12,0.24,5);r=rs(25);kn=np.minimum(kx,ky)+gur(n,14,28,4)*2.6;h=np.clip((kn-2)/8,0,1);h=h**.7
    ton=r.uniform(-1,1,k)[idm];yp=gur(n,7,21,5,.6)*.07+gur(n,70,22,3,.7)*.03;H=h*(1+ton*.1)+yp*h
    c=renkle(.5+ton*.26+gur(n,4,24,5)*.12,[.48,.41,.32],[.74,.66,.54]);top=renkle(.5+gur(n,30,26,4)*.2,[.42,.34,.24],[.60,.50,.36]);c=c*h[...,None]+top*(1-h[...,None])*.86
    c*=(1+gur(n,110,27,3,.8)*.04)[...,None];c*=np.clip(isikla(blur(H,1),3.0),.6,1.4)[...,None];yaz('parke',c)
def toprak():
    n=512;a=gur(n,3,31,7,.6);d1,d2,i=vor(n,26,32,1);tas_=np.clip(1-d1/(3+rs(33).rand(26*26)[i]*5),0,1)*(rs(34).rand(26*26)[i]>.55);H=a*.05+tas_**.6*.4+gur(n,60,35,3,.8)*.03
    c=renkle(.5+a*.15,[.58,.46,.31],[.80,.68,.50]);c=c*(1-tas_[...,None]*.5)+np.array([.62,.55,.45])*tas_[...,None]*.5;c*=np.clip(isikla(H,3.5),.6,1.4)[...,None];yaz('toprak',c)
def ahsap():
    n=512;P=8;r=rs(41);pw=n//P;y,x=np.mgrid[0:n,0:n];p=x//pw;kx=np.minimum(x%pw,pw-1-x%pw);ton=r.uniform(-1,1,P)[p]
    dam=np.zeros((n,n))
    for q in range(P): g=gur(n,5,42+q,5,.62,(5.5,.32));dam=np.where(p==q,g,dam)
    ince=gur(n,30,60,3,.7,(3.2,.16));h=np.clip(kx/2.6,0,1);c=renkle(.5+dam*.17+ince*.07+ton*.2,[.36,.24,.14],[.66,.50,.33]);c*=(.30+.70*h)[...,None]
    for q in range(P):
        for yy in (28,n-60):
            for dx in(.3,.7): cx=(q+dx)*pw;d=np.hypot(x-cx,y-yy);c*=(1-np.clip(1-(d-2)/1.2,0,1)*.6)[...,None]
    c*=np.clip(isikla(h*.6+ince*.05+dam*.05,2.6),.6,1.35)[...,None];yaz('ahsap',c)
def sandik():
    n=512;y,x=np.mgrid[0:n,0:n].astype(float);r=rs(51);b=n*.115
    gd=lambda s,ax:gur(n,5,s,5,.62,(5.5,.32) if ax else (.32,5.5));ic=(x//(n/5)).astype(int);kx=np.minimum(x%(n/5),n/5-1-x%(n/5));dik=gd(52,1);yat=gd(53,0);ton=r.uniform(-1,1,6)[np.minimum(ic,5)]
    ren=lambda g,t:renkle(.5+g*.17+t*.2,[.42,.28,.15],[.76,.57,.36]);c=ren(dik,ton);H=np.clip(kx/3,0,1)*.3;c*=(.35+.65*np.clip(kx/3,0,1))[...,None]*.80
    # çapraz
    u=(x-y)/np.sqrt(2);cap=(np.abs(u)<b*.62);kc=b*.62-np.abs(u);cd=ren(nd.rotate(np.tile(dik,(2,2)),45,reshape=False,order=1,mode='wrap')[n//2:n//2+n,n//2:n//2+n],.15);gl=np.clip(1-(np.abs(u)-b*.62)/9,0,1)*(~cap);c*=(1-gl*.5)[...,None];c=np.where(cap[...,None],cd*(.55+.45*np.clip(kc/3,0,1))[...,None],c);H=np.where(cap,.6+np.clip(kc/3,0,1)*.2,H)
    e=np.minimum.reduce([x,y,n-1-x,n-1-y]);cer=e<b;gl=np.clip(1-(e-b)/9,0,1)*(~cer);c*=(1-gl*.55)[...,None];yt=(np.minimum(y,n-1-y)<b);cf=np.where(yt[...,None],ren(yat,.3),ren(dik,-.1));ki=b-e;ko=np.minimum(np.abs(np.minimum(y,n-1-y)-b),999);c=np.where(cer[...,None],cf*(.5+.5*np.clip(np.minimum(ki,e+1.5)/3,0,1))[...,None],c)
    dik2=(np.minimum(x,n-1-x)<b)&(np.abs(np.minimum(y,n-1-y)-b)<2);c*=(1-dik2*.6)[...,None]
    for cx in(b*.5,n-b*.5):
        for cy in(b*.3,b*.7,n-b*.3,n-b*.7,n*.5-9,n*.5+9): d=np.hypot(x-cx,y-cy);c*=(1-np.clip(1-(d-3)/1.3,0,1)*.65)[...,None]
    c*=(1+gur(n,60,54,3,.7)*.03)[...,None];yaz('sandik',c,86)
def beton():
    n=1024;a=gur(n,3,61,6,.55);y,x=np.mgrid[0:n,0:n];H=a*.03+gur(n,80,62,3,.8)*.02;c=renkle(.5+a*.13+gur(n,24,63,4)*.04,[.50,.49,.465],[.68,.675,.65])
    for ax in(x,y): d=np.minimum(ax%(n//2),n//2-1-ax%(n//2));c*=(1-np.clip(1-d/2.2,0,1)*.42)[...,None];H-=np.clip(1-d/3,0,1)*.5
    for i in range(2):
        for j in range(2):
            for q in((.18,.2),(.82,.2),(.18,.8),(.82,.8)): d=np.hypot(x-(i+q[0])*n/2,y-(j+q[1])*n/2);c*=(1-np.clip(1-(d-7)/2,0,1)*.5)[...,None];H-=np.clip(1-(d-6)/3,0,1)*.5
    por=vor(n,60,64,1)[0];pm=np.clip(1-por/2.2,0,1)*(rs(65).rand(3600)[vor(n,60,64,1)[2]]>.8);c*=(1-pm*.45)[...,None];ak=np.clip(gur(n,5,66,4,.6,(3.5,.28))*.5-.4,0,1);c*=(1-ak*.2)[...,None]
    c*=np.clip(isikla(blur(H,.8),3),.65,1.3)[...,None];yaz('beton',c)
def asfalt():
    n=1024;d1,d2,i=vor(n,120,71,1);t=rs(72).rand(14400)[i];H=np.clip(1-d1/5,0,1)*.35*(.4+t)+gur(n,4,73,5)*.03;c=renkle(.35+t*.35+gur(n,3,74,6,.55)*.12,[.25,.255,.265],[.44,.445,.45])
    dg=(lambda q:(q[1]-q[0]))(vor(n,4,75))+gur(n,14,76,5)*5;cat=np.clip(1-np.abs(dg)/2.2,0,1)*(gur(n,2,77,3)>.35);c*=(1-cat*.6)[...,None];b=(rs(78).rand(14400)[i]>.86)*np.clip(1-d1/3.2,0,1);c=c*(1-b[...,None]*.55)+np.array([.62,.61,.58])*b[...,None]*.55;c*=np.clip(isikla(H,1.0),.7,1.3)[...,None];yaz('asfalt',c)
def oluklu():
    n=512;y,x=np.mgrid[0:n,0:n];p=(x/n*10)%1;h=np.clip(np.minimum(p,1-p)*2*2.6-.75,0,1);c=np.ones((n,n,3))*.80;c*=np.clip(isikla(blur(h,1.2),13,(-.8,-.25)),.42,1.32)[...,None];c*=(.80+.20*h)[...,None]
    a=gur(n,4,81,5);ak=np.clip(gur(n,6,82,5,.6,(4.5,.22))*.5-.25,0,1);c*=(1+a*.035)[...,None];c=c*(1-ak[...,None]*.30)+np.array([.46,.30,.20])*ak[...,None]*.30
    ciz=np.clip(gur(n,9,83,3,.6,(.3,7))-2.3,0,1);c*=(1+ciz*.22)[...,None];pas=np.clip((gur(n,7,84,6,.62)-1.75)*3,0,1);c=c*(1-pas[...,None]*.8)+renkle(.5+gur(n,50,85,3)*.2,[.38,.20,.12],[.58,.34,.20])*pas[...,None]*.8;yaz('oluklu',c)
def sac():
    n=512;y,x=np.mgrid[0:n,0:n];p=np.sin(x/n*16*2*np.pi);c=np.ones((n,n,3))*np.array([.60,.615,.625]);c*=(1+p*.16)[...,None];c*=(1+np.cos(x/n*16*2*np.pi)*.10)[...,None];a=gur(n,3,91,6,.58);c*=(1+a*.05)[...,None]
    for yy in(0,n//2): d=np.abs(((y-yy+n//2)%n)-n//2);c*=(1-np.clip(1-d/2.4,0,1)*.45)[...,None]
    pas=np.clip((gur(n,5,92,6,.6,(1.8,.6))-1.3)*2,0,1);c=c*(1-pas[...,None]*.6)+np.array([.46,.30,.20])*pas[...,None]*.6;yaz('sac',c)
def metal():
    n=512;a=gur(n,3,101,6,.55);c=renkle(.5+a*.12,[.44,.45,.46],[.58,.585,.59]);ciz=np.clip(gur(n,10,102,3,.6,(.25,8))-2.1,0,1)+np.clip(gur(n,10,103,3,.6,(8,.25))-2.3,0,1);c*=(1+ciz*.3)[...,None];pas=np.clip((gur(n,6,104,6,.62)-1.6)*3,0,1);c=c*(1-pas[...,None]*.6)+np.array([.40,.26,.18])*pas[...,None]*.6;yaz('metal',c)
def karolar(n,nx,ny,seed,kay,derz,yum):
    y,x=np.mgrid[0:n,0:n].astype(float);sy=n/ny;r=(y//sy).astype(int);xx=(x+(r%2)*kay*n/nx)%n;sx=n/nx;q=(xx//sx).astype(int);kx=np.minimum(xx%sx,sx-xx%sx);ky=np.minimum(y%sy,sy-y%sy);idm=r*nx+q;k=np.minimum(kx,ky);return idm,np.clip((k-derz)/yum,0,1),kx,ky
def fayans():
    n=512;idm,h,kx,ky=karolar(n,8,16,111,.5,1.0,2.2);t=rs(112).uniform(-1,1,128)[idm];c=np.ones((n,n,3))*np.array([.88,.88,.85]);c*=(1+t*.035)[...,None];c=c*h[...,None]+np.array([.70,.69,.655])*(1-h[...,None]);c*=np.clip(isikla(blur(h,1.0),1.6),.75,1.2)[...,None]
    kir=np.clip(gur(n,3,113,6,.6)*.5-.2,0,1);c*=(1-kir*np.array([.10,.13,.20])[None,None].T.reshape(1,1,3)*np.ones((n,n,1))) if False else (1-kir[...,None]*np.array([.08,.11,.17]));yaz('fayans',c,88)
def karo():
    n=512;idm,h,kx,ky=karolar(n,4,4,121,0,1.0,1.4);t=rs(122).uniform(-1,1,16)[idm];d1,d2,i=vor(n,58,123,1);u=rs(124).rand(58*58);leke=np.clip(1.25-d1/(1.6+3*rs(125).rand(58*58)[i]),0,1);c=np.ones((n,n,3))*np.array([.60,.595,.58]);c*=(1+t*.05+gur(n,3,126,5)*.04)[...,None]
    ch=np.array([[.34,.33,.32],[.80,.78,.74],[.52,.42,.34],[.62,.62,.62]])[(u*4).astype(int)][i];c=c*(1-leke[...,None]*.5)+ch*leke[...,None]*.5;c*=(.55+.45*h)[...,None];yaz('karo',c,88)
def balast():
    n=512;d1,d2,i=vor(n,30,131,1);r=rs(132);t=r.rand(900)[i];kn=np.clip((d2-d1)/7,0,1);y,x=np.mgrid[0:n,0:n];ex=(r.rand(900)[i]-.5);H=kn**.5*(.7+.5*t);c=renkle(t+gur(n,40,133,3)*.08,[.26,.245,.235],[.52,.49,.46]);c*=(.22+.78*kn**.6)[...,None];c*=np.clip(isikla(blur(H,1.0),4)+ex*.25,.45,1.5)[...,None];yaz('balast',c)
def tugla():
    n=512;idm,h,kx,ky=karolar(n,8,26 if False else 24,141,.5,1.6,2.0);r=rs(142);t=r.uniform(-1,1,200)[idm%200];g=gur(n,40,143,4,.7);c=renkle(.5+t*.3+g*.07,[.45,.24,.17],[.70,.43,.32]);c=c*h[...,None]+renkle(.5+g*.1,[.50,.47,.42],[.62,.59,.53])*(1-h[...,None]);c*=np.clip(isikla(blur(h+g*.04,.8),3.2),.5,1.4)[...,None];c*=(1+gur(n,3,144,5)*.05)[...,None];yaz('tugla',c)
def duz():
    n=256;a=gur(n,3,151,6,.55);c=np.ones((n,n,3))*.78;c*=(1+a*.03+gur(n,40,152,3,.8)*.012)[...,None];ciz=np.clip(gur(n,8,153,3,.6,(.3,6))-2.2,0,1);c*=(1-ciz*.12)[...,None];yaz('duz',c,88)
def kumas():
    n=256;y,x=np.mgrid[0:n,0:n];w=np.sin(x/n*2*np.pi*64)*np.sin(y/n*2*np.pi*64);a=gur(n,2,161,5,.6,(1.6,.6));c=np.ones((n,n,3))*.78;c*=(1+w*.05+a*.06)[...,None];yaz('kumas',c,88)
def cam():
    n=256;y,x=np.mgrid[0:n,0:n];a=gur(n,2,171,4);c=np.ones((n,n,3))*np.array([.20,.24,.27]);sr=np.clip(1-np.abs(((x+y)%n)/n-.5)*7,0,1);c*=(1+a*.10+sr*.30)[...,None];yaz('cam',c,88)
def isik(): Image.new('RGB',(8,8),(255,255,255)).save('varlik/d_isik.webp')
def kaya():
    # tüf kaya: yumuşak yüzey, belli belirsiz katmanlar, seyrek oyuklar, dikey akıntı izleri
    n=1024;y,x=np.mgrid[0:n,0:n];a=gur(n,2,201,7,.62);ka=gur(n,2,208,3,.5);sat=np.sin((y/n*7+ka*.33)*2*np.pi)*.5+np.sin((y/n*17+ka*.55)*2*np.pi)*.22;ince=gur(n,60,203,3,.8)
    ak=gur(n,9,209,4,.6,(2.6,.35));d1,d2,i=vor(n,6,204);cat=np.clip(1-((d2-d1)+gur(n,14,205,4)*5)/2.6,0,1)*0
    d3,_,j=vor(n,15,207,1);yc=rs(210).uniform(4,15,225)[j]*(rs(211).rand(225)[j]>.74);oy=np.clip(1-(d3+gur(n,20,212,3)*2.2)/np.maximum(yc,.1),0,1)*(yc>0);oy=blur(oy,1.6)
    H=a*.16+sat*.11+ince*.012+ak*.03-cat*.35-oy*.55
    c=renkle(.52+a*.14+sat*.13+ak*.05,[.70,.60,.49],[.92,.86,.77]);c*=np.array([1,1,1])+(ka*.009)[...,None]*np.array([1.2,0,-1.0]);c*=(1-cat*.30)[...,None];c*=(1-oy*.34)[...,None];c*=(1+ince*.028)[...,None];c*=np.clip(isikla(blur(H,1.3),3.6),.62,1.32)[...,None];yaz('kaya',c)
def cim():
    n=1024;r=rs(211);a=gur(n,4,212,6,.6);y,x=np.mgrid[0:n,0:n];H=np.zeros((n,n));t=np.zeros((n,n))
    for q in range(3): g=gur(n,46,213+q,3,.75,((.55,2.2),(1.6,.9),(.9,1.5))[q]);H=np.maximum(H,g*.5+.2*q*0);t+=g*.33
    c=renkle(.45+a*.13+t*.16,[.20,.30,.12],[.50,.60,.27]);sr=np.clip(gur(n,5,217,5)-.9,0,1);c=c*(1-sr[...,None]*.5)+np.array([.62,.58,.32])*sr[...,None]*.5;tp=np.clip((gur(n,6,218,5,.6)-1.55)*2,0,1);c=c*(1-tp[...,None]*.7)+np.array([.44,.34,.22])*tp[...,None]*.7
    cc=vor(n,26,219,1);ck=np.clip(1-cc[0]/3.0,0,1)*(rs(220).rand(676)[cc[2]]>.86);c=c*(1-ck[...,None])+np.array([.93,.92,.86])*ck[...,None];c*=np.clip(isikla(blur(H,.8),1.5),.5,1.5)[...,None];yaz('cim',c)
def mermer():
    n=1024;a=gur(n,2,231,6,.55);w=np.abs(gur(n,2,232,6,.62)+a*.35);dm=np.clip(1-w/.10,0,1)**1.5;w2=np.abs(gur(n,4,233,5,.6)+a*.3);dm2=np.clip(1-w2/.06,0,1)**1.5*.45;c=renkle(.5+a*.13,[.78,.76,.72],[.95,.94,.92]);c*=(1-dm*.26-dm2*.16)[...,None]*np.array([1,.985,.96])
    y,x=np.mgrid[0:n,0:n]
    for ax in(x,y): d=np.minimum(ax%(n//2),n//2-1-ax%(n//2));c*=(1-np.clip(1-d/1.8,0,1)*.38)[...,None]
    t=rs(234).uniform(-1,1,4)[(y//(n//2))*2+x//(n//2)];c*=(1+t*.035)[...,None];yaz('mermer',c,86)
def kiremit():
    n=512;y,x=np.mgrid[0:n,0:n].astype(float);sr=12;st=14;sy=n/sr;sx=n/st;r=(y//sy).astype(int);xx=(x+(r%2)*sx/2)%n;q=(xx//sx).astype(int);u=(xx%sx)/sx-.5;v=(y%sy)/sy;h=np.sqrt(np.clip(1-(u*2)**2,0,1))*(.65+.35*v);t=rs(241).uniform(-1,1,sr*st)[(r%sr)*st+q]
    c=renkle(.5+t*.28+gur(n,30,242,4,.7)*.07,[.50,.24,.15],[.80,.46,.32]);c*=(.45+.55*np.clip(h*1.4,0,1))[...,None];c*=(1-np.clip(1-v/.10,0,1)*.45)[...,None];ys=np.clip((gur(n,4,243,5,.6)-1.1)*1.4,0,1);c=c*(1-ys[...,None]*.45)+np.array([.42,.42,.28])*ys[...,None]*.45;c*=np.clip(isikla(blur(h,1.2),5,(-.7,-.5)),.5,1.45)[...,None];yaz('kiremit',c)
def yaprak():
    from PIL import ImageDraw
    n=1024;r=rs(251);im=Image.new('RGB',(n,n),(24,34,16));dr=ImageDraw.Draw(im);N=5200
    for q in range(N):
        k=q/N;x,y=r.rand(2)*n;a=r.rand()*6.283;L=r.uniform(24,44);w=L*r.uniform(.26,.38);b=.34+.66*k**1.2;t=r.rand();c=np.array([.26+.24*t,.40+.16*t,.13+.06*t])*b*(1+.25*np.cos(a-2.2));col=tuple(int(v) for v in np.clip(c*255*1.15,0,255));cs,sn=np.cos(a),np.sin(a)
        P=[(-L/2,0),(-L*.2,-w/2),(L*.15,-w*.46),(L/2,0),(L*.15,w*.46),(-L*.2,w/2)];ko=tuple(int(v*.72) for v in col)
        for ox in(-n,0,n):
            for oy in(-n,0,n):
                if not(-60<x+ox<n+60 and -60<y+oy<n+60): continue
                p=[(x+ox+u*cs-v*sn,y+oy+u*sn+v*cs) for u,v in P];dr.polygon(p,fill=col);dr.polygon([p[0],p[1],p[2],p[3]],fill=ko)
    c=np.asarray(im.resize((512,512),Image.LANCZOS),float)/255;yaz('yaprak',c)
def kar():
    n=512;a=gur(n,3,261,6,.55);b=gur(n,60,262,3,.8);c=renkle(.6+a*.13,[.84,.88,.95],[.99,.995,1.0]);c*=np.clip(isikla(a*.10+b*.012,2.6),.86,1.12)[...,None];sm=vor(n,80,263,1);p=np.clip(1-sm[0]/1.2,0,1)*(rs(264).rand(6400)[sm[2]]>.93);c=np.clip(c+p[...,None]*.06,0,1);yaz('kar',c,88)
def su():
    n=512;a=gur(n,5,271,4,.6);b=gur(n,16,272,3,.6);c=np.ones((n,n,3))*np.array([.16,.36,.40]);c*=(1+a*.07+b*.04)[...,None];yaz('su',c,86)
h=[tas,siva,parke,toprak,ahsap,sandik,beton,asfalt,oluklu,sac,metal,fayans,karo,balast,tugla,duz,kumas,cam,isik,kaya,cim,mermer,kiremit,yaprak,kar,su]
for f in h:
    if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f()
ad=[f.__name__ for f in h if f is not isik];sh=Image.new('RGB',(256*6,256*5))
for i,a in enumerate(ad): sh.paste(Image.open(f'cikti/on_{a}.png'),(i%6*256,i//6*256))
sh.save('cikti/dokular.png')
