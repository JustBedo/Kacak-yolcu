# KAMPÜS: Yıldıztepe Üniversitesi (uydurma ad), kurak tepeler üstünde çağdaş bir yerleşke. Eksen: x doğu, z güney, y yukarı (m). Alt kot 0, üst kot 2.1
import sys, time, os, pickle
from kampus_kit import *
from shapely.geometry import Point
Y = Y1; HA = 9.0; HK = 3.9; HE = 17.4; H = 12.6 # HA: alçak yapılar, HK: camlı bağlantı, HE: beyaz yıldızlı blok; üst kottaki fakültelerin boyu; alt kottakiler aynı dam çizgisine çıkar
def alt_(S, p0, p1, **q): return modern(S, p0, p1, 0, H + Y, kat=3.7 + Y, **q)
def ust_(S, p0, p1, **q): return modern(S, p0, p1, Y, H, **q)
def zeminK(S, x0, z0, x1, z1, y, mal, **q): zemin(S, box(x0, z0, x1, z1), y, mal, 1.6, **q)
def bordur(S, a, b, y, yuk=.12, gen=.16, mal='granit'): c, L = cephe(a, b, y); kutu(S, mal, c, 0, L, -.1, yuk, -gen, 0, .015, ('alt',), yog=.5); S.engel(c, (0, -.1, -gen), (L, yuk, 0))
# ---- üst kot ----
def savunma(S):
    """öğrenci merkezi önü: savunmanın doğduğu yer"""
    S.bolge = 'savunma'; eski(S, (29, 2), (54, 2), Y); modern(S, (54, 2), (54, 13), Y, HA, gecit=[(6, 4, 3.2)]); camliAlcak(S, (54, 13), (29, 13), Y, HK, [(12, 8, 3.4)]); ust_(S, (29, 13), (29, 2), gecit=[(5, 4, 3.2)]); kasaDk(S, 'beyaz', 28.2, 54.8, Y + HK, Y + HK + .28, 11.9, 17.1, .03, ()); duzlem(S, 'lambri', Cerceve([0, Y + HK - .006, 0], [1, 0, 0], [0, 0, 1], [0, -1, 0]), box(29, 12, 54, 13).union(box(33, 16, 51, 17)), 0, 1.5)
    zeminK(S, 29, 2, 54, 13, Y, 'karo'); bantlar(S, [(29, 5.4, 54, 9.4, 'zeminmavi'), (29, 9.9, 54, 12.2, 'zeminsari'), (daire(42.6, 7.4, 3.1), 'cizgi'), (daire(42.6, 7.4, 2.7, 1.5), 'zeminsari')], Y); harfler(S, cephe((29, 2), (54, 2), Y)[0], 18.3, 3.42, 0, 2.7, .68)
def koprualti(S):
    """savunmayı meydana, hangara ve terasa bağlayan kapalı geçitler"""
    S.bolge = 'gecit'; oda(S, 38, 13.5, 46, 15.5, Y, 3.4, on='kg', zem='karo2', tavan='lambri', isik=[(40, 14.5), (44, 14.5)])
    oda(S, 54.5, 6, 59.5, 10, Y, 3.2, on='db', zem='terrazo', tavan='badana', isik=[(55.9, 8), (58.1, 8)]); oda(S, 26.25, 6, 28.5, 10, Y, 3.2, on='db', isik=[(27.4, 8)]); oda(S, 26.25, 19, 32.5, 23, Y, 3.2, on='db', duv='badana', isik=[(27.8, 21), (30.9, 21)]); oda(S, 12, 26.25, 17, 27.75, Y, 3.1, on='kg', isik=[(14.5, 27)])
def meydan(S):
    S.bolge = 'meydan'; camliAlcak(S, (33, 16), (51, 16), Y, HK, [(9, 8, 3.4)]); modern(S, (51, 16), (51, 28.5), Y, HA, gecit=[(3.5, 2.6, 2.7)], tabela_=7, uc=(1, -1)); ust_(S, (33, 40), (33, 16), gecit=[(3.5, 3.2, 2.9), (19, 4, 3.2)], kapi_=(11,), tabela_=1, uc=(0, 1), sus='panelpetrol')
    zeminK(S, 33, 16, 51, 40, Y, 'karo'); bantlar(S, [(33, 16.6, 51, 20.8, 'zeminmavi'), (33, 21.3, 51, 23.4, 'zeminsari'), (daire(42, 29, 6.6, 5.6), 'cizgi'), (33, 34.8, 37.6, 39.7, 'zeminsari'), (38.2, 35.4, 51, 39.7, 'zeminmavi'), (daire(35.2, 27.5, 2.6), 'zeminsari'), (daire(48.8, 33.5, 2.4), 'zeminmavi')], Y)
    basamak(S, (33, 45.04), (51, 45.04), 0); [tirabzan(S, (x, Y, 40), (x, 0, 45.04)) for x in (38.6, 45.4)]; havuzK(S, 38.6, 24, 45.4, 34, Y); [halkaBahce(S, x, z, Y, 1.5) for x, z in ((35.2, 27.5), (48.8, 33.5))]
