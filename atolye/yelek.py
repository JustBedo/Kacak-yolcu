# Plaka taşıyıcı yelek, şarjör gözleri, telsiz, kemer, kılıf, dizlik. Hepsi giydirilmiş gövdeye oturur.
from giysi import *
def plakaDis(w=.262, h=.325, ust=.165, kes=.085, r=.022):
    """plaka biçimi: üst köşeleri kesik dikdörtgen (x,z), merkez 0"""
    p = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2 - kes), (ust / 2, h / 2), (-ust / 2, h / 2), (-w / 2, h / 2 - kes)]; o = []
    for i in range(len(p)):
        a, b, c = np.array(p[i - 1]), np.array(p[i]), np.array(p[(i + 1) % len(p)]); u, v = birim(a - b), birim(c - b); k = min(r, .45 * np.linalg.norm(a - b), .45 * np.linalg.norm(c - b)); P, Q = b + u * k, b + v * k
        for t in np.linspace(0, 1, 6): o.append((1 - t) ** 2 * P + 2 * t * (1 - t) * b + t * t * Q)
    return np.array(o)
class Panel:
    """gövdeye oturan eğri yüzey: x,z -> y. yon=-1 ön, +1 arka. Tüm parçalar bunun üstüne dizilir"""
    def __init__(s, yz, yon, zm, w=.26, h=.32, pay=.004, zegim=True):
        s.yon = yon; X, Z, Y = [], [], []
        for x in np.linspace(-w / 2, w / 2, 11):
            for z in np.linspace(zm - h / 2, zm + h / 2, 11):
                p, n = yz.isin((x, yon * .6, z), (0, -yon, 0))
                if p is not None: X.append(x); Z.append(z - zm); Y.append(p[1])
        X, Z, Y = map(np.array, (X, Z, Y)); A = np.stack([np.ones_like(X), X ** 2, Z, Z ** 2, X ** 2 * Z], 1); k = np.linalg.lstsq(A, Y, rcond=None)[0]
        # sert plaka: eğrilik sınırlı, gövdenin dışında kalacak kadar öteye
        k[1] = np.clip(k[1] * -yon, .4, 1.5) * -yon; k[3] *= .35; k[4] = 0; s.k, s.zm = k, zm; q = (Y - A @ k) * yon; s.k[0] += yon * (np.percentile(q, 97) + pay)
    def y(s, x, z): z = z - s.zm; k = s.k; return k[0] + k[1] * x ** 2 + k[2] * z + k[3] * z ** 2
    def nok(s, x, z, d=0.):
        x, z = np.asarray(x, float), np.asarray(z, float) + s.zm; e = 1e-4; Y = s.y(x, z); n = np.stack([-(s.y(x + e, z) - s.y(x - e, z)) / (2 * e), np.ones_like(Y), -(s.y(x, z + e) - s.y(x, z - e)) / (2 * e)], -1) * s.yon; n = birim(n); return np.stack([x, Y, z], -1) + n * np.asarray(d)[..., None], n
    def bük(s, o, x, z, d=0., don=0.):
        """düz kurulmuş parçayı (x sağa, z yukarı, -y dışa) panelin üstüne büker"""
        a = noktalar(o).astype(float); c, sn = math.cos(don * D2), math.sin(don * D2); u = a[:, 0] * c - a[:, 2] * sn; w = a[:, 0] * sn + a[:, 2] * c; P, N = s.nok(x + (u if s.yon < 0 else -u), z + w, d - a[:, 1]); noktaYaz(o, P); return o
def yastik(ad, dis, kal, r=.006, seg=3, izgara=.012, sis=.0):
    """dolgulu düz parça: çokgen, kalınlık, yuvarlak kenar; ön yüzü ızgaralı olsun ki bükülsün. -y ön"""
    o = levha(ad, dis, kal, r, seg); bm = bmesh.new(); bm.from_mesh(o.data); a = np.array(dis)
    for k, n in ((0, (1, 0, 0)), (1, (0, 0, 1))):
        for q in np.arange(a[:, k].min() + izgara, a[:, k].max(), izgara): c = [0, 0, 0]; c[0 if k == 0 else 2] = q; bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=c, plane_no=n)
    bm.to_mesh(o.data); bm.free(); a2 = noktalar(o); a2[:, 1] -= kal / 2
    if sis: # şişkinlik: kenardan uzaklaştıkça artar
        P = np.array(dis); Q = np.concatenate([P, P[:1]]); d = np.min([_dogruUz(a2[:, [0, 2]], Q[i], Q[i + 1]) for i in range(len(P))], 0); on = a2[:, 1] < -kal * .5; a2[on, 1] -= sis * (1 - np.exp(-d[on] / .02))
    noktaYaz(o, a2); return yerYaz(o)
