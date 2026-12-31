# Harita örgüsü: düzlem, pahlı kutu, prizma, süpürme, torna, boru, tonoz.
# Eksenler oyunla aynı: x doğu, y yukarı, z güney. Üçgenler sağ el kuralıyla (dışarıdan bakınca saat yönünün tersi)
import numpy as np, shapely, mapbox_earcut as ear
from shapely.geometry import Polygon
from collections import defaultdict
YUK = np.array([0., 1, 0])
def birim(v): v = np.asarray(v, float); return v / np.maximum(1e-12, np.linalg.norm(v, axis=-1, keepdims=True))
class Cerceve:
    """yerel eksen: s sağa, h yukarı, d dışarı (duvarın baktığı yön)"""
    def __init__(k, o, a, b=YUK, n=None): k.o = np.asarray(o, float); k.a = birim(a); k.b = birim(b); k.n = np.cross(k.a, k.b) if n is None else birim(n)
    def nok(k, q): q = np.asarray(q, float); return k.o + q[..., :1] * k.a + q[..., 1:2] * k.b + q[..., 2:3] * k.n
    def yon(k, q): q = np.asarray(q, float); return q[..., :1] * k.a + q[..., 1:2] * k.b + q[..., 2:3] * k.n
    def kay(k, s=0, h=0, d=0): return Cerceve(k.nok([s, h, d]), k.a, k.b, k.n)
    def ters(k, boy=0, d=0): """arkasından bakan çerçeve"""; return Cerceve(k.nok([boy, 0, d]), -k.a, k.b, -k.n)
def cephe(p0, p1, y=0): """(x,z) -> (x,z) duvar çizgisi; dışı p0'dan p1'e giderken sağ el (yukarı bakışta saat yönünün tersi) tarafı"""; a = np.array([p1[0] - p0[0], 0, p1[1] - p0[1]], float); return Cerceve([p0[0], y, p0[1]], a), float(np.hypot(a[0], a[2]))
def yatay(o=(0, 0, 0)): """zemin çerçevesi: s doğu, h kuzey, d yukarı"""; return Cerceve(o, [1, 0, 0], [0, 0, -1])
class Sahne:
    def __init__(k, tohum=7): k.r = np.random.default_rng(tohum); k.yig = defaultdict(list); k.kati = []; k.nesne = []; k.isik = []; k.bolge = 'genel'; k.say = 0; k.ton = .5; k.yog = 1.; k.tek = None; k.oyuk = []; k.raf = []; k.cepheler = []; k.delik = []; k.kasa = []
    def ekle(k, mal, P, N, U, T, L, kir=0., iki=0., ton=None, hid=None, yog=None):
        """P,N köşe; U metre cinsinden doku yeri; L ışık haritası yeri (metre); hid: köşe başına parça sırası (yoksa hepsi tek parça)"""
        n = len(P)
        if not n or not len(T): return
        C = np.empty((n, 4), 'f4'); C[:, 0] = kir; C[:, 1] = iki; C[:, 2] = k.ton if ton is None else ton; C[:, 3] = 1; h = np.full(n, k.tek) if k.tek is not None else np.full(n, k.say) if hid is None else np.asarray(hid) + k.say; k.say = max(k.say, int(h.max()) + 1)
        k.yig[k.bolge, mal].append((np.asarray(P, 'f4'), np.asarray(N, 'f4'), np.asarray(U, 'f4'), np.asarray(T, 'i4'), np.asarray(L, 'f4'), C, h.astype('i4'), np.full(n, k.yog if yog is None else yog, 'f4')))
    def tekBasla(k): k.tek = k.say; k.say += 1
    def tekBit(k): k.tek = None
    def engel(k, c, lo, hi, m='tas'): """çerçeve eksenlerine paralel kutu engel"""; lo, hi = np.minimum(lo, hi), np.maximum(lo, hi); q = np.array([[a, b, d] for a in (lo[0], hi[0]) for b in (lo[1], hi[1]) for d in (lo[2], hi[2])]); k.kati.append((m, c.nok(q)))
    def donel(k, o, pr, m='tas', n=10): """dışbükey kesitli dönel engel. pr: (yarıçap, yükseklik)"""; f = np.arange(n) * 2 * np.pi / n; k.kati.append((m, np.concatenate([np.c_[np.cos(f) * r, np.full(n, h), np.sin(f) * r] for r, h in pr]) + np.asarray(o, float)))
    def govde(k, cokgen, y0, y1, m='tas'):
        """(x,z) çokgeninden dik gövde: dışbükey parçalara bölünür"""
        p = Polygon(cokgen) if not isinstance(cokgen, Polygon) else cokgen
        for q in disbukey(p): k.kati.append((m, np.concatenate([np.c_[q[:, 0], np.full(len(q), y), q[:, 1]] for y in (y0, y1)])))
