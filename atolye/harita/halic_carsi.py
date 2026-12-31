# Haliç'in kapalı yerleri: Kapalıçarşı sokağı, bedesten, sarnıç ve aralarındaki geçitler
from halic_kit import *
from esya import yigin, bakir, cuval, rulo, katli
Y = 2.4; SU = -1.8
def besikB(S, mal, p0, p1, w, y0, y1, K, n=14, kare=None, delik=(), adim=.5, kir=0.):
    """beşik tonoz: uçları ayrı yükseklikte olabilir, tepesinde ışıklık delikleri bırakır. kare: desenli dokunun boyu (yay boyu tam bölünür)"""
    c, L = cephe(p0, p1, y0); e = Kemer(w, K).egri(n); a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(e, axis=0), axis=1))]; k = max(1, round(a[-1] / kare)) * kare / a[-1] if kare else 1.; m = max(1, int(round(L / adim))); t = np.linspace(0, L, m + 1)
    P = c.o + t[:, None, None] * c.a + e[None, :, :1] * c.n + (e[None, :, 1:] + (t / L * (y1 - y0))[:, None, None]) * c.b; g = np.gradient(e, axis=0); N = birim(np.c_[g[:, 1], -g[:, 0]]); N = N * np.where((N[:, :1] * e[:, :1] + N[:, 1:] * (e[:, 1:] + .01)) > 0, -1, 1); N = np.broadcast_to(N[None, :, :1] * c.n + N[None, :, 1:] * c.b, P.shape); U = np.stack(np.broadcast_arrays(t[:, None], a[None] * k), -1); T = []
    for i in range(m):
        for j in range(len(e) - 1):
            if abs(e[j, 0] + e[j + 1, 0]) / 2 < .62 and any(u < (t[i] + t[i + 1]) / 2 < v for u, v in delik): continue
            q = i * len(e) + j; T += [[q, q + 1, q + len(e) + 1], [q, q + len(e) + 1, q + len(e)]]
    T = np.array(T); V = P.reshape(-1, 3); M = N.reshape(-1, 3); f = np.cross(V[T[0, 1]] - V[T[0, 0]], V[T[0, 2]] - V[T[0, 0]]); T = T if f @ M[T[0, 0]] > 0 else T[:, ::-1]; S.ekle(mal, V, M, U.reshape(-1, 2) + (0 if kare else S.r.random(2) * 4), T, np.stack(np.broadcast_arrays(t[:, None], a[None]), -1).reshape(-1, 2), kir=kir)
    for u, v in delik: # ışıklık bacası
        for x0, x1, z0, z1 in ((-.78, -.60, u - .1, v + .1), (.60, .78, u - .1, v + .1), (-.62, .62, u - .16, u + .02), (-.62, .62, v - .02, v + .16)): kutu(S, 'sovebeyaz', Cerceve(c.o, c.a, c.b, c.n), z0, z1, K - .14, K + .95, x0, x1, .02, ())
        for x in np.arange(-.45, .5, .3): boru(S, 'demir', c.nok([(u, K + .7, x), (v, K + .7, x)]), .014, 5, uc=False, yog=.2)
        for z in np.arange(u + .25, v, .35): boru(S, 'demir', c.nok([(z, K + .7, -.6), (z, K + .7, .6)]), .014, 5, uc=False, yog=.2)
    for i in range(0, len(e) - 1, 2): # engel dilimleri
        j = min(i + 2, len(e) - 1); S.kati.append(('siva', np.array([c.nok([s, q[1] + h + (y1 - y0) * s / L, q[0]]) for s in (0, L) for q in (e[i], e[j]) for h in (0, .5)])))
    return c, L
def camLamba(S, p, r, mal, zincir=.6):
    """renkli mozaik cam lamba: pirinç başlık, zincir, altta küçük püskül"""
    o = np.asarray(p, float); f = np.linspace(-1.35, 1.30, 11); q = np.c_[np.cos(f) * r * (1 - .10 * np.sin(f)), np.sin(f) * r * 1.12]; n = 12; h_ = np.pi * 2 / n
    for i in range(n): # dilim dilim mozaik: iki renk satranç gibi dizilir
        for k_, (u, v) in enumerate(((0, 4), (3, 7), (6, 11))): torna(S, mal[(i + k_) % 2], q[u:v], o, 2, ac=(i * h_, (i + 1) * h_), yog=.25)
    for h in (q[3], q[6]): boru(S, 'altin', o + np.c_[np.cos(np.linspace(0, 2 * np.pi, 15)[:-1]) * h[0] * 1.01, np.full(14, h[1]), np.sin(np.linspace(0, 2 * np.pi, 15)[:-1]) * h[0] * 1.01], .006, 4, True, yog=.1)
    torna(S, 'altin', [(r * .34, r * .92), (r * .40, r * 1.0), (r * .24, r * 1.18), (.012, r * 1.32), (.008, r * 1.5)], o, 10, yog=.2); boru(S, 'altin', [o + [0, r * 1.4, 0], o + [0, r + zincir, 0]], .006, 4, uc=False, yog=.1); torna(S, 'altin', [(0, -r * 1.5), (.018, -r * 1.35), (.03, -r * 1.05), (.05, -r * .97)], o, 8, yog=.2)
