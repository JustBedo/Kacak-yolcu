# Sokak parçaları: ev cephesi, cumba, balkon, dükkan, sokak kapısı, beşik tonoz, zemin, rampa, gölgelik, kablo, oluk, tabela
from parcalar import *
TAS = dict(yuk=.33, boy=(.42, .92)); IRI = dict(yuk=.44, boy=(.60, 1.25), pah=.010, oyna=.005); UFAK = dict(yuk=.27, boy=(.30, .62), pah=.006)
TIP = {'kesme': ('kesme', TAS), 'iri': ('kesme', IRI), 'ufak': ('kesme', UFAK), 'tas2': ('tas2', IRI)}
def parca(p): return [q for q in getattr(p, 'geoms', [p]) if q.geom_type == 'Polygon' and q.area > 1e-6]
# ---- gövde ----
def golge(S, p, y0, y1, ic=.42):
    """yalnız gölge düşüren kapalı gövde; p: (x,z) çokgeni. Görünen duvarın ic kadar gerisinde durur"""
    for q in parca(affinity.scale(p, 1, -1, origin=(0, 0)).buffer(-ic, join_style=2)):
        duzlem(S, 'golge', yatay([0, y1, 0]), q, 0, 0, yog=.02); e = np.asarray(shapely.geometry.polygon.orient(q).exterior.coords)
        for a, b in zip(e[:-1], e[1:]): dortgen(S, 'golge', [[a[0], y0, -a[1]], [b[0], y0, -b[1]], [b[0], y1, -b[1]], [a[0], y1, -a[1]]], yog=.02)
def blok(S, p, y1, y0=-.5, ic=.42):
    """bina gövdesi: gölge kabuğu, dam yüzü ve dam engeli"""
    p = p if hasattr(p, 'area') else Polygon(p); golge(S, p.difference(unary_union(S.oyuk)) if S.oyuk else p, y0, y1, ic)
    for q in parca(p.buffer(-.05, join_style=2)): duzlem(S, 'cati', yatay([0, y1 + .02, 0]), affinity.scale(q, 1, -1, origin=(0, 0)), 0, 2.5, yog=.06); [S.kati.append(('siva', np.concatenate([np.c_[v[:, 0], np.full(len(v), y), v[:, 1]] for y in (y1 - .3, y1)]))) for v in disbukey(q)]
def zemin(S, p, y, mal, kafes_=.8, m=None, kal=.5, uvd=0., ton=None, engel=True):
    """düz zemin; p: (x,z) çokgeni"""
    p = p if isinstance(p, Polygon) else Polygon(p); duzlem(S, mal, yatay([0, y, 0]), affinity.scale(p, 1, -1, origin=(0, 0)), 0, kafes_, uv=S.r.random(2) * 9, uvd=uvd, ton=ton)
    if engel: S.govde(p, y - kal, y, m or 'tas')
def rampa(S, x0, x1, z0, z1, y0, y1, mal='arnavut', bant=1.05, engel=True):
    """z0'da y0, z1'de y1 yüksekliğinde eğik zemin; enine taş bantlar"""
    L = abs(z1 - z0); yon = 1 if z1 > z0 else -1; E = float(np.hypot(L, y1 - y0)); b = np.array([0, (y1 - y0) / E, yon * L / E]); a = np.array([1., 0, 0]) * (-1 if yon > 0 else 1); o = [x0 if yon < 0 else x1, y0, z0]; c = Cerceve(o, a, b); W = x1 - x0; duzlem(S, mal, c, box(0, 0, W, E), 0, .8, uv=S.r.random(2) * 5)
    if bant:
        for i in range(1, int(E / bant)): sira(S, 'tas', c, 0, W, i * bant - .13, i * bant + .13, .012, -.05, (.5, .95), .26, .010, .003, .12)
    if engel: S.kati.append(('tas', np.array([[x, y, z] for x in (x0, x1) for y, z in ((y0, z0), (y1, z1), (min(y0, y1) - .5, z0), (min(y0, y1) - .5, z1))])))
def besik(S, mal, p0, p1, w, y, K, n=9, ara=.7, tas=True):
    """p0-p1 ekseni boyunca sivri beşik tonoz; içten görünür. y: üzengi yüksekliği"""
    c, L = cephe(p0, p1, y); e = Kemer(w, K).egri(n); m = max(1, int(round(L / ara))); t = np.linspace(0, L, m + 1); a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(e, axis=0), axis=1))]
    P = c.o + t[:, None, None] * c.a + e[None, :, :1] * c.n + e[None, :, 1:] * c.b; U = np.stack(np.broadcast_arrays(t[:, None], a[None]), -1); N = np.cross(P[0, n + 1] - P[0, n], P[1, n] - P[0, n]); kafes(S, mal, P, U=U + S.r.random(2) * 4, L=U, ters=bool(N[1] > 0)); return c, L
def besikEngel(S, p0, p1, w, y, K, ust, n=5):
    """tonoz üstü dolgu gövdesi (dışbükey dilimler)"""
    c, L = cephe(p0, p1, y); e = Kemer(w, K).egri(n)
    for a, b in zip(e[:-1], e[1:]): S.kati.append(('tas', np.array([c.o + c.a * t + c.n * q[0] + c.b * h for t in (0, L) for q, hs in ((a, (a[1], ust - y)), (b, (b[1], ust - y))) for h in hs])))
def konsol(S, c, s, h, d=.55, yuk=.5, kal=.22, mal='tas'):
    """duvardan çıkan oymalı taş konsol; üstü h yüksekliğinde"""
    k = Cerceve(c.nok([s, h, 0]), c.n, c.b); f = np.linspace(0, np.pi / 2, 6); p = [(-.02, 0), (d, 0), (d, -yuk * .24)] + [(d * .52 + d * .46 * np.cos(x), -yuk * .24 - yuk * .36 * np.sin(x)) for x in f] + [(d * .10 + d * .30 * np.cos(x), -yuk * .62 - yuk * .36 * np.sin(x)) for x in f] + [(-.02, -yuk)]; prizma(S, mal, k, p, kal / 2, -kal / 2, .010, arka=True, yumusak=40)
