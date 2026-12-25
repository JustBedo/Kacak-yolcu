# Denetim: taşların birleştiği yerlerde arkası görünen ince aralıklar. Arka yüzler oyunda çizilmediği için ışın onları geçer.
# Boşluktan bakarken arka yüzden geçen ışın bir taşın içine girmiş demektir: orada aralık vardır.   python aralik.py [bakış sayısı] [kenar] [tohum]
import sys, os, numpy as np, cv2
from multiprocessing import Pool
import denetle
n = int(sys.argv[1]) if len(sys.argv) > 1 else 160; E = int(sys.argv[2]) if len(sys.argv) > 2 else 640
YON = [((0, 0, -1), (0, 1, 0)), ((0, 0, 1), (0, 1, 0)), ((1, 0, 0), (0, 1, 0)), ((-1, 0, 0), (0, 1, 0)), ((0, 1, 0), (0, 0, 1)), ((0, -1, 0), (0, 0, 1))]
W = None; cift = None
def kur():
    global W, cift; W = denetle.Dunya()
    from malzemeler import MAL; cift = np.array([m == 'model' or MAL.get(m, {}).get('tur') in ('kumas', 'yaprak') or m in ('cam', 'su') for _, m in W.ad])[W.no]
def gor(o, d):
    """oyundaki gibi: arka yüzleri geçer. uzaklık, yüzey, ilk geçilen arka yüz ve uzaklığı"""
    N = len(d); t = np.full(N, 1e3, 'f4'); no = np.full(N, -1); s = np.zeros(N, 'f4'); k = np.arange(N); ar = np.full(N, -1); au = np.zeros(N, 'f4')
    for _ in range(8):
        i, u = W.at(o[None] + d[k] * s[k, None], d[k]); v = i >= 0; arka = v & ((W.n[i] * d[k]).sum(1) > 1e-3) & ~cift[i]; son = v & ~arka; t[k[son]] = s[k[son]] + u[son]; no[k[son]] = i[son]; q = k[arka]; y = ar[q] < 0; ar[q[y]] = i[arka][y]; au[q[y]] = s[q[y]] + u[arka][y]; s[q] += u[arka] + 2e-4; k = q
        if not len(k): break
    return t, no, ar, au
def uzunluk(x, y): # parçanın görüntüdeki boyu ve eni (nokta)
    if len(x) < 3: return float(len(x)), 1.
    v = np.stack([x - x.mean(), y - y.mean()]); a = np.linalg.svd(v @ v.T)[0][:, 0]; b = float(np.ptp(a @ v)) + 1; return b, len(x) / b
def bak(p):
    K = []; g = (np.arange(E) + .5) / E * 2 - 1; X, Y = np.meshgrid(g, -g)
    for f, u in YON:
        f, u = np.array(f, float), np.array(u, float); r = np.cross(f, u); d = f + X[..., None] * r + Y[..., None] * u; bo = np.linalg.norm(d, axis=-1); d = (d / bo[..., None]).reshape(-1, 3).astype('f4'); t, no, ar, au = gor(p.astype('f4'), d); m = (ar >= 0).reshape(E, E)
        if not m.any(): continue
        z = (np.where(ar >= 0, 1e3, t).reshape(E, E) / bo).astype('f4'); a = cv2.erode(z, np.ones((7, 7), np.uint8)); k, L, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
        for j in range(1, k):
            yy, xx = np.nonzero(L[st[j, 1]:st[j, 1] + st[j, 3], st[j, 0]:st[j, 0] + st[j, 2]] == j); yy += st[j, 1]; xx += st[j, 0]; q = len(yy) // 2; y0, x0 = yy[q], xx[q]; i = y0 * E + x0; ua = au[i]; y1, y2, x1, x2 = max(0, y0 - 6), min(E, y0 + 7), max(0, x0 - 6), min(E, x0 + 7); c = z[y1:y2, x1:x2]; b = no.reshape(E, E)[y1:y2, x1:x2]; g_ = ~m[y1:y2, x1:x2] & (b >= 0); g_ &= c * bo[y0, x0] < ua + .05
            if g_.any(): v = np.argmax(np.where(g_, c, -1)); za = c.flat[v] * bo[y0, x0]; ad = W.no[b.flat[v]]
            else: za = ua; ad = -1
            K.append([*(p + d[i] * za), *p, st[j, 4], za, ad, W.no[ar[i]], W.no[no[i]] if no[i] >= 0 else -1, float(t[i]), *uzunluk(xx, yy)])
    return np.array(K).reshape(-1, 14)
if __name__ == '__main__':
    Z = np.load('/tmp/gezinti.npy'); r = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 3); s = [int(r.integers(len(Z)))]; u = np.linalg.norm(Z - Z[s[0]], axis=1)
    while len(s) < n: j = int(u.argmax()); s.append(j); u = np.minimum(u, np.linalg.norm(Z - Z[j], axis=1))
    with Pool(4, kur) as H: K = np.concatenate(H.map(bak, [Z[j] + [0, 1.62, 0] for j in s], 4))
    np.save('/tmp/aralik.npy', K); _, _, _, B = denetle.yukle(); ad = lambda i: '/'.join(B[int(i)]).split('/', 1)[1] if i >= 0 else '-'; print('bakış', n, 'parça', len(K), 'nokta %d (milyonda %.0f)' % (K[:, 6].sum(), 1e6 * K[:, 6].sum() / (n * 6 * E * E)), 'bakışlar arası en uzak %.1f m' % u.max())
    T = {}
    for q in K: T.setdefault((ad(q[8]), ad(q[9])), []).append(q)
    for a, L in sorted(T.items(), key=lambda q: -sum(e[6] for e in q[1]))[:int(os.environ.get('SATIR', 40))]: L = np.array(L); e = L[np.argmax(L[:, 6])]; print('%6d nokta %5d parça  yakın %-26s geçilen %-26s yer %s bakan %s son %s %.1f m' % (L[:, 6].sum(), len(L), a[0][:26], a[1][:26], np.round(e[:3], 2), np.round(e[3:6], 1), ad(e[10])[:26], e[11]))