CAMLAR = ('lambakirmizi', 'lambamavi', 'lambasari', 'lambayesil')
def tabak(S, c, s, h, d, r, egik=.22):
    """çini tabak, arkaya yaslı"""
    n = birim(c.n + c.b * egik); o = c.nok([s, h + r, d]); torna(S, 'porselen', [(0, .012), (r * .55, .012), (r * .72, .028), (r, .055), (r * 1.01, .05), (r * .72, .008), (0, -.004)][::-1], o, 20, eksen=n, yog=.4); a, b = S.r.choice(['lacivert', 'turkuaz', 'kirmizi'], 2, False)
    for x, y, m in ((r * .10, r * .30, a), (r * .40, r * .52, b), (r * .80, r * .93, a)): torna(S, m, [(y, .030 + .03 * (y > r * .6) * (y / r)), (x, .020 + .035 * (x > r * .6) * (x / r) if x > r * .3 else .016)][::1], o + n * .004, 20, eksen=n, yog=.3)
def sergi(S, c, a, b, h0, de, tur):
    """dükkan içi: arkada raflar, önde alçak tezgah, tavandan sarkanlar"""
    r = S.r; w = b - a; m = (a + b) / 2; tahta_ = lambda x0, x1, y0, y1, d0, d1: kutu(S, 'kapi', c, x0, x1, y0, y1, d0, d1, .006, (), don=True, ton=float(rr(S)))
    duzlem(S, 'ahsap2', c, box(a, h0, b, h0 + 3.2), -de + .004, 0, uvd=np.pi / 2, ton=.4); RAF = (h0 + .95, h0 + 1.45, h0 + 1.95); [tahta_(a + .02, b - .02, y - .035, y, -de, -de + .34) for y in RAF]; [tahta_(x, x + .05, h0, h0 + 2.4, -de, -de + .34) for x in (a + .02, m - .025, b - .07)]
    tahta_(a + .06, b - .06, h0 + .02, h0 + .62, -.62, -.10); kutu(S, 'kilim%d' % r.integers(1, 5) if False else 'bez2' if tur in ('baharat', 'bakir') else 'bez3', c, a + .04, b - .04, h0 + .62, h0 + .65, -.66, -.06, .004, ()); S.engel(c, (a, h0, -.7), (b, h0 + .66, -.02), 'ahsap'); T = h0 + .65; XS = lambda n: a + .16 + (w - .32) * (np.arange(n) + .5) / n
    if tur == 'lamba':
        for i in range(20): camLamba(S, c.nok([a + .22 + (w - .44) * r.random(), h0 + 1.75 + r.uniform(0, .65), -.18 - .75 * r.random()]), r.uniform(.085, .15), r.choice(CAMLAR, 2, False), .5)
        for x in XS(4): torna(S, 'altin', [(.07, 0), (.075, .015), (.02, .04), (.016, .16), (.05, .18)], c.nok([x, T, -.34]), 12, yog=.3); camLamba(S, c.nok([x, T + .30, -.34]), .11, r.choice(CAMLAR, 2, False), .12)
        for y in RAF: [bakir(S, c, x, y, -de + .17, r.choice(['ibrik', 'gugum', 'tas']), 'altin', .7) for x in XS(5) if r.random() < .8]
    elif tur == 'cini':
        for y in RAF: [tabak(S, c, x, y, -de + .16, r.uniform(.15, .20)) for x in XS(5)]
        for x in XS(5): tabak(S, c, x, T, -.45, .15, .6)
        for x in XS(6): q = c.nok([x, T, -.20]); torna(S, r.choice(['lacivert', 'turkuaz', 'porselen']), [(.03, 0), (.055, .02), (.07, .055), (.074, .075), (.068, .075), (.05, .025), (0, .015)], q, 14, yog=.3)
    elif tur == 'hali':
        for i, x in enumerate(XS(3)): katli(S, c.kay(0, 0, -.36), x, T, 0, w / 3 - .10, .42, 4)
        for x in XS(2): kilim(S, c, x, h0 + 2.45, w / 2 - .12, 1.55, -de + .38, 'kilim%d' % r.integers(1, 5))
    elif tur == 'baharat':
        for j, d in enumerate((-.48, -.20)):
            for i, x in enumerate(XS(5)): kutu(S, 'ahsap', c, x - .19, x + .19, T, T + .07, d - .13, d + .13, .004, ()); yigin(S, c, x, T + .05, d, .135, 'bah%d' % (1 + (i * 3 + j * 2) % 7), .85)
        for y in RAF: [torna(S, r.choice(['bah1', 'bah2', 'bah3', 'bah5', 'bah7']), [(.055, .01), (.062, .03), (.062, .20), (.05, .23), (0, .24)], c.nok([x, y, -de + .17]), 10, yog=.2) for x in XS(9)]
        for x in XS(7): boru(S, r.choice(['bah1', 'bah4', 'bah3']), c.nok([(x, h0 + 2.5, -.35), (x + .02, h0 + 2.2, -.35), (x, h0 + 1.95, -.35)]), .035, 6, yog=.2)
    elif tur == 'bakir':
        for y in RAF: [bakir(S, c, x, y, -de + .17, r.choice(['ibrik', 'gugum', 'tas', 'kazan']), 'bakir', .62) for x in XS(4)]
        for x in XS(3): bakir(S, c, x, T, -.36, r.choice(['ibrik', 'gugum', 'kazan', 'sini']), r.choice(['bakir', 'altin']), .8)
        for x in XS(4): boru(S, 'demir', c.nok([(x, h0 + 2.6, -.3), (x, h0 + 2.3, -.3)]), .005, 4, uc=False, yog=.1); bakir(S, c, x, h0 + 2.05, -.3, 'gugum', 'bakir', .5)
    else: # kumaş
        for y in RAF: [kutular(S, 'bez%d' % r.integers(1, 5), c, [[x - .17, y + k * .075, -de + .05]], [[x + .17, y + k * .075 + .07, -de + .33]], .02, (), yog=.2) for x in XS(5) for k in range(r.integers(2, 6))]
        for x in XS(4): rulo(S, c, x, T + .11, -.35, .5, .10, 'bez%d' % r.integers(1, 5), (0, 0, 1))
    q = c.nok([m, h0 + 2.5, -.55]); torna(S, 'fenercam', [(0, -.05), (.05, -.03), (.05, .03), (.02, .06)], q, 10, yog=.2); S.isik.append(dict(tip='dukkan', yer=[float(v) for v in c.nok([m, h0 + 2.25, -.30])], renk=[1., .76, .46], guc=2.4, menzil=6.))
