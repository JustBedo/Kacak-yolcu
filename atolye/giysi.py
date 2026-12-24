# Giysiler: pantolon, gömlek. Bol kesilir, benzetilir, dikiş yerlerinden açılır.
from doku import *
import pickle, hashlib
ONB = '/home/user/yeni/onbellek/'; os.makedirs(ONB, exist_ok=True)
def alanKur(ad, nesneler, alt, ust, h=.005, **k):
    f = ONB + 'alan_' + ad + '.pkl'
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    A = Alan(nesneler, alt, ust, h, **k); pickle.dump(A, open(f, 'wb')); return A
class Rast:
    """yumuşak rastgele alan: kıvrımlar her yerde aynı olmasın"""
    def __init__(s, t, n=24): r = np.random.default_rng(t); s.q = [(birim(r.normal(0, 1, 3)), r.random() * 6.28) for _ in range(n)]
    def __call__(s, x, boy): return sum(np.sin(x @ (q * 6.28 / boy) + f) for q, f in s.q) / len(s.q) ** .5
def dikisKenar(o, fn):
    """fn(köşeler) işaret değiştirdiği kenar yolu: iki bölge arasındaki kenarlar dikiş olur. fn yüz ortasına uygulanır."""
    m = o.data; bm = bmesh.new(); bm.from_mesh(m); bm.faces.ensure_lookup_table(); c = np.array([f.calc_center_median() for f in bm.faces]); g = fn(c); r = np.zeros(len(bm.edges), bool)
    for e in bm.edges:
        if len(e.link_faces) == 2: r[e.index] = g[e.link_faces[0].index] != g[e.link_faces[1].index]
    bm.free(); return r
def bacakAci(p):
    """bacak ekseni çevresinde açı ve yarıçap. Eksen: kalça(.11,.004,.939) diz(.150,-.031,.511) bilek(.196,-.019,.072)"""
    s = np.sign(p[:, 0]); x = np.abs(p[:, 0]); z = p[:, 2]; ex = np.interp(z, [.072, .511, .939], [.196, .150, .100]); ey = np.interp(z, [.072, .511, .75, .939], [-.012, -.022, -.004, .012]); return np.arctan2(x - ex, -(p[:, 1] - ey)), np.hypot(x - ex, p[:, 1] - ey), s
def dikisYaz(o, alanlar):
    """alanlar: [(f, s, maske)] f: dikişe işaretli uzaklık alanı (0 = dikiş), s: dikiş boyunca metre. Eğime bölünüp gerçek uzaklığa çevrilir"""
    e = kenarlar(o); x = noktalar(o).astype(float); d = x[e[:, 1]] - x[e[:, 0]]; l2 = (d ** 2).sum(1) + 1e-12; n = len(x); F = np.full((n, 6), 9., np.float32); S = np.zeros((n, 6), np.float32)
    for i, (f, s_, m) in enumerate(alanlar):
        f = np.asarray(f, float); q = (f[e[:, 1]] - f[e[:, 0]])[:, None] * d / l2[:, None]; g = np.zeros((n, 3)); c = np.zeros(n); [np.add.at(g, e[:, k], q) for k in (0, 1)]; [np.add.at(c, e[:, k], 1) for k in (0, 1)]; g = np.linalg.norm(g / c[:, None], axis=1) * 1.6; u = f / np.maximum(g, .25); F[:, i] = np.where(m, np.clip(u, -.2, .2), 9.); S[:, i] = s_
    for ad, a in (('df0', F[:, :3]), ('df1', F[:, 3:]), ('ds0', S[:, :3]), ('ds1', S[:, 3:])): t = o.data.attributes.get(ad) or o.data.attributes.new(ad, 'FLOAT_VECTOR', 'POINT'); t.data.foreach_set('vector', a.astype(np.float32).ravel())