# ---- açıklıklar ----
def pencereSade(D, s, h, w=.95, hh=1.35, kepenk=None, dogr='ahsap', parmak=False, aci=(170, 166), kasa='tas', perde=True):
    """düz taş lentolu, denizlikli pencere"""
    S, c = D.S, D.c; a, b = s - w / 2, s + w / 2; D.ac(box(a, h, b, h + hh), .24, ark=('cam', .18)); D.ort(box(a - .15, h - .09, b + .15, h + hh + .24)); r = lambda: float(np.clip(.5 + S.r.normal(0, .1), .1, .9)); kutu(S, kasa, c, a - .20, b + .20, h + hh, h + hh + .27, -.0, .026, .008, ('arka',), ton=r()); kutu(S, kasa, c, a - .19, b + .19, h - .11, h, -.24, .085, .012, ('arka',), ton=r())
    n = max(2, int(round(hh / .42))); H = np.linspace(h, h + hh, n + 1); lo, hi = [], []
    for i in range(n): u = .17 if i % 2 else .30; lo += [[a - u, H[i], 0], [b, H[i], 0]]; hi += [[a, H[i + 1], .018], [b + u, H[i + 1], .018]]; D.ort(box(a - u + .02, H[i] - .001, b + u - .02, H[i + 1] + .001))
    kutular(S, kasa, c, lo, hi, .007, ('arka',), ton=np.clip(.5 + S.r.normal(0, .1, len(lo)), .1, .9))
    if parmak: demirKafes(S, c, a, b, h, h + hh, -.06, .008, .12, .2)
    dograma(S, c, a, b, h, h + hh, -.15, dogr, yatay=(.66,), orta=1 if w > .6 else 0)
    if kepenk:
        for y, ac_ in ((1, aci[0]), (-1, aci[1])): kepenkKanat(S, c, a if y > 0 else b, h, h + hh, w / 2, .05, ac_, y, kepenk)
def tabela(S, c, s, h, w, hh, no, d=.03, kal=.03, cerceve='ahsap'):
    """yazılı levha: no = tabela dokusundaki sıra (desenler.SEMA)"""
    kutu(S, cerceve, c, s - w / 2 - .04, s + w / 2 + .04, h - .04, h + hh + .04, d - kal, d, .006, ('arka',), don=True); P = c.nok([(s - w / 2, h, d + .004), (s + w / 2, h, d + .004), (s + w / 2, h + hh, d + .004), (s - w / 2, h + hh, d + .004)]); x, y = no % 2, no // 2; U = np.array([[x, y + 1], [x + 1, y + 1], [x + 1, y], [x, y]]) * [.5, 1 / 16] + [[.002, -.002], [-.002, -.002], [-.002, .002], [.002, .002]]; S.ekle('tabela', P, np.tile(c.n, (4, 1)), U * [1, -1], [[0, 1, 2], [0, 2, 3]], np.array([[0, 0], [w, 0], [w, hh], [0, hh]]), ton=.5)
def tente(S, c, s, h, w, d=1.35, dus=.55, mal='tente1', sacak=.20, n=9, L=None):
    """çizgili kumaş güneşlik: duvarda h yüksekliğinde başlar, öne doğru iner; iki demir kol. L: cephe boyu (dışına taşmasın)"""
    if L: a, b = max(s - w / 2, .06), min(s + w / 2, L - .06); s, w = (a + b) / 2, b - a
    f = S.r.random(3) * 6; m = 6; u, v = np.meshgrid(np.linspace(0, 1, 4 * n + 1), np.linspace(0, 1, m + 1)); sr = -.035 * np.sin(v * np.pi) * (1 + .5 * np.sin(u * 9 + f[0])); P = c.nok(np.stack([s - w / 2 + u * w, h - v * dus + sr, .04 + v * d], -1).reshape(-1, 3)).reshape(m + 1, 4 * n + 1, 3); kafes(S, mal, P, U=np.stack([u * w, v * 1.4], -1), cift=True, ters=False)
    k = np.linspace(0, 1, 4 * n + 1); ds = sacak * (.72 + .28 * np.abs(np.sin(k * n * np.pi))); q = np.stack([np.stack([s - w / 2 + k * w, np.full_like(k, h - dus) - t * ds, np.full_like(k, .04 + d) + .012 * np.sin(k * 21 + f[1]) * t], -1) for t in (0, .5, 1)]); kafes(S, mal, c.nok(q.reshape(-1, 3)).reshape(q.shape), U=np.stack([np.tile(k * w, (3, 1)), 1.4 + np.array([0, .5, 1])[:, None] * ds], -1), cift=True)
    boru(S, 'demir', c.nok([(s - w / 2, h - dus, .04 + d), (s + w / 2, h - dus, .04 + d)]), .013, 6, yog=.3)
    for x in (s - w / 2 + .05, s + w / 2 - .05): boru(S, 'demir', c.nok([(x, h - dus - .55, .02), (x, h - dus - .02, .04 + d)]), .011, 6, yog=.3)