def havuzK(S, x0, z0, x1, z1, y):
    """beyaz kenarlı süs havuzu, ortasında yıldız kemerleri"""
    k, h = .42, .48
    for a, b, c, d in ((x0, x1, z0, z0 + k), (x0, x1, z1 - k, z1), (x0, x0 + k, z0 + k, z1 - k), (x1 - k, x1, z0 + k, z1 - k)): kasaDk(S, 'beyaz', a, b, y - .05, y + h, c, d, .02, ('alt',), 'tas')
    duzlem(S, 'fayans', yatay([0, y + .01, 0]), box(x0 + k, -z1 + k, x1 - k, -z0 - k), 0, 1.5); duzlem(S, 'su', yatay([0, y + .34, 0]), box(x0 + k, -z1 + k, x1 - k, -z0 - k), 0, 0); m = np.array([(x0 + x1) / 2, y, (z0 + z1) / 2]); torna(S, 'beyaz', [(1.55, 0), (1.55, .52), (1.50, .56), (0, .56)], m, 40); S.donel(m, [(1.55, 0), (1.55, .56)], 'tas', 16)
    for i in range(4): # iç içe dört ince kemer: sekiz uçlu yıldızın yükselen hali
        f = i * np.pi / 4; u = np.array([np.cos(f), 0, np.sin(f)]); t = np.linspace(-1, 1, 25); R = 1.25; P = m + [0, .5, 0] + t[:, None] * R * u + np.c_[np.zeros(25), 4.6 * (1 - np.abs(t) ** 2.2), np.zeros(25)]; boru(S, 'beyaz' if i % 2 else 'panelpetrol', P, .085, 10, yog=.4); S.kati += [('metal', np.concatenate([P[j] + o_ for j in (a, a + 3) for o_ in [np.array([[-.08, 0, -.08], [.08, 0, -.08], [.08, 0, .08], [-.08, 0, .08]])]])) for a in range(0, 24, 3)]
    prizma(S, 'beyaz', Cerceve(m + [0, 2.35, 0], [1, 0, 0]), yildiz(8, .62, .44), .14, -.14, .02, arka=True); prizma(S, 'turuncu', Cerceve(m + [0, 2.35, 0], [1, 0, 0]), yildiz(8, .38, .27), .17, -.17, .02, arka=True); S.engel(Cerceve(m, [1, 0, 0]), (-.45, .56, -.45), (.45, 3.0, .45), 'metal')
def teras(S):
    """A alanı: kütüphane terası"""
    S.bolge = 'teras'; ust_(S, (60, 3), (75, 3), kapi_=(11.5,), tabela_=8); modern(S, (66, 27), (60, 27), Y, HA, alt='pencere', uc=(-1, 1), ust=False); modern(S, (60, 27), (60, 3), Y, HA, gecit=[(7.5, 2.6, 2.7), (19, 4, 3.2)], tabela_=7)
    zeminK(S, 60, 3, 81, 27, Y, 'karo'); bantlar(S, [(61.4, 7.4, 73.6, 7.7, 'cizgi'), (61.4, 18.8, 73.6, 19.1, 'cizgi'), (61.4, 7.7, 61.7, 18.8, 'cizgi'), (73.3, 7.7, 73.6, 18.8, 'cizgi'), (60, 19.4, 81, 23.2, 'zeminmavi'), (60, 23.7, 81, 26.6, 'zeminsari'), (daire(78, 24.4, 2.3), 'cizgi')], Y); kutuphane(S); cit(S, (81, 22), (81, 27), Y, 2.4)
    [halkaBahce(S, x, z, Y, r) for x, z, r in ((63.2, 23.2, 1.6), (78, 24.4, 1.5))]
def kutuphane(S, x=75., z0=3., z1=22., h=8.):
    """alçak, geniş, tamamı camlı kütüphane; sivri uçlu ince dam, ahşap saçak altı, ince uzun kolonlar"""
    y = Y; c, L = cephe((x, z0), (x, z1), y); D = Duvar(S, (x, z0), (x, z1), y, y + h, 'panel', .4, kafes_=1.5); D.ac(box(.5, .12, L - .5, h - .5), .28, 'panel', 'camfak', gecit=False); D.bitir(); camli(S, c, .5, L - .5, .12, h - .5, -.26, 1.5, (2.7, 5.2), cam=None); q, M = cephe((x, z1), (x + 12, z1), y); E = Duvar(S, (x, z1), (x + 12, z1), y, y + h, 'panel', .4, kafes_=1.5); E.ac(box(.6, .12, 5.6, h - .5), .28, 'panel', 'camfak', gecit=False); E.bitir(); camli(S, q, .6, 5.6, .12, h - .5, -.26, 1.25, (2.7, 5.2), cam=None)
    for s in (7.5, 11.5): kutu(S, 'lambri', c, s - 1.3, s - 1.16, 0, 2.7, -.2, .12, .01, ('arka',)); kutu(S, 'lambri', c, s + 1.16, s + 1.3, 0, 2.7, -.2, .12, .01, ('arka',)); kutu(S, 'lambri', c, s - 1.3, s + 1.3, 2.7, 2.86, -.2, .5, .01, ('arka',))
    P = [(-.1, 0), (-2.6, -3.4), (3.5, -2.3), (9.5, -3.9), (15.5, -2.3), (22.2, -3.6), (L + 1.6, 12), (-.1, 12)]; P = np.array([(s, d) for s, d in P]); t = Cerceve(c.nok([0, h, 0]), c.a, -c.n, c.b); t = Cerceve(c.nok([0, h, 0]), c.a, c.n, np.cross(c.a, c.n)); pol = [(s, -d) for s, d in P]; sg = 1 if t.n @ YUK > 0 else -1; P2 = np.array([(max(s, -.0) if s < 0 and d_ > -0 else s, d_) for s, d_ in pol]); P2[1] = (0.0, 2.6)
    prizma(S, 'beyaz', t, P2, .30 * sg, 0, .02, arka=True); duzlem(S, 'lambri', Cerceve(c.nok([0, h - .012, 0]), c.a, c.n), Polygon(P2).buffer(-.06), 0, 1.5)
    for s in (2.6, 6.4, 12.6, 16.4): boru(S, 'beyaz', c.nok([(s, 0, 1.55), (s, h, 1.55)]), .11, 14); torna(S, 'antrasit', [(.17, 0), (.17, .04), (.12, .06)], c.nok([s, 0, 1.55]), 16, yog=.3); S.donel(c.nok([s, 0, 1.55]), [(.12, 0), (.12, h)], 'metal', 8)
    harfler(S, c, 9.5, h - 1.75, 3, 5.2, 1.3); S.cepheler += [((x, z0), (x, z1), y + h), ((x, z1), (x + 12, z1), y + h)]
