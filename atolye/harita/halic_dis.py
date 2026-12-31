# Haliç'in açık yerleri: şadırvanlı avlu (savunma), Çeşme sokağı, çarşı kapısı ve sebil meydanı, batı sokağı, Karaköy rıhtımı (saldırı)
from halic_carsi import *
from ufuk import kubbe, alem
import ufuk
ORT = dict(tac='kilit')
def kemerGec(D, s, w, hs, y=0., der=None, t=.34, iki='kirmizitas', K=None):
    """geçit kemeri: almaşık taş, mermer ayaklar"""
    S = D.S; e = Kemer(w, K or w * .56); D.ac(e.aciklik(s, y, y + hs), der or D.kal, 'sovebeyaz', gecit=True); kemerTasi(S, D.c, e, s, y + hs, t, .06, -.02, mal='sovebeyaz', iki=iki); D.ort(e.dilim(s, y + hs, 6, t - .02)); [kutu(S, 'mermerb', D.c, s + q * w / 2 + (0 if q > 0 else -.28), s + q * w / 2 + (.28 if q > 0 else 0), y, y + hs, -.02, .07, .012, ('arka',)) for q in (-1, 1)]; [kutu(S, 'sovebeyaz', D.c, s + q * w / 2 + (-.04 if q > 0 else -.34), s + q * w / 2 + (.34 if q > 0 else .04), y + hs - .12, y + hs, -.02, .11, .01, ('arka',)) for q in (-1, 1)]
def gecitT(S, p0, p1, w, y, hs, mal='sivakrem', ton_='tonoz', cin=True, lamba=(), K=None):
    """kısa tonozlu geçit"""
    a = birim([p1[0] - p0[0], 0, p1[1] - p0[1]]); r = np.cross(a, YUK); q = lambda p, e: (p[0] + r[0] * e, p[1] + r[2] * e); K = K or w * .5
    for u, v in ((q(p0, -w / 2), q(p1, -w / 2)), (q(p1, w / 2), q(p0, w / 2))):
        D = Duvar(S, u, v, y, y + hs, mal, .4)
        if cin: kutu(S, 'cini', D.c, 0, D.L, .12, 1.25, -.02, .015, .003, ('arka',)); kutu(S, 'sovebeyaz', D.c, 0, D.L, 1.25, 1.33, -.02, .045, .01, ('arka',)); kutu(S, 'mermerb', D.c, 0, D.L, 0, .12, -.02, .03, .008, ('arka',))
        D.bitir()
    besikB(S, ton_, p0, p1, w, y + hs, y + hs, K, 8, 3.5 if ton_ == 'tonoz' else None); P = Polygon([q(p0, -w / 2 - .4), q(p1, -w / 2 - .4), q(p1, w / 2 + .4), q(p0, w / 2 + .4)]); zemin(S, P, y, 'mermerk')
    for t in lamba: o = np.array(p0) + (np.array(p1) - p0) * t; fener(S, o[0], y + hs + K - .85, o[1], 'altin', ask=.5)