def dukkan(D, s, w=2.6, h=2.55, tip='kepenk', h0=.0, tente_=None, tab=None, sove_=True, renk='mavi', der=.34):
    """dükkan ağzı: basık kemerli açıklık; kepenk (inik demir), ahsap (tahta kanatlar) ya da acik (sığ sergi nişi)"""
    S, c = D.S, D.c; K = Kemer(w, .34); a, b = s - w / 2, s + w / 2; hs = h - .34; de = der if tip != 'acik' else 1.15; D.ac(K.aciklik(s, h0, hs, 8), de, 'tas', None, ark={'kepenk': ('demir', de - .06), 'ahsap': ('ahsap', de - .10), 'acik': ('sivaduz', de)}[tip]); kemerTasi(S, c, K, s, hs, .34, .035, -.02, gen=.27); D.ort(K.dilim(s, hs, 6, .31)); n = max(3, int(round((hs - h0) / .36))); H = np.linspace(h0, hs, n + 1); lo, hi = [], []
    for i in range(n): u = .28 if i % 2 else .42; j = S.r.uniform(-.004, .004); lo += [[a - u, H[i], 0], [b, H[i], 0]]; hi += [[a, H[i + 1], .034 + j], [b + u, H[i + 1], .034 - j]]; D.ort(box(a - u + .02, H[i] - .001, b + u - .02, H[i + 1] + .001))
    kutular(S, 'tas', c, lo, hi, .009, ('arka',), ton=np.clip(.5 + S.r.normal(0, .1, len(lo)), .1, .9)); kutu(S, 'tas', c, a - .1, b + .1, h0 - .3, h0 + .04, -de, .10, .014, ('arka', 'alt')); ic = K.aciklik(s, h0, hs, 8)
    if tip == 'kepenk': duzlem(S, 'kepenk', c, ic, -de + .06, .6, uv=S.r.random(2)); kutular(S, 'demir', c, [[a, h0, -de], [b - .05, h0, -de], [a, h0 + .02, -de]], [[a + .05, hs + .1, -de + .11], [b, hs + .1, -de + .11], [b, h0 + .10, -de + .10]], .006, ('arka',), don=True); kutu(S, 'demir', c, s - .12, s + .12, h0 + .14, h0 + .17, -de + .06, -de + .10, .004, ('arka',))
    elif tip == 'ahsap':
        m = max(2, int(round(w / .62))); X = np.linspace(a, b, m + 1); duzlem(S, renk, c, ic.intersection(box(a, hs - .02, b, h + 1)), -de + .05, .5); duzlem(S, 'karanlik', c, ic, -de + .03, 2.)
        for x, y in zip(X[:-1], X[1:]): tahtalar(S, renk, c, x + .004, y - .004, h0 + .05, hs, -de + .10, .05, .15); kutular(S, renk, c, [[x + .03, q - .05, -de + .09] for q in (h0 + .3, (h0 + hs) / 2, hs - .25)], [[y - .03, q + .05, -de + .125] for q in (h0 + .3, (h0 + hs) / 2, hs - .25)], .005, ('arka',), don=renk != 'mavi')
        kutu(S, 'ahsap', c, a, b, hs - .05, hs + .04, -de + .02, -de + .15, .006, ('arka',), don=True); boru(S, 'demir', c.nok([(a + .1, (h0 + hs) / 2 + .13, -de + .14), (b - .1, (h0 + hs) / 2 + .13, -de + .14)]), .014, 6, yog=.3)
    else: # açık: içi görünen sığ dükkan
        duzlem(S, 'sivaduz', c, ic, -de, .5, ton=.35); zemin_ = Cerceve(c.nok([a, h0 + .02, 0]), c.a, -c.n, c.b); duzlem(S, 'parke', zemin_, box(0, 0, w, de), 0, .5)
        for i, y in enumerate((h0 + .55, h0 + 1.05, h0 + 1.55, h0 + 2.0)): kutu(S, 'ahsap', c, a + .02, b - .02, y - .03, y, -de, -de + .36, .004, ('arka',), don=True)
        for x in (a + .02, s - .02, b - .06): kutu(S, 'ahsap', c, x, x + .04, h0, h0 + 2.05, -de + .02, -de + .34, .004, ('arka',))
        S.engel(c, (a, h0, -de), (b, hs, -de + .5), 'ahsap'); S.raf.append((c, a, b, h0, de)); q = c.nok([(a - .1, 0, .1), (b + .1, 0, .1), (b + .1, 0, -de - .05), (a - .1, 0, -de - .05)]); S.oyuk.append(Polygon(q[:, [0, 2]]))
    if tente_: tente(S, c, s, h + .62, w + .7, mal=tente_, L=D.L)
    if tab is not None: tabela(S, c, s, h + (.78 if tente_ else .30), min(w, 2.4), .52, tab, d=.07, kal=.05)
def cumba(D, s, h, w=2.6, d=.85, hh=2.45, renk='mavi', destek='konsol', cat=True):
    """üst katta dışa taşan ahşap oda: konsollar, tahta parapet, pencereler, kiremit saçak"""
    S = D.S; c = D.c.kay(s, h, 0); W = w / 2; r = lambda n: np.clip(.5 + S.r.normal(0, .08, n), .1, .9); don = renk != 'mavi' and renk != 'yesil'
    for x in (-W + .2, 0, W - .2):
        if destek == 'konsol': konsol(S, c, x, -.17, d * .8, .55, .2)
        else: k = Cerceve(c.nok([x, 0, 0]), c.n, c.b); prizma(S, 'ahsap', k, [(0, -1.05), (.12, -1.05), (d * .92, -.28), (d * .92, -.17), (d * .78, -.17), (0, -.86)], .05, -.05, .006, arka=True); kutu(S, 'ahsap', c, x - .06, x + .06, -1.15, -.17, 0, .08, .006, ('arka',))
    kutu(S, 'ahsap', c, -W - .05, W + .05, -.17, 0, 0, d + .05, .01, ('arka',), don=True); X = [-W, W - .10]; kutular(S, renk, c, [[-W, 0, d - .10], [W - .10, 0, d - .10], [-W, 0, 0], [W - .10, 0, 0], [-W, hh - .14, d - .10], [-W, hh - .14, 0], [W - .10, hh - .14, 0], [-W, .86, d - .10], [-W, .86, 0], [W - .10, .86, 0]], [[-W + .10, hh, d], [W, hh, d], [-W + .10, hh, .10], [W, hh, .10], [W, hh, d], [-W + .10, hh, d], [W, hh, d], [W, .95, d + .025], [-W + .10, .95, d], [W, .95, d]], .006, (), ton=r(10))
    # ön ve yan yüzler: altta tahta pano, üstte pencere
    yuz = [(c.kay(0, 0, d - .02), -W + .10, W - .10, max(2, int(round((w - .2) / .72)))), (Cerceve(c.nok([W - .02, 0, 0]), -c.n, c.b), -d + .10, -.0, 1), (Cerceve(c.nok([-W + .02, 0, 0]), c.n, c.b), .0, d - .10, 1)]
    for k, a, b, n in yuz:
        tahtalar(S, renk, k, a, b, .0, .86, -.02, .03, .13); G = np.linspace(a, b, n + 1)
        for p, q in zip(G[:-1], G[1:]):
            dograma(S, k, p + .02, q - .02, .95, hh - .14, -.02, renk, kal=.045, en=.05, orta=0, yatay=(.70,))
            if S.r.random() < .45: z = .95 + (hh - 1.09) * .70; n2 = 7; kutular(S, renk, k, [[p + .07 + (q - p - .14) * i / n2 - .008, .99, -.015] for i in range(1, n2)] , [[p + .07 + (q - p - .14) * i / n2 + .008, z, .0] for i in range(1, n2)], .003, ('arka',), yog=.3); kutular(S, renk, k, [[p + .07, .99 + (z - .99) * i / 6 - .008, -.013] for i in range(1, 6)], [[q - .07, .99 + (z - .99) * i / 6 + .008, .004] for i in range(1, 6)], .003, ('arka',), yog=.3)
    if cat: # kiremit saçak
        y0, y1, t = hh + .52, hh + .06, d + .42; g = W + .32; P = lambda x, y, z: c.nok([x, y, z]); dortgen(S, 'kiremit', [P(-g, y1, t), P(g, y1, t), P(g, y0, 0), P(-g, y0, 0)], kafes=.5); dortgen(S, 'ahsap2', [P(-g, y0 - .06, 0), P(g, y0 - .06, 0), P(g, y1 - .06, t), P(-g, y1 - .06, t)], kafes=.6); kutu(S, 'ahsap', c, -g, g, y1 - .09, y1 + .03, t - .02, t + .015, .005, (), don=True)
        for x in (-g, g): k = Cerceve(P(x, 0, 0), c.n, c.b); prizma(S, 'ahsap', k, [(0, y0 - .09), (t, y1 - .09), (t, y1 + .03), (0, y0 + .03)], .018, -.018, .004, arka=True)
        for x in np.linspace(-W, W, max(3, int(w / .5))): k = Cerceve(P(x, 0, 0), c.n, c.b); prizma(S, 'ahsap', k, [(0, y0 - .16), (t - .04, y1 - .15), (t - .04, y1 - .06), (0, y0 - .06)], .035, -.035, .004, arka=True)
    S.engel(c, (-W, -.17, 0), (W, hh + .3, d), 'ahsap')
