# Yeni oyun türleri iki tarayıcıda: Hücum, Geri alma, Silah yarışı, uzatma. python3 test/t20.py [hucum geri yaris uzatma]
exec(open('test/t2.py').read())
hep=sys.argv[1:] or ['hucum','geri','yaris','uzatma'];son=[]
def ok(a,v,ek=''): son.append(bool(v));print('OK  ' if v else 'HATA',a,ek)
yaz=lambda g,i:g.evaluate(f"document.getElementById('{i}').innerText.replace(/\\s+/g,' ').trim()")
gor=lambda g,i:g.evaluate(f"(()=>{{const e=document.getElementById('{i}'),r=e.getBoundingClientRect();return !e.hidden&&r.width>0&&getComputedStyle(e).visibility!=='hidden'}})()")
ME="(id,js)=>0"
def don(a): a.evaluate("B.sun.mac.son=performance.now()+60")
def ac(b,mod,har,ek='{}'):
    a=sayfa(b,'A');a.fill('#ad','Bedo');a.click('#bKur');a.wait_for_selector('#lobi:not([hidden])');k=sayfa(b,'K',ek=a.evaluate('location.hash'));k.fill('#ad','Musa');k.click('#bDav');k.wait_for_selector('#lobi:not([hidden])',timeout=20000)
    a.click(f'[data-a=mod] [data-v={mod}]');time.sleep(.5)
    if har!='kale': a.click(f'[data-h={har}]')
    a.evaluate(f"Object.assign(B.sun.ayar,{ek});B.sun.lobi()");time.sleep(1.2);a.screenshot(path=f'cikti/t20_{mod}_lobi.png');return a,k
def gir(a,k):
    a.click('#bBas')
    for g in(a,k): g.wait_for_selector('#hud:not([hidden])',timeout=90000);g.click('#bDev')