def avlu(S):
    """cami avlusu: üç yanında kubbeli revak, ortada şadırvan, kuzeyde ulu cami; savunma başlangıcı"""
    S.bolge = 'avlu'; A, B, N, G = 27.5, 47., -1., 12.; g = 3.25; hs = 2.95; H = hs + 2.45; r = S.r
    for p, q, gec, w in (((A, N), (B, N), None, 0), ((B, N), (B, G), 7.8 - N, 2.7), ((B, G), (A, G), B - 38., 3.6), ((A, G), (A, N), G - 7.8, 2.9)):
        D = Duvar(S, p, q, Y, Y + H, 'kesme', .6, tas=dict(yuk=.42, boy=(.6, 1.1), pah=.007)); c = D.c
        if gec: kemerGec(D, gec, w, {2.7: 2.0, 3.6: 2.5, 2.9: 2.1}[w], K={2.7: 1.51, 3.6: 1.8, 2.9: 1.45}[w])
        n = int(round(D.L / g))
        for i in range(n): # çini pano ve revzenli üst pencere
            s = (i + .5) * g
            if gec and abs(s - gec) < w / 2 + 1.1: continue
            if p == (A, N) and i in (2, 3): continue
            kutu(S, 'cini', c, s - .95, s + .95, .55, 2.25, -.02, .02, .004, ('arka',)); D.ort(box(s - .95, .55, s + .95, 2.25)); supur(S, 'mermerb', [(0, 0), (0, .05), (.05, .075), (.10, .05), (.12, 0)][::-1], c.nok([(s - .95, .55, 0), (s + .95, .55, 0), (s + .95, 2.25, 0), (s - .95, 2.25, 0)]), [-c.b, c.a, c.b, -c.a], c.n, True); e = Kemer(1.0, .56); D.ac(e.aciklik(s, 3.0, 3.75), .3, 'mermerb', 'cam'); kemerTasi(S, c, e, s, 3.75, .2, .05, -.02, mal='mermerb', iki='kirmizitas', gen=.2)
        if p == (A, N): # taç kapı
            s = D.L / 2; kutu(S, 'mermerb', c, s - 2.4, s + 2.4, 0, 5.2, -.02, .35, .03, ('arka',)); e = Kemer(2.5, 1.5); u = .36; k = c.kay(0, 0, u); kutu(S, 'sutunmer', k, s - 1.75, s + 1.75, 0, 4.7, -.02, .10, .02, ('arka',)); duzlem(S, 'karanlik', k, e.aciklik(s, 0, 2.5), .108, 0); duzlem(S, 'mermerb', k, e.aciklik(s, 2.4, 2.5), .112, 0); kanatPano(S, k, s - 1.0, s - .005, .05, 2.35, .16, 'kapi'); kanatPano(S, k, s + .005, s + 1.0, .05, 2.35, .16, 'kapi'); kutu(S, 'mermerb', k, s - 1.25, s + 1.25, 2.35, 2.6, .1, .24, .02, ('arka',)); kemerTasi(S, k, e, s, 2.5, .4, .20, .08, mal='mermerb', iki='kirmizitas'); [kutu(S, 'mermerb', k, s + q * 1.25 - (.25 if q < 0 else 0), s + q * 1.25 + (.25 if q > 0 else 0), 0, 2.5, .08, .2, .02, ('arka',)) for q in (-1, 1)]
            for j in range(4): [prizma(S, 'mermerb', k, [(s + (i - (4 - j) / 2) * .5, 2.72 + j * .28), (s + (i + 1 - (4 - j) / 2) * .5, 2.72 + j * .28), (s + (i + .5 - (4 - j) / 2) * .5, 3.02 + j * .28)], .12 + .07 * (j + 1), .1, .01) for i in range(4 - j)]
            kutu(S, 'kitabe', k, s - 1.05, s + 1.05, 4.18, 4.6, .1, .13, .01, ('arka',)); kitabeYazi(S, k.kay(s), 4.12, .135); S.engel(c, (s - 2.4, 0, 0), (s + 2.4, 5.2, .5))
        D.bitir()
    # revak: sütunlar, almaşık sivri kemerler, kubbeler
    e = Kemer(g - .42, 1.62)
    def kemerSira(p0, p1, n, uc=(True, True)):
        c, L = cephe(p0, p1, Y); q = box(-.2, hs, L + .2, H)
        for i in range(n): q = q.difference(e.dilim((i + .5) * g, hs, 10, .30)); kemerTasi(S, c, e, (i + .5) * g, hs, .32, .24, -.24, -.24, arka=-.24, mal='sovebeyaz', iki='kirmizitas', gen=.24)
        for k, w in ((c.kay(0, 0, .22), q), (c.ters(L, -.22), affinity.scale(q, -1, 1, origin=(L / 2, 0)))): tasOrgu(S, 'kesme', k, w, 0, .34, (.5, .95)); derz(S, k, w)
        silme(S, [p0, p1], Y + H - .42, 'sacak', 'sovebeyaz'); boru(S, 'demir', c.nok([(0, hs + .08, 0), (L, hs + .08, 0)]), .022, 6, yog=.3)
        for v in disbukey(box(0, hs + 1.62, L, H)): S.kati.append(('tas', np.concatenate([c.nok(np.c_[v, np.full(len(v), z)]) for z in (-.22, .22)])))
        return c
    x1, x2, z1 = A + g, B - g, N + g; kemerSira((x1, z1), (x2, z1), 4); kemerSira((x1, G), (x1, z1), 3); kemerSira((x2, z1), (x2, G), 3)
    for x, z in [(x1 + i * g, z1) for i in range(5)] + [(x, z1 + j * g) for x in (x1, x2) for j in (1, 2)]: sutun(S, x, z, Y, Y + hs, .21, 24, 'sutunmer', 'mermerb', ust=.33, bas=.45, tab=.30)
    G_ = [(A + i * g, N) for i in range(6)] + [(x, z1 + j * g) for x in (A, x2) for j in range(3)]
    for x, z in G_: t = sarkikKubbe(S, x, x + g, z, z + g, Y + hs, 'sivakrem', 'sivakrem', 1.0, .10, 32, 0); torna(S, 'kirmizitas', [(.42, -.03), (.30, -.045)][::1], t, 20, yog=.2); torna(S, 'lacivert', [(.28, -.05), (.10, -.06)], t, 16, yog=.2); kubbe(S, [x + g / 2, Y + H + .02, z + g / 2], 1.42, 'kursun', 32, .35, 0, 16, .06, .55, dip=.04)
    for x, z in ((A, z1), (x2, z1 + g), (A + g * 2, N), (A + 4 * g, N)): fener(S, x + g / 2, Y + 3.0, z + g / 2, 'altin', ask=2.1)
    for w in (box(A - .6, N - .6, B + .6, z1 + .2), box(A - .6, z1, x1 + .2, G), box(x2 - .2, z1, B + .6, G)): duzlem(S, 'kursun', yatay([0, Y + H, 0]), affinity.scale(w.difference(unary_union([shapely.Point(x + g / 2, z + g / 2).buffer(1.45, 12) for x, z in G_])), 1, -1, origin=(0, 0)), 0, 2.5, yog=.1); S.govde(w, Y + H - .2, Y + H)
    doseme(S, A - .6, B + .6, N - .6, z1 + .3, Y + .10, (.7, 1.2), .6, 'mermerb', ton=.10); [doseme(S, a, b, z1 + .3, G + .1, Y + .10, (.7, 1.2), .6, 'mermerb', yon='z', ton=.10) for a, b in ((A - .6, x1 + .3), (x2 - .3, B + .6))]; doseme(S, x1 + .3, x2 - .3, z1 + .3, G + .1, Y, (.8, 1.3), .7, 'mermerk', ton=.13)
    c = Cerceve([0, 0, 0], [1, 0, 0]); [S.engel(c, (a, Y - .5, u), (b, Y + .10, v)) for a, b, u, v in ((A - .6, B + .6, N - .6, z1 + .3), (A - .6, x1 + .3, z1, G + .1), (x2 - .3, B + .6, z1, G + .1))]; S.engel(c, (x1, Y - .5, z1), (x2, Y, G + .1)); [kutu(S, 'mermerb', c, *q, .012, ('alt',)) for q in ((x1 + .24, x2 - .24, Y - .1, Y + .10, z1 + .24, z1 + .32), (x1 + .24, x1 + .32, Y - .1, Y + .10, z1 + .3, G), (x2 - .32, x2 - .24, Y - .1, Y + .10, z1 + .3, G))]
    sadirvan(S, 37.25, 6.2, Y); ulucami(S)
