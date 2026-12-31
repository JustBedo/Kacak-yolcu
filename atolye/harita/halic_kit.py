# Haliç haritasının parçaları: Balat evi, Galata Kulesi, basamaklı yokuş
from sokak import *
from parcalar import *
from mimari import SOVE, ALIN
from bitki import saksiBitki, sarmasik
from donati import dalga
def rr(S, n=None, g=.09): return np.clip(.5 + S.r.normal(0, g, n), .1, .9)
def cevre_(p): return np.asarray(shapely.geometry.polygon.orient(p).exterior.coords)
def ustYay(w, h, hh, yay, n=6):
    """pencere üst çizgisi soldan sağa; yay: 0 düz, yoksa kemer yüksekliği"""
    return np.array([[-w / 2, h + hh], [w / 2, h + hh]]) if not yay else Kemer(w, yay).egri(n) + [0, h + hh - yay]
def cerceveSove(S, mal, c, yol, ol=1., pr=None):
    """açıklık çizgisini dolanan profilli söve; yol sol alttan başlayıp üstten sağ alta"""
    q = np.asarray(yol, float); e = birim(np.diff(q, axis=0)); d = np.c_[-e[:, 1], e[:, 0]]; supur(S, mal, [(a * ol, b) for a, b in (pr or SOVE)], c.nok(np.c_[q, np.zeros(len(q))]), c.yon(np.c_[d, np.zeros(len(d))]), c.n, sert=30)
def penB(D, s, h, w=.92, hh=1.75, yay=.0, trim='sovebeyaz', dogr='dogbeyaz', tac='silme', parmak=False, orta=1, perde=None, ol=.62):
    """dar uzun pencere (1:2): profilli beyaz söve, denizlik, taç silmesi, iki kanatlı doğrama, arkada tül"""
    S = D.S; c = D.c; u = ustYay(w, h, hh, yay) + [s, 0]; a, b = s - w / 2, s + w / 2; p = Polygon(np.r_[[[a, h]], u, [[b, h]]][::-1]); D.ac(p, .22, trim, ark=('cam', .16)); D.ort(p.buffer(.13, join_style=2)); cerceveSove(S, trim, c, np.r_[[[a, h]], u, [[b, h]]], ol)
    kutu(S, trim, c, a - .19, b + .19, h - .10, h, -.2, .10, .014, ('arka',), ton=float(rr(S))); kutu(S, trim, c, a - .13, b + .13, h - .17, h - .10, -.02, .05, .008, ('arka', 'ust')); t = h + hh + .13 * ol / .82
    if tac == 'silme': kutu(S, trim, c, a - .13, b + .13, t, t + .13, -.02, .03, .006, ('arka',)); supur(S, trim, ALIN, c.nok([(a - .15, t + .13, .01), (b + .15, t + .13, .01)]), c.n, c.b); kutu(S, 'kursun', c, a - .26, b + .26, t + .285, t + .30, -.02, .135, .004, ('arka',), yog=.2)
    elif tac == 'kilit' and yay: prizma(S, trim, c, [(s - .075, t - .16), (s + .075, t - .16), (s + .11, t + .12), (s - .11, t + .12)], .085, -.02, .012)
    if parmak: demirKafes(S, c, a, b, h + .02, h + hh - yay * .4, .012, .009, .115, .30)
    dograma(S, c, a - .02, b + .02, h, h + hh, -.12, dogr, kal=.05, en=.055, orta=orta, yatay=(.70,), cam='cam')
    if S.r.random() < .55 if perde is None else perde: # tül: camın iç yüzünde iki yana toplanmış
        for e in (-1, 1): x = np.linspace(0, w * S.r.uniform(.24, .44), 9); y = np.linspace(h + .04, h + hh - .05, 5); X, Y_ = np.meshgrid(x, y); kafes(S, 'tul', c.nok(np.stack([(a + X) if e < 0 else (b - X), Y_, -.150 + .004 * np.sin(X * 95)], -1).reshape(-1, 3)).reshape(5, 9, 3), ters=e > 0, cift=False, yog=.2)
def kanatPano(S, c, a, b, h0, h1, d, mal, n=(.30, .34, .22)):
    """kabartma panolu tahta kapı kanadı"""
    kutu(S, mal, c, a, b, h0, h1, d - .05, d, .004, ('arka',), don=False, ton=float(rr(S))); H = h1 - h0; y = h0 + .10; w = b - a
    for f in n: g = (H - .10 * (len(n) + 1)) * f / sum(n); kutu(S, mal, c, a + .08, b - .08, y, y + g, d, d + .008, .006, ('arka',), ton=float(rr(S))); kutu(S, mal, c, a + .115, b - .115, y + .035, y + g - .035, d, d + .026, .014, ('arka',), ton=float(rr(S))); y += g + .10
