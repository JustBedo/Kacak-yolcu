# Han avlusu (B alanı): iki katlı revak, odalar, taç kapı içi, havuz, taş döşeme
from parcalar import *
TAS = dict(yuk=.33, boy=(.42, .92)); Y1 = 1.8; X0, X1, Z0, Z1 = 7.6, 26.4, 8.8, 26.4; XB, ZB = 3.6, 4.8 # açık avlu ve revak arkası
def han(S):
    S.bolge = 'han_alt'; hs = 2.55; HK = 4.95; YR = Y1 + .16
    # alt revak
    xs = [.4 + 3.76 * i for i in range(6)]; zs = [.4 + 3.52 * i for i in range(6)]
    revakDuvari(S, (6.8, Z0), (X1, Z0), Y1, xs, .8, .8, hs, 1.72, HK); revakDuvari(S, (X0, Z1), (X0, 8.0), Y1, zs, .8, .8, hs, 1.62, HK, atla=(5,))
    ax = [6.8 + x for x in xs]; az = [Z1 - z for z in zs] # ayak merkezleri (dünya)
    # arka duvarlar, gömme ayaklar, oda kapıları
    D = Duvar(S, (XB, ZB), (X1, ZB), Y1, Y1 + 4.9, kal=.6, tas=TAS); G = Duvar(S, (XB, Z1), (XB, ZB), Y1, Y1 + 4.9, kal=.6, tas=TAS)
    for i in range(5):
        m = (ax[i] + ax[i + 1]) / 2 - XB; kapi(D, m - .55, .98, 1.72, h0=.16, t=.24, der=.30); pencereKucuk(D, m + .75, 1.45, .55, .75)
        m = Z1 - (az[i] + az[i + 1]) / 2; kapi(G, m - .5, .98, 1.72, h0=.16, t=.24, der=.30); pencereKucuk(G, m + .75, 1.45, .55, .75)
    D.bitir(); G.bitir()
    for x in ax[:-1]: ayak(S, x, ZB + .14, .62, .28, Y1, Y1 + hs, taban=False)
    for z in az[:-1]: ayak(S, XB + .14, z, .62, .28, Y1, Y1 + hs, (0, 0, -1), taban=False)
    # tonozlar ve takviye kemerleri
    y = Y1 + hs
    for a, b in zip(ax[:-1], ax[1:]): caprazTonoz(S, 'kesme', a + (.0 if a > 7.3 else .0), b, ZB, 8.0, y, 2.02)
    for a, b in zip(az[1:], az[:-1]): caprazTonoz(S, 'kesme', XB, 6.8, a, b, y, 2.02)
    caprazTonoz(S, 'kesme', XB, 7.2, ZB, 8.4, y, 2.02)
    for x in ax[:-1]: c = Cerceve([x, y, 8.0], [0, 0, -1]); kemerTasi(S, c, Kemer(3.2 - .28, 1.82), (3.2 - .28) / 2, 0, .48, .24, -.24, arka=-.24, gen=.27)
    for z in az[:-1]: c = Cerceve([XB + .28, y, z], [1, 0, 0]); kemerTasi(S, c, Kemer(3.2 - .28, 1.82), (3.2 - .28) / 2, 0, .48, .24, -.24, arka=-.24, gen=.27)
    # revak zemini ve kenar basamağı
    doseme(S, XB, 6.8, ZB, Z1, YR, (.55, .95), .42, 'mermer', yon='z'); doseme(S, 6.8, X1, ZB, 8.0, YR, (.55, .95), .42, 'mermer')
    c, L = cephe((X0 + .06, Z1), (X0 + .06, Z0 + .06), Y1); sira(S, 'tas', c, 0, L, -.05, .16, 0, -.92, (.7, 1.2), .21, .014, .003, ustac=True); c, L = cephe((X0 + .06, Z0 + .06), (X1, Z0 + .06), Y1); sira(S, 'tas', c, 0, L, -.05, .16, 0, -.92, (.7, 1.2), .21, .014, .003, ustac=True)
    S.govde([(XB, ZB), (X1, ZB), (X1, Z0 + .06), (X0 + .06, Z0 + .06), (X0 + .06, Z1), (XB, Z1)], Y1 - .4, YR)
    # avlu zemini
    hx, hz = 16.2, 17.6; delik = Polygon(cember(8, 3.42 / np.cos(np.pi / 8), (hx, hz), np.pi / 8)); b = .55; halkaDoseme(S, hx, hz, Y1, 2.44, 3.12); halkaDoseme(S, hx, hz, Y1, 3.12, 3.42, adet=4, mal=('bazalt',))
    doseme(S, X0 + b, X1 - b, Z0 + b, Z1 - b, Y1, (.6, 1.05), .50, 'mermer', delik=delik, ton=.15)
    for q in ((X0, X0 + b, Z0 + b, Z1 - b, 'z'), (X1 - b, X1, Z0 + b, Z1 - b, 'z'), (X0, X1, Z0, Z0 + b, 'x'), (X0, X1, Z1 - b, Z1, 'x')): doseme(S, *q[:4], Y1, (.5, .9), .28, 'parke', yon=q[4], ton=.10)
    S.govde([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], Y1 - .5, Y1); havuz(S, hx, hz, Y1)
    # kat silmesi
    S.bolge = 'han_ust'; yk = Y1 + HK; silme(S, [(X0, Z1), (X0, Z0), (X1, Z0)], yk, 'kat'); galeri(S, ax, az, yk + .20)
    dogu(S); guney(S)
