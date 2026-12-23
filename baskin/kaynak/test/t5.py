exec(open('test/t2.py').read())
har=sys.argv[1] if len(sys.argv)>1 else 'tashan';N=int(sys.argv[2]) if len(sys.argv)>2 else 7;mod=sys.argv[3] if len(sys.argv)>3 else 'bomba'
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);a=sayfa(b,'A',w=960,h=540);a.fill('#ad','Bedo');a.click('#bTek');a.wait_for_selector('#lobi:not([hidden])');a.evaluate(f"Object.assign(B.sun.ayar,{{harita:'{har}',bot:2,boy:4,mod:'{mod}'}});B.sun.lobi()");time.sleep(.5);a.click('#bBas');a.wait_for_selector('#hud:not([hidden])',timeout=60000);a.click('#bDev');bek(a,"B.ist.d.faz==='oyun'",30)
    from PIL import Image;import io;im=[]
    if mod=='bomba': a.evaluate("B.gonder({t:'intihar'})")
    for i in range(N):
        time.sleep(3.2);im.append(Image.open(io.BytesIO(a.screenshot())).convert('RGB'));print(D(a),'iz',a.evaluate("B.ist.iz"),'fps',a.evaluate("B.ist.fps|0"),'parça',a.evaluate("B.ist.ef.p.length"),'çizim',a.evaluate("B.r.info.render.calls+' '+B.r.info.render.triangles"))
        if i==1: a.evaluate("B.ist.skorA=true;B.ist.skor()")
        if i==2: a.evaluate("B.ist.skorA=false;B.skorGoster(false)")
        if i>2: a.evaluate("B.ist.izSonraki(1)")
    n=len(im);s=Image.new('RGB',(1600,450*((n+1)//2)));[s.paste(x.resize((800,450),Image.LANCZOS),(i%2*800,i//2*450)) for i,x in enumerate(im)];s.save('cikti/s5.jpg',quality=85);b.close()
print('hatalar',HATA)