def dukkanC(D, s, tur, h0=0., w=2.62, hs=2.35, de=1.2, tab=None, renk='kapi'):
    """çarşı dükkanı: ahşap çerçeveli, basık kemerli ağız, içinde mal dolu"""
    S = D.S; c = D.c; K = Kemer(w, .42); a, b = s - w / 2, s + w / 2; p = K.aciklik(s, h0, h0 + hs, 8); D.ac(p, de, 'ahsap2', None, gecit=False, ark=('ahsap', de)); u = K.egri(8) + [s, h0 + hs]; cerceveSove(S, renk, c, np.r_[[[a, h0]], u, [[b, h0]]], 1.15); D.ort(p.buffer(.18, join_style=2))
    kutu(S, 'mermerb', c, a - .16, b + .16, h0 - .2, h0 + .05, -de, .10, .012, ('arka', 'alt')); sergi(S, c, a, b, h0 + .03, de, tur); q = c.nok([(a - .1, 0, .1), (b + .1, 0, .1), (b + .1, 0, -de - .1), (a - .1, 0, -de - .1)]); S.oyuk.append(Polygon(q[:, [0, 2]]))
    if tab is not None: tabela(S, c, s, h0 + hs + .62, 2.1, .50, tab, d=.10, kal=.05)
def ayakC(S, c, s, y0, H, w=.52, d=.20):
    """duvar ayağı: mermer kaide, başlık"""
    kutu(S, 'mermerb', c, s - w / 2 - .06, s + w / 2 + .06, y0, y0 + .42, 0, d + .06, .02, ('arka', 'alt')); kutu(S, 'sivakrem', c, s - w / 2, s + w / 2, y0 + .42, H - .42, -.02, d, .015, ('arka',)); kutu(S, 'sovebeyaz', c, s - w / 2 - .04, s + w / 2 + .04, H - .42, H - .30, -.02, d + .05, .014, ('arka',)); kutu(S, 'sovebeyaz', c, s - w / 2 - .08, s + w / 2 + .08, H - .14, H, -.02, d + .11, .014, ('arka',)); kutu(S, 'kirmizitas', c, s - w / 2, s + w / 2, H - .30, H - .14, -.02, d + .02, .008, ('arka',)); S.engel(c, (s - w / 2 - .06, y0, 0), (s + w / 2 + .06, H, d + .06))
def takKemer(S, p0, p1, w, y, K, t, gen=.52, kal=.24, m=('sovebeyaz', 'kirmizitas'), tas=.36):
    """sokağı enine geçen boyalı kemer. t: eksen üstündeki yeri"""
    c, L = cephe(p0, p1, y); q = Cerceve(c.nok([t, 0, 0]), c.n, c.b); kemerTasi(S, q, Kemer(w - 2 * kal + .06, K - kal + .03), 0, 0, kal, gen / 2, -gen / 2, -gen / 2, arka=-gen / 2, gen=tas, mal=m[0], iki=m[1], pah=.006, ton=.05)
