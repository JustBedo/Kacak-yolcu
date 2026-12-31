# Işık haritası: yerleşim, pişirme (pisir.cpp), yumuşatma, oyuna aktarma
#   python isik.py yerlestir       -> parçaları tek sayfaya dizer, ham/h_*.bin dosyalarını yazar
#   python isik.py pisir [ara son] -> ışığı hesaplar, ham/isik.bin
import sys, os, json, pickle, subprocess, time, numpy as np, cv2
BU = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [BU + '/..', BU + '/../..']
import aktar
from oyuna import yaz, OYUN
from malzemeler import MAL, ort
HARITA = os.environ.get('HARITA', 'tashan'); EK = '' if HARITA == 'tashan' else '_' + HARITA; PARCA = dict(tashan=('han', 'sokak', 'esya'), kampus=('kyapi', 'kesya'), halic=('hyapi', 'hic', 'hdis', 'hesya'))[HARITA]; G = f'/tmp/isik{EK}/'; DON = 71.8; GUNES = 3.4; EN = 4096; GOK = 2.0; SOL = .35 # gök ışığı çarpanı (gölgeler kararmasın), sekmede renk solması
class Kap: pass
def yukle(): return {a: pickle.load(open(f'/tmp/D_{a}.pkl', 'rb')) for a in PARCA}
def yerlestir(yog=14.):
    """bütün parçaların ışık haritası yerleri tek sayfada; satır satır dizer"""
    t0 = time.time(); D = yukle(); R = []
    for a in PARCA:
        for key, d in D[a].items():
            if key[1] in ('yaprak', 'golge'): continue
            o = np.argsort(d['h'], kind='stable'); h = d['h'][o]; b = np.flatnonzero(np.r_[True, h[1:] != h[:-1]]); lo = np.minimum.reduceat(d['l'][o], b, axis=0); hi = np.maximum.reduceat(d['l'][o], b, axis=0); y = d['y'][o][b]; q = np.empty(len(h), int); q[o] = np.repeat(np.arange(len(b)), np.diff(np.r_[b, len(h)])); R.append((a, key, q, lo, hi, y))
    W = np.concatenate([(hi - lo) * y[:, None] for *_, lo, hi, y in R]) * yog; cev = W[:, 1] > W[:, 0]; w = np.where(cev[:, None], W[:, ::-1], W); buyuk = np.maximum(1, w[:, 0] / (EN - 8)); w = np.ceil(np.maximum(w / buyuk[:, None], .3)) + 3; s = np.lexsort((-w[:, 0], -w[:, 1])); X = np.zeros((len(w), 2)); x = y = h = 0.
    ac = [] # açık satırlar: (y, boy, dolu); küçük parçalar üst satırların boş kuyruğuna girer
    for i in s:
        a, b = w[i]; k = next((r for r in ac if r[1] >= b and r[2] + a <= EN), None) if b < 40 else None
        if k is None and x + a <= EN and h >= b: k = None
        if k is not None: X[i] = k[2], k[0]; k[2] += a; continue
        if x + a > EN or h == 0:
            if h: ac.append([y, h, x]); y += h
            x = 0.; h = b
        X[i] = x, y; x += a
    BO = int(np.ceil((y + h) / 64) * 64); k = 0
    for a, key, q, lo, hi, yy in R: d = D[a][key]; m = len(lo); c = cev[k:k + m][q]; g = (d['l'] - lo[q]) * (yy * yog / buyuk[k:k + m])[q][:, None]; g = np.where(c[:, None], g[:, ::-1], g); d['px'] = (X[k:k + m][q] + 1.5 + g).astype('f4'); d['u2'] = (d['px'] / [EN, BO]).astype('f4'); k += m
    for a in PARCA:
        C = pickle.load(open(f'/tmp/C_{a}.pkl', 'rb')); S = Kap(); S.kati, S.nesne, S.isik = C['kati'], C['nesne'], C['isik']; aktar.kutula(S, D[a], a)
    pickle.dump((EN, BO, {a: {k: d.get('px') for k, d in D[a].items()} for a in PARCA}), open(f'/tmp/yer{EK}.pkl', 'wb')); print(f'sayfa {EN}x{BO}, {len(w)} parça, doluluk {(w[:, 0] * w[:, 1]).sum() / EN / BO:.2f}, {time.time() - t0:.0f} sn')
