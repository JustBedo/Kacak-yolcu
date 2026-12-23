exec(open('test/t2.py').read())
sp=sunucu()
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a,k=baslat(b)
    bek(a,"B.ist.d.faz==='don'");a.evaluate("B.ist.tus('KeyB')");time.sleep(.4);print('mağaza açık',a.evaluate("B.ist.mag.acik"));a.evaluate("B.ist.tus('Digit2')");a.evaluate("B.ist.tus('Digit2')");time.sleep(.6);print('doğan aldı',a.evaluate("[B.ist.env.iki.s,B.ist.env.para,B.ist.sil]"));a.screenshot(path='cikti/s_mag.png');a.evaluate("B.ist.tus('KeyB')")
    bek(a,"B.ist.d.faz==='oyun'",20);IS(a,16,0,11.2);IS(k,28,0,11.2);time.sleep(.8);print('nişan',a.evaluate(NIS%'1.2'),D(a),D(k));a.screenshot(path='cikti/s_nis.png')
    a.evaluate("B.girdi.t.KeyW=true");time.sleep(.6);a.evaluate("B.girdi.t.KeyW=false");x=a.evaluate("[B.ist.g.x,B.ist.g.z]");time.sleep(.5);print('yürüdü',x,'sunucuda',a.evaluate("[B.sun.mac.pl.get(1).x,B.sun.mac.pl.get(1).z]"),'konukta',k.evaluate("(()=>{const p=B.ist.k.get(1).ciz;return[p.x,p.z]})()"))
    for i in range(30):
        a.evaluate(NIS%'1.25');a.evaluate("B.girdi.fare0=true");time.sleep(.16);a.evaluate("B.girdi.fare0=false");time.sleep(.12)
        if i==2: a.screenshot(path='cikti/s_ates.png');k.screenshot(path='cikti/s_vurul.png');print('  can',D(k)['can'])
        if not D(k)['canli']: print('öldü, atış',i+1);break
    time.sleep(.5);print('A',D(a));print('K',D(k));k.screenshot(path='cikti/s_olu.png');bek(a,"B.ist.d.tur===2&&B.ist.d.faz==='oyun'",30);print('2. tur',D(a),D(k))
    # bomba
    IS(a,31.6,0,8.4);IS(k,40,0,18);time.sleep(.5);print('ipucu',a.inner_text('#ipu'),'c4',a.evaluate("B.ist.env.c4"));a.evaluate("B.girdi.t.KeyE=true");time.sleep(1.5);a.screenshot(path='cikti/s_kur.png');bek(a,"B.ist.d.c4.d==='kurulu'",15);a.evaluate("B.girdi.t.KeyE=false");print('kuruldu',D(a));IS(a,4,0,26);time.sleep(.4)
    c=a.evaluate("B.ist.d.c4");IS(k,c['x']+.8,0,c['z'],1.57);time.sleep(.6);print('K ipucu',k.inner_text('#ipu'));k.evaluate("B.girdi.t.KeyE=true");time.sleep(2);k.screenshot(path='cikti/s_coz.png');bek(k,"B.ist.d.c4.d==='cozuldu'",20);k.evaluate("B.girdi.t.KeyE=false");time.sleep(.6);print('çözüldü',D(a),D(k));bek(a,"B.ist.d.tur===3&&B.ist.d.faz==='oyun'",30)
    # patlama
    IS(a,31.6,0,8.4);time.sleep(.4);a.evaluate("B.girdi.t.KeyE=true") if a.evaluate("B.ist.env.c4") else print('c4 yok');bek(a,"B.ist.d.c4.d==='kurulu'",15);a.evaluate("B.girdi.t.KeyE=false");a.evaluate("B.sun.mac.c4.son=performance.now()+2500,B.sun.mac.son=B.sun.mac.c4.son,B.sun.mac.kirli=true");IS(a,20,0,11);a.evaluate("(()=>{const c=B.ist.d.c4,k=B.ist.g;B.ist.yaw=Math.atan2(-(c.x-k.x),-(c.z-k.z))})()");time.sleep(2.75);a.screenshot(path='cikti/s_pat.png');time.sleep(1);print('patladı',D(a),D(k))
    b.close()
finally: sp.kill()
print('hatalar',HATA)
