# TAŞHAN: bütün harita. Eksen: x doğu, z güney, y yukarı (m). Alt kot 0, üst kot 1.8, balkon 3.6
import sys, time, os, pickle
from sokak import *
from han import han, hanEk, korKemer, sove
Y1, Y2 = 1.8, 3.6
def savunma(S):
    """savunmanın doğduğu konak avlusu"""
    S.bolge = 'savunma'; y = Y1; o = dict(m=1)
    dizi(S, (28.8, 2.4), (45.6, 2.4), y, [9.2, 7.6], [dict(tip='kesme', alt='ikidukkan', ust='pencere', H=8.3, tab=7), dict(tip='sivapembe', alt='kapi', ust='cumba', H=7.1, renk='mavi')])
    ev(S, (28.8, 10.95), (28.8, 2.25), y, 6.4, 'kesme', [('gecit', 4.55, dict(w=2.4, hs=2.05, K=1.15, t=.34, der=.6)), ('sade', 1.5, dict(h=3.9, w=.9, hh=1.2, kepenk='mavi', **o)), ('kucuk', 7.4, dict(h=1.6, **o)), ('sade', 7.2, dict(h=3.9, w=.9, hh=1.2, kepenk='mavi', **o))], bant=(3.6,))
    ev(S, (45.6, 2.25), (45.6, 10.95), y, 7.4, 'kesme', [('gecit', 4.35, dict(w=3.6, hs=2.4, K=1.9, der=.6)), ('pencere', 4.35, dict(h=5.05, w=.9, hh=1.1, alin=False, friz=False, kepenk='mavi', **o)), ('kucuk', 1.3, dict(h=1.6, **o))], bant=(4.6,))
    ev(S, (45.75, 10.8), (28.65, 10.8), y, 7.8, 'kesme', [('gecit', 7.95, dict(w=4.6, hs=2.6, K=2.2, der=.6, t=.46)), ('kapi', 3.0, dict(w=1.2, hs=2.0, t=.3, h0=.02, **o)), ('dukkan', 13.6, dict(w=2.6, tip='ahsap', renk='mavi', tab=14, **o))] + [('pencere', s, dict(h=5.2, w=.92, hh=1.35, kepenk='mavi', friz=False, alin=False, **o)) for s in (2.0, 4.6, 7.95, 11.4, 14.2)], bant=(4.95,))
    doseme(S, 28.2, 46.2, 2.2, 11.4, y, (.55, 1.0), .46, 'tas', ton=.13); S.govde(box(28.2, 2.2, 46.2, 11.4), y - .5, y)
def gecitler(S):
    """üst kottaki kısa tonozlu geçitler: B geçit, taç kapı içi, Kemer, A geçit; dükkan odası"""
    y = Y1; S.bolge = 'savunma'; gecit(S, (28.2, 6.4), (27.1, 6.4), 2.4, y, 2.05, 1.15, zem='parke'); gecit(S, (37.8, 13.8), (37.8, 11.4), 4.6, y, 2.6, 2.2, zem='parke', takviye=(1.2,), fenerler=(1.9,)); gecit(S, (46.2, 6.6), (49.8, 6.6), 3.6, y, 2.4, 1.9, zem='parke', takviye=(1.8,), fenerler=(2.7,))
    S.bolge = 'carsi'; DD = gecit(S, (27.1, 19.2), (30.58, 19.2), 2.9, y, 2.45, 1.65, zem='parke', fenerler=(1.7,), bitir=False); G = DD[1]; k = Kemer(1.25, .45); s = 30.58 - 28.85; G.ac(k.aciklik(s, 0, 1.85), .6, 'tas', gecit=True); kemerTasi(S, G.c, k, s, 1.85, .26, .025, -.02, gen=.24); sove(S, G.c, s, 1.25, 0, 1.85, .24, .025, D=G); G.ort(k.dilim(s, 1.85, 6, .24)); bitirHep(DD)
    # dükkan odası
    x0, x1, z0, z1 = 27.1, 30.6, 21.25, 29.3; H = 3.35; K_ = Duvar(S, (x0, z0), (x1, z0), y, y + H, 'sivaduz', .3); K_.ac(k.aciklik(28.85 - x0, 0, 1.85), .3, 'tas', perv=False, gecit=True); B_ = Duvar(S, (x0, z1), (x0, z0), y, y + H, 'sivaduz', .3); B_.ac(box(z1 - 25.2, 1.05, z1 - 23.2, 2.6), .3, perv=False); D_ = Duvar(S, (x1, z0), (x1, z1), y, y + H, 'sivaduz', .3); D_.ac(box(23.2 - z0, 1.05, 25.2 - z0, 2.6), .3, perv=False); G_ = Duvar(S, (x1, z1), (x0, z1), y, y + H, 'sivaduz', .4); bitirHep([K_, B_, D_, G_])
    for x in np.arange(z0 + .5, z1, .72): kutu(S, 'ahsap', Cerceve([x0, y + H - .17, x], [1, 0, 0]), 0, x1 - x0, -.09, .09, -.07, .07, .01, ('sag', 'sol'), don=True)
    c = Cerceve([x0, y + H, z0], [1, 0, 0], [0, 0, 1], [0, -1, 0]); tahtalar(S, 'ahsap2', c, 0, x1 - x0, 0, z1 - z0, .02, .02, .19, .002, dik=False, yog=.6); doseme(S, x0 - .02, x1 + .02, z0 - .65, z1, y, (.5, .8), .40, 'parke', yon='z'); S.govde(box(x0 - .4, z0 - .65, x1 + .4, z1 + .3), y - .5, y); S.engel(Cerceve([0, 0, 0], [1, 0, 0]), (x0 - .3, y + H, z0 - .3), (x1 + .3, y + H + .3, z1 + .3))
    for z, s in ((z1 - .02, -1),):
        c, L = cephe((x1 - .05, z1), (x0 + .05, z1), y)
        for h in (.42, .95, 1.48, 2.0): kutu(S, 'ahsap', c, 0, L, h - .035, h, 0, .36, .005, ('arka',), don=True)
        for x in np.linspace(.02, L - .02, 5): kutu(S, 'ahsap', c, x - .02, x + .02, 0, 2.15, 0, .34, .004, ('arka',))
        S.raf.append((c, 0, L, 0, 0)); S.engel(c, (0, 0, 0), (L, 2.1, .36), 'ahsap')
    fener(S, 28.85, y + 2.2, 25.2, ask=.75)
