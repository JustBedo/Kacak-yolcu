# Haliç'in eşyaları: kırmızı tramvay, simitçi, kestaneci, çiçekçi, kayıklar, balıkçı sandıkları, tezgahlar, saksılar
from halic_carsi import *
from esya import *
from donati import sandiklar, fici, cz
from bitki import saksiBitki, cali
O0 = Cerceve([0, 0, 0], [1, 0, 0])
def kutuK(S, m, o, a, b, h0, h1, d0, d1, p=.012, yok=(), **q): kutu(S, m, o, a, b, h0, h1, d0, d1, p, yok, **q)
def tramvay(S, x, z, y, don=0.):
    """eski kırmızı tramvay: krem kuşak, kemerli pencereler, açık sahanlıklar, çatı feneri, tek far"""
    o = yer(x, y, z, don); L, W = 3.0, 1.08; T = 4.1; f0, f1 = .52, 2.62
    kutuK(S, 'korkuluk', o, -T + .2, T - .2, .34, .52, -W + .08, W - .08); kutuK(S, 'ahsap2', o, -T, T, .50, .56, -W, W); [kutuK(S, 'korkuluk', o, a, a + 1.5, .12, .36, d - .05, d + .05) for a in (-1.9, .4) for d in (-.75, .75)]
    for s in (-1.7, -.6, .6, 1.7):
        for d in (-.72, .72): torna(S, 'demir', [(0, -.05), (.33, -.05), (.33, .02), (.37, .025), (.37, .05), (0, .05)], o.nok([s, .37, d]), 24, eksen=o.n * np.sign(d), yog=.5)
    for e in (-1, 1): # yan yüzler
        k = Cerceve(o.nok([0, 0, e * W]), o.a * e, YUK); kutuK(S, 'tramkir', k, -L, L, .56, 1.42, -.06, 0, .012, ('arka',)); kutuK(S, 'tramkrem', k, -L, L, 1.42, 1.50, -.06, .015, .01, ('arka',)); kutuK(S, 'tramkir', k, -L, L, 2.36, f1, -.06, 0, .01, ('arka',)); kutuK(S, 'tramkrem', k, -L + .1, L - .1, .70, .73, -.01, .006, .002, ('arka',)); kutuK(S, 'tramkrem', k, -L + .1, L - .1, 1.28, 1.31, -.01, .006, .002, ('arka',)); n = 6; g = 2 * L / n
        for i in range(n):
            a = -L + i * g; p = Kemer(g - .16, .20).aciklik(a + g / 2, 1.50, 2.16); duzlem(S, 'tramkir', k, box(a, 1.50, a + g, 2.36).difference(p), -.004, 0); pervaz(S, 'ahsap', k, cevre_(p), -.004, -.05); duzlem(S, 'cam', k, p, -.045, 0, yog=.3); boru(S, 'altin', k.nok([(a + .1, 1.72, .012), (a + g - .1, 1.72, .012)]), .009, 5, yog=.2)
        for a in (-L, L): kutuK(S, 'tramkir', k, a - .05, a + .05, .56, f1, -.08, .006)
        kutuK(S, 'tramkrem', k, -.9, .9, .88, 1.12, -.01, .005, .004, ('arka',)); tabelaDuz(S, k, 0, 1.0, 1.7, .22, 27, .008)
    for e in (-1, 1): # uçlar
        k = Cerceve(o.nok([e * T, 0, 0]), -o.n * e, YUK); f = np.linspace(-1, 1, 11); q = lambda h, r=.0: np.c_[f * (W - .06), np.full(11, h), .30 * (1 - f ** 2) + r]; kafes(S, 'tramkir', k.nok(np.stack([q(.52), q(.95), q(1.42)]).reshape(-1, 3)).reshape(3, 11, 3)); kafes(S, 'tramkrem', k.nok(np.stack([q(1.42, .02), q(1.50, .02)]).reshape(-1, 3)).reshape(2, 11, 3)); boru(S, 'ahsap', k.nok(q(1.49)), .035, 7); kafes(S, 'ahsap2', k.nok(np.stack([q(1.42, -.05), q(.52, -.05)]).reshape(-1, 3)).reshape(2, 11, 3), cift=True, yog=.3)
        for i in (0, 3, 7, 10): boru(S, 'tramkir', k.nok([q(1.45)[i], q(f1)[i]]), .032, 6, yog=.4)
        for i, j in ((0, 3), (3, 7), (7, 10)): a, b = q(1.5)[i], q(1.5)[j]; c, d = q(2.36)[j], q(2.36)[i]; dortgen(S, 'cam', k.nok(np.array([a, b, c, d])), yog=.3); dortgen(S, 'cam', k.nok(np.array([b, a, d, c])), yog=.3)
        kafes(S, 'tramkir', k.nok(np.stack([q(2.36), q(f1)]).reshape(-1, 3)).reshape(2, 11, 3), cift=True); torna(S, 'altin', [(.14, 0), (.17, .04), (.17, .09), (.14, .10)], k.nok([0, .98, .29]), 18, eksen=k.n); torna(S, 'fenercam', [(.14, .085), (.08, .12), (0, .13)], k.nok([0, .98, .29]), 18, eksen=k.n, yog=.4); kutuK(S, 'korkuluk', k, -.75, .75, .30, .44, .1, .42, .03); tabelaDuz(S, k, 0, 2.49, 1.0, .20, 28, .315)
        for d in (-1, 1): kutuK(S, 'ahsap2', Cerceve(o.nok([e * 3.55, 0, d * W]), o.a, YUK), -.35, .35, .24, .28, -.12, .16, .006); boru(S, 'altin', o.nok([(e * 3.12, .62, d * (W + .02)), (e * 3.12, 2.3, d * (W + .02))]), .016, 6, yog=.3)
    kutuK(S, 'tramkrem', o, -T - .22, T + .22, f1, f1 + .07, -W - .1, W + .1, .03); u, v = np.meshgrid(np.linspace(-T - .18, T + .18, 13), np.linspace(-1, 1, 9)); kafes(S, 'antrasit', o.nok(np.stack([u, f1 + .07 + .20 * (1 - v ** 2), v * (W + .06)], -1).reshape(-1, 3)).reshape(9, 13, 3), ters=True) if False else kafes(S, 'antrasit', o.nok(np.stack([u, f1 + .07 + .20 * (1 - v ** 2), -v * (W + .06)], -1).reshape(-1, 3)).reshape(9, 13, 3))
    kutuK(S, 'tramkir', o, -L + .2, L - .2, f1 + .1, f1 + .50, -.55, .55); kutuK(S, 'antrasit', o, -L + .1, L - .1, f1 + .50, f1 + .56, -.65, .65, .02); [kutuK(S, 'cam', Cerceve(o.nok([0, 0, e * .55]), o.a * e, YUK), a - .2, a + .2, f1 + .27, f1 + .44, -.01, .006, 0, ('arka',)) for e in (-1, 1) for a in np.linspace(-2.4, 2.4, 7)]; boru(S, 'demir', o.nok([(-.4, f1 + .56, 0), (1.9, f1 + 1.65, 0)]), .03, 6)
    for e in (-1, 1): # içeriden görünen sıralar ve ara duvar
        kutuK(S, 'ahsap2', o, -L + .1, L - .1, .95, 1.02, e * .55 if e > 0 else -.98, .98 if e > 0 else -.55); kutuK(S, 'ahsap2', o, e * L - .03, e * L + .03, .56, f1, -W + .06, W - .06)
    S.engel(o, (-T - .25, .2, -W), (T + .25, f1, W), 'metal'); S.engel(o, (-T - .2, f1, -W - .1), (T + .2, f1 + .1, W + .1), 'metal'); S.engel(o, (-L, f1, -.6), (L, f1 + .56, .6), 'metal')