def ucgenle(p):
    """çokgen (delikli olabilir) -> (V, T) saat yönünün tersi"""
    if p.is_empty: return np.zeros((0, 2)), np.zeros((0, 3), int)
    p = shapely.geometry.polygon.orient(p); H = [np.asarray(p.exterior.coords)[:-1]] + [np.asarray(i.coords)[:-1] for i in p.interiors]; V = np.concatenate(H); T = np.asarray(ear.triangulate_float64(V, np.cumsum([len(h) for h in H]).astype(np.uint32))).reshape(-1, 3).astype(int)
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s < 0] = T[s < 0][:, ::-1]; return V, T[np.abs(s) > 1e-10]
def disbukey(p):
    """çokgeni az sayıda dışbükey parçaya böler (üçgenleri birleştirerek)"""
    V, T = ucgenle(p); P = [list(t) for t in T]
    def disb(q): a = V[q]; b = np.roll(a, -1, 0) - a; c = np.roll(b, -1, 0); return np.all(b[:, 0] * c[:, 1] - b[:, 1] * c[:, 0] > -1e-9)
    deg = True
    while deg:
        deg = False; K = {}
        for i, q in enumerate(P):
            for a, b in zip(q, q[1:] + q[:1]): K[a, b] = i
        for (a, b), i in K.items():
            j = K.get((b, a))
            if j is None or j == i: continue
            q, w = P[i], P[j]; x = q.index(b); y = w.index(a); n = q[x:] + q[:x] + (w[y:] + w[:y])[1:-1]
            if len(set(n)) == len(n) and disb(n): P[i] = n; P.pop(j); deg = True; break
    return [V[q] for q in P]
def kes(p, g, o=(0, 0)):
    """çokgeni g aralıklı kafes gözlerine bölerek üçgenler (köşe boyası için ara noktalar)"""
    x0, y0, x1, y1 = p.bounds
    if not g or (x1 - x0 <= g * 1.3 and y1 - y0 <= g * 1.3): return ucgenle(p)
    a = np.arange(np.floor((x0 - o[0]) / g + 1e-6), np.ceil((x1 - o[0]) / g - 1e-6) + 1) * g + o[0]; b = np.arange(np.floor((y0 - o[1]) / g + 1e-6), np.ceil((y1 - o[1]) / g - 1e-6) + 1) * g + o[1]; A, B = np.meshgrid(a[:-1], b[:-1], indexing='ij'); A = A.ravel(); B = B.ravel(); K = shapely.box(A, B, A + g, B + g); shapely.prepare(p); ic = shapely.covers(p, K); ke = ~ic & shapely.intersects(p, K)
    V = [np.stack([np.c_[A[ic], B[ic]], np.c_[A[ic] + g, B[ic]], np.c_[A[ic] + g, B[ic] + g], np.c_[A[ic], B[ic] + g]], 1).reshape(-1, 2)]; m = int(ic.sum()); T = [(np.array([[0, 1, 2], [0, 2, 3]])[None] + np.arange(m)[:, None, None] * 4).reshape(-1, 3)]; n = m * 4
    for q in shapely.intersection(p, K[ke]):
        for w in getattr(q, 'geoms', [q]):
            if w.geom_type != 'Polygon' or w.area < 1e-8: continue
            v, t = ucgenle(w); V.append(v); T.append(t + n); n += len(v)
    V = np.concatenate(V); T = np.concatenate(T); _, i, j = np.unique(np.round(V, 5), axis=0, return_index=True, return_inverse=True); T = j.reshape(-1)[T]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]; return V[i], T