def _dogruUz(p, a, b): d = b - a; t = np.clip(((p - a) @ d) / max(d @ d, 1e-12), 0, 1); return np.linalg.norm(p - a - t[:, None] * d, axis=1)
def molle(ad, w, satir, ara=.0508, en=.0254, bas=0., dik=.0381):
    """yatay dokuma şeritler; dikiş noktalarında yüzeye basar, arada hafif kabarır. düz kurulur"""
    l = []
    for i in range(satir):
        n = max(2, int(round(w / dik))); x = np.linspace(-w / 2, w / 2, n * 6 + 1); f = (np.arange(len(x)) % 6) / 6; y = -(.0006 + .0016 * np.sin(np.pi * f) ** .7); p = np.stack([x, y, np.full_like(x, bas + i * ara)], 1); l.append(kayis(f'{ad}{i}', p, np.tile([0, -1., 0], (len(x), 1)), en, .0014, seg=2))
    return birlestir(l, ad) if len(l) > 1 else l[0]
def sarjorGoz(ad, w=.078, h=.125, d=.034, kapak=False):
    """tüfek şarjörü gözü: kumaş kutu, üstte görünen şarjör, lastik ve çekme dili"""
    g = kutu(ad + '_g', w, d, h, .007, 3, (6, 2, 8), (0, -d / 2 - .001, 0)); a = noktalar(g); t = (a[:, 2] / h + .5); a[:, 1] -= .004 * np.sin(np.pi * np.clip(t, 0, 1)) * (a[:, 1] < -d * .5) * (1 - (a[:, 0] / (w / 2)) ** 2); noktaYaz(g, a)
    ust = kayis(ad + '_u', np.stack([np.linspace(-w / 2, w / 2, 9), np.full(9, -d - .0015), np.full(9, h / 2 - .012)], 1), np.tile([0, -1., 0], (9, 1)), .02, .0016); alt_ = kayis(ad + '_a', np.stack([np.zeros(9), np.full(9, -d - .0045), np.linspace(-h / 2 + .006, h / 2 - .03, 9)], 1), np.tile([0, -1., 0], (9, 1)), .02, .0014); return g, [ust, alt_]
def sarjor(ad, w=.062, d=.024, h=.17, egim=.10):
    """tüfek şarjörü: hafif kavisli gövde, taban, yan oluklar"""
    n = 12; H = []; k = yuvarlakDikdortgen(w, d, .005, 4)
    for i in range(n): t = i / (n - 1); H.append(np.c_[k[:, 0] + egim * (t * h) ** 2 / .17 * .9, k[:, 1], np.full(len(k), t * h)])
    g = loft(ad, np.array(H)); return g
def burus(o, gen=.0012, boy=.05, tohum=1):
    """dolgulu kumaş parçaya hafif düzensizlik"""
    a = noktalar(o); n = normaller(o); noktaYaz(o, a + n * (gurultu(a.astype(float), boy, 3, tohum) * gen)[:, None]); return o
def incelt(o, h):
    """uzun kenarları böler; bükülecek ya da buruşturulacak parçalar için"""
    bm = bmesh.new(); bm.from_mesh(o.data); a = np.array([v.co for v in bm.verts])
    for k in range(3):
        n = [0, 0, 0]; n[k] = 1; lo, hi = a[:, k].min(), a[:, k].max()
        for q in np.arange(lo + h, hi - h * .4, h): c = [0, 0, 0]; c[k] = q; bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=c, plane_no=n)
    bm.to_mesh(o.data); bm.free(); return o
def cevre(yz, z, merkez, n=64, a0=0., a1=360., pay=.0, r=.5, egim=0., tur=6):
    """gövde ya da bacak çevresinde yol: dışarıdan merkeze ışın. Açı 0 = ön (-y), 90 = +x"""
    kap = a1 - a0 >= 359; A = np.linspace(a0, a1, n, endpoint=not kap) * D2; m = np.array([merkez[0], merkez[1], z]); P, N = [], []
    for t in A:
        d = np.array([math.sin(t), -math.cos(t), 0]); zz = z + egim * d[0]; p, nn = yz.isin(np.array([m[0], m[1], zz]) + d * r, -d)
        if p is None: p, nn = m + d * .1, d
        P.append(p); N.append(d if nn @ d < .2 else nn)
    P, N = np.array(P), np.array(N); N[:, 2] *= .3; N = birim(N); d0 = np.linalg.norm(P[:, :2] - m[:2], axis=1)
    # dışbükey zarfa yaklaş: kayış çukurlara girmez
    d0 = ndi.maximum_filter1d(d0, 3, mode='wrap' if kap else 'nearest'); q = d0.copy()
    for _ in range(tur * 3): q = np.maximum(d0, (np.roll(q, 1) + np.roll(q, -1)) / 2 * 1.0 if kap else np.r_[q[0], (q[:-2] + q[2:]) / 2, q[-1]])
    D = birim(np.c_[P[:, :2] - m[:2], np.zeros(len(P))]); P = np.c_[m[:2] + D[:, :2] * (q + pay)[:, None], P[:, 2]]; return yum1(P, 2, kap, .4), birim(yum1(N, 6, kap)), kap