def tacKapi(S, p0, p1, y):
    """hanın çarşıya bakan anıtsal kapısı"""
    H = 8.8; D = Duvar(S, p0, p1, y, y + H, 'kesme', .8, tas=IRI); c = D.c; s = D.L / 2; k = Kemer(2.9, 1.65); D.ac(k.aciklik(s, 0, 2.45), .8, 'tas', gecit=True); kemerTasi(S, c, k, s, 2.45, .42, .06, -.05, iki='bazalt', gen=.28); sove(S, c, s, 2.9, 0, 2.45, .36, .06, D=D); D.ort(k.dilim(s, 2.45, 6, .40)); k2 = Kemer(4.0, 2.55); e = k2.egri(12); yy = np.r_[[[-2.0, -2.15]], e, [[2.0, -2.15]]] + [s, 2.45]; dd = np.diff(yy, axis=0); supur(S, 'tas', [(0, 0), (0, .10), (.05, .13), (.09, .09), (.15, .09), (.18, .04), (.18, 0)][::-1], c.nok(np.c_[yy, np.zeros(len(yy))]), c.yon(np.c_[birim(np.c_[-dd[:, 1], dd[:, 0]]), np.zeros(len(dd))]), c.n, ara=.5) # dış silme
    for x in (s - 1.62, s + 1.62): rozet(S, c, x, 4.62, .24); D.ort(shapely.Point(x, 4.62).buffer(.2))
    tabela(S, c, s, 5.35, 2.5, .62, 4, d=.09, kal=.08, cerceve='tas'); D.ort(box(s - 1.2, 5.4, s + 1.2, 5.9))
    for x in np.linspace(s - 1.9, s + 1.9, 9): korNis(D, x, 6.35, .30, .62)
    for x in (.22, D.L - .22): kutu(S, 'tas', c, x - .16, x + .16, .5, 6.1, -.02, .09, .012, ('arka',)); torna(S, 'tas', [(.13, 6.1), (.15, 6.16), (.10, 6.25), (0, 6.3)], c.nok([x, 0, .02]), 14)
    D.bitir(); silme(S, [p0, p1], y + 6.1, 'kat'); silme(S, [p0, p1], y + 7.15, 'ince'); silme(S, [p0, p1], y + H - .43, 'sacak'); P = Duvar(S, p0, p1, y + H, y + H + .35, 'kesme', .4, engel=False, tas=TAS); P.bitir(); L = D.L; n = 7
    for i in range(n): x = L * (i + .5) / n; prizma(S, 'tas', c.kay(0, H + .35, 0), [(x - .24, 0), (x + .24, 0), (x + .24, .24), (x + .10, .50), (x, .62), (x - .10, .50), (x - .24, .24)], .02, -.30, .02, arka=True) # dendan
    for e in (0, 1): yanDuvar(S, D, e, y + 4., y + H + .35, 3.)
    duzlem(S, 'kesme', c.ters(D.L, -.36), box(0, H - 3.4, D.L, H + .36), 0, 1.6, yog=.3) # avludan görünen arka yüz
    for e in (-1, 1): duvarFeneri(S, c, s + e * 2.12, 2.95)
def korNis(D, s, h, w, hh):
    S, c = D.S, D.c; k = Kemer(w, w * .62); D.ac(k.aciklik(s, h, h + hh - w * .62, 5), .10, 'tas', 'tas')
def duvarFeneri(S, c, s, h, isik=True):
    """duvara kollu demir fener"""
    o = c.nok([s, h, 0]); torna(S, 'demir', [(.055, 0), (.05, .012), (.02, .02), (0, .022)], o, 12, eksen=c.n, yog=.3); f = np.linspace(0, np.pi, 9); boru(S, 'demir', c.nok(np.c_[np.full(9, s), h + .02 + .16 * np.sin(f) * .9, .02 + (1 - np.cos(f)) * .16]), .010, 6, yog=.3); q = c.nok([s, h, .34]); fener(S, q[0], q[1] - .47, q[2], ask=.05, isik=isik)
def carsi(S):
    S.bolge = 'carsi'; y = Y1; o = dict(m=1); T = 8.
    dizi(S, (31.2, 14.4), (34.4, 14.4), y, [1], [dict(tip='sivatas', alt='dukkan', ust='pencere', H=6.6, sacak='sacak', tab=12)], tepe=(None, y + 8.1), uza=(.15, 0))
    ev(S, (34.4, 14.4), (41.2, 14.4), y, 8.1, 'iri', [('gecit', 3.4, dict(w=4.6, hs=2.6, K=2.2, der=.6, t=.46)), ('pencere', 1.35, dict(h=5.45, w=.85, hh=1.25, friz=False, alin=False, kepenk='mavi', **o)), ('pencere', 5.45, dict(h=5.45, w=.85, hh=1.25, friz=False, alin=False, kepenk='mavi', **o)), ('rozet', 3.4, dict(h=5.9, r=.34))], bant=(5.05,), yan=(y + 6.6, y + 7.0))
    dizi(S, (41.2, 14.4), (46.7, 14.6), y, [1], [dict(tip='moloz', alt='dukkan', ust='cumba', H=7.4, renk='ahsap2', tab=0)], tepe=(y + 8.1, None), uza=(0, .05))
    cesme(S, (46.7, 14.6), (48.1, 16.5), y)
    dizi(S, (48.1, 16.5), (48.0, 21.6), y, [1], [dict(tip='sivamavi', alt='dukkan', ust='pencere', H=7.2, renk='ahsap2', tab=2, sacak='sacak')], uza=(.05, 0))
    dizi(S, (48.0, 27.6), (48.0, 30.0), y, [1], [dict(tip='kesme', alt='duz', ust='pencere', H=7.8)], uza=(0, .15)); dizi(S, (48.0, 30.0), (42.0, 30.0), y, [1], [dict(tip='kesme', alt='ikidukkan', ust='pencere', H=7.8, tab=1, renk='mavi')], uza=(.15, 0))
    dizi(S, (34.9, 30.0), (31.2, 30.0), y, [1], [dict(tip='sivatas', alt='kapi', ust='pencere', H=7.0, renk='ahsap2')], uza=(0, .15))
    ev(S, (31.2, 30.15), (31.2, 21.6), y, 6.9, 'moloz', [('bosluk', 5.95, dict(w=2.0, h0=1.05, h1=2.6, der=.6)), ('kapi', 2.0, dict(w=1.1, hs=1.95, t=.28, h0=.02, **o)), ('sade', 1.9, dict(h=4.5, w=.95, hh=1.4, kepenk='mavi', **o)), ('sade', 4.4, dict(h=4.5, w=.95, hh=1.4, kepenk='mavi', **o)), ('sade', 6.9, dict(h=4.5, w=.95, hh=1.4, kepenk='mavi', **o)), ('tabela', 5.95, dict(h=3.45, w=2.3, hh=.55, no=10, d=.07, kal=.05)), ('ac', 5.95, dict(f=lambda D, s: tente(S, D.c, s, 3.3, 2.9, 1.2, .5, 'tente2')))], bant=(4.05,), yan=(None, y + 8.0))
    tacKapi(S, (31.35, 21.6), (31.35, 16.8), y); dizi(S, (31.2, 16.8), (31.2, 14.4), y, [1], [dict(tip='kesme', alt='duz', ust='pencere', H=6.6)], uza=(0, .15), tepe=(y + 8., None))
    doseme(S, 30.4, 48.6, 13.8, 21.6, y, (.50, .92), .42, 'tas', yon='z', ton=.14); doseme(S, 30.6, 52.3, 21.6, 30.4, y, (.50, .92), .42, 'tas', yon='z', ton=.14); S.govde(box(30.4, 13.8, 52.4, 30.4), y - .5, y)
    # gölgelikler ve ışık ipleri
    golgelik(S, [(33.0, y + 5.5, 14.7), (38.8, y + 5.9, 14.7), (38.4, y + 5.0, 20.6), (32.0, y + 5.2, 20.9)], 'bez1', .7); golgelik(S, [(39.6, y + 5.0, 16.0), (45.8, y + 5.6, 15.2), (47.6, y + 5.2, 21.0), (40.6, y + 5.7, 22.0)], 'bez2', .7); golgelik(S, [(31.6, y + 5.4, 22.6), (37.6, y + 4.9, 22.3), (38.4, y + 5.5, 28.6), (32.2, y + 5.1, 29.2)], 'bez4', .7)
    for a, b in (((31.3, y + 4.6, 22.5), (47.8, y + 4.9, 20.0)), ((41.5, y + 4.7, 14.6), (43.0, y + 4.8, 29.8)), ((31.4, y + 4.5, 16.0), (42.0, y + 4.7, 29.8))): p = kablo(S, a, b, .55, n=16); [ampul(S, q) for q in p[1:-1:2]]
