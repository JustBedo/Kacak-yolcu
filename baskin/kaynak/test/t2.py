exec(open('test/oyna.py').read())
HAR=os.environ.get('HAR','cati')
def bek(g,js,t=30,ad=''):
    try: g.wait_for_function(js,timeout=t*1000);return True
    except Exception as e: print('  ZAMAN AŞIMI',ad or js[:80]);return False
IS=lambda g,x,y,z,yaw=0:g.evaluate(f"(()=>{{const i=B.ist;i.g.x={x};i.g.y={y}+.02;i.g.z={z};i.g.vx=i.g.vz=0;i.eski={{x:{x},y:{y},z:{z}}};i.yaw={yaw};i.pitch=0}})()")
NIS="(()=>{const i=B.ist,p=[...i.k.values()].find(p=>p.id!==B.benId&&p.canli&&p.ciz);if(!p)return null;const k=i.kam,dx=p.ciz.x-k.x,dz=p.ciz.z-k.z,dy=p.ciz.y+%s-k.y;i.yaw=Math.atan2(-dx,-dz);i.pitch=Math.atan2(dy,Math.hypot(dx,dz));return [dx,dy,dz].map(v=>+v.toFixed(2))})()"
D=lambda g:g.evaluate("(()=>{const d=B.ist.d,b=B.ist.bk();return {faz:d.faz,tur:d.tur,sk:d.sk,c4:d.c4.d,can:B.ist.env.can,para:B.ist.env.para,canli:B.ist.canli,tk:b.tk,k:b.k,o:b.d,sil:B.ist.sil}})()")
def baslat(b,kal=1,har=HAR,ayar="{}"):
    a=sayfa(b,'A',kal=kal);a.fill('#ad','Bedo');a.click('#bKur');a.wait_for_selector('#lobi:not([hidden])');u=a.evaluate("location.hash");k=sayfa(b,'K',ek=u,kal=kal);k.fill('#ad','Musa');k.click('#bDav');k.wait_for_selector('#lobi:not([hidden])',timeout=20000);a.evaluate(f"B.sun.ayar.harita='{har}';Object.assign(B.sun.ayar,{ayar});B.sun.lobi()");time.sleep(1);a.click('#bBas')
    for g in(a,k): g.wait_for_selector('#hud:not([hidden])',timeout=60000);g.click('#bDev')
    return a,k