# ---- hangar (B) ----
def hangar(S):
    S.bolge = 'hangar'; x0, z0, x1, z1 = 3, 3, 26, 26; h = 8.6; K = [((x0, z0), (x1, z0), []), ((x1, z0), (x1, z1), [(5, 4, 3.2), (18, 4, 3.2)]), ((x1, z1), (x0, z1), [(11.5, 5, 3.1)]), ((x0, z1), (x0, z0), [])]
    for n, (a, b, G) in enumerate(K):
        A = Duvar(S, a, b, Y, Y + 3.6, 'badana', .25, kafes_=1.4); c, L = A.c, A.L; bos = []
        for s, w, u in G: A.ac(box(s - w / 2, 0, s + w / 2, u), .25, 'badana', gecit=True); bos.append((s - w / 2, s + w / 2)); kutular(S, 'turuncu', c, [[s - w / 2 - .16, 0, -.02], [s + w / 2, 0, -.02], [s - w / 2 - .16, u, -.02]], [[s - w / 2, u, .07], [s + w / 2 + .16, u, .07], [s + w / 2 + .16, u + .16, .07]], .008, ('arka',))
        A.bitir(); B = Duvar(S, a, b, Y + 3.6, Y + h, 'sacmetal', .25, kafes_=1.6); m = 7; [B.ac(box(L * (i + .5) / m - 1.1, 2.3, L * (i + .5) / m + 1.1, 4.2), .16, 'sacmetal', 'camparlak') for i in range(m)]; B.bitir(); [camli(S, B.c, L * (i + .5) / m - 1.1, L * (i + .5) / m + 1.1, 2.3, 4.2, -.13, .75, (3.2,), cam=None) for i in range(m)]; kutu(S, 'aluminyum', c, 0, L, 3.54, 3.66, -.01, .06, .01, ('arka',)); x = 0.
        for p, q in sorted(bos) + [(L, L)]:
            if p - .16 - x > .1: kutu(S, 'panelpetrol', c, x, min(p - .16, L) if p < L else L, 0, 1.15, -.01, .025, .006, ('arka', 'alt')); kutu(S, 'antrasit', c, x, p - .16 if p < L else L, 0, .14, -.01, .04, .006, ('arka', 'alt'), yog=.3)
            x = q + .16
        for i in range(1, 5): # taşıyıcı çelik ayaklar
            s = L * i / 5
            if any(p - .3 < s < q + .3 for p, q in bos): continue
            kutular(S, 'antrasit', c, [[s - .14, 0, 0], [s - .02, 0, .03], [s - .14, 0, .22]], [[s + .14, h, .03], [s + .02, h, .22], [s + .14, h, .25]], .004, (), yog=.4); S.engel(c, (s - .14, 0, 0), (s + .14, h, .25), 'metal')
    # kuzeyde kapalı duran büyük sürgülü kapı
    c, L = cephe((x0, z0), (x1, z0), Y)
    for i in range(4): a = 4.2 + i * 3.65; d = .10 + .10 * (i % 2); kutu(S, 'sacmetal', c, a, a + 3.75, .06, 5.4, d - .07, d, .01, ('arka',)); kutular(S, 'aluminyum', c, [[a, .06, d], [a + 3.63, .06, d], [a, 5.28, d], [a, 2.6, d]], [[a + .12, 5.4, d + .03], [a + 3.75, 5.4, d + .03], [a + 3.75, 5.4, d + .03], [a + 3.75, 2.7, d + .03]], .006, ('arka',), yog=.4); S.engel(c, (a, 0, 0), (a + 3.75, 5.4, d), 'metal')
    kutu(S, 'antrasit', c, 3.6, 19.4, 5.4, 5.62, 0, .30, .01, ('arka',)); panoYuz(S, c, 11.5, 6.0, 4.2, 1.05, 6, .03); kutu(S, 'beyaz', c, 9.35, 13.65, 5.95, 7.1, -.01, .025, .01, ('arka',))
    zeminK(S, x0, z0, x1, z1, Y, 'boyalizemin'); bantlar(S, [(8, 7.8, 20, 8.0, 'zeminsari'), (8, 19, 20, 19.2, 'zeminsari'), (8, 8, 8.2, 19, 'zeminsari'), (19.8, 8, 20, 19, 'zeminsari'), (13.92, 19.2, 14.08, 26, 'zeminsari')], Y)
    # dam: ışıklık şeritli, çelik makaslı
    P = box(x0, z0, x1, z1); I = [box(x0 + 1.5, z, x1 - 1.5, z + 1.7) for z in (6.2, 13.6, 21.0)]; t = Cerceve([0, Y + h, 0], [1, 0, 0], [0, 0, 1], [0, -1, 0]); G = unary_union(I); duzlem(S, 'sacmetal', t, P.difference(G), 0, 1.8); duzlem(S, 'golge', t.kay(0, 0, -.1), P.buffer(.25, join_style=2).difference(G), 0, 0, yog=.02); [S.kati.append(('metal', np.concatenate([np.c_[v[:, 0], np.full(len(v), q), v[:, 1]] for q in (Y + h, Y + h + .3)]))) for v in disbukey(P)]
    for q in I: a, b, c_, d = q.bounds; [kasaDk(S, 'aluminyum', x - .03, x + .03, Y + h - .02, Y + h + .1, b, d, .006, ('ust',), yog=.3) for x in np.arange(a, c_ + .01, 1.45)]; [kasaDk(S, 'beyaz', a, c_, Y + h - .02, Y + h + .22, z - .05, z + .05, .006, ('ust',), yog=.3) for z in (b, d)]
    for x in np.linspace(x0, x1, 6)[1:-1]:
        a, b = Y + h - 1.35, Y + h - .12; z = np.linspace(z0 + .1, z1 - .1, 13); boru(S, 'antrasit', [(x, a, z[0]), (x, a, z[-1])], .07, 8, yog=.4); boru(S, 'antrasit', [(x, b, z[0]), (x, b, z[-1])], .07, 8, yog=.4); [boru(S, 'antrasit', [(x, a if i % 2 == 0 else b, z[i]), (x, b if i % 2 == 0 else a, z[i + 1])], .038, 6, yog=.3) for i in range(12)]
    for x in np.linspace(x0, x1, 6)[1:-1:1]:
        for z in (10.6, 18.3): o = np.array([x + 1.2, Y + h - 1.7, z]); torna(S, 'antrasit', [(.30, 0), (.26, .16), (.10, .30), (.05, .42), (0, .42)], o, 20, yog=.4); torna(S, 'ledisik', [(0, .02), (.26, .02)][::-1], o, 18, yog=.3); boru(S, 'kablo', [o + [0, .4, 0], o + [0, 1.68, 0]], .008, 5, yog=.2); S.isik.append(dict(tip='led', yer=[*map(float, o - [0, .2, 0])], renk=[1., .95, .86], guc=3.2, menzil=13.))
    ucak(S, 14, 13.6, Y, 28)