def duzlem(S, mal, c, p, d=0., kafes=.8, uv=(0, 0), uvd=0., o=(0, 0), **q):
    """çerçevede d derinliğinde duran düz yüz; p: (s,h) çokgeni"""
    for w in getattr(p, 'geoms', [p]):
        if w.geom_type != 'Polygon' or w.area < 1e-7: continue
        V, T = kes(w, kafes, o); n = len(V); U = V + uv
        if uvd: ca, sa = np.cos(uvd), np.sin(uvd); U = np.c_[U[:, 0] * ca - U[:, 1] * sa, U[:, 0] * sa + U[:, 1] * ca]
        S.ekle(mal, c.nok(np.c_[V, np.full(n, d)]), np.tile(c.n, (n, 1)), U, T, V, **q)
def dortgen(S, mal, P, U=None, kafes=0, **q):
    """düz dörtgen: P (4,3) dıştan bakınca saat yönünün tersi"""
    P = np.asarray(P, float); a = birim(P[1] - P[0]); n = birim(np.cross(P[1] - P[0], P[2] - P[0])); b = np.cross(n, a); L = np.c_[(P - P[0]) @ a, (P - P[0]) @ b]; c = Cerceve(P[0], a, b, n); duzlem(S, mal, c, Polygon(L), 0, kafes, uv=(0, 0) if U is None else U, **q)
# ---- pahlı kutular (toplu) ----
_Y = dict(on=((0, 1), (1, 1), (2, 1)), arka=((0, -1), (1, 1), (2, -1)), sag=((2, -1), (1, 1), (0, 1)), sol=((2, 1), (1, 1), (0, -1)), ust=((0, 1), (2, -1), (1, 1)), alt=((0, 1), (2, 1), (1, -1))) # yüz: (u ekseni, yönü), (v ekseni, yönü), (dış eksen, yönü)
_KOM = [('on', 'ust'), ('on', 'alt'), ('on', 'sag'), ('on', 'sol'), ('ust', 'sag'), ('ust', 'sol'), ('alt', 'sag'), ('alt', 'sol'), ('sag', 'arka'), ('sol', 'arka'), ('ust', 'arka'), ('alt', 'arka')]
def _cross(ad, q, lo, hi):
    """açılım: ön yüz ortada, yanlar sağda solda, üst yukarıda, alt aşağıda, arka en sağda"""
    s, h, d = q[..., 0], q[..., 1], q[..., 2]; D = hi[..., 2] - d
    if ad == 'on': return np.stack([s, h], -1)
    if ad == 'sag': return np.stack([hi[..., 0] + D, h], -1)
    if ad == 'sol': return np.stack([lo[..., 0] - D, h], -1)
    if ad == 'ust': return np.stack([s, hi[..., 1] + D], -1)
    if ad == 'alt': return np.stack([s, lo[..., 1] - D], -1)
    return np.stack([hi[..., 0] + (hi[..., 2] - lo[..., 2]) + hi[..., 0] - s, h], -1)