def hanEk(S):
    """köşe tonozu ile batı kanadının arasındaki takviye kemeri ve gömme ayağı. Kendi rastgele dizisiyle en sonda kurulur: haritanın geri kalanı değişmez"""
    r = S.r; S.r = np.random.default_rng(41); S.bolge = 'han_alt'; hs = 2.55; z = 8.4; ayak(S, XB + .14, z, .62, .28, Y1, Y1 + hs, (0, 0, -1), taban=False)
    kemerTasi(S, Cerceve([XB + .28, Y1 + hs, z], [1, 0, 0]), Kemer(3.2 - .28, 1.82), (3.2 - .28) / 2, 0, .48, .24, -.24, arka=-.24, gen=.27); S.r = r
def pencereKucuk(D, s, h, w=.55, hh=.75): # küçük demir parmaklıklı oda penceresi
    S, c = D.S, D.c; a, b = s - w / 2, s + w / 2; D.ac(box(a, h, b, h + hh), .24, ark=('kesme', .23)); D.ort(box(a - .13, h - .12, b + .13, h + hh + .16)); kutular(S, 'tas', c, [[a - .15, h - .14, 0], [a - .15, h + hh, 0], [a - .15, h, 0], [b, h, 0]], [[b + .15, h, .035], [b + .15, h + hh + .18, .028], [a, h + hh, .022], [b + .15, h + hh, .022]], .008, ('arka',)); demirKafes(S, c, a, b, h, h + hh, -.06, .009, .11, .13); duzlem(S, 'karanlik', c, box(a, h, b, h + hh), -.23, 0)