# ---- iç mekânlar ----
def muhendislik(S):
    S.bolge = 'muhendislik'; h = 5.4; oda(S, 3, 28, 20, 43.25, 0, h, ac=[('g', 8, 3.2, 2.8, .25), ('d', 36.5, 3, 2.8, .25), ('k', 14.5, 5, Y + 3.1, .25, Y, 1)], zem='terrazo', kal=.25, isik=[(x, z, 1.8) for x in (6, 10.2, 18) for z in (31, 36, 41)]); basamak(S, (12, 33.04), (17, 33.04), 0, yan=True); [tirabzan(S, (x, Y + .1, 28.05), (x, .1, 33.0), .9) for x in (11.92, 17.08)]
    for x, z in ((8.6, 33.2), (8.6, 38.6), (14.6, 38.6)): kasaDk(S, 'beton', x - .24, x + .24, 0, h, z - .24, z + .24, .03, ('alt', 'ust'), 'tas'); kasaDk(S, 'panelpetrol', x - .25, x + .25, 0, 1.2, z - .25, z + .25, .02, ('alt',))
    c, L = cephe((3, 43.25), (3, 28), 0)
    for i in range(4): a = 1.2 + i * 3.5; kutu(S, 'aluminyum', c, a, a + 2.7, 1.1, 3.5, .0, .05, .01, ('arka',)); panoYuz(S, c, a + 1.35, 2.7, 2.5, .62, (2, 14, 5, 13)[i], .055); duzlem(S, 'keche', c, box(a + .1, 1.2, a + 2.6, 2.6), .052, 1.)
    c, L = cephe((3, 28), (12, 28), 0); kutu(S, 'lambri', c, .6, 8.2, .9, 4.6, 0, .04, .01, ('arka',)); yildizBant(S, c, .9, 7.9, 2.75, .62, d=.045)
def laboratuvar(S):
    S.bolge = 'laboratuvar'; h = 5.4; oda(S, 20.5, 34, 32.25, 39, 0, h, ac=[('b', 36.5, 3, 2.8, .25), ('d', 36.5, 3.2, Y + 2.9, .25, Y, 1)], zem='fayans', kal=.25, isik=[(x, z, 1.6) for x in (22.4, 25.6, 29.4) for z in (35.3, 37.7)]); basamak(S, (27.2, 34), (27.2, 39), 0); [tirabzan(S, (32.2, Y, z), (27.2, 0, z), .9, engel=False) for z in (34.08, 38.92)]; esik(S, 20.25, 20.5, 35, 38, 0)
    c, L = cephe((20.5, 34), (27.2, 34), 0); camli(S, c, .7, 6.0, 1.0, 3.0, .05, 1.3, (2.4,)); panoYuz(S, c, 3.35, 3.35, 2.8, .7, 5, .012)
def amfi(S):
    S.bolge = 'amfi'; x0, z0, x1, z1 = 51.75, 17.5, 59.25, 28; h = 5.0; oda(S, x0, z0, x1, z1, Y, h, ac=[('b', 19.5, 2.6, 2.7, .25), ('d', 19.5, 2.6, 2.7, .25)], zem='laminat', kal=.25, isik=[(x, z, 1.7) for x in (53.6, 57.4) for z in (19.4, 22.6, 25.8)])
    c, L = cephe((x0, z0), (x1, z0), Y); kutu(S, 'antrasit', c, 1.4, L - 1.4, .9, 2.5, 0, .05, .01, ('arka',)); panoYuz(S, c, L / 2, 2.9, 3.4, .85, 4, .012)
    for i in range(5): # basamaklı oturma sıraları
        a = 21.9 + i * 1.2; kasaDk(S, 'laminat', x0, x1, Y - .02, Y + .32 * (i + 1), a, z1, .012, ('alt',) if i else ('alt',), 'ahsap')
        for q0, q1 in ((x0 + .15, x0 + 3.05), (x1 - 3.05, x1 - .15)): y = Y + .32 * (i + 1); kasaDk(S, 'lambri', q0, q1, y + .70, y + .75, a + .06, a + .46, .008, (), 'ahsap'); [kasaDk(S, 'antrasit', q - .02, q + .02, y, y + .70, a + .1, a + .42, .004, ('alt',), yog=.3) for q in np.linspace(q0 + .1, q1 - .1, 4)]; kasaDk(S, 'lambri', q0, q1, y + .22, y + .70, a + .07, a + .095, .004, (), 'ahsap'); [kasaDk(S, 'panelpetrol', q - .22, q + .22, y + .40, y + .46, a + .66, a + 1.04, .015, ()) for q in np.linspace(q0 + .3, q1 - .3, 5)]; [kasaDk(S, 'panelpetrol', q - .22, q + .22, y + .50, y + .86, a + 1.06, a + 1.10, .012, ()) for q in np.linspace(q0 + .3, q1 - .3, 5)]
    for q, D_ in ((x0, 'b'), (x1, 'd')): cc, LL = cephe((x0, z1), (x0, z0), Y) if D_ == 'b' else cephe((x1, z0), (x1, z1), Y); a = .3 if D_ == 'b' else 4.0; kutular(S, 'lambri', cc, [[a + i * .34, 2.4, 0] for i in range(18)], [[a + i * .34 + .16, 4.6, .06] for i in range(18)], .008, ('arka',), yog=.4)
# ---- alt kot ----
def toren(S):
    S.bolge = 'toren'; kareCephe(S, (33, 60), (33, 46), 0, HE); alt_(S, (33, 46), (33, 40), uc=(0, 0), sus='panelpetrol'); zeminK(S, 33, 44.9, 51, 60, 0, 'karo'); bantlar(S, [(37.4, 45.1, 41.4, 60, 'zeminmavi'), (41.9, 45.1, 45.9, 60, 'zeminsari'), (daire(41.65, 56.6, 2.9), 'cizgi'), (daire(41.65, 56.6, 2.5, 1.3), 'zeminmavi')], 0)
    for x in (36.3, 47.7): [yesilSet(S, x - .8, x + .8, z, z + 3.4, 0) for z in (47.2, 54.4)]