def kutular(S, mal, c, lo, hi, pah=.008, yok=('arka',), uv=None, ton=None, don=False, egim=None, gizli=(), **q):
    """n adet pahlı kutu; lo, hi (n,3) çerçeve yerinde. yok: çizilmeyecek yüzler; gizli: yüzü çizilmez ama pahı kalır (derz). uv: (n,2) doku kayması. don: dokuyu 90 derece çevir"""
    lo = np.atleast_2d(np.asarray(lo, float)); hi = np.atleast_2d(np.asarray(hi, float)); lo, hi = np.minimum(lo, hi), np.maximum(lo, hi); n = len(lo); b = np.minimum(np.broadcast_to(np.asarray(pah, float), (n,)), (hi - lo).min(1) * .49)[:, None]; L = lo + b; H = hi - b; P, N, X, T, m = [], [], [], [], 0; kose = {}; G = {}
    for ad, ((i, si), (j, sj), (k, sk)) in _Y.items():
        if ad in yok: continue
        for x, (a, w) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
            p = np.empty((n, 3)); p[:, i] = np.where((a == 1) == (si > 0), H[:, i], L[:, i]); p[:, j] = np.where((w == 1) == (sj > 0), H[:, j], L[:, j]); p[:, k] = hi[:, k] if sk > 0 else lo[:, k]; e = np.zeros(3); e[k] = sk; P.append(p); N.append(np.tile(e, (n, 1))); X.append(_cross(ad, p, lo, hi)); kose[ad, i, (a == 1) == (si > 0), j, (w == 1) == (sj > 0)] = m; kose[ad, j, (w == 1) == (sj > 0), i, (a == 1) == (si > 0)] = m; m += 1
        if ad in gizli: G[ad] = (m - 4, m)
        else: T += [[m - 4, m - 3, m - 2], [m - 4, m - 2, m - 1]]
    kk = {}
    for f, g in _KOM: # pah şeritleri
        if f in yok or g in yok: continue
        kf, sf = _Y[f][2]; kg, sg = _Y[g][2]; e = 3 - kf - kg; pf = [kose[f, kg, sg > 0, e, w] for w in (False, True)]; pg = [kose[g, kf, sf > 0, e, w] for w in (False, True)]
        bitisik = f == 'on' or (f, g) == ('sag', 'arka')
        if not bitisik:
            y = []
            for w in (0, 1): X.append(X[pf[w]] + (X[pf[w]] - X[kose[f, kg, not sg > 0, e, bool(w)]]) / np.maximum(1e-9, np.linalg.norm(X[pf[w]] - X[kose[f, kg, not sg > 0, e, bool(w)]], axis=1, keepdims=True)) * b * 1.414); P.append(P[pg[w]]); N.append(N[pg[w]]); y.append(m); m += 1
            pg = y
        kk[f, g] = (pf, pg, e); a = np.array([pf[0], pf[1], pg[1], pg[0]]); nn = np.cross(P[a[1]][0] - P[a[0]][0], P[a[2]][0] - P[a[0]][0]); y = np.zeros(3); y[kf] = sf; y[kg] = sg; t = [[a[0], a[1], a[2]], [a[0], a[2], a[3]]]; T += t if nn @ y > 0 else [x[::-1] for x in t]
    for f in ('on', 'arka'): # köşe üçgenleri
        for g in ('ust', 'alt'):
            for w in ('sag', 'sol'):
                if f in yok or g in yok or w in yok: continue
                sh = _Y[g][2][1] > 0; ss = _Y[w][2][1] > 0; sd = _Y[f][2][1] > 0; A = kose[f, 0, ss, 1, sh]; B = kose[g, 0, ss, 2, sd]; C = kose[w, 1, sh, 2, sd]
                if f == 'arka': B2 = kk[g, 'arka'][1][1 if ss else 0]; C2 = kk[g, w][1][1 if sd else 0]; A, C = B2, C2
                y = np.array([1 if ss else -1, 1 if sh else -1, 1 if sd else -1], float); nn = np.cross(P[B][0] - P[A][0], P[C][0] - P[A][0]); T.append([A, B, C] if nn @ y > 0 else [A, C, B])
    P = np.stack(P, 1); N = np.stack(N, 1); X = np.stack(X, 1); T = np.array(T); v = P.shape[1]; U = X.copy(); kul = np.unique(T)
    for ad, (a, w) in G.items():
        if ad == 'ust': X[:, a:w, 1] = np.minimum(X[:, a:w, 1], hi[:, 1:2] + b)
        elif ad == 'alt': X[:, a:w, 1] = np.maximum(X[:, a:w, 1], lo[:, 1:2] - b)
        elif ad == 'sag': X[:, a:w, 0] = np.minimum(X[:, a:w, 0], hi[:, :1] + b)
        elif ad == 'sol': X[:, a:w, 0] = np.maximum(X[:, a:w, 0], lo[:, :1] - b)
    if len(kul) < v: yeni = np.full(v, -1); yeni[kul] = np.arange(len(kul)); T = yeni[T]; P, N, X, U = P[:, kul], N[:, kul], X[:, kul], U[:, kul]; v = len(kul)
    if don: U = U[..., ::-1]
    if uv is None: uv = S.r.random((n, 2)) * 3
    U = U + np.asarray(uv, float).reshape(-1, 1, 2)
    if egim is not None: P = P + egim(P)
    t = np.broadcast_to(np.asarray(S.ton if ton is None else ton, float), (n,)); S.ekle(mal, c.nok(P.reshape(-1, 3)), c.yon(N.reshape(-1, 3)), U.reshape(-1, 2), (T[None] + np.arange(n)[:, None, None] * v).reshape(-1, 3), X.reshape(-1, 2), ton=np.repeat(t, v), hid=np.repeat(np.arange(n), v), **q)
