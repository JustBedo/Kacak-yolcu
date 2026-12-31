# Haritayı Blender'da kurar: hızlı önizleme (Cycles) ve ışık haritası pişirme için ortak sahne
import sys, os, json, math, numpy as np
sys.path.insert(0, '/home/user/kaynak5')
import bpy
from malzemeler import MAL, ort, OYUN
import ph
B = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float) # oyun (x,y,z) -> blender (x,-z,y)
def bosalt(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.view_settings.view_transform = 'AgX'; return s
def orgu(ad, p, t, n=None, uv=None, uv2=None, renk=None):
    m = bpy.data.meshes.new(ad); p = (np.asarray(p, float) @ B.T).astype('f4'); t = np.asarray(t, 'i4'); m.vertices.add(len(p)); m.vertices.foreach_set('co', p.ravel()); m.loops.add(len(t) * 3); m.loops.foreach_set('vertex_index', t.ravel()); m.polygons.add(len(t)); m.polygons.foreach_set('loop_start', np.arange(0, len(t) * 3, 3, dtype='i4')); m.polygons.foreach_set('use_smooth', np.ones(len(t), bool)); m.update()
    for a, u in (('uv', uv), ('uv2', uv2)):
        if u is not None: m.uv_layers.new(name=a).data.foreach_set('uv', np.asarray(u, 'f4')[t.ravel()].ravel())
    if renk is not None: a = m.color_attributes.new('renk', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.asarray(renk, 'f4').ravel())
    if n is not None: m.normals_split_custom_set_from_vertices((np.asarray(n, float) @ B.T).tolist())
    o = bpy.data.objects.new(ad, m); bpy.context.scene.collection.objects.link(o); return o
_M = {}
def malzeme(ad, doku=True):
    if ad in _M: return _M[ad]
    m = bpy.data.materials.new(ad); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; _M[ad] = m; b.inputs['Specular IOR Level'].default_value = .35
    if ad == 'cam': b.inputs['Base Color'].default_value = (.02, .025, .03, 1); b.inputs['Roughness'].default_value = .06; return m
    if ad == 'karanlik': b.inputs['Base Color'].default_value = (.006, .006, .007, 1); return m
    if ad == 'su': b.inputs['Base Color'].default_value = (.03, .09, .10, 1); b.inputs['Roughness'].default_value = .03; return m
    if ad == 'fenercam': b.inputs['Emission Color'].default_value = (1, .6, .28, 1); b.inputs['Emission Strength'].default_value = 6; return m
    if ad not in MAL: b.inputs['Base Color'].default_value = (.4, .12, .09, 1); return m
    q = MAL[ad]
    if q.get('tur') == 'duz': b.inputs['Base Color'].default_value = (*q['renk'], 1); b.inputs['Roughness'].default_value = q['puruz']; b.inputs['Metallic'].default_value = q['metal']; q.get('isir') and (setattr(b.inputs['Emission Color'], 'default_value', (*q['renk'], 1)), setattr(b.inputs['Emission Strength'], 'default_value', q['isir'])); return m
    if q.get('tur') == 'yaprak':
        b.inputs['Roughness'].default_value = .6; uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(OYUN + 'doku/h_yaprak_renk.png', check_existing=True); L.new(uv.outputs[0], t.inputs[0]); tr = N.new('ShaderNodeBsdfTranslucent'); mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .35; sf = N.new('ShaderNodeBsdfTransparent'); mz = N.new('ShaderNodeMixShader'); L.new(t.outputs[0], b.inputs['Base Color']); tn = N.new('ShaderNodeTexImage'); tn.image = bpy.data.images.load(OYUN + 'doku/h_yaprak_nor.png', check_existing=True); tn.image.colorspace_settings.name = 'Non-Color'; L.new(uv.outputs[0], tn.inputs[0]); nm = N.new('ShaderNodeNormalMap'); nm.uv_map = 'uv'; L.new(tn.outputs[0], nm.inputs['Color']); L.new(nm.outputs[0], b.inputs['Normal']); L.new(t.outputs[0], tr.inputs['Color']); L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .5; L.new(t.outputs[1], gt.inputs[0]); L.new(gt.outputs[0], mz.inputs[0]); L.new(sf.outputs[0], mz.inputs[1]); L.new(mx.outputs[0], mz.inputs[2]); L.new(mz.outputs[0], N['Material Output'].inputs[0]); return m
    if q.get('tur') == 'kumas':
        b.inputs['Roughness'].default_value = .95; uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; tr = N.new('ShaderNodeBsdfTranslucent'); mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = q['gecir'] * .6; out = N['Material Output']; L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
        if q['desen']: t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(OYUN + f"doku/h_{q['desen']}.png", check_existing=True); L.new(uv.outputs[0], t.inputs[0]); L.new(t.outputs[0], b.inputs['Base Color']); L.new(t.outputs[0], tr.inputs['Color']); L.new(t.outputs[1], b.inputs['Alpha'])
        elif q['serit']: sp = N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], sp.inputs[0]); mo = N.new('ShaderNodeMath'); mo.operation = 'PINGPONG'; mo.inputs[1].default_value = q['serit']; L.new(sp.outputs[0], mo.inputs[0]); gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = q['serit'] / 2; L.new(mo.outputs[0], gt.inputs[0]); mi = N.new('ShaderNodeMix'); mi.data_type = 'RGBA'; mi.inputs[6].default_value = (*q['a'], 1); mi.inputs[7].default_value = (*q['b'], 1); L.new(gt.outputs[0], mi.inputs[0]); L.new(mi.outputs[2], b.inputs['Base Color']); L.new(mi.outputs[2], tr.inputs['Color'])
        else: b.inputs['Base Color'].default_value = (*q['a'], 1); tr.inputs['Color'].default_value = (*q['a'], 1)
        return m
    b.inputs['Roughness'].default_value = .8; b.inputs['Metallic'].default_value = q.get('metal', 0)
    if q['doku'].startswith('@') and doku: uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(OYUN + f"doku/h_{q['doku'][1:]}_renk.png", check_existing=True); L.new(uv.outputs[0], t.inputs[0]); L.new(t.outputs[0], b.inputs['Base Color']); return m
    if not doku or q['doku'].startswith('@'): b.inputs['Base Color'].default_value = (*ort(ad), 1); return m
    r = ph.doku(q['doku'], '2k', 'jpg'); uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / q['boy'],) * 3; L.new(uv.outputs[0], mp.inputs[0])
    def im(k, renk): t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(r[k], check_existing=True); t.image.colorspace_settings.name = 'sRGB' if renk else 'Non-Color'; L.new(mp.outputs[0], t.inputs[0]); return t
    a = im('renk', True); h = N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = q['doy']; L.new(a.outputs[0], h.inputs['Color']); c = N.new('ShaderNodeVertexColor'); c.layer_name = 'renk'; s = N.new('ShaderNodeSeparateColor'); L.new(c.outputs[0], s.inputs[0]); mu = N.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; L.new(h.outputs[0], mu.inputs[6]); g = N.new('ShaderNodeMapRange'); g.inputs[3].default_value = .74; g.inputs[4].default_value = 1.2; L.new(s.outputs[2], g.inputs[0]); cc = N.new('ShaderNodeCombineColor')
    for i in range(3): x = N.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = q['ton'][i]; L.new(g.outputs[0], x.inputs[0]); L.new(x.outputs[0], cc.inputs[i])
    L.new(cc.outputs[0], mu.inputs[7]); k = N.new('ShaderNodeMix'); k.data_type = 'RGBA'; k.blend_type = 'MULTIPLY'; k.inputs[7].default_value = (.47, .40, .33, 1); e = N.new('ShaderNodeMapRange'); e.inputs[1].default_value = .1; e.inputs[2].default_value = 1.; L.new(s.outputs[0], e.inputs[0]); L.new(e.outputs[0], k.inputs[0]); L.new(mu.outputs[2], k.inputs[6]); L.new(k.outputs[2], b.inputs['Base Color'])
    if 'nor' in r: t = im('nor', False); nm = N.new('ShaderNodeNormalMap'); nm.uv_map = 'uv'; L.new(t.outputs[0], nm.inputs['Color']); L.new(nm.outputs[0], b.inputs['Normal'])
    if 'arm' in r: t = im('arm', False); sp = N.new('ShaderNodeSeparateColor'); L.new(t.outputs[0], sp.inputs[0]); L.new(sp.outputs[1], b.inputs['Roughness'])
    return m