def carsi(S):
    """Kapalıçarşı sokağı: kalem işi beşik tonoz, renkli kemerler, iki yanda dolu dükkanlar"""
    S.bolge = 'carsi'; A, B, N, G = 34.5, 41.5, 14., 42.; hs, K = 4.35, 3.35; m = (A + B) / 2; bat = Duvar(S, (A, G), (A, N), Y, Y + hs, 'sivakrem', .5); dog = Duvar(S, (B, N), (B, G), Y, Y + hs, 'sivakrem', .5); g = 3.5; TUR = ['lamba', 'hali', 'cini', 'baharat', 'bakir', 'lamba', 'kumas', 'cini', 'baharat', 'hali', 'lamba', 'bakir', 'cini', 'kumas']; t = 0; TAB = [1, 0, 2, 8, 12, 9, 14, 13, 18, 11, 21, 19, 20, 5]
    for D, yan in ((bat, 0), (dog, 1)):
        for i in range(8):
            s = (i + .5) * g; z = G - s if yan == 0 else N + s
            if (yan == 0 and abs(z - 22.75) < .1) or (yan == 1 and abs(z - 19.25) < .1): W = 1.2 if yan else 1.35; e = Kemer(W * 2, 1.35); D.ac(e.aciklik(s, 0, 2.05), .5, 'sovebeyaz', gecit=True); kemerTasi(S, D.c, e, s, 2.05, .32, .05, -.02, mal='sovebeyaz', iki='kirmizitas'); [kutu(S, 'mermerb', D.c, s + q * W + (0 if q > 0 else -.26), s + q * W + (.26 if q > 0 else 0), 0, 2.05, -.02, .06, .012, ('arka',)) for q in (-1, 1)]
            else: dukkanC(D, s, TUR[t], tab=TAB[t], renk=['kapi', 'ahsap2', 'yesil'][t % 3], de=.56 if yan and i == 2 else 1.2); t += 1
        [ayakC(S, D.c, max(.2, min(D.L - .2, i * g)), 0, hs) for i in range(9)]; D.bitir(); silme(S, [tuple(D.c.nok([0, 0, 0])[[0, 2]]), tuple(D.c.nok([D.L, 0, 0])[[0, 2]])], Y + hs - .02, 'kat', 'sovebeyaz')
        for i in range(8): kutu(S, 'turkuazboya', D.c, i * g + .34, (i + 1) * g - .34, hs - .62, hs - .16, -.02, .015, .004, ('arka',)); [torna(S, 'altin', [(0, .02), (.075, .02), (.09, .0)][::-1], D.c.nok([i * g + .34 + (g - .68) * (k + .5) / 7, hs - .39, .013]), 12, eksen=D.c.n, yog=.1) for k in range(7)]
    besikB(S, 'tonoz', (m, N), (m, G), 7., Y + hs, Y + hs, K, 14, 3.5, delik=[(i * g + 1.0, i * g + 2.5) for i in (0, 2, 4, 6)], adim=.25)
    for i in range(1, 8): takKemer(S, (m, N), (m, G), 7., Y + hs, K, i * g); [camLamba(S, (x + S.r.uniform(-.12, .12), Y + hs - S.r.uniform(.45, .95), N + i * g), S.r.uniform(.13, .19), S.r.choice(CAMLAR, 2, False), .35) for x in (A + 1.0, A + 1.55, A + 2.1, B - 2.1, B - 1.55, B - 1.0)]; boru(S, 'demir', [(A, Y + hs + .12, N + i * g), (B, Y + hs + .12, N + i * g)], .022, 6, uc=False, yog=.3)
    for i in range(8): # göz ortalarında asılı fenerler, arada sancaklar
        z = N + (i + .5) * g
        if i % 2: fener(S, m, Y + 4.1, z, 'altin', ask=2.6); S.isik.append(dict(tip='carsi', yer=[m, Y + 4.0, z], renk=[1., .74, .42], guc=2.2, menzil=9.))
        else:
            for x in (m - 1.7, m + 1.7): sancak(S, x, Y + hs + .06, z + 1.75, .82)
    # uç duvarları
    for z, a, b, f in ((N, A, B, 1), (G, B, A, 1)):
        D = Duvar(S, (a, z), (b, z), Y, Y + hs + K + .1, 'sivakrem', .6); e = Kemer(3.6, 1.8); D.ac(e.aciklik(3.5, 0, 2.5), .6, 'sovebeyaz', gecit=True); kemerTasi(S, D.c, e, 3.5, 2.5, .36, .06, -.02, mal='sovebeyaz', iki='kirmizitas'); [kutu(S, 'mermerb', D.c, x, x + .30, 0, 2.5, -.02, .07, .014, ('arka',)) for x in (1.4, 5.3)]; w = Kemer(2.0, 1.0); D.ac(w.aciklik(3.5, 5.0, 5.6), .4, 'sovebeyaz', 'cam'); kemerTasi(S, D.c, w, 3.5, 5.6, .2, .05, -.02, mal='sovebeyaz'); D.bitir()
    doseme(S, A, B, N - .6, G + .6, Y, (.7, 1.2), .62, 'mermerk', yon='z', ton=.12, pah=.006); S.govde(box(A - .5, N - .6, B + .5, G + .6), Y - .5, Y)
def sancak(S, x, y, z, w):
    """direğe asılı ay yıldızlı bayrak: dik sarkar"""
    h = w * 1.5; u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 1, 13)); d = .035 * np.sin(v * 5 + x) * v + .02 * np.sin(u * 7 + z); P = np.stack([x - w / 2 + u * w, y - v * h, z + d], -1); kafes(S, 'bayrak', P[::-1], U=np.stack([v, 1 - u], -1)[::-1].reshape(-1, 2), cift=True); boru(S, 'ahsap', [(x - w / 2 - .05, y, z), (x + w / 2 + .05, y, z)], .014, 6, yog=.2)