def kutu(S, mal, c, s0, s1, h0, h1, d0, d1, pah=.008, yok=(), uv=None, **q): kutular(S, mal, c, [[s0, h0, d0]], [[s1, h1, d1]], pah, yok, None if uv is None else [uv], **q)
# ---- prizma ----
def prizma(S, mal, c, p, d1, d0, pah=.006, der=None, arka=False, uv=None, yumusak=35, on=True, don=0., ton=None, **q):
    """çokgeni (s,h) d1 yüzünden d0'a uzatır, ön kenarları pahlar. der: kenar başına yan duvar derinliği (None: d0'a kadar, 0: yalnız pah, -1: hiç)"""
    p = np.asarray(p, float); n = len(p); der = [None] * n if der is None else list(der)
    if (p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]).sum() < 0: p = p[::-1]; der = der[::-1]; der = der[1:] + der[:1]
    e = np.roll(p, -1, 0) - p; w = np.linalg.norm(e, axis=1); m = np.c_[e[:, 1], -e[:, 0]] / np.maximum(w, 1e-9)[:, None]; mo = np.roll(m, 1, 0); j = (m + mo) / np.maximum(.3, 1 + (m * mo).sum(1))[:, None]; ic = p - j * pah; uv = S.r.random(2) * 3 if uv is None else np.asarray(uv, float); sg = 1 if d1 >= d0 else -1; ca, sa = np.cos(don), np.sin(don); R = np.array([[ca, sa], [-sa, ca]])
    P, N, X, T, k = [], [], [], [], 0
    def koy(q3, nr, x, t): nonlocal k; P.append(q3); N.append(nr); X.append(x); T.append(np.asarray(t) + k); k += len(q3)
    if on: V, t = ucgenle(Polygon(ic)); koy(np.c_[V, np.full(len(V), d1)], np.tile([0, 0, 1.], (len(V), 1)), V, t)
    nx = np.roll(m, -1, 0); cs = np.cos(np.radians(yumusak)); a0 = np.where(((m * mo).sum(1) > cs)[:, None], birim(m + mo), m); a1 = np.where(((m * nx).sum(1) > cs)[:, None], birim(m + nx), m)
    for i in range(n):
        if der[i] is not None and der[i] < 0: continue
        i2 = (i + 1) % n; b0, b1 = np.r_[a0[i], 0], np.r_[a1[i], 0]; z = d1 - pah * sg
        if pah: koy(np.array([np.r_[ic[i], d1], np.r_[p[i], z], np.r_[p[i2], z], np.r_[ic[i2], d1]]), np.array([[0, 0, 1.], b0, b1, [0, 0, 1.]]), np.array([ic[i], p[i], p[i2], ic[i2]]), [[0, 1, 2], [0, 2, 3]])
        D = abs(z - d0) if der[i] is None else max(0, der[i] - pah)
        if D > 1e-6: zz = z - sg * D; koy(np.array([np.r_[p[i], z], np.r_[p[i], zz], np.r_[p[i2], zz], np.r_[p[i2], z]]), np.array([b0, b0, b1, b1]), np.array([p[i], p[i] + m[i] * D, p[i2] + m[i] * D, p[i2]]), [[0, 1, 2], [0, 2, 3]])
    if arka: V, t = ucgenle(Polygon(p)); koy(np.c_[V, np.full(len(V), d0)], np.tile([0, 0, -1.], (len(V), 1)), np.c_[V[:, 0] + np.ptp(p[:, 0]) + 2 * abs(d1 - d0) + .1, V[:, 1]], t[:, ::-1])
    if not P: return
    P = np.concatenate(P); X = np.concatenate(X); S.ekle(mal, c.nok(P), c.yon(np.concatenate(N)), X @ R.T + uv, np.concatenate(T), X, ton=ton, **q)
