# Donatı: eşyaların ve bitkilerin haritadaki yeri. Siper olan sandıklar eski haritada denenmiş yerlerde durur
import pickle
from bitki import *
from tashan import Y1, Y2, CINAR
_C = None
def cevre():
    """duvarların açıklıkları ve yükseklikleri (han ve sokak kurulurken yazılır)"""
    global _C
    if _C is None:
        _C = dict(delik=[], cepheler=[])
        for a in ('han', 'sokak'): q = pickle.load(open(f'/tmp/C_{a}.pkl', 'rb')); _C['delik'] += q['delik']; _C['cepheler'] += q['cepheler']
    return _C
def acik(c, pay=.12):
    """c çerçevesinin duvarındaki kapı ve pencereler"""
    P = []
    for o, a, n, q in cevre()['delik']:
        if n @ c.n < .99 or abs((o - c.o) @ c.n) > .25: continue
        w = o + q[:, :1] * a + q[:, 1:2] * YUK; P.append(Polygon(np.c_[(w - c.o) @ c.a, (w - c.o) @ c.b]).buffer(0))
    return unary_union(P).buffer(pay) if P else Polygon()
def kapilar():
    """kapı açıklıkları: (çerçeve, orta s, en, tepe)"""
    K = []
    for o, a, n, q in cevre()['delik']:
        w = np.ptp(q[:, 0]); h = q[:, 1].max()
        if q[:, 1].min() < .06 and .95 <= w <= 1.4 and 1.8 < h < 3.0: K.append((Cerceve(o, a), (q[:, 0].min() + q[:, 0].max()) / 2, w, h))
    return K
def kapiBul(x, z): return min(kapilar(), key=lambda k: np.hypot(*(k[0].nok([k[1], 0, 0])[[0, 2]] - [x, z])))
def cz(p0, p1, y=0.): return cephe(p0, p1, y)
def sandiklar(S, L, y):
    """(x, z, boy[, üstteki boy]) listesi; boya ve tahta türü değişir"""
    M = ['tahta', 'ahsap2', 'tahta', 'yesil', 'tahta', 'mavi']
    for i, q in enumerate(L):
        x, z, b = q[:3]; m = M[S.r.integers(len(M))]; o, h = sandik(S, x, z, y, b, don=S.r.uniform(-7, 7), mal=m)
        if len(q) > 3: sandik(S, x + S.r.uniform(-.06, .06), z + S.r.uniform(-.06, .06), y + h, q[3], don=S.r.uniform(-24, 24), mal=M[S.r.integers(len(M))])
def fici(S, x, z, y, tur='wine_barrel_01'): b = dict(wine_barrel_01=(.70, .87, .70), Barrel_01=(.56, .88, .56))[tur]; nesne(S, tur, x, y, z, S.r.uniform(0, 360), 1.15 if tur == 'wine_barrel_01' else 1.05, b, 'ahsap' if tur == 'wine_barrel_01' else 'metal')
def alcakDuvar(S, x0, x1, z0, z1, y, h=1.15):
    """tek tek yontulmuş taşlardan alçak duvar, üstü kapaklı"""
    c = Cerceve([x0, y, z1], [1, 0, 0]); L, D = x1 - x0, z1 - z0; n = 3; hh = (h - .14) / n; lo, hi = [], []
    for i in range(n):
        x = 0.; ilk = True
        while x < L - 1e-6:
            w = S.r.uniform(.45, .85) * (.6 if ilk and i % 2 else 1); w = L - x if L - x - w < .3 else w; ilk = False; lo.append([x + .004, i * hh + (.004 if i else -.05), -D]); hi.append([x + w - .004, (i + 1) * hh - .004, 0]); x += w
    kutular(S, 'kesme', c, lo, hi, .014, (), ton=ton_(S, len(lo), .12)); kutu(S, 'harc', c, .01, L - .01, 0, h - .14, -D + .012, -.012, .002, ('alt', 'ust')); X = np.linspace(-.05, L + .05, 5); kutular(S, 'tas', c, [[a + .003, h - .14, -D - .05] for a in X[:-1]], [[b - .003, h, .05] for b in X[1:]], .022, (), ton=ton_(S, 4)); S.engel(c, (0, 0, -D), (L, h, 0))
