# Hazır modellerin (glTF) mermi gövdeleri: dışbükey parçalara ayırıp nesnekati.npz'ye yazar
#   python nesnekati.py [ad ...]     (adsız: haritada kullanılanların hepsi)
import sys, os, re, json, base64, numpy as np
os.environ.setdefault('OMP_NUM_THREADS', '1')
from multiprocessing import Pool
BURASI = os.path.dirname(os.path.abspath(__file__)); MODEL = BURASI + '/../../oyun/model/'; KUTU = BURASI + '/nesnekati.npz'
MALZEME = {'Barrel_01': 'metal', 'brass': 'metal', 'covered_car': 'metal', 'exterior_aircon_unit': 'metal', 'hand_truck': 'metal', 'metal_': 'metal', 'utility_box': 'metal', 'power_box': 'metal', 'propane': 'metal', 'watering_can': 'metal', 'ceramic': 'tas', 'jug': 'tas', 'planter': 'tas', 'cement': 'kumas', 'trashbag': 'kumas', 'old_tyre': 'kumas'}
def malzeme(ad): return next((m for k, m in MALZEME.items() if ad.startswith(k)), 'ahsap')
def oku(ad):
    """glTF örgüsü: bütün parçalar model eksenlerinde (V, T)"""
    k = MODEL + ad + '/'; g = json.load(open(k + next(f for f in sorted(os.listdir(k)) if f.endswith('.gltf')))); B = [open(k + b['uri'], 'rb').read() if not b['uri'].startswith('data:') else base64.b64decode(b['uri'].split(',', 1)[1]) for b in g['buffers']]
    def al(i): a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; t = np.dtype({5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}[a['componentType']]); n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); s = v.get('byteStride') or t.itemsize * n; return np.ndarray((a['count'], n), t, B[v['buffer']], o, (s, t.itemsize)).copy()
    P, T = [], []; say = [0]
    def gez(i, M):
        d = g['nodes'][i]
        if 'matrix' in d: m = np.array(d['matrix'], float).reshape(4, 4).T
        else:
            x, y, z, w = d.get('rotation', (0, 0, 0, 1)); m = np.eye(4); m[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * np.array(d.get('scale', (1, 1, 1))); m[:3, 3] = d.get('translation', (0, 0, 0))
        M = M @ m
        if 'mesh' in d:
            for p in g['meshes'][d['mesh']]['primitives']:
                if p.get('mode', 4) != 4: continue
                v = al(p['attributes']['POSITION']).astype(float) @ M[:3, :3].T + M[:3, 3]; t = al(p['indices']).astype(int).reshape(-1, 3) if 'indices' in p else np.arange(len(v)).reshape(-1, 3); P.append(v); T.append(t + say[0]); say[0] += len(v)
        for c in d.get('children', ()): gez(c, M)
    for i in g['scenes'][g.get('scene', 0)]['nodes']: gez(i, np.eye(4))
    return np.concatenate(P), np.concatenate(T)
def kabuk(p):
    from scipy.spatial import ConvexHull
    try: h = ConvexHull(p, qhull_options='QJ Pp'); return h.volume, p[h.vertices]
    except Exception: return 0., p
def parcala(p, n, kazanc=.045):
    """yüzey noktalarını, dışbükey kabukların toplam hacmini en çok azaltan düzlemlerle böler"""
    L = [(*kabuk(p), p, 0)]; ilk = L[0][0]; A = {}; say = 1
    def en(p, v):
        iyi = (0., None); lo, hi = p.min(0), p.max(0)
        for e in range(3):
            if hi[e] - lo[e] < .10: continue
            for f in (.12, .25, .38, .5, .62, .75, .88):
                k_ = lo[e] + (hi[e] - lo[e]) * f; m, w = p[:, e] < k_ + .012, p[:, e] > k_ - .012
                if m.sum() < 12 or w.sum() < 12: continue
                k = v - kabuk(p[m])[0] - kabuk(p[w])[0]
                if k > iyi[0]: iyi = (k, (m, w))
        return iyi
    while len(L) < n:
        for v, _, q, no in L:
            if no not in A: A[no] = en(q, v)
        i = max(range(len(L)), key=lambda i: A[L[i][3]][0]); k, m = A[L[i][3]]
        if m is None or k < kazanc * ilk: break
        q = L.pop(i)[2]; L += [(*kabuk(q[m[0]]), q[m[0]], say), (*kabuk(q[m[1]]), q[m[1]], say + 1)]; say += 2
    return [sade(h) for v, h, _, _ in L if v > 1e-6]
def sade(h, n=28):
    """köşe sayısını azaltır: birbirine en uzak köşeler kalır"""
    if len(h) <= n: return h.astype('f4')
    s = [int(np.argmax(h @ [1, .3, .2]))]; d = np.linalg.norm(h - h[s[0]], axis=1)
    while len(s) < n: s.append(int(np.argmax(d))); d = np.minimum(d, np.linalg.norm(h - h[s[-1]], axis=1))
    return h[s].astype('f4')
def bol(ad):
    V, T = oku(ad); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; A = np.linalg.norm(np.cross(b - a, c - a), axis=1); r = np.random.default_rng(1); i = r.choice(len(T), 9000, p=A / A.sum()); u = r.random((9000, 2)); u[u.sum(1) > 1] = 1 - u[u.sum(1) > 1]; p = np.r_[a[i] + (b[i] - a[i]) * u[:, :1] + (c[i] - a[i]) * u[:, 1:], V[r.permutation(len(V))[:3000]]]
    b_ = np.ptp(V, 0).max(); return ad, parcala(p, 16 if b_ > 1.2 else 8, .012 if b_ > 1.8 else .03 if b_ > .8 else .06), len(T)
def kati():
    """ad -> dışbükey nokta kümeleri"""
    Z = np.load(KUTU); D = {}
    for k in Z.files: ad, i = k.rsplit('|', 1); D.setdefault(ad, []).append(Z[k])
    return D
if __name__ == '__main__':
    adlar = sys.argv[1:]
    if not adlar: adlar = sorted({a for f in os.listdir(BURASI) if f.endswith('.py') and f != 'nesnekati.py' for a in re.findall(r"'([A-Za-z_]+\w*)'", open(BURASI + '/' + f).read()) if os.path.isdir(MODEL + a)})
    eski = kati() if os.path.exists(KUTU) and sys.argv[1:] else {}
    with Pool(4) as h:
        for ad, L, n in h.imap_unordered(bol, adlar): eski[ad] = L; print('%-26s %7d üçgen -> %2d parça, %3d nokta' % (ad, n, len(L), sum(map(len, L))), flush=True)
    np.savez_compressed(KUTU, **{f'{a}|{i}': p for a, L in eski.items() for i, p in enumerate(L)}); print(os.path.getsize(KUTU) // 1024, 'KB')