def sarkikKubbe(S, x0, x1, z0, z1, y, mal='tuglak', ic='sivakrem', rise=2.1, kas=.55, n=48, pen=8):
    """kare göz üstünde bingili kubbe; içten görünür"""
    a = (x1 - x0) / 2; o = np.array([(x0 + x1) / 2, y, (z0 + z1) / 2]); f = np.linspace(0, 2 * np.pi, n + 1) + np.pi / 4; R = a * np.sqrt(2); C, Z = np.cos(f), np.sin(f); m = np.minimum(a / np.maximum(np.abs(C), np.abs(Z)), R - 1e-4); s = np.linspace(0, 1, 7)[:, None]; q = m * (1 - s) + a * s; h = np.sqrt(np.maximum(0, R * R - q * q)); P = np.stack([o[0] + C * q, y + h, o[2] + Z * q], -1); N = birim(o + [0, 0, 0] - P); ek = lambda M, P, N, b: yuzE(S, M, P, N, b)
    ek(ic, P, N, a); t = y + a; torna(S, 'sovebeyaz', [(a + .05, t - o[1] - .02), (a - .06, t - o[1]), (a - .12, t - o[1] + .10), (a - .12, t - o[1] + .18), (a + .02, t - o[1] + .22)][::-1], o, n, yog=.5); b = np.linspace(0, 1, 3)[:, None]; P = np.stack(np.broadcast_arrays(o[0] + C * a, t + .15 + b * kas, o[2] + Z * a), -1); N = np.broadcast_to(np.stack([-C, 0 * C, -Z], -1), P.shape); ek(ic, P, N, a)
    for i in range(pen): g = (i + .5) * 2 * np.pi / pen; v = np.array([np.sin(g), 0, np.cos(g)]); k = Cerceve([o[0] + v[0] * (a - .02), t + .24, o[2] + v[2] * (a - .02)], -np.cross(YUK, v), YUK, -v); duzlem(S, 'sovebeyaz', k, Kemer(.62, .31).aciklik(0, 0, .22), .01, 0, yog=.2); duzlem(S, 'cam', k, Kemer(.46, .23).aciklik(0, .06, .22), .02, 0, yog=.2)
    g = np.linspace(0, np.pi / 2, 10)[:, None]; y2 = t + .15 + kas; P = np.stack(np.broadcast_arrays(o[0] + C * a * np.cos(g), y2 + rise * np.sin(g), o[2] + Z * a * np.cos(g)), -1); N = birim(np.stack(np.broadcast_arrays(-C * np.cos(g) / a, -np.sin(g) / rise, -Z * np.cos(g) / a), -1)); ek(mal, P, N, a)
    torna(S, 'sovebeyaz', [(a + .02, y2 - o[1] - .06), (a - .08, y2 - o[1] - .03), (a - .08, y2 - o[1] + .05), (a + .0, y2 - o[1] + .08)][::-1], o, n, yog=.5); return o + [0, y2 + rise - y, 0]
def yuzE(S, mal, P, N, r):
    A, B = P.shape[:2]; i, j = np.meshgrid(np.arange(A - 1), np.arange(B - 1), indexing='ij'); q = (i * B + j).ravel(); T = np.concatenate([np.c_[q, q + 1, q + B + 1], np.c_[q, q + B + 1, q + B]]); V, M = P.reshape(-1, 3), N.reshape(-1, 3); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T[np.linalg.norm(f, axis=1) > 1e-9]; f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); s = (f * M[T].mean(1)).sum(1) < 0; T[s] = T[s][:, ::-1]
    u = np.linspace(0, 2 * np.pi * r, B); v = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, 0], axis=0), axis=1))]; U = np.stack(np.broadcast_arrays(u[None], v[:, None]), -1).reshape(-1, 2); S.ekle(mal, V, M, U, T, U)
def bedesten(S):
    """bedesten: dokuz kubbe, dört ayak, çevrede dükkanlar; B alanı"""
    S.bolge = 'bedesten'; x0, x1, z0, z1 = 4., 24., 6., 26.; g = 20 / 3; hs = 2.9; H = hs + g / 2 + .9; TUR = ['bakir', 'lamba', 'hali', 'cini', 'kumas', 'baharat', 'lamba', 'bakir', 'hali', 'cini', 'kumas']; t = 0; TAB = [0, 8, 1, 20, 9, 2, 18, 13, 12, 5, 11]
    for p, q, gec in (((x0, z0), (x1, z0), None), ((x1, z0), (x1, z1), (22.75 - z0, 7.6 - z0 + .2)), ((x1, z1), (x0, z1), (x1 - 14.75,)), ((x0, z1), (x0, z0), None)):
        D = Duvar(S, p, q, Y, Y + H, 'sivakrem', .6); c = D.c
        for i in range(3):
            s = (i + .5) * g
            g1 = next((v for v in gec or () if abs(v - s) < 2.5), None)
            if g1: e = Kemer(2.9, 1.45); D.ac(e.aciklik(g1, 0, 2.1), .6, 'sovebeyaz', gecit=True); kemerTasi(S, c, e, g1, 2.1, .34, .06, -.02, mal='sovebeyaz', iki='kirmizitas'); [kutu(S, 'mermerb', c, g1 + o * 1.45 + (0 if o > 0 else -.28), g1 + o * 1.45 + (.28 if o > 0 else 0), 0, 2.1, -.02, .07, .012, ('arka',)) for o in (-1, 1)]
            else: dukkanC(D, s, TUR[t], tab=TAB[t], w=3.1); t += 1
            for o in (-.72, .72): e = Kemer(.86, .43); D.ac(e.aciklik(s + o, 3.75, 4.75), .35, 'sovebeyaz', 'cam'); kemerTasi(S, c, e, s + o, 4.75, .16, .04, -.02, mal='sovebeyaz', gen=.2); kutu(S, 'sovebeyaz', c, s + o - .55, s + o + .55, 3.64, 3.75, -.02, .09, .01, ('arka',))
            e = Kemer(g - 1.1, g / 2 - .55); kemerTasi(S, c, e, s, hs, .72, .45, 0, mal='tuglak', gen=.15, pah=.004, ton=.14)
        for i in range(4): x = min(D.L - .30, max(.30, i * g)); ayakC(S, c, x, 0, hs, 1.0 if i in (1, 2) else .6, .45)
        D.bitir()
    X = [x0 + g, x0 + 2 * g]; Z = [z0 + g, z0 + 2 * g]
    for x in X:
        for z in Z: kutu(S, 'mermerb', Cerceve([x, Y, z], [1, 0, 0]), -.66, .66, 0, .5, -.66, .66, .03, ('alt',)); ayak(S, x, z, 1.08, 1.08, Y + .5, Y + hs, mal='kesme', taban=False); S.engel(Cerceve([x, Y, z], [1, 0, 0]), (-.66, 0, -.66), (.66, .5, .66))
    e = Kemer(g - 1.1, g / 2 - .55)
    for x in X:
        for i in range(3): kemerTasi(S, Cerceve([x, Y + hs, z0 + (i + .5) * g], [0, 0, -1]), e, 0, 0, .72, .46, -.46, -.46, arka=-.46, mal='tuglak', gen=.15, pah=.004, ton=.14); boru(S, 'demir', [(x, Y + hs + .1, z0 + i * g + .5), (x, Y + hs + .1, z0 + (i + 1) * g - .5)], .028, 6, uc=False, yog=.3)
    for z in Z:
        for i in range(3): kemerTasi(S, Cerceve([x0 + (i + .5) * g, Y + hs, z], [1, 0, 0]), e, 0, 0, .72, .46, -.46, -.46, arka=-.46, mal='tuglak', gen=.15, pah=.004, ton=.14); boru(S, 'demir', [(x0 + i * g + .5, Y + hs + .1, z), (x0 + (i + 1) * g - .5, Y + hs + .1, z)], .028, 6, uc=False, yog=.3)
    for i in range(3):
        for j in range(3): t = sarkikKubbe(S, x0 + i * g, x0 + (i + 1) * g, z0 + j * g, z0 + (j + 1) * g, Y + hs, pen=8); avize(S, t, 4.2 if (i, j) != (1, 1) else 4.4, .62 if (i, j) != (1, 1) else 1.05)
    doseme(S, x0, x1, z0, z1, Y, (.7, 1.2), .66, 'mermerk', ton=.12); S.govde(box(x0 - .6, z0 - .6, x1 + .6, z1 + .6), Y - .5, Y)