def ray(S, x0, x1, z, y):
    for d in (-.72, .72): kutu(S, 'demir', O0, x0, x1, y - .05, y + .006, z + d - .035, z + d + .035, .004, ('alt',)); kutu(S, 'andezit', O0, x0, x1, y - .05, y + .003, z + d - .20, z + d + .20, .004, ('alt',))
def tabelaDuz(S, c, s, h, w, hh, no, d):
    """çerçevesiz yazı"""
    sut, sat = no % 2, no // 2; P = c.nok([(s - w / 2, h - hh / 2, d), (s + w / 2, h - hh / 2, d), (s + w / 2, h + hh / 2, d), (s - w / 2, h + hh / 2, d)]); k = .02; u0, u1, v0, v1 = sut / 2 + k / 2, sut / 2 + .5 - k / 2, sat / 16 + k / 8, (sat + 1) / 16 - k / 8; dortgen(S, 'tabela', P, U=np.array([[u0, v1], [u1, v1], [u1, v0], [u0, v0]]))
def simit(S, o, r, eksen=YUK): f = np.linspace(0, 2 * np.pi, 13)[:-1]; e = birim(eksen); a = birim(np.cross(e, [.3, .1, 1.])); b = np.cross(e, a); boru(S, 'simit', np.asarray(o) + r * (np.cos(f)[:, None] * a + np.sin(f)[:, None] * b), .017, 6, True, yog=.15)
def tekerlek(S, o, r, eksen):
    torna(S, 'tramkir', [(r * .86, -.02), (r, -.025), (r, .025), (r * .86, .02), (r * .86, -.02)], o, 28, eksen=eksen, sert=20, yog=.4); torna(S, 'korkuluk', [(r, -.027), (r + .012, -.02), (r + .012, .02), (r, .027)], o, 28, eksen=eksen, yog=.3); torna(S, 'altin', [(0, -.05), (.05, -.05), (.05, .05), (0, .06)], o, 12, eksen=eksen, yog=.3); e = birim(eksen); a = birim(np.cross(e, YUK)); b = np.cross(e, a); [boru(S, 'tramkir', [np.asarray(o), np.asarray(o) + (a * np.cos(f) + b * np.sin(f)) * r * .9], .014, 5, uc=False, yog=.2) for f in np.arange(10) * np.pi / 5]
