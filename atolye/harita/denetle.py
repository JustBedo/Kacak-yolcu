# Denetim: oyuncunun gidebildiği her yerden bakıp arkası boş yüzeyleri ve delikleri bulur
#   python denetle.py [ışın] -> en çok görünen kusurların listesi, /tmp/gezinti.npy (gidilebilen zemin)
import sys, os, pickle, numpy as np, trimesh, nesnekati
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
HARITA = os.environ.get('HARITA', 'tashan'); KAMPUS = HARITA == 'kampus'; PARCA = dict(kampus=('kyapi', 'kesya'), halic=('hyapi', 'hic', 'hdis', 'hesya')).get(HARITA, ('han', 'sokak', 'esya'))
def yukle(atla=('golge', 'yaprak'), model=True):
    P, T, B, N = [], [], [], []; k = 0
    for a in PARCA:
        for (b, m), d in pickle.load(open(f"{os.environ.get('D_YOL', '/tmp')}/D_{a}.pkl", 'rb')).items():
            if m in atla: continue
            P.append(d['p']); T.append(d['t'] + k); k += len(d['p']); B += [(f'{a}/{b}', m)] * 1; N.append(np.full(len(d['t']), len(B) - 1))
        for q in pickle.load(open(f'/tmp/C_{a}.pkl', 'rb'))['nesne'] if model else ():
            v, t = nesnekati.oku(q['ad']); f = np.radians(q['don']); c, s = np.cos(f), np.sin(f); P.append((v * q['olcek'] @ np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]]) + q['yer']).astype('f4')); T.append(t + k); k += len(v); B.append((f"{a}/{q['ad']}", 'model')); N.append(np.full(len(t), len(B) - 1))
    return np.concatenate(P).astype('f4'), np.concatenate(T).astype('i4'), np.concatenate(N), B
class Dunya:
    def __init__(k):
        k.P, k.T, k.no, k.ad = yukle(); k.s = rs.EmbreeScene(); TriangleMesh(k.s, k.P[k.T].astype('f4')); a, b, c = (k.P[k.T[:, i]] for i in range(3)); n = np.cross(b - a, c - a); k.n = n / np.maximum(1e-12, np.linalg.norm(n, axis=1, keepdims=True))
    def at(k, o, d, uz=200.):
        r = k.s.run(np.asarray(o, 'f4'), np.asarray(d, 'f4'), query='INTERSECT', output=1); return r['primID'], np.where(r['primID'] < 0, 1e9, r['tfar'])
def gezin(W, bas, a=.4, basamak=.52, inis=3.2):
    """doğuş yerlerinden yayılarak yürünebilen zemini bulur"""
    G = {}; sira = []
    for x, y, z in bas: h = (round(x / a), round(z / a)); G[h] = [y]; sira.append((*h, y))
    while sira:
        S = np.array(sira, float); yeni = []
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            o = np.c_[S[:, 0] * a, S[:, 2], S[:, 1] * a]; v = np.tile([dx, 0, dz], (len(S), 1)).astype('f4'); ok = np.ones(len(S), bool)
            for h in (.62, 1.1, 1.7): _, t = W.at(o + [0, h, 0], v); ok &= t > a + .30
            q = o + v * a; _, t = W.at(q + [0, 1.2, 0], np.tile([0, -1, 0], (len(S), 1))); y = q[:, 1] + 1.2 - t; dy = y - o[:, 1]; ok &= (dy < basamak) & (dy > -inis); _, u = W.at(np.c_[q[:, 0], y + .3, q[:, 2]], np.tile([0, 1, 0], (len(S), 1))); ok &= u > 1.5
            for i in np.flatnonzero(ok):
                h = (int(S[i, 0]) + dx, int(S[i, 1]) + dz); L = G.setdefault(h, [])
                if all(abs(e - y[i]) > .45 for e in L): L.append(float(y[i])); yeni.append((*h, float(y[i])))
        sira = yeni
    return np.array([(h[0] * a, y, h[1] * a) for h, L in G.items() for y in L])