def avize(S, t, ip, r):
    """demir halkalı avize: çevresinde küçük cam kandiller"""
    o = np.asarray(t, float) - [0, ip, 0]; boru(S, 'demir', [t, o + [0, .55, 0]], .010, 5, uc=False, yog=.2); f = np.linspace(0, 2 * np.pi, 33)[:-1]; [boru(S, 'korkuluk', o + np.c_[np.cos(f) * r, np.full(32, h), np.sin(f) * r], .016, 6, True, yog=.3) for h in (0, .10)]; n = 8 if r < .8 else 12
    for i in range(n): a = i * 2 * np.pi / n; p = o + [np.cos(a) * r, 0, np.sin(a) * r]; torna(S, 'fenercam', [(0, .0), (.035, .02), (.05, .10), (.045, .16)], p + [0, -.10, 0], 8, yog=.2); i % 2 == 0 and boru(S, 'demir', [p + [0, .10, 0], o + [0, .55, 0]], .006, 4, uc=False, yog=.1)
    S.isik.append(dict(tip='avize', yer=[float(v) for v in o - [0, .25, 0]], renk=[1., .74, .42], guc=2.2 if r < .8 else 3.4, menzil=10.))
def korint(S, x, z, y0, y1, r=.36, tur=0):
    """sarnıç sütunu: yüksek kaide, gövde, akantus yapraklı (ya da düz Dor) başlık, tuğla üzengi taşı"""
    o = np.array([x, y0, z]); H = y1 - y0; c = Cerceve(o, [1, 0, 0]); kutu(S, 'sutunmer', c, -r * 1.5, r * 1.5, 0, .30, -r * 1.5, r * 1.5, .03, ('alt',)); torna(S, 'sutunmer', [(r * 1.42, .30), (r * 1.48, .36), (r * 1.40, .44), (r * 1.18, .47), (r * 1.26, .54), (r * 1.06, .58)], o, 28); h = H - 1.05
    torna(S, 'sutunmer', [(r, .58), (r * 1.01, H * .35), (r * .92, h - .06), (r * 1.0, h - .05), (r * 1.0, h)], o, 28)
    if tur == 1: # gözyaşı sütunu: kabartma damla gözler
        for j in range(9):
            for i in range(9): f = (i + (j % 2) * .5) * 2 * np.pi / 9; k = yonC(o, r * 1.0, f, .85 + j * .30); torna(S, 'sutunmer', [(.075, 0), (.075, .02), (.055, .028), (.045, .012), (.022, .012), (.018, .026), (0, .028)], k.o, 10, eksen=k.n, yog=.4); boru(S, 'sutunmer', k.nok([(0, -.07, .005), (0, -.16, .004)]), .018, 5, yog=.2)
    if tur == 2: torna(S, 'sutunmer', [(r * .95, h), (r * .98, h + .22), (r * 1.10, h + .28), (r * 1.50, h + .48), (r * 1.55, h + .56)], o, 28); kutu(S, 'sutunmer', c, -r * 1.62, r * 1.62, h + .56, h + .72, -r * 1.62, r * 1.62, .02, ('alt',))
    else:
        torna(S, 'sutunmer', [(r * .92, h), (r * .95, h + .30), (r * 1.15, h + .52), (r * 1.32, h + .60)], o, 28)
        for kat, (m, b, y, g, d) in enumerate(((8, .34, 0, .30, 0), (8, .54, .02, .28, np.pi / 8))):
            for i in range(m): # yaprak: gövdeyi izler, ucu dışa kıvrılır
                k = yonC(o, r * .95, d + i * 2 * np.pi / m); t = np.linspace(0, 1, 8)[:, None]; u = np.linspace(-1, 1, 7)[None]; w = g / 2 * (1 - .25 * t) * np.sqrt(np.maximum(.04, 1 - np.maximum(0, t - .55) ** 2 * 4.2)) * (1 + .10 * np.cos(t * 26)); dd = .025 + .30 * np.maximum(0, t - .45) ** 2 - .02 * np.abs(u) ** 2 + .016 * np.cos(u * 9) * (1 - t * .3); hh = h + y + b * (t - .34 * np.maximum(0, t - .82) * 2.6) + 0 * u; kafes(S, 'sutunmer', k.nok(np.stack([w * u, hh, dd], -1).reshape(-1, 3)).reshape(8, 7, 3), cift=True, yog=.4)
        for i in range(4): k = yonC(o, r * 1.25, np.pi / 4 + i * np.pi / 2); torna(S, 'sutunmer', [(.10, -.045), (.10, .045), (.05, .05), (.05, .03)], k.o + [0, h + .60, 0] + k.n * .05, 12, eksen=k.a, yog=.3)
        kutu(S, 'sutunmer', c, -r * 1.50, r * 1.50, h + .62, h + .72, -r * 1.50, r * 1.50, .02, ('alt',))
    kutu(S, 'tuglak', c, -r * 1.35, r * 1.35, h + .72, H, -r * 1.35, r * 1.35, .02, ('alt', 'ust')); S.donel(o, [(r * 1.45, 0), (r * 1.2, .5)], n=10); S.donel(o, [(r, .5), (r, H)], n=10)
