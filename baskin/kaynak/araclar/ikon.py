# Silah ikonları (varlik/ikon.webp) ve radar görüntüleri (varlik/r_*.webp)
import sys,base64,io,subprocess,threading,http.server,functools,os,json,struct
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from playwright.sync_api import sync_playwright
IDS=subprocess.check_output(['node','-e',"import('./src/ayar.js').then(m=>console.log(m.SIL.join()))"],text=True).strip().split(',')
subprocess.run('node_modules/.bin/esbuild test/vit.js --bundle --outfile=cikti/gor.js --log-level=error',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.goto(f'http://127.0.0.1:{sv.server_port}/test/gor.html');g.wait_for_function('window.hazir');d=g.evaluate('a=>ikonlar(a)',IDS);b.close()
W,Hh=256,96;S=8;A=7
at=Image.new('RGBA',(W*S,Hh*A),(255,255,255,0))
def ekle(i,a): im=Image.new('RGBA',(W,Hh),(255,255,255,0));im.putalpha(a);at.paste(im,(i%S*W,i//S*Hh))
def ham(k): return Image.open(io.BytesIO(base64.b64decode(d[k].split(',')[1]))).convert('L').resize((W,Hh),Image.LANCZOS)
# benzer kutuların üstüne ayırt edici oyma işaretler; iki tabanca yan yana
def oy(im,f): m=Image.new('L',(W*4,Hh*4),0);f(ImageDraw.Draw(m));return Image.fromarray((np.asarray(im,float)*(1-np.asarray(m.resize((W,Hh),Image.LANCZOS),float)/255)).astype(np.uint8))
def buyut(im,k=1.35): w=int(W*k);b=im.resize((w,Hh),Image.LANCZOS);return b.crop(((w-W)//2,0,(w-W)//2+W,Hh))
YIL=[(512+(66 if q%2==0 else 26)*np.cos(q*np.pi/8),226+(66 if q%2==0 else 26)*np.sin(q*np.pi/8)) for q in range(16)]
OY={'flas':lambda d:d.polygon(YIL,fill=255),'sis':lambda d:[d.line([(442+q*7,y+np.sin(q*.62)*10) for q in range(21)],fill=255,width=15,joint='curve') for y in(180,222,264)],'yangin':lambda d:d.polygon([(512,132),(546,186),(536,204),(566,236),(552,286),(512,304),(472,286),(460,240),(490,206),(494,178)],fill=255),'yem':lambda d:[d.arc((470-r,226-r,470+r,226+r),-48,48,fill=255,width=15) for r in(26,56,86)]}
for i,k in enumerate(IDS):
    im=ham(k)
    if k in OY: im=oy(buyut(im),OY[k])
    if k=='ikiz':
        A_=np.asarray(im,float);a=np.roll(A_,-46,1);c=np.roll(A_,46,1);kn=nd.binary_dilation(c>60,iterations=4);im=Image.fromarray(np.maximum(np.where(kn,0,a),c).clip(0,255).astype(np.uint8))
    ekle(i,im)
# ek simgeler: kafa vuruşu, ölüm(düşme)
def ciz(f): im=Image.new('L',(W*4,Hh*4),0);f(ImageDraw.Draw(im));return im.resize((W,Hh),Image.LANCZOS)
def kafa(d): cx,cy=512,192;d.ellipse((cx-150,cy-150,cx+150,cy+150),outline=255,width=26);[d.line(l,fill=255,width=26) for l in((cx-185,cy,cx-100,cy),(cx+100,cy,cx+185,cy),(cx,cy-185,cx,cy-100),(cx,cy+100,cx,cy+185))];d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=255)
def dus(d): cx,cy=512,192;d.ellipse((cx-120,cy-150,cx+120,cy+70),fill=255);d.rectangle((cx-66,cy+40,cx+66,cy+140),fill=255);[d.ellipse((cx+s*56-34,cy-60,cx+s*56+34,cy+8),fill=0) for s in(-1,1)];[d.rectangle((cx-40+i*32,cy+90,cx-30+i*32,cy+140),fill=0) for i in range(3)]

def yelek(d): d.polygon([(400,40),(450,30),(470,90),(512,110),(554,90),(574,30),(624,40),(660,120),(640,190),(650,350),(374,350),(384,190),(364,120)],fill=255);[d.rectangle((400+i*78,232,464+i*78,318),fill=0) for i in range(3)];[d.rectangle((407+i*78,239,457+i*78,311),fill=255) for i in range(3)];d.line((512,120,512,215),fill=0,width=9)
def kask(d): yelek(d);d.rectangle((300,0,730,150),fill=0);d.pieslice((392,0,632,230),180,360,fill=255);d.rectangle((380,108,644,136),fill=255);d.rectangle((604,120,640,190),fill=255)
def kit(d): d.rounded_rectangle((360,120,664,340),18,fill=255);d.rounded_rectangle((440,60,584,130),16,outline=255,width=20);d.rectangle((360,206,664,220),fill=0);d.rectangle((490,190,534,244),fill=0);d.rectangle((498,198,526,236),fill=255)
def duvar(d): d.rectangle((470,40,560,344),fill=255);[d.rectangle((470,y,560,y+10),fill=0) for y in(110,190,270)];d.polygon([(210,168),(420,168),(420,120),(470,192),(420,264),(420,216),(210,216)],fill=255);d.rectangle((590,176,800,208),fill=255)
def sisli(d): [d.ellipse((x-r,y-r,x+r,y+r),fill=255) for x,y,r in((400,210,90),(500,150,105),(610,170,92),(690,230,76),(560,250,90),(450,260,80))]
def korlu(d): d.ellipse((330,90,694,294),fill=255);d.ellipse((440,120,584,264),fill=0);d.ellipse((474,154,550,230),fill=255);d.line((330,320,700,64),fill=0,width=62);d.line((330,320,700,64),fill=255,width=30)
def durbunsuz(d): d.ellipse((392,72,632,312),outline=255,width=24);d.line((512,40,512,344),fill=255,width=16);d.line((360,192,664,192),fill=255,width=16);d.line((370,330,654,54),fill=0,width=64);d.line((370,330,654,54),fill=255,width=32)
B0=len(IDS)
for i,f in enumerate((kafa,dus,yelek,kask,kit,duvar,sisli,korlu,durbunsuz)): ekle(B0+i,ciz(f))
at.save('varlik/ikon.webp',quality=90,method=6,exact=True)
bg=Image.new('RGBA',at.size,(60,66,54,255));bg.alpha_composite(at);bg.convert('RGB').save('cikti/ikon_on.png')
for ad in sorted(f[:-4] for f in os.listdir('varlik') if f.endswith('.nav')) if len(sys.argv)<2 else sys.argv[1:]:
    if ad=='yok': break
    B=open(f'varlik/{ad}.nav','rb').read();n,g,x0,z0=struct.unpack('<4h',B[:8]);g/=100;x0/=10;z0/=10;D=np.frombuffer(B,np.int16,n*3,8).reshape(n,3)
    O=10;P=2.0;ax0=x0+D[:,0].min()*g-P;az0=z0+D[:,1].min()*g-P;w=int((D[:,0].max()-D[:,0].min()+1)*g*O+2*P*O);h=int((D[:,1].max()-D[:,1].min()+1)*g*O+2*P*O);rk=json.load(open(f'varlik/{ad}.json')).get('radarKat') or ([2.4] if ad=='metro' else []);kl=[-9]+rk+[99];kats=list(zip(kl[:-1],kl[1:]))
    for q,(a,b) in enumerate(kats):
        m=np.zeros((h,w));y=np.zeros((h,w));c=g*O
        for ix,iz,yy in D:
            v=yy/100
            if not(a<=v<b): continue
            X=(x0+ix*g-ax0)*O;Z=(z0+iz*g-az0)*O;m[int(Z):int(Z+c)+1,int(X):int(X+c)+1]=1;y[int(Z):int(Z+c)+1,int(X):int(X+c)+1]=v
        m=nd.binary_dilation(m>0,iterations=4);ys=nd.gaussian_filter(np.where(y>0,y,0),2);s=nd.gaussian_filter(m.astype(float),2.2);al=np.clip((s-.42)*9,0,1);ic=np.clip((nd.gaussian_filter(m.astype(float),4.5)-.62)*4,0,1)
        t=np.clip((ys-ys.min())/(np.ptp(ys)+1e-6),0,1)[...,None]*(.6 if ad!='metro' else .15);r=np.array([112,120,98.])*(1-t)+np.array([186,184,160.])*t;r=r*(ic[...,None]*.92+.08)+np.array([236,230,208.])*(1-ic[...,None])*.92;im=np.dstack([r,al*225]).clip(0,255).astype(np.uint8);Image.fromarray(im).save(f'varlik/r_{ad}{"_%d"%q if len(kats)>1 else ""}.webp',quality=88,method=6)
    J=json.load(open(f'varlik/{ad}.json'));J['radar']={'x':round(ax0,2),'z':round(az0,2),'o':O,'w':w,'h':h,'kat':[k[1] for k in kats]};json.dump(J,open(f'varlik/{ad}.json','w'),separators=(',',':'),ensure_ascii=False);print(ad,w,h)