def cesme(S, p0, p1, y, H=6.4):
    """köşe çeşmesi: niş, yalak, kitabe"""
    D = Duvar(S, p0, p1, y, y + H, 'kesme', .5, tas=TAS); c = D.c; s = D.L / 2; k = Kemer(1.35, .95); D.ac(k.aciklik(s, .0, 1.75), .28, 'tas', 'tas2', gecit=False); kemerTasi(S, c, k, s, 1.75, .28, .05, -.02, iki='bazalt', gen=.22); sove(S, c, s, 1.35, 0, 1.75, .24, .05, D=D); D.ort(k.dilim(s, 1.75, 6, .26)); D.bitir(); silme(S, [p0, p1], y + 3.3, 'kat'); silme(S, [p0, p1], y + H - .43, 'sacak'); P = Duvar(S, p0, p1, y + H, y + H + .5, 'kesme', .3, engel=False, tas=TAS); P.bitir(); harpusta(S, p0, p1, y + H + .5, .36); yalak(S, c, s, 1.3, .62); torna(S, 'pas', [(.012, 0), (.012, .10), (.020, .12), (.020, .15), (0, .16)], c.nok([s, 1.18, -.26]), 8, eksen=c.n); rozet(S, c, s, 1.62, .17, -.28)
def yalak(S, c, s, w, d, h=.52, k=.11):
    """taş yalak: içi su dolu"""
    a, b = s - w / 2, s + w / 2; kutular(S, 'tas', c, [[a, 0, d - .28 - k], [a, 0, -.28], [b - k, 0, -.28]], [[b, h, d - .28], [a + k, h, d - .28 - k], [b, h, d - .28 - k]], .016, ('alt',)); duzlem(S, 'su', Cerceve(c.nok([a + k, h - .10, d - .28 - k]), c.a, -c.n, c.b), box(0, 0, w - 2 * k, d - k), 0, 0); S.engel(c, (a, 0, -.28), (b, h, d - .28))
def kisa(S):
    """A kısa: çarşıdan balkona çıkan merdivenli sokak"""
    S.bolge = 'kisa'; o = dict(m=1); dizi(S, (48.0, 21.6), (54.0, 21.6), Y1, [1], [dict(tip='kesme', H=8.2, alt='duz', ust='pencere', renk='mavi')], uza=(0, .1), tepe=(None, None)); sokakKapisi(S, (54, 21.6), (60.15, 21.6), Y2, 5.4, 3.3, 2.05, 1.75, .8, roz=False, s=4.05); q_ = Duvar(S, (53.9, 21.6), (56.0, 21.6), Y1, Y2, 'kesme', .8, tas=TAS); q_.bitir(); ev(S, (54, 20.9), (54, 19.1), Y2, 7.0, 'kesme', (), taban=.3); ev(S, (60, 19.1), (60, 20.9), Y2, 6.6, 'kesme', (), taban=.3)
    dizi(S, (60, 21.6), (60, 27.6), Y2, [1], [dict(tip='sivatas', alt='kapi', ust='pencere', H=6.2, sacak='ahsap', renk='mavi')]); dizi(S, (60, 27.6), (54.6, 27.6), Y2, [1], [dict(tip='moloz', alt='duz', ust='balkon', H=6.6)], uza=(.15, 0), tepe=(None, Y1 + 7.8)); ev(S, (54.6, 27.6), (48.0, 27.6), Y1, 7.8, 'kesme', [('dukkan', 5.0, dict(w=2.4, tip='ahsap', renk='mavi', tab=9, **o)), ('kucuk', 1.2, dict(h=2.75, **o)), ('pencere', 1.4, dict(h=4.6, w=.92, hh=1.45, kepenk='mavi', friz=False, **o)), ('pencere', 4.6, dict(h=4.6, w=.92, hh=1.45, kepenk='mavi', friz=False, **o))], bant=(3.4,), yan=(Y2 + 6.6, None))
    merdiven(S, (52.3, 21.4), (52.3, 27.8), Y1, 10, .18, .36); doseme(S, 55.86, 60.2, 21.6, 27.8, Y2, (.5, .9), .42, 'tas'); doseme(S, 53.9, 60.1, 19.2, 21.52, Y2, (.5, .9), .42, 'tas'); S.govde(box(55.9, 19.2, 60.4, 27.9), Y1 - .5, Y2); S.govde(box(53.9, 19.2, 55.9, 21.4), Y1 - .5, Y2)
