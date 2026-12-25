# Baş ekleri: takımdakiler birbirinin kopyası durmasın diye kafaya takılanlar. Kafa kemiğine bağlı sert parçalardır.
# python basek.py <A|S> [önizleme yolu]  ->  cikti/silah_baslik_<takım>.npz ve cikti/baslik_<takım>_{renk,orm,nor}.png
from saldiran import *
import malzeme as mz
from malzeme import srgb, gurultu, dikis, yum, toz, disbukey, ickey
C0 = np.array([0, -.054, 1.640])
class Kafa:
    """başın yumuşatılmış yüzeyi: f açı (0 ön, + sol), t enlem (derece)"""
    def __init__(s, y, sig=1.6):
        s.F, s.T = np.arange(0, 360, 5.), np.arange(-35, 91, 5.); R = np.full((len(s.T), len(s.F)), np.nan)
        for i, t in enumerate(s.T):
            for j, f in enumerate(s.F): d = s.yon(f, t); p, _ = y.isin(C0 + d * .3, -d, .4); R[i, j] = np.nan if p is None else np.linalg.norm(p - C0)
        for i in range(len(s.T)): m = np.isnan(R[i]); R[i, m] = np.interp(s.F[m], s.F[~m], R[i, ~m], period=360) if (~m).any() else R[i - 1, m]
        s.R = ndi.gaussian_filter(np.maximum(R, ndi.gaussian_filter(R, (sig, sig), mode=('nearest', 'wrap'))), (sig, sig), mode=('nearest', 'wrap'))
    @staticmethod
    def yon(f, t): f, t = np.radians(f), np.radians(t); return np.stack(np.broadcast_arrays(np.sin(f) * np.cos(t), -np.cos(f) * np.cos(t), np.sin(t)), -1)
    def r(s, f, t):
        a = (np.asarray(f, float) % 360) / 5; b = np.clip((np.asarray(t, float) + 35) / 5, 0, len(s.T) - 1.001); i, j = np.floor(a).astype(int), np.floor(b).astype(int); u, w = a - i, b - j; i2 = (i + 1) % len(s.F); i = i % len(s.F)
        return (s.R[j, i] * (1 - u) + s.R[j, i2] * u) * (1 - w) + (s.R[j + 1, i] * (1 - u) + s.R[j + 1, i2] * u) * w
    def nok(s, f, t, d=0.):
        f, t = np.broadcast_arrays(np.asarray(f, float), np.asarray(t, float)); P = lambda f, t: C0 + s.yon(f, t) * s.r(f, t)[..., None]
        p = P(f, t); t2 = np.minimum(t, 86); n = birim(np.cross(P(f + 2, t2) - P(f - 2, t2), P(f, t2 + 2) - P(f, t2 - 2))); n = np.where(t[..., None] > 86, birim(n * [.2, .2, 1]), n); return p + n * np.asarray(d, float)[..., None], n
    def enlem(s, f, z):
        """verilen yükseklikte yüzey noktasının enlemi"""
        f, z = np.broadcast_arrays(np.asarray(f, float), np.asarray(z, float)); t = np.zeros(f.shape)
        for _ in range(12): t = np.degrees(np.arcsin(np.clip((z - C0[2]) / s.r(f, t), -1, 1)))
        return t
def yerKoy(o, U):
    """köşe başına (a, b) değerini 'yer' kanalına yazar: malzeme dikişleri bundan çizer"""
    m = o.data; lv = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', lv); u = m.uv_layers.get('yer') or m.uv_layers.new(name='yer'); u.uv.foreach_set('vector', np.asarray(U, np.float32)[lv].ravel()); return o
fark = lambda a, b: (np.asarray(a) - b + 180) % 360 - 180
def tepe(K, ad, rim, pay, nf=96, nv=24, us=.85, gur=None, kapat=89.):
    """alnın üstünden tepeye kadar kabuk. rim(f): alt kenar yüksekliği, pay(f, v): başa uzaklık"""
    F = np.linspace(0, 360, nf, endpoint=False); t0 = K.enlem(F, rim(F)); H = []; U = []
    for i in range(nv): v = (i / (nv - 1)) ** us; t = t0 + (kapat - t0) * v; p, n = K.nok(F, t, pay(F, v)); H.append(p); U.append(np.c_[F, np.full(nf, v)])
    H = np.array(H)
    if gur is not None: G = Rast(gur[2]); q = H.reshape(-1, 3); H = (q + birim(q - C0) * (gur[0] * G(q, gur[1]))[:, None]).reshape(H.shape)
    return H, np.concatenate(U), t0