def kapiSaksi(S, x, z, tur='begonvil', iki=True, r=.23, h=.36, boy=.55):
    """kapının iki yanına saksı"""
    c, s, w, t = kapiBul(x, z)
    for e in (-1, 1) if iki else (1,): p = c.nok([s + e * (w / 2 + .62), 0, .34]); saksiBitki(S, p[0], p[2], p[1], r * S.r.uniform(.9, 1.1), h * S.r.uniform(.85, 1.1), tur, boy)
def begonvil(S, c, s, w, t, sol=True, gen=1.6, yuk=1.7, L=None):
    """kapı kemerinin üstüne dolanan begonvil: gövdesi kapının yanından çıkar"""
    e = -1 if sol else 1; k = s + e * (w / 2 + .50); f = np.linspace(0, np.pi, 12); ust = np.c_[s + np.cos(f) * (w / 2 + gen), t + .45 + np.sin(f) * yuk]; alt = np.c_[s + np.cos(f[::-1]) * (w / 2 + .55), t - .35 + np.sin(f[::-1]) * .85]; p = Polygon(np.r_[ust, alt]).buffer(0); p = p.union(Polygon([(k - .35, t - 1.0), (k + .22, t - 1.0), (k + .3, t + .3), (k - .7, t + .3)])).difference(acik(c, .05)); p = p.intersection(box(.1, .2, (L or 99) - .1, 20)); sarmasik(S, c, p, (k, 0), 'begonvil', ara=.20, boy=.55, kat=3, egik=.8, sap=6, kalin=.032)
def dalga(S, a, b, y0, y1, taban=0., tepe=None, n=14, pay=.5):
    """kenarı düzensiz sarmaşık alanı (s,h): a-b arası, y0'dan y1'e"""
    x = np.linspace(a, b, n); u = (x - a) / (b - a); r = S.r; ust = y0 + (y1 - y0) * (np.sin(np.pi * u) ** .7) * (1 - .25 * r.random(n)); alt = np.full(n, taban) + (0 if tepe is None else 1) * r.random(n) * pay; return Polygon(np.r_[np.c_[x, ust], np.c_[x, alt][::-1]]).buffer(0)
def sarkit(S, c, a, b, ust, boy, kok=None, ara=.24):
    """dam kenarından ya da korkuluktan aşağı sarkan sarmaşık"""
    n = max(6, int((b - a) / .35)); x = np.linspace(a, b, n); u = (x - a) / (b - a); alt = ust - boy * (.35 + .65 * S.r.random(n)) * (np.sin(np.pi * np.clip(u * .9 + .05, 0, 1)) ** .5); p = Polygon(np.r_[np.c_[x, np.full(n, ust)], np.c_[x, alt][::-1]]).buffer(0).difference(acik(c)); r = S.r
    for w in parca(p):
        Q = serp(w, ara, r); m = len(Q)
        if not m: continue
        y = birim(np.c_[r.normal(0, .35, m), -np.ones(m)]); b_ = .60 * r.uniform(.7, 1.2, m); e = r.uniform(.05, .35, m); D3 = c.yon(np.c_[r.normal(0, .3, (m, 2)) + [0, .35], np.ones(m)]); kartlar(S, 'sarmasik', c.nok(np.c_[Q - y * b_[:, None] * .4, r.uniform(.05, .14, m)]), c.yon(np.c_[y, e]), D3, b_, b_, n=birim(D3 + [0, .3, 0]), kapali=r.uniform(.5, .95, m), ruz=r.uniform(.4, .9, m), buk=.2)
