# Telefon yerleşimi: python3 test/tel.py cikti/tel.png [harita] [mod] [js...]  -> botlarla maç açar, verilen betikleri çalıştırıp kare alır
exec(open('test/t2.py').read())
cik,har,mod=(sys.argv[1:4]+['cati','bomba'])[:3] if len(sys.argv)<4 else sys.argv[1:4];ek=sys.argv[4:]
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);c=b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True,device_scale_factor=2);c.add_init_script(INIT);g=c.new_page();g.on('pageerror',lambda e:HATA.append(str(e)));g.goto(URL);g.wait_for_function('window.B&&B.h',timeout=60000);g.screenshot(path=cik.replace('.png','_menu.png'))
    g.fill('#ad','Bedo');g.evaluate("document.getElementById('bTek').click()");g.wait_for_selector('#lobi:not([hidden])');g.evaluate(f"B.sun.ayar.mod='{mod}';B.sun.ayar.harita='{har}';B.sun.ayar.bot=1;B.sun.ayar.boy=3;B.sun.lobi()");time.sleep(1);g.screenshot(path=cik.replace('.png','_lobi.png'))
    g.evaluate("document.getElementById('bBas').click()");bek(g,"B.ist&&B.ist.d&&B.ek==='hud'",90);g.evaluate("document.getElementById('bDev').click()");time.sleep(1.5)
    for q in ek: print(g.evaluate(q));time.sleep(.6)
    g.screenshot(path=cik);print('hata',HATA);b.close()