def toka(ad, w=.045, h=.038, d=.010, tur=0):
    """plastik yan bas-aç toka"""
    a = kutu(ad + 'a', w * .62, d, h, .0025, 3, (1, 1, 1), (w * .12, 0, 0)); b = kutu(ad + 'b', w * .34, d * .7, h * .78, .002, 2, (1, 1, 1), (-w * .34, 0, 0)); c = kutu(ad + 'c', w * .30, d * .55, h * 1.12, .002, 2, (1, 1, 1), (-w * .06, 0, 0)); return birlestir([a, b, c], ad)
def yelekKur(gy, gov=None):
    """gy: gömlek yüzeyi. Dönen: {malzeme: [nesneler]}"""
    P = {'kordura': [], 'dokuma': [], 'plastik': [], 'cirt': [], 'metal': [], 'sarjor': [], 'arma': [], 'lastik': [], 'fermuar': []}
    F = Panel(gy, -1, 1.245, .24, .30); B = Panel(gy, 1, 1.255, .24, .30); dis = plakaDis(.285, .335, .175, .09, .024); yk = lambda o, q: (F if q else B)
    for pn, q in ((F, 1), (B, 0)):
        o = yastik('plaka%d' % q, dis, .030, .009, 3, .016, .004); burus(pn.bük(o, 0, 0), .0016, .07, 3 + q); P['kordura'].append(o)
        # kenar biyesi
        e = np.array(dis) * [.985, .987]; e = esit(e, 110, True); X, N = pn.nok(e[:, 0], e[:, 1], .0335); t = kayis('biye%d' % q, X, N, .011, .0016, True); P['dokuma'].append(t)
    # ön alt taşıyıcı ve üçlü şarjör gözü
    o = yastik('on_alt', yuvarlakDikdortgen(.272, .150, .012), .005, .002, 2, .02); F.bük(o, 0, -.083, .034); P['kordura'].append(o)
    for i, x in enumerate((-.084, 0, .084)):
        g, k = sarjorGoz('goz%d' % i); burus(incelt(g, .014), .0012, .04, i); [F.bük(q, x, -.083, .038) for q in [g] + k]; P['kordura'].append(g); P['dokuma'] += k
        s = sarjor('sarj%d' % i); a = noktalar(s); a[:, 1] -= .017; a[:, 2] -= .075; noktaYaz(s, a); F.bük(s, x, -.045 + .004 * (i % 2), .038); P['sarjor'].append(s)
        l = np.stack([np.linspace(-.036, .036, 15), -(.021 + .019 * (1 - np.abs(np.linspace(-1, 1, 15)) ** 4)), np.full(15, .0)], 1); u = boru('lastik%d' % i, l, .0022, 6); F.bük(u, x, .004, .035); P['lastik'].append(u)
    # göğüs: idari göz, cırt alanı, arma
    o = yastik('idari', yuvarlakDikdortgen(.165, .092, .010), .020, .006, 3, .014, .003); burus(o, .001, .04, 9); F.bük(o, 0, .072, .033); P['kordura'].append(o)
    o = yastik('idari_kapak', yuvarlakDikdortgen(.168, .040, .006), .004, .0015, 2, .016); F.bük(o, 0, .101, .0545); P['kordura'].append(o); o = yastik('cirt_on', yuvarlakDikdortgen(.150, .036, .003), .0016, .0006, 1, .016); F.bük(o, 0, .060, .0565); P['cirt'].append(o); o = yastik('arma_on', yuvarlakDikdortgen(.120, .030, .003), .0018, .0006, 1, .012); F.bük(o, 0, .060, .0580); P['arma'].append(o)
    # sırt: molle, çanta, tutamak
    m = molle('mol_s', .235, 5, .0508, bas=-.125); B.bük(m, 0, 0, .0345); P['dokuma'].append(m); o = kutu('canta', .225, .070, .255, .026, 5, (1, 1, 1), (0, -.035, 0)); incelt(o, .016); a = noktalar(o); q = np.clip(-a[:, 1] / .07, 0, 1); a[:, 1] -= .012 * q * np.cos(a[:, 0] / .1125 * 1.4) * np.cos((a[:, 2] + .02) / .1275 * 1.3); noktaYaz(o, a); burus(o, .0028, .07, 21); B.bük(o, 0, -.012, .036); P['kordura'].append(o)
    o = kutu('canta_goz', .185, .030, .110, .012, 4, (1, 1, 1), (0, -.015, 0)); incelt(o, .014); a = noktalar(o); a[:, 1] -= .006 * np.clip(-a[:, 1] / .03, 0, 1) * np.cos(a[:, 0] / .0925 * 1.4); noktaYaz(o, a); burus(o, .002, .05, 22); B.bük(o, 0, -.075, .114); P['kordura'].append(o); m = molle('mol_c', .16, 2, .042, .022, bas=.018); B.bük(m, 0, 0, .1195); P['dokuma'].append(m)
    for x in (-.075, .075):
        z = np.linspace(-.138, .112, 21); y = -np.interp(z, [-.138, -.125, -.02, .10, .112], [.004, .150, .150, .082, .004]); zc = np.linspace(-.14, .115, 25)
        def yy(z): return -(.040 + .062 * np.clip(1 - ((z + .012) / .1275) ** 6, 0, 1) ** .5 + .008)
        p = np.stack([np.full(25, x), np.array([yy(q) for q in zc]), zc], 1); 
    p = np.stack([np.linspace(-.045, .045, 17), -.036 - .020 * np.sin(np.linspace(0, np.pi, 17)) ** .8, np.full(17, .150)], 1); o = kayis('tutamak', p, np.tile([0, -1., 0], (17, 1)), .026, .004); B.bük(o, 0, 0, 0.); P['dokuma'].append(o)
    # omuz kayışları
    for s in (-1, 1):
        a, _ = F.nok(np.array([s * .072]), np.array([.150]), .020); b, _ = B.nok(np.array([s * .076]), np.array([.150]), .020); yol = [a[0]]
        for t in np.linspace(.12, .88, 13):
            x = s * (.076 + .026 * math.sin(math.pi * t)); y = a[0][1] * (1 - t) + b[0][1] * t; q, n = gy.isin((x, y, 1.75), (0, 0, -1)); yol.append(q + n * .004 if q is not None else a[0] * (1 - t) + b[0] * t)
        yol.append(b[0]); yol = np.array(yol); yol[:, 2] = np.maximum(yol[:, 2], np.interp(yol[:, 1], [yol[0, 1], yol[0, 1] + .03, yol[-1, 1] - .03, yol[-1, 1]], [0, 0, 0, 0])); yol = egri(yum1(yol, 3), 44); T = tegetler(yol); yan = np.tile([1., 0, 0], (44, 1)); N = birim(np.cross(yan, T)); N *= np.sign(N[:, 2:3] + .3 * np.abs(N[:, 1:2]) * 0 + 1e-6); N[0] = N[1]; N[-1] = N[-2]; o = kayis('omuz%d' % s, yol, N, np.interp(np.linspace(0, 1, 44), [0, .15, .3, .7, .85, 1], [.044, .050, .060, .060, .050, .044]), .012, seg=4); burus(o, .001, .05, 30 + s); P['kordura'].append(o); k = kayis('omuzs%d' % s, yol + N * .012, N, .026, .0018); P['dokuma'].append(k)
        i = 9 if s > 0 else 10; tk = toka('tok%d' % s, .040, .034, .009); R = np.stack([yan[i], -N[i], np.cross(yan[i], -N[i])], 1) @ np.array([[0, 0, 1.], [0, 1, 0], [-1, 0, 0]]).T; tasi(tk, yol[i] + N[i] * .0165, R); P['plastik'].append(tk)
    # yan kuşak
    for s in (-1, 1):
        a0, a1 = (52, 128) if s > 0 else (232, 308); p, n, _ = cevre(gov or gy, 1.165, (0, .01), 40, a0, a1, .004, .45); f0, _ = F.nok(np.array([s * .138]), np.array([-.08]), .012); b0, _ = B.nok(np.array([s * .138]), np.array([-.09]), .012); q = np.concatenate([f0, p, b0]) if s > 0 else np.concatenate([b0, p, f0]); q[:, 2] = 1.165; q = egri(yum1(q, 3)[::3], 46); T = tegetler(q); N = birim(np.cross(T, [0, 0, 1.])); N *= np.sign((N * (q - [0, .01, 1.165])).sum(1))[:, None]
        o = kayis('kusak%d' % s, q, N, .150, .008, seg=10); burus(o, .0015, .06, 40 + s); P['kordura'].append(o)
        for j, dz in enumerate((-.051, 0, .051)):
            f = (np.arange(len(q) * 3) % 6) / 6; q3 = esit(q, len(q) * 3); T3 = tegetler(q3); N3 = birim(np.cross(T3, [0, 0, 1.])); N3 *= np.sign((N3 * (q3 - [0, .01, 1.165])).sum(1))[:, None]; P['dokuma'].append(kayis('kmol%d%d' % (s, j), (q3 + N3 * (.0082 + .0014 * np.sin(np.pi * f) ** .7)[:, None] + [0, 0, dz])[2:-2], N3[2:-2], .0254, .0014, seg=2))
        # yan göz: sol telsiz, sağ sıhhi çanta
        i = 24 if s > 0 else 22; R = np.stack([T[i], -N[i], np.array([0, 0, 1.])], 1)
        if s > 0:
            g = kutu('telsizgoz', .062, .036, .115, .008, 3, (1, 1, 1), (0, -.018, 0)); incelt(g, .014); burus(g, .001, .04, 50); t = kutu('telsiz', .052, .028, .135, .005, 3, (1, 1, 1), (0, -.018, .028)); d1 = kutu('telsizdugme', .012, .012, .014, .003, 2, (1, 1, 1), (.014, -.018, .101)); an = boru('anten', np.stack([np.full(12, -.014), np.full(12, -.018) + np.linspace(0, .012, 12) ** 1.0, np.linspace(.094, .30, 12)], 1), np.linspace(.0045, .0026, 12), 8); k = kayis('telsizk', np.stack([np.linspace(-.031, .031, 11), np.full(11, -.0375), np.full(11, .025)], 1), np.tile([0, -1., 0], (11, 1)), .02, .0016)
            for z_, l in ((g, 'kordura'), (t, 'plastik'), (d1, 'plastik'), (an, 'lastik'), (k, 'dokuma')): tasi(z_, q[i] + N[i] * .0105 + [0, 0, .012], R); P[l].append(z_)
        else:
            g = kutu('sihhi', .115, .050, .125, .016, 4, (1, 1, 1), (0, -.025, 0)); incelt(g, .014); burus(g, .0018, .05, 51); k = kayis('sihhik', np.stack([np.zeros(15), -.0515 - .002 * np.sin(np.linspace(0, np.pi, 15)), np.linspace(-.058, .058, 15)], 1), np.tile([0, -1., 0], (15, 1)), .025, .0016); c = yastik('sihhia', yuvarlakDikdortgen(.034, .034, .004), .0016, .0005, 1, .012); a = noktalar(c); a[:, 1] -= .0535; noktaYaz(c, a)
            for z_, l in ((g, 'kordura'), (k, 'dokuma'), (c, 'arma')): tasi(z_, q[i] + N[i] * .0105, R); P[l].append(z_)
    return P, F, B