def ulucami(S):
    """avlunun arkasındaki cami: haritadan yalnız görünür"""
    S.bolge = 'cami'; y = Y - 1.; ufuk.boy, e = (lambda *_: y + 1), ufuk.boy; ufuk.cami(S, 37.25, -15.5); ufuk.boy = e
    for x, h in ((21., 46), (53.5, 46)): ufuk.minare(S, x, -4.6, h, 1.25, y)
def sadirvan(S, x, z, y, r=1.45):
    """on iki yüzlü mermer şadırvan: musluklar, kafes, sekiz sütunlu geniş saçaklı kurşun külah"""
    o = np.array([x, y, z], float); halkaDoseme(S, x, z, y + .004, r + .9, r + 1.9, 16, 2, np.pi / 16, ('mermerb', 'andezit')); torna(S, 'mermerb', [(r + .62, -.02), (r + .62, .10), (r + .56, .14), (r + .30, .10), (r + .05, .08)], o, 48, sert=25); torna(S, 'mermerb', [(r + .02, .05), (r + .02, .16), (r - .02, .20), (r - .02, 1.02), (r + .05, 1.08), (r + .07, 1.20), (r - .08, 1.22), (r - .12, .9)], o, 12, True); duzlem(S, 'su', yatay(o + [0, 1.02, 0]), shapely.Point(0, 0).buffer(r - .1), 0, .5); n = 12
    for i in range(n):
        k = yonC(o, (r - .02) * np.cos(np.pi / 12), (i + .5) * 2 * np.pi / n + 0); e = Kemer(.52, .34); kemerTasi(S, k, e, 0, .62, .07, .03, 0, mal='sutunmer', gen=.1); [kutu(S, 'sutunmer', k, q * .29 - .035, q * .29 + .035, .20, .62, 0, .03, .006, ('arka',)) for q in (-1, 1)]; torna(S, 'altin', [(.045, 0), (.04, .012), (.012, .02), (.012, .10), (0, .10)], k.nok([0, .52, 0]), 10, eksen=k.n, yog=.4); boru(S, 'altin', k.nok([(0, .52, .09), (0, .52, .13), (0, .47, .14)]), .011, 6, yog=.3)
        if i % 2 == 0: q = k.nok([0, 0, .95]); torna(S, 'mermerb', [(.17, 0), (.15, .03), (.15, .30), (.19, .33), (.19, .38), (0, .38)], q, 16, yog=.5); S.engel(Cerceve(q, k.a), (-.17, 0, -.17), (.17, .38, .17))
        boru(S, 'altin', o + np.array([[np.sin(f) * (r - .06) , h, np.cos(f) * (r - .06)] for f, h in (((i) * np.pi / 6, 1.2), (i * np.pi / 6, 2.15))]), .012, 5, uc=False, yog=.2); boru(S, 'altin', o + np.array([[np.sin(f) * (r - .06), h, np.cos(f) * (r - .06)] for f, h in ((i * np.pi / 6, 1.25), ((i + 1) * np.pi / 6, 2.1))]), .008, 4, uc=False, yog=.1); boru(S, 'altin', o + np.array([[np.sin(f) * (r - .06), h, np.cos(f) * (r - .06)] for f, h in (((i + 1) * np.pi / 6, 1.25), (i * np.pi / 6, 2.1))]), .008, 4, uc=False, yog=.1)
    f = np.linspace(0, 2 * np.pi, 33)[:-1]; boru(S, 'altin', o + np.c_[np.sin(f) * (r - .06), np.full(32, 2.15), np.cos(f) * (r - .06)], .018, 6, True, yog=.3); R = r + .42
    for i in range(8): a = i * np.pi / 4 + np.pi / 8; sutun(S, x + np.sin(a) * R, z + np.cos(a) * R, y + .08, y + 2.75, .10, 16, 'sutunmer', 'mermerb', ust=.17, bas=.26, tab=.16)
    e = Kemer(2 * R * np.sin(np.pi / 8) - .28, .42); b = 2 * R * np.tan(np.pi / 8) * np.cos(np.pi / 8) ** 1
    for i in range(8):
        k = yonC(o, R * np.cos(np.pi / 8), i * np.pi / 4); q = box(-R * np.sin(np.pi / 8), 2.75, R * np.sin(np.pi / 8), 3.45).difference(e.dilim(0, 2.75, 8))
        for m, w in ((k.kay(0, 0, .09), q), (k.ters(0, -.09), q)): duzlem(S, 'sovebeyaz', m, w, 0, 0)
        kemerTasi(S, k, e, 0, 2.75, .13, .11, -.11, -.11, arka=-.11, mal='sovebeyaz', iki='kirmizitas', gen=.14); kutu(S, 'cini', k, -R * .30, R * .30, 3.18, 3.40, .09, .105, .003, ('arka',))
    torna(S, 'soveahsap', [(R - .1, 3.45), (R + 1.05, 3.40), (R + 1.10, 3.44), (R + 1.10, 3.52)], o, 8, True, ref=[np.sin(np.pi / 8), 0, np.cos(np.pi / 8)]); torna(S, 'kursun', [(R + 1.12, 3.52), (R + .15, 3.95), (R - .15, 4.05)], o, 8, True, ref=[np.sin(np.pi / 8), 0, np.cos(np.pi / 8)]); torna(S, 'sovebeyaz', [(R + .1, 3.44), (R - .22, 3.47), (R - .24, 3.52)][::-1], o, 8, True, ref=[np.sin(np.pi / 8), 0, np.cos(np.pi / 8)]); g = np.linspace(0, np.pi / 2, 9); torna(S, 'sivakrem', np.c_[(R - .24) * np.cos(g), 3.52 + .62 * np.sin(g)][::-1], o, 32); torna(S, 'kirmizitas', [(.40, 4.105), (.30, 4.11)][::-1], o, 24, yog=.3); kubbe(S, o + [0, 4.02, 0], R - .15, 'kursun', 40, .0, 0, 24, -.25, .9); S.donel(o, [(r + .05, 0), (r + .05, 1.2)], n=12); S.donel(o, [(r - .05, 1.2), (r - .05, 2.15)], n=12); S.donel(o, [(R + 1.1, 3.42), (R, 4.0), (.4, 5.6)], n=10)