def yerIsik(S, x, z, y, guc=1.):
    torna(S, 'korkuluk', [(.10, 0), (.10, .05), (.085, .06)], [x, y, z], 14, yog=.3); torna(S, 'fenercam', [(.08, .055), (.0, .062)], [x, y, z], 14, yog=.2); S.isik.append(dict(tip='sarnic', yer=[float(x), float(y + .22), float(z)], renk=[1., .52, .20], guc=float(guc), menzil=7.))
def merdivenK(S, x0, x1, z0, z1, y0, y1, n, mal='andezit'):
    """z0'dan z1'e yükselen basamaklar"""
    g = (z1 - z0) / n; d = (y1 - y0) / n
    for i in range(n): a, b = sorted((z0 + i * g, z0 + (i + 1) * g + .04 * np.sign(g))); kutu(S, mal, Cerceve([0, 0, 0], [1, 0, 0]), x0, x1, y0 + i * d - .05, y0 + (i + 1) * d, a, b, .012, ('alt',), ton=float(rr(S))); S.engel(Cerceve([0, 0, 0], [1, 0, 0]), (x0, y0 - .4, a), (x1, y0 + (i + 1) * d, b))
def sarnic(S):
    """Yerebatan sarnıcı: tuğla çapraz tonozlar, mermer sütunlar, ayna gibi sığ su, sütun diplerinde sıcak ışık"""
    S.bolge = 'sarnic'; x0, x1, z0, z1 = 6., 27., 35., 50.; X = np.linspace(x0, x1, 7); Z = np.linspace(z0, z1, 5); u = 2.45; K = 1.85; H = u + K + .35 - SU; W = []
    for p, q, ac in (((x0, z0), (x1, z0), [(14.75 - x0, 0, 2.7, 2.9)]), ((x1, z0), (x1, z1), [(44.375 - z0, 0, 2.3, 2.8)]), ((x1, z1), (x0, z1), [(x1 - 7.75, -SU, 2.0, 2.8)]), ((x0, z1), (x0, z0), [])):
        D = Duvar(S, p, q, SU, SU + H, 'tuglak', .6); W.append(D)
        for s, h, hs, w in ac: e = Kemer(w, w / 2); D.ac(e.aciklik(s, h, h + hs), .6, 'tuglak', gecit=True); kemerTasi(S, D.c, e, s, h + hs, .34, .05, -.02, mal='tuglak', gen=.13, pah=.004)
        n = 6 if D.L > 16 else 4
        for i in range(n):
            s = (i + .5) * D.L / n; e = Kemer(D.L / n - .5, K - .22); kemerTasi(S, D.c, e, s, u - SU, .22, .20, 0, mal='tuglak', gen=.13, pah=.004, ton=.14)
        for i in range(n + 1): s = min(D.L - .22, max(.22, i * D.L / n)); kutu(S, 'tuglak', D.c, s - .30, s + .30, 0, u - SU - .16, -.02, .22, .02, ('arka',)); kutu(S, 'sutunmer', D.c, s - .36, s + .36, u - SU - .16, u - SU, -.02, .28, .016, ('arka',)); S.engel(D.c, (s - .3, 0, 0), (s + .3, u - SU, .22))
        kutu(S, 'andezit', D.c, 0, D.L, 0, .34, 0, .05, .012, ('arka', 'alt')) if not ac or ac[0][1] else None; D.bitir()
    for i in range(6):
        for j in range(4): caprazTonoz(S, 'tuglak', X[i], X[i + 1], Z[j], Z[j + 1], u, K)
    k = 0
    for i in range(1, 6):
        for j in range(1, 4): korint(S, X[i], Z[j], SU, u, .33, 1 if (i, j) == (3, 2) else 2 if (i + 2 * j) % 5 == 0 else 0); yerIsik(S, X[i] + .72, Z[j] + .72, SU + .02, 1.3)
    for x in X[1:-1]:
        for j in range(4): kemerTasi(S, Cerceve([x, u, (Z[j] + Z[j + 1]) / 2], [0, 0, -1]), Kemer(3.75 - .5, K - .22), 0, 0, .24, .23, -.23, -.23, arka=-.23, mal='tuglak', gen=.13, pah=.004, ton=.14)
    for z in Z[1:-1]:
        for i in range(6): kemerTasi(S, Cerceve([(X[i] + X[i + 1]) / 2, u, z], [1, 0, 0]), Kemer(3.5 - .5, K - .22), 0, 0, .24, .23, -.23, -.23, arka=-.23, mal='tuglak', gen=.13, pah=.004, ton=.14)
    doseme(S, x0, x1, z0, z1, SU, (.7, 1.2), .7, 'andezit', ton=.12); S.govde(box(x0 - .6, z0 - .6, x1 + .6, z1 + .6), SU - .5, SU); duzlem(S, 'su', yatay([0, SU + .07, 0]), box(x0, -z1, x1, -z0), 0, .8); merdivenK(S, 6.05, 9.5, 46.4, 50.0, SU, 0, 10)
    kutu(S, 'tuglak', Cerceve([0, 0, 0], [1, 0, 0]), 9.4, 9.62, SU, .0, 46.6, 50, .02, ('alt',)); S.engel(Cerceve([0, 0, 0], [1, 0, 0]), (9.4, SU, 46.6), (9.62, 0.9, 50)); boru(S, 'korkuluk', [(9.5, .9, 50), (9.5, .9, 46.6)], .025, 6); [boru(S, 'korkuluk', [(9.5, 0, z), (9.5, .9, z)], .012, 5, uc=False, yog=.2) for z in np.arange(46.65, 50, .15)]
    # B merdiveni: sarnıçtan bedestene
    S.bolge = 'bmerdiven'; m = 14.75; a, b = m - 1.45, m + 1.45; merdivenK(S, a - .05, b + .05, 34.4, 26.9, SU, Y, 24)
    for p, q in (((a, 34.4), (a, 26.6)), ((b, 26.6), (b, 34.4))): D = Duvar(S, p, q, SU, Y + 2.4, 'tuglak', .4); D.bitir()
    besikB(S, 'tuglak', (m, 26.6), (m, 34.4), 2.9, Y + 2.1, SU + 2.75, 1.45, 8); zemin(S, box(a - .1, 26., b + .1, 26.95), Y, 'andezit')
    for z, y in ((28.3, 3.6), (31.8, 1.75)): S.isik.append(dict(tip='fener', yer=[m, y + .1, z], renk=[1., .62, .30], guc=1.2, menzil=6.)); fener(S, m, y, z, ask=.6, isik=False)
    # orta geçit: sarnıçtan sebil meydanına
    S.bolge = 'ortagecit'; z = 44.375; a, b = z - 1.4, z + 1.4
    for i in range(10): s0 = 28.6 + i * .34; kutu(S, 'andezit', Cerceve([0, 0, 0], [1, 0, 0]), s0, 34., SU + i * .18 - .05, SU + (i + 1) * .18, a, b, .012, ('alt',), ton=float(rr(S))); S.engel(Cerceve([0, 0, 0], [1, 0, 0]), (s0, SU - .3, a), (34., SU + (i + 1) * .18, b))
    zemin(S, box(27., a - .1, 28.65, b + .1), SU, 'andezit')
    zemin(S, box(13.2, 34.2, 16.3, 35.15), SU + .001, 'andezit'); zemin(S, box(6.2, 49.9, 9.3, 50.68), .004, 'andezit')
    for p, q in (((27.6, a), (34., a)), ((34., b), (27.6, b))): Duvar(S, p, q, SU, 2.3, 'tuglak', .4).bitir()
    besikB(S, 'tuglak', (27.6, z), (34., z), 2.8, SU + 2.35, 2.2, 1.4, 8); fener(S, 31., 2.1, z, ask=.6)