def galeri(S, ax, az, y):
    """üst kat: taş korkuluk, ikiz kemerler, ince sütunlar, ahşap tavan, arka duvar"""
    hs, K, T = 2.05, .92, 3.62; w = d = .5; ZA, XA = 6.2, 5.0; kx, kz = X0 - .25, Z0 - .25; g_ = .40 # ZA, XA: arka duvarlar; (kx, kz): köşe ayağı
    for p0, p1, M in (((X0 - g_, Z0), (X1, Z0), [x - X0 + g_ for x in [kx] + ax[1:]]), ((X0, Z1), (X0, Z0 - g_), [Z1 - z for z in az[:-1] + [kz]])):
        kuz = p0[1] == Z0; c, L = cephe(p0, p1, y); P = box(0, hs, L, T); D = []
        for i, (a, b) in enumerate(zip(M[:-1], M[1:])):
            g = (b - a - w) / 2 - .11; m = (a + b) / 2; k = Kemer(g, K)
            for s in (m - .11 - g / 2, m + .11 + g / 2): D.append(k.dilim(s, hs, 6, .17)); kemerTasi(S, c, k, s, hs, .20, .02, -g_, arka=-g_, gen=.20, duvar=0)
            q = c.nok([m, 0, -.20]); sutun(S, q[0], q[2], y + .92, y + hs, .095, 16, 'mermer', 'tas', bas=.24, tab=.13, ust=.17, engel=False); korkulukTas(S, c, a + w / 2, b - w / 2, 0, .92, -.02, .16)
        for i, s in enumerate(M):
            if not kuz and i == len(M) - 1: continue
            q = c.nok([s, 0, -d / 2]); ayak(S, q[0], q[2], w, d, y, y + hs, c.a, engel=False, taban=False, yuk=.34)
        P = P.difference(unary_union(D)); tasOrgu(S, 'kesme', c, P, 0, .33, (.42, .92)); derz(S, c, P); q = affinity.scale(P, -1, 1, origin=(L / 2, 0)); c2 = c.ters(L, -g_); tasOrgu(S, 'kesme', c2, q, 0, .33, (.42, .92)); derz(S, c2, q)
    # tavan: kirişler ve tahtalar
    for (x0, x1, z0, z1, dogu_) in ((XA, X1, ZA, Z0 - g_, True), (XA, X0 - g_, Z0 - g_, Z1, False)):
        c = Cerceve([x0, y + T - .16, z0], [1, 0, 0], [0, 0, 1], [0, -1, 0]); W, H = x1 - x0, z1 - z0; tahtalar(S, 'ahsap2', c, 0, W, 0, H, .02, .02, .18, .002, dik=not dogu_, yog=.6)
        n = int((W if dogu_ else H) / .62); X = (np.arange(n) + .5) * (W if dogu_ else H) / n
        kutular(S, 'ahsap', c, [[x - .07, 0, .02] for x in X] if dogu_ else [[0, x - .07, .02] for x in X], [[x + .07, H, .20] for x in X] if dogu_ else [[W, x + .07, .20] for x in X], .01, ('arka',), don=dogu_ is False, ton=np.clip(.5 + S.r.normal(0, .12, n), .1, .9))
    A = Duvar(S, (XA, ZA), (X1, ZA), y, y + T, 'sivatas', kal=.3); B = Duvar(S, (XA, Z1), (XA, ZA), y, y + T, 'sivatas', kal=.3)
    for i in range(5): kapi(A, (ax[i] + ax[i + 1]) / 2 - XA, 1.05, 1.75, t=.24, der=.24, basamak=False); kapi(B, Z1 - (az[i] + az[i + 1]) / 2, 1.05, 1.75, t=.24, der=.24, basamak=False)
    A.bitir(); B.bitir(); doseme(S, XA, X0 - .02, ZA, Z1, y, (.6, .95), .45, 'mermer', yon='z'); doseme(S, X0 - .02, X1, ZA, Z0 - .02, y, (.6, .95), .45, 'mermer')
    c = Cerceve([0, 0, 0], [1, 0, 0])
    for a, b in (((XA, y - .25, ZA - .3), (X1, y, Z0)), ((XA - .3, y - .25, Z0), (X0, y, Z1)), ((XA, y, Z0 - .5), (X1, y + 4.5, Z0)), ((X0 - .5, y, Z0 - .5), (X0, y + 4.5, Z1))): S.engel(c, a, b)
    yt = y + T
    for a, b in (((X0, Z1), (X0, Z0)), ((X0, Z0), (X1, Z0))): c_, L_ = cephe(a, b, yt); duzlem(S, 'harc', c_, box(-.03, -.12, L_ + .03, .5), -.02, 2.5, yog=.12) # silme altından ışık sızmasın
    silme(S, [(X0, Z1), (X0, Z0), (X1, Z0)], yt, 'sacak'); parapet(S, [(X0 + .12, Z1), (X0 + .12, Z0 + .12), (X1, Z0 + .12)], yt + .43, .34)
    for a, b in (((X1, ZA - .3), (X1, Z0)), ((X0, Z1), (XA - .3, Z1))): D = Duvar(S, a, b, y - .3, yt + .4, 'kesme', kal=.4, arka=True, tas=TAS); D.bitir() # iki uçtaki kapatma duvarı
    for a, b in (((X1, Z0), (X1 + .4, Z0)), ((X0, Z1 + .4), (X0, Z1))): D = Duvar(S, a, b, y - .3, yt + .4, 'kesme', kal=.1, engel=False, tas=dict(yuk=.33, boy=(.4, .4))); D.bitir() # duvar başları
    # düz dam: içeriden ışık sızmasın
    for q in ((XA - .4, X1, ZA - .4, Z0 + .12), (XA - .4, X0 + .12, Z0 + .12, Z1)): duzlem(S, 'cati', yatay([0, yt + .40, 0]), box(q[0], -q[3], q[1], -q[2]), 0, 1.5, yog=.4)
def parapet(S, noktalar, y, h=.4, kal=.32, mal='kesme'):
    for a, b in zip(noktalar[:-1], noktalar[1:]): D = Duvar(S, a, b, y, y + h, mal, kal, engel=False); D.bitir(); harpusta(S, a, b, y + h, kal + .04)