def baglar(S):
    """avlunun kısa geçitleri"""
    S.bolge = 'baglar'; gecitT(S, (24.02, 7.8), (27.48, 7.8), 2.92, Y, 2.1, K=1.47); gecitT(S, (47.02, 7.8), (50.98, 7.8), 2.72, Y, 2.0, lamba=(.5,), K=1.53); gecitT(S, (38, 12.02), (38, 13.98), 3.62, Y, 2.5, K=1.82)
    D = Duvar(S, (51, 9.6), (51, 6), Y, Y + 6.8, 'kesme', .6, tas=dict(yuk=.42, boy=(.6, 1.1), pah=.007)); kemerGec(D, 1.8, 2.7, 2.0, K=1.51); D.bitir(); harpusta(S, (51, 9.6), (51, 6), Y + 6.8, .5)
def cesmeSok(S):
    """çarşının doğu kapısından kule meydanına inen kısa sokak; duvarda Osmanlı çeşmesi"""
    S.bolge = 'cesme'; D = Duvar(S, (42.1, 23), (42.1, 18), Y, Y + 7., 'kesme', .6, tas=dict(yuk=.42, boy=(.6, 1.1), pah=.007)); kemerGec(D, 23 - 19.25, 2.42, 2.05, K=1.36); doseme(S, 41.4, 42.15, 18., 20.5, Y + .002, (.6, 1.1), .75, 'andezit', yon='z', ton=.1); D.bitir(); harpusta(S, (42.1, 23), (42.1, 18), Y + 7., .5)
    k3 = (3.45, 3.05, 2.95); evIst(S, (42.1, 18), (43., 18), Y, 'kesme', (3.45, 3.0), n=1, der=.8, sacak='silme', bant=False, kose_=False) if False else Duvar(S, (42.1, 18), (43., 18), Y, Y + 7., 'kesme', .5).bitir(); evIst(S, (43., 18), (46.4, 18), Y, 'blpembe', k3, der=4.8, n=2, cum=(1.75, 2.0, .8, 1, 2), kapi_=1.05, kapir='yesil', trim='sovekrem', tepe=(None, None)); D = Duvar(S, (46.4, 18), (51, 18), Y, Y + 5.2, 'kesme', .6, tas=dict(yuk=.42, boy=(.6, 1.1), pah=.007)); cesme(D, 2.3); D.bitir(); harpusta(S, (46.4, 18), (51, 18), Y + 5.2, .5); from bitki import sarmasik
    evIst(S, (51, 23), (46.8, 23), Y, 'blkrem', k3, alt=[(2.1, 2.5, 'ahsap')], tab=12, tente_='tente1', sacak='silme', yay=.2, tac='kilit', trim='sovebeyaz'); Duvar(S, (43., 23), (42.1, 23), Y, Y + 7., 'kesme', .5).bitir(); evIst(S, (46.8, 23), (43., 23), Y, 'blgok', k3, kapi_=2.7, n=2, cum=(1.9, 2.2, .8, 1, 2), kapir='kapi', trim='soveahsap'); yolX(S, 42, 51, 18, 23, Y)
def yolX(S, x0, x1, z0, z1, y):
    m = (z0 + z1) / 2; [duzlem(S, 'arnavut', yatay([0, y - .005, 0]), box(x0, -b, x1, -a), 0, .8, uv=S.r.random(2) * 5) for a, b in ((z0 + .75, m - .5), (m + .5, z1 - .75))]; doseme(S, x0, x1, m - .5, m + .5, y, (.5, .9), .33, 'andezit', ton=.12); [doseme(S, x0, x1, a, a + .75, y, (.6, 1.1), .75, 'andezit', ton=.13) for a in (z0, z1 - .75)]; S.govde(box(x0, z0, x1, z1), y - .5, y)
