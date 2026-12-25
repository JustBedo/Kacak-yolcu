# Aktarılmış haritada yerinde düzeltme: köşeleri oynatır, sayılarını ve ışık haritasındaki yerlerini değiştirmez.
# Yüzeylerin birleştiği yerlerdeki gök görünen kıl payı aralıkları kapatır, tabelaları dağıtır.  Sıra: aktar.py, duzelt.py, harita_al.gd
import os, sys, json, pickle, numpy as np
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import connected_components
sys.path.insert(0, '/home/user/yeni/atolye')
from sokak import *
HAM = '/home/user/yeni/oyun/ham/h_%s.bin'
# tonozlu geçitler: ad, baş, uç, genişlik, taban, üzengi, tepe (tashan.py'deki gecit() çağrılarıyla aynı)
GECIT = (('savunma', (28.2, 6.4), (27.1, 6.4), 2.4, 1.8, 2.05, 1.15), ('savunma', (37.8, 13.8), (37.8, 11.4), 4.6, 1.8, 2.6, 2.2), ('savunma', (46.2, 6.6), (49.8, 6.6), 3.6, 1.8, 2.4, 1.9), ('carsi', (27.1, 19.2), (30.58, 19.2), 2.9, 1.8, 2.45, 1.65), ('abbara', (9, 58.2), (9, 53.1), 4.4, 0, 2., 2.), ('abbara', (19.8, 42), (34.1, 42), 3., 0, 2., 1.35))
class Ham:
    """h_<ad>.bin: başlık ve ham diziler; diziler yerinde değişir"""
    def __init__(k, ad):
        k.yol = HAM % ad; b = open(k.yol, 'rb').read(); assert b[:4] == b'BSK1'; h = int(np.frombuffer(b[4:8], '<u4')[0]); k.bas = b[:8 + h]; k.j = json.loads(b[8:8 + h].decode()); k.b = bytearray(b[8 + h:])
    def al(k, ad, n): q = k.j['dizi'][ad]; return np.frombuffer(memoryview(k.b), '<f4' if q['tur'] == 'f' else '<i4', int(q['say']), int(q['bas'])).reshape(-1, n)
    def yaz(k): open(k.yol, 'wb').write(k.bas + bytes(k.b))
def uclar(D, bolge, p0, p1, w, y0, hs, K, pay=.05, dis=.012):
    """geçidin iki ucunu cephe kemerinin arkasına sokar; yalnız geçidin kendi köşeleri (üçgenleri içeride kalanlar) oynar"""
    e_ = Kemer(w, K).egri(60); n = 0
    for o, u in ((p0, p1), (p1, p0)):
        o3 = np.array([o[0], y0, o[1]]); a = birim([u[0] - o[0], 0, u[1] - o[1]]); r = np.cross(a, YUK)
        for (b, m), d in D.items():
            if not b.startswith(bolge) or m in ('karanlik', 'fenercam', 'demir', 'golge'): continue
            q = d['p'].astype(float) - o3; t = q @ a; e = q @ r; h = q[:, 1]; uc = np.abs(t) < .03
            if not uc.any(): continue
            dv = uc & (np.abs(np.abs(e) - w / 2) < .03) & (h > -.02) & (h < hs + .001); i = np.flatnonzero(uc & (h > hs + .001)); tz = np.zeros(len(q), bool); tz[i] = np.min(np.hypot(e[i, None] - e_[None, :, 0], h[i, None] - hs - e_[None, :, 1]), 1) < .02
            s = dv | tz
            if not s.any(): continue
            f = d['t']; g = t[f].max(1) + t[f].min(1); ic = np.zeros(len(q), bool); ic[f[g > .06].ravel()] = True; ds = np.zeros(len(q), bool); ds[f[g < -.06].ravel()] = True; s &= ic & ~ds; dv &= s; tz &= s
            P = d['p']; P[dv] += (-a * pay + r * np.sign(e[dv])[:, None] * dis).astype('f4'); P[tz] += (-a * pay - d['n'][tz] * dis).astype('f4'); n += s.sum()
    return int(n)
