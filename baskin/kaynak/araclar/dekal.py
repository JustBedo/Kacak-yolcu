# Dekal atlası ve gökyüzü dokuları
import numpy as np, json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import importlib.util,sys
from scipy import ndimage as nd
F='cikti/font/'
class Yz:
    # latin + latin-ext yazı tipini harf harf birleştir
    def __init__(s,ad,b): s.a=ImageFont.truetype(F+ad+'.ttf',b);s.e=ImageFont.truetype(F+ad+'-ext.ttf',b)
    def f(s,c): return s.e if c in 'ĞŞİğş' else s.a
    def gen(s,t): return sum(s.f(c).getlength(c) for c in t)
    def yaz(s,d,x,y,t,fill,ara=0):
        for c in t: d.text((x,y),c,font=s.f(c),fill=fill,anchor='ls');x+=s.f(c).getlength(c)+ara
r=np.random.RandomState(7);P={}
def gur(w,h,f,s,okt=4):
    q=np.random.RandomState(s);o=np.zeros((h,w))
    for i in range(okt): k=max(2,int(f*2**i));a=q.normal(size=(max(2,int(k*h/w))+2,k+2));o+=.55**i*np.array(Image.fromarray(a.astype(np.float32)).resize((w,h),Image.BICUBIC))
    return (o-o.mean())/o.std()
def asin(im,s,g=.55,es=0.4):
    a=np.array(im).astype(float);w,h=im.size;n=gur(w,h,9,s,5);m=np.clip((n+1.6-es)*1.6,0,1)*(1-g)+g*np.clip((n+2.4)*2,0,1);a[...,3]*=np.clip(m,0,1);return Image.fromarray(a.astype(np.uint8))
def yeni(w,h): im=Image.new('RGBA',(w,h),(0,0,0,0));return im,ImageDraw.Draw(im)
def harf(t,ren):
    im,d=yeni(256,256);d.ellipse((6,6,250,250),outline=ren,width=16);f=Yz('sten',190);f.yaz(d,128-f.gen(t)/2,196,t,ren);return asin(im,ord(t[0]),.5)
KR=(186,44,30,255);MV=(28,66,104,255)
P['A']=harf('A',KR);P['B']=harf('B',MV)
def ok(t,ren,sol):
    im,d=yeni(300,200);f=Yz('sten',150);x=170 if sol else 30;f.yaz(d,x,152,t,ren)
    s=-1 if sol else 1;ox=20 if sol else 280;p=[(ox,100),(ox-s*52,52),(ox-s*52,82),(ox-s*118,82),(ox-s*118,118),(ox-s*52,118),(ox-s*52,148)];d.polygon(p,fill=ren);return asin(im,ord(t)+sol,.5)
