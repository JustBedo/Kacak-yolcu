# Sis: iki oyuncu, aynı delikler; bot görüşü; kareler. python3 test/t17.py [harita]
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open('test/t2.py').read())
har=sys.argv[1] if len(sys.argv)>1 else 'cati'
s=sunucu()
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a,k=baslat(b,har=har,ayar="{hedef:7,bot:0}")
    for g in(a,k): bek(g,"B.ist&&B.ist.d&&B.ist.d.faz==='oyun'",60,'oyun başlasın')
    print('a',D(a),'k',D(k))
    # ikisini karşı karşıya koy, ortaya sis at
    c={'cati':(20.9,.96,24.5),'tashan':(33.5,1.5,24)}[har]
    n=a.evaluate("""([x,y,z])=>{const N=B.sun.mac.nav,i=N.yakin(x,y,z,8);return [N.x[i],N.y[i],N.z[i]]}""",list(c));print('yer',n)
    a.evaluate("(()=>{const m=B.sun.mac;for(const p of m.pl.values()){p.el={sis:1,he:1};m.env(p)}})()")
    x,y,z=n; IS(a,x,y,z+5.5,0);IS(k,x,y,z-5.5,3.14159);time.sleep(.6)
    a.evaluate(f"(()=>{{const m=B.sun.mac,p=[...m.pl.values()][0];m.patlat({{tip:'sis',id:900,kim:p.id,x:{x},y:{y}+.05,z:{z}}})}})()");time.sleep(1.6)
    G="(()=>{const e=B.ist.ef,o=[];for(const d of e.duman.values())o.push([d.s.k.l.length,d.s.k.c,+d.s.t.toFixed(1)]);return o})()"
    print('duman a',a.evaluate(G),'k',k.evaluate(G),'oda',a.evaluate("B.sun.mac.duman.map(d=>[d.s.k.l.length,d.s.k.c,+d.s.t.toFixed(1)])"))
    ar=lambda g:g.evaluate("(()=>{const k=B.ist.kam,p=[...B.ist.k.values()].find(p=>p.id!==B.benId);let o=0;for(const s of B.ist.ef.sisler)o+=s.arada(k.x,k.y,k.z,p.ciz.x,p.ciz.y+1.3,p.ciz.z);return +o.toFixed(2)})()")
    od=lambda:a.evaluate("(()=>{const m=B.sun.mac,[p,q]=[...m.pl.values()];return [m.sisKeser(p.x,p.y+1.6,p.z,q.x,q.y+1.3,q.z),+m.duman.reduce((t,d)=>t+d.s.arada(p.x,p.y+1.6,p.z,q.x,q.y+1.3,q.z),0).toFixed(2)]})()")
    a.evaluate(NIS%1.2);k.evaluate(NIS%1.2);time.sleep(.4)
    print('aradaki duman (m): a',ar(a),'k',ar(k),'oda',od()); a.screenshot(path='cikti/s1.png');k.screenshot(path='cikti/s2.png')
    a.evaluate("B.ist.sec(B.ist.env.iki.s)");time.sleep(1);a.evaluate(NIS%1.3)
    a.evaluate("B.girdi.fare0=true");time.sleep(.25);a.evaluate("B.girdi.fare0=false");time.sleep(.12)
    print('ateşten sonra: a',ar(a),'k',ar(k),'oda',od(),'can',D(k)['can']); a.screenshot(path='cikti/s3.png');k.screenshot(path='cikti/s4.png');time.sleep(1.2);print('1.2 sn sonra: a',ar(a),'k',ar(k),'oda',od())
    a.evaluate(f"(()=>{{const m=B.sun.mac,p=[...m.pl.values()][0];for(const q of m.pl.values())q.can=100;m.patHasar=()=>{{}};m.patlat({{tip:'he',id:901,kim:p.id,x:{x}+.4,y:{y}+.05,z:{z}}})}})()");time.sleep(.6)
    print('el bombasından sonra: a',ar(a),'k',ar(k),'oda',od()); a.screenshot(path='cikti/s5.png');time.sleep(2.2);print('2.8 sn sonra: a',ar(a),'k',ar(k),'oda',od())
    IS(a,x,y,z+1,0);time.sleep(.5);a.screenshot(path='cikti/s6.png')
    a.evaluate(f"B.sun.mac.patlat({{tip:'molotof',id:902,kim:1,x:{x},y:{y}+.5,z:{z}}})");time.sleep(.3);print('sise atılan molotof, ateş sayısı',a.evaluate("B.sun.mac.ates.length"))
    bek(a,"B.ist.ef.duman.size===0",25,'sis bitsin');print('bitince: a',a.evaluate("[B.ist.ef.duman.size,B.ist.ef.sc.y.filter(y=>y.s).length,B.sun.mac.duman.length]"),'k',k.evaluate("B.ist.ef.duman.size"))
    print('hata',HATA);b.close()
s.kill()
