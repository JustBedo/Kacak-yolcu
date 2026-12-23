exec(open('test/t2.py').read())
sp=sunucu()
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a,k=baslat(b,har='tashan',ayar="{hedef:4}");bek(a,"B.ist.d.faz==='oyun'",20)
    print('--- konuk sayfayı yeniler');k.evaluate("(()=>{})()");a.evaluate("(()=>{const m=B.sun.mac.pl;const q=[...m.values()].find(x=>x.ad==='Musa');q.k=5;q.d=2;q.para=4321})()");u=k.url;k.goto('about:blank');time.sleep(1.2);print('ayrılınca',a.evaluate("[B.ist.d.faz,B.ist.d.sk,B.sun.k.size]"),a.inner_text('#msj'));k.goto(u);k.wait_for_function('window.B&&B.h',timeout=60000);k.fill('#ad','Musa');k.click('#bGir');k.wait_for_selector('#hud:not([hidden])',timeout=60000);k.click('#bDev');bek(a,"B.sun.mac.pl.size===2",20);bek(k,"B.ist.d&&B.ist.d.faz!=='bekle'",20);print('dönünce',D(k),k.evaluate("[B.ist.bk().k,B.ist.bk().d,B.ist.env.para]"),D(a))
    print('--- takım değiştirme');print(a.evaluate("[B.ist.bk().tk]"));a.evaluate("B.gonder({t:'tk',tk:B.ist.bk().tk==='A'?'S':'A'})");time.sleep(1);print(a.evaluate("[B.ist.bk().tk]"),a.inner_text('#sohl'))
    print('--- devre ve maç sonu');
    for i in range(9):
        f=a.evaluate("B.ist.d.faz")
        if f=='bitti': break
        bek(a,"B.ist.d.faz==='oyun'||B.ist.d.faz==='bitti'",25);t0=a.evaluate("B.ist.d.tur");x='S' if i%3==1 else 'A';a.evaluate(f"(()=>{{const m=B.sun.mac;for(const p of m.hepsi('{x}',true))m.oldur(p,null,'dus',{{}})}})()");bek(a,f"B.ist.d.tur!=={t0}||B.ist.d.faz==='bitti'",20);print(' tur',a.evaluate("[B.ist.d.tur,B.ist.d.sk,B.ist.bk().tk,B.ist.env.para,B.ist.d.faz]"))
    time.sleep(3.2);a.screenshot(path='cikti/s_son.png');k.screenshot(path='cikti/s_son2.png');print('maç sonu',a.inner_text('#skB'),'|',a.is_visible('#bYen'),k.is_visible('#skBek'));a.click('#bYen');time.sleep(1.5);print('yeni maç',D(a),D(k),k.is_visible('#skr'));a.evaluate("B.gonder({t:'lobiye'})");time.sleep(1);print('lobi',a.evaluate('B.ek'),k.evaluate('B.ek'));a.click('[data-v=dm]');a.click('#bBas');time.sleep(5)
    for g in(a,k): g.wait_for_selector('#hud:not([hidden])',timeout=60000)
    print('dm',D(a),D(k));a.evaluate("(()=>{const m=B.sun.mac;m.oldur(m.pl.get(1),[...m.pl.values()][1],'kurt',{hs:1})})()");time.sleep(.6);print('dm öldü',D(a)['canli']);time.sleep(3.2);print('dm doğdu',D(a)['canli'],D(k)['k'])
    print('--- oda sahibi çıkar');a.evaluate("document.getElementById('bCik2').click()");time.sleep(1.5);print('konuk',k.evaluate('B.ek'),k.inner_text('#mh'));b.close()
finally: sp.kill()
print('hatalar',HATA)