def kapiB(D, s, h0=0., w=1.16, hs=2.15, renk='yesil', trim='sovebeyaz', basamak=1, sacakli=True):
    """eski İstanbul evi kapısı: yarım daire üstü ışıklık, pilastrlı söve, iki panolu kanat, mermer basamak"""
    S = D.S; c = D.c; K = Kemer(w, w / 2); a, b = s - w / 2, s + w / 2; p = K.aciklik(s, h0, h0 + hs, 8); D.ac(p, .30, trim, ark=('ahsap', .24)); D.ort(box(a - .34, h0, b + .34, h0 + hs + w / 2 + .55)); u = K.egri(8) + [s, h0 + hs]; d = -.20
    cerceveSove(S, trim, c, np.r_[[[a, h0]], u, [[b, h0]]], .8); prizma(S, trim, c, [(s - .08, h0 + hs + w / 2 - .02), (s + .08, h0 + hs + w / 2 - .02), (s + .12, h0 + hs + w / 2 + .30), (s - .12, h0 + hs + w / 2 + .30)], .10, -.02, .014)
    for e in (-1, 1): x = s + e * (w / 2 + .24); kutu(S, trim, c, x - .10, x + .10, h0, h0 + .28, -.02, .10, .012, ('arka',)); kutu(S, trim, c, x - .08, x + .08, h0 + .28, h0 + hs + w / 2 + .10, -.02, .07, .01, ('arka',)); kutu(S, trim, c, x - .115, x + .115, h0 + hs + w / 2 + .10, h0 + hs + w / 2 + .24, -.02, .11, .012, ('arka',))
    t = h0 + hs + w / 2 + .24; kutu(S, trim, c, a - .36, b + .36, t, t + .16, -.02, .08, .008, ('arka',)); supur(S, trim, ALIN, c.nok([(a - .38, t + .16, .05), (b + .38, t + .16, .05)]), c.n, c.b); kutu(S, 'kursun', c, a - .5, b + .5, t + .32, t + .335, -.02, .18, .004, ('arka',), yog=.2)
    kutu(S, renk, c, a, b, h0 + hs - .05, h0 + hs + .06, d - .05, d + .03, .01, ('arka',), don=True); duzlem(S, 'cam', c, K.dilim(s, h0 + hs, 8), d - .03, 0, yog=.3)
    for i in range(7): f = np.pi * i / 6; boru(S, 'demir', c.nok([(s + np.cos(f) * .13, h0 + hs + .06 + np.sin(f) * .13, d), (s + np.cos(f) * w * .49, h0 + hs + .06 + np.sin(f) * w * .46, d)]), .009, 5, uc=False, yog=.2)
    f = np.linspace(0, np.pi, 9); boru(S, 'demir', c.nok(np.c_[s + np.cos(f) * .13, h0 + hs + .06 + np.sin(f) * .13, np.full(9, d)]), .009, 5, uc=False, yog=.2); f = np.linspace(0, np.pi, 13); boru(S, 'demir', c.nok(np.c_[s + np.cos(f) * w * .33, h0 + hs + .06 + np.sin(f) * w * .31, np.full(13, d)]), .007, 5, uc=False, yog=.2)
    kanatPano(S, c, a, s - .004, h0 + .02, h0 + hs - .05, d, renk); kanatPano(S, c, s + .004, b, h0 + .02, h0 + hs - .05, d, renk); kutu(S, renk, c, s - .03, s + .03, h0 + .02, h0 + hs - .05, d, d + .03, .01, ('arka',))
    for e in (-1, 1): torna(S, 'altin', [(.012, 0), (.012, .03), (.032, .045), (.036, .065), (.022, .085), (0, .09)], c.nok([s + e * .12, h0 + 1.02, d]), 12, eksen=c.n, yog=.4)
    for i in range(basamak): g = .30 * (basamak - i); y = h0 - .16 * (basamak - 1 - i); kutu(S, 'mermerb', c, a - .30 - .1 * (basamak - 1 - i), b + .30 + .1 * (basamak - 1 - i), y - .6, y + .015, -.3, g, .016, ('arka', 'alt'), ton=float(rr(S))); S.engel(c, (a - .3, y - .6, 0), (b + .3, y + .015, g))
def yandan(c, e, s, h, W, d): # çıkmanın yan yüzü için (x,z) noktaları
    q0, q1 = c.nok([s + e * W, h, 0]), c.nok([s + e * W, h, d]); a, b = (q1, q0) if e > 0 else (q0, q1); return (a[0], a[2]), (b[0], b[2])
