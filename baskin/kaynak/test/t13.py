# Telefon: dikey/yatay menü, lobi, maç içi dokunmatik kumanda (çoklu dokunuş), mağaza, duraklatma
exec(open('test/oyna.py').read())
from PIL import Image
import io
AD=sys.argv[1] if len(sys.argv)>1 else 'Pixel 7'
def cek(g): return Image.open(io.BytesIO(g.screenshot())).convert('RGB')
def bek(g,js,t=30):
    try: g.wait_for_function(js,timeout=t*1000);return True
    except Exception: print('  ZAMAN AŞIMI',js[:90]);return False
im={}
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);d=dict(p.devices[AD]);d['device_scale_factor']=1.5
    c=b.new_context(**d);c.add_init_script(INIT.replace('window.BASKIN_TEST=1;','')+";addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#uya{display:none!important}';document.head.append(s)});localStorage.setItem('baskin_ayar',JSON.stringify({kalite:1}))");a=c.new_page();a.on('pageerror',lambda e:(HATA.append(str(e)),print('HATA',str(e)[:300])));a.goto(URL+'#ABC234');a.wait_for_function('window.B&&B.h',timeout=60000);print('dk',a.evaluate('B.dk'),a.evaluate("[innerWidth,innerHeight]"));time.sleep(.6);im['menu_dik']=cek(a);a.evaluate("history.replaceState(null,'',location.pathname)");a.reload();a.wait_for_function('window.B&&B.h',timeout=60000);a.fill('#ad','Bedo');a.evaluate('document.activeElement.blur()');a.tap('#bTek');a.wait_for_selector('#lobi:not([hidden])');time.sleep(.6);a.evaluate("B.agli=true;B.lobiD&&0");im['lobi_dik']=cek(a)
    v=d['viewport'];a.set_viewport_size({'width':max(v.values()),'height':min(v.values())});time.sleep(.6);im['lobi_yat']=cek(a);a.tap('#bAyar2');time.sleep(.3);im['ayar']=cek(a);a.tap('#bAyK');a.evaluate("B.sun.ayar.harita='tashan';B.sun.ayar.bot=1;B.sun.lobi()");time.sleep(.4);a.evaluate("document.getElementById('bBas').scrollIntoView()");a.tap('#bBas');a.wait_for_selector('#hud:not([hidden])',timeout=60000);time.sleep(.5);im['gir']=cek(a);a.tap('#bDev');time.sleep(1);print('oyunda',a.evaluate('B.kilitli'));im['hud_don']=cek(a);a.tap('[data-d=sat]');time.sleep(.5);im['magaza']=cek(a);a.tap('[data-al=dogan]') if a.is_visible('[data-al=dogan]') else None;time.sleep(.4);a.tap('#mKap');time.sleep(.3);print('mağaza kapalı',a.evaluate('B.ist.mag.acik'),'silah',a.evaluate('B.ist.sil'))
    bek(a,"B.ist.d.faz==='oyun'",30);cd=c.new_cdp_session(a);W,H=a.evaluate("[innerWidth,innerHeight]")
    def dok(t,pts): cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
    s0=a.evaluate("[B.ist.g.x,B.ist.g.z,B.ist.yaw,B.ist.mer().m]");dok('touchStart',[(1,W*.16,H*.66)]);dok('touchMove',[(1,W*.16,H*.40)]);time.sleep(.5);dok('touchStart',[(1,W*.16,H*.40),(2,W*.62,H*.4)])
    for i in range(8): dok('touchMove',[(1,W*.16,H*.40),(2,W*.62-i*10,H*.4)]);time.sleep(.05)
    time.sleep(.3);im['yuru']=cek(a);s1=a.evaluate("[B.ist.g.x,B.ist.g.z,B.ist.yaw,B.ist.mer().m,B.dokun.jx,B.dokun.jy]");print('yürü + bak',s0,'->',[round(q,2) for q in s1]);dok('touchEnd',[(1,W*.16,H*.40)])
    r=a.evaluate("(()=>{const q=document.querySelector('[data-d=ates]').getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2]})()");dok('touchStart',[(1,W*.16,H*.40),(3,*r)]);time.sleep(.6);im['ates']=cek(a);print('ateş',a.evaluate("[B.girdi.fare0,B.ist.mer().m]"));dok('touchEnd',[]);time.sleep(.2);print('bıraktı',a.evaluate("[B.girdi.fare0,B.dokun.jx,B.dokun.jy]"))
    a.tap('[data-d=com]');time.sleep(.4);print('çömel',a.evaluate('B.ist.g.egik'));a.tap('[data-d=com]');a.tap('#slh [data-id=bicak]');time.sleep(.4);print('silah',a.evaluate('B.ist.sil'));a.evaluate("(()=>{const m=B.sun.mac.pl.get(1);m.bir={s:'kartal',m:5,y:2};m.el={he:1,flas:2,sis:1,molotof:0};m.c4=true;B.sun.mac.c4={d:'tas',t:1};B.sun.mac.env(m)})()");time.sleep(.5);a.evaluate("B.ist.sec('kartal')");time.sleep(1.8);a.tap('[data-d=nis]');time.sleep(.5);im['durbun']=cek(a);print('dürbün',a.evaluate('B.ist.zum'));
    # nişan yardımı: rakibi önüne koy, sürükleyince yavaşlamalı; rakip kayınca nişan kısmen izlemeli; kendiliğinden ateş
    print('yardım',a.evaluate("""(async()=>{const i=B.ist,m=B.sun.mac,q=[...m.pl.values()].find(p=>p.tk==='S');for(const b of B.sun.bot.l.values()){b.tik=()=>{}}const me=m.pl.get(1);i.sec('dogan');const f=[-Math.sin(i.yaw),-Math.cos(i.yaw)];q.x=i.g.x+f[0]*.0+1.2*0;const bos=[];for(let u=3;u<14;u+=1){const X=i.g.x+f[0]*u,Z=i.g.z+f[1]*u;if(i.w.gorur(i.kam.x,i.kam.y,i.kam.z,X,i.g.y+1.2,Z))bos.push([X,Z])}
      let yaw0=i.yaw;if(!bos.length){for(let a=0;a<6.28;a+=.2){const X=i.g.x-Math.sin(a)*8,Z=i.g.z-Math.cos(a)*8;if(i.w.gorur(i.kam.x,i.kam.y,i.kam.z,X,i.g.y+1.2,Z)){bos.push([X,Z]);i.yaw=a;break}}}const [X,Z]=bos[bos.length-1];q.x=X;q.y=i.g.y;q.z=Z;q.canli=true;await new Promise(c=>setTimeout(c,1500));i.pitch=-.05;await new Promise(c=>setTimeout(c,400));const r={surt:i.surt,yar:i.yar?.id,hedef:q.id};const y0=i.yaw;q.x+=Math.cos(i.yaw)*.8;q.z-=Math.sin(i.yaw)*.8;await new Promise(c=>setTimeout(c,900));r.izleme=+(i.yaw-y0).toFixed(3);r.gercek=+(Math.atan2(-(q.x-i.g.x),-(q.z-i.g.z))-y0).toFixed(3);i.yaw=Math.atan2(-(q.x-i.g.x),-(q.z-i.g.z));B.ayar.otoAtes=true;const m0=i.mer().m,c0=q.can;await new Promise(c=>setTimeout(c,1500));r.oto=[m0,i.mer()?.m,c0,q.can];B.ayar.otoAtes=false;return r})()"""));
    a.tap('#ust');time.sleep(.4);im['skor']=cek(a);a.tap('#ust');a.tap('[data-d=dur]');time.sleep(.4);im['dura']=cek(a);print('durdu',a.evaluate('B.kilitli'));b.close()
print('hatalar',HATA)
ad=[k for k in im if not k.endswith('dik')];w=800;R=[im[k].resize((w,int(im[k].height*w/im[k].width)),Image.LANCZOS) for k in ad];h=R[0].height;s=Image.new('RGB',(w*2,h*((len(R)+1)//2)))
for i,x in enumerate(R): s.paste(x,(i%2*w,i//2*h))
s.save('cikti/s13.jpg',quality=88);D=[im[k] for k in im if k.endswith('dik')];h=900;D=[x.resize((int(x.width*h/x.height),h),Image.LANCZOS) for x in D];s=Image.new('RGB',(sum(x.width for x in D)+10,h));x0=0
for x in D: s.paste(x,(x0,0));x0+=x.width+10
s.save('cikti/s13d.jpg',quality=88);print(ad)