# aynı adlı iki tabela olmasın: levhanın ortası -> desenler.SEMA sırası
TABELA = (((71.9, 4.9, 28.2), 19), ((21.1, 3.1, 58.9), 20), ((32.3, 3.5, 65.9), 21), ((31.3, 5.5, 24.2), 12), ((44.2, 3.5, 56.7), 17), ((48.6, 3.5, 66.1), 16))
def tabelalar(D, eski=8):
    """tabela dokusu 2 x eski satırdan 2 x SATIR satıra geçti; UV'yi taşır, yinelenen adları değiştirir"""
    from desenler import SATIR
    n = 0
    for (b, m), d in D.items():
        if m != 'tabela': continue
        g = d['h']; u = d['u'].astype(float)
        for h in np.unique(g):
            i = np.flatnonzero(g == h); o = d['p'][i].mean(0); q = u[i].copy(); v = np.abs(q[:, 1]) * eski; x, y = int(q[:, 0].mean() * 2), int(v.mean()); f = np.c_[q[:, 0] * 2 - x, v - y]; no = y * 2 + x
            for yer, yeni in TABELA:
                if np.abs(o - yer).max() < .8: no = yeni; n += 1
            u[i] = np.c_[(f[:, 0] + no % 2) / 2, (f[:, 1] + no // 2) / SATIR * np.sign(q[:, 1])]
        d['u'][:] = u.astype(d['u'].dtype)
    return n
def altlik(D, y=1.788, z=26.45, kalk=.05):
    """avlu revakının dip duvarı: döşeme altlığının duvar altındaki kenarı yukarı kalkar, taşın altından gök görünmez"""
    n = 0
    for (b, m), d in D.items():
        if m != 'harc' or not b.startswith('han_alt'): continue
        s = (np.abs(d['p'][:, 1] - y) < .003) & (np.abs(d['p'][:, 2] - z) < .003); d['p'][s, 1] += kalk; n += s.sum()
    return int(n)
def dipler(D, bolge, p0, p1, w, y0, hs, K):
    """tonozun üzengi kenarını duvarın içine indirir; geçit zemininin iki uçtaki altlığını komşu döşemenin hemen altına kaldırır"""
    L = float(np.hypot(p1[0] - p0[0], p1[1] - p0[1])); o3 = np.array([p0[0], y0, p0[1]]); a = birim([p1[0] - p0[0], 0, p1[1] - p0[1]]); r = np.cross(a, YUK); n = [0, 0]
    for (b, m), d in D.items():
        if not b.startswith(bolge) or m in ('karanlik', 'fenercam', 'demir', 'golge'): continue
        q = d['p'].astype(float) - o3; t = q @ a; e = q @ r; h = q[:, 1]; ic = (t > -.08) & (t < L + .08)
        if m == 'harc': s = ic & ((np.abs(t) < .06) | (np.abs(t - L) < .06)) & (np.abs(h + .012) < .002) & (np.abs(e) < w / 2 + .12); d['p'][s, 1] += .0115; n[1] += int(s.sum()); continue
        s = ic & (np.abs(h - hs) < .003) & (np.abs(e) > w / 2 - .005) & (np.abs(e) < w / 2 + .02)
        if not s.any(): continue
        f = d['t']; u = np.zeros(len(q), bool); u[f[h[f].mean(1) > hs + .02].ravel()] = True; k = np.zeros(len(q), bool); k[f[h[f].mean(1) < hs - .003].ravel()] = True; s &= u & ~k; d['p'][s] += (r * np.sign(e[s])[:, None] * .02 - YUK * .03).astype('f4'); n[0] += int(s.sum())
    return n
def karanlik(D, ara=.016, pay=.01):
    """kapı ve pencere ardındaki karanlık yüzeyden az önce biten söveleri yüzeyin arkasına kadar uzatır"""
    n = 0; Q = [(d['p'][d['h'] == h], d['n'][d['h'] == h][0]) for (b, m), d in D.items() if m == 'karanlik' for h in np.unique(d['h'])]
    for (b, m), d in D.items():
        if m in ('karanlik', 'golge', 'yaprak', 'cam', 'su'): continue
        P = d['p']; lo, hi = P.min(0) - .1, P.max(0) + .1
        for q, nr in Q:
            if len(q) < 3 or (q.max(0) < lo).any() or (q.min(0) > hi).any(): continue
            s = (P - q[0]) @ nr; i = np.flatnonzero((s > .0005) & (s < ara))
            if not len(i): continue
            u = birim(np.cross(nr, [0., 1, 0] if abs(nr[1]) < .9 else [1., 0, 0])); v = np.cross(nr, u); a, c = P[i] @ u, P[i] @ v; a0, a1, c0, c1 = (q @ u).min(), (q @ u).max(), (q @ v).min(), (q @ v).max(); kenar = (np.minimum(np.abs(a - a0), np.abs(a - a1)) < .005) & (c > c0 - .006) & (c < c1 + .006) | (np.minimum(np.abs(c - c0), np.abs(c - c1)) < .005) & (a > a0 - .006) & (a < a1 + .006); i = i[kenar]; P[i] -= (nr * (s[i] + pay)[:, None]).astype('f4'); n += len(i)
    return n
def rampaDibi(D, z=49.2, uza=.06, egim=1.8 / 8.2):
    """Uzun'daki rampanın alt kenarı düz zeminin altına uzar: iki yüzey yalnız kenardan değince arada nokta nokta gök görünüyordu"""
    n = 0
    for (b, m), d in D.items():
        if m != 'arnavut' or not b.startswith('uzun'): continue
        p = d['p']; s = (np.abs(p[:, 2] - z) < .002) & (np.abs(p[:, 1]) < .002) & (d['n'][:, 1] < .99); p[s] += np.array([0, -egim * uza, uza], 'f4'); n += int(s.sum())
    return n
def camlar(D):
    """pencere camları: UV pencere içindeki yer (0-1, alttan yukarı), köşe rengi en/4, boy/4 ve pencereye özgü iki rastgele sayı (golge/cam.gdshader okur)"""
    n = 0
    for (b, m), d in D.items():
        if m != 'cam': continue
        p = d['p'].astype(float); t = d['t']; e = np.r_[t[:, [0, 1]], t[:, [1, 2]]]; k, no = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(p),) * 2), directed=False)
        for i in range(k):
            s = np.flatnonzero(no == i); q = p[s]; a = q @ birim(d['tg'][s[0], :3].astype(float) * [1, 0, 1]); y = q[:, 1]; w, h = np.ptp(a), np.ptp(y); r = np.random.default_rng(np.abs(np.round((q.min(0) + q.max(0)) * 5)).astype(int)).random(2)
            d['u'][s] = np.c_[(a - a.min()) / w, (y - y.min()) / h]; d['c'][s] = [w / 4, h / 4, *r]; n += 1
    return n