def dogu(S):
    """doğu yüzü: arkada savunma geçidi, taç kapının avlu kemeri, dükkan penceresi"""
    H = 5.55; D = Duvar(S, (X1, ZB), (X1, Z1), Y1, Y1 + H, kal=.7, tas=TAS); k = Kemer(2.4, 1.15); s = 6.4 - ZB; D.ac(k.aciklik(s, 0, 2.05), .7, 'tas'); kemerTasi(S, D.c, k, s, 2.05, .32, .03, -.05, iki='bazalt'); sove(S, D.c, s, 2.4, 0, 2.05, .34, D=D); D.ort(k.dilim(s, 2.05, 6, .30))
    k = Kemer(2.9, 1.65); s = 19.2 - ZB; D.ac(k.aciklik(s, 0, 2.45), .7, 'tas'); kemerTasi(S, D.c, k, s, 2.45, .40, .05, -.05, iki='bazalt'); sove(S, D.c, s, 2.9, 0, 2.45, .42, .05, D=D); D.ort(k.dilim(s, 2.45, 6, .38)); rozet(S, D.c, s - 1.95, 4.1, .26); rozet(S, D.c, s + 1.95, 4.1, .26)
    s = 24.2 - ZB; D.ac(box(s - 1, 1.05, s + 1, 2.6), .7, 'tas'); supur(S, 'tas', SOVE, D.c.nok([(s - 1, 1.05, 0), (s - 1, 2.6, 0), (s + 1, 2.6, 0), (s + 1, 1.05, 0)]), [-D.c.a, D.c.b, D.c.a], D.c.n); kutu(S, 'tas', D.c, s - 1.25, s + 1.25, .93, 1.05, -.1, .14, .014, ('arka',))
    for z in (10.6, 13.0, 15.4): korKemer(D, z - ZB, 1.7, .5, 2.4, 1.0)
    D.bitir(); duzlem(S, 'harc', D.c, box(-.03, H - .12, D.L + .03, H + .5), -.02, 2.5, yog=.12); silme(S, [(X1, Z0), (X1, Z1)], Y1 + H, 'sacak'); parapet(S, [(X1 - .12, Z0), (X1 - .12, Z1)], Y1 + H + .43, .4)
def sove(S, c, s, w, h0, h1, t=.34, d=.03, der=0., D=None):
    n = max(3, int(round((h1 - h0) / .34))); H = np.linspace(h0, h1, n + 1); lo, hi = [], []
    for i in range(n): u = t if i % 2 else t * 1.4; j = S.r.uniform(-.004, .004); D and D.ort(box(s - w / 2 - u + .02, H[i] - .001, s + w / 2 + u - .02, H[i + 1] + .001)); lo += [[s - w / 2 - u, H[i], der], [s + w / 2, H[i], der]]; hi += [[s - w / 2, H[i + 1], d + j], [s + w / 2 + u, H[i + 1], d - j]]
    kutular(S, 'tas', c, lo, hi, .009, ('arka',), ton=np.clip(.5 + S.r.normal(0, .1, len(lo)), .1, .9))
def korKemer(D, s, w, h0, hs, r, der=.16, mal='tas'):
    """kör (sağır) kemer: sığ niş"""
    S, c = D.S, D.c; k = Kemer(w, r); D.ac(k.aciklik(s, h0, hs), der, 'tas', 'kesme'); kemerTasi(S, c, k, s, hs, .24, .025, -.02, gen=.25); sove(S, c, s, w, h0, hs, .22, .022, D=D); D.ort(k.dilim(s, hs, 6, .22)); kutu(S, 'tas', c, s - w / 2 - .2, s + w / 2 + .2, h0 - .12, h0, -der, .06, .012, ('arka',))
def guney(S):
    """güney yüzü: B merdiveninin kapısı, sağır kemerler"""
    H = 5.0; D = Duvar(S, (X1, Z1), (XB, Z1), Y1, Y1 + H, kal=.7, tas=TAS); k = Kemer(3.4, 1.75); s = X1 - 16.2; D.ac(k.aciklik(s, 0, 2.3), .7, 'tas'); kemerTasi(S, D.c, k, s, 2.3, .40, .05, -.05, iki='bazalt'); sove(S, D.c, s, 3.4, 0, 2.3, .42, .05, D=D); D.ort(k.dilim(s, 2.3, 6, .38))
    for x in (24.6, 21.6, 11.0): korKemer(D, X1 - x, 1.7, .5, 2.3, 1.0)
    D.bitir(); duzlem(S, 'harc', D.c, box(-.03, H - .12, D.L + .03, H + .5), -.02, 2.5, yog=.12); silme(S, [(X1, Z1), (X0, Z1)], Y1 + H, 'sacak'); parapet(S, [(X1, Z1 - .12), (X0, Z1 - .12)], Y1 + H + .43, .4)
if __name__ == '__main__':
    import time; from aktar import *; t = time.time(); S = Sahne(7); han(S); D = birles(S); print('kuruldu %.1f' % (time.time() - t)); boya(D); print('boya %.1f' % (time.time() - t)); print(yerlestir(D)); kutula(S, D, 'han'); print('bitti %.1f' % (time.time() - t))