FENER = dict(fener=(1.0, .62, .30, 2.6), led=(1.0, .93, .82, 3.4)) # renk ve güç (1 m ötede)
def pisir(ara=48, son=192, sekme=3):
    t0 = time.time(); os.makedirs(G, exist_ok=True); W, H, PX = pickle.load(open(f'/tmp/yer{EK}.pkl', 'rb')); D = yukle(); A = {k: [] for k in ('p', 'n', 'uv2', 'uv', 'renk', 't', 'mi', 'es')}; ML = []; k = f = 0
    for a in PARCA:
        for (b, m), d in D[a].items():
            q = MAL.get(m, {}); tur = 1 if m == 'yaprak' else 2 if m == 'golge' else 3 if m == 'harc' else 0; al = dict(cam=(.03, .035, .04), karanlik=(.01, .01, .01), su=(.04, .07, .07), fenercam=(.5, .4, .3)).get(m); al = ort(m) if al is None else al; al = np.asarray(al, float); al = al + (al @ [.2126, .7152, .0722] - al) * SOL
            if m == 'yaprak': al = (.085, .135, .035)
            i = len(ML); ML.append([*al, q.get('gecir', 0.) if q.get('tur') == 'kumas' else 0., tur, 0, 0, 0]); n, t = len(d['p']), len(d['t']); A['p'].append(d['p']); A['n'].append(d['n']); A['uv2'].append(np.zeros((n, 2), 'f4') if tur in (1, 2) else PX[a][b, m]); A['uv'].append(d['u']); A['renk'].append(d['c'][:, [0, 2]]); A['t'].append(d['t'] + k); A['mi'].append(np.full(t, i)); e = np.full(t, -1)
            if q.get('tur') == 'kumas': # iki yüzlü kumaşta karşı yüzün üçgeni
                c = np.round(d['p'][d['t']].mean(1) * 500).astype(int); nn = np.cross(d['p'][d['t'][:, 1]] - d['p'][d['t'][:, 0]], d['p'][d['t'][:, 2]] - d['p'][d['t'][:, 0]]); o = np.lexsort(c.T); es = (c[o[1:]] == c[o[:-1]]).all(1) & ((nn[o[1:]] * nn[o[:-1]]).sum(1) < 0); x, y = o[:-1][es], o[1:][es]; e[x] = y + f; e[y] = x + f
            A['es'].append(e); k += n; f += t
    I = [q for a in PARCA for q in pickle.load(open(f'/tmp/C_{a}.pkl', 'rb'))['isik']]; F = np.array([[*q['yer'], *(np.array(FENER.get(q.get('tip'), FENER['fener'])[:3]) * FENER.get(q.get('tip'), FENER['fener'])[3] * q['guc']), q['menzil'] * 1.5, 0] for q in I], 'f4').reshape(-1, 8)
    for a, dt in dict(p='f4', n='f4', uv2='f4', uv='f4', renk='f4', t='i4', mi='i4', es='i4').items(): np.concatenate(A[a]).astype(dt).tofile(G + a + '.bin')
    M = np.zeros(len(ML), dtype=[('a', 'f4', 3), ('g', 'f4'), ('t', 'i4'), ('b', 'f4', 3)]); M['a'] = [q[:3] for q in ML]; M['g'] = [q[3] for q in ML]; M['t'] = [q[4] for q in ML]; M.tofile(G + 'malz.bin'); F.tofile(G + 'fener.bin')
    gk = cv2.imread(OYUN + 'doku/gok.hdr', -1)[..., ::-1]; gk = cv2.resize(gk, (1024, 512), interpolation=cv2.INTER_AREA); f = np.radians(DON); kay = int(round(DON / 360 * 1024)); gk = np.roll(gk, -kay, 1) * GOK; gk.astype('f4').tofile(G + 'gok.bin') # dünya yönü -> doku: dönüş yatay kaymadır
    al = cv2.imread(OYUN + 'doku/h_yaprak_renk.png', -1)[..., 3]; al.tofile(G + 'alfa.bin'); y0 = json.load(open(OYUN + 'veri/gok.json'))['yon']; yon = [y0[0] * np.cos(f) + y0[2] * np.sin(f), y0[1], -y0[0] * np.sin(f) + y0[2] * np.cos(f)]; lin = lambda c: ((c + .055) / 1.055) ** 2.4; gr = GUNES * np.array([1., lin(.925), lin(.81)])
    X, Y, Z = sonda_eksen(); PP = np.stack(np.meshgrid(X, Y, Z, indexing='ij'), -1).reshape(-1, 3).astype('f4'); KY = kartlar(D); np.concatenate([PP, KY]).astype('f4').tofile(G + 'sonda.bin')
    A_ = np.zeros(1, dtype=[('i', 'i4', 10), ('gy', 'f4', 3), ('gr', 'f4', 3), ('gg', 'f4'), ('ot', 'f4')]); A_['i'] = [W, H, sekme, ara, son, 1024, 512, al.shape[1], al.shape[0], 12]; A_['gy'] = yon; A_['gr'] = gr; A_['gg'] = 1.; A_['ot'] = .012; A_.tofile(G + 'ayar.bin'); print('güneş yönü', np.round(yon, 3), 'rengi', np.round(gr, 2), 'fener', len(F), 'sonda', len(PP), '%.0f sn' % (time.time() - t0), flush=True)
    subprocess.run(['g++', '-O3', '-march=native', '-ffast-math', '-std=c++17', BU + '/pisir.cpp', '-o', '/tmp/pisir', '-lembree4', '-lpthread'], check=True); subprocess.run(['/tmp/pisir', G], check=True); print('pişirme bitti %.0f sn' % (time.time() - t0), flush=True)