def simitci(S, x, z, y, don=0., tur='simit'):
    """kırmızı, pirinç işli seyyar araba: üstünde camekan, içinde simit ya da kestane"""
    o = yer(x, y, z, don); W, D = .80, .42; kutuK(S, 'tramkir', o, -W, W, .52, .98, -D, D, .02); kutuK(S, 'altin', o, -W - .015, W + .015, .96, 1.0, -D - .015, D + .015, .006); [kutuK(S, 'altin', Cerceve(o.nok([0, 0, e * D]), o.a * e, YUK), a - .28, a + .28, .60, .61, 0, .006, .001, ('arka',)) for e in (-1, 1) for a in (-.4, .4)]
    for e in (-1, 1): tekerlek(S, o.nok([-.25, .40, e * (D + .07)]), .40, o.n * e); torna(S, 'tramkrem', [(.17, 0), (.15, .012), (0, .014)], o.nok([.42, .75, e * D]), 16, eksen=o.n * e, yog=.3); boru(S, 'ahsap', o.nok([(W - .1, .85, e * .3), (W + .55, .92, e * .3)]), .02, 6)
    boru(S, 'korkuluk', o.nok([(W - .15, .52, 0), (W - .15, 0, 0)]), .025, 6); S.engel(o, (-W, 0, -D - .1), (W, 1.0, D + .1), 'ahsap')
    if tur == 'simit':
        for a in (-W + .03, W - .03):
            for d in (-D + .03, D - .03): boru(S, 'altin', o.nok([(a, 1.0, d), (a, 1.72, d)]), .014, 6, yog=.3)
        for h in (1.0, 1.26, 1.50): kutuK(S, 'ahsap2', o, -W + .02, W - .02, h, h + .015, -D + .02, D - .02, .003); [simit(S, o.nok([a, h + .035 + k * .034, d + S.r.uniform(-.01, .01)]), .075, YUK + S.r.normal(0, .06, 3)) for a in np.linspace(-W + .13, W - .13, 8) for d in (-.27, -.09, .09, .27) for k in range(3)] if h < 1.5 else None
        kutuK(S, 'tramkir', o, -W - .04, W + .04, 1.72, 1.80, -D - .04, D + .04, .015); [tabelaDuz(S, Cerceve(o.nok([0, 0, e * (D + .02)]), o.a * e, YUK), 0, 1.60, 1.3, .22, 26, .0) for e in (-1, 1)]; S.engel(o, (-W, 1.0, -D), (W, 1.8, D), 'cam')
    else:
        torna(S, 'korkuluk', [(.34, 0), (.36, .10), (.30, .12), (0, .11)], o.nok([-.25, 1.0, 0]), 24); [torna(S, 'kestane', [(0, 0), (.022, .008), (.026, .02), (.014, .034), (0, .038)], o.nok([-.25 + np.cos(f) * q, 1.115, np.sin(f) * q]), 7, yog=.1) for q, f in zip(S.r.uniform(.03, .28, 46), S.r.uniform(0, 6.3, 46))]; [torna(S, 'bezbeyaz', [(0, 0), (.05, .16), (.045, .16)], o.nok([.35 + .1 * i, 1.0, .1]), 8, yog=.1) for i in range(4)]
    for a in (-1, 1): boru(S, 'ahsap', o.nok([(a * .0 - .78, 1.0, 0), (-.78, 2.35, 0)]), .022, 7) if a > 0 else None
    f = np.linspace(0, 2 * np.pi, 17); P = np.stack([o.nok(np.c_[-.1 + np.cos(f) * r, np.full(17, h) - (.05 * np.cos(f * 8) if r > 1 else 0), np.sin(f) * r]) for r, h in ((.02, 2.75), (.6, 2.55), (1.15, 2.22))]); kafes(S, 'tente1', P, U=np.stack(np.broadcast_arrays(f[None] * .4, np.array([0, .6, 1.2])[:, None]), -1), cift=True); boru(S, 'ahsap', o.nok([(-.1, 1.8 if tur == 'simit' else 1.0, 0), (-.1, 2.74, 0)]), .02, 6)