def cesme(D, s):
    """duvar çeşmesi: sivri kemerli niş, çini ayna taşı, kitabe, yalak, geniş saçak"""
    S = D.S; c = D.c; kutu(S, 'mermerb', c, s - 1.55, s + 1.55, 0, 4.1, -.02, .22, .03, ('arka',)); D.ort(box(s - 1.5, 0, s + 1.5, 4.0)); k = c.kay(s, 0, .22); e = Kemer(1.7, 1.02); duzlem(S, 'cini', k, e.aciklik(0, .7, 1.75), .012, 0); kemerTasi(S, k, e, 0, 1.75, .28, .10, 0, mal='mermerb', iki='kirmizitas', gen=.2); [kutu(S, 'mermerb', k, q * .99 - .14, q * .99 + .14, 0, 1.75, -.01, .10, .014, ('arka',)) for q in (-1, 1)]
    prizma(S, 'mermerb', k, [(-.34, .95), (.34, .95), (.34, 1.5), (0, 1.85), (-.34, 1.5)], .05, 0, .014); rozet(S, k, 0, 1.48, .13, .05); torna(S, 'altin', [(.06, 0), (.05, .02), (.016, .03), (.016, .14), (0, .14)], k.nok([0, 1.12, .05]), 12, eksen=k.n, yog=.4); boru(S, 'altin', k.nok([(0, 1.12, .17), (0, 1.12, .22), (0, 1.05, .24)]), .015, 7, yog=.3); kutu(S, 'kitabe', k, -1.1, 1.1, 3.12, 3.62, -.01, .03, .01, ('arka',)); kitabeYazi(S, k, 3.10, .035)
    kutular(S, 'mermerb', k, [[-1.0, 0, 0], [-1.0, 0, .62], [-1.0, 0, 0], [.86, 0, 0], [-1., 0, 0]], [[1.0, .16, .76], [1.0, .68, .76], [-.86, .68, .76], [1.0, .68, .76], [1.0, .70, .06]], .016, ('arka',)); duzlem(S, 'su', Cerceve(k.nok([0, .55, 0]), k.a, -k.n, k.b), box(-.9, -.68, .9, 0), 0, .4); S.engel(k, (-1, 0, 0), (1, .68, .76)); S.engel(c, (s - 1.55, 0, 0), (s + 1.55, 4.1, .22))
    kutu(S, 'soveahsap', c, s - 2.0, s + 2.0, 4.1, 4.2, -.02, 1.0, .01, ('arka',)); dortgen(S, 'kursun', [c.nok(q) for q in ([s - 2.05, 4.2, 1.05], [s + 2.05, 4.2, 1.05], [s + 1.8, 4.75, 0], [s - 1.8, 4.75, 0])]); [dortgen(S, 'kursun', [c.nok(q) for q in ([s + v * 2.05, 4.2, 1.05], [s + v * 2.05, 4.2, 0], [s + v * 1.8, 4.75, 0], [s + v * 1.8, 4.75, 0])][::v]) for v in (1, -1)]; [konsol(S, c, s + v, 4.1, .7, .6, .16, 'soveahsap') for v in (-1.35, 1.35)]
def kapiMeydan(S):
    """Kapalıçarşı'nın büyük kapısı, basamaklar ve sebilli meydan"""
    S.bolge = 'sebil'; T = dict(yuk=.44, boy=(.65, 1.15), pah=.008); D = Duvar(S, (34, 42.9), (42, 42.9), 0, 11.6, 'kesme', .9, tas=T); c = D.c; s = 4.; kemerGec(D, s, 3.4, 2.6, Y, .9, .46); [kutu(S, 'mermerb', c, s + q * 2.75 - .42, s + q * 2.75 + .42, 0, Y + 5.6, -.02, .30, .03, ('arka',)) for q in (-1, 1)]
    for q in (-1, 1): p = c.nok([s + q * 2.12, 0, .30]); sutun(S, p[0], p[2], Y, Y + 3.3, .17, 20, 'sutunmer', 'mermerb', ust=.27)
    kutu(S, 'mermerb', c, s - 3.25, s + 3.25, Y + 5.15, Y + 5.5, -.02, .36, .03, ('arka',)); kutu(S, 'kitabe', c, s - 2.2, s + 2.2, Y + 5.62, Y + 6.6, -.02, .10, .02, ('arka',)); tabela(S, c, s, Y + 6.1, 3.7, .92, 22, d=.12, kal=.03); silme(S, [(34, 42.9), (42, 42.9)], Y + 7.15, 'sacak', 'sovebeyaz'); e = Kemer(5.0, 1.9); kemerTasi(S, c.kay(0, 0, 0), e, s, Y + 7.6, .3, .12, -.3, mal='sovebeyaz', iki='kirmizitas'); duzlem(S, 'blkrem', c, e.dilim(s, Y + 7.6, 8), .03, 0); torna(S, 'altin', [(.7, 0), (.7, .04), (.58, .06), (.5, .02), (0, .02)], c.nok([s, Y + 8.4, .03]), 28, eksen=c.n); torna(S, 'kitabe', [(.5, .03), (0, .03)], c.nok([s, Y + 8.4, .03]), 24, eksen=c.n)
    D.ort(box(s - 3.2, 0, s + 3.2, Y + 7.2).difference(box(s - 1.7, Y, s + 1.7, Y + 4))); D.bitir(); harpusta(S, (34, 42.9), (42, 42.9), 11.6, .8); [kutu(S, 'mermerb', c, a, a + .5, 11.68, 12.3, -.5, .02, .03, ('alt',)) for a in np.arange(.15, 7.5, .86)]; merdivenK(S, 36.3, 41.6, 47.4, 42.9, 0, Y, 14, 'andezit'); doseme(S, 35.9, 40.1, 41.9, 42.95, Y, (.6, 1.), .5, 'mermerk')
    c2 = Cerceve([36.15, 0, 42.9], [0, 0, 1]); K = Cerceve([0, 0, 0], [1, 0, 0]) # basamak yanı duvarı
    for x in (36.15, 41.75): k = Cerceve([x, 0, 42.9], [0, 0, 1], YUK); prizma(S, 'mermerb', k, [(0, 0), (4.8, 0), (4.8, .95), (4.3, .95), (.0, Y + .95)][::1] if True else None, .16, -.16, .02, arka=True); S.kati.append(('tas', np.array([k.nok([a, b, d]) for a, b in ((0, 0), (4.8, 0), (4.8, .95), (4.3, .95), (0, Y + .95)) for d in (-.16, .16)])))
    # meydanın evleri
    k3 = (3.45, 3.05, 2.95); B = Duvar(S, (34, 46.6), (34, 42.9), 0, 8.4, 'kesme', .6, tas=T); kemerGec(B, 46.6 - 44.375, 2.4, 1.85); B.bitir(); harpusta(S, (34, 46.6), (34, 42.9), 8.4, .5)
    evIst(S, (34, 60), (34, 55.2), 0, 'blhardal', k3, kapi_=3.5, cum=(2.4, 2.4, .8, 1, 2), kapir='yesil', trim='sovekrem', tepe=(None, 10)); evIst(S, (34, 55.2), (34, 50.8), 0, 'blgri', k3, alt=[(2.2, 2.6, 'ahsap')], tab=16, tente_='tente2', sacak='silme', yay=.2, tac='kilit', tepe=(10, 10)); evIst(S, (34, 50.8), (34, 46.6), 0, 'blturkuaz', k3, kapi_=1.2, cum=(2.2, 2.3, .8, 1, 1), kapir='blbordoa', trim='soveahsap', tepe=(10, 8.4))
    evIst(S, (42, 42.9), (42, 48.), 0, 'blbordo', k3, kapi_=None, sacak='silme', trim='sovekrem', tepe=(None, 10)); evIst(S, (42, 48.), (42, 53.6), 0, 'blkrem', k3, alt=[(1.6, 2.2, 'kepenk'), (4.1, 2.2, 'ahsap')], tab=15, tente_='tente3', cum=(2.8, 2.6, .8, 1, 2), trim='sovebeyaz', tepe=(10, 10)); evIst(S, (42, 53.6), (42, 60), 0, 'blnane', k3, kapi_=1.5, n=3, yay=.2, tac='kilit', kapir='kapi', trim='sovekrem', tepe=(10, None))
    m = 38.; [duzlem(S, 'arnavut', yatay([0, -.005, 0]), affinity.scale(p, 1, -1, origin=(0, 0)), 0, .8, uv=S.r.random(2) * 5) for p in (box(34.75, 42.9, 36.3, 60), box(36.3, 47.4, 41.25, 60))]; [doseme(S, a, a + .75, 42.9 if a < 36 else 47.4, 60, 0, (.6, 1.1), .75, 'andezit', yon='z', ton=.13) for a in (34, 41.25)]; S.govde(box(34, 42.9, 42, 60), -.5, 0); sebil(S, m, 53.6, 0); halkaDoseme(S, m, 53.6, .004, 2.0, 2.9, 16, 2, np.pi / 16, ('andezit', 'granitk'))