def duvarDibi(S, adet=900):
    """bütün cephelerin dibine dağınık otlar; kapı önlerine değil"""
    P = []; r = S.r
    for a, b, _ in cevre()['cepheler']:
        L = float(np.hypot(b[0] - a[0], b[1] - a[1]))
        if L < 1: continue
        P.append((a, b, L))
    W = np.array([q[2] for q in P]); N = []; Y = zeminler()
    for i in r.choice(len(P), adet, p=W / W.sum()):
        a, b, L = P[i]; c, _ = cephe(a, b); s = r.uniform(.1, L - .1); q = c.nok([s, 0, r.uniform(.03, .11)])
        if r.random() < .35: q = c.nok([round(s / .8) * .8 + r.normal(0, .12), 0, r.uniform(.03, .2)]) # öbek öbek
        y = Y(q[0], q[2]); g = Y(*c.nok([s, 0, .75])[[0, 2]])
        if y is None or g is None or abs(y - g) > .30: continue # pencere denizliği, balkon değil
        k = Cerceve([c.o[0], y, c.o[2]], c.a); A = acik(k, .18)
        if not A.is_empty and A.intersects(shapely.Point((q - k.o) @ k.a, .1)): continue
        N.append([q[0], y, q[2]])
    N = np.array(N); kk = r.random(len(N)); otlar(S, N[kk < .72], .22, .02); otlar(S, N[kk >= .72], .40, .03)
def zeminler():
    """(x,z) noktasında zeminin yüksekliği (yürünen en üst yüzey, 3.7 m altı)"""
    import embreex.rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    P, T, k = [], [], 0
    for a in ('han', 'sokak'):
        for (b, m), d in pickle.load(open(f'/tmp/D_{a}.pkl', 'rb')).items():
            if m in ('parke', 'arnavut', 'mermer', 'tas', 'harc') and b != 'dam': P.append(d['p']); T.append(d['t'] + k); k += len(d['p'])
    s = rs.EmbreeScene(); TriangleMesh(s, np.concatenate(P).astype('f4'), np.concatenate(T).astype('i4'))
    def y(x, z, ust=4.2):
        t = s.run(np.array([[x, ust, z]], 'f4'), np.array([[0, -1, 0]], 'f4'), query='DISTANCE')[0]; return None if t > 1e5 else float(ust - t)
    return y
def yaprakDok(S, x, z, y, R, n):
    """ağaç altına dökülmüş yapraklar"""
    r = S.r; f = r.uniform(0, 2 * np.pi, n); q = R * np.sqrt(r.random(n)); K = np.c_[x + np.cos(f) * q, np.full(n, y + .012), z + np.sin(f) * q]; k = (np.hypot(K[:, 0] - x, K[:, 2] - z) > 2.05); K = K[k]; g = r.uniform(0, 2 * np.pi, len(K)); kartlar(S, 'cinar', K, np.c_[np.cos(g), r.uniform(.02, .08, len(K)), np.sin(g)], np.tile([0., 1, 0], (len(K), 1)), r.uniform(.12, .24, len(K)), r.uniform(.12, .24, len(K)), kapali=.9, ruz=.0, buk=.05, bol=1, ton=.02)
# ---- bölgeler ----
def meydan(S):
    S.bolge = 'e_meydan'; y = Y1; x, z = CINAR; print('   çınar', agac(S, x, z, y + .38)); yaprakDok(S, x, z, y, 6.8, 90); f = S.r.uniform(0, 6.28, 26); q = S.r.uniform(.6, 1.42, 26); otlar(S, np.c_[x + np.cos(f) * q, np.full(26, y + .40), z + np.sin(f) * q], .34, .05)
    alcakDuvar(S, 66.2, 69.8, 13.7, 14.2, y); sandiklar(S, [(56.6, 5.0, 1.3), (56.4, 6.7, 1.0), (70.6, 4.9, 1.5), (69.0, 4.7, 1.1), (64.9, 8.3, 1.5, 1.1), (64.75, 9.75, 1.2)], y)
    c, s, w, t = kapiBul(59.8, 3.45); begonvil(S, c, s, w, t); kapiSaksi(S, 71, 3.2, 'begonvil'); kapiSaksi(S, 72, 14, 'sarmasik')
    c, L = cz((63.6, 15.1), (53.9, 15.1), Y1); sarkit(S, c, 6.3, 9.6, 2.65, 1.7); c, L = cz((63.6, 19.2), (63.6, 15.1), Y1); sarkit(S, c, .2, 2.6, 2.7, 1.5)
    c, L = cz((50.4, 19.35), (50.4, 3.45), Y1); sarmasik(S, c, dalga(S, .1, 2.6, 2.2, 7.2).union(dalga(S, 1.6, 4.4, 4.6, 6.8, 3.6, 1, pay=.8)).difference(acik(c)), (.8, 0), ara=.25, boy=.62)
    # Han Kahvesi: masalar, tabureler
    for x, z, d in ((51.6, 5.1, 10), (53.9, 4.95, 40)): masa(S, x, z, y); [tabure(S, x + a, z + b, y, S.r.uniform(0, 90), f'kilim{S.r.integers(1, 5)}') for a, b in ((-.62, .12), (.60, .22), (.05, .68))]
    lambaDirek(S, 53.2, 12.3, y); lambaDirek(S, 71.0, 17.4, y, don=90); bank(S, 71.4, 11.2, y, 90); nesne(S, 'metal_trash_can', 71.5, y, 9.0, -90, 1., (1.85, .91, .56), 'metal'); nesne(S, 'watering_can_metal_01', 62.9, y + .55, 10.7, 40)
