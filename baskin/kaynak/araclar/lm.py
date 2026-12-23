# Ham ışık haritasını webp'ye, sondaları bayta çevirir. python3 araclar/lm.py ad...
import numpy as np, sys, json
from PIL import Image
OL=4.0
for ad in sys.argv[1:]:
    d=open(f'cikti/{ad}.ham','rb').read();W,H,ns=np.frombuffer(d,np.int32,3);a=np.frombuffer(d,np.float32,W*H*3,12).reshape(H,W,3);p=np.frombuffer(d,np.float32,ns*8,12+W*H*12).reshape(ns,8).copy()
    v=np.clip(a/OL,0,1);s=np.where(v<=.0031308,v*12.92,1.055*v**(1/2.4)-.055);im=Image.fromarray((s*255+np.random.RandomState(1).rand(H,W,1)*.9).clip(0,255).astype(np.uint8));im.save(f'varlik/{ad}_lm.webp',quality=90,method=6)
    m=json.load(open(f'varlik/{ad}.json'))['sonda'];nx,nz,ny=m['nx'],m['nz'],len(m['ys']);q=p.reshape(ny,nz,nx,8)
    for it in range(60):
        g=q[...,7]>0
        if g.all(): break
        t=np.zeros_like(q);n=np.zeros(g.shape)
        for ax in(1,2,0):
            for y in(-1,1):
                r=np.roll(q,y,ax);k=np.roll(g,y,ax).copy();ix=[slice(None)]*3;ix[ax]=0 if y==1 else -1;k[tuple(ix)]=False;t+=r*k[...,None];n+=k
        d2=(~g)&(n>0);q[d2]=t[d2]/n[d2][:,None];q[d2,7]=1
    o=np.zeros((ny,nz,nx,7),np.uint8);o[...,:6]=(np.sqrt(np.clip(q[...,:6]/OL,0,1))*255).round();o[...,6]=(q[...,6]*255).round();open(f'varlik/{ad}.son','wb').write(o.tobytes())
    g=a[a.sum(-1)>0];print(ad,W,H,'ort',g.mean(0).round(2),'yüzdelik',np.percentile(g.mean(-1),[5,25,50,75,95]).round(2))