def meydan(S):
    """A alanı: Çınar Meydanı ve balkon"""
    S.bolge = 'meydan'; y = Y1; o = dict(m=1)
    dizi(S, (50.4, 3.6), (57.8, 3.5), y, [1], [dict(tip='kesme', alt='ikidukkan', ust='pencere', H=8.6, tab=10, renk='mavi')], uza=(.15, 0), tepe=(None, y + 7.6))
    # çeşmeli anıtsal cephe
    def an(D, s): k = Kemer(3.4, 2.2); D.ac(k.aciklik(s, 0, 2.2), .55, 'tas', 'tas2', gecit=False); kemerTasi(S, D.c, k, s, 2.2, .42, .06, -.02, iki='bazalt'); sove(S, D.c, s, 3.4, 0, 2.2, .38, .06, D=D); D.ort(k.dilim(s, 2.2, 6, .4)); [torna(S, 'pas', [(.014, 0), (.014, .12), (.024, .14), (.024, .18), (0, .19)], D.c.nok([s + e, 1.25, -.55]), 8, eksen=D.c.n) for e in (-.9, 0, .9)]; [rozet(S, D.c, s + e, 1.75, .22, -.55) for e in (-.9, 0, .9)]; rozet(S, D.c, s, 3.0, .42, -.55); yalak(S, D.c.kay(0, 0, -.27), s, 3.3, 1.25, .58, .14); [(kutu(S, 'tas', D.c, s + e * 2.45 - .22, s + e * 2.45 + .22, 0, .46, 0, .55, .02, ('arka',)), S.engel(D.c, (s + e * 2.45 - .22, 0, 0), (s + e * 2.45 + .22, .46, .55))) for e in (-1, 1)]
    ev(S, (57.8, 3.5), (68.0, 3.35), y, 7.6, 'iri', [('ac', 6.8, dict(f=an)), ('kapi', 2.0, dict(w=1.3, hs=2.1, t=.32, h0=.02, **o)), ('kor', 2.0, dict(w=1.0, h0=4.9, hs=5.6, r=.6, der=.12, **o)), ('kor', 6.8, dict(w=1.0, h0=5.2, hs=5.8, r=.6, der=.12, **o)), ('kor', 9.4, dict(w=1.0, h0=4.9, hs=5.6, r=.6, der=.12, **o)), ('kor', 4.3, dict(w=1.0, h0=4.9, hs=5.6, r=.6, der=.12, **o))], bant=(4.75,), yan=(None, None), taban=.5)
    dizi(S, (68.0, 3.35), (72.0, 3.2), y, [1], [dict(tip='sivatas', alt='kapi', ust='balkon', H=8.8, sacak='ahsap', renk='mavi')], uza=(0, .15), tepe=(y + 7.6, None))
    dizi(S, (72.0, 3.2), (72.0, 19.2), y, [7.6, 8.4], [dict(tip='moloz', alt='ikidukkan', ust='pencere', H=7.7, tab=13, renk='yesil'), dict(tip='sivasari', alt='kapi', ust='cumba', H=7.0, sacak='ahsap', renk='mavi')], uza=(.15, 0), tepe=(None, y + 8.2))
    ev(S, (50.4, 19.35), (50.4, 3.45), y, 8.3, 'kesme', [('gecit', 12.75, dict(w=3.6, hs=2.4, K=1.9, der=.6)), ('kapi', 8.3, dict(w=1.2, hs=2.0, t=.3, h0=.02, **o)), ('cumba', 8.3, dict(h=3.6, w=2.9, hh=2.35, renk='mavi', **o)), ('pencere', 12.75, dict(h=5.2, w=.92, hh=1.45, kepenk='mavi', friz=False, **o)), ('pencere', 5.2, dict(h=4.7, w=.92, hh=1.5, kepenk='mavi', friz=False, **o)), ('sade', 5.9, dict(h=1.3, w=.8, hh=1.2, parmak=True, **o))], bant=(3.45,), taban=.42)
    # balkon
    D = Duvar(S, (63.6, 15.1), (53.9, 15.1), y, Y2, 'kesme', .5, tas=IRI); [korKemer(D, s, 1.5, .25, .85, .62, .16) for s in (1.6, 4.0, 6.4, 8.6)]; D.bitir(); E = Duvar(S, (63.6, 19.2), (63.6, 15.1), y, Y2, 'kesme', .5, tas=IRI); E.bitir(); silme(S, [(63.6, 19.2), (63.6, 15.1), (53.9, 15.1)], Y2 - .12, 'ince'); c, L = cephe((63.6, 15.1), (53.9, 15.1), Y2)
    korkulukTas(S, c, 0, 1.9, 0, .95, 0, .18); korkulukTas(S, c, 4.6, L, 0, .95, 0, .18); c2, L2 = cephe((63.6, 19.2), (63.6, 15.1), Y2); korkulukTas(S, c2, 0, L2 - .1, 0, .95, 0, .18)
    merdiven(S, (50.4, 15.5), (50.4, 19.3), y, 10, .18, .36); yn, _ = cephe((54.0, 15.52), (50.4, 15.52), y); p = unary_union([box(3.6 - (i + 1) * .36 - 1e-4, 0, 3.6 - i * .36, i * .18 - .03) for i in range(1, 10)]); tasOrgu(S, 'kesme', yn, p, **TAS); derz(S, yn, p); u = Duvar(S, (53.9, 15.1), (53.9, 15.56), y, Y2, 'kesme', .1, engel=False, tas=TAS); u.bitir() # merdivenin yan yüzü, duvarın başı
    doseme(S, 53.96, 63.62, 15.08, 19.25, Y2, (.5, .9), .42, 'tas'); S.govde(box(53.95, 15.55, 63.15, 19.5), y - .5, Y2)
    dizi(S, (63.6, 19.2), (60.0, 19.2), Y2, [1], [dict(tip='kesme', alt='kapi', ust='pencere', H=6.4, renk='mavi')], uza=(0, 0)); dizi(S, (54.0, 19.2), (50.4, 19.2), y, [1], [dict(tip='kesme', alt='duz', ust='pencere', H=8.2, renk='mavi')], uza=(0, .15))
    # zemin: çınar çevresinde halka, taş döşeme
    cx, cz = CINAR; d = Polygon(cember(8, 3.7 / np.cos(np.pi / 8), (cx, cz), np.pi / 8)); halkaDoseme(S, cx, cz, y, 2.05, 3.2); halkaDoseme(S, cx, cz, y, 3.2, 3.7, adet=4, mal=('bazalt',)); doseme(S, 49.8, 72.3, 3.0, 15.12, y, (.6, 1.05), .48, 'mermer', delik=d, ton=.14); doseme(S, 63.55, 72.3, 15.12, 19.2, y, (.6, 1.05), .48, 'mermer', ton=.14); S.govde(box(49.8, 3.0, 72.4, 19.5), y - .5, y); cinarYeri(S, cx, cz, y)
CINAR = (62.0, 9.0)
def cinarYeri(S, x, z, y):
    """ağacın çevresinde yuvarlak taş oturma yeri; içi toprak"""
    o = np.array([x, y, z]); torna(S, 'tas', [(1.98, -.05), (1.98, .10), (1.90, .12), (1.90, .40), (1.96, .43), (1.98, .46), (1.98, .53), (1.95, .56), (1.52, .56), (1.50, .54), (1.50, .30)], o, 40, sert=30); duzlem(S, 'toprak', yatay(o + [0, .40, 0]), Polygon(cember(32, 1.51)), 0, .5)
    for i in range(20): f = i * np.pi / 10; c = Cerceve(o + [np.cos(f) * 1.905, 0, np.sin(f) * 1.905], [-np.sin(f), 0, np.cos(f)]); kutu(S, 'harc', c, -.004, .004, .13, .40, -.02, .002, .001, ('arka',), yog=.2)
    for v in [cember(12, 1.95, (x, z))]: S.kati.append(('tas', np.concatenate([np.c_[v[:, 0], np.full(12, q), v[:, 1]] for q in (y, y + .55)])))
    v = cember(8, .46, (x, z)); S.kati.append(('ahsap', np.concatenate([np.c_[v[:, 0], np.full(8, q), v[:, 1]] for q in (y, y + 5)])))
