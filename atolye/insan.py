# İnsan gövdesi: MakeHuman'ın serbest (CC0) temel örgüsü ve biçim hedeflerinden kurulur. Blender eksenleri: z yukarı, yüz -y'ye bakar, birim metre.
from ortak import *
_ob = None
def _oku():
    global _ob
    if _ob is None:
        v, f, uv, fu, gr, g = [], [], [], [], [], ''
        for l in open(MH + '3dobjs/base.obj'):
            q = l.split()
            if not q: continue
            if q[0] == 'v': v.append([float(x) for x in q[1:4]])
            elif q[0] == 'vt': uv.append([float(x) for x in q[1:3]])
            elif q[0] == 'g': g = q[1]
            elif q[0] == 'f': a = [x.split('/') for x in q[1:]]; f.append([int(x[0]) - 1 for x in a]); fu.append([int(x[1]) - 1 for x in a]); gr.append(g)
        _ob = (np.array(v), f, np.array(uv), fu, gr)
    return _ob
def hedef(yol):
    i, d = [], []
    for l in gzip.open(MH + 'targets/' + yol + '.target.gz', 'rt'):
        q = l.split()
        if len(q) == 4 and q[0][0] != '#': i.append(int(q[0])); d.append([float(x) for x in q[1:]])
    return np.array(i, int), np.array(d)
def govde(kas=.8, kilo=.5, boy=.62, oran=.75, irk='caucasian', ek={}):
    """kas, kilo, boy, oran: 0..1 (.5 ortalama). ek: {hedef yolu: ağırlık}. Dönen: köşeler (yardımcılar dahil), metre, z yukarı"""
    v, *_ = _oku(); v = v.copy(); T = {}
    def kat(ad, w):
        if abs(w) > 1e-4: T[ad] = T.get(ad, 0) + w
    K = {'averagemuscle': 1 - (kas - .5) * 2, 'maxmuscle': (kas - .5) * 2} if kas >= .5 else {'averagemuscle': kas * 2, 'minmuscle': 1 - kas * 2}
    W = {'averageweight': 1 - (kilo - .5) * 2, 'maxweight': (kilo - .5) * 2} if kilo >= .5 else {'averageweight': kilo * 2, 'minweight': 1 - kilo * 2}
    kat(f'macrodetails/{irk}-male-young', 1)
    for k, a in K.items():
        for w, b in W.items():
            kat(f'macrodetails/universal-male-young-{k}-{w}', a * b)
            if boy != .5: kat(f'macrodetails/height/male-young-{k}-{w}-{"maxheight" if boy > .5 else "minheight"}', a * b * abs(boy - .5) * 2)
            if oran != .5: kat(f'macrodetails/proportions/male-young-{k}-{w}-{"idealproportions" if oran > .5 else "uncommonproportions"}', a * b * abs(oran - .5) * 2)
    for k, w in ek.items(): kat(k, w)
    for ad, w in T.items():
        i, d = hedef(ad)
        if len(i): v[i] += d * w
    v *= .1; v = np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1); return v
def grup(ad):
    g = json.load(open(MH + 'mesh_metadata/basemesh_vertex_groups.json'))[ad]; return np.concatenate([np.arange(a, b + 1) for a, b in g])
def yuzler(adlar): v, f, uv, fu, gr = _oku(); return [f[i] for i in range(len(f)) if gr[i] in adlar]
def gruplar(): from collections import Counter; return Counter(_oku()[4])
def ayakla(v): b = grup('body'); z = v[b, 2].min(); v = v.copy(); v[:, 2] -= z; return v
def parca(ad, v, sec_yuz, kol=None):
    """seçilen yüzlerden yeni nesne; dönen nesnenin 'kay' özniteliği temel örgüdeki köşe no"""
    kul = np.unique(np.concatenate([np.array(q) for q in sec_yuz])); yer = {int(k): i for i, k in enumerate(kul)}; o = nesne(ad, v[kul], [[yer[k] for k in q] for q in sec_yuz], kol); a = o.data.attributes.new('kay', 'INT', 'POINT'); a.data.foreach_set('value', kul.astype(np.int32)); return o
def iskeletVeri(): return json.load(open(MH + 'rigs/standard/rig.game_engine.json')), json.load(open(MH + 'rigs/standard/weights.game_engine.json'))['weights']
def eklem(v, s):
    if s['strategy'] == 'CUBE': return v[grup(s['cube_name'])].mean(0)
    if s['strategy'] == 'MEAN': return v[s['vertex_indices']].mean(0)
    if s['strategy'] == 'VERTEX': return v[s['vertex_index']]
    raise ValueError(s['strategy'])
def iskelet(v, ad='iskelet'):
    R, W = iskeletVeri(); R = R.get('bones', R); a = bpy.data.armatures.new(ad); o = bpy.data.objects.new(ad, a); bpy.context.scene.collection.objects.link(o); sec(o); bpy.ops.object.mode_set(mode='EDIT')
    for k, b in R.items(): e = a.edit_bones.new(k); e.head = eklem(v, b['head']); e.tail = eklem(v, b['tail']); e.roll = b['roll']
    for k, b in R.items():
        if b['parent']: a.edit_bones[k].parent = a.edit_bones[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT'); return o