def govdeYuzey(o, v):
    """kollar hariç gövde yüzeyi"""
    k = kopya(o, 'gecici'); x = noktalar(k).astype(float); c = kolMu(v, x) > .35; bm = bmesh.new(); bm.from_mesh(k.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[q for q in bm.verts if c[q.index]], context='VERTS'); bm.to_mesh(k.data); bm.free(); y = Yuzey(k); bpy.data.objects.remove(k); return y
def yereDik(p, n, ust=(0, 0, 1)):
    """yüzey normaline göre dönüş: parçanın -y'si dışa, z'si yukarı"""
    y = -birim(n); x = birim(np.cross(y, ust)); z = np.cross(x, y); return np.stack([x, y, z], 1)
def bacaklar(p):
    """pantolonu sol ve sağ bacak yüzeyine ayırır; bir bacağın parçası ötekine hiç değmez"""
    r = {}
    for s in (-1, 1):
        k = kopya(p, 'gecici'); bm = bmesh.new(); bm.from_mesh(k.data); bmesh.ops.delete(bm, geom=[q for q in bm.verts if q.co.x * s < .012], context='VERTS'); bm.to_mesh(k.data); bm.free(); r[s] = Yuzey(k); bpy.data.objects.remove(k)
    return r
def kemerKur(yz, pz, dz, bacak):
    """yz: bel yüzeyi, pz: pantolon yüzeyi. dz: diz yüksekliği. Kemer, gözler, kılıf, dizlikler"""
    P = {'kordura': [], 'dokuma': [], 'plastik': [], 'metal': [], 'sarjor': [], 'lastik': [], 'kydex': [], 'tabanca': [], 'dizlik': []}
    z0 = 1.000; p, n, _ = cevre(yz, z0, (0, .01), 96, 0, 360, .006, .4); n[:, 2] = 0; n = birim(n); o = kayis('kemer', p, n, .056, .007, True, seg=5); burus(o, .0008, .06, 60); P['kordura'].append(o); o = kayis('kemer2', p + n * .007, n, .038, .0022, True); P['dokuma'].append(o)
    def yer(a, d=.0095, dz_=0.):
        i = int(round(a / 360 * 96)) % 96; q = p[i] + n[i] * d; return np.array([q[0], q[1], z0 + dz_]), yereDik(q, n[i])
    # toka
    t, R = yer(0, .0095); a = kutu('tokaA', .046, .008, .044, .003, 3); b = kutu('tokaB', .030, .011, .050, .003, 3, (1, 1, 1), (.030, 0, 0)); c = kutu('tokaC', .030, .011, .050, .003, 3, (1, 1, 1), (-.030, 0, 0)); [tasi(q, t, R) for q in (a, b, c)]; P['metal'] += [a, b, c]
    # tabanca şarjörleri (sol ön)
    for j, ac_ in enumerate((38, 54)):
        t, R = yer(ac_, .0095, -.010); g = kutu('tsg%d' % j, .046, .026, .085, .006, 3, (1, 1, 1), (0, -.013, 0)); incelt(g, .014); burus(g, .0007, .04, 61 + j); s = kutu('tss%d' % j, .034, .016, .05, .003, 2, (1, 1, 1), (0, -.013, .045)); k = kayis('tsk%d' % j, np.stack([np.full(13, 0.), np.r_[np.full(6, -.0275), np.linspace(-.0275, -.004, 7)], np.r_[np.linspace(-.035, .05, 6), np.linspace(.058, .072, 7)]], 1), np.tile([0, -1., 0], (13, 1)), .019, .0014)
        for q, l in ((g, 'kordura'), (s, 'sarjor')): tasi(q, t, R); P[l].append(q)
        bpy.data.objects.remove(k)
    # el bombası gözleri (sol arka), atık torbası, sağ arka çanta
    for j, ac_ in enumerate((92, 112)):
        t, R = yer(ac_, .0095, -.018); f = np.linspace(0, 2 * np.pi, 20, endpoint=False); H = [np.c_[np.cos(f) * r, -.030 + np.sin(f) * r, np.full(20, z)] for r, z in ((.018, -.052), (.026, -.048), (.0285, -.02), (.0285, .035), (.0265, .045), (.0265, .046))]; g = loft('bmg%d' % j, np.array(H)); incelt(g, .014); burus(g, .001, .04, 65 + j); H = [np.c_[np.cos(f) * r, -.030 + np.sin(f) * r, np.full(20, z)] for r, z in ((.024, .03), (.024, .062), (.021, .068), (.012, .070), (.012, .086), (.010, .088))]; b = loft('bmb%d' % j, np.array(H)); m = kutu('bmm%d' % j, .012, .005, .06, .0015, 2, (1, 1, 1), (.0, -.052, .062)); k = kayis('bmk%d' % j, np.stack([np.zeros(17), -.030 - .031 * np.cos(np.linspace(-1.9, 1.9, 17)), .055 + .020 * np.cos(np.linspace(-1.9, 1.9, 17)) * 0 + .034 * np.sin(np.linspace(-1.9, 1.9, 17)) * 0], 1), np.tile([0, -1., 0], (17, 1)), .012, .0015); bpy.data.objects.remove(k)
        for q, l in ((g, 'kordura'), (b, 'sarjor'), (m, 'metal')): tasi(q, t, R); P[l].append(q)
    t, R = yer(150, .0095, -.075); g = kutu('atik', .150, .045, .185, .018, 4, (1, 1, 1), (0, -.0225, 0)); incelt(g, .014); a = noktalar(g); u = np.clip(.5 - a[:, 2] / .185, 0, 1); a[:, 1] *= .55 + .75 * u; a[:, 0] *= .92 + .12 * u; noktaYaz(g, a); burus(g, .004, .06, 70); tasi(g, t, R); P['kordura'].append(g); k = kayis('atikk', np.stack([np.linspace(-.066, .066, 13), np.full(13, -.030), np.full(13, .078)], 1), np.tile([0, -1., 0], (13, 1)), .016, .0016); tasi(k, t, R); P['dokuma'].append(k)
    t, R = yer(212, .0095, -.022); g = kutu('arkagoz', .130, .052, .100, .014, 4, (1, 1, 1), (0, -.026, 0)); incelt(g, .014); burus(g, .002, .05, 71); tasi(g, t, R); P['kordura'].append(g); f = yastik('arkakapak', yuvarlakDikdortgen(.134, .045, .008), .004, .0015, 2, .014); a = noktalar(f); a[:, 1] -= .0525; a[:, 2] += .030; noktaYaz(f, a); tasi(f, t, R); P['kordura'].append(f)
    # sağ kalça kılıfı
    q, nn = pz.isin((-.6, -.015, .835), (1, .0, 0)); nn = birim(np.array([-1., -.18, .02])); R = yereDik(q, nn); m = q + nn * .010
    s = yastik('kilifp', yuvarlakDikdortgen(.085, .16, .020), .006, .002, 2, .02); tasi(s, m, R); P['kydex'].append(s); H = []
    for z, w, d, y in ((-.120, .030, .024, -.024), (-.112, .036, .029, -.024), (-.04, .040, .031, -.024), (.02, .046, .032, -.024), (.055, .062, .034, -.024), (.062, .064, .034, -.024)): H.append(np.c_[yuvarlakDikdortgen(w, d, .007, 4)[:, 0] - (.0 if z < .04 else .006), yuvarlakDikdortgen(w, d, .007, 4)[:, 1] + y, np.full(20, z)])
    h = loft('kilif', np.array(H)); tasi(h, m, R); P['kydex'].append(h); k = kutu('kilifkol', .046, .007, .135, .003, 3, (1, 1, 1), (.004, .001, .115)); tasi(k, m, R); P['kydex'].append(k)
    gr = [np.c_[yuvarlakDikdortgen(w, d, .007, 4)[:, 0] - x, yuvarlakDikdortgen(w, d, .007, 4)[:, 1] - .024, np.full(20, z)] for z, w, d, x in ((.05, .050, .026, .008), (.085, .050, .028, .020), (.125, .047, .029, .036), (.160, .050, .030, .049), (.166, .052, .030, .051))]; g = loft('kabza', np.array(gr)); tasi(g, m, R); P['tabanca'].append(g); g = kutu('surgu', .034, .024, .05, .003, 2, (1, 1, 1), (.010, -.024, .068)); tasi(g, m, R); P['tabanca'].append(g)
    for z in (.862, .775):
        ps, ns, _ = cevre(bacak[-1], z, (-.128, -.005), 56, 0, 360, .0012, .22); a = noktalar(P['kydex'][0]); P['dokuma'].append(kayis('bkay%d' % int(z * 1000), ps, ns, .034, .0024, True)); i = 12; tk = toka('bt%d' % int(z * 1000), .046, .036, .009); tasi(tk, ps[i] + ns[i] * .006, yereDik(ps[i], ns[i])); P['plastik'].append(tk)
    # dizlikler
    for s_ in (-1, 1):
        mx = s_ * .150; mz = dz; X, Z = np.meshgrid(np.linspace(-1, 1, 21), np.linspace(-1, 1, 25)); r = (np.abs(X) ** 3.2 + np.abs(Z) ** 3.2) ** (1 / 3.2); GA = 1.02; ang = X * GA + s_ * .10; zz = mz + Z * .105; H0 = []
        yo = []
        for i in range(25):
            for j in range(21): d = np.array([math.sin(ang[i, j]), -math.cos(ang[i, j]), 0]); q, nn = bacak[s_].isin(np.array([mx, -.02, zz[i, j]]) + d * .25, -d); yo.append(np.linalg.norm((q - [mx, -.02, zz[i, j]])[:2]) if q is not None else np.nan)
        yo = np.array(yo).reshape(25, 21); yo = np.where(np.isnan(yo), np.nanmedian(yo), yo); yo = ndi.gaussian_filter(np.maximum(yo, ndi.maximum_filter(yo, 5) - .003), 2.2) + .003
        def kabuk(ad, olc, pay, kal, kub, mal_, ic=1.0):
            V = []; k = np.clip(r, 0, 1.6); D = np.stack([np.sin(ang * olc[0]), -np.cos(ang * olc[0]), 0 * ang], -1)
            for yuz_ in (0, 1):
                kab = pay + yuz_ * kal * np.clip((1 - np.clip(np.maximum(np.abs(X), np.abs(Z)), 0, 1) ** 10), .15, 1) + yuz_ * kub * np.clip(1 - (X ** 2 + Z ** 2) / 1.2, 0, 1); R_ = yo + kab; V.append(np.stack([mx + D[..., 0] * R_, -.02 + D[..., 1] * R_, mz + Z * .105 * olc[1]], -1))
            # köşeleri yuvarlat: kare ızgarayı süper elipse sık
            f, W = [], np.concatenate([V[0].reshape(-1, 3), V[1].reshape(-1, 3)]); n0 = 25 * 21
            for i in range(24):
                for j in range(20): a = i * 21 + j; f.append([a, a + 21, a + 22, a + 1]); f.append([n0 + a, n0 + a + 1, n0 + a + 22, n0 + a + 21])
            kenar = [j for j in range(21)] + [i * 21 + 20 for i in range(1, 25)] + [24 * 21 + j for j in range(19, -1, -1)] + [i * 21 for i in range(23, 0, -1)]
            for a, b in zip(kenar, kenar[1:] + kenar[:1]): f.append([a, b, n0 + b, n0 + a])
            o = nesne(ad, W, f); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
        # ızgarayı daireye yakın sıkıştır
        t_ = np.sqrt(np.clip(1 - .32 * Z ** 4, 0, 1)); u_ = np.sqrt(np.clip(1 - .30 * X ** 4, 0, 1)); X0, Z0 = X.copy(), Z.copy(); X, Z = X0 * t_, Z0 * u_; ang = X * GA + s_ * .10
        P['kordura'].append(burus(kabuk('dizp%d' % s_, (1., 1.), .001, .008, .0, 'k'), .0008, .04, 80)); X, Z = X * .80, Z * .84; ang = X * GA + s_ * .10; P['dizlik'].append(kabuk('dizk%d' % s_, (1., 1.), .008, .006, .012, 'd'))
        for dzz in (.068, -.066):
            ps, ns, _ = cevre(bacak[s_], mz + dzz, (mx, -.015 if dzz > 0 else -.005), 48, 0, 360, .0012, .2); P['dokuma'].append(kayis('dkay%d%d' % (s_, dzz > 0), ps, ns, .026, .0022, True))
    return P

