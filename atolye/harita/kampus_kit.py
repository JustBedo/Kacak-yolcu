# Kampüs parçaları: çağdaş fakülte cephesi, oda, tavan ışığı, cam bölme, çit, tabela, uçak
from esya import *
from bitki import agac, otlar, kartlar, cali
from shapely.geometry import LineString
Y1 = 2.1 # üst kot; 12 basamak
def govdeKutu(S, x0, x1, y0, y1, z0, z1, m='tas'): S.kati.append((m, np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float)))
def kasaDk(S, mal, x0, x1, y0, y1, z0, z1, pah=.01, yok=(), m=None, **q):
    """dünya eksenlerinde pahlı kutu; m verilirse engel de koyar"""
    kutu(S, mal, Cerceve([0, 0, 0], [1, 0, 0]), x0, x1, y0, y1, z0, z1, pah, yok, **q)
    if m: govdeKutu(S, x0, x1, y0, y1, z0, z1, m)
def camli(S, c, a, b, h0, h1, d=-.22, dik=1.2, yatay_=(), mal='antrasit', cam='camfak', kal=.06):
    """doğramalı camekân: c çerçevesinde a-b, h0-h1"""
    if cam: duzlem(S, cam, c, box(a, h0, b, h1), d, 0)
    n = max(1, int(round((b - a) / dik))); X = np.linspace(a, b, n + 1); Y = [h0, *yatay_, h1]
    lo = [[x - kal / 2, h0, d - .02] for x in X] + [[a, y - kal / 2, d - .02] for y in Y]; hi = [[x + kal / 2, h1, d + .07] for x in X] + [[b, y + kal / 2, d + .065] for y in Y]; kutular(S, mal, c, lo, hi, .005, ('arka',), yog=.4)
def modern(S, p0, p1, y0, H=12.6, alt='cam', gecit=(), kapi_=(), tip='panel', kat=3.7, sacak=1.0, ust=True, yan=True, mal2='beyaz', tabela_=None, pen=True, uc=(1, 1), sus='panelturuncu'):
    """fakülte cephesi: camlı zemin katı ve kolonlar, dar dik pencereli iki kat, geri çekilmiş camlı üst kat, ince çıkma dam.
    uc: uçlar (1 içe dönen köşe, -1 dışa dönen köşe, 0 düz devam). gecit: [(konum, en, yükseklik[, taban])] içinden geçilen açıklıklar; kapi_: [konum] camlı giriş kapıları"""
    D = Duvar(S, p0, p1, y0, y0 + kat, mal2, .5, kafes_=1.2); c, L = D.c, D.L; dolu = []
    for s, w, h, *_ in gecit: D.ac(box(s - w / 2, 0, s + w / 2, h), .5, mal2, gecit=True); dolu.append((s - w / 2 - .25, s + w / 2 + .25)); kutular(S, 'panelpetrol', c, [[s - w / 2 - .22, 0, -.02], [s + w / 2, 0, -.02], [s - w / 2 - .22, h, -.02]], [[s - w / 2, h, .12], [s + w / 2 + .22, h, .12], [s + w / 2 + .22, h + .26, .12]], .01, ('arka',))
    for s in kapi_:
        w, h = 2.2, 2.5; D.ac(box(s - w / 2, 0, s + w / 2, h), .30, mal2, 'camfak'); dolu.append((s - w / 2 - .3, s + w / 2 + .3)); camli(S, c, s - w / 2, s + w / 2, .03, h - .03, -.28, w / 2, (2.12,)); kutular(S, 'aluminyum', c, [[s - .16, .95, -.22], [s + .13, .95, -.22]], [[s - .13, 1.25, -.17], [s + .16, 1.25, -.17]], .008, (), yog=.3); kutu(S, 'aluminyum', c, s - w / 2 - .3, s + w / 2 + .3, h + .18, h + .28, 0, 1.25, .012, ('arka',))
    n = max(1, int(round(L / 3.4))); X = np.linspace(0, L, n + 1)
    if alt != 'duz':
        for a, b in zip(X[:-1], X[1:]):
            a, b = a + .34, b - .34
            if any(a < v and b > u for u, v in dolu) or b - a < 1: continue
            t = .18 if alt == 'cam' else 1.2; a, b = a - .10, b + .10; D.ac(box(a, t, b, kat - .32), .24, mal2, 'camfak'); camli(S, c, a, b, t, kat - .32, -.22, 1.35, (kat - 1.1,)); kutu(S, 'aluminyum', c, a - .03, b + .03, t - .05, t, -.02, .06, .008, ('arka',))
    D.bitir(); kutu(S, 'antrasit', c, 0, L, 0, .12, 0, .015, .003, ('arka', 'alt'), yog=.3) if not gecit and not kapi_ else None
    for x in X[1:-1]:
        if not any(u - .2 < x < v + .2 for u, v in dolu): kutu(S, 'beton', c, x - .22, x + .22, 0, kat - .02, 0, .20, .02, ('arka', 'alt')); S.engel(c, (x - .22, 0, 0), (x + .22, kat, .20))
    U = H - 2.5 if ust else H; W = Duvar(S, p0, p1, y0 + kat, y0 + U, tip, .5, kafes_=1.4, engel=False); k = W.c; S.engel(k, (0, 0, -.5), (L, U - kat, 0)); kh = (U - kat) / max(1, round((U - kat) / 3.4)); m = max(1, int(round(L / 1.2))); lo, hi = [], []
    if pen:
        for j in range(int(round((U - kat) / kh))):
            if j: continue
            for i in range(m): # iki katı kesintisiz geçen dar dik pencereler
                x = L * (i + .5) / m; e = min(.31, L / m * .26); t = U - kat - .42; W.ac(box(x - e, .42, x + e, t), .20, tip, 'camfak'); r_ = np.arange(1, round((U - kat) / kh)) * kh
                for v in r_: lo.append([x - e, v - .16, -.195]); hi.append([x + e, v + .16, -.17])
                lo += [[x - e, .42, -.195], [x + e - .035, .42, -.195]]; hi += [[x - e + .035, t, -.14], [x + e, t, -.14]]
        kutular(S, 'antrasit', k, lo, hi, .003, ('arka',), yog=.3)
    W.bitir(); kutu(S, 'aluminyum', c, 0, L, kat - .06, kat + .06, -.02, .10, .008, ('arka',))
    if ust: # geri çekik cam kat
        t = c.kay(0, U, 0); kutu(S, 'beton', t, 0, L, -.06, .10, -.9, .06, .01, ('arka',)); camli(S, t, -.85 * uc[0], L + .85 * uc[1], .1, H - U, -.85, 1.7); [kutu(S, 'beton', t, x - .09, x + .09, .1, H - U, -.40, -.22, .008, (), yog=.4) for x in X[1:-1]]
    e0, e1 = 0, sacak if uc[1] < 0 else 0; kutu(S, 'beyaz', c, -e0, L + e1, H, H + .26, -1.2, sacak, .02, ('arka',)); a_ = Cerceve(c.nok([0, H - .005, 0]), c.a, c.n, -c.b); a_ = Cerceve(c.nok([L + e1, H - .005, 0]), -c.a, c.n) ; duzlem(S, 'lambri', a_, box(0, -1.1, L + e1 + e0, sacak - .06), 0, 1.5)
    if tabela_: harfler(S, c, L / 2, kat + .35, tabela_)
    S.cepheler.append((tuple(p0), tuple(p1), y0 + H)); return D