# ---- saldıran
def kasket(K, yb):
    """yıpranmış siperli şapka: altı dilim, eğri siper, arkada açıklık ve kayış"""
    P = {'kasket': [], 'siper': [], 'dokuma2': [], 'metal': [], 'ickasket': []}; rim = lambda f: np.interp(np.abs(fark(f, 0)), [0, 50, 95, 140, 180], [1.6985, 1.6950, 1.6835, 1.6700, 1.6640])
    def pay(f, v): o = np.exp(-(fark(f, 0) / 52) ** 2); return .0052 + .0135 * o * np.sin(np.pi * np.clip(v * 1.12, 0, 1)) ** .8 + .0045 * np.sin(np.pi * v) * (1 - o) + .002 * v
    H, U, t0 = tepe(K, 'k', rim, pay, 120, 26, gur=(.0016, .035, 5)); F = U[:120, 0]
    for i in range(6): # dilim dikişleri çöker
        k = np.exp(-(fark(U[:, 0], i * 60) * np.cos(np.radians(np.minimum(U[:, 1] * 75, 84))) / 2.0) ** 2).reshape(H.shape[:2]); H = H - birim(H - C0) * (k * .0011)[..., None]
    o = loft('kasket', H, True, (False, True)); yerKoy(o, U); a = noktalar(o).astype(float); f = np.abs(fark(U[:, 0], 180)); kesAlan(o, np.where(U[:, 1] < .6, np.hypot(f / 27, (a[:, 2] - 1.658) / .050) - 1, 1.)); degis(o, 'SOLIDIFY', thickness=.0022, offset=-1); uygula(o); P['kasket'].append(o)
    # siper: alından öne uzanan, yanları aşağı kıvrık
    s = np.linspace(-1, 1, 45); q = np.linspace(0, 1, 13); f = s * 64; b, n = K.nok(f, K.enlem(f, rim(f)), pay(f, 0.) - .0012); L = .076 * np.clip(1 - np.abs(s) ** 3.0, 0, 1) ** .55; H = []; D = []
    for w in q: x = b[:, 0] * (1 + .10 * w * (1 - np.abs(s) ** 6)); y = b[:, 1] - L * w; z = b[:, 2] + .002 - .016 * w * (L / .076) - (.30 * (b[:, 0] / .075) ** 2 * .020 + .010 * (b[:, 0] / .075) ** 2) * (.35 + .65 * w); H.append(np.stack([x, y, z], 1)); D.append(np.c_[(1 - w) * L, b[:, 0]])
    o = loft('siper', np.array(H), False); yerKoy(o, np.concatenate(D)); degis(o, 'SOLIDIFY', thickness=.0034, offset=0); uygula(o); m = degis(o, 'BEVEL', width=.0011, segments=2, limit_method='ANGLE', angle_limit=50 * D2); uygula(o); P['siper'].append(o)
    # arka kayış, toka, tepe düğmesi, hava delikleri
    f = 180 + np.linspace(-34, 34, 23); p, n = K.nok(f, K.enlem(f, rim(f) + .009), .0068); P['dokuma2'].append(kayis('arkakayis', p, n, .019, .0020)); d = kutu('arkatoka', .022, .0035, .021, .0012, 2); tasi(d, p[7] + n[7] * .0035, yereDik(p[7], n[7])); P['metal'].append(d)
    p, n = K.nok(np.array([0.]), np.array([88.5]), .0100); b = kutu('dugme', .014, .006, .014, .0028, 3); tasi(b, p[0], yereDik(p[0], np.array([0, 0, 1.]), np.array([0, 1., 0]))); P['kasket'].append(yerKoy(b, np.tile([30., .5], (len(b.data.vertices), 1))))
    for i in range(6):
        f, t = np.array([i * 60 + 30.]), np.array([62.]); p, n = K.nok(f, t, pay(f, .62) - .0004); r = boru('delik%d' % i, p[0] + (np.stack([np.cos(np.linspace(0, 2 * np.pi, 14, endpoint=False)), np.zeros(14), np.sin(np.linspace(0, 2 * np.pi, 14, endpoint=False))], 1) * .0030) @ np.array(yereDik(p[0], n[0])).T, .0010, 6, True, False); P['ickasket'].append(r)
    return P
def bere(K, yb):
    """kalın örgü bere, kenarı kıvrık; üstünde toz gözlüğü"""
    P = {'bere': [], 'berekat': [], 'camA': [], 'cerceveA': [], 'sunger': [], 'dokuma2': []}; rim = lambda f: np.interp(np.abs(fark(f, 0)), [0, 45, 90, 135, 180], [1.6900, 1.6880, 1.6760, 1.6600, 1.6520])
    def pay(f, v): ark = np.exp(-(fark(f, 180) / 70) ** 2); return .0050 + .0055 * np.sin(np.pi * np.clip(v, 0, 1)) + .010 * ark * np.sin(np.pi * np.clip(v * 1.05, 0, 1)) ** 2 + .004 * v
    H, U, _ = tepe(K, 'b', rim, pay, 110, 26, gur=(.0026, .034, 9)); o = loft('bere', H, True, (False, True)); P['bere'].append(o)
    f = np.linspace(0, 360, 130, endpoint=False); G = Rast(12); kes = [(.0035, .000), (.0080, -.0035), (.0112, -.001), (.0125, .006), (.0128, .020), (.0124, .034), (.0108, .0405), (.0080, .0425), (.0058, .0400)]; H = []
    for d, h in kes: z = rim(f) + h; p, n = K.nok(f, K.enlem(f, z), d); H.append(p + n * (.0010 * G(p, .030) + .0005 * np.sin(np.radians(f) * 65))[:, None])
    P['berekat'].append(loft('kivrim', np.array(H), True, (False, False)))
    gozluk(P, K, yb, 'camA', 'cerceveA', 'dokuma2', lambda f: np.interp(f, [58, 78, 105, 140, 180], [1.660, 1.678, 1.692, 1.690, 1.688]), lambda f: np.interp(f, [58, 70, 82, 180], [.006, .0135, .0150, .0150])); return P