def yesilSet(S, x0, x1, z0, z1, y, h=.55):
    """taş kenarlı alçak bitki kutusu"""
    k = .14
    for a, b, c, d in ((x0, x1, z0, z0 + k), (x0, x1, z1 - k, z1), (x0, x0 + k, z0 + k, z1 - k), (x1 - k, x1, z0 + k, z1 - k)): kasaDk(S, 'beton', a, b, y - .05, y + h, c, d, .02, ('alt',))
    duzlem(S, 'toprak', yatay([0, y + h - .10, 0]), box(x0 + k, -z1 + k, x1 - k, -z0 - k), 0, .6); govdeKutu(S, x0, x1, y, y + h, z0, z1)
def bati(S):
    S.bolge = 'bati'; alt_(S, (4, 78), (4, 44), uc=(-1, 1), kapi_=(12,)); alt_(S, (4, 44), (12, 44), gecit=[(4, 3.2, 2.8)], tabela_=2); kareCephe(S, (12, 44), (12, 60), 0, HE); zeminK(S, 4, 44, 12, 60, 0, 'karo2'); esik(S, 6.4, 9.6, 43.25, 44, 0)
def camlik(S):
    """A uzun: çamlık yolu ve seyir terası; doğusu açık yamaç"""
    S.bolge = 'camlik'; modern(S, (66, 28.5), (66, 27), Y, HA, alt='duz', uc=(-1, -1), pen=False); modern(S, (51, 28.5), (66, 28.5), Y, HA, alt='pencere', uc=(-1, -1), tabela_=4); zeminK(S, 66, 44.9, 74.5, 60, 0, 'karo2'); zeminK(S, 66, 27, 74.5, 40, Y, 'karo2'); basamak(S, (66, 45.04), (74.5, 45.04), 0); tirabzan(S, (70.2, Y, 40), (70.2, 0, 45.04)); bantlar(S, [(67.0, 45.1, 70.0, 60, 'zeminmavi'), (70.5, 45.1, 72.4, 60, 'zeminsari')], 0); bantlar(S, [(67.0, 27, 70.0, 40, 'zeminmavi'), (70.5, 27, 72.4, 40, 'zeminsari')], Y)
    # istinat duvarı ve çimli yamaç
    for (a, b, y) in ((27, 40, Y), (45.04, 60, 0)): c, L = cephe((74.5, a), (74.5, b), y); D = Duvar(S, (74.5, a), (74.5, b), y - .1, y + .62, 'betonkaba', .3, kafes_=1.2); D.bitir(); kutu(S, 'beyaz', c, 0, L, .62, .72, -.34, .04, .015, ('arka',)); S.engel(c, (0, .6, -.3), (L, .72, .03))
    c, L = cephe((74.5, 40), (74.5, 45.04), 0); D = Duvar(S, (74.5, 40), (74.5, 45.04), 0, Y + .62, 'betonkaba', .3, kafes_=1.2); D.bitir(); kutu(S, 'beyaz', c, 0, L, Y + .62, Y + .72, -.34, .04, .015, ('arka',)); D = Duvar(S, (74.5, 60), (80, 60), 0, 2.2, 'betonkaba', .3, kafes_=1.2, arka=True); D.bitir(); harpusta(S, (74.5, 60), (80, 60), 2.2, .34); c, L = cephe((81, 27), (74.5, 27), Y); D = Duvar(S, (81, 27), (74.5, 27), Y - .1, Y + 1.0, 'betonkaba', .3, kafes_=1.2); D.bitir(); kutu(S, 'beyaz', c, 0, L, 1.0, 1.1, -.34, .04, .015, ('arka',))
    x = np.linspace(74.75, 81.4, 9); z = np.linspace(26.9, 59.8, 34); X, Z = np.meshgrid(x, z, indexing='ij'); t = np.clip((Z - 40) / 5.04, 0, 1); b = Y + .62 - (Y) * t; r = S.r.normal(0, .035, X.shape); r[0] = 0; y = b + (X - 74.8) / 6.6 * (1.5 + .3 * np.sin(Z * .35)) + r; P = np.stack([X, y, Z], -1); n0 = np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0]); kafes(S, 'cim', P, U=np.stack([X, Z], -1) * 1., ters=bool(n0[1] > 0)); S.yamac = (x, z, y)
    for i in range(0, 8): 
        for j in range(0, 33, 3): q = P[[i, i + 1, i, i + 1], [j, j, min(j + 3, 33), min(j + 3, 33)]]; S.kati.append(('toprak', np.concatenate([q, q - [0, 1., 0]])))
    S.engel(cephe((74.5, 27), (74.5, 60), 0)[0], (0, 0, -.5), (33, 14, -.12), 'y:tas'); cit(S, (81.3, 27), (81.3, 60), 3.6, 1.9, .3)
def giris(S):
    """saldırının doğduğu kampüs girişi: kapı, yol, tabela"""
    S.bolge = 'giris'; eski(S, (12, 60), (33, 60), 0, HE); zeminK(S, 4, 60, 80, 67.6, 0, 'karo2'); zeminK(S, 4, 67.6, 80, 74, 0, 'asfalt'); bantlar(S, [(4, 67.35, 80, 67.6, 'cizgi')] + [(a, 70.7, a + 1.8, 70.84, 'cizgi') for a in np.arange(5, 38, 3.6)] + [(a, 70.7, a + 1.8, 70.84, 'cizgi') for a in np.arange(48, 78, 3.6)] + [(38.8 + i * .95, 67.9, 39.3 + i * .95, 73.6, 'cizgi') for i in range(7)], 0)
    cit(S, (80, 60), (80, 74), 0, 2.4); cit(S, (80, 74), (4, 74), 0, 1.7, .4); kapiK(S); durak(S); c = yer(42, 0, 61.9, 0); kutu(S, 'beyaz', c, -3.4, 3.4, 0, 2.7, -.25, .25, .02, ('alt',)); kutu(S, 'petrol', c, -3.44, 3.44, 0, .34, -.28, .28, .015, ('alt',)); kutu(S, 'kiremitboya', c, 3.0, 3.44, .34, 2.74, -.29, .29, .015, ()); S.engel(c, (-3.44, 0, -.28), (3.44, 2.72, .28)); [panoYuz(S, q, 0, .85, 5.2, 1.3, 9, .255) for q in (c, c.ters(0, 0))]; kabin(S, 70.2, 61.6)