def hucum(b):
    a,k=ac(b,'hucum','kale');ok('Hücum seçilince harita Kale oldu',a.evaluate("B.sun.ayar.harita")=='kale' and k.evaluate("document.querySelectorAll('#hrt .hk').length")==1,yaz(a,'aAc'));ok('takım adları',yaz(a,'tkA')=='Batı' and yaz(k,'tkS')=='Doğu');ok('tur sayısı seçimi gizli',not gor(a,'aHd') and not gor(a,'aUz'))
    gir(a,k);bek(a,"B.ist.d?.faz==='don'&&B.ist.canli");time.sleep(.5);ok('ilk tur yazısı arena adı',yaz(a,'msj').startswith('MEYDAN'),yaz(a,'msj'));ok('şeritte yedi arena, ortadaki oynanan',a.evaluate("[...document.getElementById('hcm').children].map(e=>e.className).join()")=='a,a,a,o,s,s,s');ok('dondurmada mağaza açılıyor',a.evaluate("(B.ist.acMag(),B.ist.mag.acik)"));a.screenshot(path='cikti/t20_hucum_mag.png');a.evaluate("B.ist.kapaMag()");a.screenshot(path='cikti/t20_hucum_bas.png')
    don(a);bek(a,"B.ist.d.faz==='oyun'",10);a.evaluate("B.sun.mac.son+=9e5");r=a.evaluate("B.ist.arena().kule");IS(a,r[0]-1.1,r[1],r[2],-1.57);time.sleep(.6);ok('kulede E ipucu',a.evaluate("B.ist.kulYer()")=='kule' and 'Kuleyi almak' in yaz(a,'ipu'),yaz(a,'ipu'));ok('mağaza kapalı',not a.evaluate("B.ist.satAcik()"))
    IS(k,r[0]+6.5,0,r[2]+3.2,1.1);a.keyboard.down('KeyE');time.sleep(1.4);ok('ilerleme çubuğu',yaz(a,'ilr')=='Kule alınıyor' and .2<a.evaluate("B.ist.kulO")<.95,a.evaluate("B.ist.kulO"));ok('rakip de ilerlemeyi görüyor',k.evaluate("B.ist.kulO")>.2 and k.evaluate("B.ist.kl.b.visible"));a.evaluate("B.ist.pitch=.35");time.sleep(.25);a.screenshot(path='cikti/t20_hucum_al.png');k.screenshot(path='cikti/t20_hucum_al_k.png')
    bek(a,"B.ist.d.e.kule==='A'",8,'kule alınsın');a.keyboard.up('KeyE');time.sleep(1.2);ok('kule alındı, iki tarafta bayrak turuncu',all(g.evaluate("B.ist.d.e.kule==='A'&&B.ist.kl.tk==='A'&&B.ist.kl.y>.9") for g in(a,k)),yaz(k,'ipu'));ok('kule sahibine yeniden sorulmuyor',a.evaluate("B.ist.kulYer()") is None);IS(a,r[0]-6,0,r[2]+4,-.98);a.evaluate("B.ist.pitch=.16");time.sleep(.4);a.screenshot(path='cikti/t20_hucum_bayrak.png');k.screenshot(path='cikti/t20_hucum_bayrak_k.png')
    don(a);bek(a,"B.ist.d.faz==='son'",8);time.sleep(.3);ok('süre dolunca Batı kazandı',yaz(k,'msj').startswith('BATI KAZANDI'),yaz(k,'msj'));ok('tur sonunda arena değişmedi',a.evaluate("B.ist.d.e.ar")==3);don(a);bek(a,"B.ist.d.faz==='don'&&B.ist.d.tur===2",8);time.sleep(.6);ok('ikisi de sonraki arenada',a.evaluate("B.ist.d.e.ar")==4 and all(g.evaluate("(()=>{const k=B.ist.arena().k,g=B.ist.g;return g.x>k[0]&&g.x<k[2]})()") for g in(a,k)),yaz(a,'msj'));ok('yeni arenada bayrak yok',not a.evaluate("B.ist.kl.b.visible"))
    don(a);bek(a,"B.ist.d.faz==='oyun'",10);a.evaluate("(()=>{const m=B.sun.mac,[p,q]=[...m.pl.values()];m.oldur(q,p,'kurt',{hs:true})})()");time.sleep(.7);ok('rakip bitince geri sayım',yaz(a,'msj').startswith('KULEYİ AL') and 5<a.evaluate("(B.ist.d.son-B.ist.saat())/1000")<8.2,yaz(k,'msj'));a.screenshot(path='cikti/t20_hucum_say.png');a.evaluate("B.sun.mac.son+=9e5");r=a.evaluate("B.ist.arena().kule");IS(a,r[0]-1.1,r[1],r[2],-1.57);time.sleep(.4);a.keyboard.down('KeyE');bek(a,"B.ist.d.faz==='son'",8,'geri sayımda kule');a.keyboard.up('KeyE');ok('geri sayımda kule alınınca tur bitti',a.evaluate("B.ist.d.sk.join()")=='2,0',yaz(a,'msj'))
    a.evaluate("B.ist.skorA=true;B.ist.skor()");time.sleep(.5);a.screenshot(path='cikti/t20_hucum_tab.png');ok('skor tablosu',yaz(a,'skT').startswith('Batı 2'),yaz(a,'skK'));a.evaluate("B.ist.skorA=false;B.skorGoster(false)")
    don(a);bek(a,"B.ist.d.tur===3&&B.ist.d.faz==='don'",8);a.evaluate("B.sun.mac.hc.ar=6;B.sun.mac.durum()");time.sleep(.5);a.screenshot(path='cikti/t20_hucum_kale.png');don(a);bek(a,"B.ist.d.faz==='oyun'",8);a.evaluate("B.sun.mac.hc.kule='A'");don(a);bek(a,"B.ist.d.faz==='son'",8);don(a);bek(a,"B.ist.d.faz==='bitti'",8);time.sleep(.4);ok('rakip kaleyi alan maçı kazanıyor',yaz(k,'msj').startswith('MAÇI BATI KAZANDI'),yaz(k,'msj'));time.sleep(3);ok('maç sonu tablosu',yaz(k,'skB')=='Batı kazandı',yaz(k,'skB'));k.screenshot(path='cikti/t20_hucum_son.png')
