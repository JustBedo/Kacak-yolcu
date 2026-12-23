# Uzun deneme: iki oyuncu + botlar, 4 dakika. Oyuncular rastgele yürür, ateş eder, alışveriş yapar.
exec(open('test/t2.py').read())
import random
sp=sunucu()
try:
  with sync_playwright() as p:
    b=p.chromium.launch(args=ARG);HAR=sys.argv[1] if len(sys.argv)>1 else 'metro';a,k=baslat(b,har=HAR,ayar="{hedef:7,bot:2,boy:3}")
    for g in(a,k): g.set_viewport_size({'width':640,'height':360})
    t0=time.time();n=0
    while time.time()-t0<240:
        for g in(a,k):
            y=random.choice(['KeyW','KeyW','KeyA','KeyD','KeyS']);g.evaluate(f"(()=>{{const i=B.ist,t=B.girdi.t;for(const q of ['KeyW','KeyA','KeyS','KeyD','Space'])t[q]=false;t['{y}']=true;t.KeyW=true;t.Space=Math.random()<.2;i.yaw+=(Math.random()-.5)*1.6;B.girdi.fare0=Math.random()<.5;if(Math.random()<.15)i.tus('KeyR');if(Math.random()<.2)i.tus(['Digit1','Digit2','Digit3','Digit4'][Math.random()*4|0]);if(i.satAcik()&&Math.random()<.5)for(const s of ['kurt','pars','yelek','he','sis','molotof'])i.gonder({{t:'sat',s}})}})()")
        time.sleep(.8);n+=1
        if n%35==0: print(int(time.time()-t0),D(a),'mod',k.evaluate("B.kon.b.mod+' '+Math.round(B.kon.b.rtt)"),'bellek MB',a.evaluate("Math.round(performance.memory.usedJSHeapSize/1e6)"),k.evaluate("Math.round(performance.memory.usedJSHeapSize/1e6)"),'oB',a.evaluate("[...B.sun.ag.bag.values()].map(b=>b.oB.size)"),'geo',a.evaluate("B.r.info.memory.geometries+' '+B.r.info.memory.textures"))
    A=a.evaluate("[...B.ist.k.values()].map(p=>[p.ad,p.tk,p.k,p.d,p.para,+p.canli]).sort()");K=k.evaluate("[...B.ist.k.values()].map(p=>[p.ad,p.tk,p.k,p.d,p.para,+p.canli]).sort()");print('aynı mı',A==K);print(A);b.close()
finally: sp.kill()
print('hatalar',HATA)