def kayik(S, x, z, y, don=0., L=4.6, renk='tramkrem', serit='turkuazboya', kurek=True, engel=True):
    """Haliç kayığı: kaburgalı tekne, oturaklar, kürekler"""
    o = yer(x, y, z, don); t = np.linspace(-1, 1, 21); W = .82; en = W * np.sqrt(np.maximum(.0004, 1 - np.abs(t) ** 2.4)) ; h = .52 + .34 * np.abs(t) ** 2.6
    for e in (-1, 1):
        for ic, m in ((0, renk), (.035, 'ahsap2')):
            v = np.array([0, .3, .62, .86, 1.])[:, None]; P = o.nok(np.stack(np.broadcast_arrays(t[None] * L / 2 * (.86 + .14 * v), h[None] * v + ic * (1 - v), e * np.maximum(0, en[None] - ic) * v ** .55), -1).reshape(-1, 3)).reshape(5, 21, 3); kafes(S, m, P, ters=(e > 0) != (ic == 0))
        boru(S, serit, o.nok(np.c_[t * L / 2, h, e * en]), .032, 6); boru(S, serit, o.nok(np.c_[t * L / 2 * .975, h * .80, e * en * .90 + e * .006]), .014, 5, yog=.3)
    for a in (-1.15, .1, 1.25): w = np.interp(a / (L / 2), t, en) - .04; kutuK(S, 'ahsap2', o, a - .13, a + .13, .34, .38, -w, w, .008)
    if kurek: [boru(S, 'ahsap', o.nok([(-1.5, .56, d * .35), (.9, .60, d * .5)]), .024, 7) or kutuK(S, 'ahsap', Cerceve(o.nok([1.1, .60, d * .515]), birim(o.a * 2.4 + o.n * d * .15), YUK), -.28, .28, -.012, .012, -.07, .07, .006) for d in (-1, 1)]
    if engel: S.kati.append(('ahsap', np.array([o.nok([a * L / 2 * k, b, e * W * w]) for a, k, w in ((-1, 1, .06), (1, 1, .06), (-.55, 1, .92), (.55, 1, .92)) for e in (-1, 1) for b in (0, .56)])))
def cicekci(S, x, z, y, don=0.):
    o = tezgah(S, x, z, y, don, 'tente2', '', 2.6, 1.1); r = S.r
    for j, d in enumerate((-.32, .02, .34)):
        for a in np.linspace(-1.1, 1.1, 7): q = o.nok([a, .88 + .10 * (2 - j), d]); torna(S, 'pas' if r.random() < .5 else 'turkuaz', [(.085, 0), (.11, .20), (.10, .20)], q, 10, yog=.3); cali(S, q[0], q[2], q[1] + .17, .13, .30, 'begonvil' if r.random() < .75 else 'sarmasik', 9)
    for a in (-1., -.55, .6, 1.05): q = o.nok([a, 0, .85]); saksiBitki(S, q[0], q[2], y, .17, .28, 'begonvil', .5)
