# Görünen örgü ile çarpışma gövdelerini karşılaştırır: içinden geçilen duvar ya da görünmez duvar var mı
import sys, pickle, numpy as np
from denetle import *
from scipy.spatial import ConvexHull
from malzemeler import MAL
def govdeler(atla):
    P, T, M = [], [], []; k = 0
    for a in PARCA:
        for m, p in pickle.load(open(f'/tmp/C_{a}.pkl', 'rb'))['kati']:
            if m.startswith(atla): continue
            p = np.asarray(p, float)
            try: h = ConvexHull(p, qhull_options='QJ')
            except Exception: print('bozuk gövde', m, p.mean(0).round(2)); continue
            t = h.simplices.copy(); n = np.cross(p[t[:, 1]] - p[t[:, 0]], p[t[:, 2]] - p[t[:, 0]]); t[(n * h.equations[:, :3]).sum(1) < 0] = t[(n * h.equations[:, :3]).sum(1) < 0][:, ::-1]; P.append(p); T.append(t + k); k += len(p); M += [m] * len(t)
    return np.concatenate(P).astype('f4'), np.concatenate(T), np.array(M)
def bak(baslik, atla):
    P, T, M = govdeler(atla); K = Dunya.__new__(Dunya); K.P, K.T = P, T; K.s = rs.EmbreeScene(); TriangleMesh(K.s, P[T].astype('f4')); a, b, c = (P[T[:, i]] for i in range(3)); n = np.cross(b - a, c - a); K.n = n / np.maximum(1e-12, np.linalg.norm(n, axis=1, keepdims=True)); r = np.random.default_rng(2); L = []; top = 0; print('=====', baslik, len(P), 'köşe')
    # zemin: görünen ile gövde aynı yükseklikte mi
    o = Z + [0, .8, 0]; d = np.tile([0, -1., 0], (len(Z), 1)); _, u = W.at(o, d); _, v = K.at(o, d); f = u - v; print('zemin farkı > 6 cm: %.2f%%' % (100 * (abs(f) > .06).mean())); i = np.flatnonzero(abs(f) > .06); g = np.floor(Z[i] / 1.6).astype(int); q, ix, c = np.unique(g, axis=0, return_inverse=True, return_counts=True); ix = ix.reshape(-1)
    for j in np.argsort(-c)[:12]: e = i[ix == j]; print('   zemin %4d yer %s fark %.2f' % (c[j], np.median(Z[e], 0).round(1), np.median(np.clip(f[e], -9, 9))))
    for h in (.35, .75, 1.15, 1.6):
        s = r.integers(0, len(Z), 250000); fi = r.random(len(s)) * 2 * np.pi; o = Z[s] + [0, h, 0]; d = np.c_[np.cos(fi), np.zeros(len(s)), np.sin(fi)]; tv = np.full(len(s), 0.); p = o.copy(); ac = np.ones(len(s), bool); fv = np.zeros(len(s), int)
        for _ in range(4): # kumaşın içinden geç
            j = np.flatnonzero(ac); fa, t = W.at(p[j], d[j]); tv[j] += np.minimum(t, 200); fv[j] = fa; y = (fa >= 0) & yumusak[fa]; ac[:] = False; ac[j[y]] = True; p[j[y]] += d[j[y]] * (t[y, None] + .004)
        fk, tk = K.at(o, d); top += len(s); e = tv - tk; m = (np.minimum(tv, tk) < 25) & (abs(e) > .14); L.append(np.c_[np.full(m.sum(), h), np.sign(e[m]), o[m] + d[m] * np.minimum(tv, tk)[m][:, None], e[m], fv[m], fk[m], o[m]])
    L = np.concatenate(L); print('ışın', top, 'görünmez duvar %.2f%%' % (100 * (L[:, 1] > 0).sum() / top), 'içinden geçilen %.2f%%' % (100 * (L[:, 1] < 0).sum() / top))
    for isa, ad in ((-1, 'İÇİNDEN GEÇİLEN'), (1, 'GÖRÜNMEZ')):
        A = L[L[:, 1] == isa]; g = np.floor(A[:, 2:5] / 1.0).astype(int); q, ix, c = np.unique(g, axis=0, return_inverse=True, return_counts=True); ix = ix.reshape(-1); print(ad)
        for j in np.argsort(-c)[:N_]: e = A[ix == j]; k_ = int(np.median(e[:, 6])); print('   %5d yer %s fark %.2f  görünen %s  gövde %s  bakan %s' % (c[j], np.median(e[:, 2:5], 0).round(1), np.median(np.clip(abs(e[:, 5]), 0, 9)), ' '.join(W.ad[W.no[k_]]) if k_ >= 0 else '-', M[int(np.median(e[:, 7]))] if np.median(e[:, 7]) >= 0 else '-', np.median(e[:, 8:11], 0).round(1)))
if __name__ == '__main__':
    W = Dunya(); Z = np.load('/tmp/gezinti.npy'); N_ = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    yumusak = np.array([MAL.get(m, {}).get('tur') == 'kumas' or m in ('su', 'cam', 'yaprak') or MAL.get(m, {}).get('ses') == 'kumas' for _, m in W.ad])[W.no]
    for ad, atla in (('MERMİ', 'y:'), ('YÜRÜME', 'm:')): bak(ad, atla)