def han(S):
    S.bolge = 'e_han'; y = Y1; sandiklar(S, [(9.7, 11.0, 1.5, 1.1), (11.6, 10.7, 1.2), (21.1, 22.7, 1.4), (22.8, 23.2, 1.0), (5.0, 24.7, 1.4), (11.0, 18.2, 1.2), (22.1, 11.0, 1.4)], y); fici(S, 25.1, 15.1, y); fici(S, 25.7, 15.85, y)
    for x, z, t in ((8.3, 9.5, 'begonvil'), (25.6, 9.6, 'begonvil'), (8.35, 25.6, 'sarmasik'), (13.3, 14.6, 'begonvil'), (19.1, 14.7, 'begonvil'), (13.2, 20.5, 'begonvil'), (19.2, 20.5, 'sarmasik')): saksiBitki(S, x, z, y, .30, .46, t, .72)
    for x, z in ((4.3, 13.2), (4.3, 20.4), (16.0, 5.5)): kup(S, x, z, y + .16, .95); kup(S, x + S.r.uniform(-.1, .1), z + .78, y + .16, .66)
    for z in (15.0, 17.2): masa(S, 5.0, z, y + .16); [tabure(S, 5.0 + a, z + b, y + .16, S.r.uniform(0, 90), f'kilim{S.r.integers(1, 5)}') for a, b in ((.1, -.66), (.62, .1), (-.05, .68))]
    c, L = cz((7.6, 26.4), (7.6, 8.8), Y1); [kilim(S, c, s, 6.02, 1.15, 1.75, .06, f'kilim{k}') for s, k in ((2.2, 1), (9.4, 3), (12.9, 2))]; c, L = cz((7.6, 8.8), (26.4, 8.8), Y1); [kilim(S, c, s, 6.02, 1.15, 1.75, .06, f'kilim{k}') for s, k in ((4.9, 4), (12.6, 1), (16.3, 2))]
    nesne(S, 'wooden_bucket_02', 13.2, y, 18.2, 30, 1., (.62, .35, .62)); nesne(S, 'wooden_ladder_02', 25.9, y, 21.2, -90, 1.1)
def carsi(S):
    S.bolge = 'e_carsi'; y = Y1; tezgah(S, 44.6, 17.5, y, 0, 'tente1', 'baharat'); tezgah(S, 34.3, 26.9, y, 90, 'tente2', 'kilim', 3.2); tezgah(S, 40.3, 21.1, y, 0, 'tente3', 'bakir', 3.2)
    sandiklar(S, [(46.7, 28.7, 1.5, 1.1), (45.0, 29.0, 1.0), (32.4, 15.8, 1.3)], y); fici(S, 47.4, 21.0, y); c, L = cz((48.0, 30.0), (42.0, 30.0), y); [kilim(S, c, s, 3.35, 1.1, 1.9, .10, f'kilim{k}') for s, k in ((3.0, 2),)]
    for i, (a, d) in enumerate((('brass_pot_01', 0), ('brass_vase_02', .4), ('brass_pot_01', .75))): nesne(S, a, 41.6 + d, y, 15.05 + (i % 2) * .12, S.r.uniform(0, 360), 1.3)
    for i, a in enumerate(('ceramic_vase_01', 'jug_01', 'ceramic_vase_02', 'ceramic_vase_04')): nesne(S, a, 33.4 + i * .34, y, 14.8 + (i % 2) * .14, S.r.uniform(0, 360), 1.35)
    for x, z in ((47.35, 18.2), (47.4, 19.4)): nesne(S, 'wicker_basket_02', x, y, z, S.r.uniform(0, 360), 1.35)
    kup(S, 41.0, 29.3, y, .95); kup(S, 41.75, 29.45, y, .7); kapiSaksi(S, 33, 30, 'sarmasik'); nesne(S, 'painted_wooden_bench', 31.75, y, 27.6, 90, 1.2, (1.16, .5, .5)); nesne(S, 'hand_truck', 47.3, y, 26.6, -100, 1.)
    for z in (22.0, 26.6): cuval(S, 27.6, z, y, .25, .55, f'bah{S.r.integers(1, 8)}'); cuval(S, 27.62, z + .55, y, .22, .48, f'bah{S.r.integers(1, 8)}')