def kur(D, doku=True):
    for (b, m), d in D.items():
        o = orgu(f'{b}|{m}', d['p'], d['t'], d['n'], d['u'], d.get('u2'), d['c']); o.data.materials.append(malzeme(m, doku)); o.visible_camera = m != 'golge'
_N = {}
def nesneler(L):
    """hazır modelleri (glTF) yerlerine koyar"""
    from mathutils import Vector
    import glob
    for q in L:
        if q['ad'] not in _N: once = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=sorted(glob.glob(OYUN + f"model/{q['ad']}/*.gltf"))[0]); y = [o for o in bpy.data.objects if o not in once]; bpy.context.view_layer.update(); _N[q['ad']] = [(o.data, o.matrix_world.copy()) for o in y if o.type == 'MESH']; [bpy.data.objects.remove(o) for o in y]
        from mathutils import Matrix
        M = Matrix.Translation(Vector((B @ np.array(q['yer'], float)).tolist())) @ Matrix.Rotation(math.radians(q['don']), 4, 'Z') @ Matrix.Scale(q['olcek'], 4)
        for d, m in _N[q['ad']]: o = bpy.data.objects.new(q['ad'], d); bpy.context.scene.collection.objects.link(o); o.matrix_world = M @ m
def gok(yon, guc=1., gunes=4.2, hdr='/home/user/kaynak5/hdri/kloofendal_48d_partly_cloudy_puresky_2k.hdr', aci=0.):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links; e = N.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(hdr); c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, aci); L.new(c.outputs['Generated'], mp.inputs[0]); L.new(mp.outputs[0], e.inputs[0]); L.new(e.outputs[0], N['Background'].inputs[0]); N['Background'].inputs[1].default_value = guc
    if gunes: s = bpy.data.lights.new('gunes', 'SUN'); s.energy = gunes; s.angle = .0093; s.color = (1, .90, .76); o = bpy.data.objects.new('gunes', s); bpy.context.scene.collection.objects.link(o); from mathutils import Vector; o.rotation_euler = Vector((B @ np.asarray(yon, float)).tolist()).to_track_quat('Z', 'Y').to_euler(); return o
def kamera(yer, hedef, fov=74, boyut=(1280, 720)):
    from mathutils import Vector
    s = bpy.context.scene; c = bpy.data.cameras.new('k'); o = bpy.data.objects.new('k', c); s.collection.objects.link(o); s.camera = o; a, b = Vector((B @ np.asarray(yer, float)).tolist()), Vector((B @ np.asarray(hedef, float)).tolist()); o.location = a; o.rotation_euler = (b - a).to_track_quat('-Z', 'Y').to_euler(); c.lens_unit = 'FOV'; c.angle = math.radians(fov); c.clip_start = .02; s.render.resolution_x, s.render.resolution_y = boyut; return o
GUNES = (.439, .643, .628) # güneşe doğru (oyun eksenleri)
def ciz(yol, orn=24): s = bpy.context.scene; s.cycles.samples = orn; s.cycles.use_denoising = True; s.cycles.max_bounces = 5; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 90; s.render.filepath = yol; bpy.ops.render.render(write_still=True)