def kartlar(D):
    """yaprak kartlarının ortaları (köşe ışığı için)"""
    K = []
    for a in PARCA:
        for (b, m), d in D[a].items():
            if m == 'yaprak': _, i = np.unique(d['h'], return_inverse=True); i = i.reshape(-1); n = np.bincount(i); K.append(np.stack([np.bincount(i, d['p'][:, e]) / n for e in range(3)], 1))
    return np.concatenate(K).astype('f4')
def sonda_eksen():
    if HARITA == 'halic': return np.arange(3., 75., 1.5), np.array([-1.5, -.5, .35, 1.4, 2.7, 3.9, 5.2, 7., 10., 15.]), np.arange(-1.5, 71.5, 1.5)
    if EK: return np.arange(3., 82., 1.5), np.array([.25, 1.1, 2.3, 3.4, 5., 7., 10., 15.]), np.arange(2., 75., 1.5)
    return np.arange(2., 74.1, 1.5), np.array([.25, 1.1, 2.1, 3.2, 4.6, 6.5, 9., 13.]), np.arange(.8, 68.1, 1.5)
import numba as nb
@nb.njit(parallel=True, fastmath=True, cache=True)
def yumusat(A, P, N, G, r, sp):
    """aynı yüzeydeki komşularla ağırlıklı ortalama (yer ve yön benzerliği); başka parçaya taşmaz"""
    H, W, K = A.shape; B = np.zeros_like(A)
    for j in nb.prange(H):
        for i in range(W):
            if G[j, i] == 0: continue
            t = np.zeros(K, np.float32); s = 0.
            for y in range(max(0, j - r), min(H, j + r + 1)):
                for x in range(max(0, i - r), min(W, i + r + 1)):
                    if G[y, x] != 1: continue
                    d = 0.; c = 0.
                    for k in range(3): d += (P[y, x, k] - P[j, i, k]) ** 2; c += N[y, x, k] * N[j, i, k]
                    if c < .6: continue
                    w = np.exp(-d / (2 * sp * sp)) * c ** 12
                    if w < 1e-4: continue
                    s += w
                    for k in range(K): t[k] += A[y, x, k] * w
            if s > 0:
                for k in range(K): B[j, i, k] = t[k] / s
            else:
                for k in range(K): B[j, i, k] = -1.
    return B