if __name__ == '__main__':
    W = Dunya(); n = int(sys.argv[1]) if len(sys.argv) > 1 else 1500; Y = 1.8
    B = [(x * 1.2, 0., z * 1.2) for x, z in ((26.4, 48.6), (24.9, 50), (23.1, 51.2), (25.2, 52.7), (37.4, 48.6), (39.6, 49), (38.2, 50.9), (40.4, 51.3))] + [(x * 1.2, Y, z * 1.2) for x, z in ((27, 4), (29.5, 3.6), (32, 4), (34.5, 3.6), (28.2, 6.6), (30.8, 6.8), (33.4, 6.6), (25.6, 6.2))]
    if KAMPUS: Y = 2.1; B = [(17, 0., 70), (26.6, 0., 70.4), (31, Y, 6.6), (50.6, Y, 4.6)]
    if HARITA == 'halic': B = [(20, 0., 66), (45, 0., 66), (37, 2.4, 3)]
    Z = gezin(W, B); np.save('/tmp/gezinti.npy', Z); print('gidilebilen hücre', len(Z), 'alan %.0f m²' % (len(Z) * .16), 'sınır', Z.min(0).round(1), Z.max(0).round(1), 'yükseklikler', np.unique(np.round(Z[:, 1], 1)))
    from malzemeler import MAL; kumas = np.array([MAL.get(m, {}).get('tur') == 'kumas' for _, m in W.ad])[W.no]; r = np.random.default_rng(1); s = r.permutation(len(Z))[:5000]; K = []
    for goz in (1.65, 2.5):
        for i in range(0, len(s), 500):
            p = Z[s[i:i + 500]] + [0, goz, 0]; o = np.repeat(p, n, 0); v = r.normal(size=(len(o), 3)); v[:, 1] *= .6; v /= np.linalg.norm(v, axis=1, keepdims=True); f, t = W.at(o, v); ar = (f >= 0) & ((W.n[f] * v).sum(1) > 1e-4) & (t > .25) & ~kumas[f]; bos = (f < 0) & (v[:, 1] < -.02)
            for m, tur in ((ar, 0), (bos, 1)): j = np.flatnonzero(m); K.append(np.c_[np.full(len(j), tur), np.where(tur, 0, f[j]), (o[j] + v[j] * np.minimum(t[j], 60)[:, None]), o[j]])
    K = np.concatenate(K); top = 2 * len(s) * n; print('ışın %d, arka yüz %.3f%%, boşluk %.3f%%' % (top, 100 * (K[:, 0] == 0).mean() * len(K) / top, 100 * (K[:, 0] == 1).sum() / top))
    A = K[K[:, 0] == 0]; g = np.floor(A[:, 2:5] / 2.4).astype(int); u, ix, c = np.unique(np.c_[W.no[A[:, 1].astype(int)], g], axis=0, return_inverse=True, return_counts=True); ix = ix.reshape(-1)
    for q in np.argsort(-c)[:int(sys.argv[2]) if len(sys.argv) > 2 else 45]: e = A[ix == q]; print('%6d %-26s %-10s yer %s  bakan %s' % (c[q], *W.ad[u[q, 0]], np.round(np.median(e[:, 2:5], 0), 1), np.round(e[len(e) // 2, 5:8], 1)))
    A = K[K[:, 0] == 1]; g = np.floor(A[:, 5:8] / 6).astype(int)
    if len(A):
        u, ix, c = np.unique(g, axis=0, return_inverse=True, return_counts=True); ix = ix.reshape(-1)
        for q in np.argsort(-c)[:14]: e = A[ix == q]; d = e[:, 2:5] - e[:, 5:8]; print('boşluk %5d bakan %s yön %s' % (c[q], np.round(np.median(e[:, 5:8], 0), 1), np.round(np.median(d / np.linalg.norm(d, axis=1, keepdims=True), 0), 2)))