def uzun(S):
    """A uzun ve doğu yolu"""
    S.bolge = 'uzun'; y = Y1; o = dict(m=1); pen = lambda s, h, **k: ('pencere', s, dict(dict(h=h, w=.92, hh=1.5, kepenk='mavi', friz=False, **o), **k))
    # batı yüzü (kuzeye doğru)
    dizi(S, (63.6, 57.6), (63.6, 54.2), 0, [1], [dict(tip='kesme', alt='duz', ust='pencere', H=8.4)], uza=(0, 0)); sokakKapisi(S, (63.5, 54.2), (72.1, 54.2), 0, 7.2, 4.6, 2.6, 2.2, 1.4)
    dizi(S, (63.6, 52.8), (63.6, 47.6), 0, [1], [dict(tip='sivatas', alt='kapi', ust='pencere', H=8.0, renk='mavi')], uza=(0, 0), tepe=(None, 9.6)); ev(S, (63.6, 47.6), (63.6, 40.4), 0, 9.6, 'moloz', [('kucuk', 2.0, dict(h=2.5, **o)), ('kucuk', 5.2, dict(h=3.1, **o)), ('balkon', 3.6, dict(h=5.4, w=2.4, renk='mavi', **o)), ('sade', 1.3, dict(h=6.2, w=.95, hh=1.4, kepenk='mavi', **o)), ('sade', 6.0, dict(h=6.2, w=.95, hh=1.4, kepenk='mavi', **o))], bant=(5.1,), taban=0, yan=(8.0, y + 7.2))
    dizi(S, (63.6, 40.4), (63.6, 19.2), y, [6.4, 7.4, 7.4], [dict(tip='kesme', alt='dukkan', ust='pencere', H=7.2, tab=5, renk='mavi'), dict(tip='sivapembe', alt='kapi', ust='cumba', H=7.4, sacak='ahsap', renk='ahsap2'), dict(tip='kesme', alt='kapi', ust='balkon', H=8.6, renk='mavi')], uza=(0, 0), tepe=(9.6, None))
    # doğu yüzü (güneye doğru)
    dizi(S, (72.0, 19.2), (72.0, 41.0), y, [7.0, 7.2, 7.6], [dict(tip='kesme', alt='kapi', ust='pencere', H=8.2, renk='mavi'), dict(tip='moloz', alt='ikidukkan', ust='pencere', H=7.2, tab=11, renk='yesil'), dict(tip='sivatas', alt='kapi', ust='cumba', H=7.6, renk='mavi')], uza=(0, 0), tepe=(y + 7.0, 9.0))
    ev(S, (72.0, 41.0), (72.0, 47.4), 0, 9.0, 'kesme', [('kucuk', 1.4, dict(h=3.3, **o)), ('kucuk', 4.4, dict(h=2.6, **o)), pen(1.5, 5.9), pen(4.6, 5.9)], bant=(5.0,), taban=0, yan=(y + 7.6, 7.6)); dizi(S, (72.0, 47.4), (72.0, 52.8), 0, [1], [dict(tip='kaba', alt='duz', ust='pencere', H=7.6)], uza=(0, 0), tepe=(9.0, None)); dizi(S, (72.0, 54.2), (72.0, 64.8), 0, [5.2, 5.4], [dict(tip='kesme', alt='dukkan', ust='pencere', H=8.0, tab=8), dict(tip='siva', alt='kapi', ust='cumba', H=7.0, renk='yesil')], uza=(0, .15))
    # doğu yolu
    dizi(S, (50.3, 57.5), (63.6, 57.6), 0, [6.8, 6.5], [dict(tip='moloz', alt='ikidukkan', ust='balkon', H=7.4, tab=15, renk='mavi'), dict(tip='kesme', alt='dukkan', ust='pencere', H=8.4, tab=6, renk='mavi')], uza=(0, 0)); dizi(S, (72.0, 64.8), (50.4, 65.0), 0, [7.2, 6.6, 7.8], [dict(tip='kaba', alt='kapi', ust='pencere', H=7.0), dict(tip='sivatas', alt='dukkan', ust='cumba', H=7.8, renk='mavi'), dict(tip='kesme', alt='kapi', ust='pencere', H=8.6, renk='mavi')], uza=(.15, 0))
    # zeminler
    W = (63.4, 72.2); sokakZemin(S, *W, 19.2, 41.0, y); rampa(S, *W, 49.2, 41.0, 0, y); sokakZemin(S, *W, 49.2, 57.6, 0); sokakZemin(S, 50.0, 72.2, 57.3, 65.2, 0, yon='x')
def sokakZemin(S, x0, x1, z0, z1, y, yon='z', oluk_=True, mal='arnavut'):
    """arnavut kaldırımı; ortada taş oluk sırası, kenarlarda düz taş"""
    en = .52; b = .55
    if yon == 'z':
        m = (x0 + x1) / 2; P = [(x0 + b, m - en / 2), (m + en / 2, x1 - b)] if oluk_ else [(x0 + b, x1 - b)]; [duzlem(S, mal, yatay([0, y, 0]), box(a, -z1, c, -z0), 0, .8, uv=S.r.random(2) * 5) for a, c in P]; oluk_ and doseme(S, m - en / 2, m + en / 2, z0, z1, y - .02, (.5, .9), .26, 'tas', yon='z', ton=.13); [doseme(S, a, a + b, z0, z1, y, (.55, 1.0), .55, 'tas', yon='z', ton=.13) for a in (x0, x1 - b)]
    else:
        m = (z0 + z1) / 2; P = [(z0 + b, m - en / 2), (m + en / 2, z1 - b)] if oluk_ else [(z0 + b, z1 - b)]; [duzlem(S, mal, yatay([0, y, 0]), box(x0, -c, x1, -a), 0, .8, uv=S.r.random(2) * 5) for a, c in P]; oluk_ and doseme(S, x0, x1, m - en / 2, m + en / 2, y - .02, (.5, .9), .26, 'tas', ton=.13); [doseme(S, x0, x1, a, a + b, y, (.55, 1.0), .55, 'tas', ton=.13) for a in (z0, z1 - b)]
    S.govde(box(x0, z0, x1, z1), y - .5, y)