def gozluk(P, K, yb, kcam, kcer, kbant, bz, bpay):
    """toz gözlüğü: geniş tek cam, kalın çerçeve, süngeri yüze oturur"""
    m = np.array([0, -.078, 1.6420]); fm = 57.; rr = .0985; ust = lambda s: .0365 * (1 - .28 * np.abs(s) ** 4); alt_ = lambda s: -.0330 * (1 - .34 * np.abs(s) ** 3.2) + .0165 * np.exp(-(s / .17) ** 2)
    def yer(s, z, d): f = s * fm * D2; r = rr + d - .012 * np.abs(s) ** 3; return np.stack([r * np.sin(f), m[1] - r * np.cos(f), m[2] + z], -1)
    S, T = np.linspace(-1, 1, 41), np.linspace(0, 1, 13); P[kcam].append(loft('camA', np.array([yer(S, alt_(S) + (ust(S) - alt_(S)) * t, .0050 * np.sin(np.pi * t)) for t in T]), False)); e = np.concatenate([np.stack([S, ust(S)], 1), np.stack([np.full(5, 1.), np.linspace(ust(1.), alt_(1.), 7)[1:-1]], 1), np.stack([S[::-1], alt_(S[::-1])], 1), np.stack([np.full(5, -1.), np.linspace(alt_(-1.), ust(-1.), 7)[1:-1]], 1)]); q = yer(e[:, 0], e[:, 1], .001); q = yum1(esit(q, 120, True), 4, True, .5); n = birim(np.c_[q[:, 0], q[:, 1] - m[1], np.zeros(len(q))])
    P[kcer].append(kayis('cerA', q, n, .0125, .0075, True, seg=3)); q2 = q - n * .0085; P[kcer].append(kayis('cerA2', q2, n, .0155, .0088, True, seg=3)); y = []
    for i in range(120): a, _ = yb.isin(q2[i] + n[i] * .02, -n[i], .08); y.append(np.linalg.norm(a - q2[i]) if a is not None else np.nan)
    y = np.array(y); y = np.clip(np.where(np.isnan(y), .02, y), .004, .034); y = ndi.gaussian_filter1d(y, 4, mode='wrap'); o = loft('sungerA', np.stack([q2, q2 - n * (y * .55)[:, None], q2 - n * (y * 1.02)[:, None]]), True, (False, False)); degis(o, 'SOLIDIFY', thickness=.012, offset=0); uygula(o); P['sunger'].append(o)
    f = np.linspace(60, 180, 40)
    for s in (-1, 1):
        p, n = K.nok(s * f, K.enlem(s * f, bz(f)), bpay(f)); b = yer(np.array([s * .985]), np.array([.002]), .002); p = egri(np.concatenate([b, p[2::3]]), 46); n = birim(np.c_[p[:, 0], p[:, 1] - C0[1], (p[:, 2] - C0[2]) * .25]); P[kbant].append(kayis('bantA%d' % s, p, n, .034, .0022, seg=4)); i = 9; d = kutu('ayar%d' % s, .010, .0045, .040, .0016, 2); T_ = tegetler(p); R = np.stack([T_[i], -n[i], birim(np.cross(T_[i], -n[i]))], 1); tasi(d, p[i] + n[i] * .0025, R if np.linalg.det(R) > 0 else R * [1, 1, -1]); P[kcer].append(d)
def kenarli(K, yb):
    """geniş kenarlı arazi şapkası: dik gövde, düz tepe, dalgalı kenar, halkalı şerit, çene ipi"""
    P = {'arazi': [], 'arazikenar': [], 'dokuma2': [], 'lastik': [], 'metal': []}; rim = lambda f: np.interp(np.abs(fark(f, 0)), [0, 50, 95, 140, 180], [1.7020, 1.6990, 1.6890, 1.6780, 1.6740])
    def pay(f, v): kose = np.exp(-((v - .47) / .24) ** 2); return .0062 + .0150 * kose + .0050 * np.exp(-((v - .80) / .2) ** 2) + .0014 * np.exp(-((v - .56) / .012) ** 2)
    H, U, t0 = tepe(K, 'a', rim, pay, 120, 40, 1., gur=(.0021, .036, 15)); o = loft('arazi', H, True, (False, True)); yerKoy(o, U); P['arazi'].append(o)
    F = np.linspace(0, 360, 120, endpoint=False); f = np.radians(F); G = Rast(16); b, n = K.nok(F, K.enlem(F, rim(F)), pay(F, 0.) - .0006); d = birim(n * [1, 1, 0]); H = []; D = []; en = .058 + .004 * np.cos(f); dal = .30 * np.cos(2 * f + .25) + .16 * np.sin(3 * f + .8) + .10 * np.cos(5 * f)
    for w in np.linspace(0, 1, 15): z = -.022 * w + (.020 * dal - .010) * w ** 1.5 + .0016 * G(np.c_[b[:, :2] * (1 + w), 0 * F], .03) * w; H.append(b + d * (en * w)[:, None] + np.stack([0 * F, 0 * F, z], 1)); D.append(np.c_[(1 - w) * en, f * .11])
    o = loft('arazikenar', np.array(H)[:, ::-1], True, (False, False)); yerKoy(o, np.concatenate([q[::-1] for q in D])); degis(o, 'SOLIDIFY', thickness=.0024, offset=0); uygula(o); P['arazikenar'].append(o)
    q, n = K.nok(F, K.enlem(F, rim(F) + .0135), pay(F, .10) + .0012); P['dokuma2'].append(kayis('serit', q, n, .021, .0018, True, seg=3))
    for i in range(0, 120, 9): k = kutu('halka%d' % i, .0040, .0022, .022, .0008, 1); tasi(k, q[i] + n[i] * .0024, yereDik(q[i], n[i])); P['dokuma2'].append(k)
    for a in (72, 100, -72, -100): q, n = K.nok(np.array([a * 1.]), np.array([47.]), pay(a, .40) + .0002); P['metal'].append(tasi(halkaPlak('hd%d' % a, .0018, .0042, 16), q[0] + n[0] * .0006, yereDik(q[0], n[0])))
    for s in (-1, 1):
        a = egri(np.array([[s * .083, -.052, 1.690], [s * .086, -.072, 1.655], [s * .082, -.092, 1.620], [s * .066, -.120, 1.590], [s * .030, -.150, 1.572], [s * .004, -.166, 1.566]]), 40); q, n = oturt(yb, a, .0028); u = np.linspace(0, 1, 40)[:, None]; w = np.clip(1 - u / .22, 0, 1); P['lastik'].append(boru('ip%d' % s, yum1(q * (1 - w) + a * w, 4), .0017, 7))
    return P
