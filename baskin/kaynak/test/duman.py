# Dumanı oyunu açmadan dener: python3 test/duman.py harita cikis.jpg "js ifadesi" ... ; 'sisCek(' ile başlayanlar kare olur
import sys,base64,io,subprocess,threading,http.server,functools,os,time
from PIL import Image
from playwright.sync_api import sync_playwright
subprocess.run('node_modules/.bin/esbuild test/gor.js --bundle --outfile=cikti/gor.js --log-level=error',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
ad,cik=sys.argv[1:3]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('console',lambda m:print('  js:',m.text[:1500]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);g.on('pageerror',lambda e:print('  hata',e))
    g.goto(f'http://127.0.0.1:{sv.server_port}/test/gor.html');g.wait_for_function('window.hazir');g.evaluate('a=>yukle(a)',ad);im=[]
    for k in sys.argv[3:]:
        t=time.time();d=g.evaluate(k)
        if isinstance(d,str) and d.startswith('data:'): im.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))));print('kare %.1f sn'%(time.time()-t))
        elif d is not None: print(k[:60],'->',d)
    n=1 if len(im)==1 else 2;w,h=im[0].size;s=Image.new('RGB',(w*n,h*((len(im)+n-1)//n)))
    for i,x in enumerate(im): s.paste(x,(i%n*w,i//n*h))
    s.save(cik,quality=90);b.close()
