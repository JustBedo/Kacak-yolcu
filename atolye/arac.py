# Sert ve yarı sert parçalar için kurma araçları: boru, kayış, loft, yuvarlak kutu, yüzeye oturtma
from kumas import *
from mathutils.bvhtree import BVHTree
def birim(a): a = np.asarray(a, float); return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)
def egri(p, n=40, kapali=False):
    """Catmull-Rom eğrisi: kontrol noktalarından eşit aralıklı n nokta"""
    p = np.asarray(p, float); q = np.concatenate([p[-1:], p, p[:2]]) if kapali else np.concatenate([2 * p[:1] - p[1:2], p, 2 * p[-1:] - p[-2:-1]]); o = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, 24, endpoint=False)[:, None]; a, b, c, d = q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    o = np.concatenate(o + ([] if kapali else [q[-2:-1]])); return esit(o, n, kapali)
def esit(p, n, kapali=False):
    p = np.asarray(p, float); r = np.concatenate([p, p[:1]]) if kapali else p; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))]; t = np.linspace(0, s[-1], n, endpoint=not kapali); return np.stack([np.interp(t, s, r[:, k]) for k in range(r.shape[1])], 1)
def uz(p): return np.linalg.norm(np.diff(p, axis=0), axis=1).sum()
def tegetler(p, kapali=False):
    t = np.roll(p, -1, 0) - np.roll(p, 1, 0) if kapali else np.gradient(p, axis=0); return birim(t)