def sebil(S, x, z, y, r=1.7):
    """sekizgen sebil: mermer gövde, pirinç şebekeler, çok geniş kurşun saçak"""
    o = np.array([x, y, z], float); R = r / np.cos(np.pi / 8); q8 = dict(ref=[np.sin(np.pi / 8), 0, np.cos(np.pi / 8)]); torna(S, 'andezit', [(R + .5, 0), (R + .5, .16), (R + .2, .17), (R + .2, .32), (R, .33)], o, 8, True, **q8); b = 2 * r * np.tan(np.pi / 8)
    for i in range(8):
        k = yonC(o, r, i * np.pi / 4, .32); e = Kemer(b - .42, .40); p = e.aciklik(0, .95, 2.05); duzlem(S, 'mermerb', k, box(-b / 2, 0, b / 2, 3.3).difference(p), 0, .5); q = cevre_(p); pervaz(S, 'mermerb', k, q, 0, -.22); duzlem(S, 'karanlik', k, p, -.24, 0, yog=.1); kutu(S, 'mermerb', k, -b / 2 + .16, b / 2 - .16, .18, .72, -.01, .035, .012, ('arka',)); rozet(S, k, 0, .45, .17, .035); kutu(S, 'mermerb', k, -b / 2 + .1, b / 2 - .1, .86, .95, -.2, .12, .012, ('arka',)); kemerTasi(S, k, e, 0, 2.05, .13, .04, -.02, mal='mermerb', iki='kirmizitas', gen=.13); kutu(S, 'cini', k, -b / 2 + .12, b / 2 - .12, 2.66, 3.02, -.01, .015, .003, ('arka',))
        for u in np.linspace(-b / 2 + .27, b / 2 - .27, 6): boru(S, 'altin', k.nok([(u, .95, -.10), (u, 2.3, -.10)]), .010, 5, uc=False, yog=.2)
        for v in np.arange(1.1, 2.3, .22): boru(S, 'altin', k.nok([(-b / 2 + .2, v, -.10), (b / 2 - .2, v, -.10)]), .008, 5, uc=False, yog=.2)
        a = i * np.pi / 4 + np.pi / 8; torna(S, 'sutunmer', [(.10, 0), (.10, .12), (.07, .16), (.065, 2.6), (.09, 2.66), (.11, 2.8)], o + [np.sin(a) * R, .33, np.cos(a) * R], 12, yog=.5)
    torna(S, 'sovebeyaz', [(R, 3.6), (R + .10, 3.64), (R + .14, 3.78), (R + .1, 3.82)], o, 8, True, **q8); torna(S, 'soveahsap', [(R, 3.82), (R + 1.35, 3.76), (R + 1.42, 3.80), (R + 1.42, 3.90)], o, 8, True, **q8); torna(S, 'kursun', [(R + 1.45, 3.90), (R + .3, 4.35), (R - .2, 4.5)], o, 8, True, **q8); kubbe(S, o + [0, 4.4, 0], r - .15, 'kursun', 40, .3, 0, 20, -.1, .9); S.donel(o, [(R + .5, 0), (R + .5, .17)], n=8); S.donel(o, [(R + .02, .1), (R + .02, 3.8)], n=16); S.donel(o, [(R + 1.4, 3.78), (R, 4.4), (.5, 6.2)], n=8)
