# Silah ikonları (varlik/ikon.webp) ve radar görüntüleri (varlik/r_*.webp)
import sys,base64,io,subprocess,threading,http.server,functools,os,json,struct
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from playwright.sync_api import sync_playwright
IDS=['bicak','serce','kumru','dogan','sahin','ari','kirkayak','kirpi','cakal','kurt','pars','atmaca','kartal','he','flas','sis','molotof','c4']
subprocess.run('node_modules/.bin/esbuild test/vit.js --bundle --outfile=cikti/gor.js --log-level=error',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.goto(f'http://127.0.0.1:{sv.server_port}/test/gor.html');g.wait_for_function('window.hazir');d=g.evaluate('a=>ikonlar(a)',IDS);b.close()
W,Hh=256,96;S=5
at=Image.new('RGBA',(W*S,Hh*5),(255,255,255,0))
def ekle(i,a): im=Image.new('RGBA',(W,Hh),(255,255,255,0));im.putalpha(a);at.paste(im,(i%S*W,i//S*Hh))
for i,k in enumerate(IDS): ekle(i,Image.open(io.BytesIO(base64.b64decode(d[k].split(',')[1]))).convert('L').resize((W,Hh),Image.LANCZOS))
# ek simgeler: kafa vuruşu, ölüm(düşme)
def ciz(f): im=Image.new('L',(W*4,Hh*4),0);f(ImageDraw.Draw(im));return im.resize((W,Hh),Image.LANCZOS)
def kafa(d): cx,cy=512,192;d.ellipse((cx-150,cy-150,cx+150,cy+150),outline=255,width=26);[d.line(l,fill=255,width=26) for l in((cx-185,cy,cx-100,cy),(cx+100,cy,cx+185,cy),(cx,cy-185,cx,cy-100),(cx,cy+100,cx,cy+185))];d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=255)
def dus(d): cx,cy=512,192;d.ellipse((cx-120,cy-150,cx+120,cy+70),fill=255);d.rectangle((cx-66,cy+40,cx+66,cy+140),fill=255);[d.ellipse((cx+s*56-34,cy-60,cx+s*56+34,cy+8),fill=0) for s in(-1,1)];[d.rectangle((cx-40+i*32,cy+90,cx-30+i*32,cy+140),fill=0) for i in range(3)]

def yelek(d): d.polygon([(400,40),(450,30),(470,90),(512,110),(554,90),(574,30),(624,40),(660,120),(640,190),(650,350),(374,350),(384,190),(364,120)],fill=255);[d.rectangle((400+i*78,232,464+i*78,318),fill=0) for i in range(3)];[d.rectangle((407+i*78,239,457+i*78,311),fill=255) for i in range(3)];d.line((512,120,512,215),fill=0,width=9)
def kask(d): yelek(d);d.rectangle((300,0,730,150),fill=0);d.pieslice((392,0,632,230),180,360,fill=255);d.rectangle((380,108,644,136),fill=255);d.rectangle((604,120,640,190),fill=255)
def kit(d): d.rounded_rectangle((360,120,664,340),18,fill=255);d.rounded_rectangle((440,60,584,130),16,outline=255,width=20);d.rectangle((360,206,664,220),fill=0);d.rectangle((490,190,534,244),fill=0);d.rectangle((498,198,526,236),fill=255)
ekle(20,ciz(yelek));ekle(21,ciz(kask));ekle(22,ciz(kit));ekle(18,ciz(kafa));ekle(19,ciz(dus));at.save('varlik/ikon.webp',quality=90,method=6,exact=True)
bg=Image.new('RGBA',at.size,(60,66,54,255));bg.alpha_composite(at);bg.convert('RGB').save('cikti/ikon_on.png')
for ad in ['tashan','liman','metro','cati']:
    B=open(f'varlik/{ad}.nav','rb').read();n,g,x0,z0=struct.unpack('<4h',B[:8]);g/=100;x0/=10;z0/=10;D=np.frombuffer(B,np.int16,n*3,8).reshape(n,3)
    O=10;P=2.0;ax0=x0+D[:,0].min()*g-P;az0=z0+D[:,1].min()*g-P;w=int((D[:,0].max()-D[:,0].min()+1)*g*O+2*P*O);h=int((D[:,1].max()-D[:,1].min()+1)*g*O+2*P*O);kats=[(-9,2.4),(2.4,99)] if ad=='metro' else [(-9,99)]
    for q,(a,b) in enumerate(kats):
        m=np.zeros((h,w));y=np.zeros((h,w));c=g*O
        for ix,iz,yy in D:
            v=yy/100
            if not(a<=v<b): continue
            X=(x0+ix*g-ax0)*O;Z=(z0+iz*g-az0)*O;m[int(Z):int(Z+c)+1,int(X):int(X+c)+1]=1;y[int(Z):int(Z+c)+1,int(X):int(X+c)+1]=v
        m=nd.binary_dilation(m>0,iterations=4);ys=nd.gaussian_filter(np.where(y>0,y,0),2);s=nd.gaussian_filter(m.astype(float),2.2);al=np.clip((s-.42)*9,0,1);ic=np.clip((nd.gaussian_filter(m.astype(float),4.5)-.62)*4,0,1)
        t=np.clip((ys-ys.min())/(np.ptp(ys)+1e-6),0,1)[...,None]*(.6 if ad!='metro' else .15);r=np.array([112,120,98.])*(1-t)+np.array([186,184,160.])*t;r=r*(ic[...,None]*.92+.08)+np.array([236,230,208.])*(1-ic[...,None])*.92;im=np.dstack([r,al*225]).clip(0,255).astype(np.uint8);Image.fromarray(im).save(f'varlik/r_{ad}{"_%d"%q if len(kats)>1 else ""}.webp',quality=88,method=6)
    J=json.load(open(f'varlik/{ad}.json'));J['radar']={'x':round(ax0,2),'z':round(az0,2),'o':O,'w':w,'h':h,'kat':[k[1] for k in kats]};json.dump(J,open(f'varlik/{ad}.json','w'),separators=(',',':'),ensure_ascii=False);print(ad,w,h)
