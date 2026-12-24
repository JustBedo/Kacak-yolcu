# Ortak Blender yardımcıları: sahne, malzeme, önizleme, örgü işlemleri
import bpy, bmesh, math, os, sys, time, json, gzip
import numpy as np
from mathutils import Vector, Matrix, Euler, Quaternion
KOK = '/home/user/yeni/'; MH = '/home/user/kaynak3/mpfb2/src/mpfb/data/'; CIK = KOK + 'cikti/'
D2 = math.pi / 180
def temiz():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils
    addon_utils.enable('cycles'); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.render.threads_mode = 'FIXED'; s.render.threads = 4
    return s
def nesne(ad, v, f, kol=None, yumusak=True):
    m = bpy.data.meshes.new(ad); m.from_pydata([tuple(p) for p in v], [], [tuple(q) for q in f]); m.update()
    o = bpy.data.objects.new(ad, m); (kol or bpy.context.scene.collection).objects.link(o)
    if yumusak: m.shade_smooth()
    return o
def bm_nesne(ad, bm, kol=None, yumusak=True):
    m = bpy.data.meshes.new(ad); bm.to_mesh(m); bm.free(); o = bpy.data.objects.new(ad, m); (kol or bpy.context.scene.collection).objects.link(o)
    if yumusak: m.shade_smooth()
    return o
def sec(*os_):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o: o.select_set(False)
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active = os_[0]
def uygula(o, *adlar):
    # bütün değiştiricileri (ya da adı verilenleri) kalıcı yapar
    sec(o)
    for m in list(o.modifiers):
        if not adlar or m.name in adlar: bpy.ops.object.modifier_apply(modifier=m.name)
def degis(o, tur, **k):
    m = o.modifiers.new(k.pop('ad', tur.title()), tur)
    for a, v in k.items(): setattr(m, a, v)
    return m
def birlestir(l, ad=None):
    sec(*l); bpy.ops.object.join(); o = bpy.context.view_layer.objects.active
    if ad: o.name = ad; o.data.name = ad
    return o
def kopya(o, ad=None):
    k = o.copy(); k.data = o.data.copy(); bpy.context.scene.collection.objects.link(k)
    if ad: k.name = ad
    return k
def noktalar(o, dunya=False):
    n = len(o.data.vertices); a = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', a); a = a.reshape(-1, 3)
    if dunya: M = np.array(o.matrix_world); a = a @ M[:3, :3].T + M[:3, 3]
    return a
def noktaYaz(o, a): o.data.vertices.foreach_set('co', np.asarray(a, np.float32).ravel()); o.data.update()
def degerli(o, bagimli=None):
    # değiştiriciler uygulanmış örgüyü yeni nesne olarak verir
    dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg); m = bpy.data.meshes.new_from_object(e, preserve_all_data_layers=True, depsgraph=dg); k = bpy.data.objects.new(o.name + '_d', m); k.matrix_world = o.matrix_world.copy(); bpy.context.scene.collection.objects.link(k); return k
def mal(ad, renk=(.5, .5, .5), pur=.6, met=0., **k):
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value = (*renk, 1); b.inputs['Roughness'].default_value = pur; b.inputs['Metallic'].default_value = met
    for a, v in k.items(): b.inputs[a].default_value = v
    return m
def ver(o, m): o.data.materials.clear(); o.data.materials.append(m)
def isikKur(guc=1.0, arka=(.32, .34, .37)):
    s = bpy.context.scene; w = bpy.data.worlds.new('d'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*arka, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55 * guc
    for ad, yer, boy, g, r in (('ana', (-2.2, -2.6, 3.2), 1.4, 190, (1, .95, .88)), ('dolgu', (2.8, -2.0, 1.6), 2.0, 55, (.8, .88, 1)), ('arka', (1.4, 2.8, 2.6), 1.0, 210, (1, .97, .92))):
        l = bpy.data.lights.new(ad, 'AREA'); l.energy = g * guc; l.size = boy; l.color = r; o = bpy.data.objects.new(ad, l); o.location = yer; s.collection.objects.link(o); o.rotation_euler = (Vector((0, 0, 1)) - Vector(yer)).to_track_quat('-Z', 'Y').to_euler()
def kamera(yer, hedef, mm=70):
    s = bpy.context.scene; c = bpy.data.cameras.new('k'); c.lens = mm; o = bpy.data.objects.new('k', c); s.collection.objects.link(o); o.location = yer; o.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat('-Z', 'Y').to_euler(); s.camera = o; return o
def cek(yol, w=960, h=960, orn=48, gorunum='AgX'):
    s = bpy.context.scene; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.cycles.samples = orn; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .03; s.cycles.use_denoising = True; s.cycles.max_bounces = max(5, s.cycles.transmission_bounces if s.cycles.transmission_bounces == 16 else 0)
    try: s.view_settings.view_transform = gorunum
    except Exception: pass
    s.render.filepath = yol; s.render.image_settings.file_format = 'JPEG' if yol.endswith('jpg') else 'PNG'; t = time.time(); bpy.ops.render.render(write_still=True); print('kare', yol, round(time.time() - t, 1), 'sn', flush=True)
def acilar(yol, liste, hedef=(0, 0, .95), uz=4.6, mm=70, w=480, h=960, orn=40):
    # aynı nesneyi birkaç açıdan yan yana çeker
    from PIL import Image
    im = Image.new('RGB', (w * len(liste), h))
    for i, a in enumerate(liste):
        a, *r = a if isinstance(a, tuple) else (a,); hd = r[0] if r else hedef; u = r[1] if len(r) > 1 else uz; z = r[2] if len(r) > 2 else 0
        k = kamera((hd[0] + math.sin(a * D2) * u, hd[1] - math.cos(a * D2) * u, hd[2] + z), hd, mm); g = f'/tmp/_a{os.getpid()}.png'; cek(g, w, h, orn); im.paste(Image.open(g).convert('RGB'), (i * w, 0)); os.remove(g); bpy.data.objects.remove(k)
    im.save(yol, quality=92)
def kaydet(yol): bpy.ops.wm.save_as_mainfile(filepath=yol, compress=True)
def ac(yol): bpy.ops.wm.open_mainfile(filepath=yol)