def bati(S):
    """batı sokağı: rıhtımdan sarnıç kapısına"""
    S.bolge = 'bati'; k3 = (3.45, 3.05, 2.95); D = Duvar(S, (4, 50.6), (11, 50.6), 0, 7.6, 'moloz', .6); kemerGec(D, 7.75 - 4, 2.8, 2.0, iki='bazalt'); tabela(S, D.c, 3.75, 4.35, 2.4, .6, 23, d=.05); w = Kemer(.9, .45); [(D.ac(w.aciklik(s, 5.2, 6.1), .3, 'sovebeyaz', 'cam'), kemerTasi(S, D.c, w, s, 6.1, .2, .05, -.02, mal='sovebeyaz')) for s in (1.6, 3.75, 5.9)]; D.bitir(); harpusta(S, (4, 50.6), (11, 50.6), 7.6, .5)
    evIst(S, (4, 60.4), (4, 55.4), 0, 'blpembe', k3, kapi_=3.6, cum=(2.5, 2.3, .8, 1, 2), kapir='yesil', tepe=(None, 9)); evIst(S, (4, 55.4), (4, 50.6), 0, 'blkrem', (3.45, 3.05), kapi_=1.3, n=3, sacak='silme', kapir='kapi', trim='sovekrem', tepe=(10, None)); evIst(S, (11, 50.6), (11, 55.6), 0, 'blgok', k3, kapi_=1.3, cum=(2.6, 2.4, .8, 1, 2), kapir='kapi', trim='soveahsap', tepe=(None, 10)); evIst(S, (11, 55.6), (11, 60), 0, 'blhardal', k3, alt=[(2.2, 2.6, 'kepenk')], tab=17, sacak='silme', yay=.2, tac='kilit', tepe=(10, None)); yol(S, 3.9, 11.1, 50.6, 60, 0); zemin(S, box(6.2, 49.9, 9.3, 50.7), 0, 'andezit')
    camasirB(S, (4.1, 6.9, 57), (10.9, 7.2, 56.2), ['havlu', 'carsaf', 'gomlek', 'atlet', 'corap', 'pantolon']); p = kablo(S, (4, 6.3, 53), (11, 6.5, 52.4), .4, n=8); [ampul(S, q) for q in p[2:-1:2]]
def yol(S, x0, x1, z0, z1, y):
    from halic import yol as y_
    y_(S, x0, x1, z0, z1, y)
def rihtim(S):
    """Karaköy rıhtımı: iskele binası, taş kıyı, babalar, zincir, lambalar; saldırı başlangıcı"""
    S.bolge = 'rihtim'; k3 = (3.45, 3.05, 2.95); k4 = (3.7, 3.2, 3.1, 2.9); x = 11.
    for w, renk, k in ((6.4, 'kesme', dict(kh=k4, alt=[(1.8, 2.4, 'kepenk'), (4.6, 2.4, 'ahsap')], n=3, yay=.2, tac='kilit', sacak='silme', trim='tas', tab=0, tente_='tente1')), (5.4, 'blturkuaz', dict(kapi_=1.4, cum=(3.4, 2.5, .8, 1, 2), kapir='kapi')), (6., 'blkrem', dict(kh=k4, alt=[(3., 3.0, 'ahsap')], n=3, sacak='silme', trim='sovebeyaz', tab=3, tente_='tente2')), (5.2, 'blbordo', dict(kapi_=3.9, cum=(2.6, 2.5, .8, 1, 2), kapir='yesil', trim='sovekrem'))): b = x + w; evIst(S, (x, 60), (b, 60), 0, renk, tepe=(None if x == 11 else 10 if w != 5.4 else 13, None if b > 33 else 10 if w == 6. or w == 6.4 else 13), **k); x = b
    x = 42.
    for w, renk, k in ((5.6, 'blgok', dict(kapi_=4.2, cum=(2.8, 2.6, .8, 1, 2), kapir='kapi', trim='sovebeyaz')), (6.2, 'kaba', dict(kh=k4, alt=[(1.8, 2.3, 'ahsap'), (4.5, 2.3, 'kepenk')], n=3, yay=.2, tac='kilit', sacak='silme', trim='tas', tab=15, tente_='tente3')), (5.4, 'blhardal', dict(kapi_=1.4, cum=(3.2, 2.5, .8, 1, 2), kapir='yesil', trim='sovekrem')), (5.8, 'blgri', dict(kh=k4, alt=[(2.9, 2.8, 'kepenk')], n=3, sacak='silme', tab=14, tente_='tente1'))): b = x + w; evIst(S, (x, 60), (b, 60), 0, renk, tepe=(None if x == 42 else 10 if w != 5.4 else 13, None if b > 64 else 10 if w in (6.2,) else 13 if w != 5.8 else None), **k); x = b
    evIst(S, (4, 70), (4, 65.2), 0, 'blgri', k3, kapi_=None, sacak='silme', tepe=(None, 10)); evIst(S, (4, 65.2), (4, 60.4), 0, 'blnane', k3, kapi_=3.5, cum=(2.4, 2.3, .8, 1, 2), kapir='kapi', tepe=(10, None)); evIst(S, (73, 60.2), (73, 65), 0, 'kesme', k4, alt=[(2.4, 2.6, 'kepenk')], tab=4, n=3, yay=.2, tac='kilit', sacak='silme', trim='tas', tepe=(10, 10)); evIst(S, (73, 65), (73, 70), 0, 'blkrem', k3, kapi_=1.3, cum=(2.7, 2.4, .8, 1, 2), kapir='yesil', tepe=(13, None))
    # zemin ve kıyı
    duzlem(S, 'arnavut', yatay([0, -.005, 0]), box(4.75, -68.4, 72.3, -61.3), 0, .8); doseme(S, 4.8, 72.2, 60, 61.35, 0, (.7, 1.2), .66, 'andezit', ton=.13); [doseme(S, 4, 73, z, z + w, .002, (.8, 1.5), w, m, ton=.13) for z, w, m in ((64.4, .5, 'granitk'),)]; [doseme(S, a, a + .8, 60, 69., .001, (.6, 1.1), .8, 'andezit', yon='z', ton=.13) for a in (4, 72.2)]; doseme(S, 4, 73, 68.35, 70.05, .01, (1.0, 1.9), .84, 'granitk', ton=.12, pah=.014); S.govde(box(3.5, 59.9, 73.5, 70.05), -.5, 0); S.govde(box(3, 70.0, 74, 70.4), 0, 9, 'y:tas'); D, L = cephe((4, 70.05), (73, 70.05), -3.2); sira(S, 'andezit', D, 0, L, 0, 3.19, 0, -.3, (.9, 1.7), .5, .02, .012, .14, ('arka',)); S.engel(D, (0, 3, -.02), (L, 9.5, .3), 'golge')
    for i, x in enumerate(np.arange(6., 72.5, 3.6)): # babalar ve zincir
        torna(S, 'korkuluk', [(.17, 0), (.17, .05), (.12, .09), (.105, .52), (.15, .56), (.17, .62), (.15, .70), (.08, .75), (0, .76)], [x, .01, 69.5], 16); S.donel([x, 0, 69.5], [(.15, 0), (.15, .75)], n=8)
        if x + 3.6 < 72.5 and not 33 < x < 38: t = np.linspace(0, 1, 15); boru(S, 'korkuluk', np.c_[x + 3.6 * t, .60 - .26 * 4 * t * (1 - t), np.full(15, 69.5)], .020, 6, uc=False, yog=.3)
    from esya import lambaDirek, bank
    for x in (9., 23., 46.5, 60.5): lambaDirek(S, x, 67.7, 0)
    iskele(S)