def harfler(S, c, s, h, no, w=3.6, hh=.9): kutu(S, 'antrasit', c, s - w / 2 - .06, s + w / 2 + .06, h - .06, h + hh + .06, .10, .17, .01, ('arka',)); panoYuz(S, c, s, h, w, hh, no, .175)
def panoYuz(S, c, s, h, w, hh, no, d): 
    """kampüs tabela sayfasındaki no'lu göz (2 sütun x 8 satır)"""
    i, j = no % 2, no // 2; P = c.nok([(s - w / 2, h, d), (s + w / 2, h, d), (s + w / 2, h + hh, d), (s - w / 2, h + hh, d)]); U = np.array([[i, j + 1], [i + 1, j + 1], [i + 1, j], [i, j]], float) * [.5, .125]; U[:, 1] = -U[:, 1]
    S.ekle('ktabela', P, np.tile(c.n, (4, 1)), U, [[0, 1, 2], [0, 2, 3]], np.array([[0, 0], [w, 0], [w, hh], [0, hh]]), yog=.6)
def yildizSus(S, c, s, h, r, d=.02, mal='beyaz'): # sekiz köşeli yıldız: kendi süsümüz
    prizma(S, mal, c, yildiz(8, r, r * .72, (s, h)), d + .05, d - .02, .012); prizma(S, 'panelpetrol', c, yildiz(8, r * .74, r * .53, (s, h)), d + .075, d + .03, .008); prizma(S, mal, c, yildiz(8, r * .40, r * .29, (s, h)), d + .095, d + .05, .006)
def yildizBant(S, c, a, b, h, r=.34, **q): n = max(1, int((b - a) / (r * 2.3))); [yildizSus(S, c, a + (b - a) * (i + .5) / n, h, r, **q) for i in range(n)]
def led(S, x, y, z, w=1.2, d=.28, guc=1.5, isik=True):
    """tavana gömük ışık paneli"""
    duzlem(S, 'ledisik', Cerceve([x, y - .012, z], [1, 0, 0], [0, 0, 1], [0, -1, 0]), box(-w / 2, -d / 2, w / 2, d / 2), 0, 0); c = Cerceve([x, y, z], [1, 0, 0], [0, 0, 1], [0, -1, 0]); kutular(S, 'aluminyum', c, [[-w / 2 - .03, -d / 2 - .03, 0], [-w / 2 - .03, d / 2, 0], [-w / 2 - .03, -d / 2, 0], [w / 2, -d / 2, 0]], [[w / 2 + .03, -d / 2, .02], [w / 2 + .03, d / 2 + .03, .02], [-w / 2, d / 2, .02], [w / 2 + .03, d / 2, .02]], .003, ('arka',), yog=.3)
    if isik: S.isik.append(dict(tip='led', yer=[float(x), float(y - .25), float(z)], renk=[1., .95, .86], guc=float(guc), menzil=9.))
