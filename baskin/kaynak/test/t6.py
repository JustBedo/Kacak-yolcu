exec(open('test/t2.py').read())
from PIL import Image;import io
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a=sayfa(b,'A',w=1200,h=675);a.fill('#ad','Bedo');a.click('#bTek');a.wait_for_selector('#lobi:not([hidden])');a.evaluate("Object.assign(B.sun.ayar,{harita:'tashan',bot:1,boy:1,mod:'bomba'});B.sun.lobi()");time.sleep(.5);a.click('#bBas');a.wait_for_selector('#hud:not([hidden])',timeout=60000);a.click('#bDev');a.evaluate("(()=>{for(const b of B.sun.bot.l.values())b.tik=()=>{}})()");bek(a,"B.ist.d.faz==='oyun'",30);im=[]
    a.evaluate("B.sun.mac.son+=9e6;(()=>{const q=[...B.sun.mac.pl.values()].find(p=>p.bot);q.x=33.6;q.y=1.52;q.z=15.4;q.yaw=3.4;q.sil='pars';q.bay=5;q.can=9999;const m=B.sun.mac.pl.get(1);m.el={he:1,flas:2,sis:1,molotof:1};m.para=16000;B.sun.mac.env(m)})()")
    def cek(ad): im.append(Image.open(io.BytesIO(a.screenshot())).convert('RGB').resize((800,450),Image.LANCZOS))
    def at(tip,yaw,pit,guc=17.2): a.evaluate(f"(()=>{{const k=B.ist.kam,c=Math.cos({pit});B.gonder({{t:'el',tip:'{tip}',o:[k.x,k.y,k.z],v:[-Math.sin({yaw})*c*{guc},Math.sin({pit})*{guc},-Math.cos({yaw})*c*{guc}]}})}})()")
    IS(a,31.6,1.5,24.6,0);time.sleep(.5);cek('uzak');IS(a,33,1.5,18.8,0);a.evaluate(NIS%'1.2');time.sleep(.4);cek('yakin')
    IS(a,31.6,1.5,24.6,0);a.evaluate("(()=>{const m=B.sun.mac.pl.get(1);m.bir={s:'kartal',m:5,y:30};B.sun.mac.env(m);B.sun.mac.gonder(1,{t:'aldin',s:'kartal'})})()");time.sleep(1.6);cek('kartal');a.evaluate(NIS%'1.3');a.evaluate("B.girdi.fare2=true");time.sleep(.3);a.evaluate("B.girdi.fare2=false");time.sleep(.3);cek('durbun');a.evaluate("B.girdi.fare0=true");time.sleep(.12);cek('ates');a.evaluate("B.girdi.fare0=false")
    a.evaluate("B.ist.tus('Digit3')");time.sleep(.6);at('sis',0,.1,9);time.sleep(3.4);cek('sis');at('molotof',.35,.05,9);time.sleep(1.6);cek('ates');at('he',-.3,.1,9);bek(a,"B.ist.ef.p.length>40",5);cek('he');at('flas',0,.2,8);time.sleep(1.72);cek('flas');time.sleep(.8);cek('flas2')
    n=len(im);s=Image.new('RGB',(1600,450*((n+1)//2)));im=[im[i] for i in (2,3,4,6,7,1)];s=Image.new('RGB',(1600,1350));[s.paste(x,(i%2*800,i//2*450)) for i,x in enumerate(im)];s.save('cikti/s6.jpg',quality=85);b.close()
print('hatalar',HATA)