def cikma(D, s, h, w, d, kh, renk, trim='sovebeyaz', dogr='dogbeyaz', yay=0., n=2, ust='cinko'):
    """kagir Balat cumbası: iki kat boyunca taşan oda, köşe pilastrları, taş konsollar, dişli silme. kh: kat yükseklikleri"""
    S = D.S; c = D.c; W = w / 2; H = sum(kh); y = D.y0 + h; f0, f1 = c.nok([s - W, h, d]), c.nok([s + W, h, d]); F = Duvar(S, (f0[0], f0[2]), (f1[0], f1[2]), y, y + H, renk, .24, engel=False, ton=D.ton); L = Duvar(S, *yandan(c, -1, s, h, W, d), y, y + H, renk, .24, engel=False, ton=D.ton); R_ = Duvar(S, *yandan(c, 1, s, h, W, d), y, y + H, renk, .24, engel=False, ton=D.ton); t = 0.
    D.ort(box(s - W, h, s + W, h + H))
    for i, k in enumerate(kh):
        ww = min(.86, (w - .5) / n - .24)
        for j in range(n): penB(F, .25 + (w - .5) * (j + .5) / n, t + .72, ww, k - 1.22, yay, trim, dogr, None, ol=.5)
        for G in (L, R_): penB(G, d / 2, t + .72, min(.40, d - .42), k - 1.22, 0, trim, dogr, None, orta=0, ol=.5)
        for g, G in ((w, F), (d, L), (d, R_)): kutu(S, trim, G.c, 0, g, t - .02, t + .12, -.05, .05, .012, ('arka',)); G is F and [kutu(S, trim, G.c, a, b, t + .20, t + .52, -.02, .022, .012, ('arka',)) for a, b in ((.30, w / 2 - .08), (w / 2 + .08, w - .30))]
        t += k
    [G.bitir() for G in (F, L, R_)]
    for x in (-.035, w - .135): kutu(S, trim, F.c, x, x + .17, .12, H - .30, -.17, .035, .012, ('arka',))
    A = [c.nok([s - W, 0, 0]), c.nok([s - W, 0, d]), c.nok([s + W, 0, d]), c.nok([s + W, 0, 0])]; silme(S, [(a[0], a[2]) for a in A], y + H - .43, 'sacak', trim); X = np.arange(.05, w - .05, .16); kutular(S, trim, F.c, [[x, H - .52, 0] for x in X], [[x + .085, H - .42, .07] for x in X], .006, ('arka',), yog=.4)
    ty = h + H; g = W + .24; e = d + .24; m = 'kursun' if ust == 'cinko' else 'kiremit'; dortgen(S, m, [c.nok([s - g, ty, e]), c.nok([s + g, ty, e]), c.nok([s + g - .2, ty + .34, -.02]), c.nok([s - g + .2, ty + .34, -.02])]); [dortgen(S, m, [c.nok(q) for q in (P if z > 0 else P[::-1])]) for z, P in ((1, ([s + g, ty, e], [s + g, ty, 0], [s + g - .2, ty + .34, -.02], [s + g - .2, ty + .34, -.02])), (-1, ([s - g, ty, e], [s - g, ty, 0], [s - g + .2, ty + .34, -.02], [s - g + .2, ty + .34, -.02])))]
    kutu(S, trim, c, s - W - .06, s + W + .06, h - .20, h, 0, d + .06, .014, ('arka',)); kutu(S, trim, c, s - W, s + W, h - .28, h - .20, 0, d, .01, ('arka', 'ust'))
    for x in ((-W + .22, W - .22) if w < 2.5 else (-W + .22, 0, W - .22)): konsol(S, c, s + x, h - .28, d * .86, .62, .22, trim)
    S.engel(c, (s - W, h - .28, 0), (s + W, h + H + .2, d), 'siva')