def dukkan(S):
    """dükkan odası rafları: bakırlar, küpler, kilimler"""
    S.bolge = 'e_carsi'; x0, x1, z1 = 27.1, 30.6, 29.3; c, L = cz((x1 - .05, z1), (x0 + .05, z1), Y1); r = S.r
    for h in (.42, .95, 1.48, 2.0):
        x = .22
        while x < L - .2:
            t = r.random()
            if t < .55: bakir(S, c, x, h, .18, r.choice(['ibrik', 'gugum', 'tas']) if h < 1.6 else 'tas', o=r.uniform(.62, .80)); x += r.uniform(.26, .38)
            elif t < .8: q = c.nok([x, h, .18]); kup(S, q[0], q[2], q[1], r.uniform(.26, .38), engel=False); x += r.uniform(.28, .40)
            else: x = x + .30; katli(S, c, x - .02, h, .18, .52, .30, r.integers(2, 5)); x += .38
    for z, k in ((22.6, 'kilim1'), (26.9, 'kilim3')): kilim(S, cephe((x0, z + 1), (x0, z), Y1)[0], .5, 2.7, 1.2, 1.9, .03, k)
    masa(S, 29.9, 28.2, Y1); tabure(S, 29.3, 28.0, Y1, 20)
def uzun(S):
    S.bolge = 'e_uzun'; y = Y1; sandiklar(S, [(64.8, 36.0, 1.5), (64.9, 34.2, 1.2), (70.9, 26.6, 1.5, 1.1), (70.8, 24.8, 1.1)], y); fici(S, 64.25, 23.0, y); fici(S, 65.05, 22.7, y); sandiklar(S, [(71.0, 51.1, 1.3), (60.6, 58.7, 1.4), (62.35, 58.6, 1.0)], 0)
    kapiSaksi(S, 63.6, 30, 'begonvil'); c, s, w, t = kapiBul(63.6, 23); begonvil(S, c, s, w, t, False); kapiSaksi(S, 72, 22, 'sarmasik'); kapiSaksi(S, 72, 37, 'begonvil'); kapiSaksi(S, 63.6, 50, 'begonvil')
    c, L = cz((63.6, 47.6), (63.6, 40.4)); sarmasik(S, c, dalga(S, 5.7, 7.1, 3.0, 8.6, .8).difference(acik(c)), (6.6, .8), ara=.25); c, L = cz((72.0, 41.0), (72.0, 47.4)); sarkit(S, c, .2, 6.2, 8.9, 3.4)
    nesne(S, 'covered_car', 56.4, 0, 63.45, 91, 1.05, (1.75, 1.30, 4.2), 'metal'); lambaDirek(S, 65.0, 62.0, 0, don=45); nesne(S, 'metal_trash_can', 53.2, 0, 58.05, 0, 1., (1.85, .91, .56), 'metal'); nesne(S, 'utility_box_02', 71.65, 0, 58.2, -90, 1.1, (.92, 1.12, .43), 'metal'); nesne(S, 'old_tyre', 58.9, .29, 64.35, 12, 1., (.6, .16, .6), 'kumas')
