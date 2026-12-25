# Aktarılmış haritada yerinde düzeltme: köşeleri oynatır, sayılarını ve ışık haritasındaki yerlerini değiştirmez.
# Yüzeylerin birleştiği yerlerdeki gök görünen kıl payı aralıkları kapatır, tabelaları dağıtır.  Sıra: aktar.py, duzelt.py, harita_al.gd
import sys, json, pickle, numpy as np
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
def isle(D):
    print('geçit uçları', [uclar(D, *g) for g in GECIT], 'geçit dipleri', [dipler(D, *g) for g in GECIT], 'tabela', tabelalar(D), 'altlık', altlik(D), 'söve', karanlik(D), 'rampa', rampaDibi(D), 'cam', camlar(D), 'kopuk yaprak', kopukYaprak(D))
if __name__ == '__main__':
    for ad in ('han', 'sokak', 'esya'):
        h = Ham(ad)
        if h.j.get('duzelt'): print(ad, 'zaten düzeltilmiş'); continue
        D = {}
        for q in h.j['yuzey']: g = q['ad']; D[q['bolge'], q['mal']] = dict(p=h.al(g + '_p', 3), n=h.al(g + '_n', 3), u=h.al(g + '_u', 2), c=h.al(g + '_c', 4), tg=h.al(g + '_t', 4), t=h.al(g + '_f', 3)[:, ::-1])
        E = pickle.load(open(f'/tmp/D_{ad}.pkl', 'rb'))
        for k_, d in D.items(): d['h'] = E[k_]['h']; assert np.allclose(d['p'], E[k_]['p'], atol=1e-4)
        print(ad, end=': '); isle(D); h.j['duzelt'] = 1; b = json.dumps(h.j, ensure_ascii=False).encode(); b += b' ' * (-len(b) % 4); h.bas = b'BSK1' + np.uint32(len(b)).tobytes() + b; h.yaz()
        for k_, d in D.items(): E[k_]['p'] = d['p'].copy(); E[k_]['u'] = np.c_[d['u'][:, 0], -d['u'][:, 1]]
        pickle.dump(E, open(f'/tmp/D_{ad}.pkl', 'wb'))
