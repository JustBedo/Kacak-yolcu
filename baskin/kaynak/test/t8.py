# Gerçek kullanıcı yolu: fare kilidi, tam ekran, klavye ve fare olayları (BASKIN_TEST yok)
exec(open('test/oyna.py').read())
def bek(g,js,t=30):
    try: g.wait_for_function(js,timeout=t*1000);return True
    except Exception as e: print('  ZAMAN AŞIMI',js[:90]);return False
S="(()=>({kilit:B.kilitli,tam:!!document.fullscreenElement,dura:!document.getElementById('dura').hidden,x:+B.ist.g.x.toFixed(2),z:+B.ist.g.z.toFixed(2),yaw:+B.ist.yaw.toFixed(2),mer:B.ist.mer()?.m,sil:B.ist.sil,cuk:B.ist.g.egik,mag:B.ist.mag.acik,can:B.ist.canli}))()"
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);c=b.new_context(viewport={'width':1280,'height':720});a=c.new_page();a.on('pageerror',lambda e:HATA.append(str(e)));a.on('console',lambda m:HATA.append(m.text) if m.type=='error' else None)
    a.add_init_script("window.BASKIN_AG={mqtt:[],peer:null}");a.goto(URL);a.wait_for_function('window.B&&B.h',timeout=60000);a.fill('#ad','Bedo');a.click('#bTek');a.wait_for_selector('#lobi:not([hidden])');a.click('[data-h=cati]');time.sleep(1);a.click('#bBas');a.wait_for_selector('#hud:not([hidden])',timeout=60000);print('girişte',a.evaluate(S));a.click('#bDev');time.sleep(1.2);print('tıkladıktan sonra',a.evaluate(S))
    bek(a,"B.ist.d.faz==='oyun'",25);s0=a.evaluate(S);a.keyboard.down('KeyW');time.sleep(.8);a.keyboard.up('KeyW');print('W',s0['x'],s0['z'],'->',a.evaluate(S));a.mouse.move(640,360);a.mouse.move(760,360,steps=6);time.sleep(.2);print('fare',a.evaluate(S));a.mouse.down();time.sleep(.3);a.mouse.up();print('ateş',a.evaluate(S));a.keyboard.down('KeyC');time.sleep(.3);print('çömel',a.evaluate(S));a.keyboard.up('KeyC')
    a.keyboard.press('Digit3');time.sleep(.2);print('bıçak',a.evaluate(S));a.keyboard.press('KeyQ');time.sleep(.2);print('Q',a.evaluate(S));a.keyboard.down('Tab');time.sleep(.3);print('skor',a.is_visible('#skr'));a.keyboard.up('Tab');time.sleep(.1);print('skor',a.is_visible('#skr'))
    a.keyboard.press('KeyY');time.sleep(.2);a.keyboard.type('selam w a s d');a.keyboard.press('Enter');time.sleep(.4);print('sohbet',a.inner_text('#sohl'),a.evaluate(S))
    a.evaluate("document.exitPointerLock()");time.sleep(.5);print('Esc benzeri',a.evaluate(S));a.screenshot(path='cikti/s8.png');time.sleep(1.2);a.click('#bDev');time.sleep(.8);print('dönüş',a.evaluate(S));b.close()
print('hatalar',HATA)