# ---- süpürme ----
def supur(S, mal, pr, yol, dis, yuk=YUK, kapali=False, sert=35, uv=None, ara=0, uc=True, prkapali=False, **q):
    """pr (m,2): (dışa, yukarı) kesiti yol (k,3) boyunca taşır; dis: parça başına dış yön (k-1,3) ya da tek yön. Köşeler gönyeli"""
    yol = np.asarray(yol, float); pr = np.asarray(pr, float); yuk = birim(yuk); K = len(yol); sg = K if kapali else K - 1; dis = np.broadcast_to(np.asarray(dis, float), (sg, 3)); dis = birim(dis - (dis @ yuk)[:, None] * yuk)
    if ara:
        y2, d2 = [], []
        for i in range(sg):
            a, b = yol[i], yol[(i + 1) % K]; m = max(1, int(np.ceil(np.linalg.norm(b - a) / ara))); y2 += [a + (b - a) * t / m for t in range(m)]; d2 += [dis[i]] * m
        if not kapali: y2.append(yol[-1])
        yol = np.array(y2); dis = np.array(d2); K = len(yol); sg = K if kapali else K - 1
    if kapali: o, nx = np.roll(dis, 1, 0), dis
    else: o, nx = np.r_[dis[:1], dis], np.r_[dis, dis[-1:]]
    M = (o + nx) / np.maximum(.25, 1 + (o * nx).sum(1))[:, None]; e = np.linalg.norm(np.roll(yol, -1, 0) - yol, axis=1); u = np.r_[0, np.cumsum(e)][:K + 1]; pp = np.r_[pr, pr[:1]] if prkapali else pr; w = np.diff(pp, axis=0); b = np.linalg.norm(w, axis=1); ok = b > 1e-7; v = np.r_[0, np.cumsum(b)]; pn = np.c_[w[:, 1], -w[:, 0]] / np.maximum(b, 1e-9)[:, None]
    yon = birim(yol[1] - yol[0]) if K > 1 else np.array([1., 0, 0]); sol = np.dot(np.cross(yon, yuk), dis[0]) > 0 # yolun sağı dışarı mı
    if not sol: pn = pn # kesit yönü
    cs = np.cos(np.radians(sert)); m = len(b); n0 = pn.copy(); n1 = pn.copy()
    for j in range(m):
        if j > 0 or prkapali:
            if pn[j] @ pn[j - 1] > cs: n0[j] = birim(pn[j] + pn[j - 1])
        if j < m - 1 or prkapali:
            if pn[j] @ pn[(j + 1) % m] > cs: n1[j] = birim(pn[j] + pn[(j + 1) % m])
    uv = S.r.random(2) * 3 if uv is None else np.asarray(uv, float); P, N, X, T, k = [], [], [], [], 0; dom = lambda i, g: yol[i] + M[i] * g[0] + yuk * g[1]
    for j in range(m):
        if not ok[j]: continue
        for i in range(sg):
            i2 = (i + 1) % K; d = dis[i]; A = np.array([dom(i, pp[j]), dom(i2, pp[j]), dom(i2, pp[j + 1]), dom(i, pp[j + 1])]); nn = np.array([d * n0[j][0] + yuk * n0[j][1], d * n0[j][0] + yuk * n0[j][1], d * n1[j][0] + yuk * n1[j][1], d * n1[j][0] + yuk * n1[j][1]])
            if kapali or 0 < i: pass
            t = np.array([[0, 1, 2], [0, 2, 3]]); yy = np.cross(A[1] - A[0], A[2] - A[0]); yy = yy if yy @ yy > 1e-14 else np.cross(A[2] - A[0], A[3] - A[0])
            if yy @ nn[0] + yy @ nn[2] < 0: t = t[:, ::-1]
            P.append(A); N.append(nn); X.append(np.array([[u[i], v[j]], [u[i + 1], v[j]], [u[i + 1], v[j + 1]], [u[i], v[j + 1]]])); T.append(t + k); k += 4
    P = np.concatenate(P); N = np.concatenate(N); X = np.concatenate(X); T = np.concatenate(T)
    # yol boyunca yumuşak dönen yerlerde (kemer) normalleri birleştir
    S.ekle(mal, P, N, X + uv, T, X, **q)
    if uc and not kapali: # uçları kapat
        V, t = ucgenle(Polygon(np.r_[pr, [[0, pr[-1, 1]], [0, pr[0, 1]]]]).buffer(0)) if not prkapali else ucgenle(Polygon(pr))
        for i, y in ((0, -1), (K - 1, 1)):
            A = np.array([dom(i, g) for g in V]); n = birim(yol[1] - yol[0]) * -1 if i == 0 else birim(yol[-1] - yol[-2]); yy = np.cross(A[t[0][1]] - A[t[0][0]], A[t[0][2]] - A[t[0][0]]); S.ekle(mal, A, np.tile(n, (len(A), 1)), V + uv, t if yy @ n > 0 else t[:, ::-1], V, **q)
