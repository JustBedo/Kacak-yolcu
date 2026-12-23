# Silah kaplamaları: 12 döşenebilir desen, 4x3 atlas -> varlik/kaplama.webp
import numpy as np, sys, math
sys.argv=['x','--yok']
exec(open('araclar/doku.py').read().split("def tas(")[0])
from PIL import Image, ImageDraw
N=256;U=4;M=N*U
def tuval(r): im=Image.new('RGB',(M,M),r);return im,ImageDraw.Draw(im)
def kucult(im): return np.asarray(im.resize((N,N),Image.LANCZOS),float)/255
def dosen(d,f,*a):
    for ox in(-M,0,M):
        for oy in(-M,0,M): f(d,ox,oy,*a)
def yap(cx,cy,a,L,w):
    # yaprak: iki yay
    P=[];n=14
    for i in range(n+1): t=i/n;P.append((t*L,-math.sin(t*math.pi)**.8*w))
    for i in range(n,-1,-1): t=i/n;P.append((t*L,math.sin(t*math.pi)**.8*w))
    c,s=math.cos(a),math.sin(a);return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in P]
def cini():
    im,d=tuval((236,240,240));K=(24,70,150);T=(20,150,160);R=(196,52,36)
    def cicek(d,ox,oy,cx,cy,q):
        cx+=ox;cy+=oy
        for i in range(8): a=i*math.pi/4+.39;d.polygon(yap(cx,cy,a,q*1.55,q*.30),fill=T);d.line([(cx,cy),(cx+math.cos(a)*q*1.3,cy+math.sin(a)*q*1.3)],fill=(236,240,240),width=6)
        for i in range(8): a=i*math.pi/4;d.polygon(yap(cx,cy,a,q,q*.34),fill=K)
        for i in range(8): a=i*math.pi/4;d.polygon(yap(cx+math.cos(a)*q*.3,cy+math.sin(a)*q*.3,a,q*.5,q*.13),fill=(150,190,230))
        d.ellipse((cx-q*.32,cy-q*.32,cx+q*.32,cy+q*.32),fill=R);d.ellipse((cx-q*.13,cy-q*.13,cx+q*.13,cy+q*.13),fill=(240,200,90))
    def lale(d,ox,oy,cx,cy,a,q):
        cx+=ox;cy+=oy
        for k in(-.42,.42,0): d.polygon(yap(cx,cy,a+k,q,q*.2),fill=R if k else (220,84,54))
        d.polygon(yap(cx,cy,a+math.pi+.5,q*1.1,q*.12),fill=T);d.polygon(yap(cx,cy,a+math.pi-.5,q*1.1,q*.12),fill=T)
    dosen(d,cicek,M/2,M/2,M*.21);dosen(d,cicek,0,0,M*.21)
    for x,y,a in((M/2,0,math.pi/2),(M/2,M,-math.pi/2),(0,M/2,0),(M,M/2,math.pi)): lale(d,0,0,x,y,a,M*.17)
    return kucult(im)
def kilim():
    im,d=tuval((140,30,26));C=[(28,36,66),(226,200,150),(206,104,34),(140,30,26),(30,84,86)];b=M//32
    for y in range(32):
        for x in range(32):
            u=abs((x%16)-7.5)+abs((y%16)-7.5);v=abs(((x+8)%16)-7.5)+abs(((y+8)%16)-7.5);k=None
            if u<2: k=C[1]
            elif u<4: k=C[2]
            elif u<5: k=C[0]
            elif u<7: k=C[4] if y%16<8 else C[0]
            elif v<2: k=C[2]
            elif v<4: k=C[1]
            elif v<5: k=C[0]
            if k: d.rectangle((x*b,y*b,x*b+b-1,y*b+b-1),fill=k)
    c=kucult(im);y,x=np.mgrid[0:N,0:N];return c*(1+.10*np.sin(x*math.pi/2)*np.where(y%4<2,1,-1)[...])[...,None]
