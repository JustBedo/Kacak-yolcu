# Kampüsü bilgisayarda açılabilecek bir Blender dosyasına yazar: python kblend.py  -> kampus.blend (dokular ../../oyun altından okunur)
import pickle, re
from bak import *
KAM = dict(meydan=((35.5, 3.8, 39.3), (43, 6, 10)), savunma=((31, 3.8, 12), (48, 4, 3)), hangar=((24.5, 3.9, 24.5), (12, 4, 10)), teras=((61.5, 3.8, 25.5), (74, 4.5, 10)), giris=((4.8, 1.7, 72.5), (34, 6, 58)), toren=((44.5, 1.7, 59.5), (41, 5, 30)), camlik=((70, 1.7, 59), (71, 4, 30)), muhendislik=((18.8, 1.7, 42.4), (8, 2.2, 30)), laboratuvar=((21.2, 1.7, 38.2), (31, 2.4, 35.6)), amfi=((52.4, 3.8, 18), (57, 4, 27)), bati=((10.8, 1.7, 59), (6, 3, 44)), kus=((95, 48, 100), (42, 2, 36)))
if __name__ == '__main__':
    s = bosalt()
    for a in ('kyapi', 'kesya'): kur({(b + a[1], m): d for (b, m), d in pickle.load(open(f'/tmp/D_{a}.pkl', 'rb')).items()})
    b = malzeme('ledisik').node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (1, .95, .86, 1); b.inputs['Emission Strength'].default_value = 14; nesneler(pickle.load(open('/tmp/C_kesya.pkl', 'rb'))['nesne']); gok((.439, .643, .628), 1., 4.2)
    for ad, (y, h) in KAM.items(): kamera(y, h, 82, (1920, 1080)); s.camera.name = ad
    s.camera = bpy.data.objects['meydan']; s.cycles.samples = 96; s.cycles.use_denoising = True
    for m in bpy.data.meshes: # dosya küçük kalsın: önizlemede kullanılmayan katmanlar atılır
        for q in list(m.color_attributes): m.color_attributes.remove(q)
        if len(m.polygons) > 9000 and '|' not in m.name:
            o = bpy.data.objects.new('t', m.copy()); s.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = 6000 / len(m.polygons); e = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); [setattr(p, 'data', e) for p in bpy.data.objects if p.data == m]; bpy.data.objects.remove(o)
    bpy.ops.outliner.orphans_purge(do_recursive=True)
    for im in bpy.data.images:
        f = bpy.path.abspath(im.filepath); k = re.search(r'/doku/([^/]+)/(renk|nor|arm)_', f)
        if k: im.filepath = f"//../../oyun/doku/ph_{k[1]}_{dict(arm='orm').get(k[2], k[2])}.jpg"
        elif '/oyun/' in f: im.filepath = '//../../oyun/' + f.split('/oyun/')[1]
        elif f.endswith('.hdr'): im.filepath = '//../../oyun/doku/gok.hdr'
        elif im.filepath: print('?', f)
    if '-yaz' in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('kampus.blend'), compress=True, relative_remap=False); print(os.path.getsize('kampus.blend') >> 20, 'MB')
