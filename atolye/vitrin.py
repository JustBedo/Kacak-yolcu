"""Satın alma ekranının resimleri: dokulu modellerin saydam zeminli stüdyo çekimleri -> ../oyun/doku/u_<ad>.png
python vitrin.py <silah|yelek|kask|kit ...>"""
import sys, os, math, numpy as np
sys.argv, ADLAR = sys.argv[:1], sys.argv[1:]
from ortak import *
import malzeme as mz
from PIL import Image
CIK = '../cikti/'; D2 = math.pi / 180
def orgu(ad, P, N, U, F, mal):
    m = bpy.data.meshes.new(ad); m.vertices.add(len(P)); m.vertices.foreach_set('co', P.astype(np.float32).ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start', np.arange(0, F.size, 3, dtype=np.int32))
    m.uv_layers.new(name='UVMap').uv.foreach_set('vector', U[F].astype(np.float32).ravel()); m.update(calc_edges=True); m.normals_split_custom_set_from_vertices(N.astype(np.float32)); m.materials.append(mal); o = bpy.data.objects.new(ad, m); bpy.context.scene.collection.objects.link(o); return o
def saydam(g):
    m = bpy.data.materials.new(g); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value = 1; b.inputs['Base Color'].default_value = (.62, .86, .66, 1) if g == 'cam' else (.95, .42, .06, 1); b.inputs['Roughness'].default_value = .04; b.inputs['IOR'].default_value = 1.10; bpy.context.scene.cycles.transmission_bounces = 16; return m
def silah(ad):
    q = np.load(CIK + f'silah_{ad}.npz'); mal = mz.dokuluMal('w_' + ad); A = []
    for g in [a[:-2] for a in q.files if a.endswith('_f')]:
        if g == 'fisek' and 'sarjor_f' not in q.files: continue  # yalnız eldeyken görünen fişek
        orgu(g, q[g + '_p'], q[g + '_n'], q[g + '_u'], q[g + '_f'], saydam(g) if g in ('cam', 'sivi') else mal); A.append(q[g + '_p'])
    return np.concatenate(A)
def giysi(dosya, doku, tut=None):
    with bpy.data.libraries.load(CIK + dosya) as (k, h): h.objects = list(k.objects)
    o = h.objects[0]; bpy.context.scene.collection.objects.link(o); m = o.data; m.materials.clear(); m.materials.append(mz.dokuluMal(doku)); [o.modifiers.remove(d) for d in list(o.modifiers)]
    n = len(m.vertices); co = np.empty(n * 3, np.float32); m.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    if tut:
        import bmesh
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components
        e = np.empty(len(m.edges) * 2, np.int32); m.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); nc, l = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n)), False); K = np.zeros(n, bool)
        for i in range(nc): s = l == i; K |= s if tut(co[s]) else False
        b = bmesh.new(); b.from_mesh(m); b.verts.ensure_lookup_table(); bmesh.ops.delete(b, geom=[v for v in b.verts if not K[v.index]], context='VERTS'); b.to_mesh(m); b.free(); co = co[K]
    return co
def kaskmi(q): return q[:, 2].min() > 1.43 and not (q[:, 2].min() < 1.55 and q[:, 2].max() < 1.56) and not len(q) == 1226
ELB = ('he', 'flas', 'sis', 'yangin', 'molotof')
NE = dict(kit=(lambda: silah('kit'), (118, 12), 420, 380), **{a: ((lambda a=a: silah(a)), (138, 12), 340, 400) for a in ELB}, yelek=(lambda: giysi('savunan_yelek.blend', 'yelek'), (24, 6), 460, 400), kask=(lambda: giysi('savunan_ust.blend', 'ust', kaskmi), (34, 10), 460, 400))
def cekim(ad):
    s = temiz(); f, aci, w, h = NE.get(ad, (lambda: silah(ad), (-99, 7), 760, 320)); P = f(); m = (P.min(0) + P.max(0)) / 2; b = float(np.linalg.norm(P.max(0) - P.min(0)))
    w_ = bpy.data.worlds.new('d'); s.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = (.40, .45, .52, 1); w_.node_tree.nodes['Background'].inputs[1].default_value = .55; s.render.film_transparent = True
    t, y = aci[0] * D2, aci[1] * D2; bak = np.array([math.sin(t) * math.cos(y), -math.cos(t) * math.cos(y), math.sin(y)]); sag = np.cross(-bak, [0, 0, 1]); sag /= np.linalg.norm(sag); ust = np.cross(sag, -bak)
    for yon, guc, boy in ((bak * .8 + ust * 1.1 - sag * .6, 30, .8), (bak * .7 + ust * .2 + sag * 1.1, 10, 1.4), (-bak * .7 + ust * 1.2 + sag * .3, 46, .5), (-bak * .6 - ust * .9 - sag * .4, 12, .8)):  # ana, dolgu, arka üst, alt
        l = bpy.data.lights.new('l', 'AREA'); l.energy = guc * b * b * 1.5; l.size = boy * b; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = m + yon * b * 1.2; o.rotation_euler = (Vector(m) - Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()
    u, v = (P - m) @ sag, (P - m) @ ust; en = max(np.ptp(u), np.ptp(v) * w / h) * 1.05; k = kamera(m + sag * (u.min() + u.max()) / 2 + ust * (v.min() + v.max()) / 2 + bak * b * 5, m + sag * (u.min() + u.max()) / 2 + ust * (v.min() + v.max()) / 2, 36 * 5 * b / en); k.data.sensor_fit = 'HORIZONTAL'; g = f'/tmp/_v{os.getpid()}.png'; s.render.image_settings.color_mode = 'RGBA'; cek(g, w, h, int(os.environ.get('ORN', '40'))); im = Image.open(g).convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda a: 255 * (a > 6)).getbbox()); im.save(f'../oyun/doku/u_{ad}.png'); print(ad, im.size, flush=True)
for ad in ADLAR: cekim(ad)