def orta(S):
    S.bolge = 'e_orta'; sandiklar(S, [(41.0, 49.9, 1.2), (35.8, 54.2, 1.3)], 0); c, L = cz((34.75, 39.0), (34.85, 33.6)); sarmasik(S, c, dalga(S, 3.7, 5.3, 4.0, 8.0, 1.9).difference(acik(c)), (4.6, 1.9), ara=.25)
    c, s, w, t = kapiBul(42.1, 47); begonvil(S, c, s, w, t, True, 1.3, 1.3); kapiSaksi(S, 34.7, 48, 'begonvil'); kapiSaksi(S, 42.1, 39.2, 'sarmasik'); nesne(S, 'painted_wooden_chair_01', 41.55, 0, 45.0 - .9, -70, 1., (.43, .5, .5)); nesne(S, 'wooden_broom', 34.98, 0, 47.9, 90, 1.)
    fici(S, 41.55, 55.4, 0, 'Barrel_01'); nesne(S, 'plastic_crate_02', 35.3, 0, 52.9, 14, 1.1); nesne(S, 'plastic_crate_02', 35.3, .27, 52.9, 40, 1.1)
def asagi(S):
    S.bolge = 'e_asagi'; sandiklar(S, [(49.1, 64.6, 1.5, 1.1), (47.3, 64.8, 1.2), (27.6, 57.6, 1.4), (22.0, 59.9, 1.3)], 0); fici(S, 29.2, 57.15, 0); fici(S, 7.2, 64.0, 0); araba(S, 33.2, 62.9, 0, 4)
    c, s, w, t = kapiBul(14, 58.8); begonvil(S, c, s, w, t, True, 1.5, 1.5); kapiSaksi(S, 38, 66, 'begonvil'); kapiSaksi(S, 16, 64.7, 'sarmasik'); kapiSaksi(S, 9, 64.7, 'begonvil')
    c, L = cz((26.4, 58.8), (26.4, 56.6)); sarmasik(S, c, dalga(S, .1, 2.1, 3.4, 7.4).difference(acik(c)), (1.2, 0), ara=.25); lambaDirek(S, 45.6, 57.9, 0); lambaDirek(S, 27.6, 65.0, 0, don=0); bank(S, 41.0, 65.4, 0, 0)
    for x, z, d in ((37.6, 64.9, 0), (39.4, 64.95, 30)): masa(S, x, z, 0); [tabure(S, x + a, z + b, 0, S.r.uniform(0, 90), f'kilim{S.r.integers(1, 5)}') for a, b in ((-.6, .05), (.6, .0), (.05, -.66))]
    nesne(S, 'propane_tank', 12.6, 0, 59.25, 0, 1.); nesne(S, 'propane_tank', 13.05, 0, 59.3, 70, 1.); nesne(S, 'trashbag', 24.9, 0, 64.4, 20, 1.); nesne(S, 'trashbag', 25.5, 0, 64.3, 140, 1.1); nesne(S, 'cement_bag', 18.9, 0, 59.35, 86, 1.); nesne(S, 'cement_bag', 18.95, .17, 59.35, 95, 1.); nesne(S, 'cement_bag', 19.7, 0, 59.3, 80, 1.)
