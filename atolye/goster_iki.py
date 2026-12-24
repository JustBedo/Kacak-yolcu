# iki karakter yan yana, tek kare
import sys; sys.path.insert(0,'/home/user/yeni/atolye')
from ortak import *
temiz(); G={}
for ad,x,don in (('savunan',-.52,14),('saldiran',.52,-14)):
    k=bpy.data.objects.new(ad,None); bpy.context.scene.collection.objects.link(k)
    for g in ('ust','alt','yelek'):
        with bpy.data.libraries.load('/home/user/yeni/cikti/%s_%s.blend'%(ad,g)) as (a,b): b.objects=[q for q in a.objects if q.startswith(ad+'_')]
        for o in b.objects: bpy.context.scene.collection.objects.link(o); o.parent=k
    k.location=(x,0,0); k.rotation_euler[2]=math.radians(don)
isikKur(float(os.environ.get('ISIK','1.2')),(.42,.45,.50))
kamera((0,-5.2,1.15),(0,0,.90),62); cek(sys.argv[1],1700,1300,48); print('tamam')