def ebru():
    n=N;y,x=np.mgrid[0:n,0:n]/n;a=gur(n,2,31,3,.5);b=gur(n,2,32,3,.5);f=(np.sin((x*3+a*.22)*2*np.pi)+np.sin((y*4+b*.22+a*.1)*2*np.pi)*.8+gur(n,3,33,2)*.5);t=np.sin(f*3.4)
    P=np.array([[18,60,84],[30,120,130],[232,222,200],[214,96,66],[120,34,50]])/255.;q=np.clip((t*.5+.5)*4,0,3.999);i=q.astype(int);u=np.clip((q-i-.5)*6+.5,0,1)[...,None];return P[i]*(1-u)+P[i+1]*u
def kamu(R,seed,b):
    k=N//b;r=[nd.zoom(gur(k,f,seed+i,3,.6),b,order=0) for i,f in enumerate((3,4,6))];c=np.zeros((N,N,3))+np.array(R[0])/255
    for a,h,q in zip(r,(.15,.55,1.05),R[1:]): c[a>h]=np.array(q)/255
    return c
def deniz():
    n=N;a=gur(n,2,51,4,.5);h=a*3.2;c=renkle(.5+a*.22,[.03,.09,.20],[.08,.34,.44]);l=np.abs(h-np.round(h));gy,gx=np.gradient(h);w=l/np.maximum(np.hypot(gx,gy),1e-3);k=np.clip(1.5-w,0,1)*np.where(np.round(h)%3==0,1,.45);return c*(1-k[...,None])+np.array([.55,.90,.88])*k[...,None]
def nar():
    im,d=tuval((70,10,20));q=M/8
    for sr in range(-1,18):
        for st in range(-1,10):
            cx=st*q+(sr%2)*q/2;cy=(17-sr)*q/2
            t=.5+.5*math.sin(st*2.1+sr*1.3);R=(int(120+80*t),int(16+26*t),int(30+16*t));d.ellipse((cx-q*.56,cy-q*.62,cx+q*.56,cy+q*.62),fill=(44,6,12));d.ellipse((cx-q*.48,cy-q*.54,cx+q*.48,cy+q*.54),fill=R);d.ellipse((cx-q*.2,cy+q*.12,cx+q*.02,cy+q*.36),fill=tuple(min(255,v+50) for v in R))
    return kucult(im)
def altin():
    im,d=tuval((172,122,40));A=(232,190,92);B=(96,60,14)
    def rumi(d,ox,oy,cx,cy,s,k):
        cx+=ox;cy+=oy;P=[]
        for i in range(60): t=i/59;a=k*(t*2.6*math.pi)+(.8 if k>0 else 2.3);r=s*(1-t)**.9;P.append((cx+math.cos(a)*r,cy+math.sin(a)*r))
        d.line(P,fill=B,width=26,joint='curve');d.line(P,fill=A,width=15,joint='curve')
        for i in range(4,50,7): x,y=P[i];x2,y2=P[i+1];a=math.atan2(y2-y,x2-x);d.polygon(yap(x,y,a-k*1.1,s*.40*(1-i/60),s*.11),fill=B);d.polygon(yap(x,y,a-k*1.1,s*.34*(1-i/60),s*.08),fill=A)
    for cx,cy,k in((M*.25,M*.25,1),(M*.75,M*.25,-1),(M*.25,M*.75,-1),(M*.75,M*.75,1)): dosen(d,rumi,cx,cy,M*.25,k)
    c=kucult(im);return c*(1+gur(N,40,61,2)*.03)[...,None]
def buz():
    n=N;a=gur(n,3,71,5,.6);d1,d2,i=vor(n,5,72);d3,d4,j=vor(n,11,73);c=renkle(.5+a*.16+(rs(74).rand(25)[i]-.5)*.5,[.42,.66,.82],[.90,.97,1.0]);k=np.clip(1-(d2-d1)/2.2,0,1);k2=np.clip(1-(d4-d3)/1.3,0,1)*.4;return c*(1-k[...,None]*.55)*(1-k2[...,None]*.5)+np.array([1,1,1])*np.clip(1-np.abs(d2-d1-4)/1.4,0,1)[...,None]*.35