def iskele(S):
    """vapur iskelesi: çini kuşaklı, turkuaz saçaklı tek katlı bina; iki ucunda küçük kubbe"""
    S.bolge = 'iskele'; x0, x1, z0, z1 = 26.6, 34.6, 64.2, 67.6; H = 4.1; T = dict(yuk=.40, boy=(.55, 1.), pah=.007)
    for p, q in (((x0, z1), (x1, z1)), ((x1, z1), (x1, z0)), ((x1, z0), (x0, z0)), ((x0, z0), (x0, z1))):
        D = Duvar(S, p, q, 0, H, 'kesme', .4, tas=T); n = 4 if D.L > 5 else 1
        for i in range(n):
            s = (i + .5) * D.L / n; e = Kemer(1.15, .66)
            if n == 4 and i in (1, 2) and p[1] == z0 and False: pass
            D.ac(e.aciklik(s, .02 if (n == 4 and i % 2) else .85, 2.15), .24, 'mermerb', 'cam'); kemerTasi(S, D.c, e, s, 2.15, .24, .05, -.02, mal='mermerb', iki='kirmizitas', gen=.18); D.ort(e.dilim(s, 2.15, 6, .22)); dograma(S, D.c, s - .56, s + .56, .04 if (n == 4 and i % 2) else .85, 2.8, -.14, 'yesil', yatay=(.4, .72), cam=None)
        kutu(S, 'cini', D.c, .1, D.L - .1, 3.18, 3.62, -.02, .02, .003, ('arka',)); D.ort(box(.1, 3.18, D.L - .1, 3.62)); [kutu(S, 'mermerb', D.c, .1, D.L - .1, a, a + .07, -.02, .05, .01, ('arka',)) for a in (3.10, 3.63)]; D.bitir()
        X = np.arange(.3, D.L, .62); [prizma(S, 'soveahsap', Cerceve(D.c.nok([x, H, 0]), D.c.n, D.c.b), [(0, -.42), (.12, -.38), (.95, -.10), (.95, 0), (0, 0)], .04, -.04, .006, arka=True, yog=.4) for x in X]
        if n == 4: tabela(S, D.c, D.L / 2, 3.42, 3.4, .52, 24, d=.05)
    c = Cerceve([(x0 + x1) / 2, H, (z0 + z1) / 2], [1, 0, 0]); w, d = (x1 - x0) / 2 + 1.0, (z1 - z0) / 2 + 1.0; kutu(S, 'soveahsap', c, -w, w, 0, .07, -d, d, .01, ()); [dortgen(S, 'kiremit', [c.nok(q) for q in Q], kafes=.8) for Q in (((-w - .05, .08, d + .05), (w + .05, .08, d + .05), (w - d, 1.35, 0), (d - w, 1.35, 0)), ((w + .05, .08, -d - .05), (-w - .05, .08, -d - .05), (d - w, 1.35, 0), (w - d, 1.35, 0)), ((w + .05, .08, d + .05), (w + .05, .08, -d - .05), (w - d, 1.35, 0), (w - d, 1.35, 0)), ((-w - .05, .08, -d - .05), (-w - .05, .08, d + .05), (d - w, 1.35, 0), (d - w, 1.35, 0)))]
    kutu(S, 'kesme', c, -1.3, 1.3, .3, 1.9, -1.3, 1.3, .02, ('alt',)); kubbe(S, c.nok([0, 1.88, 0]), 1.25, 'kursun', 36, .3, 0, 16, 0, .9); S.kati.append(('ahsap', np.array([c.nok(q) for q in ((-w, 0, -d), (w, 0, -d), (w, 0, d), (-w, 0, d), (d - w, 1.4, 0), (w - d, 1.4, 0))])))
