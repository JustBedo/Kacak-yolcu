# Dış çizgi ve ölünce birinci şahıstan izleme:  python3 test/t22.py [harita]
exec(open('test/t2.py').read())
har=sys.argv[1] if len(sys.argv)>1 else 'tashan'
def tamam(ad,v,x=''): print(('geçti ' if v else 'KALDI ')+ad,x)
IZ="(()=>{const i=B.ist,p=i.gozde;if(!p)return null;const s=B.sun.mac.pl.get(p.id);return {ad:p.ad,u:+Math.hypot(i.kam.x-p.ciz.x,i.kam.z-p.ciz.z).toFixed(3),y:+(i.kam.y-p.ciz.y).toFixed(2),cuk:p.ciz.cuk,sil:i.elde.id,gercek:s.sil,gorunen:p.gor.kok.visible,elde:i.elde.kok.visible,zum:p.ciz.zum,can:document.querySelector('#hC').children[1].textContent,scan:p.can,tk:p.tk===i.bk().tk,an:i.elde.an&&i.elde.an.ad}})()"
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG)
    for ad,ek in (('pc',dict(viewport={'width':1366,'height':768})),('tel',dict(viewport={'width':844,'height':390},has_touch=True,is_mobile=True,device_scale_factor=2))):
        c=b.new_context(**ek);c.add_init_script(INIT);g=c.new_page();g.on('pageerror',lambda e:(HATA.append(str(e)),print('  HATA',str(e)[:200])));g.goto(URL);g.wait_for_function('window.B&&B.h',timeout=60000)
        g.fill('#ad','Bedo');g.evaluate("document.getElementById('bTek').click()");g.wait_for_selector('#lobi:not([hidden])');time.sleep(.6);g.evaluate(f"B.sun.ayar.harita='{har}';B.sun.ayar.boy=5;B.sun.ayar.bot=3;B.sun.lobi()");time.sleep(1)
        g.evaluate("document.getElementById('bBas').click()");bek(g,"B.ist&&B.ist.d&&B.ek==='hud'&&B.sun.mac.pl.size===10",90);time.sleep(1.5);g.evaluate("document.getElementById('bDev').click()");time.sleep(1)
        g.evaluate("(()=>{const i=B.ist,p=[...i.k.values()].filter(p=>p.id!==B.benId&&p.tk===i.bk().tk&&p.ciz).sort((a,b)=>Math.hypot(a.ciz.x-i.g.x,a.ciz.z-i.g.z)-Math.hypot(b.ciz.x-i.g.x,b.ciz.z-i.g.z))[1];i.yaw=Math.atan2(-(p.ciz.x-i.g.x),-(p.ciz.z-i.g.z));i.pitch=-.05})()");time.sleep(1);g.screenshot(path=f'cikti/t22_{ad}_dost.png')
        tamam('çizgi renkleri',g.evaluate("[...B.ist.k.values()].filter(p=>p.gor&&p.ciz).every(p=>p.gor.czR===(p.tk===B.ist.bk().tk?'#4dff7c':'#ff4a38'))"))
        bek(g,"B.ist.d.faz==='oyun'",60);time.sleep(4);g.evaluate("(()=>{const m=B.sun.mac,v=m.pl.get(B.benId);v.can=0;m.oldur(v,v,'he',{});m.hasar=()=>{};m.son+=9e5})()");bek(g,'!B.ist.canli',5);bek(g,'B.ist.gozde',12);time.sleep(1)
        kap=[]
        for i in range(5):
            s=g.evaluate(IZ);kap.append(s);
            if i<4: g.screenshot(path=f'cikti/t22_{ad}_iz{i}.png')
            g.evaluate('B.ist.izSonraki(1)');time.sleep(1.2)
        for s in kap: print('  ',s)
        k=[s for s in kap if s]
        tamam('göz hizasında',k and all(s['u']<.05 and 1.0<s['y']<1.8 for s in k));tamam('gövdesi gizli, silahı elde',all(not s['gorunen'] and (s['elde'] or s['zum']) for s in k));tamam('silah doğru',sum(s['sil']==s['gercek'] for s in k)>=len(k)-1);tamam('yalnız takım',all(s['tk'] for s in k));tamam('kişi değişiyor',len({s['ad'] for s in k})>1);tamam('can onun canı',all(int(s['can'])<=100 and int(s['can'])>0 for s in k))
        # ateş edince elde teper
        g.evaluate("(()=>{const i=B.ist;window.AT=0;const a=i.elde.ates.bind(i.elde);i.elde.ates=s=>{window.AT++;a(s)}})()");o=0
        for q in range(40):
            if g.evaluate("window.AT>0"): o=1;g.screenshot(path=f'cikti/t22_{ad}_ates.png');break
            if g.evaluate("B.ist.canli||B.ist.d.faz!=='oyun'&&B.ist.d.faz!=='kurulu'"): break
            time.sleep(1)
        tamam('izlenenin ateşi görünüyor',o)
        g.evaluate("(()=>{const m=B.sun.mac,q=B.ist.gozde;window.ESK=q&&q.id;if(q){const v=m.pl.get(q.id);v.can=0;m.oldur(v,v,'he',{})}})()");time.sleep(.9);tamam('ölünce sıradakine geçti',g.evaluate("B.ist.canli||!B.ist.izAday().length||!!B.ist.gozde&&B.ist.gozde.id!==window.ESK"))
        g.evaluate("B.sun.mac.turBitir('A','sure')");bek(g,'B.ist.canli',30);time.sleep(.6);tamam('yeni turda kendi silahı',g.evaluate("B.ist.canli&&!B.ist.gozde&&!B.ist.izO&&B.ist.elde.id===B.ist.sil&&B.ist.elde.kok.visible"),g.evaluate("[B.ist.sil,B.ist.elde.id]"))
        c.close()
    print('hata',HATA);b.close()
