import sys,base64,subprocess,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
subprocess.run('node_modules/.bin/esbuild test/vit.js --bundle --outfile=cikti/gor.js --log-level=error',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('console',lambda m:print('  js:',m.text[:600]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);g.on('pageerror',lambda e:print('  hata',e))
    g.goto(f'http://127.0.0.1:{sv.server_port}/test/gor.html');g.wait_for_function('window.hazir');d=g.evaluate(sys.argv[2]);open(sys.argv[1],'wb').write(base64.b64decode(d.split(',')[1]));b.close()
