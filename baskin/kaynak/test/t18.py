# Saklayıcı denemesi: ilk açılış, sitesiz açılış, harita oynama, yeni sürüme geçiş, kopuk bağlantı, saklayıcısız tarayıcı
import atexit, json, os, re, shutil, subprocess, sys, time, urllib.request
SAYI = json.load(open('yayin/liste.json'))['dosya'].__len__() + 1  # listedeki dosyalar ve kökün kendisi
from playwright.sync_api import sync_playwright
P = 8790; ANA = f'http://127.0.0.1:{P}'; O = ANA + '/Kacak-yolcu/baskin/'
al = lambda y: urllib.request.urlopen(ANA + y).read().decode()
def surum(kay, hed, no):  # aynı oyunun daha yeni sürümünü üretir
    shutil.rmtree(hed, ignore_errors=True); shutil.copytree(kay, hed); h = open(hed + '/index.html', encoding='utf8').read(); h = re.sub(r'data-no="\d+"', f'data-no="{no}"', h).replace('<title>Baskın</title>', '<title>Baskın yeni</title>'); open(hed + '/index.html', 'w', encoding='utf8').write(h)
    subprocess.run(['node', '-e', f"const fs=require('fs'),c=require('crypto'),l=JSON.parse(fs.readFileSync('{hed}/liste.json'));l.no={no};l.dosya['index.html']=c.createHash('sha256').update(fs.readFileSync('{hed}/index.html')).digest('hex').slice(0,32);fs.writeFileSync('{hed}/liste.json',JSON.stringify(l))"], check=True)
sun = subprocess.Popen(['node', 'test/depo.cjs', str(P), os.environ.get('DEPO', '../kacak-yolcu')], stdout=subprocess.PIPE); sun.stdout.readline(); atexit.register(sun.kill)
eski = json.load(open('yayin/liste.json')); YENI = '/tmp/yayin2'; surum('yayin', YENI, eski['no'] + 1000)
son = []; ok = lambda ad, v, ek='': (son.append(bool(v)), print('OK  ' if v else 'HATA', ad, ek, flush=True))

with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); h = []
    def ac(**k):
        c = b.new_context(viewport={'width': 960, 'height': 540}, **k); c.add_init_script("window.BASKIN_TEST='sw';window.BASKIN_AG={mqtt:[['ws://127.0.0.1:9/mqtt']],peer:null,ice:[]};try{localStorage.baskin_ad='\"Deneme\"'}catch(e){}"); s = c.new_page(); s.on('pageerror', lambda e: h.append(str(e))); return c, s
    HZ = "()=>window.B&&B.h&&document.body.dataset.ek==='menu'"
    c, s = ac(); al('/__s'); t = time.time(); s.goto(O); s.wait_for_function(HZ, timeout=60000); ok('ilk açılış', True, f'{time.time()-t:.1f} sn'); ok('saklayıcı devrede', s.evaluate('()=>!!navigator.serviceWorker.controller'))
    q = json.loads(al('/__s')); cift = {k: v for k, v in q.items() if v > 1}; ok('çift indirme yok', not [k for k in cift if k.endswith('.js') and 'oyun' in k or '.webp' in k], cift)
    SAY = "async()=>(await (await caches.open('baskin-dosya')).keys()).length"; t = time.time()
    while s.evaluate(SAY) < SAYI and time.time() - t < 120: time.sleep(.5)
    ok('bütün dosyalar arka planda saklandı', s.evaluate(SAY) == SAYI, f'{s.evaluate(SAY)} kayıt, {time.time()-t:.1f} sn')
    al('/__k?mod=kop'); s.reload(); s.wait_for_function(HZ, timeout=60000); ok('site kapalıyken açıldı', True)
    s.evaluate("()=>{document.getElementById('bTek').click()}"); s.wait_for_function("()=>B.sun&&B.ek==='lobi'"); s.evaluate("()=>{B.gonder({t:'ayar',a:{harita:'metro',bot:2}});document.getElementById('bBas').click()}"); s.wait_for_function("()=>B.ist&&B.ist.d&&B.ek==='hud'", timeout=120000); ok('site kapalıyken Metro oynanıyor', s.evaluate("()=>B.ist.m.ad") == 'metro')
    s.evaluate("()=>{B.sun&&document.getElementById('bCik2').click()}"); s.wait_for_function("()=>B.ek==='menu'")
    al(f'/__k?mod=ac&dizin={YENI}'); s.goto('about:blank'); s.goto(O); s.wait_for_function(HZ, timeout=60000); s.wait_for_function("()=>document.title==='Baskın yeni'", timeout=60000); s.wait_for_function(HZ, timeout=60000); ok('yeni sürüme kendiliğinden geçti', True); n = s.evaluate(SAY); ok('eski sürüm silindi', n <= 127, n)
    k = c.new_page(); k.goto(ANA + '/Kacak-yolcu/'); k.wait_for_timeout(800); ok('Kaçak Yolcu saklayıcının dışında', k.evaluate('()=>!navigator.serviceWorker.controller'), k.title()); c.close()
    # dokunulmuşsa düğme çıkar, oda açarken geçilir ve oda kendiliğinden kurulur
    al('/__k?dizin=yayin'); c, s = ac(); s.goto(O); s.wait_for_function(HZ, timeout=60000); s.mouse.click(700, 300); al(f'/__k?dizin={YENI}'); s.evaluate("()=>{B.sak.bak()}"); s.wait_for_function("()=>!document.getElementById('bYSr').hidden", timeout=60000); ok('dokunulmuş menüde düğme çıktı', s.title() == 'Baskın'); s.screenshot(path='cikti/surum.png')
    s.evaluate("()=>{document.getElementById('bKur').click()}"); s.wait_for_function("()=>document.title==='Baskın yeni'&&window.B&&B.sun&&B.ek==='lobi'", timeout=60000); ok('oda kurarken yeni sürüme geçti ve oda açıldı', True); c.close()
    # yarısı kopan bağlantı
    al('/__k?dizin=yayin&mod=oran:0.35'); c, s = ac(); t = time.time()
    for i in range(12):
        try: s.goto(O); break
        except Exception as e: print('  ', i, str(e).splitlines()[0])
    s.wait_for_function(HZ, timeout=120000); ok('istekler üçte bir koparken açıldı', True, f'{i+1}. denemede, {time.time()-t:.1f} sn'); c.close()
    c, s = ac(service_workers='block'); t = time.time()
    for i in range(12):
        try: s.goto(O); break
        except Exception as e: print('  ', i, str(e).splitlines()[0])
    s.wait_for_function(HZ, timeout=120000); ok('saklayıcısız tarayıcıda da açıldı', not s.evaluate('()=>!!navigator.serviceWorker?.controller'), f'{i+1}. denemede, {time.time()-t:.1f} sn'); c.close(); b.close()
ok('sayfa hatası yok', not h, h[:5]); sun.kill(); print(f'{sum(son)}/{len(son)}'); sys.exit(0 if all(son) else 1)