def balkon(D, s, h, w=2.2, d=.85, kapi_=True, renk='mavi', korkuluk='demir'):
    """taş konsollu küçük balkon"""
    S = D.S; c = D.c.kay(s, h, 0); W = w / 2; [konsol(S, c, x, -.14, d * .8, .5, .2) for x in np.linspace(-W + .2, W - .2, max(2, int(round(w / .9)) + 1))]; kutu(S, 'tas', c, -W, W, -.14, 0, 0, d, .014, ('arka',)); halka_ = [(0, 0), (0, .03), (.02, .05), (.02, .08)]
    if korkuluk == 'demir':
        for y in (.06, .98): boru(S, 'demir', c.nok([(-W + .05, y, 0), (-W + .05, y, d - .05), (W - .05, y, d - .05), (W - .05, y, 0)]), .014 if y > .5 else .010, 6, uc=False, yog=.4)
        T = [(x, d - .05) for x in np.linspace(-W + .05, W - .05, int(w / .115))] + [(e * (W - .05), z) for e in (-1, 1) for z in np.linspace(.08, d - .16, max(2, int(d / .13)))]
        for x, z in T: boru(S, 'demir', c.nok([(x, .0, z), (x, .98, z)]), .0065, 5, uc=False, yog=.25)
        for x, z in T[::2]: torna(S, 'demir', [(0, -.022), (.018, -.008), (.018, .008), (0, .022)], c.nok([x, .52, z]), 6, yog=.25)
    else: korkulukTas(S, c, -W, W, 0, .85, d - .01, .14)
    S.engel(c, (-W, -.14, 0), (W, 0, d)); S.engel(c, (-W, 0, d - .08), (W, 1.0, d), 'metal')
    if kapi_: pencere(D, s, h + .02, .95, 2.05, alin=True, parmak=False, kepenk=renk, dogr=renk, friz=False)
# ---- ev ----
def yanDuvar(S, D, uc_, y0, y1, der=5., mal=None):
    """komşudan yüksek kalan yan yüz. uc_: 0 baş, 1 son"""
    c = D.c; p = c.nok([D.L * uc_, 0, 0]); q = p - c.n * der; a, b = (p, q) if uc_ else (q, p); W = Duvar(S, (a[0], a[2]), (b[0], b[2]), y0, y1, mal or D.mal, .3, engel=False, tas=D.tas); W.bitir(); return W