def kulaklikA(v, K, yb):
    """atış kulaklığı: başın üstünden geçen bant, yastıklı kapaklar, ağız mikrofonu"""
    Q = kulaklikKur(v, yb); P = {'cerceveA': [], 'sunger': Q['sunger'], 'lastik': [], 'dokuma2': [], 'metal': []}
    for o in Q['plastik']:
        if o.name.startswith(('ku', 'kd')): P['cerceveA'].append(o)
        else: bpy.data.objects.remove(o)
    for o in Q['lastik']: P['lastik'].append(o)
    [bpy.data.objects.remove(o) for o in Q['dokuma']]; A = np.linspace(-1, 1, 41); f = A * 90; H = []
    p = np.stack([.0985 * np.sin(np.radians(f)) * (1 - .06 * np.cos(np.radians(f)) ** 2), -.050 + 0 * f, 1.652 + .1095 * np.cos(np.radians(f)) ** .82], 1); n = birim(np.c_[p[:, 0], 0 * f, (p[:, 2] - 1.640)]); P['cerceveA'].append(kayis('ustbant', p, n, np.interp(np.abs(A), [0, .5, 1], [.030, .026, .016]), .0030, seg=4)); i = np.abs(A) < .56; q = p[i] - n[i] * .0055; k = kayis('ustyastik', q, n[i], .038, .0085, seg=6, kes=np.interp(np.abs(A[i]), [0, .42, .56], [1, 1, .55])); P['sunger'].append(k)
    for s in (-1, 1):
        for y in (-.010, .010): a = np.array([[s * .1000, -.050 + y * .4, 1.700], [s * .1035, -.050 + y, 1.680], [s * .1050, -.048 + y, 1.655], [s * .1060, -.046 + y, 1.640]]); P['metal'].append(boru('tel%d%d' % (s, y > 0), egri(a, 14), .0016, 6))
    return P
# ---- savunan (kaskın üstüne)
_nok = Kask.nok
def _yayNok(s, f, t, d=0.): f, t = np.broadcast_arrays(np.atleast_1d(np.asarray(f, float)), np.asarray(t, float)); return _nok(s, f, t, d)
Kask.nok = _yayNok
def halkaPlak(ad, r0, r1, n=28):
    f = np.linspace(0, 2 * np.pi, n, endpoint=False); return loft(ad, np.array([np.stack([r * np.cos(f), 0 * f, r * np.sin(f)], 1) for r in (r0, r1)]), True, (False, False))
def tup(ad, prof, n=28):
    """y ekseni boyunca dönel parça: [(y, yarıçap)]"""
    f = np.linspace(0, 2 * np.pi, n, endpoint=False); return loft(ad, np.array([np.stack([r * np.cos(f), np.full(n, y), r * np.sin(f)], 1) for y, r in prof])[:, ::-1])
def gece(K, yb):
    """gece görüş dürbünü: alna kaldırılmış ikiz tüp, menteşe kolu, arkada pil kutusu ve kablo"""
    P = {'plastik': [], 'metal': [], 'camS': [], 'lastik': [], 'dokuma': []}; p, n = K.nok(np.array([0.]), K.enlem(1.734), .0085); p, n = p[0], n[0]; t = np.array([0, 0, 1.]) - n * n[2]; t = birim(t); x = np.array([1., 0, 0]); R = np.stack([x, -n, t], 1)
    g = kutu('ayna', .036, .012, .040, .003, 3); tasi(g, p + n * .004, R); P['plastik'].append(g); g = kutu('ayna2', .022, .016, .020, .003, 3); tasi(g, p + n * .012 + t * .006, R); P['metal'].append(g)
    m = p + n * .036 + t * .010; a = egri(np.array([p + n * .012 + t * .004, p + n * .022 + t * .007, m]), 12); P['plastik'].append(kayis('kol', a, birim(np.cross(tegetler(a), x)), .019, .0100, seg=3))
    # eksen: tüpler kaskın önüne yatık durur, uçları geriye bakar
    y = birim(t - n * .10); z = birim(np.cross(x, y)); M = np.stack([x, y, z], 1); M = M if np.linalg.det(M) > 0 else M * [1, 1, -1]
    k = kutu('kopru', .082, .024, .022, .005, 3); tasi(k, m, M); P['plastik'].append(k); k = kutu('kopru2', .026, .034, .028, .005, 3); tasi(k, m, M); P['plastik'].append(k); d = tup('ayardugme', [(-.006, .0075), (-.005, .0085), (.005, .0085), (.006, .0075)], 20); tasi(d, m + M @ np.array([0, 0, .0185]), M @ np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])); P['metal'].append(d)
    for s in (-1, 1):
        c = m + M @ np.array([s * .0335, -.002, -.002]); g = tup('tup%d' % s, [(-.040, .0140), (-.039, .0165), (-.020, .0168), (-.019, .0180), (.004, .0180), (.005, .0192), (.020, .0192), (.021, .0205), (.046, .0215), (.050, .0212), (.050, .0186), (.043, .0180)]); tasi(g, c, M); P['plastik'].append(g)
        w = tup('mercek%d' % s, [(.0425, .0002), (.0435, .0178), (.0440, .0178)] [::1]); tasi(w, c, M); P['camS'].append(w); w = tup('gozluk%d' % s, [(-.058, .0165), (-.056, .0185), (-.044, .0150), (-.040, .0145)]); tasi(w, c, M); P['lastik'].append(w); w = tup('gm%d' % s, [(-.0565, .0002), (-.0562, .0120), (-.0560, .0122)][::-1]); tasi(w, c, M); P['camS'].append(w)
        for i in range(9): q = tup('t%d%d' % (s, i), [(.024 + .0022 * i, .0210), (.0245 + .0022 * i, .0222), (.0255 + .0022 * i, .0222), (.026 + .0022 * i, .0210)], 24); tasi(q, c, M); P['plastik'].append(q)
    # pil kutusu ve kablo
    q = kutu('pil2', .070, .026, .040, .006, 3); incelt(q, .012); K.bük(q, 180, 1.735, .008); P['plastik'].append(q); f = np.linspace(8, 168, 40); l = K.nok(-f, K.enlem(1.752 + .006 * np.sin(np.radians(f * 4))), .0042)[0]; P['lastik'].append(boru('kablo', np.concatenate([[m + M @ np.array([-.02, .0, -.012])], l]), .0021, 7))
    for f in (-40, -88, -135): a = np.linspace(-6, 6, 5); q, w = K.nok(f + a * .4, K.enlem(1.752 + .0 * a), .0066); P['dokuma'].append(kayis('kk%d' % f, q, w, .012, .0010, seg=2))
    return P