def abbara(S):
    S.bolge = 'e_abbara'; sandik(S, 6.75, 40.25, 0, 1.2, 1.05, 3, 'ahsap2'); o = yer(18.35, 0, 45.0, 0); sandik(S, 17.95, 45.05, 0, 1.05, .75, 0, 'tahta'); sandik(S, 18.75, 44.95, 0, .72, .60, 14, 'ahsap2'); fici(S, 6.65, 49.4, 0); fici(S, 11.0, 54.5, 0, 'Barrel_01'); kup(S, 6.7, 44.9, 0, .9); kup(S, 7.4, 45.1, 0, .62)
    c, L = cz((12.15, 52.5), (5.85, 52.5)); sarkit(S, c, .2, 6.1, 7.55, 3.6); c, L = cz((5.85, 47.2), (12.15, 47.2)); sarkit(S, c, 3.4, 6.1, 7.55, 2.6); kapiSaksi(S, 6, 50, 'sarmasik'); kapiSaksi(S, 12, 50, 'begonvil')
    c, L = cz((13.2, 39.15), (13.2, 27.0)); sarmasik(S, c, dalga(S, 2.9, 5.7, 3.6, 8.2).difference(acik(c)), (4.3, 0), ara=.25); y = Y1 + 3.3; Q = np.c_[S.r.uniform(13.4, 19.0, 46), np.full(46, y), S.r.uniform(28.3, 31.2, 46)]; f = S.r.uniform(0, 6.28, 46); kartlar(S, 'sarmasik', Q, np.c_[np.cos(f), S.r.uniform(-.5, .25, 46), np.sin(f)], np.tile([0., 1, 0], (46, 1)) + S.r.normal(0, .3, (46, 3)), .85, .85, n=np.tile([0., 1, 0], (46, 1)), kapali=.8, ruz=.7, buk=.25)
    kapiSaksi(S, 19.2, 37.2, 'begonvil'); nesne(S, 'wooden_bucket_01', 13.7, 0, 37.9, 20, 1.); nesne(S, 'wicker_basket_02', 18.8, Y1, 28.1, 0, 1.3)
def savunma(S):
    S.bolge = 'e_savunma'; y = Y1; sandiklar(S, [(30.0, 3.5, 1.4), (44.3, 9.8, 1.4), (42.7, 10.1, 1.0)], y); fici(S, 44.8, 3.1, y, 'Barrel_01'); fici(S, 43.9, 3.0, y, 'Barrel_01'); lambaDirek(S, 37.9, 3.0, y); kapiSaksi(S, 42, 2.4, 'begonvil'); c, L = cz((28.8, 10.95), (28.8, 2.25), y); sarmasik(S, c, dalga(S, 6.0, 8.6, 2.0, 6.2).difference(acik(c)), (8.2, 0), ara=.25)
    bank(S, 40.8, 10.35, y); nesne(S, 'standing_chalkboard_01', 33.4, y, 10.1, 165, 1., (.9, 1.5, .5)); nesne(S, 'metal_trash_can', 36.1, y, 2.85, 0, 1., (1.85, .91, .56), 'metal')
def kisa(S):
    S.bolge = 'e_kisa'; c, L = cz((48.0, 21.6), (54.0, 21.6), Y1); sarmasik(S, c, dalga(S, .1, 2.9, 3.0, 7.6).difference(acik(c)), (.9, 0), ara=.25); kapiSaksi(S, 60, 24.6, 'begonvil'); c, L = cz((60, 27.6), (54.6, 27.6), Y2); sarkit(S, c, 2.6, 5.2, 6.5, 2.4); sandik(S, 49.0, 22.4 + .3, Y1, 1.0, don=8, mal='yesil')
def duvarUstu(S):
    """klima, elektrik kutusu, kablolar"""
    S.bolge = 'e_genel'; y = Y1
    for x, z, h, d in ((63.75, 45.0, 4.4, 90), (71.85, 30.0, 4.3, -90), (41.95, 52.6, 4.2, -90), (34.95, 36.4, 4.6, 90), (30.6, 65.85, 4.3, 180), (44.8, 57.0, 4.4, 4)): nesne(S, 'exterior_aircon_unit', x + .2 * np.sin(np.radians(d)), h, z + .2 * np.cos(np.radians(d)), d, .95)
    for p0, p1, y0, h in (((63.6, 57.6), (63.6, 19.2), 0, 5.55), ((72.0, 19.2), (72.0, 41.0), y, 3.55), ((42.05, 45.6), (42.2, 56.4), 0, 3.6), ((34.8, 56.4), (34.65, 45.6), 0, 3.7), ((50.4, 66.2), (26.4, 66.0), 0, 3.6), ((26.4, 64.8), (6.0, 64.6), 0, 3.6), ((12.0, 58.8), (26.4, 58.8), 0, 3.55)): c, L = cz(p0, p1, y0); kabloHat(S, c, np.arange(.4, L, 2.35), h)
def otlarHepsi(S): S.bolge = 'e_ot'; duvarDibi(S)
HEPSI = [meydan, han, carsi, dukkan, uzun, orta, asagi, abbara, savunma, kisa, duvarUstu, otlarHepsi]