# ---- torna ----
def torna(S, mal, pr, o, n=16, duz=False, sert=35, ac=(0, 2 * np.pi), uv=None, eksen=YUK, ref=None, uvk=1., **q):
    """pr (m,2): (yarıçap, yükseklik) aşağıdan yukarı. duz: köşeli (çokgen) gövde"""
    pr = np.asarray(pr, float); o = np.asarray(o, float); eksen = birim(eksen); x = birim(np.cross(eksen, [0, 0, 1.] if abs(eksen[2]) < .9 else [1., 0, 0])) if ref is None else birim(ref); z = np.cross(x, eksen); F = np.linspace(*ac, n + 1); w = np.diff(pr, axis=0); b = np.linalg.norm(w, axis=1); ok = b > 1e-7; v = np.r_[0, np.cumsum(b)]; pn = np.c_[w[:, 1], -w[:, 0]] / np.maximum(b, 1e-9)[:, None]; m = len(b); n0, n1 = pn.copy(), pn.copy(); cs = np.cos(np.radians(sert)); uv = S.r.random(2) * 3 if uv is None else np.asarray(uv, float); R = pr[:, 0].max(); gen = (ac[1] - ac[0]) * R / n
    for j in range(m):
        if j > 0 and ok[j - 1] and pn[j] @ pn[j - 1] > cs: n0[j] = birim(pn[j] + pn[j - 1])
        if j < m - 1 and ok[j + 1] and pn[j] @ pn[j + 1] > cs: n1[j] = birim(pn[j] + pn[j + 1])
    yon = lambda f: np.cos(f)[:, None] * x + np.sin(f)[:, None] * z; P, N, X, T, k = [], [], [], [], 0
    for j in range(m):
        if not ok[j]: continue
        if duz:
            f0, f1 = F[:-1], F[1:]; fm = (f0 + f1) / 2; A = np.stack([o + yon(f0) * pr[j, 0] + eksen * pr[j, 1], o + yon(f1) * pr[j, 0] + eksen * pr[j, 1], o + yon(f1) * pr[j + 1, 0] + eksen * pr[j + 1, 1], o + yon(f0) * pr[j + 1, 0] + eksen * pr[j + 1, 1]], 1); d = yon(fm); c = np.cos((f1 - f0) / 2)[0]; y = lambda q3: birim(d * q3[0] + eksen * q3[1] * c); nn = np.stack([y(n0[j]), y(n0[j]), y(n1[j]), y(n1[j])], 1); i = np.arange(n); xx = np.stack([np.c_[i * gen, np.full(n, v[j])], np.c_[(i + 1) * gen, np.full(n, v[j])], np.c_[(i + 1) * gen, np.full(n, v[j + 1])], np.c_[i * gen, np.full(n, v[j + 1])]], 1); P.append(A.reshape(-1, 3)); N.append(nn.reshape(-1, 3)); X.append(xx.reshape(-1, 2)); T.append((np.array([[0, 2, 1], [0, 3, 2]])[None] + i[:, None, None] * 4 + k).reshape(-1, 3)); k += 4 * n
        else:
            d = yon(F); A = np.concatenate([o + d * pr[j, 0] + eksen * pr[j, 1], o + d * pr[j + 1, 0] + eksen * pr[j + 1, 1]]); nn = np.concatenate([d * n0[j][0] + eksen * n0[j][1], d * n1[j][0] + eksen * n1[j][1]]); i = np.arange(n + 1); xx = np.concatenate([np.c_[i * gen, np.full(n + 1, v[j])], np.c_[i * gen, np.full(n + 1, v[j + 1])]]); i = i[:-1]; P.append(A); N.append(nn); X.append(xx); T.append(np.concatenate([np.c_[i, i + n + 2, i + 1], np.c_[i, i + n + 1, i + n + 2]]) + k); k += 2 * n + 2
    P = np.concatenate(P); N = birim(np.concatenate(N)); X = np.concatenate(X); T = np.concatenate(T); a, b2, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; y = np.cross(b2 - a, c - a); al = np.linalg.norm(y, axis=1); T = T[al > 1e-10]; y = y[al > 1e-10]; ters = (y * N[T].sum(1)).sum(1) < 0; T[ters] = T[ters][:, ::-1]; S.ekle(mal, P, N, X * uvk + uv, T, X, **q)