def orta(S):
    """orta sokak"""
    S.bolge = 'orta'; y = Y1; o = dict(m=1); dizi(S, (34.8, 56.4), (34.65, 45.6), 0, [5.2, 5.6], [dict(tip='kesme', alt='dukkan', ust='pencere', H=8.2, renk='mavi'), dict(tip='sivatas', alt='kapi', ust='cumba', H=7.4, sacak='ahsap', renk='mavi')], uza=(0, 0)); sokakKapisi(S, (34.55, 45.6), (42.15, 45.6), 0, 7.6, 3.9, 2.6, 2.0, 1.8)
    ev(S, (34.7, 43.8), (34.75, 39.0), 0, 8.0, 'kesme', [('gecit', 1.8, dict(w=3.0, hs=2.0, K=1.35, der=.6, t=.34)), ('pencere', 1.6, dict(h=5.2, w=.9, hh=1.4, kepenk='mavi', friz=False, **o)), ('pencere', 3.7, dict(h=5.2, w=.9, hh=1.4, kepenk='mavi', friz=False, **o))], bant=(4.3,), yan=(None, 9.0))
    ev(S, (34.75, 39.0), (34.85, 33.6), 0, 9.0, 'moloz', [('kucuk', .95, dict(h=1.6, **o)), ('kucuk', 3.4, dict(h=3.3, **o)), ('balkon', 2.7, dict(h=5.2, w=2.3, renk='mavi', **o))], bant=(4.9,), taban=0, yan=(8.0, y + 7.0)); dizi(S, (34.85, 33.6), (34.9, 30.0), y, [1], [dict(tip='kesme', alt='kapi', ust='pencere', H=7.0, renk='ahsap2')], uza=(0, 0), tepe=(9.0, None))
    dizi(S, (42.0, 30.0), (42.1, 33.8), y, [1], [dict(tip='kesme', alt='dukkan', ust='pencere', H=7.8, tab=3)], uza=(0, 0), tepe=(None, 8.6)); ev(S, (42.1, 33.8), (42.1, 43.8), 0, 8.6, 'kesme', [('kucuk', 1.4, dict(h=3.4, **o)), ('kapi', 5.4, dict(w=1.2, hs=2.0, t=.3, h0=.02, **o)), ('dukkan', 8.2, dict(w=2.3, tip='kepenk', tente_='tente3', **o)), ('cumba', 5.6, dict(h=3.75, w=3.0, renk='mavi', hh=2.35, **o)), ('pencere', 1.9, dict(h=5.0, w=.92, hh=1.5, kepenk='mavi', friz=False, **o)), ('pencere', 8.6, dict(h=5.0, w=.92, hh=1.5, kepenk='mavi', friz=False, **o))], bant=(3.6,), taban=0)
    dizi(S, (42.05, 45.6), (42.2, 56.4), 0, [5.6, 5.2], [dict(tip='sivasari', alt='kapi', ust='balkon', H=7.4, renk='mavi'), dict(tip='kesme', alt='dukkan', ust='pencere', H=8.0, renk='mavi')], uza=(0, 0))
    sokakZemin(S, 34.4, 42.4, 37.2, 56.8, 0); merdiven(S, (34.4, 37.2), (42.5, 37.2), 0, 10, .18, .32); doseme(S, 34.4, 42.5, 29.9, 34.05, y, (.5, .92), .42, 'tas', ton=.14); S.govde(box(34.4, 29.9, 42.5, 34.05), y - .5, y)
    for z, h in ((41.2, 5.6), (48.6, 5.4), (52.6, 5.8)): p = kablo(S, (34.8, h, z), (42.1, h + .2, z + .8), .4, n=8); [ampul(S, q) for q in p[2:-1:2]]
    camasir(S, (34.95, 6.7, 50.6), (42.0, 6.6, 50.2), 6); camasir(S, (34.95, 7.6, 32.0), (42.0, 7.4, 31.6), 5)
def asagi(S):
    """saldıranların meydanı ve batı yolu"""
    S.bolge = 'asagi'; o = dict(m=1); dizi(S, (26.4, 56.6), (34.8, 56.4), 0, [1], [dict(tip='kesme', alt='ikidukkan', ust='pencere', H=8.2, tab=11, renk='mavi')], uza=(.0, 0)); dizi(S, (42.2, 56.4), (50.3, 57.5), 0, [1], [dict(tip='kesme', alt='ikidukkan', ust='balkon', H=8.0, tab=10, renk='mavi')], uza=(0, 0))
    dizi(S, (50.4, 65.0), (50.4, 66.2), 0, [1], [dict(tip='kesme', alt='duz', ust='pencere', H=8.6)], uza=(0, .1)); dizi(S, (50.4, 66.2), (26.4, 66.0), 0, [8.4, 7.6, 8.0], [dict(tip='moloz', alt='ikidukkan', ust='pencere', H=7.6, renk='mavi', tab=4), dict(tip='kesme', alt='kapi', ust='cumba', H=8.8, renk='ahsap2'), dict(tip='sivatas', alt='dukkan', ust='pencere', H=7.0, sacak='ahsap', renk='mavi', tab=5)]); dizi(S, (26.4, 66.0), (26.4, 64.8), 0, [1], [dict(tip='siva', alt='duz', ust='pencere', H=7.2)], uza=(.1, 0))
    dizi(S, (12.0, 58.8), (26.4, 58.8), 0, [7.0, 7.4], [dict(tip='sivabeyaz', alt='kapi', ust='balkon', H=7.4, renk='mavi'), dict(tip='kesme', alt='dukkan', ust='pencere', H=8.4, tab=8, renk='mavi')], uza=(0, 0), tepe=(8.0, None)); dizi(S, (26.4, 58.8), (26.4, 56.6), 0, [1], [dict(tip='kesme', alt='duz', ust='pencere', H=8.4)], uza=(0, .0))
    dizi(S, (26.4, 64.8), (6.0, 64.6), 0, [7.0, 6.4, 7.0], [dict(tip='siva', alt='dukkan', ust='pencere', H=7.2, renk='yesil'), dict(tip='kesme', alt='kapi', ust='cumba', H=8.2, renk='mavi'), dict(tip='moloz', alt='kapi', ust='pencere', H=7.0, renk='mavi')], uza=(0, .15)); dizi(S, (6.0, 64.6), (6.0, 58.8), 0, [1], [dict(tip='kesme', alt='dukkan', ust='pencere', H=7.8, renk='mavi')])
    ev(S, (5.85, 58.8), (12.0, 58.8), 0, 8.0, 'kesme', [('gecit', 3.15, dict(w=4.4, hs=2.0, K=2.0, der=.6)), ('pencere', 1.7, dict(h=5.2, w=.92, hh=1.45, kepenk='mavi', friz=False, **o)), ('pencere', 4.6, dict(h=5.2, w=.92, hh=1.45, kepenk='mavi', friz=False, **o))], bant=(4.75,), yan=(None, 7.4))
    sokakZemin(S, 5.8, 26.4, 58.6, 65.0, 0, yon='x'); doseme(S, 26.4, 50.4, 56.2, 66.4, 0, (.55, 1.0), .48, 'tas', ton=.14); S.govde(box(26.4, 56.2, 50.4, 66.4), -.5, 0)
    for a, b in (((26.6, 5.6, 57.5), (42.2, 6.0, 65.8)), ((34.9, 5.8, 56.6), (49.8, 5.6, 65.8))): p = kablo(S, a, b, .8, n=16); [ampul(S, q) for q in p[1:-1:2]]
