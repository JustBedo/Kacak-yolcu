import sys; sys.path.insert(0,'/home/user/yeni/atolye')
from ortak import *
temiz()
for g in ('ust','alt','yelek'):
    with bpy.data.libraries.load('/home/user/yeni/cikti/saldiran_%s.blend'%g) as (a,b): b.objects=[q for q in a.objects if q.startswith('saldiran_')]
    for o in b.objects: bpy.context.scene.collection.objects.link(o)
isikKur(float(os.environ.get('ISIK','1.2')),(.42,.45,.50)); w=int(sys.argv[1]) if len(sys.argv)>1 else 0
if w==0: acilar(CIK+'l1.jpg',[-25,65,160,250],hedef=(0,0,.87),uz=4.0,orn=32,w=520,h=1000)
elif w==1: acilar(CIK+'l2.jpg',[(-25,(0,-.05,1.42),1.7),(40,(0,-.05,1.25),1.7),(-35,(-.1,0,.45),1.7)],orn=40,w=700,h=800)
else: acilar(CIK+'l3.jpg',[(-12,(0,-.10,1.63),.75),(35,(0,-.05,1.60),.95),(-30,(-.18,-.05,.10),1.0)],orn=40,w=700,h=700)