def yama(ad, yz, eks, yon, kal=.004, kub=0., yum_=1.6, pay=.0015, us=6., burusuk=.0, tohum=1, r=.3):
    """gövdeye oturan parça (cep, kapak): eks (m,n,3) eksen noktaları, yon (m,n,3) dışa yönler. Kenarları incelir, ortası şişer"""
    m, n = eks.shape[:2]; R = np.full((m, n), np.nan)
    for i in range(m):
        for j in range(n):
            q, _ = yz.isin(eks[i, j] + yon[i, j] * r, -yon[i, j], r * 1.2)
            if q is not None: R[i, j] = np.linalg.norm(q - eks[i, j])
    R = np.where(np.isnan(R), np.nanmedian(R), R); R = ndi.gaussian_filter(np.maximum(R, ndi.maximum_filter(R, 3) - .002), yum_, mode='nearest') + pay; u, w = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m)); t = np.maximum(np.abs(u), np.abs(w)); ic = np.clip(1 - np.abs(u) ** 2.4, 0, 1) * np.clip(1 - np.abs(w) ** 2.4, 0, 1); A = eks + yon * (R - .004)[..., None]; B = eks + yon * (R + kal + kub * ic ** .6)[..., None]
    if burusuk: B = B + yon * (gurultu(B.reshape(-1, 3).astype(float), .035, 3, tohum).reshape(m, n) * burusuk * (.35 + .65 * (t < .98)))[..., None]
    V = np.concatenate([B.reshape(-1, 3), A.reshape(-1, 3)]); F = []; N0 = m * n; duz = np.sign(((np.cross(B[0, 1] - B[0, 0], B[1, 0] - B[0, 0])) * yon[0, 0]).sum())
    for i in range(m - 1):
        for j in range(n - 1): a = i * n + j; F.append([a, a + 1, a + n + 1, a + n] if duz > 0 else [a, a + n, a + n + 1, a + 1])
    k = [j for j in range(n)] + [i * n + n - 1 for i in range(1, m)] + [(m - 1) * n + j for j in range(n - 2, -1, -1)] + [i * n for i in range(m - 2, 0, -1)]
    for a, b in zip(k, k[1:] + k[:1]): F.append([a, N0 + a, N0 + b, b] if duz > 0 else [a, b, N0 + b, N0 + a])
    o = nesne(ad, V, F); o.data.uv_layers.new(name='yer'); lv = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', lv); U = np.stack([np.cumsum(np.r_[0, np.linalg.norm(np.diff(B[m // 2], axis=0), axis=1)]), ], 1); X = np.tile(U[:, 0] - U[-1, 0] / 2, (m, 1)); yy = np.cumsum(np.r_[0, np.linalg.norm(np.diff(B[:, n // 2], axis=0), axis=1)]); Y = np.tile((yy - yy[-1] / 2)[:, None], (1, n)); Q = np.concatenate([np.stack([X, Y], -1).reshape(-1, 2)] * 2); o.data.uv_layers['yer'].uv.foreach_set('vector', Q[lv].astype(np.float32).ravel()); kn = []
    bm = bmesh.new(); bm.from_mesh(o.data); bm.edges.ensure_lookup_table(); es = [e for e in bm.edges if e.verts[0].index < N0 and e.verts[1].index < N0 and len(e.link_faces) == 2 and any(max(q.index for q in f.verts) >= N0 for f in e.link_faces)]; bmesh.ops.bevel(bm, geom=es, offset=min(.0022, kal * .45), segments=2, affect='EDGES', profile=.6); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); return o