def cene(K, yb):
    """çene siperi: raylardan inen kollar, önde sırtı olan zırh plakası, havalandırma yarıkları"""
    P = {'kask': [], 'plastik': [], 'metal': [], 'sunger': []}; S = np.linspace(-1, 1, 61); T = np.linspace(0, 1, 15); H = []
    ust = lambda s: 1.6035 + .020 * np.abs(s) ** 2.2 - .010 * np.exp(-(s / .16) ** 2); alt = lambda s: 1.5330 + .046 * np.abs(s) ** 2.4
    for t in T:
        f = S * 82; z = alt(S) + (ust(S) - alt(S)) * t; r = np.interp(np.abs(f), [0, 20, 45, 70, 82], [.137, .132, .118, .110, .108]) - .011 * (1 - t) ** 1.6 + .006 * np.sin(np.pi * t) + .0055 * np.exp(-(S / .10) ** 2); H.append(np.stack([r * np.sin(np.radians(f)) * .955, -.052 - r * np.cos(np.radians(f)), z], 1))
    H = np.array(H); o = loft('ceneplak', H, False); a = noktalar(o).astype(float); s = np.tile(S, len(T)); t = np.repeat(T, len(S))
    kucult(o, 1, True); a = noktalar(o).astype(float); f = np.degrees(np.arctan2(a[:, 0] / .955, -(a[:, 1] + .052))); g = np.full(len(a), 1.)
    for c in (22, 31, 40): g = np.minimum(g, (np.abs(np.abs(f) - c) / 2.3) ** 4 + (np.abs(a[:, 2] - (1.5735 + .0004 * (c - 22))) / .0145) ** 4 - 1)
    kesAlan(o, g); degis(o, 'SOLIDIFY', thickness=.0044, offset=0); uygula(o); degis(o, 'BEVEL', width=.0012, segments=2, limit_method='ANGLE', angle_limit=50 * D2); uygula(o); P['kask'].append(o); c = H.mean((0, 1)); ic = H[2:-2, 4:-4]; n = birim(np.stack([ic[..., 0], ic[..., 1] + .052, 0 * ic[..., 0]], -1)); o = loft('cenesunger', ic - n * .0062, False); degis(o, 'SOLIDIFY', thickness=.0055, offset=0); uygula(o); P['sunger'].append(o)
    e = np.stack([H[-1][:, 0], H[-1][:, 1], H[-1][:, 2]], 1); P['plastik'].append(boru('ustfitil', e, .0034, 8))
    for s in (-1, 1): # kollar
        a = np.array([H[9][0 if s < 0 else -1] * [1, 1, 1] + [s * .002, .000, .0], [s * .1130, -.040, 1.640], [s * .1125, -.028, 1.672], [s * .1135, -.024, 1.706]]); p = egri(a, 22); n = np.tile([s * 1., 0, .05], (22, 1)); P['plastik'].append(kayis('cenekol%d' % s, p, n, np.interp(np.linspace(0, 1, 22), [0, .2, .8, 1], [.034, .022, .020, .030]), .0060, seg=4))
        for q in (2, 19): d = tup('civ%d%d' % (s, q), [(-.0022, .0048), (-.0018, .0056), (.0006, .0056)], 16); R = np.stack([[0, 1., 0], [-s * 1., 0, 0], [0, 0, 1.]], 1); tasi(d, p[q] + [s * .0072, 0, 0], R); P['metal'].append(d)
    return P
