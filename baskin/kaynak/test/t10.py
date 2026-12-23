# 3B kapalıyken: menü ve lobi çalışmalı, iki kişi bağlanabilmeli, maç mantığı hatasız yürümeli
exec(open('test/t2.py').read())
ARG=[x for x in ARG if 'gl' not in x and 'gpu' not in x and 'swift' not in x]+['--disable-webgl','--disable-3d-apis','--disable-gpu']
def bekle(g): g.wait_for_function("window.B&&B.ek",timeout=30000)
sp=sunucu()
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);g=[]
    for ad in 'AK':
        c=b.new_context(viewport={'width':1200,'height':700});c.add_init_script(INIT);q=c.new_page();q.on('pageerror',lambda e:(HATA.append(str(e)),print('HATA',str(e)[:200])));g.append(q)
    a,k=g;a.goto(URL);bekle(a);print('3B yok',a.evaluate("[B.ucYok,B.ek]"),a.inner_text('#uya'));a.fill('#ad','Bedo');a.click('#bKur');a.wait_for_selector('#lobi:not([hidden])');k.goto(URL+a.evaluate('location.hash'));bekle(k);k.fill('#ad','Musa');k.click('#bDav');k.wait_for_selector('#lobi:not([hidden])',timeout=20000);time.sleep(2);print(k.inner_text('#lA'),'|',k.inner_text('#lS'));a.screenshot(path='cikti/s10.png');a.click('#bBas')
    for q in g: q.wait_for_selector('#hud:not([hidden])',timeout=60000);q.click('#bDev')
    bek(a,"B.ist.d.faz==='oyun'",25);print(D(a),D(k));time.sleep(2);k.screenshot(path='cikti/s10b.png');b.close()
finally: sp.kill()
print('hatalar',HATA)