def geri(b):
    a,k=ac(b,'geri','tashan',"{hedef:4,uz:1}");ok('tur ve uzatma seçimi var',gor(a,'aHd') and gor(a,'aUz'));gir(a,k);bek(a,"B.ist.d?.faz==='don'&&B.ist.canli");time.sleep(.5);ok('tur yazısı',"alanında kurulu" in yaz(k,'msj'),yaz(k,'msj'));ok('dört kart',a.evaluate("document.querySelectorAll('#krt [data-k]').length")==4 and gor(a,'krt'),yaz(a,'krt'));ok('para yazmıyor',not gor(a,'par'))
    a.screenshot(path='cikti/t20_geri_kart.png');n=a.evaluate("(B.ist.krt.n+1)%4");ad=a.evaluate(f"B.ist.krt.l[{n}]");a.keyboard.press(f'Digit{n+1}');time.sleep(.7);ok('sayı tuşu kartı değiştirdi',a.evaluate("B.ist.krt.n")==n and a.evaluate(f"(()=>{{const e=B.ist.env,l=B.ist.krt.l[{n}][1];return l.every(s=>s==='yelek'?e.zirh===100:s==='kask'?e.kask:e.bir?.s===s||e.iki?.s===s||e.el[s]>0)}})()") and a.evaluate("B.ist.sil") in ad[1],ad);ok('mağaza yok',not a.evaluate("(B.ist.acMag(),B.ist.mag.acik)"),yaz(a,'ipu'))
    don(a);bek(a,"B.ist.d.faz==='kurulu'",8);time.sleep(.4);ok('kartlar kalktı, bomba işliyor',not gor(a,'krt') and yaz(a,'sure')=='BOMBA');c=a.evaluate("B.ist.d.c4");IS(a,c['x']+9,c['y'],c['z'],0);IS(k,c['x']+.6,c['y'],c['z'],1.57);time.sleep(.6);ok('savunmada çözme ipucu',k.evaluate("B.ist.kulYer()")=='coz',yaz(k,'ipu'));k.screenshot(path='cikti/t20_geri_coz.png');k.keyboard.down('KeyE');time.sleep(.8);ok('çözme sürüyor',yaz(k,'ilr').startswith('Bomba çözülüyor'));a.evaluate("(()=>{const m=B.sun.mac,p=m.hepsi('A')[0],q=m.hepsi('S')[0];m.oldur(p,q,'pars',{})})()");bek(k,"B.ist.d.faz==='son'",3,'anında çözme');k.keyboard.up('KeyE');ok('saldırı bitince hemen çözüldü',k.evaluate("B.ist.d.sk.join()")=='0,1' and 'Bomba çözüldü' in yaz(k,'msj'),yaz(k,'msj'))
    don(a);bek(a,"B.ist.d.tur===2&&B.ist.d.faz==='don'",8);time.sleep(.5);ok('ikinci turda tam kartlar',a.evaluate("B.ist.krt.l.some(q=>q[1].some(s=>['kurt','sirtlan','kartal','kirkayak','fil','porsuk','cakal','atmaca'].includes(s)))"),yaz(a,'krt'));a.screenshot(path='cikti/t20_geri_kart2.png')