def dam2(S, D, H, der=7., yuk=1.7, sacak=.55, trim='sovebeyaz', tip='ahsap', uz=.0):
    """beşik çatı: önde saçak, mahya, iki yanda kalkan duvarı"""
    c = D.c; L = D.L; o = der / 2; eg = yuk / o
    if tip == 'ahsap':
        d = sacak; dortgen(S, 'dogbeyaz', [c.nok([0, H - .06, 0]), c.nok([L, H - .06, 0]), c.nok([L, H - .06, d]), c.nok([0, H - .06, d])][::-1] if False else [c.nok([0, H - .06, 0]), c.nok([L, H - .06, 0]), c.nok([L, H - .06, d]), c.nok([0, H - .06, d])], kafes=.7); X = np.linspace(.14, L - .14, max(2, int(L / .62)))
        for x in X: prizma(S, 'dogbeyaz', Cerceve(c.nok([x, H, 0]), c.n, c.b), [(-.02, -.46), (.06, -.44), (d * .35, -.26), (d * .85, -.18), (d * .85, -.06), (-.02, -.06)], .045, -.045, .006, arka=True, yog=.5)
        kutu(S, 'dogbeyaz', c, 0, L, H - .10, H + .04, d, d + .035, .008, (), don=True)
    else: d = .24; silme(S, [c.nok([0, 0, 0])[[0, 2]], c.nok([L, 0, 0])[[0, 2]]], D.y0 + H - .43, 'sacak', trim); X = np.arange(.06, L - .1, .2); kutular(S, trim, c, [[x, H - .55, 0] for x in X], [[x + .1, H - .42, .08] for x in X], .007, ('arka',), yog=.4)
    e = d + .06; dortgen(S, trim, [c.nok([-uz, H + .01, -.3]), c.nok([L + uz, H + .01, -.3]), c.nok([L + uz, H + .01, e]), c.nok([-uz, H + .01, e])], yog=.2); kutu(S, 'ahsap', c, -uz, L + uz, H + .0, H + .05, e - .02, e + .01, .004, (), don=True, yog=.4); dortgen(S, 'kiremit', [c.nok([-uz, H + .03, e]), c.nok([L + uz, H + .03, e]), c.nok([L + uz, H + yuk, -o]), c.nok([-uz, H + yuk, -o])], kafes=.8); dortgen(S, 'kiremit', [c.nok([L + uz, H, -der]), c.nok([-uz, H, -der]), c.nok([-uz, H + yuk, -o]), c.nok([L + uz, H + yuk, -o])], kafes=1.6, yog=.3); boru(S, 'kiremit', c.nok([(-uz, H + yuk + .01, -o), (L + uz, H + yuk + .01, -o)]), .10, 8, yog=.4)
    for x, z in ((0, -1), (L, 1)): k = Cerceve(c.nok([x, 0, 0]), -c.n * z, c.b, c.a * z); duzlem(S, D.mal, k, Polygon([(0, H - .1), (der * z, H - .1), (o * z, H + yuk - .02)]).buffer(0), 0, 1.6, yog=.3, ton=D.ton)
    for x in S.r.uniform(.15, .85, S.r.integers(1, 3)) * L: z = S.r.uniform(-.8, -.3) * o; y = H + yuk * (1 + z / o * -1) if False else H + yuk * (-z / o); kutu(S, D.mal if S.r.random() < .5 else 'tugla', c, x - .26, x + .26, y - .5, H + yuk + .75, z - .22, z + .22, .012, ('alt',), yog=.4); kutu(S, 'tas', c, x - .32, x + .32, H + yuk + .75, H + yuk + .84, z - .28, z + .28, .01, (), yog=.4); [torna(S, 'comlek', [(.085, 0), (.075, .30), (.095, .32), (.095, .36), (0, .36)], c.nok([x + q, H + yuk + .84, z]), 10, yog=.3) for q in (-.13, .13)]
    q = [c.nok([a, 0, b]) for a, b in ((0, 0), (L, 0), (L, -der), (0, -der))]; S.kati.append(('kiremit', np.array([c.nok(v) for v in ([0, H, d], [L, H, d], [0, H + yuk, -o], [L, H + yuk, -o], [0, H - .1, -der], [L, H - .1, -der], [0, H - .1, d], [L, H - .1, d])]))); return q
def evIst(S, p0, p1, y0, renk, kh=(3.45, 3.05, 2.95), kapi_=None, h0=0., cum=None, trim='sovebeyaz', dogr='dogbeyaz', kapir='yesil', yay=.0, tac='silme', sacak='ahsap', alt=None, tab=None, tente_=None, taban=.5, tepe=(None, None), der=7., n=None, bant=True, kose_=True, saks=.5):
    """eski İstanbul evi. kapi_: kapının yeri (m) ya da yok; h0: kapı önündeki yolun ev tabanına göre yüksekliği; cum: (yer, en, derinlik, ilk kat, kat sayısı); alt: dukkan listesi [(yer, en, tip)]"""
    H = sum(kh) + .55; D = Duvar(S, p0, p1, y0, y0 + H, renk, .6); c = D.c; L = D.L; r = S.r; bos = []; n = n or max(2, int(round(L / 1.9))); X = [L * (i + .5) / n for i in range(n)]; T = np.r_[0, np.cumsum(kh)]
    if kapi_ is not None: kapiB(D, kapi_, h0, renk=kapir, trim=trim); bos.append((kapi_ - 1.0, kapi_ + 1.0)); D.ort(box(kapi_ - 1, 0, kapi_ + 1, h0 + .1))
    for q in alt or (): dukkan(D, q[0], q[1], 2.5, q[2], h0=h0, tab=tab, tente_=tente_, renk=kapir); bos.append((q[0] - q[1] / 2 - .5, q[0] + q[1] / 2 + .5))
    for x in X: # zemin kat: yol yükselince pencere de yükselir
        if all(x + .62 < a or x - .62 > b for a, b in bos) and kh[0] - 1.25 - h0 * .5 > .9: penB(D, x, max(1.15, h0 + .95), .84, min(1.5, kh[0] - .45 - max(1.15, h0 + .95)), yay, trim, dogr, None if tac == 'silme' else tac, True)
    for i in range(1, len(kh)):
        if cum and cum[3] <= i < cum[3] + cum[4]: XX = [x for x in ((cum[0] - cum[1] / 2) / 2, (L + cum[0] + cum[1] / 2) / 2) if min(x, L - x) > .52]; ww = [min(.86, 2 * min(x, L - x) - .42) for x in XX]
        else: XX = X; ww = [.9] * len(X)
        for x, w in zip(XX, ww):
            penB(D, x, T[i] + .72, w, kh[i] - (1.30 if tac == 'silme' else 1.12), yay, trim, dogr, tac, orta=1 if w > .6 else 0)
            if r.random() < saks * .5: kutu(S, 'comlek', c, x - .30, x + .30, T[i] + .73, T[i] + .92, .0, .17, .012, ('arka',)); [saksiKucuk(S, c, x + e, T[i] + .90, .09) for e in (-.18, 0, .18)]
    if cum: cikma(D, cum[0], T[cum[3]] + .02, cum[1], cum[2], kh[cum[3]:cum[3] + cum[4]], renk, trim, dogr, yay)
    D.bitir(); S.cepheler.append((tuple(p0), tuple(p1), y0 + H)); x = 0.; t = taban
    for a, b in sorted(bos) + [(L, L)]:
        if a - x > .2: sira(S, 'andezit', c, x, a, 0, t, .05, 0., (.6, 1.1), .30, .014, .006, .12, uclar=True, ustac=True)
        x = max(x, b)
    if bant: [silme(S, [p0, p1], y0 + T[i] - .02, 'ince', trim) for i in range(1, len(kh)) if not (cum and cum[3] <= i < cum[3] + cum[4])] or None
    if kose_: [kutu(S, trim, c, a, a + .26, t, H - .5, -.02, .035, .012, ('arka',)) for a in (0, L - .26)]
    for i in (0, 1):
        tp = y0 + H - 5. if tepe[i] is None else tepe[i] # komşusu bilinmeyen uçta da üst yan yüz çizilir: arkası boş görünmesin
        if tp < y0 + H - .05: yanDuvar(S, D, i, tp - .15, y0 + H, der)
    dam2(S, D, H, der, trim=trim, tip=sacak); q = [c.nok([a, 0, b])[[0, 2]] for a, b in ((0, 0), (L, 0), (L, -der), (0, -der))]; blok(S, q, y0 + H - .1, y0 - .5); return D