@nb.njit(parallel=True, cache=True)
def genislet(A, D):
    """boş noktalara dolu komşuların ortalaması"""
    H, W, K = A.shape; B = A.copy(); E = D.copy()
    for j in nb.prange(H):
        for i in range(W):
            if D[j, i]: continue
            n = 0; t = np.zeros(K, np.float32)
            for y in range(max(0, j - 1), min(H, j + 2)):
                for x in range(max(0, i - 1), min(W, i + 2)):
                    if D[y, x]:
                        n += 1
                        for k in range(K): t[k] += A[y, x, k]
            if n:
                for k in range(K): B[j, i, k] = t[k] / n
                E[j, i] = 1
    return B, E
@nb.njit(parallel=True, cache=True)
def lekesiz(Y, G, P, r=2, pay=.62):
    """derz içine düşen tek tük koyu noktaları eler: komşu ortancasının çok altında kalan geçersiz sayılır"""
    H, W = Y.shape; Z = G.copy()
    for j in nb.prange(H):
        for i in range(W):
            if G[j, i] != 1: continue
            b = np.empty((2 * r + 1) ** 2, np.float32); n = 0
            for y in range(max(0, j - r), min(H, j + r + 1)):
                for x in range(max(0, i - r), min(W, i + r + 1)):
                    if G[y, x] == 1 and (P[y, x, 0] - P[j, i, 0]) ** 2 + (P[y, x, 1] - P[j, i, 1]) ** 2 + (P[y, x, 2] - P[j, i, 2]) ** 2 < .09: b[n] = Y[y, x]; n += 1
            if n >= 5:
                m = np.median(b[:n])
                if Y[j, i] < m * pay: Z[j, i] = 2
    return Z
PAR = np.array([.2126, .7152, .0722], 'f4')
def ac(l):
    """gölgeyi açma çarpanı: göz gölgeye alışır, oyunda gölgede duran rakip de seçilmeli. Açık gölgedeki zeminde 1,25, duvarda 1,55, en karanlık köşede 2,1"""
    return np.clip((.70 / (np.maximum(l, 0) + .015)) ** .33, 1, 2.1)