TASLAR = ('tas', 'tas2', 'kesme', 'sivatas', 'moloz', 'mermer', 'bazalt', 'kaba', 'kucuk', 'tugla', 'siva', 'sivabeyaz', 'sivaduz', 'sivamavi', 'sivapembe', 'sivasari', 'harc')
def dik(D, en=.036, duz=.0035):
    """Karşılıklı duran iki açık kenarın arasından taşın içi, içinden de arkası görünür (kemer içi ile arka pah, sütun gövdesi ile başlık).
    Yüzeyi kendi düzleminde karşı kenara kadar uzatır; köşe sayısı ve ışık haritasındaki yerler değişmez"""
    A = [(k, d) for k, d in D.items() if k[1] in TASLAR]; say = np.cumsum([0] + [len(d['p']) for _, d in A]); P = np.concatenate([d['p'] for _, d in A]).astype(float); T = np.concatenate([d['t'] + o for (_, d), o in zip(A, say)]); N = np.concatenate([d['n'] for _, d in A]).astype(float)
    _, w = np.unique(np.round(P / 2e-4).astype(np.int64), axis=0, return_inverse=True); w = w.reshape(-1); F = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); al = np.linalg.norm(F, axis=1); ok = al > 1e-9; T, F = T[ok], F[ok] / al[ok, None]; F *= np.sign((F * N[T].mean(1)).sum(1))[:, None]
    k = np.concatenate([T[:, [0, 1, 2]], T[:, [1, 2, 0]], T[:, [2, 0, 1]]]); f = np.tile(np.arange(len(T)), 3); u = np.sort(w[k[:, :2]], 1); u = u[:, 0].astype(np.int64) * (w.max() + 1) + u[:, 1]; _, ix, c = np.unique(u, return_inverse=True, return_counts=True); s = c[ix.reshape(-1)] == 1; k, f = k[s], f[s]
    a, b, n = P[k[:, 0]], P[k[:, 1]], F[f]; e = b - a; L = np.linalg.norm(e, axis=1); s = L > .02; k, f, a, b, n, e, L = (q[s] for q in (k, f, a, b, n, e, L)); e /= L[:, None]; o = np.cross(e, n); o *= -np.sign(((P[k[:, 2]] - a) * o).sum(1))[:, None]; m = (a + b) / 2
    J = cKDTree(m).query_pairs(en, output_type='ndarray'); J = np.concatenate([J, J[:, ::-1]]); i, j = J.T; J = J[(L[j] > .4 * L[i]) & (L[j] < 2.5 * L[i]) & (np.abs((e[i] * e[j]).sum(1)) > .97)]; i, j = J.T
    ters = (e[i] * e[j]).sum(1) < 0; aj, bj = np.where(ters[:, None], b[j], a[j]), np.where(ters[:, None], a[j], b[j]); da, db = aj - a[i], bj - b[i]; q = (np.maximum(np.abs((da * n[i]).sum(1)), np.abs((db * n[i]).sum(1))) < duz) & (np.minimum((da * o[i]).sum(1), (db * o[i]).sum(1)) > .003) & (np.maximum(np.linalg.norm(da, axis=1), np.linalg.norm(db, axis=1)) < en)
    i, j, da, db = i[q], j[q], da[q], db[q]; u = np.linalg.norm(da, axis=1) + np.linalg.norm(db, axis=1); s = np.argsort(u); i, j, da, db = i[s], j[s], da[s], db[s]; _, s = np.unique(i, return_index=True); i, j, da, db = i[s], j[s], da[s], db[s]
    hedef = {}; kapali = set(); X = P.copy(); by = {}
    for v, x in enumerate(w): by.setdefault(x, []).append(v)
    for i_, j_, p, q in zip(i, j, da, db):
        if (j_, i_) in kapali: continue # karşılıklı iki yüzeyden biri uzar
        kapali.add((i_, j_))
        for v, d in ((k[i_, 0], p), (k[i_, 1], q)):
            for z in by[w[v]]:
                if N[z] @ n[i_] > .97: X[z] = P[v] + d; hedef[z] = 1
    for (_, d), o0, o1 in zip(A, say[:-1], say[1:]): d['p'][:] = X[o0:o1].astype('f4')
    return len(kapali), len(hedef)