def bacakYama(ad, bacak, s, aci0, en, z0, h, **k):
    """bacağın dış yanına parça: aci0 derece (0 ön, 90 dış yan)"""
    m, n = max(6, int(h / .011)), max(6, int(en / .011)); a = np.linspace(-.5, .5, n) * en / .092 + aci0 * D2; z = np.linspace(z0 - h / 2, z0 + h / 2, m); A, Z = np.meshgrid(a, z); ex = np.interp(Z, [.072, .511, .939], [.196, .150, .105]); ey = np.interp(Z, [.072, .511, .75, .939], [-.012, -.022, -.004, .006]); return yama(ad, bacak[s], np.stack([s * ex, ey, Z], -1), np.stack([s * np.sin(A), -np.cos(A), 0 * A], -1), **k)
def kolYama(ad, yz, s, aci0, en, t0, h, **k):
    """üst kolun dışına parça: t0 omuzdan uzaklık (m)"""
    a, b = KOL[0], KOL[1]; d = birim(b - a); dis = birim(np.array([1., 0, .35]) - d * (np.array([1., 0, .35]) @ d)); on = np.cross(d, dis); on = on if on[1] < 0 else -on; m, n = max(6, int(h / .010)), max(6, int(en / .010)); A, T = np.meshgrid(np.linspace(-.5, .5, n) * en / .062 + aci0 * D2, np.linspace(t0 + h / 2, t0 - h / 2, m)); E = a + d * T[..., None]; Y = dis * np.cos(A)[..., None] + on * np.sin(A)[..., None]; M = np.array([s, 1, 1]); return yama(ad, yz, E * M, Y * M, **k)