def ev(S, p0, p1, y0, H, tip='kesme', ac=(), bant=(), sacak='sacak', par=.55, taban=.42, kos=(0, 0), yan=(None, None), kal=.6, geri=.0, engel=True):
    """sokak cephesi. ac: (tür, konum, ...sözlük) listesi; bant: silme yükseklikleri; yan: komşu cephe tepesi (dünya y) verilirse açıkta kalan yan yüz çizilir"""
    mal, tas = TIP.get(tip, (tip, None)); D = Duvar(S, p0, p1, y0, y0 + H, mal, kal, engel=engel, tas=tas); bos = []
    for q in ac:
        t, s, k = q[0], q[1], dict(q[2]) if len(q) > 2 else {}; mt = k.pop('m', 0); s = s * D.L if 0 < s < 1 and not mt else s
        if t == 'kapi': w = k.get('w', 1.15); tt = k.get('t', .30); bos.append((s - w / 2 - tt * 1.5, s + w / 2 + tt * 1.5)); kapi(D, s, w, **{a: v for a, v in k.items() if a != 'w'})
        elif t == 'dukkan': w = k.get('w', 2.6); bos.append((s - w / 2 - .45, s + w / 2 + .45)); dukkan(D, s, **k)
        elif t == 'pencere': pencere(D, s, **k)
        elif t == 'sade': pencereSade(D, s, **k)
        elif t == 'kucuk': from han import pencereKucuk; pencereKucuk(D, s, **k)
        elif t == 'cumba': cumba(D, s, **k)
        elif t == 'balkon': balkon(D, s, **k)
        elif t == 'kor': from han import korKemer; korKemer(D, s, **k)
        elif t == 'rozet': rozet(S, D.c, s, **k); D.ort(shapely.Point(s, k['h']).buffer(k['r'] * .9))
        elif t == 'tabela': tabela(S, D.c, s, **k)
        elif t == 'gecit': # içinden geçilen kemer
            from han import sove
            w, hs, K_, t_ = k['w'], k['hs'], k['K'], k.get('t', .40); K = Kemer(w, K_); D.ac(K.aciklik(s, 0, hs), k.get('der', kal), 'tas', gecit=True); kemerTasi(S, D.c, K, s, hs, t_, .05, -.02, iki=k.get('iki', 'bazalt')); D.ort(K.dilim(s, hs, 6, t_ - .02)); sove(S, D.c, s, w, 0, hs, t_ * .9, .05, D=D); bos.append((s - w / 2 - t_ * 1.4, s + w / 2 + t_ * 1.4)); [kutu(S, 'tas', D.c, *((s - w / 2 - t_ * 1.35, s - w / 2 + .03) if e < 0 else (s + w / 2 - .03, s + w / 2 + t_ * 1.35)), hs - .16, hs, -.02, .10, .010, ('arka',)) for e in (-1, 1)]
        elif t == 'bosluk': a, b, h0, h1 = s - k['w'] / 2, s + k['w'] / 2, k['h0'], k['h1']; D.ac(box(a, h0, b, h1), k.get('der', kal), 'tas', gecit=True); supur(S, 'tas', SOVE, D.c.nok([(a, h0, 0), (a, h1, 0), (b, h1, 0), (b, h0, 0)]), [-D.c.a, D.c.b, D.c.a], D.c.n); kutu(S, 'tas', D.c, a - .24, b + .24, h0 - .12, h0, -.02, .13, .014, ('arka',)); D.ort(box(a - .15, h0 - .1, b + .15, h1 + .15))
        elif t == 'ac': k['f'](D, s)
    D.bitir(); c = D.c; ust_ = H + (par if sacak and sacak != 'ahsap' else 0); S.cepheler.append((tuple(p0), tuple(p1), y0 + (H - .1 if sacak == 'ahsap' else H)))
    for i, e in ((0, -1), (1, 1)): k_ = Cerceve(c.nok([D.L * i, 0, 0 if e > 0 else -.45]), -c.n if e > 0 else c.n, c.b); duzlem(S, mal, k_, box(0, 0, .45, ust_), 0, 1.6, yog=.35) # uç yanakları: komşu evle arada boşluk kalmaz
    k_ = c.ters(D.L, -.32); gec = [affinity.scale(q[0], -1, 1, origin=(D.L / 2, 0)) for q in D.ac_ if q[2]]; duzlem(S, mal, k_, box(0, max(0, H - 3.2), D.L, ust_).difference(unary_union(gec)) if gec else box(0, max(0, H - 3.2), D.L, ust_), 0, 1.6, yog=.25) # tepe arka yüzü; geçitlerin önünü kapatmaz
    if taban:
        x = 0.
        for a, b in sorted(bos) + [(D.L, D.L)]:
            if a - x > .25: sira(S, 'tas2' if tip != 'tas2' else 'tas', c, x, a, 0, taban, .055, -.0, (.6, 1.15), taban, .014, .006, .12, uclar=True, ustac=True)
            x = max(x, b)
    for h in bant: silme(S, [p0, p1], y0 + h, 'ince' if h < 0 else 'kat')
    if sacak == 'ahsap': # geniş ahşap saçak, kiremit
        d = .62; y = H; dortgen(S, 'ahsap2', [c.nok([0, y - .02, 0]), c.nok([D.L, y - .02, 0]), c.nok([D.L, y - .14, d]), c.nok([0, y - .14, d])], kafes=.7); n = max(2, int(D.L / .55)); X = np.linspace(.12, D.L - .12, n)
        for x in X: k = Cerceve(c.nok([x, y, 0]), c.n, c.b); prizma(S, 'ahsap', k, [(-.02, -.14), (d - .05, -.25), (d - .02, -.14), (-.02, -.02)], .04, -.04, .005, arka=True)
        dortgen(S, 'kiremit', [c.nok([-.05, y - .06, d + .06]), c.nok([D.L + .05, y - .06, d + .06]), c.nok([D.L + .05, y + 1.0, -2.6]), c.nok([-.05, y + 1.0, -2.6])], kafes=.7); kutu(S, 'ahsap', c, -.05, D.L + .05, y - .17, y - .05, d, d + .03, .005, (), don=True)
    elif sacak:
        silme(S, [p0, p1], y0 + H - .43, sacak)
        if par: P = Duvar(S, p0, p1, y0 + H, y0 + H + par, mal, .3, engel=False, tas=tas); P.bitir(); harpusta(S, p0, p1, y0 + H + par, .36)
    for i in (0, 1):
        if kos[i]: q = c.nok([D.L * i, 0, 0]); (kose(S, q[0], q[2], (c.a[0], c.a[2]), y0 + (taban or 0), y0 + H - .43) if i == 0 else kose(S, q[0], q[2], (-c.n[0], -c.n[2]), y0 + (taban or 0), y0 + H - .43))
        if yan[i] is not None and yan[i] < y0 + H + (par if sacak != 'ahsap' else 0) - .05: yanDuvar(S, D, i, yan[i] - .1, y0 + H + (par if sacak and sacak != 'ahsap' else 0))
    return D