def kopukYaprak(D):
    """sarmaşıktan ayrı kalmış, duvarda asılı duran birkaç yaprak tek noktada toplanır (köşe sayısı değişmez, görünmez olur)"""
    L = [(k, d, i, d['p'][t].mean(0)) for k, d in D.items() if k[1] == 'yaprak' and not k[0].startswith('e_ot') for i, t in enumerate(d['t'])]
    if not L: return 0
    P = np.array([q[3] for q in L], float); T = cKDTree(P); e = T.query_pairs(.30, output_type='ndarray'); _, no = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(P),) * 2), directed=False); say = np.bincount(no); n = 0
    for i in np.flatnonzero(say < 40):
        j = np.flatnonzero(no == i); o = P[j].mean(0)
        if all(no[u] == i for q in T.query_ball_point(P[j], .8) for u in q):
            for q in j: _, d, u, _ = L[q]; d['p'][d['t'][u]] = o.astype('f4')
            n += len(j)
    return n
def tepe(D, adet=8, uz=.33):
    """saksı bitkilerinin yaprakları hep dışarı uzandığı için üstten bakınca ortadaki toprak kara bir delik gibi görünüyordu: her saksıda birkaç kart yüzünü dışarı dönüp ortayı örter"""
    r = np.random.default_rng(7); birim = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True); n = 0; KA = []
    for k, d in D.items():
        if k[1] != 'yaprak' or k[0].startswith('e_ot'): continue
        _, i, say = np.unique(d['h'], return_inverse=True, return_counts=True); sira = np.argsort(i.reshape(-1), kind='stable'); bas = np.r_[0, np.cumsum(say)[:-1]]
        KA += [(d, sira[b:b + 9]) for b, q in zip(bas, say) if q == 9]
    if not KA: return 0
    kok = np.array([d['p'][v[:3]].mean(0) for d, v in KA], float); uc = np.array([d['p'][v[6:]].mean(0) for d, v in KA], float); T = cKDTree(kok); yon = [(np.radians(78), r.uniform(0, 7))] + [(np.radians(54), a * 2 * np.pi / 3) for a in range(3)] + [(np.radians(26), .5 + a * np.pi / 2) for a in range(4)]
    for k, d in D.items():
        if k[1] != 'toprak': continue
        for h in np.unique(d['h']):
            P = d['p'][d['h'] == h]
            if len(P) < 20: continue
            o = np.r_[(P[:, 0].min() + P[:, 0].max()) / 2, P[:, 1].max(), (P[:, 2].min() + P[:, 2].max()) / 2]; j = [q for q in T.query_ball_point(o, .24) if np.linalg.norm(uc[q] - o) > np.linalg.norm(kok[q] - o)]; dik_ = birim(uc[j] - kok[j])[:, 1] if j else []; j = np.array(j, int)[np.argsort(-np.asarray(dik_))][:adet]; don = r.uniform(0, 2 * np.pi)
            for q, (e, a) in zip(j, yon):
                g, v = KA[q]; p = g['p'][v].astype(float); X = birim(p[2] - p[0]); Y = birim(p[6:].mean(0) - p[:3].mean(0)); Y = birim(Y - (Y @ X) * X); Z = np.cross(X, Y); a = a + don + r.uniform(-.25, .25); e = e + r.uniform(-.12, .12); z = np.array([np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)]); y = np.array([-np.cos(a) * np.sin(e), np.cos(e), -np.sin(a) * np.sin(e)]); f = r.uniform(-.9, .9); y = y * np.cos(f) + np.cross(z, y) * np.sin(f); x = np.cross(y, z); M = np.array([x, y, z]).T @ np.array([X, Y, Z]); m = p[4]
                g['p'][v] = ((p - m) @ M.T + o + z * uz * r.uniform(.85, 1.15)).astype('f4'); g['n'][v] = birim(z + [0, .5, 0]).astype('f4'); g['tg'][v, :3] = (g['tg'][v, :3] @ M.T).astype('f4'); n += 1
    return n