def ortu(K, yb):
    """kask örtüsü: kaskın üstüne çekilmiş kumaş, çevresinde lastik bant, önünde cırt ve arma"""
    P = {'ortu': [], 'lastik': [], 'cirt': [], 'arma': [], 'lamba': [], 'plastik': []}; nf, nt = 150, 30; F = np.linspace(0, 360, nf, endpoint=False); zr = ndi.gaussian_filter1d(K.rim(F), 3, mode='wrap') + .0035; t0 = K.enlem(zr); G = Rast(33); H = []
    for i in range(nt):
        q = (i / (nt - 1)) ** .92; p, n = K.nok(F, t0 + (88.6 - t0) * q, .0030 + .0012 * (q < .04)); k = np.abs(fark(F, 90)) < 32; k |= np.abs(fark(F, -90)) < 32; h = .0030 * np.clip(G(p, .040), -.4, 1.2) + .0022 * np.clip(1 - np.abs(G(p * [1, 1, 1.9], .020)) * 3.2, 0, 1) * np.clip(G(p, .055) + .55, 0, 1); H.append(p + n * h[:, None])
    H = np.array(H)[1:]; o = loft('ortu', H, True, (False, True)); a = noktalar(o).astype(float); f = np.degrees(np.arctan2(a[:, 0] / K.R[0], -(a[:, 1] - K.C[1]) / K.R[1])); g = np.minimum((np.abs(np.abs(f) - 91) / 29) ** 6 + (np.abs(a[:, 2] - 1.708) / .0215) ** 6 - 1, (np.abs(f) / 14.5) ** 6 + (np.abs(a[:, 2] - 1.730) / .0275) ** 6 - 1); kesAlan(o, g); P['ortu'].append(o)
    for R_ in halkalar(o):
        q = noktalar(o).astype(float)[R_]
        if len(q) > 24 and np.ptp(q[:, 2]) < .075 and q[:, 2].max() < 1.772: P['ortu'].append(boru('kenar%d' % len(P['ortu']), yum1(esit(q, 90, True), 3, True), .0016, 6, True))
    f = np.linspace(0, 360, 110, endpoint=False); z = 1.7290 + .0045 * np.cos(np.radians(f)) + .0006 * np.sin(np.radians(f * 9)); p, n = K.nok(f, K.enlem(z), .0068); P['lastik'].append(kayis('ortuband', p, n, .0125, .0016, True, seg=3))
    for s in (-1, 1): q = yastik('ortucirt%d' % s, yuvarlakDikdortgen(.052, .030, .005), .0018, .0006, 1, .012); K.bükTepe(q, s * .036, -.052, .0072, s * 14); P['cirt'].append(q)
    q = yastik('ortuarma', yuvarlakDikdortgen(.050, .024, .003), .0020, .0006, 1, .010); yerYaz(q); K.bük(q, 180, 1.704, .0074); P['arma'].append(q); d = kutu('strob', .024, .013, .044, .005, 3); K.bükTepe(d, 0, .022, .0125); P['plastik'].append(d); d = kutu('strobcam', .017, .008, .020, .003, 3); K.bükTepe(d, 0, .014, .0190); P['lamba'].append(d); return P
def kamera_(K, yb):
    """kask kamerası, yan fener ve arkada katlanır anten"""
    P = {'plastik': [], 'metal': [], 'camS': [], 'lamba': [], 'lastik': [], 'dokuma': []}; b = kutu('kamtaban', .034, .008, .046, .003, 3); K.bükTepe(b, -.030, -.058, .004, 6); P['plastik'].append(b); c0 = noktalar(b).astype(float).mean(0); n = birim((c0 - K.C) * [.55, .55, 1]); on = birim(np.array([0, -1., 0]) + n * n[1]); R = np.stack([np.cross(-on, n), -on, n], 1)
    m = c0 + n * .022; g = kutu('kamera', .040, .052, .030, .006, 4); tasi(g, m, R); P['plastik'].append(g); h = tup('kamobj', [(-.034, .0088), (-.034, .0112), (-.031, .0118), (-.022, .0118)], 24); tasi(h, m, R); P['metal'].append(h); w = tup('kamcam', [(-.0356, .0001), (-.0352, .0060), (-.0341, .0085)], 24); tasi(w, m, R); P['camS'].append(w); d = tup('kamdugme', [(-.002, .005), (-.0015, .0058), (.0015, .0058)], 16); tasi(d, m + R @ np.array([.008, .010, .0155]), R @ np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0.]])); P['metal'].append(d)
    # yan fener (sağ ray)
    p, q = K.nok(np.array([70., 92.]), K.enlem(np.array([1.722, 1.722])), .016); yon = birim(p[0] - p[1]); s = birim(q[0] + q[1]); z = np.cross(yon, s); M = np.stack([z, -yon, s], 1); M = M if np.linalg.det(M) > 0 else M * [-1, 1, 1]; c = p.mean(0) + s * .012 + yon * .012; g = tup('fener', [(-.052, .0100), (-.052, .0136), (-.047, .0142), (-.030, .0140), (-.027, .0112), (.030, .0112), (.032, .0122), (.044, .0122), (.046, .0110)], 26); tasi(g, c, M); P['plastik'].append(g); w = tup('fenercam', [(-.0530, .0001), (-.0528, .0080), (-.0521, .0098)], 24); tasi(w, c, M); P['lamba'].append(w); k = kutu('kelepce', .020, .022, .020, .003, 3); tasi(k, c - s * .010 + yon * -.006, M); P['metal'].append(k)
    # arka telsiz kutusu, anten, kablo
    q = kutu('telsizk', .046, .020, .058, .005, 3); incelt(q, .012); K.bük(q, -142, 1.722, .006); P['plastik'].append(q); c = noktalar(q).astype(float).mean(0); nn = birim((c - K.C) * [1, 1, 0]); a = np.array([c + nn * .004 + [0, 0, .022], c + nn * .006 + [0, 0, .040], c + nn * .010 + [0, 0, .062], c + nn * .016 + [0, 0, .084]]); P['lastik'].append(boru('anten', egri(a, 26), np.interp(np.linspace(0, 1, 26), [0, .10, .13, .97, 1], [.0052, .0050, .0032, .0024, .0034]), 9)); f = np.linspace(-138, -28, 30); l = K.nok(f, K.enlem(1.756 + .004 * np.sin(np.radians(f * 5))), .0040)[0]; P['lastik'].append(boru('kamkablo', np.concatenate([l, [m + [0, .024, -.004]]]), .0020, 7)); return P
