# Sesli sohbet: iki oyuncu, sahte mikrofon; ses gerçekten karşıya ulaşıyor mu, bas konuş ve susturma çalışıyor mu
exec(open('test/t2.py').read())
ARG=ARG+['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']
EN="(async()=>{const o={};for(const [id,q] of B.sesli.k){const r=await q.pc.getStats();for(const s of r.values())if(s.type==='inbound-rtp'&&s.kind==='audio')o[id]=[q.pc.connectionState,+(s.totalAudioEnergy||0).toFixed(4),s.packetsReceived,+(s.audioLevel||0).toFixed(3)]}return o})()"
sp=sunucu()
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a=sayfa(b,'A');a.fill('#ad','Bedo');a.click('#bKur');a.wait_for_selector('#lobi:not([hidden])');u=a.evaluate('location.hash');g=[a]
    for ad in ('Musa','Efe'):
        k=sayfa(b,ad[0],ek=u);k.fill('#ad',ad);k.click('#bDav');k.wait_for_selector('#lobi:not([hidden])',timeout=20000);g.append(k)
    a,k,e=g;time.sleep(1.5);print('mikrofon kapalıyken bağlantı',a.evaluate('B.sesli.k.size'),k.evaluate('B.sesli.k.size'));a.click('#bMik');time.sleep(4);print('A açtı',a.evaluate('B.sesli.acik'),a.inner_text('#mikA'),'| bağlantılar',[x.evaluate("[...B.sesli.k].map(([i,q])=>i+':'+q.pc.connectionState)") for x in g])
    for x in g: print('  gelen ses',x.evaluate(EN))
    print('--- A, V basılı');a.keyboard.down('KeyV');time.sleep(2.5);print('A gönderiyor',a.evaluate('B.sesli.kon'),'K duyuyor',k.evaluate(EN),'E duyuyor',e.evaluate(EN),'gösterge',k.evaluate("[...document.querySelectorAll('[data-hop]')].map(q=>q.innerHTML?1:0)"));k.screenshot(path='cikti/s12.png');a.keyboard.up('KeyV');time.sleep(1);x1=k.evaluate(EN);time.sleep(1.5);x2=k.evaluate(EN);print('bıraktı',a.evaluate('B.sesli.kon'),x1,x2,k.evaluate("[...document.querySelectorAll('[data-hop]')].map(q=>q.innerHTML?1:0)"))
    print('--- K de açar, takım kipi, maç');k.click('#bMik');time.sleep(2);a.click('[data-a=ses] [data-v=takim]');a.evaluate("B.sun.ayar.harita='cati';B.sun.ayar.bot=0;B.sun.lobi()");time.sleep(.5);a.click('#bBas')
    for x in g: x.wait_for_selector('#hud:not([hidden])',timeout=60000)
    time.sleep(1);print('mikrofon düğmesi',a.inner_text('#bMik2'),a.inner_text('#dSl'));a.click('#bDev');k.click('#bDev');e.click('#bDev');print('takımlar',[x.evaluate('B.ist.bk().tk') for x in g]);a.keyboard.down('KeyV');time.sleep(2);print('A konuşuyor; duyanlar K,E:',k.evaluate("B.sesli.konusan.size"),e.evaluate("B.sesli.konusan.size"),'iz açık',a.evaluate("[...B.sesli.k].map(([i,q])=>[i,q.iz?.enabled])"),'HUD',k.inner_text('#kons'),'|',e.inner_text('#kons'));[x.screenshot(path=f'cikti/s12{i}.png') for i,x in enumerate(g)];a.keyboard.up('KeyV')
    print('--- sürekli açık');a.evaluate("B.ayar.sesMod='acik';B.sesli.ayarla(.9,'acik')");time.sleep(2);print('kon',a.evaluate('B.sesli.kon'),'düzey',a.evaluate('B.sesli.duz'));print('--- E çıkar');e.close();time.sleep(2);print(a.evaluate('B.sesli.k.size'),k.evaluate('B.sesli.k.size'));a.evaluate("B.sesli.kapaMik()");time.sleep(1);print('mik kapandı',k.evaluate("B.lobiD.k.map(q=>[q.ad,q.mik])"));b.close()
finally: sp.kill()
print('hatalar',HATA)