def neon():
    im,d=tuval((16,14,30));g=M//16;r=rs(81);C=[(255,46,150),(40,230,240),(130,80,255)];dolu=set()
    for q in range(26):
        x,y=r.randint(0,16,2);c=C[q%3];yn=r.randint(0,4);P=[(x,y)]
        for s in range(r.randint(3,7)):
            dx,dy=((1,0),(0,1),(-1,0),(0,-1))[yn];L=r.randint(1,4);x+=dx*L;y+=dy*L;P.append((x,y));yn=(yn+(1 if r.rand()<.5 else 3))%4
        for ox in(-16,0,16):
            for oy in(-16,0,16): Q=[((a+ox+.5)*g,(b+oy+.5)*g) for a,b in P];d.line(Q,fill=tuple(v//4 for v in c),width=30,joint='curve');d.line(Q,fill=c,width=11,joint='curve');[d.ellipse((a-14,b-14,a+14,b+14),fill=c) for a,b in(Q[0],Q[-1])]
    return kucult(im)
def gece():
    n=N;y,x=np.mgrid[0:n,0:n]/n;a=gur(n,2,91,5,.6);c=renkle(.45+a*.2,[.02,.03,.10],[.16,.12,.34]);im=Image.new('L',(M,M),0);d=ImageDraw.Draw(im);r=rs(92);P=[tuple(r.rand(2)*M) for _ in range(20)]
    for q in range(150): X,Y=r.rand(2)*M;s=r.uniform(2,7);d.ellipse((X-s,Y-s,X+s,Y+s),fill=int(r.uniform(120,255)))
    for i in range(0,18,3): d.line([P[i],P[i+1],P[i+2]],fill=90,width=5)
    for X,Y in P:
        s=22
        for k in range(4): b=k*math.pi/4;L=s*(1 if k%2==0 else .5);d.line([(X-math.cos(b)*L,Y-math.sin(b)*L),(X+math.cos(b)*L,Y+math.sin(b)*L)],fill=255,width=7)
    X,Y,s=M*.68,M*.32,M*.10;d.ellipse((X-s,Y-s,X+s,Y+s),fill=255);d.ellipse((X-s*.55,Y-s*.95,X+s*1.25,Y+s*.85),fill=0);k=np.asarray(im.resize((N,N),Image.LANCZOS),float)/255;return c*(1-k[...,None])+np.array([1,.94,.74])*k[...,None]
def bakir():
    n=N;d1,d2,i=vor(n,16,95,.7);h=blur(np.sqrt(np.clip(1-(d1/11)**2,0,1)),.8);c=renkle(.5+gur(n,3,96,4)*.14,[.52,.24,.13],[.88,.50,.30]);p=np.clip((gur(n,4,97,5,.6)-1.0)*1.3,0,1);c=c*np.clip(isikla(h,5),.55,1.5)[...,None];return c*(1-p[...,None]*.7)+np.array([.26,.56,.48])*p[...,None]*.7
D=[cini(),kilim(),ebru(),kamu([(206,180,132),(176,142,94),(120,92,58),(74,60,42)],41,8),kamu([(108,118,72),(72,84,48),(46,52,34),(150,140,96)],45,4),deniz(),nar(),altin(),buz(),neon(),gece(),bakir()]
at=np.zeros((N*3,N*4,3))
for i,c in enumerate(D): at[i//4*N:i//4*N+N,i%4*N:i%4*N+N]=np.clip(c,0,1)
Image.fromarray((at*255).astype(np.uint8)).save('varlik/kaplama.webp',quality=88,method=6);Image.fromarray((at*255).astype(np.uint8)).save('cikti/kaplama.jpg',quality=88)
