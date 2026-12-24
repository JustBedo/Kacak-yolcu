# Haritayı oyuna aktarır: köşe boyası (kir, ton), ışık haritası yerleşimi, örgü kutusu, engeller
import sys, json, numpy as np
sys.path.insert(0, '/home/user/yeni/atolye')
from geo import *
from oyuna import yaz, OYUN
from malzemeler import MAL
def birles(S):
    """(bölge, malzeme) -> birleşik diziler"""
    D = {}
    for (b, m), v in S.yig.items():
        k = 0; t = []
        for a in v: t.append(a[3] + k); k += len(a[0])
        D[b, m] = dict(p=np.concatenate([a[0] for a in v]), n=birim(np.concatenate([a[1] for a in v])).astype('f4'), u=np.concatenate([a[2] for a in v]), t=np.concatenate(t), l=np.concatenate([a[4] for a in v]), c=np.concatenate([a[5] for a in v]), h=np.concatenate([a[6] for a in v]), y=np.concatenate([a[7] for a in v]))
    return D
def bolumle(D, g=13.):
    """bölgeleri g metrelik karelere ayırır: uzaktaki ve görünmeyen parçalar çizilmesin"""
    Y = {}
    for (b, m), d in D.items():
        c = d['p'][d['t']].mean(1); k = np.floor(c[:, [0, 2]] / g + 1e-6).astype(int); a = np.clip(k + 1, 0, 99); a = a[:, 0] * 100 + a[:, 1]; son = '_yaprak' if b.endswith('_yaprak') else ''; kok = b[:-7] if son else b
        for q in np.unique(a): t = d['t'][a == q]; v, i = np.unique(t, return_inverse=True); Y[f'{kok}_{q:04d}{son}', m] = {e: (i.reshape(-1, 3).astype('i4') if e == 't' else x[v]) for e, x in d.items()}
    return Y
def teget(d):
    p, u, t, n = d['p'].astype(float), d['u'].astype(float), d['t'], d['n'].astype(float); e1 = p[t[:, 1]] - p[t[:, 0]]; e2 = p[t[:, 2]] - p[t[:, 0]]; a = u[t[:, 1]] - u[t[:, 0]]; b = u[t[:, 2]] - u[t[:, 0]]; r = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]; r = np.where(np.abs(r) < 1e-14, 1e-14, r); T = (e1 * b[:, 1:] - e2 * a[:, 1:]) * np.sign(r)[:, None]; B = (e2 * a[:, :1] - e1 * b[:, :1]) * np.sign(r)[:, None]; G = np.zeros_like(p); H = np.zeros_like(p)
    for i in range(3): np.add.at(G, t[:, i], T); np.add.at(H, t[:, i], B)
    G = G - (G * n).sum(1, keepdims=True) * n; z = np.linalg.norm(G, axis=1) < 1e-12; G[z] = np.cross(n[z], [0.3, .5, .8]); G = birim(G); w = np.where((np.cross(n, G) * H).sum(1) < 0, -1., 1.); return np.c_[G, w].astype('f4')
def isinlar(D, ek=()):
    import embreex.rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    k = 0; P, T = [], []
    for (b, m), d in [q for E in (D, *ek) for q in E.items()]:
        if m in ('cam', 'su', 'yaprak'): continue
        P.append(d['p']); T.append(d['t'] + k); k += len(d['p'])
    s = rs.EmbreeScene(); TriangleMesh(s, np.concatenate(P).astype('f4'), np.concatenate(T).astype('i4')); return s
def boya(D, tohum=3, isin=20, ek=()):
    """köşe rengi R: kir (dip, kuytu), A: yakın çevre kapalılığı"""
    s = isinlar(D, ek); r = np.random.default_rng(tohum); u = r.random((isin, 2)); f = 2 * np.pi * u[:, 0]; q = np.sqrt(u[:, 1]); Y = np.c_[q * np.cos(f), q * np.sin(f), np.sqrt(1 - u[:, 1])]
    for (b, m), d in D.items():
        if m in ('cam', 'su', 'isik', 'yaprak', 'golge'): continue
        p, n = d['p'].astype(float), d['n'].astype(float); y = np.where(np.abs(n[:, 1:2]) < .9, [[0., 1, 0]], [[1., 0, 0]]); a = birim(np.cross(y, n)); c = np.cross(n, a); o = p + n * .012; K = np.zeros(len(p))
        for w in Y: v = a * w[0] + c * w[1] + n * w[2]; t = s.run(o.astype('f4'), v.astype('f4'), query='DISTANCE'); K += np.clip(1 - t / 1.3, 0, 1) * (t < 1e6)
        K /= len(Y); t = s.run((p + n * .06 + [0, .02, 0]).astype('f4'), np.tile([0, -1, 0], (len(p), 1)).astype('f4'), query='DISTANCE'); t = np.where(t > 1e6, 9., t); dip = np.exp(-(t / .45) ** 1.3) * (np.abs(n[:, 1]) < .7); d['c'][:, 0] = np.clip(d['c'][:, 0] + dip * .55 + K * .75, 0, 1); d['c'][:, 3] = 1 - np.clip(K, 0, 1)