def kilimler(D, one=.069, ust=7.80, silme=6.96):
    """avlu korkuluğundaki kilimler: taş silmenin önünden sarkar, silme kumaşın içinden geçmez. Üst kenar yerinde kalır, kumaş silmeye kadar açılır, sonra dik iner"""
    n = 0
    for (b, m), d in D.items():
        if not m.startswith('kilim') or not b.startswith('e_han'): continue
        for h in np.unique(d['h']):
            i = np.flatnonzero(d['h'] == h); p = d['p'][i]; e = np.ptp(p, 0)
            if e[1] < 1 or not 6 < p[:, 1].min() < 6.2: continue
            y = 0 if e[0] < e[2] else 2; k = np.clip((ust - p[:, 1]) / (ust - silme), 0, 1); q = d['n'][i].astype(float); r = np.sign(q[:, y].sum()); q[:, 1] += r * (p[:, 1] > silme - .01) * one / (ust - silme)
            d['p'][i, y] += (k * one).astype('f4'); d['n'][i] = birim(q).astype('f4'); n += 1
    return n
def cevir(D, ad):
    """içi dışına dönük kurulmuş parçalar (ters.json: pencere çerçeveleri, havuz panoları, çanak antenler): yüzü, normali ve teğeti döner, kiri yeniden hesaplanır"""
    from aktar import boya
    A = {}
    for a, b, m, h in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ters.json'))):
        if a != ad: continue
        d = D[b, m]; v = np.flatnonzero(d['h'] == h); f = np.flatnonzero(d['h'][d['t'][:, 0]] == h); d['t'][f] = d['t'][f][:, ::-1].copy(); d['n'][v] *= -1; d['tg'][v, 3] *= -1
        k = np.full(len(d['p']), -1); k[v] = np.arange(len(v)); c = np.zeros((len(v), 4)); e = dict(p=d['p'][v], n=d['n'][v], t=k[d['t'][f]], c=c); A[b, m, h] = (d, v, e)
    if A: boya({(q[0] + '#%d' % q[2], q[1]): e for q, (_, _, e) in A.items()}, ek=(D,))
    for d, v, e in A.values(): d['c'][v, 0] = e['c'][:, 0]; d['c'][v, 3] = e['c'][:, 3]
    return len(A)
