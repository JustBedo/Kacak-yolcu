# Doğuş, bot adları ve zorluğu, konuşan göstergesi:  python3 test/t21.py [harita]
exec(open('test/t2.py').read())
har=sys.argv[1] if len(sys.argv)>1 else 'cati'
def tamam(ad,v,x=''): print(('geçti ' if v else 'KALDI ')+ad,x)
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG)
    for ad,ek in (('pc',dict(viewport={'width':1366,'height':768})),('tel',dict(viewport={'width':844,'height':390},has_touch=True,is_mobile=True,device_scale_factor=2))):
        c=b.new_context(**ek);c.add_init_script(INIT);g=c.new_page();g.on('pageerror',lambda e:HATA.append(str(e)));g.goto(URL);g.wait_for_function('window.B&&B.h',timeout=60000)
        g.fill('#ad','Bedo');g.evaluate("document.getElementById('bTek').click()");g.wait_for_selector('#lobi:not([hidden])');time.sleep(.6)
        tamam('varsayılan zorluk Kolay',g.evaluate("document.querySelector('[data-a=bot] .sec').textContent")=='Kolay')
        g.evaluate(f"B.sun.ayar.harita='{har}';B.sun.ayar.boy=5;B.sun.lobi()");time.sleep(1);g.screenshot(path=f'cikti/t21_{ad}_lobi.png');tamam('lobi taşmıyor',g.evaluate("[...document.querySelectorAll('.ays,.ays>div')].every(e=>e.getBoundingClientRect().right<=innerWidth+1)"))
        g.evaluate("document.getElementById('bBas').click()");bek(g,"B.ist&&B.ist.d&&B.ek==='hud'&&B.sun.mac.pl.size===10",90);time.sleep(1.5)
        g.screenshot(path=f'cikti/t21_{ad}_dur.png');g.evaluate("document.querySelector('#dBz [data-v=\"4\"]').click()");time.sleep(.3);tamam('maçta zorluk değişti',g.evaluate("B.sun.ayar.bot===4&&[...B.sun.bot.l.values()].every(b=>b.z.tepki<520)&&document.querySelector('#dBz .sec').textContent==='Zor'"))
        a=g.evaluate("[...B.sun.mac.pl.values()].filter(p=>p.bot).map(p=>p.ad)");tamam('bot adları',len(a)==9 and all(x.startswith('BOT ') for x in a) and 'BOT Mehmet' not in a,a)
        g.evaluate("document.getElementById('bDev').click()");time.sleep(1);g.evaluate("for(const p of B.lobiD.k)0;const k=B.lobiD.k;k.push({id:98,ad:'Harun',tk:'A',mik:1},{id:99,ad:'Abdülmecid',tk:'S',mik:1});B.sesli.konusan.set(98,1);B.sesli.konusan.set(99,1);B.lobiD.k=k;B.sun.lobi=()=>{};B.sesli.o.ciz()");g.screenshot(path=f'cikti/t21_{ad}_oyun.png');tamam('konuşanlar görünüyor',g.evaluate("document.querySelectorAll('#kons div').length")==2)
        c.close()
    print('hata',HATA);b.close()