P['okA']=ok('A',KR,0);P['okA2']=ok('A',KR,1);P['okB']=ok('B',MV,0);P['okB2']=ok('B',MV,1)
def kilim(s,pal):
    w,h=240,384;q=np.random.RandomState(s);c=np.zeros((h//6,w//6),int);H,WW=c.shape;c[:]=0
    for y in range(H):
        for x in range(WW):
            u=abs(x-WW/2+.5);v=y%22-10.5;d=u/1.55+abs(v)
            c[y,x]=[1,2,3,0,4,1,2,0][int(d//2)%8] if u<14 else ([4,1][int((u+abs(v))//2)%2] if u<17 else 2)
            if y<3 or y>=H-3: c[y,x]=2 if (x//2+y)%2 else 4
    im=np.array(pal,float)[c];im=np.repeat(np.repeat(im,6,0),6,1);n=gur(w,h,40,s,3);yy=np.arange(h)[:,None];im*=(1+n*.05+((yy%3)==0)*-.10)[...,None];a=np.full((h,w,1),255.);a[:0]=0
    sac=(np.arange(w)%6<3)[None,:];a[:8]*=sac[...,None];a[-8:]*=sac[...,None];return Image.fromarray(np.concatenate([np.clip(im,0,255),a],-1).astype(np.uint8))
P['kilim1']=kilim(1,[(150,38,30),(232,214,176),(26,40,66),(200,120,40),(90,28,30)]);P['kilim2']=kilim(2,[(30,70,84),(230,206,160),(140,42,34),(214,150,60),(20,36,48)]);P['kilim3']=kilim(3,[(176,98,36),(236,220,186),(120,34,30),(40,72,70),(60,34,28)])
def tab(t,ar,on,w=416,h=112,ad='saira7'):
    im,d=yeni(w,h);d.rounded_rectangle((0,0,w-1,h-1),10,fill=ar);d.rounded_rectangle((7,7,w-8,h-8),6,outline=on,width=3);f=Yz(ad,int(h*.62))
    k=min(1,(w-50)/f.gen(t));f=Yz(ad,int(h*.62*k));f.yaz(d,w/2-f.gen(t)/2,h*.5+h*.62*k*.36,t,on);return asin(im,len(t)*7+w,.86)
P['kahve']=tab('KIRAATHANE',(64,40,26,255),(240,214,160,255));P['bakkal']=tab('BAKKAL',(170,44,34,255),(255,240,214,255));P['halici']=tab('HALICI NURİ',(28,64,74,255),(240,214,160,255));P['berber']=tab('BERBER',(238,232,218,255),(40,60,110,255),300)
def afis(s,ar,on,u,bas):
    im,d=yeni(192,264);d.rectangle((0,0,191,263),fill=ar);f=Yz('sten',44);f.yaz(d,96-f.gen(bas)/2,54,bas,on)
    for i in range(5): d.ellipse((96-20-i*14,150-20-i*14,96+20+i*14,150+20+i*14),outline=on if i%2 else u,width=7)
    f2=Yz('saira7',24);t='YAZ KONSERİ' if s==1 else 'PAZAR GÜNÜ';f2.yaz(d,96-f2.gen(t)/2,246,t,on);im=im.rotate(0);a=np.array(im);n=gur(192,264,5,s,4);a[...,3]=np.where(n>2.0,0,235);return Image.fromarray(a)
P['afis1']=afis(1,(226,178,70,255),(120,30,26,255),(40,60,80,255),'MEYDAN');P['afis2']=afis(2,(214,222,214,255),(26,60,90,255),(190,60,40,255),'PANAYIR')
def leke(s): 
    w=h=256;n=gur(w,h,5,s,5);y,x=np.mgrid[0:h,0:w]/256.;e=np.clip(np.minimum.reduce([x,1-x,y*1.6,1-y])*5,0,1);ak=gur(w,8,30,s+1,3)[:1];a=np.clip(n*.4+ak*.35+.1,0,1)*e*np.clip(1.15-y,0,1);im=np.zeros((h,w,4));im[...,:3]=(58,46,34);im[...,3]=a*170;return Image.fromarray(im.astype(np.uint8))
P['leke1']=leke(5);P['leke2']=leke(15)
def catlak(s):
    im,d=yeni(256,256);q=np.random.RandomState(s)
    def dal(x,y,a,g,n):
        for i in range(n):
            a+=q.normal()*.35;x2=x+math.cos(a)*10;y2=y+math.sin(a)*10;d.line((x,y,x2,y2),fill=(34,26,18,220),width=max(1,int(g)));x,y=x2,y2
            if q.rand()<.13 and g>1: dal(x,y,a+q.choice([-1,1])*.9,g*.6,n//2)
            if not(8<x<248 and 8<y<248): return
    dal(20,128,0,3.2,26);return im.filter(ImageFilter.GaussianBlur(.6))
P['catlak']=catlak(4)
def serit(a,b,w=512,h=64,g=32):
    im,d=yeni(w,h)
    d.rectangle((0,0,w,h),fill=b)
    for x in range(-h,w+h,g*2): d.polygon([(x,h),(x+g,h),(x+g+h,0),(x+h,0)],fill=a)
    return asin(im,w+g,.7)
P['serit']=serit((26,26,26,255),(236,180,30,255));P['cizgi']=asin((lambda q:(q[1].rectangle((0,0,255,31),fill=(236,232,220,255)),q[0])[1])(yeni(256,32)),91,.45);P['sari']=asin((lambda q:(q[1].rectangle((0,0,255,31),fill=(232,176,30,255)),q[0])[1])(yeni(256,32)),92,.6)
def no(t,w=360,h=96):
    im,d=yeni(w,h);f=Yz('sten',80);k=min(1,(w-10)/f.gen(t));f=Yz('sten',int(80*k));f.yaz(d,w/2-f.gen(t)/2,h*.82,t,(240,238,230,255));return asin(im,sum(map(ord,t)),.6)
for i,t in enumerate(['BKN 4471','LMN 0235','KRD 8812','EGE 6190','DNZ']): P[f'no{i+1}']=no(t)
for t,k in [('1','n1'),('2','n2'),('3','n3'),('4','n4')]: P[k]=no(t,96,96)
def levha(t,ar,on,w=512,h=96,sem=None):
    im,d=yeni(w,h);d.rectangle((0,0,w-1,h-1),fill=ar);f=Yz('saira7',54);x=26
    if sem: d.ellipse((18,16,82,80),fill=on);g=Yz('sten',54);g.yaz(d,50-g.gen(sem)/2,67,sem,ar);x=104
    k=min(1,(w-x-16)/f.gen(t));f=Yz('saira7',int(54*k));f.yaz(d,x,h*.5+54*k*.36,t,on);return im
P['met_ad']=levha('KARAKÖPRÜ',(24,52,104,255),(255,255,255,255),640,96,'M');P['met_cikis']=levha('ÇIKIŞ',(24,120,74,255),(255,255,255,255),300);P['met_bilet']=levha('BİLET',(214,150,30,255),(30,26,18,255),300);P['met_peron']=levha('PERON 1-2',(24,52,104,255),(255,255,255,255),420);P['met_tren']=levha('TEKNİK BÖLÜM',(180,40,34,255),(255,255,255,255),420)
P['pano1']=tab('SONA KALAN ISMARLAR',(238,226,192,255),(178,38,32,255),1000,190);P['depo']=levha('DEPO 7',(236,232,220,255),(34,38,42,255),340);P['gumruk']=levha('GÜMRÜK SAHASI',(24,60,92,255),(255,255,255,255),540);P['girilmez']=levha('GİRİLMEZ',(190,40,34,255),(255,255,255,255),340)
def cini():
    n=512;im=Image.new('RGBA',(n,n),(238,240,234,255));d=ImageDraw.Draw(im);KB=(24,60,140,255);TQ=(32,150,160,255);KZ=(196,52,36,255);AC=(120,170,205,255)
    def yaprak(cx,cy,a,u,g,f,k=None):
        p=[]
        for t in np.linspace(0,1,24): p.append((t*u,math.sin(math.pi*t**.8)*g))
        for t in np.linspace(1,0,24): p.append((t*u,-math.sin(math.pi*t**.8)*g))
        d.polygon([(cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)) for x,y in p],fill=f,outline=k,width=3 if k else 0)
    def rozet(cx,cy,o=1):
        for i in range(8): yaprak(cx,cy,i*math.pi/4+math.pi/8,150*o,26*o,TQ)
        for i in range(8): yaprak(cx,cy,i*math.pi/4,128*o,30*o,KB,(238,240,234,255))
        for i in range(8): yaprak(cx,cy,i*math.pi/4,74*o,13*o,AC)
        for i in range(8): a=i*math.pi/4+math.pi/8;x,y=cx+math.cos(a)*92*o,cy+math.sin(a)*92*o;q=11*o;d.ellipse((x-q,y-q,x+q,y+q),fill=KZ)
        q=24*o;d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=KZ);q=11*o;d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=(238,240,234,255))
    rozet(256,256);[rozet(x,y,.86) for x in(0,512) for y in(0,512)]
    for x,y,a in((256,0,math.pi/2),(256,512,-math.pi/2),(0,256,0),(512,256,math.pi)):
        for s in(-1,1): yaprak(x,y,a+s*.5,84,15,TQ)
        yaprak(x,y,a,96,20,KZ,KB)
    for k in range(0,513,128): d.line((k,0,k,512),fill=(170,176,172,255),width=2);d.line((0,k,512,k),fill=(170,176,172,255),width=2)
    return im.resize((256,256),Image.LANCZOS)
P['cini']=cini()
def hedefyeri(ren):
    im,d=yeni(256,256)
    for a in range(0,360,30): d.arc((8,8,248,248),a,a+20,fill=ren,width=9)
    return asin(im,int(ren[0]),.55)
P['halka']=hedefyeri((230,226,210,255))
# ---- yeni haritaların levhaları ve süsleri
def guvercin():
    w,h=320,256;im,d=yeni(w,h);d.rounded_rectangle((4,4,w-5,h-5),10,fill=(226,206,176,150))
    for i in range(6):
        for j in range(4):
            x=20+i*48;y=16+j*60;d.rounded_rectangle((x-5,y-5,x+39,y+49),18,fill=(238,226,204,235));d.rounded_rectangle((x,y,x+34,y+46),17,fill=(44,30,20,255));d.rectangle((x,y+24,x+34,y+46),fill=(44,30,20,255));d.rectangle((x,y+42,x+34,y+46),fill=(120,88,58,255))
            if (i*7+j*3)%5==0: d.ellipse((x+8,y+22,x+27,y+42),fill=(196,196,202,255));d.ellipse((x+19,y+14,x+31,y+26),fill=(166,170,182,255))
    return asin(im,41,.72)
P['guvercinlik']=guvercin()
def kpencere():
    w,h=160,208;im,d=yeni(w,h);d.rounded_rectangle((6,6,w-7,h-1),62,fill=(204,178,142,190));d.rounded_rectangle((22,24,w-23,h-14),50,fill=(30,20,14,255));d.rectangle((22,110,w-23,h-14),fill=(30,20,14,255));d.rectangle((14,h-18,w-15,h-6),fill=(222,200,166,255));d.rectangle((w/2-3,30,w/2+3,h-16),fill=(92,62,38,255));d.rectangle((24,104,w-25,110),fill=(92,62,38,255));return asin(im,23,.85)
P['kpencere']=kpencere()
def kkapi():
    w,h=208,336;im,d=yeni(w,h);d.rounded_rectangle((4,4,w-5,h-1),84,fill=(206,182,148,215));d.rectangle((4,170,w-5,h-1),fill=(206,182,148,215));d.rounded_rectangle((22,24,w-23,h-1),70,fill=(96,58,32,255));d.rectangle((22,150,w-23,h-1),fill=(96,58,32,255))
    for x in range(22,w-23,27): d.line((x,40,x,h),fill=(58,34,18,255),width=4)
    for y in(96,190,284): d.rectangle((22,y,w-23,y+13),fill=(50,44,40,255));[d.ellipse((x-4,y+2,x+5,y+11),fill=(150,142,130,255)) for x in range(36,w-30,27)]
    d.ellipse((w-66,206,w-46,226),outline=(168,156,132,255),width=5);return asin(im,29,.9)
P['kkapi']=kkapi()
def bezeme():
    w,h=640,104;im,d=yeni(w,h);r1=(158,58,34,255);d.rectangle((0,8,w,16),fill=r1);d.rectangle((0,h-16,w,h-8),fill=r1)
    for i in range(10):
        x=i*64;d.polygon([(x,h/2),(x+32,24),(x+64,h/2),(x+32,h-24)],outline=r1,width=6);d.ellipse((x+22,h/2-10,x+42,h/2+10),fill=(196,140,52,255));d.line((x,24,x,h-24),fill=r1,width=5)
    return asin(im,37,.6)
P['bezeme']=bezeme()
def simge(t,ar,on,cizer,w=560,h=128):
    im=levha(t,ar,on,w,h) if t else yeni(w,h)[0];d=ImageDraw.Draw(im);cizer(d,w,h);return im
P['insaat']=tab('İNŞAAT ALANI',(236,180,30,255),(26,26,26,255),560,120);P['baret']=levha('BARET TAK',(28,86,160,255),(255,255,255,255),420);P['kat41']=levha('KAT 41',(34,38,42,255),(240,240,232,255),320);P['dusme']=levha('DİKKAT, DÜŞERSİN',(236,180,30,255),(26,26,26,255),560)
P['cayevi']=tab('YAYLA ÇAY EVİ',(70,44,26,255),(244,226,180,255),520,118);P['degirmen']=tab('DEĞİRMEN',(70,44,26,255),(244,226,180,255),420,112)
P['santral']=levha('DEREBOYU SANTRALİ',(26,70,92,255),(255,255,255,255),760,112);P['kumanda']=levha('KUMANDA ODASI',(236,232,220,255),(34,38,42,255),480)
for i in(1,2,3): P[f'turbin{i}']=levha(f'TÜRBİN {i}',(236,232,220,255),(34,38,42,255),380)
def gerilim():
    im,d=yeni(224,208);d.polygon([(112,6),(218,200),(6,200)],fill=(236,180,30,255),outline=(20,20,20,255),width=10);d.polygon([(124,58),(84,132),(110,132),(94,184),(142,112),(114,112)],fill=(20,20,20,255));return asin(im,51,.86)
P['gerilim']=gerilim()
P['hamam']=tab('KURNALI HAMAM',(24,60,74,255),(244,226,180,255),600,118);P['soyunmalik']=levha('SOYUNMALIK',(24,60,74,255),(255,255,255,255),440);P['kulhan']=levha('KÜLHAN',(150,60,30,255),(255,255,255,255),340)
def sancak(ar,on,s):
    w,h=168,440;im,d=yeni(w,h);d.polygon([(0,0),(w,0),(w,h-60),(w/2,h),(0,h-60)],fill=ar);d.line([(10,8),(10,h-66),(w/2,h-14),(w-10,h-66),(w-10,8)],fill=on,width=6)
    for i in range(3): y=110+i*58;d.polygon([(w/2,y),(w/2+48,y+44),(w/2+48,y+66),(w/2,y+24),(w/2-48,y+66),(w/2-48,y+44)],fill=on)
    n=gur(w,h,5,s,4);a=np.array(im).astype(float);x=np.arange(w)[None,:];a[...,:3]*=(1+.10*np.sin(x/w*9)+n*.03)[...,None];return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
P['sancakA']=sancak((206,104,36,255),(250,232,200,255),61);P['sancakS']=sancak((44,104,160,255),(232,240,246,255),62)
P['graf1']=(lambda q:(lambda f:(f.yaz(q[1],14,118,'BASKIN',(226,74,44,255)),asin(q[0],77,.62))[1])(Yz('sten',128)))(yeni(620,144))
P['kale_l']=tab('ORTA KALE',(64,40,26,255),(240,214,160,255),420,112)
# mermi izi, patlama izi, gölge
def iz(s,ren):
    n=64;y,x=np.mgrid[0:n,0:n]-31.5;d=np.hypot(x,y);t=np.arctan2(y,x);q=np.random.RandomState(s);w=sum(q.rand()*np.sin(t*k+q.rand()*6) for k in(3,5,8,13))*1.6;a=np.clip((17+w-d)/6,0,1)*.62;ic=np.clip((7.5+w*.5-d)/2,0,1);im=np.zeros((n,n,4));im[...,:3]=np.array(ren)[None,None]*(1-ic[...,None])+np.array([14,12,11])*ic[...,None];im[...,3]=np.maximum(a,ic*.95)*255;return Image.fromarray(im.astype(np.uint8))
P['iz_tas']=iz(1,(120,112,100));P['iz_metal']=iz(2,(210,212,214));P['iz_ahsap']=iz(3,(196,160,110))
def yanik():
    n=256;y,x=np.mgrid[0:n,0:n]-127.5;d=np.hypot(x,y)/128;t=np.arctan2(y,x);q=np.random.RandomState(9);w=sum(q.rand()*np.sin(t*k+q.rand()*6) for k in(5,9,14,23,31))*.09;a=np.clip((.86+w-d)*1.7,0,1)*.85;im=np.zeros((n,n,4));im[...,:3]=(16,14,12);im[...,3]=a*255;return Image.fromarray(im.astype(np.uint8))
P['yanik']=yanik()
W,X,Y,RH=2048,0,0,0;yer={};sira=sorted(P,key=lambda k:-P[k].size[1]);PD=4
for k in sira:
    w,h=P[k].size
    if X+w+PD*2>W: X=0;Y+=RH;RH=0
    yer[k]=(X+PD,Y+PD,w,h);X+=w+PD*2;RH=max(RH,h+PD*2)
Hh=math.ceil((Y+RH)/4)*4;at=np.zeros((Hh,W,4),np.uint8)
for k in sira:
    x,y,w,h=yer[k];a=np.pad(np.array(P[k]),((PD,PD),(PD,PD),(0,0)),mode='edge');at[y-PD:y+h+PD,x-PD:x+w+PD]=a
# saydam yerlerin rengini komşudan doldur (kenar halesi olmasın)
m=at[...,3]>8;i=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);d=at.copy();d[...,:3]=at[...,:3][tuple(i)]
im=Image.fromarray(d);im.save('varlik/dekal.webp',quality=88,method=6,exact=True);json.dump({k:[round(x/W,5),round(1-(y+h)/Hh,5),round((x+w)/W,5),round(1-y/Hh,5)] for k,(x,y,w,h) in yer.items()},open('varlik/dekal.json','w'));print('dekal',W,Hh)
bg=Image.new('RGBA',im.size,(120,120,110,255));bg.alpha_composite(im);bg.resize((1024,Hh//2)).convert('RGB').save('cikti/dekal_on.png')
# gökyüzü: eş dikdörtgen izdüşüm
def gok(ad,ust,orta,ufuk,yer_,bulut,bren,bgol,gun=None,gren=None,yildiz=0,seed=1,yog=.0):
    w,h=2048,768;v=np.linspace(1,-.35,h)[:,None]*np.pi/2;u=np.linspace(0,2*np.pi,w,endpoint=False)[None];dy=np.sin(v)*np.ones((1,w));dx=np.cos(v)*np.sin(u);dz=np.cos(v)*np.cos(u)
    t=np.clip(dy,0,1)[...,None];c=np.where(t<.22,np.array(ufuk)*(1-t/.22)+np.array(orta)*(t/.22),np.array(orta)*(1-(t-.22)/.78)+np.array(ust)*((t-.22)/.78));c=np.where(dy[...,None]<0,np.array(ufuk)*(1-np.clip(-dy[...,None]*6,0,1))+np.array(yer_)*np.clip(-dy[...,None]*6,0,1),c)
    if gun is not None:
        g=np.array(gun,float);g/=np.linalg.norm(g);d=np.clip(dx*g[0]+dy*g[1]+dz*g[2],0,1);c=c+np.array(gren)*(np.clip((d-.6)/.4,0,1)**5*.38)[...,None]+np.array(gren)*(np.clip((d-.97)/.03,0,1)**3*.5)[...,None]+np.clip((d-.9994)/.0004,0,1)[...,None]*3
    if bulut>0:
        # düzlemde bulut: ışını yüksekliğe izdüşür
        k=1/np.clip(dy+.10,.05,9);X=dx*k;Z=dz*k;N=512;q=np.random.RandomState(seed);f=np.zeros((N,N))
        for o in range(6):
            kk=np.fft.fftfreq(N)*N;ky,kx=np.meshgrid(kk,kk,indexing='ij');s=3*2**o;z=np.real(np.fft.ifft2(np.fft.fft2(q.normal(size=(N,N)))*np.exp(-((np.hypot(kx,ky)-s)/(s*.5))**2)));f+=.56**o*z/z.std()
        f/=f.std();al=lambda ax,az:nd.map_coordinates(f,[((az*46)%N),((ax*46)%N)],order=1,mode='wrap')
        b=al(X,Z);b2=al(X+.05,Z+.05);a=np.clip((b-(1.0-bulut*2)+yog)*.75,0,1)*np.clip(dy*7,0,1);sh=np.clip(.6+(b-b2)*1.1-a*.25,0,1)[...,None];bc=np.array(bgol)*(1-sh)+np.array(bren)*sh;c=c*(1-a[...,None]*.92)+bc*a[...,None]*.92
    if yildiz: q=np.random.RandomState(3);n=yildiz;yy=(q.rand(n)**1.3*h*.66).astype(int);xx=q.randint(0,w,n);c[yy,xx]+=(q.rand(n)**3*.9)[:,None]
    c+=np.random.RandomState(1).normal(size=(h,w,1))*.004;Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(f'varlik/g_{ad}.webp',quality=86,method=6)
gok('gunduz',(.20,.38,.70),(.42,.60,.84),(.86,.86,.82),(.62,.56,.46),.34,(1,.985,.95),(.70,.72,.78),(-.52,.66,.42),(1,.9,.7),seed=4)
gok('aksam',(.20,.27,.46),(.62,.50,.52),(1.0,.70,.42),(.32,.27,.26),.42,(1,.76,.52),(.42,.36,.46),(.80,.36,-.44),(1,.62,.28),seed=9)
gok('gece',(.016,.024,.058),(.045,.062,.125),(.20,.17,.25),(.05,.05,.08),.26,(.16,.15,.22),(.045,.05,.09),yildiz=1100,seed=12)
gok('safak',(.27,.42,.72),(.64,.64,.80),(1.0,.80,.62),(.66,.52,.40),.34,(1,.86,.72),(.62,.52,.62),(.72,.34,.30),(1,.72,.42),seed=21)
gok('sisli',(.60,.68,.76),(.74,.79,.83),(.86,.89,.89),(.60,.66,.62),.52,(.97,.98,.98),(.66,.71,.76),(-.3,.7,.5),(.5,.5,.46),seed=27)
gok('acik',(.15,.35,.72),(.38,.60,.88),(.80,.88,.93),(.52,.60,.64),.27,(1,1,.99),(.74,.79,.86),(.46,.72,.52),(1,.95,.82),seed=33)
gok('bulutlu',(.34,.42,.52),(.52,.59,.66),(.78,.79,.78),(.42,.42,.40),.56,(.93,.92,.90),(.46,.50,.56),(.5,.55,-.4),(.8,.7,.5),seed=38)
gok('kis',(.17,.38,.76),(.44,.66,.90),(.90,.94,.97),(.86,.90,.95),.20,(1,1,1),(.78,.84,.92),(-.55,.42,-.5),(1,.92,.78),seed=44)