def masaKafe(S, x, z, y, n=3):
    """kahve masası: mermer tabla, dökme ayak, iskemleler"""
    f0 = S.r.uniform(0, 6); torna(S, 'korkuluk', [(.22, 0), (.20, .03), (.03, .07), (.025, .68), (.10, .71), (0, .71)], [x, y, z], 14); torna(S, 'mermerb', [(0, .71), (.36, .71), (.37, .72), (.37, .745), (.36, .755), (0, .755)], [x, y, z], 28); S.donel([x, y, z], [(.36, .68), (.36, .755)], 'm:tas'); S.engel(yer(x, y, z), (-.3, 0, -.3), (.3, .75, .3), 'y:tas')
    for i in range(3): f = i * 2.2 + f0; p = np.array([x + np.cos(f) * .2, y + .757, z + np.sin(f) * .2]); torna(S, 'porselen', [(0, 0), (.045, .002), (.055, .010), (.052, .010), (0, .005)], p, 12, yog=.2); torna(S, 'cay', [(.017, .008), (.021, .02), (.016, .045), (.022, .075), (0, .075)], p, 9, yog=.2)
    for i in range(n): f = f0 + i * 2 * np.pi / n + S.r.uniform(-.2, .2); tabure(S, x + np.cos(f) * .72, z + np.sin(f) * .72, y, np.degrees(-f), 'kilim%d' % S.r.integers(1, 5))
def halat(S, x, z, y, r=.34):
    for k in range(5): f = np.linspace(0, 2 * np.pi, 21)[:-1]; q = r - (k % 2) * .03; boru(S, 'ip', np.c_[x + np.cos(f) * q, np.full(20, y + .035 + k * .06), z + np.sin(f) * q], .034, 6, True, yog=.3)
    S.donel([x, y, z], [(r, 0), (r, .32)], 'y:kumas', 8)
def balikKasa(S, x, z, y, don=0.):
    """strafor değil: ahşap balık kasası, buz üstünde istavrit"""
    o = yer(x, y, z, don); kutular(S, 'ahsap2', o, [[-.32, 0, -.22], [-.32, 0, .20], [-.32, 0, -.22], [.30, 0, -.22], [-.32, 0, -.22]], [[.32, .16, -.20], [.32, .16, .22], [-.30, .16, .22], [.32, .16, .22], [.32, .02, .22]], .004, ()); kutuK(S, 'bezbeyaz', o, -.30, .30, .02, .11, -.20, .20, .01, ('alt',))
    for i in range(9): a = -.26 + i * .065; c = Cerceve(o.nok([a, .125, 0]), o.a, YUK); t = np.linspace(-1, 1, 8); boru(S, 'balik', c.nok(np.c_[np.zeros(8) + S.r.uniform(-.01, .01), .012 * (1 - t ** 2), t * .15]), .020, 6, yog=.15); kutu(S, 'balik', c, -.004, .004, -.02, .03, .14, .18, .001, (), yog=.1)
