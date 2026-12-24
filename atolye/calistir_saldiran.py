import sys; sys.path.insert(0,'/home/user/yeni/atolye'); 
from saldiran import *; import malzeme as mz; from agirliklar import agirlikVer
W=int(sys.argv[1]) if len(sys.argv)>1 else 1024; tk=sys.argv[2].split(',') if len(sys.argv)>2 else ['ust','alt','yelek']
t=time.time(); temiz(); v,T=kur2(); 
ag=dict(ten=2.2,goz=5.,atki=1.2,tahta=1.1,kask=1.35,cam=1.2,orgu=1.1,eldiven=1.5,kaucuk=1.4,arma=1.8,plastik=1.2,sunger=.6,lastik=.6,taban=.7,dizlik=1.15,cirt=1.1,metal=1.1)
uc=dict(mont=9500,pantolon=8500,atki=5200,ten=2600,goz=400,aski=.36,dokuma2=.34,akmag=.4,tahta=.4,fermuar=.5,kumas=8000,orgu=2400,eldiven=2600,deri=1600,kask=2400,cam=300,kordura=.34,dokuma=.34,bagcik=.4,plastik=.4,metal=.4,lastik=.4,kaucuk=.45,sunger=.3,sarjor=.4,deri2=.35,taban=.45,cirt=.35,arma=.4)
J,n=elCerceve(v)
def avuc(c):
    q=c.p.copy(); s=np.where(q[:,0]<0,-1,1); m=c.n.copy(); m[:,0]*=s; return mz.yum(-.02,-.25,m@n)
ar=au=None
MZ=dict(mz.MALZEME); MZ.update(deri=lambda c: mz.deri(c,'33241a',True,'3a3226'), deri2=lambda c: mz.deri(c,'2e2119',False), bagcik=lambda c: mz.dokuma(c,'2b2219'), eldiven=lambda c: mz.eldiven(c,'2b2722'), kaucuk=lambda c: mz.plastik(c,'211e1b',.6), dokuma=lambda c: mz.dokuma(c,'3a3125'), cirt=lambda c: mz.cirt(c,'2a2620'))
for g in tk:
    L=mz.boyaTakim('s_'+g,T.sec(g),T.l,W,ek={'avuc':avuc},agirlik_=ag,uc=uc,arma_=None,malz=MZ); m=mz.dokuluMal('s_'+g)
    for o,q in zip(L,T.sec(g)): o.name=q.name+'#'; o['mal']=q['mal']; o['grup']=q['grup']
    agirlikVer(L,v,'saldiran')
    for o in L: ver(o,m); o['takim']=g
    k=birlestir(L,'saldiran_'+g)
    for l in list(k.data.uv_layers):
        if l.name!='UVMap': k.data.uv_layers.remove(l)
for o in T.l: bpy.data.objects.remove(o)
print('toplam',round(time.time()-t,1)); kaydet('/home/user/yeni/cikti/saldiran_%s.blend'%'_'.join(tk))