def kabin(S, x, z, y=0., w=3.0, d=2.2, h=2.9):
    """güvenlik kulübesi: altı beyaz, üstü cam, düz saçaklı"""
    c = yer(x, y, z, 0); kasaDk(S, 'granit', x - w / 2 - .2, x + w / 2 + .2, y - .05, y + .10, z - d / 2 - .2, z + d / 2 + .2, .015, ('alt',)); kutu(S, 'beyaz', c, -w / 2, w / 2, .1, 1.1, -d / 2, d / 2, .015, ('alt',)); kutu(S, 'camfak', c, -w / 2 + .05, w / 2 - .05, 1.1, h - .3, -d / 2 + .05, d / 2 - .05, .01, ('alt', 'ust')); kutu(S, 'petrol', c, -w / 2 - .01, w / 2 + .01, h - .3, h, -d / 2 - .01, d / 2 + .01, .01, ()); kutu(S, 'beyaz', c, -w / 2 - .5, w / 2 + .5, h, h + .16, -d / 2 - .5, d / 2 + .5, .02, ())
    kutular(S, 'antrasit', c, [[a - .035, 1.1, b - .035] for a in (-w / 2 + .04, -.5, .5, w / 2 - .04) for b in (-d / 2 + .04, d / 2 - .04)] + [[a - .035, 1.1, -.035] for a in (-w / 2 + .04, w / 2 - .04)], [[a + .035, h - .3, b + .035] for a in (-w / 2 + .04, -.5, .5, w / 2 - .04) for b in (-d / 2 + .04, d / 2 - .04)] + [[a + .035, h - .3, .035] for a in (-w / 2 + .04, w / 2 - .04)], .004, ('alt', 'ust'), yog=.3); S.engel(c, (-w / 2, 0, -d / 2), (w / 2, h + .1, d / 2), 'metal')
def kapiK(S, x0=36., x1=48., z0=64.6, z1=66.8, h=7.4):
    """kesme taş anıtsal kapı: düz başlı, kademeli çerçeve, yıldız süsü"""
    a, b = x0 + 2.6, x1 - 2.6; W = x1 - x0; g0, g1 = 2.6, W - 2.6; hh = 5.0
    for (p, q) in (((x0, z1), (x1, z1)), ((x1, z0), (x0, z0))): D = Duvar(S, p, q, 0, h, 'kesme', .4, tas=IRI, engel=False); c = D.c; D.ac(box(g0, 0, g1, hh), .4, 'tas', gecit=True); D.bitir(); [kutular(S, 'tas', c, [[g0 - .28 * i - .28, 0, 0], [g1 + .28 * i, 0, 0], [g0 - .28 * i - .28, hh + .28 * i, 0]], [[g0 - .28 * i, hh + .28 * i, .05 * (3 - i)], [g1 + .28 * i + .28, hh + .28 * i, .05 * (3 - i)], [g1 + .28 * i + .28, hh + .28 * i + .28, .05 * (3 - i)]], .012, ('arka',)) for i in range(3)]; yildizBant(S, c, .25, W - .25, 6.45, .36, d=.01, mal='tas'); [yildizSus(S, c, s, 3.2, .62, .01, 'tas') for s in (.92, W - .92)]
    for p, q in (((x1, z1), (x1, z0)), ((x0, z0), (x0, z1))): D = Duvar(S, p, q, 0, h, 'kesme', .4, tas=IRI, engel=False); D.bitir()
    for u in (-1, 1): c, L = cephe((a, z1 - .4), (a, z0 + .4), 0) if u < 0 else cephe((b, z0 + .4), (b, z1 - .4), 0); c2 = c if u < 0 else c; duzlem(S, 'kesme', Cerceve([a if u < 0 else b, 0, (z0 + z1) / 2], [0, 0, 1 if u > 0 else -1]) if False else Cerceve([a if u < 0 else b, 0, z1 - .4 if u < 0 else z0 + .4], [0, 0, -1 if u < 0 else 1]), box(0, 0, L, hh), 0, 1.2)
    duzlem(S, 'lambri', Cerceve([0, hh, 0], [1, 0, 0], [0, 0, 1], [0, -1, 0]), box(a, z0 + .35, b, z1 - .35), 0, 1.); led(S, 40, hh, (z0 + z1) / 2, 1.2, .28, 1.6); led(S, 44, hh, (z0 + z1) / 2, 1.2, .28, 1.6); kasaDk(S, 'tas', x0 - .12, x1 + .12, h, h + .22, z0 - .12, z1 + .12, .03, ()); golge(S, box(x0, z0, x1, z1), hh, h, .3); [golge(S, q, -.1, hh, .3) for q in (box(x0, z0, a, z1), box(b, z0, x1, z1))]; [govdeKutu(S, *q, *r, z0, z1) for q, r in (((x0, a), (0, h)), ((b, x1), (0, h)), ((a, b), (hh, h)))]
