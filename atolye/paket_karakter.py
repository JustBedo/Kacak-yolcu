# iki karakteri dokuları içine gömülü tek bir .blend dosyasına toplar
import sys; sys.path.insert(0,'/home/user/yeni/atolye')
from ortak import *
import cv2
D='/tmp/pk/'; os.makedirs(D,exist_ok=True); temiz()
for ad,x in (('savunan',-.55),('saldiran',.55)):
    k=bpy.data.collections.new(ad); bpy.context.scene.collection.children.link(k); e=bpy.data.objects.new(ad.capitalize(),None); k.objects.link(e)
    for g in ('ust','alt','yelek'):
        with bpy.data.libraries.load('/home/user/yeni/cikti/%s_%s.blend'%(ad,g)) as (a,b): b.objects=[q for q in a.objects if q.startswith(ad+'_')]
        for o in b.objects: k.objects.link(o); o.parent=e
    e.location=(x,0,0)
for im in list(bpy.data.images):
    if not im.filepath: continue
    p=bpy.path.abspath(im.filepath); n=os.path.splitext(os.path.basename(p))[0]; pre='' if 's_' in n else 'v_'; q=D+pre+n+'.jpg'; cv2.imwrite(q,cv2.imread(p),[cv2.IMWRITE_JPEG_QUALITY,95 if n.endswith('nor') else 90]); im.filepath=q; im.reload(); im.pack()
isikKur(1.2,(.42,.45,.50)); kamera((0,-5.2,1.15),(0,0,.90),62); s=bpy.context.scene; s.render.engine='BLENDER_EEVEE'
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[1],compress=True); print('boy',os.path.getsize(sys.argv[1])/1e6)