def abbara(S):
    """batı geçidi: tonozlu abbara, aydınlık, birleşme odası, alt geçit, B merdiveni"""
    S.bolge = 'abbara'; y = Y1; o = dict(m=1); g = dict(w=4.4, hs=2.0, K=2.0, der=.6); gecit(S, (9, 58.2), (9, 53.1), 4.4, 0, 2.0, 2.0, takviye=(2.5,), fenerler=(1.2, 3.9)); ev(S, (12.15, 52.5), (5.85, 52.5), 0, 7.6, 'moloz', [('gecit', 3.15, g), ('sade', 1.6, dict(h=5.1, w=.9, hh=1.3, kepenk='mavi', **o)), ('sade', 4.7, dict(h=5.1, w=.9, hh=1.3, kepenk='mavi', **o))], bant=(4.6,), taban=.4)
    dizi(S, (6, 52.5), (6, 47.2), 0, [1], [dict(tip='sivatas', alt='kapi', ust='balkon', H=7.8, renk='mavi')]); dizi(S, (12, 47.2), (12, 52.5), 0, [1], [dict(tip='kesme', alt='kapi', ust='pencere', H=7.4, renk='mavi')]); ev(S, (5.85, 47.2), (12.15, 47.2), 0, 7.6, 'kesme', [('gecit', 3.15, dict(g, der=1.04)), ('sade', 1.6, dict(h=5.1, w=.9, hh=1.3, kepenk='yesil', **o)), ('sade', 4.7, dict(h=5.1, w=.9, hh=1.3, kepenk='yesil', **o))], bant=(4.6,), taban=.4)
    sokakZemin(S, 5.9, 12.1, 47.2, 52.6, 0); zemin(S, box(6.4, 45.6, 11.6, 47.3), 0, 'arnavut'); zemin(S, box(6.4, 52.4, 11.6, 53.2), 0, 'arnavut'); zemin(S, box(6.4, 58.1, 11.6, 58.9), 0, 'arnavut')
    # birleşme odası: iki çapraz tonoz
    hs = 2.3; Kt = 2.0; H = hs + Kt + .3; kap = lambda D, s, w, h_, K_, t=.34: (lambda k: (D.ac(k.aciklik(s, 0, h_), .6, 'tas', gecit=True), kemerTasi(S, D.c, k, s, h_, t, .04, -.02), D.ort(k.dilim(s, h_, 6, t - .02)), sove(S, D.c, s, w, 0, h_, t * .9, .04, D=D)))(Kemer(w, K_))
    A = Duvar(S, (6, 45.6), (6, 39.6), 0, H, 'kesme', .5, tas=TAS); B = Duvar(S, (6, 39.6), (19.2, 39.6), 0, H, 'kesme', .6, tas=TAS); C = Duvar(S, (19.2, 39.6), (19.2, 45.6), 0, H, 'kesme', .6, tas=TAS); D = Duvar(S, (19.2, 45.6), (6, 45.6), 0, H, 'kesme', .5, tas=TAS); kap(B, 10.2, 4.2, 2.1, 1.9); kap(C, 2.4, 3.0, 2.0, 1.35); kap(D, 10.2, 4.4, 2.0, 2.0); kapi(A, 3.0, 1.2, 1.9, h0=.02, t=.3); kapi(D, 3.4, 1.3, 2.0, h0=.02, t=.3); pencereKucuk_(B, 3.4, 1.9); bitirHep([A, B, C, D])
    for x0, x1 in ((6, 12.6), (12.6, 19.2)): caprazTonoz(S, 'kesme', x0, x1, 39.6, 45.6, hs, Kt)
    c = Cerceve([12.6, hs, 45.38], [0, 0, -1]); kemerTasi(S, c, Kemer(6 - .44, Kt - .22), (6 - .44) / 2, 0, .5, .26, -.26, arka=-.26, gen=.3); [ayak(S, 12.6, z, .52, .30, 0, hs, taban=False) for z in (39.72, 45.48)]
    for x, z in ((6.1, 39.7), (6.1, 45.5), (19.1, 39.7), (19.1, 45.5)): ayak(S, x, z, .42, .42, 0, hs, taban=False)
    doseme(S, 5.95, 19.3, 39.0, 45.65, 0, (.5, .9), .42, 'parke', ton=.12); S.govde(box(5.9, 39.0, 19.8, 46.2), -.5, 0); S.engel(Cerceve([0, 0, 0], [1, 0, 0]), (5.6, H, 39.0), (19.6, H + .3, 46.)); fener(S, 9.3, 2.75, 42.6, ask=.9); fener(S, 15.9, 2.75, 42.6, ask=.9)
    gecit(S, (19.8, 42), (34.1, 42), 3.0, 0, 2.0, 1.35, zem='parke', takviye=(3.4, 7.1, 10.8), fenerler=(5.2, 9.0)); zemin(S, box(34.0, 40.4, 34.8, 43.6), 0, 'parke')
    # B merdiveni
    S.bolge = 'bmerdiven'; ev(S, (19.35, 39.0), (13.05, 39.0), 0, 7.2, 'kesme', [('gecit', 3.15, dict(w=4.2, hs=2.1, K=1.9, der=.02)), ('sade', 3.15, dict(h=5.0, w=.95, hh=1.3, kepenk='mavi', **o))], bant=(4.6,), engel=False)
    ev(S, (13.2, 39.15), (13.2, 27.0), 0, 8.4, 'moloz', [('kapi', 2.0, dict(w=1.15, hs=1.95, t=.28, h0=.02, **o)), ('kucuk', 6.0, dict(h=3.4, **o)), ('kapi', 10.4, dict(w=1.1, h0=Y1 + .02, hs=Y1 + 1.95, t=.28, **o))] + [('sade', s, dict(h=5.6, w=.95, hh=1.4, kepenk='mavi', **o)) for s in (2.0, 4.6, 8.2, 10.6)], bant=(4.9,), taban=0)
    ev(S, (19.2, 27.0), (19.2, 39.15), 0, 8.0, 'kesme', [('kucuk', 2.0, dict(h=3.4, **o)), ('kucuk', 6.4, dict(h=2.9, **o)), ('kapi', 10.2, dict(w=1.15, hs=1.95, t=.28, h0=.02, **o)), ('cumba', 6.2, dict(h=4.6, w=2.9, renk='mavi', hh=2.1, **o))] + [('pencere', s, dict(h=5.4, w=.92, hh=1.35, kepenk='mavi', friz=False, alin=False, **o)) for s in (2.0, 10.2)], bant=(4.45,), taban=0)
    ev(S, (13.05, 27.1), (19.35, 27.1), Y1, 5.0, 'kesme', [('gecit', 3.15, dict(w=3.4, hs=2.3, K=1.75, der=.02))], engel=False, bant=()); sokakZemin(S, 13.1, 19.3, 34.9, 39.1, 0); merdiven(S, (13.1, 34.9), (19.3, 34.9), 0, 10, .18, .36); doseme(S, 13.1, 19.3, 26.35, 31.35, Y1, (.5, .92), .42, 'tas', ton=.14); S.govde(box(13.1, 26.35, 19.3, 31.35), Y1 - .5, Y1)
    # pergola
    for z in np.arange(28.4, 31.2, .55): kutu(S, 'ahsap', Cerceve([13.2, Y1 + 3.25, z], [1, 0, 0]), 0, 6.0, -.06, .06, -.05, .05, .008, ('sag', 'sol'), don=True)
    for x in (14.6, 17.8): kutu(S, 'ahsap', Cerceve([x, Y1 + 3.13, 31.2], [0, 0, -1]), 0, 3.0, -.07, .07, -.06, .06, .008, (), don=True)