def durak(S, x0=56., x1=65., z0=69.6, z1=71.9):
    """çelik ve cam otobüs durağı; arkası güneye döner, siper olur"""
    kasaDk(S, 'granit', x0 - .3, x1 + .3, -.05, .14, z0 - .5, z1 + .2, .02, ('alt',), 'tas'); y = .14; n = 5; X = np.linspace(x0, x1, n)
    for x in X: kasaDk(S, 'antrasit', x - .05, x + .05, y, 2.7, z1 - .1, z1, .006, ('alt',), 'metal', yog=.4); kasaDk(S, 'antrasit', x - .04, x + .04, 2.58, 2.7, z0 - .1, z1, .006, (), yog=.4)
    kasaDk(S, 'beyaz', x0 - .3, x1 + .3, 2.7, 2.82, z0 - .5, z1 + .25, .02, (), 'metal'); c = Cerceve([x0, y, z1 - .05], [1, 0, 0]); [kutu(S, 'aluminyum', c, a + .05, b - .05, .12, .9, -.012, .012, .004, (), yog=.4) for a, b in zip(X[:-1] - x0, X[1:] - x0)]; [duzlem(S, 'cam', q, box(a + .05, .9, b - .05, 2.4), 0, 0) for a, b in zip(X[:-1] - x0, X[1:] - x0) for q in (c, c.ters(0, 0)) if q is c]; S.engel(c, (0, .1, -.03), (x1 - x0, .92, .03), 'metal'); S.engel(c, (0, .9, -.02), (x1 - x0, 2.4, .02), 'y:cam'); [kasaDk(S, 'lambri', a + .5, b - .5, y + .42, y + .47, z1 - .62, z1 - .2, .008, (), 'ahsap') for a, b in zip(X[:-1], X[1:])]; [kasaDk(S, 'antrasit', a, a + .05, y, y + .42, z1 - .55, z1 - .25, .004, ('alt',), yog=.3) for q, r in zip(X[:-1], X[1:]) for a in (q + .7, r - .75)]; panoYuz(S, Cerceve([(x0 + x1) / 2, 0, z0 - .5], [-1, 0, 0]), 0, 2.3, 1.6, .4, 11, .03); kutu(S, 'beyaz', Cerceve([(x0 + x1) / 2, 0, z0 - .5], [-1, 0, 0]), -.84, .84, 2.26, 2.74, 0, .025, .006, ('arka',)); S.isik.append(dict(tip='led', yer=[60.5, 2.45, 70.6], renk=[1., .95, .86], guc=1.0, menzil=6.))
def orta(S):
    """meydanla çamlık yolu arasındaki geniş çim yamaç: ortası yüksek, iki yanı alçak taş duvarlı"""
    S.bolge = 'orta'
    for x, u in ((51, 1), (66, -1)):
        for a, b, y0, y1, h in ((28.5, 40, Y - .1, Y + .55, Y + .55), (40, 45.04, 0, Y + .55, Y + .55), (45.04, 60, 0, .55, .55)): p, q = ((x, a), (x, b)) if u > 0 else ((x, b), (x, a)); D = Duvar(S, p, q, y0, y1, 'beyaz', .3, kafes_=1.3); D.bitir(); kutu(S, 'beyaz', D.c, 0, D.L, y1 - y0, y1 - y0 + .09, -.34, .04, .015, ('arka',)); S.engel(D.c, (0, y1 - y0, -.3), (D.L, y1 - y0 + .09, .03))
    D = Duvar(S, (51, 60), (66, 60), 0, .55, 'beyaz', .3, kafes_=1.3); D.bitir(); kutu(S, 'beyaz', D.c, 0, D.L, .55, .64, -.34, .04, .015, ('arka',)); S.engel(D.c, (0, .55, -.3), (D.L, .64, .03))
    x = np.linspace(51.3, 65.7, 13); z = np.linspace(28.6, 59.7, 28); X, Z = np.meshgrid(x, z, indexing='ij'); u = np.sin(np.pi * np.clip((X - 51.3) / 14.4, 0, 1)) ** .75; t = np.clip((Z - 40) / 5.04, 0, 1); ken = Y + .55 - Y * t; tepe = 4.7 - 1.75 * np.clip((Z - 47) / 6, 0, 1) - 2.0 * np.clip((Z - 56.2) / 3.4, 0, 1); y = ken + u * np.maximum(0, tepe - ken) + np.random.default_rng(6).normal(0, .03, X.shape) * (u > .1); cimTepe(S, x, z, y); S.tepe = (x, z, y); cimYol(S, x, z, y, [((51.4, 47.5), (65.6, 31.5)), ((51.4, 33.0), (65.6, 45.5)), ((58.6, 59.7), (65.7, 50.5))]); [buyukHalka(S, (x_, y_, z_), r_) for x_, y_, z_, r_ in ((58.4, 4.5, 39.4, 0.),) if r_]; buyukHalka(S, (56.8, 3.35, 50.6), 2.9); buyukHalka(S, (62.0, 2.1, 56.0), 2.0)
    for a, b in (((51, 28.5), (51, 60)), ((66, 60), (66, 28.5)), ((51, 60), (66, 60))): c, L = cephe(a, b, 0); S.engel(c, (0, 0, -.5), (L, 15, -.12), 'y:tas')
# ---- gövdeler: duvarların arkası gölge düşürsün, dam olsun ----
AC = [box(29, 2, 54, 13), box(33, 16, 51, 60), box(51, 28.5, 66, 60), box(60, 3, 75, 27), box(74, 22, 90, 27), box(66, 27, 90, 60), box(4, 60, 90, 90), box(4, 44, 12, 60)]
IC = [(box(38, 13.4, 46, 15.6), Y + 3.4), (box(54.4, 6, 59.6, 10), Y + 3.2), (box(26, 6, 28.6, 10), Y + 3.2), (box(26, 19, 32.6, 23), Y + 3.2), (box(12, 26, 17, 28), Y + 3.1), (box(3, 28, 20, 43.6), 5.4), (box(20, 34, 32.6, 39), 5.4), (box(51.4, 17.5, 59.6, 28), Y + 5.)]
HANGAR = box(3, 3, 26, 26)
KAT_ = [(29, -9, 54, 2, Y + HE), (12, 46, 33, 60, HE), (29, 13, 54, 16, Y + HK), (51, 2, 66, 28.5, Y + HA), (-8, -6, 75, 30, 14.7), (75, 3, 87, 22, 10.1), (75, -6, 87, 3, 14.7), (-8, 30, 33, 46, 14.7), (-8, 46, 4, 78, 14.7)]
def blokK(S, p, h):
    """bina gövdesi; üst katın camı içerde olduğu için gölge kabuğu orada daha geride durur"""
    u = 2.75 if h in (14.7, Y + HA) else 0; q0 = p.difference(unary_union(S.oyuk)) if S.oyuk else p; golge(S, q0, -.5, h - u, .42)
    if u: golge(S, p, h - u - .1, h, 1.05)
    for q in parca(p.buffer(-.05, join_style=2)): duzlem(S, 'catiduz', yatay([0, h + .02, 0]), affinity.scale(q, 1, -1, origin=(0, 0)), 0, 2.5, yog=.06); [S.kati.append(('siva', np.concatenate([np.c_[v[:, 0], np.full(len(v), y), v[:, 1]] for y in (h - .3, h)]))) for v in disbukey(q)]
