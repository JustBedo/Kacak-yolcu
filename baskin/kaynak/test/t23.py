# Harita düzenleyici:  SIFRE=... python3 test/t23.py
exec(open('test/t2.py').read())
KAL=[]
def tamam(ad,v,x=''):
    print(('geçti ' if v else 'KALDI ')+ad,x,flush=True)
    if not v: KAL.append(ad)
# Dünyadaki bir noktanın ekrandaki yeri
EK="(p)=>{const K=B.kam;K.updateMatrixWorld();const v=K.position.clone().set(...p).project(K);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]}"
def tik(g,p,**k): x,y=g.evaluate(EK,p);g.mouse.click(x,y,**k);time.sleep(.5);return x,y
def bak(g,*k): g.evaluate("k=>Object.assign(B.duz.kay,{x:k[0],y:k[1],z:k[2],yaw:k[3],pitch:k[4]})",list(k));time.sleep(.6)
sv2=sunucu()
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);c=b.new_context(viewport={'width':1366,'height':768});c.add_init_script(INIT);g=c.new_page();g.on('pageerror',lambda e:(HATA.append(str(e)),print('  HATA',str(e)[:300])));g.on('dialog',lambda d:(print('  soru:',d.message[:200]),d.accept()));g.goto(URL);g.wait_for_function('window.B&&B.h',timeout=60000)
    def ac():
        g.evaluate("document.getElementById('bGel').click()");g.fill('#gelS',os.environ['SIFRE']);g.keyboard.press('Enter');bek(g,"B.ek==='duz'&&B.duz.m",60,'düzenleyici')
    g.evaluate("document.getElementById('bGel').click()");time.sleep(.3);g.screenshot(path='cikti/t23_sifre.png');g.fill('#gelS','1234');g.keyboard.press('Enter');bek(g,"document.getElementById('gelH').textContent==='Şifre yanlış.'",20);tamam('yanlış şifre açmıyor',g.evaluate("B.ek==='menu'"));g.evaluate("document.getElementById('gelK').click()")
    ac();g.evaluate("(async()=>{if(B.duz.ad!=='tashan')await B.duz.harita('tashan')})()");bek(g,"B.duz.m&&B.duz.ad==='tashan'",60)
    bak(g,47,3.6,12,-.75,-.12);x,y=tik(g,[51.2,2.4,8.15]);s=g.evaluate("JSON.stringify(B.duz.sec)");tamam('kutu seçildi','221' in s,s);g.screenshot(path='cikti/t23_sec.png')
    x2,y2=g.evaluate(EK,[50,1.5,9.8]);g.mouse.move(x,y);g.mouse.down()
    for i in range(1,9): g.mouse.move(x+(x2-x)*i/8,y+(y2-y)*i/8);time.sleep(.12)
    g.mouse.up();time.sleep(.5);o=g.evaluate("B.duz.D.k");tamam('kutu sürüklendi',len(o)==1 and abs(o[0]['d'][0])+abs(o[0]['d'][2])>.6,o)
    g.keyboard.press('r');time.sleep(.3);tamam('döndü',g.evaluate("B.duz.D.k[0].r")==15);g.keyboard.press('Control+d');time.sleep(.3);tamam('kopyalandı',g.evaluate("B.duz.D.k.length")==2);g.keyboard.press('Delete');time.sleep(.3);tamam('kopya silindi',g.evaluate("B.duz.D.k.length")==1);g.keyboard.press('Control+z');time.sleep(.3);tamam('geri alındı',g.evaluate("B.duz.D.k.length")==2);g.keyboard.press('Control+Shift+Z');time.sleep(.3);tamam('yinelendi',g.evaluate("B.duz.D.k.length")==1)
    g.evaluate("document.querySelector('[data-e=kutu]').click()");time.sleep(.5);g.select_option('[data-k=m]',index=1);time.sleep(.3);g.fill('[data-k=b1]','2');g.keyboard.press('Enter');time.sleep(.4);q=g.evaluate("B.duz.D.k[1]");tamam('yeni kutu',q['b'][1]==2,q);g.screenshot(path='cikti/t23_kutu.png')
    bak(g,33,4.4,14.2,-1.57,.05);tik(g,[40,4.8,14.2]);s=g.evaluate("JSON.stringify(B.duz.sec)");tamam('tabela seçildi',s=='{"dek":16}',s);g.evaluate("document.querySelector('[data-e=duz]')?.click()");time.sleep(.3);g.fill('[data-k=yazi]','BEDO MARKET');time.sleep(1);g.screenshot(path='cikti/t23_yazi.png');tamam('yazı değişti',g.evaluate("B.duz.D.y[0]?.yazi")=='BEDO MARKET')
    g.evaluate("document.activeElement.blur();B.duz.kay.z=17");time.sleep(.5);g.evaluate("document.querySelector('#dzP [data-e=yazi]').click()");time.sleep(.6);tamam('yeni yazı eklendi',g.evaluate("B.duz.D.y.length")==2);g.screenshot(path='cikti/t23_ekle.png')
    g.evaluate("document.querySelector('[data-e=kaydet]').click()");time.sleep(.5);print('  ',g.inner_text('#dzM'));tamam('kaydedildi',g.evaluate("!B.duz.kirli&&JSON.parse(localStorage.baskin_duzen).tashan.k.length===2"))
    g.evaluate("document.querySelector('[data-e=cik]').click()");time.sleep(.5);tamam('menüye döndü, harita özgün',g.evaluate("B.ek==='menu'&&B.h.m===B.h.m0||B.h.m.carp.length===B.h.m0.carp.length"))
    g.reload();g.wait_for_function('window.B&&B.h',timeout=60000);ac();g.evaluate("(async()=>{if(B.duz.ad!=='tashan')await B.duz.harita('tashan')})()");bek(g,"B.duz.m&&B.duz.ad==='tashan'",60);tamam('yeniden açılınca duruyor',g.evaluate("B.duz.D.k.length===2&&B.duz.D.y.length===2"));g.evaluate("document.querySelector('[data-e=cik]').click()")
    # Aynı odada iki tarayıcı; konuğun kendi kaydı yok
    g.fill('#ad','Bedo');g.evaluate("document.getElementById('bKur').click()");g.wait_for_selector('#lobi:not([hidden])');u=g.evaluate('location.hash');c2=b.new_context(viewport={'width':1366,'height':768});c2.add_init_script(INIT);k=c2.new_page();k.on('pageerror',lambda e:(HATA.append(str(e)),print('  HATA K',str(e)[:300])));k.goto(URL+u);k.wait_for_function('window.B&&B.h',timeout=60000);k.fill('#ad','Musa');k.click('#bDav');k.wait_for_selector('#lobi:not([hidden])',timeout=30000)
    g.evaluate("B.sun.ayar.harita='tashan';B.sun.ayar.bot=2;B.sun.ayar.boy=3;B.sun.lobi()");time.sleep(1);tamam('odada düzen seçimi görünüyor',g.evaluate("!document.getElementById('aDz').hidden"));tamam('konukta görünmüyor',k.evaluate("document.getElementById('aDz').hidden"));g.screenshot(path='cikti/t23_lobi.png')
    k.evaluate("B.gonder?.({t:'yukle',harita:'tashan',mod:'bomba',dz:{h:'tashan',k:[],y:[]}})");g.evaluate("document.getElementById('bBas').click()")
    for q in(g,k): bek(q,"B.ist&&B.ist.d&&B.ek==='hud'",120,'maç')
    C="(()=>{const C=B.h.m.carp;return JSON.stringify([C.length,C.reduce((t,f)=>t+f.a[0]*3+f.b[1]*5+f.a[2]*7,0).toFixed(2)])})()";x=g.evaluate(C);y=k.evaluate(C);tamam('çarpışma iki tarafta aynı',x==y and x!=k.evaluate(C.replace('B.h.m.carp','B.h.m0.carp')),x+y)
    tamam('hakem de aynı',g.evaluate("B.sun.mac.w.f.length===B.ist.w?.f.length"),g.evaluate("[B.sun.mac.w?.f.length,B.ist.w?.f.length]"))
    for q in(g,k): q.evaluate("document.getElementById('bDev').click()")
    time.sleep(1)
    for q,a in((g,'ev'),(k,'konuk')): q.evaluate("(()=>{const i=B.ist;i.g.x=47;i.g.y=1.55;i.g.z=12;i.yaw=-.75;i.pitch=-.05})()");time.sleep(.4);q.screenshot(path=f'cikti/t23_{a}.png')
    time.sleep(15);tamam('maç sürüyor',g.evaluate("B.sun.durum==='mac'&&B.sun.mac.pl.size===6"))
    print('KALAN',KAL,'hata',HATA);b.close()
sv2.kill()
