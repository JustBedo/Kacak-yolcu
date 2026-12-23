import sys,subprocess,threading,http.server,functools,os,time
from playwright.sync_api import sync_playwright
subprocess.run('node_modules/.bin/esbuild test/ag.js --bundle --outfile=cikti/ag.js --log-level=error',shell=True,check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
def ayar(rtc=True,mqtt="[['ws://localhost:9001'],['ws://localhost:9002']]",peer="'ws://localhost:9003/peerjs?key=peerjs'"): return f"window.BASKIN_AG={{mqtt:{mqtt},peer:{peer},ice:[],rtc:{'true' if rtc else 'false'}}}"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--disable-features=WebRtcHideLocalIpsWithMdns'])
    def sayfa(s):
        c=b.new_context();c.add_init_script(s);g=c.new_page();g.on('pageerror',lambda e:print('HATA',e));g.on('console',lambda m:print('  js',m.text[:200]) if m.type in('error','warning') and 'WebSocket' not in m.text else None);g.goto(f'http://localhost:{sv.server_port}/test/ag.html');g.wait_for_function('window.hazir');return g
    def dene(ad,s,kapat=False):
        h=sayfa(s);h.evaluate("kur('ABC234')");time.sleep(.5);k=sayfa(s);t=time.time();k.evaluate("gir('ABC234','Ali')");k.wait_for_function("G.some(x=>x.includes('hos'))",timeout=20000);t1=time.time()-t
        try: k.wait_for_function("G.includes('mod dogrudan')",timeout=6000);md='dogrudan %.1f sn'%(time.time()-t)
        except Exception: md='aktarma'
        k.evaluate("(()=>{let i=0;const v=setInterval(()=>{C.gonder({n:i});C.b.hizli(new Uint8Array([9,i&255]));if(++i>=200)clearInterval(v)},10)})()");time.sleep(5)
        s1=h.evaluate('S');s2=k.evaluate('S');print(ad,'| el sıkışma %.1f sn'%t1,'|',md,'| sıralı gidiş',s1==list(range(200)),'dönüş',s2==list(range(200)),'| hızlı',h.evaluate('I'),k.evaluate('I'),'| rtt %.0f'%k.evaluate('C.b.rtt'));return h,k
    h,k=dene('normal',ayar())
    # doğrudan bağ koparsa aktarmaya geçmeli
    k.evaluate("S.length=0,C.b.pc.close(),C.b.dogKop()");k.evaluate("for(let i=0;i<20;i++)C.gonder({n:i})");time.sleep(2.5);print('  kopunca:',k.evaluate('S')==list(range(20)),k.evaluate('C.b.mod'),h.evaluate('G').__len__())
    k.evaluate('C.kapat()');time.sleep(1);print('  ayrılma',h.evaluate("G.includes('ayril')"));h.close();k.close()
    h,k=dene('rtc yok',ayar(False));h.close();k.close()
    h,k=dene('sadece peer',ayar(True,mqtt="[['ws://localhost:9555']]"));h.close();k.close()
    r=sayfa(ayar());h=sayfa(ayar());h.evaluate("kur('ZZZ234')");time.sleep(.5);r.evaluate("gir('ZZZ234','yasak')");time.sleep(2);print('red:',r.evaluate('G'));b.close()
