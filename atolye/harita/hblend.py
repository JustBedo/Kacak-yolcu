# Haliç haritasını bilgisayarda açılabilecek bir Blender dosyasına yazar: python hblend.py -yaz  -> halic.blend (dokular ../../oyun altından okunur)
import pickle, re
from bak import *
KAM = dict(balat=((69.6, 1.7, 59.8), (68.3, 8.6, 20)), kule=((52.6, 4.1, 16.5), (64.8, 14.2, 11)), carsi=((38.6, 4.1, 40.6), (38, 4.6, 20)), rihtim=((45, 1.7, 66.5), (30, 3, 62)), avlu=((30, 4.1, 10.6), (38, 4.6, 3)), yokus=((70.6, 4.2, 33), (66.8, 14.5, 12)))
if __name__ == '__main__':
    s = bosalt()
    L = [a for a in ('hyapi', 'hic', 'hdis', 'hesya', 'hufuk') if os.path.exists(f'/tmp/D_{a}.pkl')]
    for a in L: kur({(b + a, m): d for (b, m), d in pickle.load(open(f'/tmp/D_{a}.pkl', 'rb')).items()})
    [nesneler(pickle.load(open(f'/tmp/C_{a}.pkl', 'rb'))['nesne']) for a in L if os.path.exists(f'/tmp/C_{a}.pkl')]; gok((-.50, .60, .62), 1., 4.2)
    for ad, (y, h) in KAM.items(): kamera(y, h, 82, (1920, 1080)); s.camera.name = ad
    s.camera = bpy.data.objects['balat']; s.cycles.samples = 96; s.cycles.use_denoising = True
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
    if '-yaz' in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('halic.blend'), compress=True, relative_remap=False); print(os.path.getsize('halic.blend') >> 20, 'MB')