# ---- sokak kapısı ve geçit ----
def sokakKapisi(S, p0, p1, y0, H, w, hs, K, kal=1.7, iki='bazalt', t=.42, tip='kesme', s=None, tac='par', roz=True, engel=True):
    """sokağı kesen kemerli kapı: iki yüzü de işlenir"""
    mal, tas = TIP[tip]; D = Duvar(S, p0, p1, y0, y0 + H, mal, kal, tas=tas, engel=engel); s = D.L / 2 if s is None else s; k = Kemer(w, K); from han import sove; D.ac(k.aciklik(s, 0, hs), kal, 'tas'); c = D.c; q0, q1 = c.nok([D.L, 0, -kal]), c.nok([0, 0, -kal]); A = Duvar(S, (q0[0], q0[2]), (q1[0], q1[2]), y0, y0 + H, mal, kal, tas=tas, engel=False); A.ac(k.aciklik(D.L - s, 0, hs), kal, perv=False)
    for E, x in ((D, s), (A, D.L - s)):
        kemerTasi(S, E.c, k, x, hs, t, .05, -.02, iki=iki); E.ort(k.dilim(x, hs, 6, t - .02)); sove(S, E.c, x, w, 0, hs, t * .9, .05, D=E); kutu(S, 'tas', E.c, x - w / 2 - t * 1.35, x - w / 2 + .03, hs - .16, hs, -.02, .10, .010, ('arka',)); kutu(S, 'tas', E.c, x + w / 2 - .03, x + w / 2 + t * 1.35, hs - .16, hs, -.02, .10, .010, ('arka',))
        if roz and E.L - w > 1.6:
            for e in (-1, 1): r = min(.28, (E.L - w) / 6); rozet(S, E.c, x + e * (w / 2 + (E.L - w) / 4 + .05), hs + K * .75, r); E.ort(shapely.Point(x + e * (w / 2 + (E.L - w) / 4 + .05), hs + K * .75).buffer(r * .9))
        E.bitir(); a, b = E.c.nok([0, 0, 0]), E.c.nok([E.L, 0, 0]); silme(S, [(a[0], a[2]), (b[0], b[2])], y0 + H - .43, 'sacak')
        P = Duvar(S, (a[0], a[2]), (b[0], b[2]), y0 + H, y0 + H + .5, mal, .3, engel=False, tas=tas); P.bitir()
    m0, m1 = c.nok([0, 0, -kal / 2]), c.nok([D.L, 0, -kal / 2]); harpusta(S, (m0[0], m0[2]), (m1[0], m1[2]), y0 + H + .5, kal / 2 + .06, d=kal / 2 + .01, dis=.05); return D
# ---- süs ----
def kablo(S, a, b, sark=.35, r=.007, n=12, mal='kablo'):
    a, b = np.asarray(a, float), np.asarray(b, float); t = np.linspace(0, 1, n + 1); p = a + (b - a) * t[:, None]; p[:, 1] -= sark * 4 * t * (1 - t); boru(S, mal, p, r, 4, uc=False, yog=.12); return p
def ampul(S, p, mal='fenercam'): o = np.asarray(p, float); boru(S, 'kablo', [o, o - [0, .10, 0]], .012, 5, uc=False, yog=.2); torna(S, mal, [(0, -.235), (.022, -.225), (.035, -.195), (.028, -.155), (.014, -.125), (.014, -.10)], o, 8, yog=.3)
def oluk(S, c, s, y0, y1, r=.045, mal='oluk'):
    """yağmur borusu"""
    d = r + .05; boru(S, mal, c.nok([(s, y1, d), (s, y0 + .28, d), (s, y0 + .16, d + .05), (s, y0 + .10, d + .16)]), r, 10, uc=False); torna(S, mal, [(r, 0), (r * 2.1, .16), (r * 2.2, .26), (r * 2.0, .26), (r * .9, .06)], c.nok([s, y1 - .02, d]), 10)
    for y in np.arange(y0 + .7, y1 - .2, 1.7): torna(S, 'demir', [(r * 1.18, 0), (r * 1.18, .035)], c.nok([s, y, d]), 10, yog=.3); kutu(S, 'demir', c, s - .012, s + .012, y, y + .035, 0, d, .002, ('arka',), yog=.3)
    S.engel(c, (s - r, y0, 0), (s + r, y1, d + r), 'm:metal')