def yaris(b):
    a,k=ac(b,'yaris','cati');ok('takım adları',yaz(a,'tkA')=='Turuncu' and yaz(a,'tkS')=='Mavi');gir(a,k);bek(a,"B.ist.d?.faz==='oyun'&&B.ist.canli");time.sleep(.7);ok('başlangıç yazısı',yaz(a,'msj').startswith('SİLAH YARIŞI'),yaz(a,'msj'));S=a.evaluate("B.ist.d.e.sira");ok('ilk silah elde, seviye yazıyor',a.evaluate("B.ist.sil")==S[0] and yaz(a,'par').startswith('Seviye 1 / 16'),yaz(a,'par'));a.screenshot(path='cikti/t20_yaris_bas.png')
    O="(()=>{const m=B.sun.mac,p=m.pl.get(%s),q=m.pl.get(%s);if(!q.canli){q.dogT=0;m.tik(.03)}m.oldur(q,p,'%s',{})})()";A=a.evaluate('B.benId');K=k.evaluate('B.benId');a.evaluate(O%(A,K,S[0]));time.sleep(.5);ok('bir öldürme: nokta doldu',a.evaluate("document.querySelectorAll('#par .pp.d').length")==1 and a.evaluate("B.ist.sil")==S[0]);a.evaluate(O%(A,K,S[0]));time.sleep(.7);ok('ikinci öldürme: yeni silah elde',a.evaluate("B.ist.sil")==S[1] and yaz(a,'par').startswith('Seviye 2'),yaz(a,'par'));ok('üstte seviyeler',yaz(a,'skA')=='2' and yaz(a,'skS')=='1',yaz(a,'sag2'))
    a.evaluate(O%(K,A,'bicak'));time.sleep(.5);ok('bıçaklanan seviye kaybediyor',a.evaluate("B.ist.bk().sv")==0 and 'bıçakladı' in yaz(a,'ipu'),yaz(a,'ipu'));bek(a,"B.ist.canli",6)
    a.evaluate(f"(()=>{{const m=B.sun.mac,p=m.pl.get({A});p.sv=14;p.svk=1;m.T.donat(m,p);m.env(p);m.durum()}})()");time.sleep(.5);ok('15. seviyenin silahı',a.evaluate("B.ist.sil")==S[14],S[14]);a.evaluate(O%(A,K,S[14]));time.sleep(.8);ok('son seviye: altın bıçak',a.evaluate("B.ist.sil")=='bicak' and a.evaluate("B.ist.kapS('bicak')")==8 and yaz(k,'msj').startswith('ALTIN BIÇAK'),yaz(k,'msj'));a.screenshot(path='cikti/t20_yaris_altin.png');bek(k,"B.ist.canli",6);time.sleep(.3)
    a.evaluate("B.ist.skorA=true;B.ist.skor()");time.sleep(.4);ok('skor tablosunda seviye',"Seviye" in yaz(a,'skT'),yaz(a,'skK'));a.screenshot(path='cikti/t20_yaris_tab.png');a.evaluate("B.ist.skorA=false;B.skorGoster(false)");a.evaluate("for(const p of B.sun.mac.pl.values())p.koruma=0");y=a.evaluate("[B.ist.g.x,B.ist.g.y,B.ist.g.z]");z=a.evaluate("(()=>{const g=B.ist.g,w=B.ist.w;for(let i=0;i<16;i++){const a=i*.3927,x=g.x-Math.sin(a)*1.5,z=g.z-Math.cos(a)*1.5,o=w.isin(g.x,g.y+1,g.z,-Math.sin(a),0,-Math.cos(a),2.6);if(o.i<0)return [x,g.y,z,a]}})()")
    IS(k,*z[:3],z[3]+3.14159);a.evaluate(f"B.ist.yaw={z[3]};B.ist.pitch=0");time.sleep(.8);k.screenshot(path='cikti/t20_yaris_altin_k.png')
    for i in range(3):
        a.evaluate(NIS%1.2);a.evaluate("B.girdi.fare2=true");time.sleep(.2);a.evaluate("B.girdi.fare2=false");time.sleep(1.1)
        if a.evaluate("B.ist.d.faz")=='bitti': break
    ok('altın bıçakla vurup kazandı',a.evaluate("B.ist.d.faz")=='bitti' and yaz(k,'msj').startswith('BEDO KAZANDI'),yaz(k,'msj'));time.sleep(3);k.screenshot(path='cikti/t20_yaris_son.png')
def uzatma(b):
    a,k=ac(b,'bomba','cati',"{hedef:4,uz:1}");gir(a,k);bek(a,"B.ist.d?.faz==='don'&&B.ist.canli");tk=a.evaluate("B.ist.bk().tk")
    def tur(kaz): t=a.evaluate("B.ist.d.tur");don(a);bek(a,"B.ist.d.faz==='oyun'",8);a.evaluate(f"B.sun.mac.turBitir('{kaz}','oldu')");time.sleep(.2);don(a);bek(a,f"B.ist.d.tur==={t+1}&&B.ist.d.faz==='don'||B.ist.d.faz==='bitti'",8)
    for i in range(3): tur('A')
    time.sleep(.5);ok('devre: takım değişti',a.evaluate("B.ist.bk().tk")!=tk and yaz(a,'msj').startswith('DEVRE'),yaz(a,'msj'))
    for i in range(3): tur('A')
    time.sleep(.5);ok('3-3: uzatma yazısı, 10000 para',yaz(a,'msj').startswith('UZATMA') and a.evaluate("B.ist.env.para")==10000 and a.evaluate("B.ist.d.hedef")==6,yaz(a,'msj'));a.screenshot(path='cikti/t20_uzatma.png')
    tur('S');tur('A');time.sleep(.5);ok('uzatmada devre',yaz(a,'msj').startswith('UZATMADA DEVRE'),yaz(a,'msj'))
    e=a.evaluate("B.ist.bk().tk");tur(e);tur(e);time.sleep(.4);ok('uzatmayı alan maçı aldı',a.evaluate("B.ist.d.faz")=='bitti',a.evaluate("B.ist.d.sk.join()"))
sn=sunucu()
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG)
    for m in hep:
        print('---',m)
        try: globals()[m](b)
        except Exception as e: ok(m+' yarıda kaldı',False,str(e)[:600])
        for c in b.contexts: c.close()
    ok('sayfa hatası yok',not HATA,HATA[:3]);b.close()
sn.kill();print(f'{sum(son)}/{len(son)}')