# ---- malzemeler
def _dilim(c, taban, toz_=.5):
    """şapka kumaşı: dilim dikişleri, solmuş ve terlemiş kenar. yer kanalı: (açı, yükseklik oranı)"""
    a, r, m, h = mz.kumas(c, taban, toz_); f, v = c.yr[:, 0], c.yr[:, 1]; u = np.abs((f + 30) % 60 - 30) * D2 * .085 * np.cos(np.radians(np.minimum(v * 75, 84))); b = srgb(taban)
    for q in (.0032,): i = yum(.0008, .0003, np.abs(u - q)) * (((v * .13) / .0036) % 1 < .62); a = a * (1 - i)[:, None] + (b * 1.55 + .012) * i[:, None]; h = h + .00025 * i
    a = a * (1 - .45 * np.exp(-(u / .0009) ** 2))[:, None]; h = h - .0004 * np.exp(-(u / .0012) ** 2); s = yum(.16, .02, v + .05 * gurultu(c.p, .02, 3, 301)) * .32; a = a * (1 - s)[:, None] + srgb('8f8468') * (s * .5)[:, None]; return a, r, m, h
def _siper(c, taban):
    """siper: dış kenara koşut dikiş sıraları, aşınmış uç. yer kanalı: (kenara uzaklık, x)"""
    a, r, m, h = mz.kumas(c, taban, .4); b = srgb(taban); e = c.yr[:, 0]; k = (e / .0078) % 1; i = yum(.075, .035, np.abs(k - .5)) * ((c.yr[:, 1] / .0036) % 1 < .62) * (e > .003); a = a * (1 - .20 * yum(.16, .06, np.abs(k - .5)))[:, None]; a = a * (1 - i)[:, None] + (b * 1.5 + .012) * i[:, None]; h = h + .00022 * i - .0002 * yum(.16, .06, np.abs(k - .5)); g = gurultu(c.p, .006, 3, 302); w = yum(.0052, .0008, e + .0016 * g) * .55; a = a * (1 - w)[:, None] + srgb('a39a80') * w[:, None]; return a, r, m, h
def _bere(c, taban, en=.0046):
    """kalın lastik örgü: dik fitiller, ilmek sıraları"""
    b = srgb(taban); u, v = c.mt[:, 0], c.mt[:, 1]; rb = np.cos(u / en * 6.2832); q = np.abs(((u / en) % 1) - .5); w = np.sin((v / .0034 + q * 1.4) * 6.2832); g1, g2, g3 = gurultu(c.p, .05, 3, 311), gurultu(c.p, .0020, 2, 312), gurultu(c.p, .008, 3, 313); a = b * (1 + .26 * rb + .13 * w + .14 * g1 + .20 * g2)[:, None]; pil = yum(.45, .8, g3) * .10; a = a * (1 - pil)[:, None] + (b * 1.9 + .02) * pil[:, None]; return toz(c, .05 + .05 * yum(0, .8, g1))(a) * (.42 + .58 * c.ao)[:, None], .97 + 0 * u, 0 * u, .00052 * rb + .00020 * w + .00012 * g2
def leke(c, a, L, olc):
    """üst üste kırık lekeler: kendi desenimiz. L: [(eşik, renk)]"""
    p = c.p * [1, 1, 1.35]; q = np.round(c.p / .0024) * .0024 * [1, 1, 1.35]; G2 = [.55 * gurultu(p + 7 * i, olc * (1 - .14 * i), 3, 331 + i) + .45 * gurultu(q + 7 * i, olc * (1 - .14 * i), 3, 331 + i) for i in (0, 1)]; G2.append(G2[0] - G2[1])
    for g, (e, renk) in zip(G2, L): k = yum(e, e + .025, g); a = a * (1 - k)[:, None] + srgb(renk) * (.55 + .45 * c.ao)[:, None] * k[:, None]
    return a
ARAZI = ((.14, '3b3826'), (.22, '7d7253'), (.55, '26221a'))
def _arazi(c): a, r, m, h = mz.kumas(c, '5c553c', .5); return leke(c, a, ARAZI, .034), r, m, h
def _arazikenar(c):
    a, r, m, h = _arazi(c); e = c.yr[:, 0]; k = (e / .0092) % 1; o = yum(.14, .05, np.abs(k - .5)) * (e > .002); a = a * (1 - .30 * o)[:, None]; i = yum(.06, .03, np.abs(k - .5)) * ((c.yr[:, 1] / .0036) % 1 < .62) * (e > .002); a = a * (1 - i)[:, None] + srgb('857a5a') * i[:, None]; return a, r, m, h - .00022 * o + .0002 * i
def _ortu(c):
    """kask örtüsü kumaşı: lacivert, gri ve siyaha yakın kırık lekeler"""
    a, r, m, h = mz.kumas(c, '39414c', .5); return leke(c, a, ((.16, '222831'), (.24, '59626d'), (.52, '14171c')), .042), r, m, h