def loft(ad, H, kapali=True, kapak=(True, True), doner=False):
    """H: (halka, nokta, 3). kapali: halkalar kendi içinde kapalı. doner: ilk ve son halka da birleşir. UV metre cinsinden."""
    H = np.asarray(H, float); a, b = H.shape[:2]; V = H.reshape(-1, 3); F = []; k = b if kapali else b - 1
    for i in range(a if doner else a - 1):
        for j in range(k): j2 = (j + 1) % b; i2 = (i + 1) % a; F.append([i * b + j, i * b + j2, i2 * b + j2, i2 * b + j])
    if kapali and not doner:
        if kapak[0]: F.append(list(range(b))[::-1])
        if kapak[1]: F.append([(a - 1) * b + j for j in range(b)])
    o = nesne(ad, V, F); uv = o.data.uv_layers.new(name='metre'); R = np.concatenate([H, H[:, :1]], 1) if kapali else H; u = np.c_[np.zeros(a), np.cumsum(np.linalg.norm(np.diff(R, axis=1), axis=2), 1)]; S = np.concatenate([H, H[:1]]) if doner else H; w = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S, axis=0), axis=2).mean(1))]; uo = u.mean(0); L = []
    for i in range(a if doner else a - 1):
        for j in range(k): L += [(uo[j], w[i]), (uo[j + 1], w[i]), (uo[j + 1], w[i + 1]), (uo[j], w[i + 1])]
    if kapali and not doner:
        for q, s in ((0, kapak[0]), (a - 1, kapak[1])):
            if s:
                P = H[q]; c = P.mean(0); n = birim(np.cross(P[0] - c, P[len(P) // 4] - c)); x = birim(P[0] - c); y = np.cross(n, x); Q = np.stack([(P - c) @ x, (P - c) @ y], 1); Q = Q - Q.min(0) + [0, w[-1] + .01 + q * .0001]; L += [tuple(t) for t in (Q[::-1] if q == 0 else Q)]
    uv.data.foreach_set('uv', np.array(L, np.float32).ravel()); return o
def cerceve(p, kapali=False, ilk=None):
    """yol boyunca burulmayan eksen takımı"""
    t = tegetler(p, kapali); n = np.zeros_like(p); a = np.array([0, 0, 1.]) if ilk is None else np.asarray(ilk, float); a = a - t[0] * (a @ t[0])
    if np.linalg.norm(a) < 1e-3: a = np.cross(t[0], [1, 0, 0])
    n[0] = birim(a)
    for i in range(1, len(p)):
        q = n[i - 1] - t[i] * (n[i - 1] @ t[i]); n[i] = birim(q)
    return t, n, np.cross(t, n)
def boru(ad, p, r, n=8, kapali=False, kapak=True):
    p = np.asarray(p, float); t, a, b = cerceve(p, kapali); r = np.broadcast_to(r, len(p)); f = np.linspace(0, 2 * np.pi, n, endpoint=False); H = p[:, None] + (a[:, None] * np.cos(f)[None, :, None] + b[:, None] * np.sin(f)[None, :, None]) * r[:, None, None]; return loft(ad, H, True, (kapak, kapak), kapali)
def kayis(ad, p, nor, en, kal=.0022, kapali=False, kes=None, seg=3):
    """dokuma kayış: p yolu, nor yüzey normali. Kesit köşeleri hafif yuvarlak. kes: genişlik çarpanı dizisi"""
    p = np.asarray(p, float); nor = birim(nor); t = tegetler(p, kapali); y = birim(np.cross(nor, t)); nor = birim(np.cross(t, y)); en = np.broadcast_to(en, len(p)) * (1 if kes is None else kes); h = kal; r = min(.45 * h, .0008); u = np.linspace(-1, 1, seg + 1); P = []
    for q in u: P.append((q, 1))
    for q in u[::-1]: P.append((q, 0))
    H = np.stack([p + y * (q * (en / 2 - (r if s else 0)))[:, None] + nor * (h if s else 0) for q, s in P], 1); return loft(ad, H[:, ::-1], True, (not kapali,) * 2, kapali)
def yerYaz(o):
    """parçanın düz halindeki (x,z) konumu: arma, dikiş ve şerit desenleri bundan çizilir"""
    m = o.data; lv = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', lv); a = noktalar(o)[lv]; u = m.uv_layers.get('yer') or m.uv_layers.new(name='yer'); u.uv.foreach_set('vector', a[:, [0, 2]].astype(np.float32).ravel()); return o
def kutu(ad, ex, ey, ez, r=.004, seg=3, bol=(1, 1, 1), merkez=(0, 0, 0)):
    """yuvarlak kenarlı kutu"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); 
    for v in bm.verts: v.co = Vector((v.co.x * ex, v.co.y * ey, v.co.z * ez))
    o = bm_nesne(ad, bm); m = degis(o, 'BEVEL', width=min(r, .499 * min(ex, ey, ez)), segments=seg, limit_method='NONE'); m.use_clamp_overlap = True; uygula(o)
    if max(bol) > 1: bolumle(o, bol, (ex, ey, ez))
    a = noktalar(o); noktaYaz(o, a + np.array(merkez)); return yerYaz(o)
def bolumle(o, bol, boyut):
    bm = bmesh.new(); bm.from_mesh(o.data)
    for k in range(3):
        for i in range(1, bol[k]): c = [0, 0, 0]; c[k] = -boyut[k] / 2 + boyut[k] * i / bol[k]; n = [0, 0, 0]; n[k] = 1; bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=c, plane_no=n)
    bm.to_mesh(o.data); bm.free()
def levha(ad, dis, kal, r=.002, seg=2, egim=None):
    """2B çokgenden (x,z) kalınlıklı levha. Ön yüz -y"""
    dis = np.asarray(dis, float); bm = bmesh.new(); a = [bm.verts.new((x, -kal / 2, z)) for x, z in dis]; b = [bm.verts.new((x, kal / 2, z)) for x, z in dis]; n = len(a); f1 = bm.faces.new(a); f2 = bm.faces.new(b[::-1]); [bm.faces.new((a[(i + 1) % n], a[i], b[i], b[(i + 1) % n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = bm_nesne(ad, bm)
    if r: m = degis(o, 'BEVEL', width=r, segments=seg, limit_method='ANGLE', angle_limit=40 * D2); m.use_clamp_overlap = True; uygula(o)
    return o
def yuvarlakDikdortgen(w, h, r, n=5, alt=None):
    r2 = r if alt is None else alt; o = []
    for (cx, cz, a, q) in ((w / 2 - r, h / 2 - r, 0, r), (-w / 2 + r, h / 2 - r, 90, r), (-w / 2 + r2, -h / 2 + r2, 180, r2), (w / 2 - r2, -h / 2 + r2, 270, r2)):
        for i in range(n + 1): t = (a + 90 * i / n) * D2; o.append((cx + math.cos(t) * q, cz + math.sin(t) * q))
    return np.array(o)
def tasi(o, yer=(0, 0, 0), don=None, olcek=1):
    """köşeleri doğrudan taşır (nesne dönüşümü bırakmaz). don: 3x3 dizi ya da euler derece"""
    a = noktalar(o).astype(float) * olcek
    if don is not None: R = np.array(Euler([q * D2 for q in don]).to_matrix()) if np.ndim(don) == 1 else np.asarray(don, float); a = a @ R.T
    noktaYaz(o, a + np.asarray(yer, float)); return o
def aynala(o, ad=None):
    k = kopya(o, ad or o.name + '_y'); a = noktalar(k); a[:, 0] *= -1; noktaYaz(k, a); k.data.flip_normals(); return k
class Yuzey:
    """bir ya da birkaç nesnenin yüzeyi: ışın atma ve en yakın nokta"""
    def __init__(s, *os_):
        V, F, k = [], [], 0
        for o in os_: v = noktalar(o, True); t = ucgenler(o); V.append(v); F.append(t + k); k += len(v)
        s.V, s.F = np.concatenate(V), np.concatenate(F); s.b = BVHTree.FromPolygons(s.V.tolist(), s.F.tolist()); n = np.cross(s.V[s.F[:, 1]] - s.V[s.F[:, 0]], s.V[s.F[:, 2]] - s.V[s.F[:, 0]]); N = np.zeros_like(s.V); [np.add.at(N, s.F[:, i], n) for i in range(3)]; s.N = birim(N)
    def _yum(s, p, i): a, b, c = s.V[s.F[i]]; T = np.stack([b - a, c - a], 1); q = np.linalg.lstsq(T, np.asarray(p) - a, rcond=None)[0]; w = np.array([1 - q.sum(), q[0], q[1]]); return birim(w @ s.N[s.F[i]])
    def isin(s, o, d, mx=2.):
        p, n, i, u = s.b.ray_cast(Vector(o), Vector(birim(d)), mx); return (None, None) if p is None else (np.array(p), s._yum(p, i))
    def yakin(s, o): p, n, i, u = s.b.find_nearest(Vector(o)); return np.array(p), s._yum(p, i)
def oturt(y, noktalar_, pay=0., yon=None):
    """noktaları yüzeye oturtur; (yer, normal) döner"""
    P, N = [], []
    for i, q in enumerate(np.asarray(noktalar_, float)):
        if yon is None: p, n = y.yakin(q)
        else:
            d = np.asarray(yon if np.ndim(yon) == 1 else yon[i], float); p, n = y.isin(q, d)
            if p is None: p, n = y.yakin(q)
        P.append(p + n * pay); N.append(n)
    return np.array(P), np.array(N)
def yum1(p, tur=4, kapali=False, lam=.5):
    p = np.asarray(p, float).copy()
    for _ in range(tur):
        if kapali: p += lam * ((np.roll(p, 1, 0) + np.roll(p, -1, 0)) / 2 - p)
        else: p[1:-1] += lam * ((p[:-2] + p[2:]) / 2 - p[1:-1])
    return p
def govdeKur(sahne=True): v = ayakla(govde(kas=.8, kilo=.52, boy=.5, oran=.7)); return v

def kesAlan(o, f, tut=1):
    """köşe başına f alanının sıfır çizgisinden temiz keser; f*tut < 0 tarafı atılır"""
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); f = np.asarray(f, float) * tut; f = np.where(np.abs(f) < 1e-6, 0, f); lay = bm.verts.layers.float.new('_f')
    for v in bm.verts: v[lay] = f[v.index]
    for e in list(bm.edges):
        a, b = e.verts; fa, fb = a[lay], b[lay]
        if fa * fb < 0: _, n = bmesh.utils.edge_split(e, a, fa / (fa - fb)); n[lay] = 0.
    for q in list(bm.faces):
        s = [v for v in q.verts if v[lay] == 0.]
        if len(s) == 2 and not bm.edges.get(s) and any(v[lay] > 0 for v in q.verts) and any(v[lay] < 0 for v in q.verts):
            try: bmesh.utils.face_split(q, s[0], s[1])
            except ValueError: pass
    bmesh.ops.delete(bm, geom=[q for q in bm.faces if sum(v[lay] for v in q.verts) < 0], context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.verts.layers.float.remove(lay); bm.to_mesh(o.data); bm.free(); return o
def halkalar(o):
    """açık kenarları sıralı halkalar olarak verir (köşe no listeleri)"""
    bm = bmesh.new(); bm.from_mesh(o.data); K = {}
    for e in bm.edges:
        if e.is_boundary: a, b = e.verts[0].index, e.verts[1].index; K.setdefault(a, []).append(b); K.setdefault(b, []).append(a)
    bm.free(); g, R = set(), []
    for s in K:
        if s in g: continue
        y, q = [s], s; g.add(s)
        while True:
            n = [t for t in K[q] if t not in g]
            if not n: break
            q = n[0]; g.add(q); y.append(q)
        R.append(y)
    return sorted(R, key=len, reverse=True)