def oda(S, x0, z0, x1, z1, y, h, ac=(), zem='terrazo', duv='badana', tavan='badana', isik=None, delik=None, etek='antrasit', kal=.3, on='', tavanEngel=True):
    """içi görünen oda. ac: [(duvar, konum (dünya x ya da z), en, yükseklik, kalınlık[, taban])]; duvar: k g d b; delik: tavanda açıklık (x,z) çokgeni"""
    K = dict(k=((x0, z0), (x1, z0)), d=((x1, z0), (x1, z1)), g=((x1, z1), (x0, z1)), b=((x0, z1), (x0, z0))); R = {}
    for ad, (a, b) in K.items():
        if ad in on: continue
        D = Duvar(S, a, b, y, y + h, duv, kal, kafes_=1.2); bos = []
        for q in ac:
            if q[0] != ad: continue
            s = dict(k=q[1] - x0, d=q[1] - z0, g=x1 - q[1], b=z1 - q[1])[ad]; t = q[5] if len(q) > 5 else 0; gc = t < .3 or len(q) > 6; D.ac(box(s - q[2] / 2, t, s + q[2] / 2, q[3]), q[4], duv, gecit=gc); w = q[2] / 2
            kutular(S, 'lambri', D.c, [[s - w - .09, t, -.01], [s + w, t, -.01], [s - w - .09, q[3], -.01]], [[s - w, q[3], .035], [s + w + .09, q[3], .035], [s + w + .09, q[3] + .09, .035]], .006, ('arka',), yog=.4)
            if t < .3: bos.append((s - w - .09, s + w + .09))
        D.bitir(); x = 0.
        for a_, b_ in sorted(bos) + [(D.L, D.L)]:
            if a_ - x > .1: kutu(S, etek, D.c, x, a_, 0, .11, -.01, .018, .004, ('arka', 'alt'), yog=.3)
            x = b_
        R[ad] = D
    zemin(S, box(x0, z0, x1, z1), y, zem, 1.6); T = box(x0, z0, x1, z1); T = T.difference(delik) if delik is not None else T; duzlem(S, tavan, Cerceve([0, y + h, 0], [1, 0, 0], [0, 0, 1], [0, -1, 0]), T, 0, 1.6)
    if tavanEngel: [S.kati.append(('siva', np.concatenate([np.c_[v[:, 0], np.full(len(v), q), v[:, 1]] for q in (y + h, y + h + .3)]))) for w in parca(T) for v in disbukey(w)]
    for q in isik or (): led(S, q[0], y + h, q[1], *q[2:])
    return R
def esik(S, x0, x1, z0, z1, y, mal='granit'): zemin(S, box(x0, z0, x1, z1), y, mal, 1.)
def basamak(S, p0, p1, y0, n=12, yuk=.175, gen=.42, yan=False, mal='granit'):
    """tek parça taş basamaklar, ucunda koyu şerit"""
    c, L = cephe(p0, p1, y0)
    for i in range(n): kutu(S, mal, c, 0, L, i * yuk - .3, (i + 1) * yuk, -n * gen - .05 if i == n - 1 else -(i + 1) * gen - .08, -i * gen, .010, ('arka', 'alt'), yog=.7); kutu(S, 'antrasit', c, .05, L - .05, (i + 1) * yuk - .001, (i + 1) * yuk + .003, -i * gen - .09, -i * gen - .04, .001, ('alt',), yog=.2); S.engel(c, (0, 0 if i else -.2, -(i + 1) * gen), (L, (i + 1) * yuk, -i * gen))
    if yan: # iki yanda dolu taş yanak
        for a, b in ((-.16, 0), (L, L + .16)):
            g = Cerceve(c.nok([a, 0, 0]), -c.n, c.b); T = n * gen; Y = n * yuk; prizma(S, 'betonkaba', g, [(-.1, 0), (T, 0), (T, Y + .1), (T - .1, Y + .1), (-.1, .22)], (a - b) if g.n @ c.a > 0 else (b - a), 0, .01, arka=True) if False else None
            q = [(-.1, -.1), (T, -.1), (T, Y + .12), (T - .2, Y + .12), (-.1, .24)]; e = Cerceve(c.nok([b, 0, 0]), -c.n, c.b); f = Cerceve(c.nok([a, 0, 0]), c.n, c.b); z = Cerceve(c.nok([b, 0, 0]), -c.n, c.b)
            z, w = (z, b - a) if z.n @ c.a > 0 else (Cerceve(c.nok([a, 0, 0]), -c.n, c.b), b - a); prizma(S, 'beton', z, q, 0, -w, .012, arka=True); S.kati.append(('tas', np.concatenate([z.nok(np.c_[np.array(q), np.full(5, -d)]) for d in (0, w)])))
    return c, L