def saksiKucuk(S, c, s, h, d):
    from bitki import cali
    q = c.nok([s, h, d]); cali(S, q[0], q[2], q[1], .12, .20, 'begonvil' if S.r.random() < .6 else 'sarmasik', 7)
def camasirB(S, a, b, sira_, sark=.22):
    """gerçek çamaşır: gömlek, atlet, çarşaf, havlu, pantolon, çorap; aralıkları düzensiz. sira_: tür dizisi"""
    p = kablo(S, a, b, sark, .004, mal='ip'); a, b = np.asarray(a, float), np.asarray(b, float); L = np.linalg.norm(b - a); y = birim((b - a) * [1, 0, 1]); n = np.cross(y, YUK); r = S.r; x = .35
    BIC = dict(gomlek=(.95, .72, [(-.20, 0), (.20, 0), (.27, -.03), (.47, -.34), (.36, -.42), (.25, -.22), (.25, -.72), (-.25, -.72), (-.25, -.22), (-.36, -.42), (-.47, -.34), (-.27, -.03)]), atlet=(.5, .62, [(-.12, 0), (-.08, -.12), (.08, -.12), (.12, 0), (.18, 0), (.22, -.24), (.22, -.62), (-.22, -.62), (-.22, -.24), (-.18, 0)]), pantolon=(.5, .95, [(-.20, 0), (.20, 0), (.23, -.95), (.06, -.95), (0, -.36), (-.06, -.95), (-.23, -.95)]), carsaf=(1.45, 1.25, None), havlu=(.55, .85, None), corap=(.16, .34, [(-.05, 0), (.05, 0), (.05, -.22), (.12, -.30), (.10, -.34), (-.03, -.33), (-.05, -.24)]))
    for tur in sira_:
        w, h, q = BIC[tur]; x += w / 2 + r.uniform(.04, .28)
        if x + w / 2 > L - .3: break
        t = x / L; o = a + (b - a) * t; o = o - [0, sark * 4 * t * (1 - t), 0]; f = r.random(3) * 6; g = Polygon(q) if q else box(-w / 2, -h, w / 2, 0); V, T = kes(g, .11); d = .055 * -V[:, 1] / h * np.sin(V[:, 0] * 9 + f[0]) + .05 * -V[:, 1] * np.sin(f[1]) + .012 * np.sin(V[:, 0] * 31 + f[2]); P = o + V[:, :1] * y + V[:, 1:] * YUK + d[:, None] * n; m = dict(gomlek=('bezbeyaz', 'bezmavi', 'bez3'), atlet=('bezbeyaz',), pantolon=('bezlac', 'bez2'), carsaf=('bezbeyaz', 'bezpembe', 'bezbeyaz'), havlu=('bez4', 'bezmavi', 'bezpembe'), corap=('bezbeyaz', 'bezlac'))[tur]; m = m[r.integers(len(m))]
        for e in (1, -1): S.ekle(m, P, np.tile(n * e, (len(P), 1)), V + 5, T if (np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]]) @ n) * e > 0 else T[:, ::-1], V)
        for u in ((-w * .3, w * .3) if w > .2 else (0,)): c = Cerceve(o + y * u, y); kutu(S, 'ahsap', c, -.008, .008, -.035, .03, -.012, .012, .002, (), yog=.1)
        x += w / 2