def pantolon(v, carp, alan, ad='pantolon', ust=1.02, alt=.205, yuz=5000, tohum=1, seviye=2, sikma=None, bol=1., kare=70, paca=False, uzama=1.):
    """alt: botun içine giren uç. sikma: fn(p)-> izin verilen en büyük uzaklık (kayış, dizlik altı)"""
    def sis(p, n):
        z = p[:, 2]; o = np.interp(z, [0, .10, .16, .3, .5, .62, .8, .93, 1.0, 1.2], [.010, .014, .020, .024, .019, .018, .017, .013, .009, .006]) * bol; ic = np.clip(-np.sign(p[:, 0]) * n[:, 0], 0, 1) * np.interp(z, [.55, .68, .86, .95], [0, 1, 1, 0]); return o * (1 - ic) + .005 * ic
    o = bolKesim(ad, v, sis, [((0, 0, ust), (0, 0, 1)), ((0, 0, alt), (0, 0, -1))], yuz=yuz, vox=.007); a, r, s = bacakAci(noktalar(o).astype(float))
    # dört panel: ön/arka, sol/sağ
    def panel(c): a, r, s = bacakAci(c); on = np.abs(((a - np.pi / 2 + np.pi) % (2 * np.pi)) - np.pi); ust_ = c[:, 2] > .80; k = np.where(ust_, c[:, 1] < .012 + (c[:, 2] - .8) * .05, np.sin(a - 1.571 + np.pi / 2) * 0 + (c[:, 1] < np.interp(c[:, 2], [.072, .511, .8], [-.012, -.022, .012]))); return (k.astype(int) + 2 * (c[:, 0] > 0))
    uvAc(o, dikis=dikisKenar(o, panel), yontem='MINIMUM_STRETCH' if 0 else 'ANGLE_BASED'); d = dikisKenar(o, panel)
    kucult(o, seviye); x = noktalar(o).astype(float); z = x[:, 2]; G = Rast(tohum); aci, rr, _ = bacakAci(x); on = x[:, 1] < np.interp(z, [.072, .511, .8, 1.0], [-.012, -.022, .012, .022]); yk = np.where(z > .80, x[:, 1] - (.012 + (z - .8) * .05), x[:, 1] - np.interp(z, [.072, .511, .8], [-.012, -.022, .012])); t = np.ones(len(x), bool); ys = aci * .075
    dikisYaz(o, [(yk, z, t), (x[:, 0], z + x[:, 1], z > .70), (x[:, 0] - .034 + .034 * np.clip((.875 - z) / .05, 0, 1) ** 2, z, on & (z > .84) & (x[:, 0] > .004)), (z - .632, ys, on & (z > .52)), (z - .388, ys, on & (z < .5)), (z - (.79 + .9 * np.maximum(0, np.abs(x[:, 0]) - .06)) , x[:, 0], ~on & (z > .74) & (np.abs(x[:, 0]) > .02) & (np.abs(x[:, 0]) < .13))])
    b_ = [1.16, 1.20, 1.13, 1.15, 1.06, 1.045, 1.04, 1.0]; zz = [.2, .27, .38, .5, .62, .8, .95, 1.02]; b_ = [1 + (q - 1) * uzama for q in b_]
    def buyu(m, d): z = m[:, 2]; boy = np.interp(z, zz, b_); en = np.interp(z, [.2, .3, .5, .9, 1.02], [1.0, 1.05, 1.06, 1.05, 1.0]); q = d[:, 2] ** 2; return boy * q + en * (1 - q) + .05 * G(m, .11)
    pim = (z > ust - .02) | ((z < alt + .012) & (not paca)); _, i = alan.agac.query(x); yak = alan.P[i] + alan.N[i] * .004; k = np.where(z > ust - .02, 1, 0 if paca else np.interp(z, [alt + .012, alt + .035], [1, 0]))[:, None]; x0 = x * (1 - k) + yak * k; tut = np.interp(z, [alt, ust - .07, ust], [.0008, .0008, 0]) * np.clip(.5 + .9 * G(x, .16), .05, 1.6)
    dm = None if sikma is None else sikma(x); benzet(o, alan, pim=pim, buyu=buyu, kare=kare, x0=x0, egil=1e-4, yercekim=.4, surt=.8, hedef=x0, hedefW=tut, kendi=.004, dmin=.0035, dmax=dm); yumusat(o, 1, .4); return o
def sakla(ad, fn, *nesne_adlari):
    """pahalı adımları diske yazar; varsa oradan okur"""
    f = ONB + ad + '.blend'
    if os.path.exists(f):
        with bpy.data.libraries.load(f) as (a, b): b.objects = list(a.objects)
        r = [o for o in b.objects if o]; [bpy.context.scene.collection.objects.link(o) for o in r]; return r[0] if len(r) == 1 else {o.name: o for o in r}
    o = fn(); l = o if isinstance(o, (list, tuple)) else [o]; bpy.data.libraries.write(f, set(l), compress=True); return o