# ---- boru ----
def boru(S, mal, yol, r, n=8, kapali=False, uv=None, uc=True, **q):
    yol = np.asarray(yol, float); K = len(yol); r = np.broadcast_to(np.asarray(r, float), (K,)); t = np.empty_like(yol); t[1:-1] = birim(yol[2:] - yol[:-2]); t[0] = birim(yol[1] - yol[0]); t[-1] = birim(yol[-1] - yol[-2])
    if kapali: t = birim(np.roll(yol, -1, 0) - np.roll(yol, 1, 0))
    x = birim(np.cross(t[0], YUK if abs(t[0][1]) < .9 else [1., 0, 0])); F = np.linspace(0, 2 * np.pi, n + 1); P, N = [], []
    for i in range(K): x = birim(x - (x @ t[i]) * t[i]); y = np.cross(t[i], x); d = np.cos(F)[:, None] * x + np.sin(F)[:, None] * y; P.append(yol[i] + d * r[i]); N.append(d)
    if kapali: P.append(P[0]); N.append(N[0]); K += 1; yol = np.r_[yol, yol[:1]]
    u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(yol, axis=0), axis=1))]; X = np.stack([np.repeat(u, n + 1), np.tile(F * r.max(), K)], 1); i, j = np.meshgrid(np.arange(K - 1), np.arange(n), indexing='ij'); a = (i * (n + 1) + j).ravel(); T = np.concatenate([np.c_[a, a + 1, a + n + 2], np.c_[a, a + n + 2, a + n + 1]]); P = np.concatenate(P); N = np.concatenate(N); y = np.cross(P[T[0][1]] - P[T[0][0]], P[T[0][2]] - P[T[0][0]])
    if y @ N[T[0][0]] < 0: T = T[:, ::-1]
    S.ekle(mal, P, N, X + (S.r.random(2) if uv is None else uv), T, X, **q)
    if uc and not kapali:
        for i, sg in ((0, -1), (K - 1, 1)): o = i * (n + 1); A = P[o:o + n]; TT = np.array([[0, k, k + 1] for k in range(1, n - 1)]); y = np.cross(A[1] - A[0], A[2] - A[0]); S.ekle(mal, A, np.tile(t[i] * sg, (n, 1)), (N[o:o + n] @ np.c_[x, y / max(1e-12, np.linalg.norm(y))]) * r[i], TT if y @ t[i] * sg > 0 else TT[:, ::-1], np.c_[np.cos(F[:n]), np.sin(F[:n])] * r[i], **q)
# ---- serbest yüzey (kafes) ----
def kafes(S, mal, P, U=None, L=None, ters=False, cift=False, kalin=0., **q):
    """(a,b,3) nokta kafesinden yumuşak yüzey"""
    P = np.asarray(P, float); A, B = P.shape[:2]; du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); N = birim(np.cross(du, dv)); lu = np.concatenate([np.zeros((A, 1)), np.cumsum(np.linalg.norm(np.diff(P, axis=1), axis=2), 1)], 1); lv = np.concatenate([np.zeros((1, B)), np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2), 0)], 0); X = np.stack([lu, lv], -1).reshape(-1, 2); i, j = np.meshgrid(np.arange(A - 1), np.arange(B - 1), indexing='ij'); a = (i * B + j).ravel(); T = np.concatenate([np.c_[a, a + 1, a + B + 1], np.c_[a, a + B + 1, a + B]]); U = X if U is None else np.asarray(U, float).reshape(-1, 2); L = X if L is None else L.reshape(-1, 2)
    for s in ((1, -1) if cift else ((-1,) if ters else (1,))): S.ekle(mal, (P - N * kalin if s < 0 else P).reshape(-1, 3), N.reshape(-1, 3) * s, U, T if s > 0 else T[:, ::-1], L, **q)