# ---- basamaklı yokuş ----
def yokusBoy(z, z0, z1, y1, n): """z0 alt, z1 üst (z1 < z0): n geniş basamak"""; g = (z0 - z1) / n; return float(np.clip(np.ceil((z0 - z) / g - 1e-6), 0, n) * y1 / n)
def basamakliYokus(S, x0, x1, z0, z1, y1, n, mal='arnavut'):
    """Merdivenli Yokuş: her basamağın önü tek tek taş, içi arnavut kaldırımı; ortada düz taş yürüyüş yolu"""
    g = (z0 - z1) / n; d = y1 / n; m = (x0 + x1) / 2
    for i in range(n):
        a, b = z0 - i * g, z0 - (i + 1) * g; y = (i + 1) * d; c, L = cephe((x0, a), (x1, a), y); sira(S, 'andezit', c, 0, L, -d - .06, 0, .02, -.34, (.7, 1.25), d + .06, .018, .004, .13, ('arka',), ('alt',), ustac=True, uclar=True)
        for u, v in ((x0, m - .62), (m + .62, x1)): duzlem(S, mal, yatay([0, y - .005, 0]), box(u, -(a - .33), v, -b), 0, .5, uv=S.r.random(2) * 5, ton=float(rr(S, g=.06)))
        doseme(S, m - .62, m + .62, b - .0, a - .34, y, (.5, .9), .31, 'andezit', yon='x', ton=.12); S.engel(yatay([0, 0, 0]), (x0, -a, y - .8), (x1, -b, y))
# ---- Galata Kulesi ----
def yonC(o, r, f, y=0.): n = np.array([np.sin(f), 0, np.cos(f)]); return Cerceve(np.asarray(o, float) + n * r + [0, y, 0], np.cross(YUK, n), YUK, n)
def halkaOrgu(S, mal, o, r, y0, y1, yuk=.36, gen=.62, atla=(), d=.02, pah=.014):
    """yuvarlak gövdeyi tek tek yontulmuş taşlarla örer. atla: (açı, yarım açı, tepe) boş bırakılacak yerler"""
    m = max(1, int(round((y1 - y0) / yuk))); H = np.linspace(y0, y1, m + 1)
    for j in range(m):
        k = int(round(2 * np.pi * r / gen)); w = S.r.uniform(.72, 1.28, k); F = np.r_[0, np.cumsum(w)] / w.sum() * 2 * np.pi + S.r.uniform(0, 6)
        for a, b in zip(F[:-1], F[1:]):
            f = (a + b) / 2
            if any(abs((f - q + np.pi) % (2 * np.pi) - np.pi) < u and H[j] < t for q, u, t in atla): continue
            l = np.tan((b - a) / 2) * r; kutu(S, mal, yonC(o, r * np.cos((b - a) / 4), f), -l, l, H[j], H[j + 1], -.18, d + S.r.uniform(-.008, .008), pah, ('arka',), ton=float(rr(S, g=.13)), yog=.7)
def pencereKat(S, o, r, y0, y1, n, w, h, hh, mal='kule', trim='kulesove', der=.45, f0=0.):
    """dairesel kat: n yüzde derin yarım daire kemerli uzun pencere"""
    b = 2 * r * np.tan(np.pi / n); e = Kemer(w, w / 2)
    for i in range(n):
        k = yonC(o, r, f0 + i * 2 * np.pi / n); p = e.aciklik(0, y0 + h, y0 + h + hh - w / 2, 8); duzlem(S, mal, k, box(-b / 2, y0, b / 2, y1).difference(p), 0, .8, uv=S.r.random(2) * 4); q = cevre_(p); pervaz(S, trim, k, q, 0, -der); duzlem(S, 'cam', k, p, -der + .03, 0, yog=.3)
        kemerTasi(S, k, e, 0, y0 + h + hh - w / 2, .20, .05, -.03, gen=.20, mal=trim); [kutu(S, trim, k, x - .11, x + .11, y0 + h, y0 + h + hh - w / 2, -.03, .05, .012, ('arka',)) for x in (-w / 2 - .11, w / 2 + .11)]; kutu(S, trim, k, -w / 2 - .26, w / 2 + .26, y0 + h - .16, y0 + h, -der, .11, .016, ('arka',))
        dograma(S, k, -w / 2 + .01, w / 2 - .01, y0 + h, y0 + h + hh, -der + .09, 'kapi', yatay=(.28, .55), cam=None)
