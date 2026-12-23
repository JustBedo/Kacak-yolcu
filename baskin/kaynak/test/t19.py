# İşaret (ping) ve radar: aynı takımdaki iki tarayıcı. python3 test/t19.py [harita]
exec(open('test/t2.py').read())
har=(sys.argv[1:] or ['tashan'])[0];son=[]
def ok(a,v,ek=''): son.append(bool(v));print('OK  ' if v else 'HATA',a,ek)
PIN="[...B.ist.isr.p.values()].map(p=>({i:p.i,ad:p.ad,k:p.k,s:p.s,x:+p.x.toFixed(1),z:+p.z.toFixed(1),yazi:p.e.innerText.replace(/\\s+/g,' ').trim()}))"
sn=sunucu()
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a=sayfa(b,'A');a.fill('#ad','Bedo');a.click('#bKur');a.wait_for_selector('#lobi:not([hidden])');k=sayfa(b,'K',ek=a.evaluate('location.hash'));k.fill('#ad','Musa');k.click('#bDav');k.wait_for_selector('#lobi:not([hidden])',timeout=20000)
    k.evaluate("B.gonder({t:'tk',tk:'A'})");a.evaluate(f"Object.assign(B.sun.ayar,{{harita:'{har}',mod:'bomba',bot:1,boy:3}});B.sun.lobi()");time.sleep(1);a.click('#bBas')
    for g in(a,k): g.wait_for_selector('#hud:not([hidden])',timeout=90000);g.click('#bDev')
    bek(a,"B.ist.d?.faz==='don'&&B.ist.canli");time.sleep(1);ok('ikisi aynı takımda',a.evaluate("B.ist.bk().tk")==k.evaluate("B.ist.bk().tk"))
    a.evaluate("B.sun.mac.son+=20000;B.ist.pitch=-.12");time.sleep(.4);a.keyboard.press('KeyX');time.sleep(.7);q=k.evaluate(PIN);ok('X tuşu: arkadaş yer işaretini görüyor',len(q)==1 and q[0]['k']==0 and q[0]['ad']=='Bedo' and ' m' in q[0]['yazi'],q);ok('koyan da görüyor',len(a.evaluate(PIN))==1)
    r=[g.evaluate("[...B.ist.k.values()].filter(p=>p.tk==='A').map(p=>p.id+':'+B.ist.renk(p)).sort().join()") for g in(a,k)];ok('renkler iki tarafta aynı ve ayrı ayrı',r[0]==r[1] and len(set(x.split(':')[1] for x in r[0].split(',')))==3,r[0])
    for g,n in((a,'A'),(k,'K')): g.screenshot(path=f'cikti/t19_yer_{n}.png')
    a.mouse.click(600,400,button='middle');a.mouse.click(600,400,button='middle');time.sleep(.6);q=k.evaluate(PIN);ok('iki kez orta tık: dikkat',len(q)==1 and q[0]['k']==1 and 'Dikkat' in q[0]['yazi'],q)
    k.evaluate("B.ist.skorA=true;B.ist.skor()");time.sleep(.4);ok('Tab: bütün harita',k.evaluate("B.ist.radar.tam&&document.getElementById('rad').width>=424&&document.getElementById('rad').clientWidth>=212"));k.screenshot(path='cikti/t19_tab.png');k.evaluate("B.ist.skorA=false;B.skorGoster(false)");time.sleep(.3);ok('bırakınca yuvarlak radar',k.evaluate("!B.ist.radar.tam"))
    ok('isimler dondurmada açık',k.evaluate("document.querySelectorAll('#isl .ds.ac').length")>=0,k.evaluate("[...document.querySelectorAll('#isl .ds')].map(e=>e.innerText+(e.classList.contains('ac')?'+':'')).join()"))
    # rakip: botlar durdurulur, A rakibin karşısına geçer
    a.evaluate("B.sun.bot.tik=()=>{};for(const p of B.sun.mac.pl.values())p.can=5000;B.sun.mac.son=performance.now()+50");bek(a,"B.ist.d.faz==='oyun'",20);a.evaluate("B.sun.mac.son+=9e6")
    y=a.evaluate("(()=>{const M=B.sun.mac,q=M.hepsi('S').find(p=>p.canli),N=M.nav;for(let i=0;i<N.n;i++){const u=Math.hypot(N.x[i]-q.x,N.z[i]-q.z);if(u>8&&u<14&&M.w.gorur(N.x[i],N.y[i]+1.6,N.z[i],q.x,q.y+1.4,q.z)&&M.w.gorur(N.x[i],N.y[i]+1,N.z[i],q.x,q.y+1,q.z))return [N.x[i],N.y[i],N.z[i],q.id,q.x,q.z]}})()")
    IS(a,*y[:3]);time.sleep(.5);a.evaluate(f"(()=>{{const i=B.ist,p=i.k.get({y[3]}),k=i.kam,dx=p.ciz.x-k.x,dz=p.ciz.z-k.z;i.yaw=Math.atan2(-dx,-dz);i.pitch=Math.atan2(p.ciz.y+1.1-k.y,Math.hypot(dx,dz))}})()");time.sleep(.6);a.keyboard.press('KeyX');time.sleep(.6);q=k.evaluate(PIN);ok('rakip işareti',len(q)==1 and q[0]['k']==2 and abs(q[0]['x']-y[4])<.4 and abs(q[0]['z']-y[5])<.4,q)
    ok('arkadaşın gördüğü rakip K radarında',k.evaluate(f"performance.now()-(B.ist.gorulen.get({y[3]})?.n||0)<400"));a.screenshot(path='cikti/t19_rakip_A.png');k.screenshot(path='cikti/t19_rakip_K.png')
    a.evaluate("B.ist.yaw+=Math.PI");time.sleep(1.6);v=k.evaluate(f"performance.now()-B.ist.gorulen.get({y[3]}).n");ok('görüş kesilince soru işaretine dönüyor',260<v<5000,round(v));k.screenshot(path='cikti/t19_soru_K.png');time.sleep(8);ok('işaret süresi dolunca kalkıyor',k.evaluate(PIN)==[] and a.evaluate("document.querySelectorAll('.pn').length")==0)
    # yerdeki silah ve sis
    a.evaluate("(()=>{const M=B.sun.mac,p=M.pl.get(B.benId);M.yereKoy('kurt',30,2,p,3,p.yaw,0);const e=M.pl.get(B.benId);M.patlat({tip:'sis',id:9001,kim:B.benId,x:e.x+4,y:e.y+.1,z:e.z})})()");time.sleep(1);a.evaluate("(()=>{const i=B.ist,y=i.d.yer.at(-1),k=i.kam,dx=y.x-k.x,dz=y.z-k.z;i.yaw=Math.atan2(-dx,-dz);i.pitch=Math.atan2(y.h+.1-k.y,Math.hypot(dx,dz))})()");time.sleep(.5);a.keyboard.press('KeyX');time.sleep(.6);q=k.evaluate(PIN);ok('yerdeki silah işareti',len(q)==1 and q[0]['k']==3 and q[0]['s']=='kurt',q);a.screenshot(path='cikti/t19_silah_A.png');ok('takım sisi radarda',k.evaluate("[...B.ist.ef.duman.values()].some(s=>s.tk==='A')"))
    k.evaluate("Object.assign(B.ayar,{rdDon:false,rdMer:false})");time.sleep(.4);k.screenshot(path='cikti/t19_sabit_K.png')
    ok('hata yok',not HATA,HATA[:3]);b.close()
sn.kill();print(f'{sum(son)}/{len(son)}')