def cepler(P, bacak, gy):
    """pantolon yan cepleri, kol cepleri ve armalar"""
    for s in (-1, 1):
        P['kumas'].append(bacakYama('cep%d' % s, bacak, s, 84, .155, .672, .165, kal=.005, kub=.012, burusuk=.0022, tohum=5 + s)); P['kumas'].append(bacakYama('cepk%d' % s, bacak, s, 84, .165, .748, .052, kal=.017, kub=.002, burusuk=.0008, tohum=8 + s))
        for q in (-.042, .042): P['cirt' if 0 else 'dokuma'].append(bacakYama('cepc%d%d' % (s, q > 0), bacak, s, 84 + math.degrees(q / .092), .022, .727, .030, kal=.0215, kub=0))
    return P
def kolParca(gy):
    P = {'kumas': [], 'cirt': [], 'arma': [], 'fermuar': []}
    for s in (-1, 1): P['kumas'].append(kolYama('kolcep%d' % s, gy, s, 4, .105, .118, .130, kal=.0035, kub=.004, burusuk=.0012, tohum=12 + s)); P['cirt'].append(kolYama('kolcirt%d' % s, gy, s, 4, .080, .110, .082, kal=.0082, kub=.0006)); P['arma'].append(kolYama('kolarma%d' % s, gy, s, 4, .066, .110, .066, kal=.0100, kub=.0006))
    return P