def yerlestir(D, yogunluk=14., boy=2048, pay=1.5):
    """ışık haritası: parçaları raflara dizer. d['u2']: 0-1, d['s']: sayfa"""
    R = []
    for key, d in D.items():
        if key[1] in ('yaprak', 'golge'): continue # ışık haritası istemezler
        o = np.argsort(d['h'], kind='stable'); h = d['h'][o]; b = np.flatnonzero(np.r_[True, h[1:] != h[:-1]]); lo = np.minimum.reduceat(d['l'][o], b, axis=0); hi = np.maximum.reduceat(d['l'][o], b, axis=0); y = d['y'][o][b]; no = np.repeat(np.arange(len(b)), np.diff(np.r_[b, len(h)])); q = np.empty(len(h), int); q[o] = no; d['q'] = q; d['lo'] = lo; d['hi'] = hi; d['yy'] = y; R.append((key, lo, hi, y))
    W = np.concatenate([(hi - lo) * y[:, None] for _, lo, hi, y in R]) * yogunluk; cev = W[:, 1] > W[:, 0]; w = np.where(cev[:, None], W[:, ::-1], W); w = np.ceil(np.maximum(w, .5)) + 2 * pay; w = np.minimum(w, boy); s = np.lexsort((-w[:, 0], -w[:, 1])); X = np.zeros((len(w), 3)); x = y = h = 0.; sy = 0
    for i in s:
        a, b = w[i]
        if x + a > boy: x = 0.; y += h; h = 0.
        if y + b > boy: sy += 1; x = y = h = 0.
        X[i] = x, y, sy; x += a; h = max(h, b)
    dolu = (w[:, 0] * w[:, 1]).sum() / boy ** 2; k = 0
    for key, lo, hi, yy in R:
        d = D[key]; n = len(lo); q = d['q']; c = cev[k:k + n][q]; g = (d['l'] - lo[q]) * (yy[q] * yogunluk)[:, None]; g = np.where(c[:, None], g[:, ::-1], g); d['u2'] = ((X[k:k + n][q][:, :2] + pay + g) / boy).astype('f4'); d['s'] = X[k:k + n][q][:, 2].astype(int); k += n
    return dict(parca=len(w), sayfa=sy + 1, doluluk=round(float(dolu), 2))
def kutula(S, D, ad, ek=None):
    """bölge başına bir örgü; yüzeyler malzemeye göre"""
    B = sorted({b for b, _ in D}); A = {}; Y = []; n = t = 0
    for b in B:
        for (bb, m), d in sorted(D.items()):
            if bb != b: continue
            g = f'{b}|{m}'; A[g + '_p'] = d['p']; A[g + '_n'] = d['n']; A[g + '_t'] = teget(d); A[g + '_u'] = np.c_[d['u'][:, 0], -d['u'][:, 1]]; A[g + '_c'] = d['c']; A[g + '_f'] = d['t'][:, ::-1]
            if 'u2' in d: A[g + '_u2'] = d['u2']
            Y.append(dict(ad=g, bolge=b, mal=m)); n += len(d['p']); t += len(d['t'])
    M = sorted({m for m, _ in S.kati}); A['k_p'] = np.concatenate([p for _, p in S.kati]) if S.kati else np.zeros((0, 3)); A['k_n'] = np.array([len(p) for _, p in S.kati], int); A['k_m'] = np.array([M.index(m) for m, _ in S.kati], int); kb = yaz('h_' + ad, dict(tur='harita', yuzey=Y, engel=[m[:m.find(':') + 1] + MAL.get(m[m.find(':') + 1:], {}).get('ses', m[m.find(':') + 1:]) for m in M], nesne=S.nesne, isik=S.isik, **(ek or {})), A) // 1024
    print(f'{ad}: {len(B)} bölge, {len(Y)} yüzey, {n} köşe, {t} üçgen, {len(S.kati)} engel, {len(S.nesne)} nesne, {kb} KB'); return dict(kose=n, ucgen=t)