def pencereKucuk_(D, s, h): from han import pencereKucuk; pencereKucuk(D, s, h)
# ---- gövdeler: gölge kabukları ve damlar ----
ALT = {Y1: [box(3.6, 4.8, 28.9, 26.5), box(26.0, 17.6, 31.4, 29.4), box(28.0, 2.2, 46.3, 11.5), box(35.4, 10.8, 40.2, 14.6), box(30.4, 13.9, 48.8, 30.3), box(47.9, 21.3, 55.9, 27.8), box(45.5, 4.7, 50.6, 8.5), box(50.0, 2.9, 72.3, 19.4), box(63.3, 19.2, 72.3, 41.0), box(34.3, 29.8, 42.6, 34.2), box(13.0, 26.3, 19.4, 31.4)], 0.: [box(63.3, 49.2, 72.3, 57.7), box(49.9, 57.2, 72.4, 65.3), box(26.0, 56.0, 50.6, 66.5), box(5.6, 58.4, 26.5, 65.1), box(34.3, 37.1, 42.6, 56.8), box(5.6, 38.9, 19.9, 59), box(13.0, 34.8, 19.4, 39.2), box(19.0, 40.3, 35.0, 43.7)], Y2: [box(53.8, 15.0, 63.7, 21.7), box(55.8, 21.5, 60.3, 27.9)]}
def altlik(S):
    """taş aralarından boşluk görünmesin, kimse aradan düşmesin: her kotun altında harç yüzeyi ve engel"""
    S.bolge = 'altlik'
    for y, L in ALT.items():
        for q in parca(unary_union(L)): duzlem(S, 'harc', yatay([0, y - .045, 0]), affinity.scale(q, 1, -1, origin=(0, 0)), 0, 2.5, yog=.06); S.govde(q, y - .6, y - .02)
ACIK = [box(3.6, 4.8, 26.4, 26.4), box(28.8, 2.4, 45.6, 10.8), Polygon([(31.2, 14.4), (46.7, 14.5), (48.1, 16.5), (48, 30), (31.2, 30)]), box(48, 21.6, 60, 27.6), box(54, 19.2, 60, 21.6), box(50.4, 3.4, 72, 19.2), box(63.6, 19.2, 72, 64.9), box(50.2, 57.5, 72, 64.9), box(26.4, 56.5, 50.4, 66.1), box(6, 58.8, 26.5, 64.7), box(34.7, 29.9, 42.1, 56.6), box(6, 47.2, 12, 52.5), box(13.2, 27, 19.2, 39)]
ORTULU = [(box(26, 5.2, 29, 7.6), 5.5), (box(26, 17.7, 31.4, 20.7), 6.4), (box(27.1, 20.6, 31.4, 29.3), 5.3), (box(35.5, 10.6, 40.1, 14.6), 7.1), (box(45.4, 4.8, 50.6, 8.4), 6.6), (box(6.8, 52.3, 11.2, 59), 4.5), (box(6.8, 45, 11.2, 47.4), 4.5), (box(6, 39, 19.2, 45.6), 4.8), (box(19, 40.5, 35, 43.5), 3.8)]
KAT = [(-6, -6, 28.8, 4.8, 9.4), (28.8, -6, 45.6, 2.4, 9.2), (45.6, -6, 78, 3.4, 9.4), (-6, 4.8, 3.6, 27.1, 9.0), (26.4, 4.8, 28.8, 14.4, 7.6), (28.8, 10.8, 45.6, 14.4, 9.0), (45.6, 3.4, 50.4, 21.6, 9.2), (26.4, 14.4, 31.2, 30, 8.4), (50.4, 19.2, 54, 21.6, 9.6), (54, 19.2, 60, 21.6, 8.8), (60, 19.2, 63.6, 30, 9.8), (72, 3.4, 78, 72, 8.8), (48, 27.6, 60, 30, 9.4), (42, 30, 63.6, 44, 9.0), (42, 44, 63.6, 57.6, 7.8), (-6, 27.1, 13.2, 39.6, 8.2), (19.2, 26.4, 34.9, 39.6, 8.2), (31.2, 30, 34.9, 39.6, 8.4), (13.2, 39, 34.9, 45.6, 7.6), (-6, 39.6, 6, 72, 7.6), (6, 39.6, 13.2, 47.2, 7.4), (6, 52.5, 12, 58.8, 7.6), (12, 45.6, 34.9, 58.8, 7.6), (6, 64.7, 78, 72, 7.4)]
def govdeler(S):
    S.bolge = 'dam'; U = unary_union(ACIK); P = unary_union([p for p, _ in ORTULU]); dolu = Polygon()
    for x0, z0, x1, z1, h in KAT:
        q = box(x0, z0, x1, z1).difference(U).difference(dolu); dolu = dolu.union(q); w = [t for a, b, t in S.cepheler if q.buffer(.2).intersection(LineString([a, b])).length > .8]; h = min([h] + w)
        for a in parca(q.difference(P)): blok(S, a, h, ic=.0 if False else .42)
        for p, y in ORTULU:
            for a in parca(q.intersection(p.buffer(.45, join_style=2)).difference(U.buffer(.42, join_style=2))): golge(S, a, max(y, .5), h - .02, 0); duzlem(S, 'golge', Cerceve([0, y, 0], [1, 0, 0], [0, 0, 1], [0, -1, 0]), a, 0, 0, yog=.02)
def sokakEk(S):
    """sonradan görülen açıklıkları kapatan parçalar. Kendi rastgele dizisiyle en sonda kurulur: haritanın geri kalanı değişmez"""
    r = S.r; S.r = np.random.default_rng(43); S.bolge = 'carsi'; D = Duvar(S, (31.35, 21.6), (31.35, 16.8), Y1, Y1 + 8.8, 'kesme', .8, tas=IRI)
    for e in (0, 1): yanDuvar(S, D, e, Y1 - .02, Y1 + 4.02, .17) # taç kapının komşu duvarlardan 15 cm öne çıkan yanları
    S.r = r
PARCA = dict(han=[han, hanEk], sokak=[savunma, gecitler, carsi, kisa, meydan, uzun, orta, asagi, abbara, altlik, govdeler, sokakEk])
def ek(ad): """eşyaların köşe gölgesi için duvar ve zeminler"""; return [pickle.load(open(f'/tmp/D_{a}.pkl', 'rb')) for a in ('han', 'sokak')] if ad == 'esya' else []
if __name__ == '__main__':
    from aktar import *
    import mermikati
    import donati; PARCA['esya'] = donati.HEPSI
    for ad in sys.argv[1:] or PARCA:
        t = time.time(); S = Sahne(7 if ad == 'han' else 11)
        for f in PARCA[ad]: a = time.time(); f(S); print('  %s %.1f' % (f.__name__, time.time() - a))
        if ad == 'esya': mermikati.ekle(S, [pickle.load(open(f'/tmp/C_{a}.pkl', 'rb'))['kati'] for a in ('han', 'sokak')])
        D = birles(S); boya(D, ek=ek(ad)); D = bolumle(D); pickle.dump(D, open(f'/tmp/D_{ad}.pkl', 'wb')); pickle.dump(dict(delik=S.delik, cepheler=S.cepheler, isik=S.isik, nesne=S.nesne, kati=S.kati), open(f'/tmp/C_{ad}.pkl', 'wb')); print('%s %.1f sn' % (ad, time.time() - t))