def _cam(renk, met=.9, pur=.06): return lambda c: (np.tile(np.float32(renk), (len(c.p), 1)), pur + .02 * np.clip(gurultu(c.p, .02, 4, 97), 0, 1), met + 0 * c.d, 0 * c.d)
MALZ = dict(mz.MALZEME, kasket=lambda c: _dilim(c, '4c4331'), siper=lambda c: _siper(c, '4c4331'), ickasket=lambda c: mz.dokuma(c, '2b2720'), bere=lambda c: _bere(c, '4b4638'), berekat=lambda c: _bere(c, '4b4638'), arazi=_arazi, arazikenar=_arazikenar, cerceveA=lambda c: mz.plastik(c, '5d503a', .52), camA=_cam((.150, .085, .030)), camS=_cam((.030, .110, .085), .85, .05), ortu=_ortu)
AGIRLIK = dict(kasket=1.25, siper=1.25, bere=1.05, berekat=1.15, arazi=1.2, arazikenar=1.2, camA=1.1, cerceveA=1.1, ortu=1.2, kask=1.35, camS=1.3, arma=1.8, sunger=.6, ickasket=.6, lastik=.8, plastik=1.15, metal=1.1, cirt=1.0, lamba=1.2)
UC = dict(kasket=3400, siper=1100, bere=2600, berekat=1700, arazi=3000, arazikenar=2200, camA=420, cerceveA=.5, sunger=.35, dokuma2=.5, ickasket=.4, ortu=.30, kask=.22, camS=.7, plastik=.5, metal=.6, lastik=.5, arma=.5, cirt=.4)
def kur(tk):
    """{ek adı: {malzeme: [nesne]}} ve kapanma için baştaki sabit parçalar"""
    v = govdeKur(); bl = sakla('balaklava1', lambda: balaklava(v)); yb = Yuzey(bl); K = Kafa(yb)
    if tk == 'A':
        o, k = maske(v, bl); s = sakla('atki5', None); h = sakla('kapuson5', None); E = dict(kasket=lambda: kasket(K, yb), bere=lambda: bere(K, yb), kenarli=lambda: kenarli(K, yb), kulaklik=lambda: kulaklikA(v, K, yb)); sabit = [o, k, s, h]
    else:
        P, KK = kaskKur(yb); G = gozlukKur(KK, yb); L = kulaklikKur(v, yb); sabit = [bl] + [o for D in (P, G, L) for l in D.values() for o in l]; E = dict(gece=lambda: gece(KK, yb), cene=lambda: cene(KK, yb), ortu=lambda: ortu(KK, yb), kamera=lambda: kamera_(KK, yb))
    sec_ = os.environ.get('EK'); R = {}
    for a, f in E.items():
        if sec_ and a not in sec_.split(','): continue
        t = time.time(); R[a] = f(); print(a, sum(len(o.data.polygons) for l in R[a].values() for o in l), 'yüz', round(time.time() - t, 1), 'sn', flush=True)
    return R, sabit
def onizle(R, sabit, yol, acilar_=(-25, 35, 100, 205), w=300, h=340, orn=10):
    """her ek ayrı satır: düz renkli çabuk resim"""
    RK = dict(orgu=(.012, .012, .013), atki=(.19, .055, .025), kasket=(.10, .08, .05), siper=(.10, .08, .05), bere=(.075, .066, .045), berekat=(.075, .066, .045), arazi=(.12, .10, .055), arazikenar=(.12, .10, .055), cerceveA=(.11, .085, .05), camA=(.15, .08, .03), dokuma2=(.11, .08, .045), ortu=(.045, .055, .07), kask=(.03, .037, .047), metal=(.2, .2, .2), camS=(.03, .11, .09), lamba=(.5, .5, .55), sunger=(.02, .02, .02), arma=(.06, .06, .065)); M = {}
    for o in sabit: o.data.materials.clear(); o.data.materials.append(M.setdefault('s', mal('s', (.03, .034, .04) if 'gece' in R or 'cene' in R or 'ortu' in R or 'kamera' in R else (.014, .014, .015), .8)))
    for q in sabit:
        if q.name.startswith('atki'): q.data.materials.clear(); q.data.materials.append(mal('sa', RK['atki'], .95))
        if q.name.startswith('kapuson'): q.data.materials.clear(); q.data.materials.append(mal('sk', (.07, .066, .045), .95))
    isikKur(1.3, (.42, .45, .50)); I = []
    for a, P in R.items():
        for b, Q in R.items():
            for l in Q.values():
                for o in l: o.hide_render = b != a
        for k, l in P.items():
            for o in l: ver(o, M.setdefault(k, mal(k, RK.get(k, (.03, .031, .034)), .15 if k.startswith('cam') else .7, .9 if k.startswith('cam') else 0.)))
        r = []
        for j, f in enumerate(acilar_): m = np.array([0, -.055, 1.650]); d = np.array([math.sin(f * D2), -math.cos(f * D2), .16]); kamera(tuple(m + birim(d) * .98), tuple(m), 85); y = '/tmp/bk_%s_%d.png' % (a, j); cek(y, w, h, orn); r.append(cv2.imread(y))
        I.append(np.hstack(r))
    cv2.imwrite(yol, np.vstack(I), [cv2.IMWRITE_JPEG_QUALITY, 90])
class Takim:
    def __init__(s, ad, l): s.ad, s.l, s.nokta = ad, l, {}
if __name__ == '__main__':
    import cv2; tk = sys.argv[1]; t = time.time(); temiz(); R, sabit = kur(tk)
    if len(sys.argv) > 2: onizle(R, sabit, sys.argv[2]); print('önizleme', round(time.time() - t, 1)); sys.exit()
    # her ek kendi yerinde, yanında başın bir kopyasıyla: kapanma karışmasın
    L, tum = [], []; ar = {}
    for i, (a, P) in enumerate(R.items()):
        O = np.array([.7 * i, 0, 0])
        for q in sabit: k = kopya(q, q.name + '_%d' % i); noktaYaz(k, noktalar(k) + O.astype(np.float32)); tum.append(k)
        for k, l in P.items():
            for o in l:
                o['mal'], o['grup'], o['kay'] = k, a, float(O[0])
                if 'metre' not in o.data.uv_layers: uvAc(o)
                if k == 'arma': ar[len(L)] = (mz.yaziResmi('ATMACA', .050, .024), .050, .024)
                L.append(o)
    for o in L: noktaYaz(o, noktalar(o) + np.float32([o['kay'], 0, 0]))
    G = mz.boyaTakim('baslik_' + tk, L, tum + L, int(os.environ.get('W', '2048')), agirlik_=AGIRLIK, uc=UC, malz=MALZ, arma_=ar)
    for o, q in zip(G, L): o['mal'], o['grup'] = q['mal'], q['grup']; noktaYaz(o, noktalar(o) - np.float32([q['kay'], 0, 0]))
    from silahboya import yazSilah
    S = Takim('baslik_' + tk, G); yazSilah(S); print('toplam', round(time.time() - t, 1), flush=True)
