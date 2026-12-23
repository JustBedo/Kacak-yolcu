exec(open('test/oyna.py').read())
sp=sunucu()
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a=sayfa(b,'A');a.screenshot(path='cikti/s_menu.png')
    a.fill('#ad','Bedo');a.click('#bKur');a.wait_for_selector('#lobi:not([hidden])');time.sleep(1);print('tek kişiyle başlat:',a.inner_text('#bBas'),a.is_disabled('#bBas'));u=a.evaluate("location.hash");print('kod',u)
    k=sayfa(b,'K',ek=u);k.fill('#ad','Musa');k.click('#bGir');k.wait_for_selector('#lobi:not([hidden])',timeout=20000);time.sleep(1.5);print('lobi A',a.inner_text('#lA').replace('\n',' '),'|',a.inner_text('#lS').replace('\n',' '),'| K',k.inner_text('#lA').replace('\n',' '),'|',k.inner_text('#lS').replace('\n',' '));print('buton:',a.inner_text('#bBas'),'| konukta:',k.inner_text('#bBas'))
    a.click('[data-h=cati]');time.sleep(.6);a.screenshot(path='cikti/s_lobi.png');print('konuk harita:',k.evaluate("B.lobiD.ayar.harita"));a.click('#bBas')
    for g in(a,k): g.wait_for_selector('#hud:not([hidden])',timeout=60000);g.click('#bDev')
    time.sleep(1.5);print('faz',a.evaluate("[B.ist.d.faz,B.ist.canli,B.ist.env.bir,B.ist.env.iki.s,B.ist.bk().tk]"),k.evaluate("[B.ist.d.faz,B.ist.canli,B.ist.env.iki.s,B.ist.bk().tk]"));a.screenshot(path='cikti/s_don.png')
    print('mod',k.evaluate("B.kon.b.mod"),'fps',a.evaluate('B.ist.fps|0'),k.evaluate('B.ist.fps|0'));print('gorunen',a.evaluate("[...B.ist.k.values()].map(p=>[p.ad,p.tk,p.canli,p.ciz&&p.ciz.x.toFixed(1)])"))
    b.close()
finally: sp.kill()
print('hatalar',HATA)