def rihtimE(S):
    S.bolge = 'e_rihtim'; r = S.r; sandiklar(S, [(19.6, 63.6, 1.35, .95), (20.9, 64.7, 1.0), (43.2, 63.0, 1.4, 1.0), (44.6, 62.4, 1.05), (55.6, 65.9, 1.35), (56.9, 66.5, 1.0), (68.6, 63.0, 1.35, .9)], 0); [fici(S, x, z, 0) for x, z in ((21.9, 63.5), (45.4, 64.3), (54.6, 66.7), (67.4, 62.4), (18.6, 64.9))]
    simitci(S, 38.6, 65.6, 0, 20); simitci(S, 14.2, 64.4, 0, -35, 'kestane'); cicekci(S, 50.6, 62.4, 0, 0); kayik(S, 62.8, 64.9, 0, 12, 4.8); kayik(S, 18., 71.6, -1.30, 3, 4.8, 'tramkrem', 'tramkir', engel=False); kayik(S, 24.6, 72.0, -1.30, -6, 5.2, 'turkuazboya', 'tramkrem', engel=False); kayik(S, 41.4, 71.7, -1.30, 4, 4.6, 'tramkrem', 'lacivert', engel=False)
    [halat(S, x, z, .01) for x, z in ((25.2, 68.6), (47.9, 68.7), (59.8, 68.7), (10.6, 68.6))]; [balikKasa(S, x, z, h, d) for x, z, h, d in ((52.8, 66.6, 0, 8), (53.0, 67.2, 0, -5), (52.85, 66.65, .17, 14), (41.9, 63.9, 0, 80), (41.85, 64.0, .17, 70))]; [bank(S, x, 67.0, 0, 180) for x in (12.2, 40.6, 65.2)]
    for x, z in ((12.0, 60.9), (17.9, 60.8), (22.4, 60.8), (42.9, 60.8), (53.1, 60.8), (60.6, 60.8)): saksiBitki(S, x, z, 0, .26, .42, 'begonvil' if r.random() < .6 else 'sarmasik', .6)
def meydanE(S):
    S.bolge = 'e_meydan'; ray(S, 51., 63.4, 15.7, Y); tramvay(S, 57.6, 15.7, Y); sandiklar(S, [(52.2, 11.4, 1.3, .95), (63.6, 7.2, 1.35), (62.4, 6.3, 1.0), (71.6, 18.6, 1.35, .95)], Y); fici(S, 53.5, 10.7, Y); fici(S, 70.5, 19.4, Y); masaKafe(S, 54.4, 5.4, Y); masaKafe(S, 56.8, 6.5, Y); masaKafe(S, 60.3, 22.3, Y); masaKafe(S, 57.4, 21.9, Y); simitci(S, 64.2, 19.8, Y, 160)
    for x, z in ((51.8, 16.9), (62.6, 4.3), (68.6, 4.2), (73.2, 9.), (73.2, 13.2), (65.4, 23.2), (52., 22.6)): saksiBitki(S, x, z, Y, .28, .46, S.r.choice(['begonvil', 'sarmasik']), .65)
def balatE(S):
    S.bolge = 'e_balat'; from halic import yb
    sandiklar(S, [(66.4, 53.6, 1.25, .9), (71.7, 31.4, 1.3)], 0) if False else None; sandiklar(S, [(66.2, 53.4, 1.25, .9), (71.9, 58.9, 1.2)], 0); sandiklar(S, [(71.9, 30.8, 1.3, .9), (66.1, 27.6, 1.25)], Y); fici(S, 67.3, 52.9, 0); fici(S, 70.8, 30.2, Y); masaKafe(S, 66.4, 33., Y, 3); bank(S, 72.4, 26.6, Y, -90)
def haliSergi(S, x, z, y, don=0., w=3.2, h=2.55):
    """iki yüzüne halı asılmış ahşap sehpa; ortası tahta dolu, görüşü keser"""
    from parcalar import kilim
    o = yer(x, y, z, don); W = w / 2
    for e in (-1, 1): kutu(S, 'ahsap', o, e * W - .06, e * W + .06, 0, h + .10, -.06, .06, .01, ('alt',)); kutu(S, 'ahsap', o, e * W - .06, e * W + .06, 0, .12, -.42, .42, .01, ('alt',))
    kutu(S, 'ahsap', o, -W - .14, W + .14, h - .02, h + .09, -.05, .05, .01, ()); kutu(S, 'ahsap', o, -W + .06, W - .06, .10, .20, -.04, .04, .006, ())
    for k in (o, Cerceve(o.o, -o.a, o.b)):
        tahtalar(S, 'tahta', k, -W + .06, W - .06, .20, h - .02, 0, .02, .16); g = (w - .2) / 3
        for i in range(3): kilim(S, k, -W + .1 + g * (i + .5), h - .05, g - .06, (2.05, 1.8, 2.15)[i], .05, 'kilim%d' % ((i + (k is o) * 2) % 4 + 1))
    for i in range(3): rulo(S, o, -.8 + i * .29, .13, .34, 1.4, .13, 'kilim%d' % (i + 1))
    S.engel(o, (-W - .06, 0, -.06), (W + .06, h + .09, .06), 'ahsap'); S.engel(o, (-W, 0, -.4), (W, .3, .5), 'kumas')
