# python3 test/gor.py harita cikis.jpg "x,y,z,yaw,pitch[,fov]" ... ; birden çok kare ızgaraya dizilir
import sys,base64,io,subprocess,threading,http.server,functools,os
from PIL import Image
from playwright.sync_api import sync_playwright
subprocess.run('node_modules/.bin/esbuild test/gor.js --bundle --outfile=cikti/gor.js --log-level=error',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
ad,cik=sys.argv[1:3];ks=[k if k.startswith(('elde','(')) else tuple(map(float,k.split(','))) for k in sys.argv[3:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('console',lambda m:print('  js:',m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);g.on('pageerror',lambda e:print('  hata',e))
    g.goto(f'http://127.0.0.1:{sv.server_port}/test/gor.html');g.wait_for_function('window.hazir');g.evaluate('a=>yukle(a)',ad);im=[]
    w,h=(960,540) if len(ks)<=2 else (800,450)
    for k in ([] if ks and isinstance(ks[0],str) else ks): d=g.evaluate('k=>cek(...k)',[*k[:5],w,h,k[5] if len(k)>5 else 75]);im.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))))
    for k in (ks if isinstance(ks[0],str) else []): d=g.evaluate(k);im.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))))
    n=1 if len(im)==1 else 2;w,h=im[0].size;s=Image.new('RGB',(w*n,h*((len(im)+n-1)//n)))
    for i,x in enumerate(im): s.paste(x,(i%n*w,i//n*h))
    s.save(cik,quality=88);b.close()