def kitabeYazi(S, k, h, d):
    """altın çerçeve ve kıvrımlı kabartma süs (gerçek bir yazı değil)"""
    [boru(S, 'altin', k.nok([(a, b, d), (e, f, d)]), .012, 5, yog=.2) for a, b, e, f in ((-1.02, h + .05, 1.02, h + .05), (-1.02, h + .48, 1.02, h + .48), (-1.02, h + .05, -1.02, h + .48), (1.02, h + .05, 1.02, h + .48), (0, h + .05, 0, h + .48))]
    for s0 in (-.94, .08):
        for i in range(5): x = s0 + i * .175; t = np.linspace(0, 1, 9); g = S.r.uniform(.6, 1.2, 3); boru(S, 'altin', k.nok(np.c_[x + .15 * t * g[0], h + .15 + .12 * np.sin(t * np.pi * 1.5 * g[1]) + .10 * t * (i % 2), np.full(9, d)]), .010, 5, yog=.1); boru(S, 'altin', k.nok([(x + .05, h + .16, d), (x + .06, h + .38 * g[2] ** .3, d)]), .009, 5, yog=.1)
def galata(S, x, z, y, r=4.6, kapi_f=-np.pi / 2):
    """Galata Kulesi: yığma taş gövde, iki kalın silme, kemerli pencere halkaları, siyah korkuluklu balkon, dik kurşun külah"""
    o = np.array([x, y, z], float); kw = .16
    torna(S, 'andezit', [(r + .42, -.4), (r + .42, .42), (r + .36, .50), (r + .20, .56)], o, 64, sert=30); halkaOrgu(S, 'kuletas', o, r + .16, .55, 1.5, .42, .8, [(kapi_f, .27, 5.)], .06); halkaOrgu(S, 'kuletas', o, r, 1.5, 6.3, .34, .62, [(kapi_f, .27, 4.9)]); torna(S, 'harc', [(r - .04, .4), (r - .04, 6.3)], o, 64)
    torna(S, 'kule', [(r, 6.3), (r - .06, 12.6)], o, 64); torna(S, 'kulesove', [(r - .06, 12.6), (r + .10, 12.66), (r + .14, 12.9), (r + .34, 13.05), (r + .34, 13.32), (r + .2, 13.42), (r - .08, 13.5)], o, 64, sert=30); torna(S, 'kule', [(r - .08, 13.5), (r - .12, 18.6)], o, 64)
    for h, n, f0 in ((7.6, 5, .3), (10.2, 6, .8), (15.4, 8, .39)): # gövdedeki derin mazgal pencereler
        for i in range(n): k = yonC(o, r - .05, f0 + i * 2 * np.pi / n); w = .62; e = Kemer(w, w / 2); duzlem(S, 'karanlik', k, e.aciklik(0, h, h + 1.15, 7), .045, 0, yog=.2); kemerTasi(S, k, e, 0, h + 1.15, .22, .10, -.2, gen=.2, mal='kulesove'); [kutu(S, 'kulesove', k, *sorted((q * w / 2, q * (w / 2 + (.22 if j % 2 else .34)))), h + j * .23, h + (j + 1) * .23, -.2, .10, .012, ('arka',), ton=float(rr(S))) for q in (-1, 1) for j in range(5)]; kutu(S, 'kulesove', k, -.55, .55, h - .16, h, -.2, .16, .016, ('arka',))
    torna(S, 'kulesove', [(r - .12, 18.6), (r + .06, 18.68), (r + .10, 18.95), (r + .36, 19.15), (r + .36, 19.45), (r + .22, 19.55), (r - .3, 19.62)], o, 64, sert=30); pencereKat(S, o, r - .08, 19.55, 23.6, 16, .92, .55, 2.75); torna(S, 'kulesove', [(r - .1, 23.55), (r + .08, 23.62), (r + .12, 23.9), (r + .42, 24.12), (r + .50, 24.4)], o, 64, sert=30)
    for i in range(48): f = i * np.pi / 24; k = yonC(o, r, f); prizma(S, 'kulesove', Cerceve(k.o, k.n, YUK), [(0, 23.75), (.16, 23.8), (.62, 24.2), (.86, 24.4), (0, 24.4)], .09, -.09, .01, arka=True, yog=.4)
    R1 = r + .98; torna(S, 'kulesove', [(r - .2, 24.4), (R1, 24.4), (R1 + .04, 24.46), (R1 + .04, 24.60), (R1 - .02, 24.66), (r - 1.2, 24.66)], o, 72, sert=30); f = np.linspace(0, 2 * np.pi, 73)[:-1]
    for h, q in ((25.72, .032), (25.55, .012), (24.80, .014)): boru(S, 'korkuluk', o + np.c_[np.sin(f) * (R1 - .10), np.full(72, h), np.cos(f) * (R1 - .10)], q, 7, True, yog=.3)
    for i in range(200): g = i * 2 * np.pi / 200; u = o + np.array([np.sin(g) * (R1 - .10), 0, np.cos(g) * (R1 - .10)]); boru(S, 'korkuluk', [u + [0, 24.66, 0], u + [0, 25.72, 0]], .026 if i % 10 == 0 else .010, 5, uc=False, yog=.15)
    r2 = r - .62; pencereKat(S, o, r2, 24.64, 28.0, 16, .84, .35, 2.45, der=.35, f0=np.pi / 16); torna(S, 'kulesove', [(r2 + .02, 27.95), (r2 + .12, 28.05), (r2 + .14, 28.25), (r2 + .44, 28.5), (r2 + .44, 28.72), (r2 + .2, 28.78)], o, 64, sert=30)
    H0, H1 = 28.74, 39.2; R3 = r2 + .62; torna(S, 'kursun', [(R3 - .3, H0 - .02), (R3, H0), (R3 + .01, H0 + .10), (R3 - .32, H0 + .62), (.20, H1), (.10, H1 + .25)], o, 56, sert=25)
    for i in range(28): g = i * np.pi / 14; q = np.array([np.sin(g), 0, np.cos(g)]); boru(S, 'kursun', [o + q * (R3 + .02) + [0, H0 + .10, 0], o + q * (R3 - .30) + [0, H0 + .63, 0], o + q * .22 + [0, H1 - .05, 0]], .035, 6, uc=False, yog=.3)
    for i in range(4): # külahtaki küçük çatı pencereleri
        k = yonC(o, 0, np.pi / 4 + i * np.pi / 2, H0 + 2.0); u = (R3 - .32) * (1 - 1.4 / (H1 - H0 - .6)); kutu(S, 'kursun', k, -.42, .42, 0, 1.0, u - 1.0, u + .12, .02, ('arka', 'alt')); duzlem(S, 'cam', k, box(-.28, .15, .28, .9), u + .125, 0, yog=.2); prizma(S, 'kursun', k, [(-.55, .98), (.55, .98), (0, 1.55)], u + .2, u - 1.2, .02)
    torna(S, 'altin', [(.10, H1 + .1), (.12, H1 + .5), (.34, H1 + .75), (.40, H1 + 1.0), (.28, H1 + 1.3), (.09, H1 + 1.42), (.22, H1 + 1.65), (.24, H1 + 1.8), (.08, H1 + 2.0), (.04, H1 + 3.4), (0, H1 + 3.5)], o, 16)
    # kapı: mermer söve, kitabe, basamaklar
    k = yonC(o, r + .62, kapi_f); K = Kemer(1.5, .75); h = .86; torna(S, 'karanlik', [(.1, 0), (.1, .1)], o, 6, yog=.02); [kutu(S, 'mermerb', k, e * 1.02 - .27, e * 1.02 + .27, 0, h + 3.55, -1.0, .24, .02, ('arka',)) for e in (-1, 1)]; prizma(S, 'mermerb', k, cevre_(box(-.76, h + 2.05, .76, h + 3.55).difference(K.dilim(0, h + 2.05, 10)))[:-1], .16, -.9, .012); kutu(S, 'mermerb', k, -1.45, 1.45, h + 3.55, h + 3.78, -1.1, .36, .03, ('arka',)); kutu(S, 'mermerb', k, -1.25, 1.25, h + 3.78, h + 4.55, -1.0, .18, .02, ('arka',)); kutu(S, 'kitabe', k, -1.08, 1.08, h + 3.90, h + 4.43, .18, .20, .01, ('arka',)); kitabeYazi(S, k, h + 3.90, .203); supur(S, 'mermerb', ALIN, k.nok([(-1.32, h + 4.55, .12), (1.32, h + 4.55, .12)]), k.n, YUK)
    kemerTasi(S, k, K, 0, h + 2.05, .30, .22, -.1, gen=.24, iki='bazalt'); duzlem(S, 'karanlik', k, box(-.8, h, .8, h + 2.9), -.42, 0, yog=.1); kanatPano(S, k, -.75, -.005, h, h + 2.05, -.30, 'kapi'); kanatPano(S, k, .005, .75, h, h + 2.05, -.30, 'kapi'); kutu(S, 'kapi', k, -.75, .75, h + 2.02, h + 2.14, -.36, -.26, .01, ('arka',), don=True); duzlem(S, 'cam', k, K.dilim(0, h + 2.05, 10), -.34, 0, yog=.2)
    for i in range(5): g = .34 * (5 - i) + .25; kutu(S, 'mermerb', k, -1.35 - .28 * (4 - i), 1.35 + .28 * (4 - i), -.3, h / 5 * (i + 1), -.6, g, .018, ('arka', 'alt'), ton=float(rr(S))); S.engel(k, (-1.35 - .28 * (4 - i), -.3, -.6), (1.35 + .28 * (4 - i), h / 5 * (i + 1), g))
    S.donel(o, [(r + .40, -.4), (r + .22, 1.4)], n=16); S.donel(o, [(r + .02, 1.4), (r, 24.4)], n=16); S.donel(o, [(R3, 24.4), (R3, H0), (.2, H1)], n=12)
