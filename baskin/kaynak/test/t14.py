# silahlar: satın alma menüsü, geri verme, şarjör kuralı, bütün silahların elde görünüşü
exec(open('test/t2.py').read())
import io
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a=sayfa(b,'A',w=1280,h=720);a.evaluate("localStorage.setItem('baskin_koz',JSON.stringify({b:'yatagan',k:{kurt:1,pars:2,bicak:8,sahin:8,kartal:3,ari:10,vasak:9,kirpi:11,aslan:6,sirtlan:5}}))");a.reload();a.wait_for_selector('#ad');a.fill('#ad','Bedo');a.click('#bTek');a.wait_for_selector('#lobi:not([hidden])');a.evaluate("Object.assign(B.sun.ayar,{harita:'tashan',bot:1,boy:3,mod:'bomba'});B.sun.lobi()");time.sleep(.5);a.click('#bBas');a.wait_for_selector('#hud:not([hidden])',timeout=60000);a.click('#bDev');bek(a,"B.ist.d&&B.ist.canli",30)
    ev=a.evaluate;ev("B.sun.mac.pl.get(B.benId).para=16000;B.sun.mac.env(B.sun.mac.pl.get(B.benId));B.sun.mac.son+=60000;B.sun.mac.satinSon+=60000");time.sleep(.4);ev("B.ist.acMag()");time.sleep(.5);a.screenshot(path='cikti/sil1.png')
    tk=ev("B.ist.bk().tk");T='kurt' if tk=='A' else 'pars'
    for s in(T,'kask','flas','flas','sis','he','sok','sahin'): ev("s=>B.ist.mag.al(s)",s);time.sleep(.12)
    time.sleep(.4);print('alınan',ev("JSON.stringify([B.ist.env.bir,B.ist.env.iki,B.ist.env.sok,B.ist.env.el,B.ist.env.al,B.ist.env.para,B.ist.env.zirh,B.ist.env.kask])"));a.screenshot(path='cikti/sil2.png')
    p0=ev("B.ist.env.para");ev("s=>B.ist.mag.iade(s)",T);time.sleep(.3);print('geri verilen tüfek',ev("B.ist.env.para")-p0,ev("B.ist.env.bir"));ev("B.ist.mag.iade('flas')");time.sleep(.2);print('flaş',ev("B.ist.env.el.flas"));ev("B.ist.mag.iade('kask')");time.sleep(.2);print('zırh',ev("B.ist.env.zirh"));ev("s=>B.ist.mag.al(s)",T);time.sleep(.3);ev("B.ist.kapaMag()")
    ev("B.sun.mac.faz='oyun';B.sun.mac.son=performance.now()+9e5;B.sun.mac.durum();for(const q of B.sun.mac.pl.values())if(q.bot&&q.tk!==B.ist.bk().tk){q.koruma=1e15}");ev("for(const b of B.sun.bot.l.values())b.tik=()=>{}");time.sleep(1.2)
    # şarjör kuralı
    ev("t=>B.ist.sec(t)",T);time.sleep(1);ev("B.girdi.fare0=true");time.sleep(.75);ev("B.girdi.fare0=false");time.sleep(.2);m0=ev("[B.ist.mer().m,B.ist.mer().y]");ev("B.ist.tus('KeyR')");time.sleep(.1);d1=ev("B.ist.dolBit-performance.now()");bek(a,"!B.ist.dolBit",9);print('normal',m0,'->',ev("[B.ist.mer().m,B.ist.mer().y]"),'süre',round(d1));m1=ev("B.sun.mac.pl.get(B.benId).bir");print('sunucuda',m1)
    ev("B.girdi.fare0=true");time.sleep(.3);ev("B.girdi.fare0=false");time.sleep(.2);ev("B.girdi.t.KeyR=true;B.ist.tus('KeyR')");time.sleep(.6);print('sessiz',ev("[B.ist.dolS,Math.round(B.ist.dolBit-B.ist.dolBas)]"),'bay',ev("B.sun.mac.pl.get(B.benId).bay&8"));ev("B.girdi.t.KeyR=false");bek(a,"!B.ist.dolBit",12);print('sonra',ev("[B.ist.mer().m,B.ist.mer().y]"))
    im=[]
    L=ev("(()=>{const o=[];for(const s of ['bicak','serce','kumru','ikiz','dogan','saksagan','engerek','tazi','sahin','boga','sok','ari','esek','kostebek','akrep','baykus','kunduz','kirkayak','kirpi','porsuk','koc','yaban','ayi','fil','cakal','tilki','kurt','pars','vasak','sirtlan','aslan','atmaca','kartal','akbaba','flas','yangin','yem'])o.push(s);return o})()")
    for s in L:
        ev("""s=>{const m=B.sun.mac,p=m.pl.get(B.benId);const T=s;if(['flas','yangin','yem'].includes(s))p.el={[s]:1};else if(s==='sok')p.sok=m.yeniS('sok',p);else if(s!=='bicak'){const y=['serce','kumru','ikiz','dogan','saksagan','engerek','tazi','sahin','boga'].includes(s)?'iki':'bir';p[y]=m.yeniS(s,p);}B.ist.yeniT=true;m.env(p);setTimeout(()=>{B.ist.sil=null;B.ist.sec(s)},60)}""",s);time.sleep(1.5);x=Image.open(io.BytesIO(a.screenshot())).convert('RGB').crop((320,240,1280,720)).resize((400,200),Image.LANCZOS);im.append(x)
        if s in('kurt','kirpi','ayi','ikiz','vasak'): ev("B.girdi.fare0=true");time.sleep(.09);im.append(Image.open(io.BytesIO(a.screenshot())).convert('RGB').crop((320,240,1280,720)).resize((400,200),Image.LANCZOS));time.sleep(.1);ev("B.girdi.fare0=false")
    n=len(im);S=Image.new('RGB',(1600,200*((n+3)//4)));[S.paste(x,(i%4*400,i//4*200)) for i,x in enumerate(im)];S.save('cikti/sil3.jpg',quality=85);b.close()
print('hatalar',HATA)