def golgelik(S, K, mal='bez1', sark=.45, n=12):
    """dört (ya da üç) nokta arasında gerilmiş bez; kenarlar içe kavisli"""
    K = np.asarray(K, float); K = np.r_[K, K[-1:]] if len(K) == 3 else K; u, v = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)); e = .10; uu = u + e * 4 * v * (1 - v) * (.5 - u) * 2 * .5; vv = v + e * 4 * u * (1 - u) * (.5 - v) * 2 * .5; P = K[0] * ((1 - uu) * (1 - vv))[..., None] + K[1] * (uu * (1 - vv))[..., None] + K[2] * (uu * vv)[..., None] + K[3] * ((1 - uu) * vv)[..., None]; f = S.r.random(4) * 6; P[..., 1] -= sark * 16 * u * (1 - u) * v * (1 - v) * .8 + .03 * np.sin(u * 14 + f[0]) * np.sin(v * 3 + f[1]) + .03 * np.sin(v * 12 + f[2]); w = np.linalg.norm(K[1] - K[0]); h = np.linalg.norm(K[3] - K[0]); kafes(S, mal, P, U=np.stack([u * w, v * h], -1), cift=True)
    for i in range(len(K)): o = P[[0, 0, -1, -1][i], [0, -1, -1, 0][i]]; boru(S, 'ip', [o, o + birim(o - P[n // 2, n // 2]) * [.35, 0, .35] + [0, .06, 0]], .008, 5, uc=False, yog=.2)
def camasir(S, a, b, n=5, sark=.18):
    """iki duvar arasında çamaşır ipi"""
    p = kablo(S, a, b, sark, .004, mal='ip'); y = birim((np.asarray(b, float) - a) * [1, 0, 1]); d = np.cross(y, YUK)
    for i in range(n):
        t = (i + .7 + S.r.uniform(-.15, .15)) / (n + .4); o = np.asarray(a, float) + (np.asarray(b, float) - a) * t; o[1] -= sark * 4 * t * (1 - t); w, h = S.r.uniform(.35, .62), S.r.uniform(.45, .85); u, v = np.meshgrid(np.linspace(-.5, .5, 7), np.linspace(0, 1, 7)); f = S.r.random(2) * 6; q = o + (u * w)[..., None] * y + (-v * h)[..., None] * YUK + (.05 * v * np.sin(u * 11 + f[0]) + .06 * v * np.sin(f[1]))[..., None] * d; kafes(S, S.r.choice(['bez1', 'bez2', 'bez3', 'bez4']), q, U=np.stack([u * w, v * h], -1), cift=True, yog=.6)
# ---- örtülü geçit ----
def ucUzat(L_, o, a, r, L, w, hs, K, pay=.05, dis=.012):
    """geçidin L ucunu cephe kemerinin arkasına pay kadar sokar: aradaki ince boşluktan gök görünmesin. L_: ekle() kayıtları"""
    e_ = Kemer(w, K).egri(60)
    for i, v in enumerate(L_):
        P, N = v[0], v[1]; q = P.astype(float) - o; t = q @ a; e = q @ r; h = q[:, 1]; uc = (t > L - .025) & (t < L + .035); dv = uc & (np.abs(np.abs(e) - w / 2) < .035) & (h > -.02) & (h < hs + .001); tz = uc & (h > hs + .001) & (np.min(np.hypot(e[:, None] - e_[None, :, 0], h[:, None] - hs - e_[None, :, 1]), 1) < .02 if uc.any() else uc)
        if not (dv | tz).any(): continue
        P = P.copy(); P[dv] += (a * pay + r * np.sign(e[dv])[:, None] * dis).astype('f4'); P[tz] += (a * pay - N[tz] * dis).astype('f4'); L_[i] = (P, *v[1:])
def gecit(S, p0, p1, w, y0, hs, K, mal='kesme', tip='kesme', zem='arnavut', takviye=(), ust=None, fenerler=(), engel=True, bitir=True):
    """p0-p1 ekseni boyunca tonozlu geçit: iki yan duvar, beşik tonoz, takviye kemerleri, zemin. ust: üst dolgu tepesi (engel için)"""
    bas = {k: len(v) for k, v in S.yig.items()}
    a = birim([p1[0] - p0[0], 0, p1[1] - p0[1]]); r = np.cross(a, YUK); L = float(np.hypot(p1[0] - p0[0], p1[1] - p0[1])); q = lambda t, e: (p0[0] + a[0] * t + r[0] * e, p0[1] + a[2] * t + r[2] * e); m_, tas = TIP.get(tip, (tip, None)); DD = []
    for (u, v) in ((q(0, -w / 2), q(L, -w / 2)), (q(L, w / 2), q(0, w / 2))): D = Duvar(S, u, v, y0, y0 + hs, m_, .4, tas=tas, engel=engel); DD.append(D)
    besik(S, mal, p0, p1, w, y0 + hs, K); besikEngel(S, p0, p1, w, y0 + hs, K, ust or y0 + hs + K + .4)
    for D in DD: silme(S, [(D.c.o[0], D.c.o[2]), tuple(D.c.nok([D.L, 0, 0])[[0, 2]])], y0 + hs - .1, 'ince')
    for t in takviye:
        o = q(t, 0); g = .5; c = Cerceve([o[0], y0 + hs, o[1]], r); kemerTasi(S, c.kay(0, 0, g / 2), Kemer(w - .44, K - .20), 0, 0, .5, 0, -g, arka=-g, gen=.3); [ayak(S, *q(t, e * (w / 2 - .11)), .5, .22, y0, y0 + hs, tuple(a), taban=False) for e in (-1, 1)]
    zemin(S, Polygon([q(-.0, -w / 2 - .1), q(L, -w / 2 - .1), q(L, w / 2 + .1), q(-.0, w / 2 + .1)]), y0, zem)
    for t in fenerler: o = q(t, 0); fener(S, o[0], y0 + hs + K - .95, o[1], ask=.55)
    if bitir:
        bitirHep(DD)
        for k_, v in S.yig.items():
            if k_[1] in (mal, m_, 'harc', 'tas'): b = bas.get(k_, 0); y = v[b:]; ucUzat(y, np.array([p0[0], y0, p0[1]]), a, r, L, w, hs, K); v[b:] = y
    return DD
def bitirHep(L): [D.bitir() for D in L]
# ---- kendi kendine düzenlenen ev ----
def evOto(S, p0, p1, y0, H=None, tip=None, alt=None, ust=None, renk=None, tab=None, **k):
    """cephe düzenini genişliğe göre kendisi kurar. alt: 'dukkan','kapi','ikidukkan','duz'; ust: 'pencere','cumba','balkon'"""
    r = S.r; L = float(np.hypot(p1[0] - p0[0], p1[1] - p0[1])); H = H or r.uniform(7.0, 9.4); tip = tip or r.choice(['kesme', 'kesme', 'kesme', 'moloz', 'sivatas', 'siva', 'kaba']); alt = alt or r.choice(['dukkan', 'kapi', 'kapi'] if L < 7 else ['dukkan', 'kapi', 'ikidukkan']); ust = ust or r.choice(['pencere', 'pencere', 'cumba', 'balkon']); renk = renk or r.choice(['mavi', 'mavi', 'ahsap2', 'yesil']); A = []; k2 = 3.45 + r.uniform(-.1, .2); sade = tip not in ('kesme', 'iri') or r.random() < .35
    x = .7
    if alt in ('dukkan', 'ikidukkan') and L > 3.6:
        w = min(2.7, L - 1.5) if alt == 'dukkan' else min(2.6, (L - 2.2) / 2); xs = [L * .5 if L < 4.6 else (w / 2 + .75 if r.random() < .5 else L - w / 2 - .75)] if alt == 'dukkan' else [w / 2 + .7, L - w / 2 - .7]
        for i, q in enumerate(xs): t = r.choice(['kepenk', 'ahsap', 'kepenk']); A.append(('dukkan', q, dict(w=w, h=2.5, tip=t, renk=renk if renk != 'ahsap2' else 'ahsap2', m=1, tente_=r.choice(['tente1', 'tente2', 'tente3']) if r.random() < .55 else None, tab=tab if i == 0 else None)))
        if alt == 'dukkan' and L > 5.4: q = L - 1.35 if xs[0] < L / 2 else 1.35; A.append(('kapi', q, dict(w=1.05, hs=1.95, t=.26, h0=.02, m=1)))
    elif alt == 'kapi':
        q = L * .5 if L < 4 else (1.7 if r.random() < .5 else L - 1.7); A.append(('kapi', q, dict(w=1.2 if L > 4 else 1.0, hs=2.0, t=.30, h0=.02, m=1))); g = [z for z in np.arange(1.3, L - .9, 2.1) if abs(z - q) > 1.75]; [A.append(('sade', z, dict(h=1.15, w=.85, hh=1.25, parmak=True, dogr='ahsap', m=1)) if r.random() < .6 else ('kucuk', z, dict(h=1.55, m=1))) for z in g]
    n = max(1, int((L - .5) // 2.35)); X = (np.arange(n) + .5) * L / n; yuk2 = min(1.55, H - k2 - 2.3); y = k2 + .95
    if ust == 'cumba' and L > 4.2: w = min(3.0, L - 1.4); A.append(('cumba', L / 2, dict(h=k2, w=w, renk=renk, destek=r.choice(['konsol', 'ahsap']), hh=min(2.4, H - k2 - 1.25), m=1))); X = [q for q in X if abs(q - L / 2) > w / 2 + .75]
    elif ust == 'balkon' and L > 3.4 and H - k2 > 4.0: i = int(np.argmin(np.abs(X - L / 2))); A.append(('balkon', X[i], dict(h=k2 + .25, w=min(2.4, L / n), renk=renk, m=1))); X = np.delete(X, i)
    for q in X:
        if sade or yuk2 < 1.3: A.append(('sade', q, dict(h=y, w=.95, hh=max(.9, yuk2), kepenk=renk if r.random() < .75 else None, dogr=renk, m=1)))
        else: A.append(('pencere', q, dict(h=y, w=.92, hh=yuk2, kepenk=renk if r.random() < .8 else None, dogr=renk, alin=H - y - yuk2 > 1.7, friz=False, m=1)))
    k.setdefault('bant', (k2 - .15,) if r.random() < .75 else ()); k.setdefault('sacak', 'ahsap' if tip in ('siva', 'sivatas', 'sivamavi') and r.random() < .55 else 'sacak'); D = ev(S, p0, p1, y0, H, tip, A, **k)
    if r.random() < .5: oluk(S, D.c, .16, 0, H - .5)
    dam(S, D, H); return D
def dam(S, D, H, olas=.6):
    """dam üstü siluet: baca, su deposu ve güneş paneli, çanak anten, direk"""
    r = S.r; c = D.c.kay(0, H, 0)
    for x in np.arange(1.2, D.L - .8, 2.6):
        if r.random() > olas: continue
        x = x + r.uniform(-.5, .5); d = -r.uniform(1.0, 2.6); t = r.choice(['baca', 'depo', 'canak', 'direk'], p=[.42, .2, .23, .15])
        if t == 'baca': h = r.uniform(1.1, 1.9); kutu(S, 'siva', c, x - .28, x + .28, 0, h, d - .24, d + .24, .012, ('alt',), yog=.4); kutu(S, 'tas', c, x - .35, x + .35, h, h + .09, d - .31, d + .31, .01, (), yog=.4); [kutu(S, 'kiremit', c, x + e - .09, x + e + .09, h + .09, h + .38, d - .09, d + .09, .01, ('alt',), yog=.3) for e in (-.14, .14)]
        elif t == 'depo': torna(S, 'oluk', [(0, .55), (.42, .58), (.47, .64), (.47, 1.62), (.42, 1.70), (0, 1.78)], c.nok([x, 0, d]), 18, yog=.4); [boru(S, 'demir', c.nok([(x + a, 0, d + b), (x + a, .6, d + b)]), .025, 6, yog=.2) for a in (-.33, .33) for b in (-.33, .33)]
        elif t == 'canak': f = r.uniform(-.7, .7); e = birim(c.n * np.cos(f) + c.a * np.sin(f) + c.b * .75); o = c.nok([x, 1.25, d]); boru(S, 'demir', c.nok([(x, 0, d - .05), (x, 1.22, d - .05)]), .022, 6, yog=.2); torna(S, 'oluk', [(0, 0), (.16, .02), (.30, .075), (.40, .14), (.415, .145), (.40, .125), (.30, .06), (.16, .005), (0, -.02)], o, 18, eksen=e, yog=.3); boru(S, 'demir', [o + e * .02, o + e * .42], .010, 5, yog=.2)
        else: h = r.uniform(1.8, 3.0); boru(S, 'demir', c.nok([(x, 0, d), (x, h, d)]), .018, 6, yog=.2); [boru(S, 'demir', c.nok([(x - w, h - .1 - i * .16, d), (x + w, h - .1 - i * .16, d)]), .007, 4, yog=.1) for i, w in enumerate((.26, .34, .42, .5))]
def dizi(S, p0, p1, y0, gen, ayar, tepe=(None, None), uza=(.15, .15), **ort):
    """bir sokak kenarını evlere böler. gen: ev genişlik payları, ayar: ev başına sözlük. uza: içbükey köşelerde komşunun içine taşma"""
    p0, p1 = np.array(p0, float), np.array(p1, float); e_ = (p1 - p0) / np.linalg.norm(p1 - p0); p0, p1 = p0 - e_ * uza[0], p1 + e_ * uza[1]; t = np.r_[0, np.cumsum(gen)] / np.sum(gen); r = S.r; HH = [a.get('H') or r.uniform(6.9, 9.4) for a in ayar]; n = len(ayar); d = (p1 - p0) / np.linalg.norm(p1 - p0); nr = np.array([-d[1], d[0]]); out = []
    for i, a in enumerate(ayar):
        a = dict(ort, **a); a['H'] = HH[i]; g = a.pop('oyna', None); g = (0. if (i == 0 and uza[0] == 0) or (i == n - 1 and uza[1] == 0) else r.uniform(-.10, .10)) if g is None else g; yy = a.pop('y0', y0); st = lambda j: (tepe[0] if j < 0 else tepe[1]) if j < 0 or j >= n else ayar[j].get('y0', y0) + HH[j]
        out.append(evOto(S, p0 + (p1 - p0) * t[i] + nr * g, p0 + (p1 - p0) * t[i + 1] + nr * g, yy, yan=(st(i - 1), st(i + 1)), **a))
    return out