@nb.njit(parallel=True, cache=True)
def yonDuzle(Y, c):
    """yön katmanları 4x4'lük öbeklerle sıkıştırılır: karanlık noktanın yönü görünmez ama öbeğin renklerini bozar, aydınlık komşularının yönüne çekilir"""
    H, W, K = Y.shape
    for b in nb.prange(H // 4):
        for a in range(W // 4):
            m = np.zeros(K, np.float32); s = 0.
            for y in range(b * 4, b * 4 + 4):
                for x in range(a * 4, a * 4 + 4):
                    s += c[y, x]
                    for k in range(K): m[k] += c[y, x] * Y[y, x, k]
            for y in range(b * 4, b * 4 + 4):
                for x in range(a * 4, a * 4 + 4):
                    w = c[y, x] / (c[y, x] + .15 * s / 16) if s > 1e-6 else 0.
                    for k in range(K): o = m[k] / s if s > 1e-6 else .5; Y[y, x, k] = o + (Y[y, x, k] - o) * w
def yaprakIsik(sh):
    """kart başına ışığı köşe normaline göre çözer: varlik'a gidecek 'isik' dizisi"""
    D = yukle(); k = 0; C = {}
    for a in PARCA:
        for (b, m), d in D[a].items():
            if m != 'yaprak': continue
            _, i = np.unique(d['h'], return_inverse=True); i = i.reshape(-1); s = sh[k:k + i.max() + 1][i]; k += i.max() + 1; x, y, z = birim(d['n']).T; c = [.886227, 1.023328, .858086, .247708, .429043]; f = np.stack([np.full(len(x), c[0]), c[1] * y, c[1] * z, c[1] * x, c[2] * x * y, c[2] * y * z, c[3] * (3 * z * z - 1), c[2] * x * z, c[4] * (x * x - y * y)], 1); C[a, b] = np.clip(np.einsum('vj,vjc->vc', f, s), 0, 4).astype('f4'); C[a, b] *= ac(C[a, b] @ PAR)[:, None]
    pickle.dump(C, open('/tmp/yaprak_isik.pkl', 'wb')); L = np.concatenate(list(C.values())); print('yaprak ışığı: kart', k, 'ortanca', np.round(np.median(L, 0), 3)); yaprakYaz(C)
def yaprakYaz(C):
    for a in PARCA: np.concatenate([C[q] for q in sorted(C) if q[0] == a] or [np.zeros((0, 3), 'f4')]).tofile(OYUN + f'ham/yi_{a}.bin')
def birim(v): return v / np.maximum(1e-9, np.linalg.norm(v, axis=1, keepdims=True))
def topla(r=2, sp=.11):
    """yumuşatır, yönlü katsayılara çevirir, sondaları ağaca dizer"""
    t0 = time.time(); W, H, _ = pickle.load(open(f'/tmp/yer{EK}.pkl', 'rb')); F = lambda a, dt, s: np.fromfile(G + a + '.out', dt).reshape(s); i = F('idx', 'i4', (-1,)); y, x = i // W, i % W; sh = F('sh', 'f4', (-1, 12)); gc = F('gecerli', 'u1', (-1,)); A = np.zeros((H, W, 12), 'f4'); P = np.zeros((H, W, 3), 'f4'); N = np.zeros((H, W, 3), 'f4'); D = np.zeros((H, W), 'u1'); A[y, x] = sh; P[y, x] = F('lp', 'f4', (-1, 3)); N[y, x] = F('ln', 'f4', (-1, 3)); D[y, x] = np.where(gc, 1, 2); print('geçersiz %.1f%%' % (100 * (gc == 0).mean())); t = time.time(); D0 = D; D = lekesiz(A[..., :3].mean(2), D, P); D = lekesiz(A[..., :3].mean(2), D, P); print('leke %.1f%%' % (100 * ((D == 2) & (D0 == 1)).sum() / len(gc)))
    B = yumusat(A, P, N, D, r, sp); C = yumusat(np.where(D[..., None] == 1, B, 0), P, N, D, 4, .30); bos = (B[..., 0] < 0) | (D == 2); B[bos] = C[bos]; kay = np.argwhere((D > 0) & (B[..., 0] < 0)); iyi_ = np.argwhere((D == 1) & (B[..., 0] >= 0))[::3]; print('uzaktan dolan %d' % len(kay))
    if len(kay): from scipy.spatial import cKDTree; f = lambda q: np.c_[P[q[:, 0], q[:, 1]], N[q[:, 0], q[:, 1]] * .25]; dd_, j = cKDTree(f(iyi_)).query(f(kay), k=4, workers=-1, distance_upper_bound=1.5); ok = np.isfinite(dd_); v = np.where(ok, 1 / (dd_ + .03), 0); j = np.where(ok, j, 0); s_ = B[iyi_[j][..., 0], iyi_[j][..., 1]]; B[kay[:, 0], kay[:, 1]] = (s_ * v[..., None]).sum(1) / np.maximum(v.sum(1), 1e-6)[:, None] * .75
    B[B[..., 0] < 0] = 0; dolu = (D > 0).astype('u1')
    for _ in range(4): B, dolu = genislet(B, dolu)
    NN = N.copy(); dn = (D > 0).astype('u1')
    for _ in range(3): NN, dn = genislet(NN, dn)
    NN /= np.maximum(1e-6, np.linalg.norm(NN, axis=2, keepdims=True)); NN[np.abs(NN).sum(2) < .1] = [0, 1, 0]; print('yumuşatma %.0f sn' % (time.time() - t)); An = B[..., :3]; b = B[..., 3:].reshape(H, W, 3, 3); CP = .70710678; M = b.mean(2); al = (An - M) / (1 - CP); c0 = An - al; c0 = np.clip(c0, .40 * An, 1.6 * An + 1e-6); al = An - c0; PSI = np.array([[1, 0], [-.5, .8660254], [-.5, -.8660254]], 'f4'); be = (2 / 3 / CP) * np.einsum('hwkc,k->hwc', b, PSI[:, 0]); ga = (2 / 3 / CP) * np.einsum('hwkc,k->hwc', b, PSI[:, 1]); s_ = np.copysign(1., NN[..., 2]); a_ = -1 / (s_ + NN[..., 2]); c_ = NN[..., 0] * NN[..., 1] * a_; T = np.stack([1 + s_ * NN[..., 0] ** 2 * a_, s_ * c_, -s_ * NN[..., 0]], -1); Bt = np.stack([c_, s_ + NN[..., 1] ** 2 * a_, -NN[..., 1]], -1); L = [np.maximum(An * 0, c0)]
    te = np.sqrt((be ** 2 + ga ** 2).mean(2, keepdims=True)); lim = .46 * An.mean(2, keepdims=True) + 1e-5; k = lim * np.tanh(te / lim) / np.maximum(te, 1e-6); be = be * k; ga = ga * k
    for e in (1, 2, 0): c1 = al * NN[..., e:e + 1] + be * T[..., e:e + 1] + ga * Bt[..., e:e + 1]; L.append(np.clip(c1 / np.maximum(4 * c0, 1e-5) * .5 + .5, 0, 1)) # sıra: y, z, x
    print('ortanca ışık', np.round(np.median(An[D == 1], 0), 3), 'c0/A', np.round(np.median((c0 / np.maximum(An, 1e-4))[D == 1]), 2)); Y1 = np.concatenate(L[1:], 2).astype('f4'); yonDuzle(Y1, np.ascontiguousarray((c0 @ PAR).astype('f4'))); L[0] = L[0] * ac(An @ PAR)[..., None]; L[1:] = [Y1[..., e:e + 3] for e in (0, 3, 6)]; K = [q.astype('f2') for q in L]; X, Y, Z = sonda_eksen(); nx, ny, nz = len(X), len(Y), len(Z); ns_ = nx * ny * nz; ps_ = F('ps', 'f4', (-1, 27)); pg_ = F('pg', 'f4', (-1,)); yaprakIsik(ps_[ns_:].reshape(-1, 9, 3)); ps = ps_[:ns_].reshape(nx, ny, nz, 27); pg = pg_[:ns_].reshape(nx, ny, nz); iyi = pg < .12; q = np.where(iyi[..., None], ps, 0.); w = iyi.astype('f4')
    for _ in range(12): # duvar içindeki sondalar komşularından dolar
        if w.min() > 0: break
        a = np.zeros_like(q); v = np.zeros_like(w)
        for dx, dy, dz, g in ((1, 0, 0, 1), (-1, 0, 0, 1), (0, 0, 1, 1), (0, 0, -1, 1), (1, 0, 1, .7), (1, 0, -1, .7), (-1, 0, 1, .7), (-1, 0, -1, .7), (0, 1, 0, .5), (0, -1, 0, .3)):
            f = lambda m: np.pad(m, [(1, 1)] * 3 + [(0, 0)] * (m.ndim - 3))[1 + dx:1 + dx + nx, 1 + dy:1 + dy + ny, 1 + dz:1 + dz + nz]; o = f((w > 0).astype('f4')) * g; a += f(q) * o[..., None]; v += o
        y_ = (w == 0) & (v > 0); q[y_] = a[y_] / v[y_][:, None]; w[y_] = 1
    q *= ac(q.reshape(nx, ny, nz, 9, 3)[..., 0, :] * .886227 @ PAR)[..., None]
    print('duvar içi sonda %.0f%%' % (100 * (~iyi).mean())); PP = np.stack(np.meshgrid(X, Y, Z, indexing='ij'), -1).reshape(-1, 3); ix = lambda a, b, c: (a * ny + b) * nz + c; tet, dug = [], []
    def hucre(a, b, c):
        d = np.array([X[a + 1] - X[a], Y[b + 1] - Y[b], Z[c + 1] - Z[c]]); o = np.array([X[a], Y[b], Z[c]]); n0 = len(dug); t = len(tet)
        for sira in ((0, 1, 2), (0, 2, 1), (2, 0, 1), (1, 0, 2), (1, 2, 0), (2, 1, 0)):
            v = [a, b, c]; L_ = [ix(*v)]
            for e in sira: v[e] += 1; L_.append(ix(*v))
            tet.append(L_)
        def dz(i, j, ust, alt): n = np.zeros(3); n[i] = 1 / d[i]; n[j] = -1 / d[j]; m = np.linalg.norm(n); dug.append((*(n / m), (o[i] / d[i] - o[j] / d[j]) / m, ust, alt))
        y = lambda k: -(t + k + 1); dz(0, 1, n0 + 1, n0 + 3); dz(1, 2, y(0), n0 + 2); dz(0, 2, y(1), y(2)); dz(0, 2, y(3), n0 + 4); dz(1, 2, y(4), y(5)); return n0
    def bol(a0, a1, b0, b1, c0_, c1_):
        s = (a1 - a0, b1 - b0, c1_ - c0_)
        if max(s) == 1: return hucre(a0, b0, c0_)
        e = int(np.argmax(s)); i = len(dug); dug.append(None); m = [(a0 + a1) // 2, (b0 + b1) // 2, (c0_ + c1_) // 2][e]; n = [0., 0., 0.]; n[e] = 1.; r = [[a0, a1], [b0, b1], [c0_, c1_]]; u = [q[:] for q in r]; u[e][0] = m; v = [q[:] for q in r]; v[e][1] = m; us = bol(*u[0], *u[1], *u[2]); al_ = bol(*v[0], *v[1], *v[2]); dug[i] = (*n, float([X, Y, Z][e][m]), us, al_); return i
    bol(0, nx - 1, 0, ny - 1, 0, nz - 1); dd = np.zeros((len(dug), 6), 'i4'); dd[:, :4] = np.array([q[:4] for q in dug], 'f4').view('i4'); dd[:, 4:] = [q[4:] for q in dug]; SH = np.ones((nx * ny * nz, 9, 4), 'f4'); SH[..., :3] = q.reshape(-1, 9, 3); yaz('isik' + EK, dict(tur='isik', en=W, boy=H, sinir=[float(X[0]), float(Y[0]), float(Z[0]), float(X[-1] - X[0]), float(Y[-1] - Y[0]), float(Z[-1] - Z[0])]), dict(nokta=PP.astype('f4'), sh=SH.reshape(-1, 4), tet=np.array(tet, 'i4'), dugum=dd))
    np.stack(K).tofile(OYUN + f'ham/isik_doku{EK}.bin'); g = np.clip(np.where(An < .0031308, An * 12.92, 1.055 * np.maximum(An * .8, 1e-6) ** (1 / 2.4) - .055), 0, 1); cv2.imwrite('/tmp/isik.jpg', (g[..., ::-1] * 255).astype('u1')); print('toplam %.0f sn' % (time.time() - t0))
if __name__ == '__main__':
    if sys.argv[1] == 'yerlestir': yerlestir(*[float(q) for q in sys.argv[2:]])
    elif sys.argv[1] == 'pisir': pisir(*[int(q) for q in sys.argv[2:]])
    elif sys.argv[1] == 'topla': topla()
