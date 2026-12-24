# Eşyaların mermi gövdeleri: çizilen her irice parça (bakır, küp, rulo kilim, asılı kilim ...) zaten bir engelin içinde değilse kendi dışbükey gövdesini alır
import numpy as np
from collections import Counter
from scipy.spatial import ConvexHull, cKDTree
from malzemeler import MAL
from nesnekati import kati as _kati, malzeme, sade
ATLA = {'golge', 'yaprak', 'karanlik', 'cam', 'su', 'toprak', 'kablo', 'fenercam', 'harc', 'cay', 'porselen', 'ot', 'dalcik', 'arnavut'}
_H = {}
def yuzler(p):
    try: return ConvexHull(p, qhull_options='QJ Pp').equations
    except Exception: return None
def modeller(S, q, nokta):
    """hazır modelin gövdeleri, haritadaki yerinde"""
    if not _H: _H.update(_kati())
    f = np.radians(q['don']); c, s = np.cos(f), np.sin(f); R = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]); m = 'm:' + malzeme(q['ad'])
    L = [(p * q['olcek']) @ R.T + nokta for p in _H.get(q['ad'], ())]; S.kati.extend((m, p) for p in L); p = np.concatenate(L); en = np.ptp(p, 0)
    if en[1] > .34 and max(en[0], en[2]) > .3: S.kati.append((m.replace('m:', 'y:'), sade(p[ConvexHull(p).vertices].astype(float), 28))) # irice eşya insanı da durdurur
def ornekle(t, n, r):
    """üçgenlerin üstünden alana göre n nokta"""
    A = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1); i = np.searchsorted(np.cumsum(A), (np.arange(n) + .5) / n * A.sum()).clip(0, len(t) - 1); return (t[i] * r.dirichlet((1, 1, 1), n)[..., None]).sum(1)
def ekle(S, komsu=()):
    K = [(m, np.asarray(p, float)) for m, p in list(S.kati) + [x for k in komsu for x in k] if not m.startswith('y:')]; E = [yuzler(p) for _, p in K]; lo = np.array([p.min(0) for _, p in K]); hi = np.array([p.max(0) for _, p in K]); say = Counter(); r = np.random.default_rng(0); var = set()
    def ortulu(s):
        ic = np.zeros(len(s), bool)
        for i in np.flatnonzero((lo < s.max(0) + .05).all(1) & (hi > s.min(0) - .05).all(1)):
            if E[i] is not None: ic |= (s @ E[i][:, :3].T + E[i][:, 3] < .05).all(1)
        return ic.mean() > .8
    def bol(p, sinir, n=4):
        """kabuk parçadan çok taşıyorsa uzun ekseninden ikiye böl"""
        try: h = ConvexHull(p, qhull_options='QJ Pp')
        except Exception: return []
        t = p[h.simplices]; o = ornekle(t, 160, r); d = cKDTree(p).query(o)[0]
        if n and d.mean() > sinir + .3 * np.sqrt(h.area / len(p)):
            e = int(np.argmax(np.ptp(p, 0))); k = (p[:, e].min() + p[:, e].max()) / 2; a, b = p[p[:, e] < k + .012], p[p[:, e] > k - .012]
            if len(a) > 20 and len(b) > 20: return bol(a, sinir, n - 1) + bol(b, sinir, n - 1)
        q = p[h.vertices]; m = q - q.mean(0); u, w, v = np.linalg.svd(m, full_matrices=False)
        if np.ptp(m @ v[2]) < .02: q = np.r_[q - v[2] * .012, q + v[2] * .012] # kumaş gibi yassı parça
        return [sade(q, 24)]
    for (b, m), L in S.yig.items():
        if m in ATLA: continue
        ses = MAL.get(m, {}).get('ses', m)
        for a in L:
            P, H, T = a[0].astype(float), a[6], a[3]; TH = H[T[:, 0]]; o = np.argsort(TH, kind='stable'); g = np.flatnonzero(np.r_[True, np.diff(TH[o]) != 0, True])
            for i, j in zip(g[:-1], g[1:]):
                t = P[T[o[i:j]]]; q = t.reshape(-1, 3); w = np.sort(np.ptp(q, 0)); ince = .22 if m == 'kabuk' else .13; iz = (m, *q.min(0).round(2), *q.max(0).round(2))
                if (w[1] < ince and not (m != 'kabuk' and w[2] > 1. and w[1] > .06)) or iz in var: continue
                var.add(iz); p = np.r_[ornekle(t, 260 if w[2] < 1.5 else 700, r), q[r.permutation(len(q))[:300]]]
                if ortulu(p[r.permutation(len(p))[:120]]): continue
                for h in bol(p, .05 if m == 'kabuk' else max(.04, .10 * w[1])): S.kati.append(('m:' + ses, h)); say[m] += 1
    print('  mermi gövdeleri', sum(say.values()), dict(say.most_common(14)))
