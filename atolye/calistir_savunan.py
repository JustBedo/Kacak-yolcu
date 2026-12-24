import sys; sys.path.insert(0,'/home/user/yeni/atolye'); 
from savunan import *; import malzeme as mz; from agirliklar import agirlikVer
W=int(sys.argv[1]) if len(sys.argv)>1 else 1024; tk=sys.argv[2].split(',') if len(sys.argv)>2 else ['ust','alt','yelek']
t=time.time(); temiz(); v,T=kur(); 
ag=dict(kask=1.35,cam=1.2,orgu=1.1,eldiven=1.5,kaucuk=1.4,arma=1.8,plastik=1.2,sunger=.6,lastik=.6,taban=.7,dizlik=1.15,cirt=1.1,metal=1.1)
uc=dict(kumas=8000,orgu=2400,eldiven=2600,deri=1600,kask=2400,cam=300,kordura=.34,dokuma=.34,bagcik=.4,plastik=.4,metal=.4,lastik=.4,kaucuk=.45,sunger=.3,sarjor=.4,deri2=.35,taban=.45,cirt=.35,arma=.4)
J,n=elCerceve(v)
def avuc(c):
    q=c.p.copy(); s=np.where(q[:,0]<0,-1,1); m=c.n.copy(); m[:,0]*=s; return mz.yum(-.02,-.25,m@n)
ar={}
for i,o in enumerate(T.sec('yelek')):
    if o['mal']=='arma': ar[i]=(mz.yaziResmi('ATMACA',.120,.030),.120,.030) if o.name.startswith('arma_on') else (mz.yaziResmi('+',.034,.034,'7e1f1c','e8e6e0',pay=.02),.034,.034)
sm=mz.simgeResmi(); au={i:(sm,.066,.066) for i,o in enumerate(T.sec('ust')) if o['mal']=='arma'}
for g in tk:
    L=mz.boyaTakim(g,T.sec(g),T.l,W,ek={'avuc':avuc},agirlik_=ag,uc=uc,arma_=ar if g=='yelek' else au); m=mz.dokuluMal(g)
    for o,q in zip(L,T.sec(g)): o.name=q.name+'#'; o['mal']=q['mal']; o['grup']=q['grup']
    agirlikVer(L,v,'savunan')
    for o in L: ver(o,m); o['takim']=g
    k=birlestir(L,'savunan_'+g)
    for l in list(k.data.uv_layers):
        if l.name!='UVMap': k.data.uv_layers.remove(l)
for o in T.l: bpy.data.objects.remove(o)
print('toplam',round(time.time()-t,1)); kaydet('/home/user/yeni/cikti/savunan_%s.blend'%'_'.join(tk))