def carsiE(S):
    S.bolge = 'e_carsi'; haliSergi(S, 38, 16.0, Y); tezgah(S, 38.6, 32.6, Y, 90, 'tente1', 'baharat', 2.8, 1.1); tezgah(S, 37.2, 25.4, Y, 90, 'tente3', 'kilim', 2.6, 1.1); sandiklar(S, [(39.9, 37.6, 1.2, .85), (35.5, 19.9, 1.15)], Y); [cuval(S, x, z, Y, .25, .5, b) for x, z, b in ((37.4, 34.4, 'bah1'), (37.9, 34.9, 'bah2'), (38.6, 34.8, 'bah3'), (36.0, 29.0, 'bah5'), (36.5, 28.7, 'bah7'))]; [kup(S, x, z, Y, h) for x, z, h in ((40.3, 28.9, .85), (40.6, 28.2, .6), (35.6, 36.4, .8))]
def bedestenE(S):
    S.bolge = 'e_bedesten'; sandiklar(S, [(13.0, 16.8, 1.4, 1.0), (14.4, 17.3, 1.05), (6.4, 20.8, 1.3), (20.9, 14.6, 1.35, .95), (14.6, 8.8, 1.2)], Y); tezgah(S, 20.4, 20.6, Y, 20, 'tente2', 'bakir', 2.6, 1.1); tezgah(S, 7.6, 11.6, Y, 100, 'tente3', 'kilim', 2.6, 1.1); c = Cerceve([12.0, Y, 21.6], [1, 0, 0]); [rulo(S, c, -.5 + (i % 4) * .28, .14 + (i // 4) * .25, 0, 1.7, .135, 'kilim%d' % (i % 4 + 1), (0, 0, 1)) for i in range(8)]; S.engel(c, (-.65, 0, -.85), (.5, .52, .85), 'kumas'); [kup(S, x, z, Y, h) for x, z, h in ((18.7, 7.4, .9), (19.3, 7.9, .65), (5.2, 16.6, .85))]; fici(S, 15.3, 16.1, Y)
def sarnicE(S):
    S.bolge = 'e_sarnic'; kayik(S, 18.2, 41.0, SU, 24, 4.4, 'ahsap2', 'ahsap'); sandiklar(S, [(24.6, 48.3, 1.25, .9), (11.1, 40.4, 1.25)], SU + .02); fici(S, 23.5, 48.6, SU); fici(S, 12.1, 41.1, SU)
def avluE(S):
    S.bolge = 'e_avlu'; [bank(S, x, z, Y, d) for x, z, d in ((33.0, 9.6, 90), (41.6, 9.6, -90))]
    for x, z in ((32.0, 3.4), (42.4, 3.4), (31.9, 11.0), (42.6, 11.0)): saksiBitki(S, x, z, Y, .32, .52, 'sarmasik', .85)
    sandiklar(S, [(45.6, 10.9, 1.2)], Y + .1)
def sebilE(S):
    S.bolge = 'e_sebil'; sandiklar(S, [(35.4, 57.6, 1.3, .9), (40.9, 49.4, 1.25)], 0); tezgah(S, 40.6, 56.9, 0, -90, 'tente1', 'comlek', 2.4, 1.0); fici(S, 36.5, 58.2, 0); fici(S, 34.9, 49.4, 0); saksiBitki(S, 35.6, 47.7, 0, .28, .46, 'begonvil', .6)
def cesmeE(S): S.bolge = 'e_cesme'; sandiklar(S, [(44.4, 21.9, 1.15)], Y); saksiBitki(S, 50.4, 18.5, Y, .26, .42, 'begonvil', .6)
def batiE(S): S.bolge = 'e_bati'; sandiklar(S, [(9.9, 58.6, 1.25, .9)], 0); fici(S, 8.9, 59.2, 0); saksiBitki(S, 4.6, 54.9, 0, .26, .42, 'sarmasik', .6)
HEPSI = [rihtimE, meydanE, balatE, carsiE, bedestenE, sarnicE, avluE, sebilE, cesmeE, batiE]