def koseHarc(D, W, tas_=.03, der=.014):
    """Taşların arkasındaki harç levhası iç köşedeki boşluğu kapatsın diye duvar ucundan 3 cm taşar. Dış köşede taşan yer havada kalır ve binanın kenarında kara bir çizgi olarak görünürdü:
    orada komşu duvarın harcına kadar kısalır. Dik komşusu olmayan uç, arkası havadaysa duvarın ucunda biter. W: ışın atılan dünya"""
    H = {}; T = []; say = [0, 0]
    for k, d in D.items():
        if k[1] == 'harc': [H.setdefault(h, []).append((d, np.flatnonzero(d['h'] == h))) for h in np.unique(d['h'])]
    for q in H.values():
        p = np.concatenate([d['p'][v] for d, v in q]); N = np.concatenate([d['n'][v] for d, v in q]); n = N.mean(0); n /= np.linalg.norm(n) + 1e-9; t = np.array([-n[2], 0, n[0]])
        if abs(n[1]) < .05 and (N @ n).min() > .99 and np.ptp(p @ n) < .004 and np.ptp(p[:, 1]) > .3: T.append(dict(q=q, n=n, t=t, o=(p @ n).mean(), s=((p @ t).min(), (p @ t).max()), y=(p[:, 1].min(), p[:, 1].max())))
    def acik(q, t, s): # levhanın arkasındaki noktadan beş yöne ışın: üçü ya da çoğu dışarı çıkıyorsa orası havadır
        n = q['n']; Y = np.linspace(q['y'][0] + .1, q['y'][1] - .1, 5); o = np.repeat((t * s + n * (q['o'] - .012))[None], 25, 0); o[:, 1] = np.repeat(Y, 5); y = np.array([-n, t, birim(t - n), birim(t - 2 * n), birim(2 * t - n)]); y = np.tile(y, (5, 1)); i, u = W.at(o.astype('f4'), y.astype('f4')); return (((i >= 0) & ((W.n[i] * y).sum(1) < 0) & (u > .05)).reshape(5, 5).sum(1) > 2).sum()
    for q in T:
        for e in (-1, 1):
            t = q['t'] * e; s = q['s'][1] if e > 0 else -q['s'][0]; c = t * (s - tas_) + q['n'] * (q['o'] + der); g = c - q['n'] * .1; son = None
            if any((b['n'] @ t) > .9 and min(b['y'][1], q['y'][1]) - max(b['y'][0], q['y'][0]) > .3 and abs(c @ b['n'] - b['o'] - der) < .012 and b['s'][0] - .001 < g @ b['t'] < b['s'][1] + .001 for b in T if b is not q): son = s - tas_ - der + .0005; say[0] += 1
            elif acik(q, t, s - .012) > 1 and acik(q, t, s - tas_ - .015) < 1: son = s - tas_ - .001; say[1] += 1
            if son is None: continue
            for d, v in q['q']: x = d['p'][v] @ t; m = x > son; d['p'][v[m]] -= ((x[m] - son)[:, None] * t).astype('f4')
    return say
def isle(D, W):
    print('harç ucu', koseHarc(D, W), 'geçit uçları', [uclar(D, *g) for g in GECIT], 'geçit dipleri', [dipler(D, *g) for g in GECIT], 'tabela', tabelalar(D), 'altlık', altlik(D), 'söve', karanlik(D), 'rampa', rampaDibi(D), 'cam', camlar(D), 'kopuk yaprak', kopukYaprak(D), 'saksı tepesi', tepe(D), 'dikiş', dik(D), 'kilim', kilimler(D))
if __name__ == '__main__':
    import denetle; W = denetle.Dunya()
    for ad in ('han', 'sokak', 'esya'):
        h = Ham(ad)
        if h.j.get('duzelt'): print(ad, 'zaten düzeltilmiş'); continue
        D = {}
        for q in h.j['yuzey']: g = q['ad']; D[q['bolge'], q['mal']] = dict(p=h.al(g + '_p', 3), n=h.al(g + '_n', 3), u=h.al(g + '_u', 2), c=h.al(g + '_c', 4), tg=h.al(g + '_t', 4), t=h.al(g + '_f', 3)[:, ::-1])
        E = pickle.load(open(f'/tmp/D_{ad}.pkl', 'rb'))
        for k_, d in D.items(): d['h'] = E[k_]['h']; assert np.allclose(d['p'], E[k_]['p'], atol=1e-4)
        print(ad, end=': '); isle(D, W); print('   ters dönmüş parça', cevir(D, ad)); h.j['duzelt'] = 1; b = json.dumps(h.j, ensure_ascii=False).encode(); b += b' ' * (-len(b) % 4); h.bas = b'BSK1' + np.uint32(len(b)).tobytes() + b; h.yaz()
        for k_, d in D.items(): E[k_]['p'] = d['p'].copy(); E[k_]['n'] = d['n'].copy(); E[k_]['t'] = d['t'].copy(); E[k_]['c'] = d['c'].copy(); E[k_]['u'] = np.c_[d['u'][:, 0], -d['u'][:, 1]]
        pickle.dump(E, open(f'/tmp/D_{ad}.pkl', 'wb'))