def yanKapi(S):
    """bedestenden çarşı sokağına"""
    S.bolge = 'yankapi'; z = 22.75; a, b = z - 1.4, z + 1.4
    for p, q in (((24.6, a), (34., a)), ((34., b), (24.6, b))): D = Duvar(S, p, q, Y, Y + 2.1, 'sivakrem', .4); kutu(S, 'cini', D.c, 0, D.L, .12, 1.25, -.02, .015, .003, ('arka',)); kutu(S, 'sovebeyaz', D.c, 0, D.L, 1.25, 1.33, -.02, .045, .01, ('arka',)); kutu(S, 'mermerb', D.c, 0, D.L, 0, .12, -.02, .03, .008, ('arka',)); D.bitir()
    besikB(S, 'tonoz', (24.6, z), (34., z), 2.8, Y + 2.1, Y + 2.1, 1.4, 8, 3.5); [takKemer(S, (24.6, z), (34., z), 2.8, Y + 2.1, 1.4, t, .4, .16, tas=.28) for t in (.2, 3.2, 6.2, 9.2)]; doseme(S, 24., 34.6, a - .05, b + .05, Y, (.6, 1.1), .56, 'mermerk', ton=.12); S.govde(box(24, a - .4, 34.6, b + .4), Y - .5, Y)
    for x in (26.3, 29.3, 32.3): camLamba(S, (x, Y + 2.55, z), .15, S.r.choice(CAMLAR, 2, False), .7)
    S.isik += [dict(tip='fener', yer=[x, Y + 2.3, z], renk=[1., .72, .42], guc=1.4, menzil=6.) for x in (27.5, 31.)]
