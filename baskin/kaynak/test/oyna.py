import sys,threading,http.server,functools,os,time,subprocess,json
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
KOK='yayin';sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=KOK));threading.Thread(target=sv.serve_forever,daemon=True).start();URL=f'http://localhost:{sv.server_port}/'
RTC=os.environ.get('RTC','1')=='1'
INIT=f"window.BASKIN_TEST=1;window.BASKIN_AG={{mqtt:[['ws://localhost:9001'],['ws://localhost:9002']],peer:'ws://localhost:9003/peerjs?key=peerjs',ice:[],rtc:{'true' if RTC else 'false'}}}"
ARG=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns','--autoplay-policy=no-user-gesture-required','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']
HATA=[]
def sunucu():
    p=subprocess.Popen(['node','test/sunucu.cjs'],stdout=subprocess.PIPE);p.stdout.readline();return p
def sayfa(b,ad,w=1366,h=768,ek='',kal=1):
    c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(INIT+f";try{{localStorage.setItem('baskin_ayar',JSON.stringify({{kalite:{kal},ses:0.5}}))}}catch(e){{}}");g=c.new_page()
    g.on('pageerror',lambda e:(HATA.append(f'{ad}: {e}'),print('  HATA',ad,str(e)[:300])));g.on('console',lambda m:print('  js',ad,m.text[:240]) if m.type in('error','warning') and not any(k in m.text for k in('404','GPU stall','WebSocket','AudioContext','Automatic fallback')) else None);g.goto(URL+ek);g.wait_for_function('window.B&&B.h',timeout=60000);return g
