# Kumaş kırışıklarını sadeleştirir: benzetimden kalan sık, parmak izi gibi dalgalar söner; büyük kıvrımlar, dikişler ve dokuma kalır
# 1) python kirisik.py maske                       cikti/*.blend dosyalarındaki pantolon, ceket ve kapüşonun yerini doku üstünde bulur, kumas/<ad>.png yazar
# 2) python kirisik.py <doku klasörü> <çıktı>      dokuları sadeleştirir (bir kez uygulanır, üst üste değil)
import sys, os, numpy as np, cv2
YER = os.path.dirname(os.path.abspath(__file__)); PARCA = {'saldiran_alt': 1, 'saldiran_ust': 2, 'savunan_alt': 1, 'savunan_ust': 1}  # dokuda en çok yer tutan kaç parça kumaş
bul = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def pay(ad, x, z):
    """kırışığın kalan payı: bilekte, dizde, dirsekte kumaş gerçekten toplanır; baldır, uyluk, göğüs ve sırt sakin"""
    if ad.endswith('alt'): return np.interp(z, (0, .2, .32, .44, .55, .66, .84, .95, 1.02), (.42, .40, .13, .17, .22, .14, .17, .30, .30))
    return np.interp(z, (.85, .95, 1.1, 1.3, 1.45, 1.55), (.36, .24, .20, .20, .26, .36)) + .20 * np.exp(-((np.abs(x) - .37) / .055) ** 2)
def maske(ad, n=2048):
    import bpy
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f'{YER}/../cikti/{ad}.blend') as (a, b): b.objects = [ad]
    m = b.objects[0].data; m.calc_loop_triangles(); al = lambda s, y, k, d: (lambda q: (s.foreach_get(y, q), q.reshape(-1, k))[1])(np.empty(len(s) * k, d))
    P = al(m.vertices, 'co', 3, 'f4'); T = al(m.loop_triangles, 'vertices', 3, 'i4'); U = al(m.uv_layers['UVMap'].data, 'uv', 2, 'f4')[al(m.loop_triangles, 'loops', 3, 'i4')]
    v = np.unique(np.round(P, 4), axis=0, return_inverse=True)[1].ravel()[T]; k = v.max() + 1; c = connected_components(coo_matrix((np.ones(len(v) * 2), (np.r_[v[:, 0], v[:, 1]], np.r_[v[:, 1], v[:, 2]])), (k, k)), directed=False)[1][v[:, 0]]
    e, f = U[:, 1] - U[:, 0], U[:, 2] - U[:, 0]; A = np.bincount(c, np.abs(e[:, 0] * f[:, 1] - e[:, 1] * f[:, 0]) / 2); M = np.zeros((n, n), 'u1'); C = P[T].mean(1); K = pay(ad, C[:, 0], C[:, 2])
    for i in np.flatnonzero(np.isin(c, np.argsort(-A)[:PARCA[ad]])): cv2.fillConvexPoly(M, np.round((U[i] * [1, -1] + [0, 1]) * n * 16).astype(int), int(np.clip(K[i] / .8 * 254 + 1, 1, 255)), cv2.LINE_4, 4)
    os.makedirs(YER + '/kumas', exist_ok=True); cv2.imwrite(f'{YER}/kumas/{ad}.png', M); print(ad, 'kumaş payı %.2f' % (M > 0).mean())
def gurultu(n, s, no): r = np.random.default_rng(no).standard_normal((n // 8, n // 8)).astype('f4'); r = bul(r, s / 8); r = (r - r.mean()) / r.std(); return cv2.resize(r, (n, n), interpolation=cv2.INTER_CUBIC)
def sade(ad, kay, hed, oyna=.10, bas=1.12):
    ac = lambda e: cv2.cvtColor(cv2.imread(f'{kay}/{ad}_{e}.png'), cv2.COLOR_BGR2RGB); R, N, O = ac('renk'), ac('nor'), ac('orm'); n = R.shape[0]; o = n / 2048
    K = cv2.resize(cv2.imread(f'{YER}/kumas/{ad}.png', 0), (n, n), interpolation=cv2.INTER_NEAREST); m = (K > 0).astype('f4'); W = m + 1e-4; M = np.clip(bul(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(18 * o) | 1,) * 2)), 3 * o) * 2 - 1, 0, 1)  # adanın kenar payı da
    suz = lambda a, s: bul(a * W, s) / bul(W, s)  # yalnız kumaşın kendi komşuları
    k = np.clip(suz(K / 254. * .8, 9 * o).astype('f4') + oyna * gurultu(n, 70 * o, len(ad) * 7 + ord(ad[2])), .06, .75)
    def soner(a, kk, bas=1.): ince = suz(a, 2.4 * o); orta = suz(a, 12.5 * o); buyuk = suz(a, 22 * o); return a + ((ince - orta) * (kk - 1) + (orta - buyuk) * (kk - 1) * .5 + (buyuk - suz(a, 60 * o)) * (bas - 1)) * M  # orta sıklık söner
    v = N.astype('f4') / 127.5 - 1; z = np.maximum(v[..., 2], .25); x = soner(v[..., 0] / z, k, bas); y = soner(v[..., 1] / z, k, bas); L = np.sqrt(x * x + y * y + 1); N2 = np.where(M[..., None] > 0, np.dstack([x / L, y / L, 1 / L]), v)
    l = np.log(np.maximum(R.astype('f4') @ np.array([.3, .59, .11], 'f4'), 1.)); R2 = R * np.exp(soner(l, k + .06) - l)[..., None]; O2 = O.astype('f4'); O2[..., 0] = soner(O2[..., 0], k + .06)
    for e, q in (('renk', R2), ('nor', (N2 + 1) * 127.5), ('orm', O2)): cv2.imwrite(f'{hed}/{ad}_{e}.png', cv2.cvtColor(np.clip(q + .5, 0, 255).astype('u1'), cv2.COLOR_RGB2BGR))
if __name__ == '__main__':
    if sys.argv[1] == 'maske': [maske(ad) for ad in PARCA]
    else: os.makedirs(sys.argv[2], exist_ok=True); [sade(ad, *sys.argv[1:3]) for ad in PARCA]
