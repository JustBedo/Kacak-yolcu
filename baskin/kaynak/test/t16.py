# telefonda teçhizat, lobi, mağaza görüntüleri
exec(open('test/t2.py').read())
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG)
    for ad,cih,yan in(('dik','iPhone 13',0),('yan','Pixel 7',1),('kucuk','iPhone SE',1)):
        d=dict(p.devices[cih+(' landscape' if yan else '')]);d.pop('default_browser_type',None);c=b.new_context(**d);c.add_init_script(INIT+";try{localStorage.setItem('baskin_ayar',JSON.stringify({kalite:1,ses:.5}))}catch(e){}");g=c.new_page();g.on('pageerror',lambda e:HATA.append(str(e)));g.goto(URL);g.wait_for_function('window.B&&B.h',timeout=60000);g.tap('#bTec');time.sleep(1.2);g.screenshot(path=f'cikti/tel_{ad}1.png');g.tap('#tcK');g.fill('#ad','Bedo');g.tap('#bTek');g.wait_for_selector('#lobi:not([hidden])');time.sleep(1);g.screenshot(path=f'cikti/tel_{ad}2.png')
        if yan:
            g.evaluate("Object.assign(B.sun.ayar,{harita:'hamam',bot:1,boy:1});B.sun.lobi()");time.sleep(.6);g.evaluate("document.getElementById('bBas').scrollIntoView()");g.tap('#bBas');g.wait_for_selector('#hud:not([hidden])',timeout=60000);g.tap('#bDev');bek(g,"B.ist.canli",20);g.evaluate("B.sun.mac.pl.get(B.benId).para=9000;B.sun.mac.env(B.sun.mac.pl.get(B.benId))");time.sleep(.5);g.tap('[data-d=sat]');time.sleep(.7);g.tap('[data-al=kask]');time.sleep(.5);g.screenshot(path=f'cikti/tel_{ad}3.png');g.tap('[data-ia=kask]');time.sleep(.4);print(ad,'iade sonrası',g.evaluate("[B.ist.env.para,B.ist.env.zirh]"))
        c.close()
    b.close()
print('hatalar',HATA)