def tirabzan(S, a, b, h=.95, ara=1.4, mal='aluminyum', cam=False, engel=True):
    """a'dan b'ye (dünya) korkuluk"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm((b - a)[[0, 2]]); n = max(1, int(round(L / ara))); u = np.array([0, h, 0.]); boru(S, mal, [a + u, b + u], .024, 8, yog=.4); boru(S, mal, [a + u * .52, b + u * .52], .012, 6, yog=.3); [boru(S, mal, [a + (b - a) * i / n, a + (b - a) * i / n + u], .02, 6, yog=.3) for i in range(n + 1)]
    if engel: v = birim(np.cross(b - a, YUK)) * .04; S.kati.append(('y:metal', np.array([p + v * s + q for p in (a, b) for s in (-1, 1) for q in (0 * u, u)])))
def cit(S, a, b, y=0., h=2.0, taban=.5):
    """alçak taş duvar üstünde siyah demir çit; üstünden atlanmaz"""
    c, L = cephe(a, b, y); kutu(S, 'betonkaba', c, 0, L, -.3, taban, -.15, .15, .015, ('alt',)); kutu(S, 'beton', c, -.03, L + .03, taban, taban + .08, -.2, .2, .012, ()); n = max(1, int(L / 2.6)); X = np.linspace(.1, L - .1, n + 1); [kutu(S, 'antrasit', c, x - .035, x + .035, taban, h, -.035, .035, .006, ('alt',), yog=.3) for x in X]
    kutular(S, 'antrasit', c, [[.1, q, -.02] for q in (taban + .22, h - .14)], [[L - .1, q + .04, .02] for q in (taban + .22, h - .14)], .004, (), yog=.3); s = np.arange(.24, L - .1, .14); kutular(S, 'antrasit', c, np.c_[s - .009, np.full(len(s), taban + .15), np.full(len(s), -.009)], np.c_[s + .009, np.full(len(s), h - .02), np.full(len(s), .009)], .002, ('ust', 'alt'), yog=.12)
    S.engel(c, (0, -.3, -.15), (L, taban + .08, .15)); S.engel(c, (0, 0, -.12), (L, 9., .12), 'y:metal')
def halkaLamba(S, x, z, y, h=4.6):
    """ince direkte halka başlı kampüs lambası"""
    o = np.array([x, y, z], float); torna(S, 'beton', [(.20, 0), (.20, .08), (.12, .10), (0, .10)], o, 16); torna(S, 'beyaz', [(.055, .08), (.045, h - .5), (.035, h)], o, 12); f = np.linspace(0, 2 * np.pi, 29); r = .42; boru(S, 'beyaz', o + np.c_[np.cos(f) * r, h + r + np.sin(f) * r - .03, np.zeros(29)], .045, 8, kapali=False, yog=.4); boru(S, 'ledisik', o + np.c_[np.cos(f) * (r - .05), h + r + np.sin(f) * (r - .05) - .03, np.zeros(29)], .018, 6, yog=.3)
    S.donel(o, [(.10, 0), (.06, h)], 'm:metal', 8); S.engel(Cerceve(o, [1, 0, 0]), (-.12, 0, -.12), (.12, h, .12), 'y:metal')
def totem(S, x, z, y, don, no, h=2.2, w=.95):
    c = yer(x, y, z, don); p = Polygon(np.r_[[(-w / 2, 0), (w / 2, 0), (w / 2, h - .3)], np.c_[w / 2 - .3 + np.cos(np.linspace(0, np.pi / 2, 7)) * .3, h - .3 + np.sin(np.linspace(0, np.pi / 2, 7)) * .3][1:], [(-w / 2, h)]]); w2 = w - .12; prizma(S, 'beyaz', c, np.asarray(p.exterior.coords)[:-1], .09, -.09, .01, arka=True); kutu(S, 'panelpetrol', c, -w / 2 - .01, w / 2 + .01, 0, .35, -.10, .10, .01, ('alt',)); [panoYuz(S, q, 0, h - .72 - .30 * i, w2, w2 / 4, n, .096) for q in (c, c.ters(0, 0)) for i, n in enumerate(no if hasattr(no, '__len__') else (no,))]; S.engel(c, (-w / 2, 0, -.09), (w / 2, h, .09), 'metal')
def halkaBahce(S, x, z, y, r=2.2, h=.48, ic='cim'):
    """beyaz halka duvar içinde yeşillik; oturulur, siper olur"""
    o = np.array([x, y, z], float); torna(S, 'beyaz', [(r, -.05), (r, h - .03), (r - .03, h), (r - .33, h), (r - .36, h - .03), (r - .36, h - .16)], o, 40); duzlem(S, ic, yatay(o + [0, h - .12, 0]), Polygon(cember(32, r - .34)), 0, .5); S.donel(o, [(r, 0), (r, h)], 'tas', 16)
def gencAgac(S, x, z, y, boy=4.6, tohum=1, kazik=True):
    """yeni dikilmiş ağaç: ince gövde, yuvarlak seyrek taç, destek kazıkları"""
    r = np.random.default_rng(tohum); t = boy * .72; k = boy * .2; tac = ((0, t, 0, k * 1.15, k), (k * .55, t - k * .3, k * .3, k * .8, k * .65), (-k * .5, t - k * .1, -k * .45, k * .8, k * .7), (.05, t + k * .75, 0, k * .7, k * .7)); agac(S, x, z, y, tac, boy * .42, .075 * boy / 4.6, .2, tohum, .48, 520)
    if kazik: [boru(S, 'ahsap', [[x + a, y, z], [x + a * .55, y + 1.5, z]], .028, 6, yog=.3) for a in (-.42, .42)]
    S.donel([x, y, z], [(.10, 0), (.08, 3.)], 'm:ahsap', 8); S.engel(Cerceve([x, y, z], [1, 0, 0]), (-.12, 0, -.12), (.12, 3, .12), 'y:ahsap')
def servi(S, x, z, y, h=5., tohum=1):
    """koyu, sivri iğne yapraklı: üst üste taç yuvarlakları"""
    n = 6; agac(S, x, z, y, tuple((0.0, .9 + (h - 1.2) * i / n, 0.0, (1.15 - i * .16) * h / 5, .62 * h / 5) for i in range(n)), .5, .085, .2, tohum, .42, 900); S.donel([x, y, z], [(.12, 0), (.1, 2.5)], 'm:ahsap', 8); S.engel(Cerceve([x, y, z], [1, 0, 0]), (-.3, 0, -.3), (.3, 2.5, .3), 'y:ahsap')
def bantlar(S, L, y): # boyalı zemin şeritleri: [(x0, z0, x1, z1, malzeme)]
    for i, (*k, m) in enumerate(L): p = box(*k) if len(k) == 4 else k[0]; duzlem(S, m, yatay([0, y + .005 + .0015 * i, 0]), affinity.scale(p, 1, -1, origin=(0, 0)), 0, 1.6)
def daire(x, z, r, r0=0.): p = Polygon(cember(48, r)); p = p.difference(Polygon(cember(48, r0))) if r0 else p; return affinity.translate(p, x, z)
def ucak(S, x, z, y, don=0.):
    """alçak kanatlı iki kişilik eğitim uçağı: gövde, kanat, kuyruk, kabin camı, pervane, iniş takımı (kendi çizimimiz)"""
    c = yer(x, y, z, don); f = np.linspace(0, 2 * np.pi, 25); V = lambda s, h, d: c.nok(np.stack([s, h, d], -1))
    G = np.array([(3.05, .10, .12, 1.12), (2.95, .30, .30, 1.12), (2.55, .44, .42, 1.13), (1.7, .52, .50, 1.14), (.9, .56, .56, 1.16), (0, .56, .58, 1.18), (-.8, .50, .50, 1.22), (-1.8, .34, .34, 1.28), (-2.9, .20, .22, 1.34), (-3.9, .10, .14, 1.40), (-4.15, .03, .06, 1.42)]) # (boyuna yer, yarı en, yarı yükseklik, orta yükseklik); burun -d yönünde değil +d
    P = np.stack([np.stack([np.cos(f) * a, h + np.sign(np.sin(f)) * np.abs(np.sin(f)) ** .8 * b, np.full(25, d)], -1) for d, a, b, h in G]); Q = c.nok(P.reshape(-1, 3)).reshape(P.shape); n0 = np.cross(Q[3, 1] - Q[3, 0], Q[4, 0] - Q[3, 0]); kafes(S, 'ucakbeyaz', Q, ters=bool(n0 @ (Q[3, 0] - c.nok([0, G[3, 3], G[3, 0]])) < 0))
    for a, b in zip(G[:-1], G[1:]): S.kati.append(('metal', c.nok(np.array([[np.cos(t) * q[1], q[3] + np.sin(t) * q[2], q[0]] for q in (a, b) for t in np.arange(8) * np.pi / 4]))))
    k = np.array([(1.75, .10, .02), (1.45, .40, .30), (.8, .50, .52), (.1, .50, .56), (-.6, .42, .40), (-1.3, .20, .10), (-1.5, .05, .01)]); t = np.linspace(0, np.pi, 13); P = np.stack([np.stack([np.cos(t) * a, 1.50 + np.sin(t) * b, np.full(13, d)], -1) for d, a, b in k]); Q = c.nok(P.reshape(-1, 3)).reshape(P.shape); n0 = np.cross(Q[2, 1] - Q[2, 0], Q[3, 0] - Q[2, 0]); kafes(S, 'camfak', Q, ters=bool(n0 @ (Q[2, 6] - c.nok([0, 1.2, .8])) < 0)); S.kati.append(('metal', Q[1:6].reshape(-1, 3)[::2]))
    for i in (1, 3, 5): boru(S, 'ucakbeyaz', c.nok(np.stack([np.cos(t) * k[i, 1] * 1.01, 1.50 + np.sin(t) * k[i, 2] * 1.01, np.full(13, k[i, 0])], -1)), .022, 6, yog=.3)
    def kanat(d0, h0, uz, kok, uc, kal, geri, yuk, mal='ucakbeyaz', dik=False): # iki yana (ya da yukarı) uzanan yüzey
        u = np.linspace(0, 1, 13); pr = np.r_[np.c_[u, .6 * np.sqrt(u) - .126 * 5 * u / 5 - .35 * u ** 2 + .10 * u ** 3 - .224 * u], np.c_[u, -(.6 * np.sqrt(u) - .126 * u - .35 * u ** 2 + .10 * u ** 3 - .224 * u) * .6][::-1][1:]]
        for e in ((1,) if dik else (-1, 1)):
            R = []
            for v in (0, .55, .97, 1.0):
                w = (kok + (uc - kok) * v) * (1 if v < 1 else .7); q = pr * [w, kal * (1 if v < 1 else .15)]; d = d0 - geri * v - q[:, 0]; g = q[:, 1]; R.append(np.stack([g, np.full(len(q), h0 + uz * v), d], -1) if dik else np.stack([np.full(len(q), e * uz * v), h0 + yuk * v + g, d], -1))
            P = np.stack(R); Q = c.nok(P.reshape(-1, 3)).reshape(P.shape); m = Q[1].mean(0); n0 = np.cross(Q[1, 5] - Q[1, 4], Q[2, 4] - Q[1, 4]); kafes(S, mal, Q, ters=bool(n0 @ (Q[1, 4] - m) < 0)); uc_ = Q[-1]; S.kati.append(('metal', Q[[0, -2]].reshape(-1, 3)[::2]))
            i = np.arange(1, len(uc_) - 1); nn = birim(np.cross(uc_[5] - uc_[0], uc_[12] - uc_[0])); T = np.c_[np.zeros_like(i), i, i + 1]; dis = uc_.mean(0) - Q[0].mean(0); T = T if nn @ dis > 0 else T[:, ::-1]; S.ekle(mal, uc_, np.tile(birim(dis), (len(uc_), 1)), uc_[:, :2], T, np.c_[np.arange(len(uc_)) * .01, np.zeros(len(uc_))])
    kanat(1.15, .86, 4.9, 1.45, .95, .20, .15, .42); kanat(-3.15, 1.42, 1.65, .85, .60, .09, .12, .02); kanat(-2.95, 1.45, 1.35, 1.15, .62, .10, .55, 0, 'ucakmavi', True)
    for e in (-1, 1): kutu(S, 'ucakmavi', c, e * .575 - .008, e * .575 + .008, 1.10, 1.24, -.6, 1.6, .003, (), yog=.3)
    o = c.nok([0, 1.12, 3.0]); torna(S, 'ucakmavi', [(.17, 0), (.165, .10), (.11, .24), (.03, .33), (0, .34)], o, 18, eksen=c.n)
    for i in (0, 1): a = i * np.pi + .5; u = np.array([np.cos(a), np.sin(a)]); q = np.array([[-.05, .05], [.05, .05], [.075, .55], [.03, .90], [-.03, .90], [-.07, .5]]); R_ = np.array([[u[1], u[0]], [-u[0], u[1]]]); prizma(S, 'antrasit', c.kay(0, 1.12, 0), (q @ R_.T)[::-1] if np.linalg.det(R_) < 0 else q @ R_.T, 3.10, 3.075, .004, arka=True)
    for sx, d, hh in ((-1.05, .55, .86), (1.05, .55, .86), (0, 2.35, .72)):
        boru(S, 'aluminyum', c.nok([(sx * .92, hh, d), (sx, .22, d)]), .035, 8, yog=.4); torna(S, 'lastik', [(.08, -.06), (.17, -.065), (.205, -.04), (.21, 0), (.205, .04), (.17, .065), (.08, .06)], c.nok([sx + .0, .21, d]), 20, eksen=c.a, yog=.4); torna(S, 'aluminyum', [(0, .045), (.085, .045), (.09, .0)][::-1], c.nok([sx, .21, d]), 14, eksen=c.a, yog=.3); S.engel(c, (sx - .08, 0, d - .2), (sx + .08, hh, d + .2), 'metal')

def camliAlcak(S, p0, p1, y0, h, gecit=()):
    """tek katlı camlı bağlantı yapısı"""
    D = Duvar(S, p0, p1, y0, y0 + h, 'beyaz', .5, kafes_=1.2); c, L = D.c, D.L; bos = [(s - w / 2 - .3, s + w / 2 + .3) for s, w, u in gecit]; [D.ac(box(s - w / 2, 0, s + w / 2, u), .5, 'beyaz', gecit=True) for s, w, u in gecit]; x = 0.
    for a, b in bos + [(L, L)]:
        n = int(max(0, a - x) // 2.6)
        for i in range(n): q0, q1 = x + (a - x) * i / n + .14, x + (a - x) * (i + 1) / n - .14; D.ac(box(q0, .2, q1, h - .4), .24, 'beyaz', 'camfak'); camli(S, c, q0, q1, .2, h - .4, -.22, 1.3)
        x = b
    D.bitir(); S.cepheler.append((tuple(p0), tuple(p1), y0 + h))
def yaprakBicim(x, y, r, don):
    """badem biçimli delik"""
    t = np.linspace(-1, 1, 9); q = np.r_[np.c_[t, .42 * (1 - t ** 2)], np.c_[t[::-1], -.42 * (1 - t[::-1] ** 2)][1:-1]] * r; a, b = np.cos(don), np.sin(don); return Polygon(q @ np.array([[a, b], [-b, a]]) + [x, y])
def cikma(S, mal, c, a, b, h0, h1, d): kutu(S, mal, c, a, b, h0, h1, -.02, d, 0, ('on', 'arka')); S.engel(c, (a, h0, -.02), (b, h1, d))
def genisPen(S, D, a, b, y0, y1, mal, w=1.42, h=1.0, kh=2.42):
    """yatık pencereler: sütun sütun, aralarında boydan boya dik kaburga"""
    c = D.c; n = max(1, int(round((b - a) / 1.82))); g = (b - a) / n; w = min(w, g - .34); m = max(1, int((y1 - y0) / kh)); kh = (y1 - y0) / m
    for i in range(n):
        x = a + g * (i + .5)
        for j in range(m):
            q = box(x - w / 2, y0 + j * kh + (kh - h) * .55, x + w / 2, y0 + j * kh + (kh - h) * .55 + h); D.ac(q, .18, mal, 'camfak'); X0, Y0, X1, Y1_ = q.bounds; kutular(S, 'antrasit', c, [[X0, Y0, -.17], [X0, Y1_ - .05, -.17], [X0, Y0 + .05, -.17], [X1 - .05, Y0 + .05, -.17], [x + w * .18, Y0 + .05, -.17]], [[X1, Y0 + .05, -.12], [X1, Y1_, -.12], [X0 + .05, Y1_ - .05, -.12], [X1, Y1_ - .05, -.12], [x + w * .18 + .05, Y1_ - .05, -.12]], .004, ('arka',), yog=.3)
    kutular(S, mal, c, [[a + g * i - .09, y0, 0] for i in range(n + 1)], [[a + g * i + .09, y1, .14] for i in range(n + 1)], .008, ('arka',), yog=.4)
def eski(S, p0, p1, y0, H=17.4, kapi=True):
    """yamaçtaki beyaz blok: yatık pencereli beyaz duvar, kalın kiremit çerçeveli geniş yaprak delikli pano, beyaz sütunlu ve kademeli taçkapılı petrol orta bölüm, öne çıkan kiremit rengi kanat"""
    D = Duvar(S, p0, p1, y0, y0 + H, 'panel', .5, kafes_=1.6); c, L = D.c, D.L; z0 = 3.7; u = L / 25; O = {k: (a * u, b * u) for k, (a, b) in dict(a=(.15, 3.5), t=(3.7, 10.3), m=(10.6, 16.6), e=(16.8, 19.8), k=(20.0, 25)).items()}; kg = lambda a, b, d: (c.nok([a, 0, d])[[0, 2]], c.nok([b, 0, d])[[0, 2]])
    for ad in 'ae':
        a, b = O[ad]; genisPen(S, D, a, b, z0, H - .5, 'panel'); D.ac(box(a + .2, .25, b - .2, 3.1), .24, 'panel', 'camfak'); camli(S, c, a + .2, b - .2, .25, 3.1, -.22, 1.2, (2.4,))
    # pano: geniş şeftali alan, irili ufaklı yaprak delikler, çepeçevre kalın çerçeve, üstünde camlı çekme kat
    a, b = O['t']; w = b - a; ht = H - 2.4; f = .55; P = Duvar(S, *kg(a, b, .25), y0, y0 + ht, 'turuncupano', .23, kafes_=1.4); r = np.random.default_rng(11); B_ = []
    for R_ in [1.18, 1.1, 1.0, .95, .9, .82, .78, .7, .66, .6, .55, .5, .5]:
        for _ in range(400):
            q = yaprakBicim(r.uniform(f + .3, w - f - .3), r.uniform(1.4, ht - f - .3), R_, r.uniform(0, np.pi))
            if box(f + .22, 1.1, w - f - .22, ht - f - .22).contains(q) and all(q.distance(o_) > .34 for o_ in B_): B_.append(q); P.ac(q, .18, 'turuncupano', 'camfak'); break
    P.bitir(); cikma(S, 'kiremitboya', c, a, b, 0, ht, .25); kutular(S, 'kiremitboya', P.c, [[0, 0, 0], [w - f, 0, 0], [f, ht - f, 0], [f, 0, 0]], [[f, ht, .22], [w, ht, .22], [w - f, ht, .22], [w - f, .8, .22]], .015, ('arka',)); [S.engel(P.c, (q, 0, 0), (q + f, ht, .22)) for q in (0, w - f)]; S.engel(P.c, (f, 0, 0), (w - f, .8, .22))
    D.ac(box(a + .1, ht + .1, b - .1, H - .25), .4, 'panel', 'camfak', gecit=False); camli(S, c, a + .1, b - .1, ht + .1, H - .25, -.36, 1.1)
    # orta bölüm
    a, b = O['m']; W = b - a; m = W / 2; hp = (H + .7) * .56; kw = 1.15; kh_ = hp - 2.0; P = Duvar(S, *kg(a, b, .5), y0, y0 + H + .7, 'petrol', .3, kafes_=1.5); g = P.c
    P.ac(box(m - kw, 0, m + kw, 3.0), .28, 'beyaz', 'camfak', gecit=False); camli(S, g, m - kw, m + kw, .05, 3.0, -.25, 1.15, (2.4,)); n = 5; ka = (m - .5 - kw) / n
    lo, hi = [], []
    for i in range(n): d = .15 * (i + 1); x = kw + ka * i; t = kh_ + (hp - kh_) * i / n; t2 = kh_ + (hp - kh_) * (i + 1) / n; lo += [[m - x - ka, 0, 0], [m + x, 0, 0], [m - x - ka, t, 0]]; hi += [[m - x, t, d], [m + x + ka, t, d], [m + x + ka, t2, d]]
    kutular(S, 'beyaz', g, lo, hi, .012, ('arka',)); [S.engel(g, (m + e * (kw + m - .5) / 2 - (m - .5 - kw) / 2, 0, 0), (m + e * (kw + m - .5) / 2 + (m - .5 - kw) / 2, hp, .75)) for e in (-1, 1)]; kutular(S, 'beyaz', g, [[0, 0, 0], [W - .5, 0, 0]], [[.5, H + 1.0, .82], [W, H + 1.0, .82]], .02, ('arka',)); [S.engel(g, (q, 0, 0), (q + .5, H, .82)) for q in (0, W - .5)]
    P.bitir(); cikma(S, 'beyaz', c, a, b, 0, H + .7, .5); kutu(S, 'beyaz', g, 0, W, H + .7, H + 1.0, -.6, .3, .02, ()); yildizSus(S, g, m, hp + (H + .7 - hp) * .52, min(2.2, W * .36), .05, 'beyaz')
    # kanat
    a, b = O['k']; w = b - a; d = .8; P = Duvar(S, *kg(a, b, d), y0, y0 + H - .9, 'kiremitboya', .4, kafes_=1.5); kc = w * .30; genisPen(S, P, .25, w - kc - .2, z0, H - 1.6, 'kiremitboya'); P.ac(box(w - kc, .8, w - .22, H - 1.7), .22, 'kiremitboya', 'camfak'); camli(S, P.c, w - kc, w - .22, .8, H - 1.7, -.20, .9, tuple(np.arange(z0, H - 2, 2.42))); P.ac(box(.3, .25, w - kc - .25, 3.1), .24, 'kiremitboya', 'camfak'); camli(S, P.c, .3, w - kc - .25, .25, 3.1, -.22, 1.2, (2.4,)); P.bitir(); cikma(S, 'kiremitboya', c, a, b, 0, H - .9, d); kutu(S, 'beyaz', c, a - .1, b, H - .9, H - .6, -.1, d + .12, .02, ('arka',))
    D.bitir(); kutu(S, 'beyaz', c, -.12, L + .12, H, H + .45, -.6, .16, .02, ('arka',)); S.cepheler.append((tuple(p0), tuple(p1), y0 + H)); return D
def kareCephe(S, p0, p1, y0, H=17.4, gecit=()):
    """aynı bloğun yan yüzü: beyaz duvar, kare pencereler, camlı zemin kat"""
    D = Duvar(S, p0, p1, y0, y0 + H, 'panel', .5, kafes_=1.6); c, L = D.c, D.L; z0 = 3.7; genisPen(S, D, .3, L - .3, z0, H - .5, 'panel')
    for i in range(0):
        x = L * (i + .5) / n
        for j in range(int((H - z0 - .5) / kh)): D.ac(box(x - .44, z0 + j * kh + .75, x + .44, z0 + j * kh + 1.75), .16, 'beyaz', 'camfak'); kutular(S, 'antrasit', c, [[x - .44, z0 + j * kh + .75, -.15], [x - .025, z0 + j * kh + .75, -.15]], [[x + .44, z0 + j * kh + .80, -.11], [x + .025, z0 + j * kh + 1.75, -.11]], .004, ('arka',), yog=.3)
    m = max(1, int(L / 3.4)); [(D.ac(box(L * i / m + .2, .25, L * (i + 1) / m - .2, 3.1), .24, 'beyaz', 'camfak'), camli(S, c, L * i / m + .2, L * (i + 1) / m - .2, .25, 3.1, -.22, 1.3, (2.4,))) for i in range(m)]
    D.bitir(); kutu(S, 'kiremitboya', c, 0, L, 3.36, 3.56, -.01, .06, .01, ('arka',)); kutu(S, 'beyaz', c, 0, L, H, H + .45, -.6, .14, .02, ('arka',)); S.cepheler.append((tuple(p0), tuple(p1), y0 + H)); return D
def cimTepe(S, x, z, y, uv=1.):
    """engebeli çim: x (n), z (m), y (n,m)"""
    X, Z = np.meshgrid(x, z, indexing='ij'); P = np.stack([X, y, Z], -1); n0 = np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0]); kafes(S, 'cim', P, U=np.stack([X, Z], -1) * uv, ters=bool(n0[1] > 0)); n, m = len(x) - 1, len(z) - 1
    for i in range(n):
        for j in range(0, m, 2): q = P[[i, i + 1, i, i + 1], [j, j, min(j + 2, m), min(j + 2, m)]]; S.kati.append(('toprak', np.concatenate([q, q - [0, 1., 0]])))
def cimYol(S, x, z, y, L, gen=1.5, mal='patika'):
    """çimenin üstünden çapraz geçen açık renk yollar; L: [((x0,z0),(x1,z1))]"""
    from scipy.interpolate import RegularGridInterpolator as RG
    f = RG((x, z), y, bounds_error=False, fill_value=None)
    for (a, b) in L:
        a, b = np.array(a, float), np.array(b, float); d = b - a; l = np.hypot(*d); d /= l; n = np.array([-d[1], d[0]]); t = np.linspace(0, l, int(l / .4) + 2); e = np.linspace(-gen / 2, gen / 2, 6); Q = a + t[:, None, None] * d + e[None, :, None] * n; h = f(Q.reshape(-1, 2)).reshape(len(t), 6); h = np.maximum(h, h.max(1, keepdims=True) - .10) + .06; P = np.stack([Q[..., 0], h, Q[..., 1]], -1); n0 = np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0]); kafes(S, mal, P, U=np.stack(np.broadcast_arrays(t[:, None], e[None]), -1), ters=bool(n0[1] > 0))
def buyukHalka(S, o, r, h=.5, dip=1.6, mal='cim2'):
    """çimin içindeki geniş beyaz halka tarh"""
    o = np.array(o, float); torna(S, 'beyaz', [(r, -dip), (r, h - .03), (r - .03, h), (r - .37, h), (r - .40, h - .03), (r - .40, h - .22)], o, 64); duzlem(S, 'cim', yatay(o + [0, h - .16, 0]), Polygon(cember(48, r - .38)), 0, .6); S.donel(o, [(r, -dip), (r, h)], 'tas', 24)