def arkalar(S, p, h):
    """oyundan yalnız uzaktan görünen yüzler: komşu blok alçaksa onun damından yukarısı, komşu yoksa yerden yukarısı duvarlı olur"""
    U = unary_union(AC).buffer(.02, join_style=2)
    def komsu(q): # dışarıdaki noktanın yüksekliği; None: orada zaten cephe var
        if HANGAR.buffer(.3, join_style=2).contains(q): return Y + 8.75
        if U.contains(q): return None
        return next((k[4] for k in KAT_ if box(*k[:4]).contains(q)), -.5)
    for q in [shapely.geometry.polygon.orient(a, 1.) for a in parca(p)]:
        e = np.asarray(q.exterior.coords); E_ = [(e[:-1], e[1:])] + [(np.asarray(r.coords)[:-1], np.asarray(r.coords)[1:]) for r in q.interiors]
        for A, B_ in E_:
            for a, b in zip(A, B_):
                l = np.hypot(*(b - a)); d = (b - a) / max(l, 1e-9); dis = np.array([d[1], -d[0]]); n = max(1, int(np.ceil(l / .5))); H_ = [komsu(Point(a + d * l * (i + .5) / n + dis * .1)) for i in range(n)]; i = 0
                while i < n:
                    k = i
                    while k < n and H_[k] == H_[i]: k += 1
                    if H_[i] is not None and H_[i] < h - .05 and (k - i) * l / n > .4:
                        y0 = H_[i]; c, L = cephe(tuple(a + d * l * k / n), tuple(a + d * l * i / n), y0); duzlem(S, 'panel', c, box(0, 0, L, h - y0), 0, 4., yog=.1); m = max(1, int(L / 1.4))
                        if h - y0 > 9: [duzlem(S, 'camfak', c, box(L * (t + .5) / m - .34, 4.6, L * (t + .5) / m + .34, h - y0 - 2.1), .012, 9., yog=.05) for t in range(m)]
                    i = k
def esikler(S):
    """kapı ve geçitlerde duvar kalınlığı kadar kalan yerin zemini"""
    S.bolge = 'gecit'
    for x0, x1, z0, z1, y in ((54, 54.5, 6, 10, Y), (59.5, 60, 6, 10, Y), (28.5, 29, 6, 10, Y), (26, 26.25, 6, 10, Y), (26, 26.25, 19, 23, Y), (32.5, 33, 19, 23, Y), (38, 46, 13, 13.5, Y), (38, 46, 15.5, 16, Y), (12, 17, 26, 26.25, Y), (12, 17, 27.75, 28, Y), (51, 51.75, 18.2, 20.8, Y), (59.25, 60, 18.2, 20.8, Y), (32.25, 33, 34.9, 38.1, Y), (20, 20.25, 35, 38, 0)): esik(S, x0, x1, z0, z1, y)
def govdeler(S):
    S.bolge = 'dam'; U = unary_union(AC + [HANGAR.buffer(.3, join_style=2)]); P = unary_union([p for p, _ in IC]); dolu = Polygon()
    for x0, z0, x1, z1, h in KAT_:
        q = box(x0, z0, x1, z1).difference(U).difference(dolu); dolu = dolu.union(q); [blokK(S, a, h) for a in parca(q.difference(P.buffer(.45, join_style=2)))]; arkalar(S, q, h)
        for p, y in IC:
            g = q.intersection(p.buffer(.45, join_style=2)); u = 2.75 if h in (14.7, Y + HA) else 0; [golge(S, a, y + .02, h - .02 - u, 0) for a in parca(g.difference(U.buffer(.42, join_style=2)))]; u and [golge(S, a, h - .12 - u, h - .02, 0) for a in parca(g.difference(U.buffer(1.05, join_style=2)))]; [duzlem(S, 'catiduz', yatay([0, h + .02, 0]), affinity.scale(a, 1, -1, origin=(0, 0)), 0, 2.5, yog=.06) for a in parca(g)]
    for p, y in IC: duzlem(S, 'golge', Cerceve([0, y + .03, 0], [1, 0, 0], [0, 0, 1], [0, -1, 0]), p.buffer(.3, join_style=2).difference(U.buffer(.1, join_style=2)), 0, 0, yog=.02)
    duzlem(S, 'catiduz', yatay([0, Y + 8.75, 0]), affinity.scale(HANGAR.buffer(.3, join_style=2).difference(unary_union([box(4.5, z, 24.5, z + 1.7) for z in (6.2, 13.6, 21.0)])), 1, -1, origin=(0, 0)), 0, 2.5, yog=.06)
PARCA = dict(kyapi=[savunma, koprualti, meydan, teras, hangar, muhendislik, laboratuvar, amfi, toren, orta, bati, camlik, giris, esikler, govdeler])
def ek(ad): return [pickle.load(open('/tmp/D_kyapi.pkl', 'rb'))] if ad == 'kesya' else []
if __name__ == '__main__':
    from aktar import *
    import mermikati
    try: import kampus_esya; PARCA['kesya'] = kampus_esya.HEPSI
    except ImportError: pass
    for ad in sys.argv[1:] or PARCA:
        t = time.time(); S = Sahne(23)
        for f in PARCA[ad]: a = time.time(); f(S); print('  %s %.1f' % (f.__name__, time.time() - a), flush=True)
        if ad == 'kesya': mermikati.ekle(S, [pickle.load(open('/tmp/C_kyapi.pkl', 'rb'))['kati']])
        D = birles(S); boya(D, ek=ek(ad)); [d['c'].__setitem__((slice(None), 0), d['c'][:, 0] * .38) for d in D.values()]; D = bolumle(D); pickle.dump(D, open(f'/tmp/D_{ad}.pkl', 'wb')); pickle.dump(dict(delik=S.delik, cepheler=S.cepheler, isik=S.isik, nesne=S.nesne, kati=S.kati, kasa=S.kasa), open(f'/tmp/C_{ad}.pkl', 'wb')); print('%s %.1f sn, %d üçgen' % (ad, time.time() - t, sum(len(d['t']) for d in D.values())))