# ---- kemik ağırlıkları: en yakın gövde noktalarından
_kw = {}
def agirlikKur(v):
    if 'W' in _kw: return _kw
    R, W = iskeletVeri(); R = R.get('bones', R); ad = [k for k in R]; M = np.zeros((len(v), len(ad)), np.float32)
    for j, k in enumerate(ad):
        for i, w in W.get(k, []): M[i, j] = w
    dolu = np.nonzero(M.sum(1) > .5)[0]; gv = dolu[dolu < 13380]; ty = np.unique(np.concatenate([np.array(f) for f in yuzler({'helper-tights'})])); ty = ty[np.isin(ty, dolu)]; i = np.concatenate([gv, ty]); _kw.update(W=M[i] / M[i].sum(1, keepdims=True), ad=ad, agac=cKDTree(v[i])); return _kw
def agirlik(v, p, k=8, yay=.02):
    """noktaların kemik ağırlıkları (n, 53)"""
    K = agirlikKur(v); d, i = K['agac'].query(np.asarray(p, float), k=k, workers=4); w = np.exp(-(d / yay) ** 2) + 1e-6 / (d + 1e-4); w /= w.sum(1, keepdims=True); return np.einsum('nk,nkb->nb', w, K['W'][i])
def kolMu(v, p):
    K = agirlikKur(v); W = agirlik(v, p); o = np.zeros(len(p))
    for j, a in enumerate(K['ad']):
        if a.split('_')[0] in ('upperarm', 'lowerarm', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky'): o += W[:, j]
    return o
KOL = np.array([[.199, -.022, 1.4], [.366, -.019, 1.209], [.499, -.207, 1.083]])
def kolBoy(p):
    """kol boyunca konum 0 omuz, 1 dirsek, 2 bilek; eksen yönü; eksene uzaklık vektörü. x simetrik"""
    q = p.copy(); s = np.where(q[:, 0] < 0, -1, 1); q[:, 0] *= s; o = np.zeros(len(q)); Y = np.zeros_like(q); en = np.full(len(q), 9.); D = np.zeros_like(q)
    for i in (0, 1):
        a, b = KOL[i], KOL[i + 1]; d = b - a; l = np.linalg.norm(d); d = d / l; t = np.clip(((q - a) @ d) / l, 0 if i else -1, 1 if not i else 1.5); r = q - a - np.outer(t * l, d); m = np.linalg.norm(r, axis=1); k = m < en; en[k] = m[k]; o[k] = i + t[k]; Y[k] = d; D[k] = r[k]
    Y[:, 0] *= s; D[:, 0] *= s; return o, Y, D
def gomlek(v, alan, ad='gomlek', alt=.965, yuz=6500, seviye=2, tohum=4, sikma=None, bol=1., kare=60, boyun=1.525, kolSon=.02, govdeBoy=(1.05, 1.07, 1.06, 1.04, 1.03, 1.0), tutG=.0012, etekSerbest=False, kolBol=1., yakaEgim=-.35):
    b = KOL[2] - KOL[1]; b = b / np.linalg.norm(b); w = KOL[2] - b * kolSon
    def sis(p, n):
        k = kolMu(v, p); s, Y, D = kolBoy(p); z = p[:, 2]; kol = np.interp(s, [0, .4, .8, 1.1, 1.7, 1.93, 2.1], [.012, .015, .017, .018, .015, .007, .004]); gov = np.interp(z, [.95, 1.0, 1.1, 1.3, 1.40, 1.47, 1.52], [.010, .014, .016, .014, .010, .005, .004]); ic = np.clip(-(n[:, 0] * np.sign(p[:, 0])), 0, 1) * k * np.interp(s, [0, .5, .9], [1, .8, 0]); return (gov * bol * (1 - k) + kol * kolBol * k) * (1 - .55 * ic)
    M = np.array([-1, 1, 1]); o = bolKesim(ad, v, sis, [((0, 0, alt), (0, 0, -1)), ((0, -.02, boyun), (0, yakaEgim, 1)), (w, b), (w * M, b * M)], yuz=yuz, vox=.0065); a_, b_ = KOL[1] - KOL[0], KOL[2] - KOL[1]; nk = birim(np.cross(a_, b_))
    def panel(c): k = kolMu(v, c) > .5; q = c * np.where(c[:, :1] < 0, M, 1.); on = ((q - KOL[1]) @ nk) > 0; g = c[:, 1] < np.interp(c[:, 2], [.95, 1.2, 1.35, 1.45], [.012, .01, .0, .01]); return np.where(k, 2 + on, g.astype(int)) + 10 * ((c[:, 0] > 0) & k)
    d = dikisKenar(o, panel); uvAc(o, dikis=d); kucult(o, seviye); x = noktalar(o).astype(float); k = kolMu(v, x); s, Y, D = kolBoy(x); z = x[:, 2]; G = Rast(tohum); T = cKDTree(x)
    yan = np.interp(z, [.95, 1.2, 1.35, 1.45], [.012, .01, .0, .01]); q_ = x * np.where(x[:, :1] < 0, M, 1.); eks = KOL[1] - KOL[0]; eks = eks / np.linalg.norm(eks); e1 = birim(np.cross(eks, [0, 1., 0])); e2 = np.cross(eks, e1); r_ = q_ - KOL[0]; tur = np.arctan2(r_ @ e2, r_ @ e1) * .065; uzk = s * .245; t = np.ones(len(x), bool); dirsek = (q_ - KOL[1]) @ nk
    dikisYaz(o, [(k - .5, tur, t), (dirsek, uzk, (k > .5) & (s < 1.9)), (x[:, 1] - yan, z, (k < .5) & (z < 1.36)), ((s - 1.90) * .24, tur, k > .5), (z - 1.405 - .35 * (x[:, 1] + .02) * 0 + .10 * np.abs(x[:, 0]), x[:, 0], (k < .5) & (x[:, 1] < 0)), ((s - 1.28) * .24, tur, (k > .5) & (dirsek < .0))])
    def buyu(m, d):
        i = T.query(m, workers=4)[1]; kk = k[i]; ss = s[i]; yk = Y[i] * kk[:, None] + np.array([0, 0, 1.]) * (1 - kk)[:, None]; yk = birim(yk); q = (d * yk).sum(1) ** 2
        boyK = np.interp(ss, [-.2, .1, .45, .75, 1.0, 1.25, 1.6, 1.9, 2.0], [1.0, 1.04, 1.07, 1.12, 1.15, 1.13, 1.16, 1.18, 1.05]); enK = np.interp(ss, [0, .5, 1, 1.8, 2], [1.03, 1.05, 1.06, 1.06, 1.0]); boyG = np.interp(m[:, 2], [.97, 1.0, 1.1, 1.25, 1.4, 1.47], govdeBoy); enG = np.interp(m[:, 2], [.97, 1.1, 1.3, 1.46], [1.02, 1.035, 1.03, 1.0]); return (boyK * q + enK * (1 - q)) * kk + (boyG * q + enG * (1 - q)) * (1 - kk) + .045 * G(m, .10)
    kn = kenarlik(o); A = komsu(o); pim = kn.copy()
    if etekSerbest: pim &= ~((z < alt + .05) & (k < .5))
    for _ in range(3): pim = pim | (np.asarray(A @ pim.astype(float)).ravel() > 0)
    _, i = alan.agac.query(x); yak = alan.P[i] + alan.N[i] * .0035; q = pim.astype(float)
    for _ in range(4): q = np.maximum(q, np.asarray(A @ q).ravel() / np.maximum(np.asarray(A.sum(1)).ravel(), 1))
    x0 = x * (1 - q[:, None]) + yak * q[:, None]; tut = (.0009 * k + tutG * (1 - k)) * np.clip(.5 + .9 * G(x, .15), .05, 1.6) * (1 - pim); dm = None if sikma is None else sikma(x, k, s)
    benzet(o, alan, pim=pim, buyu=buyu, kare=kare, x0=x0, egil=1e-4, yercekim=.45, surt=.8, hedef=x0, hedefW=tut, kendi=.004, dmin=.003, dmax=dm); yumusat(o, 1, .4)
    # yaka balaklavanın dışında kalsın
    a = noktalar(o).astype(float); m = np.array([0., -.045 + .0, 0]) ; w = np.clip((a[:, 2] - 1.462) / .02, 0, 1) * (np.hypot(a[:, 0], a[:, 1] + .035) < .11); r = a - np.c_[np.zeros(len(a)), np.full(len(a), -.035), a[:, 2]]; a += birim(r) * (.0055 * w)[:, None]; noktaYaz(o, a); return o
