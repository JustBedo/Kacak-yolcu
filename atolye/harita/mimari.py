# Taş mimari parçaları: kemer, ayak, duvar açıklıkları, pencere, kapı, dükkan, silme, merdiven, tonoz, sütun
from geo import *
from shapely.geometry import box, LineString
from shapely.ops import unary_union
from shapely import affinity
def cg(p): return Polygon(p)
class Kemer:
    """w açıklık, r yükseklik. r > w/2: sivri (iki merkezli), r = w/2: yarım daire, r < w/2: basık"""
    def __init__(k, w, r):
        k.w, k.r = w, r
        if r >= w / 2 - 1e-9: k.c = (r * r - w * w / 4) / w; k.e = 0.; k.R = w / 2 + k.c; k.f0 = 0.; k.f1 = np.arctan2(r, k.c)
        else: k.c = 0.; k.R = (w * w / 4 + r * r) / (2 * r); k.e = k.R - r; k.f0 = np.arcsin(k.e / k.R); k.f1 = np.pi / 2
    def nok(k, f, t=0.): f = np.asarray(f, float); return np.stack([-k.c + (k.R + t) * np.cos(f), -k.e + (k.R + t) * np.sin(f)], -1)
    def tepe(k, t=0.): return np.arccos(np.clip(k.c / (k.R + t), -1, 1))
    def egri(k, n=8, t=0.): """soldan sağa bütün eğri"""; a = k.nok(np.linspace(k.f0, k.tepe(t), n + 1), t); return np.r_[a * [-1, 1], a[::-1][1:]]
    def boy(k): return 2 * k.R * (k.f1 - k.f0)
    def aciklik(k, s, h0, hs, n=8, t=0.): """zeminden kemer içine kadar açıklık çokgeni"""; e = k.egri(n, t) + [s, hs]; return Polygon(np.r_[[[s - k.w / 2 - t, h0]], e, [[s + k.w / 2 + t, h0]]][::-1])
    def dilim(k, s, h, n=8, t=0.): e = k.egri(n, t) + [s, h]; return Polygon(e[::-1])
    def taslar(k, gen=.30, t=.32, anahtar=1.25, m=3):
        """kilit taşı ortada olacak şekilde taş çokgenleri: (iç kenar sayısı, noktalar)"""
        L = k.R * (k.f1 - k.f0); ka = gen * anahtar / 2 / k.R; n = max(1, int(round((L - ka * k.R) / gen))); F = np.linspace(k.f0, k.f1 - ka, n + 1); T = []
        for a, b in zip(F[:-1], F[1:]): f = np.linspace(a, b, m); p = np.r_[k.nok(f), k.nok(f[::-1], t)]; T.append((m - 1, p)); T.append((m - 1, (p * [-1, 1])[list(range(m - 1, -1, -1)) + list(range(2 * m - 1, m - 1, -1))]))
        f = np.linspace(F[-1], k.f1, m); g = np.linspace(F[-1], k.tepe(t), m); a = k.nok(f); b = k.nok(g, t); T.append((2 * m - 2, np.r_[a, (a * [-1, 1])[::-1][1:], b * [-1, 1], b[::-1][1:]])); return T
def pervaz(S, mal, c, yol, d1, d0, sert=35, uv=None, ters=False, **q):
    """(s,h) çizgisi boyunca d1'den d0'a yan yüz; yüz çizginin soluna bakar"""
    p = np.asarray(yol, float); e = np.diff(p, axis=0); w = np.linalg.norm(e, axis=1); ok = w > 1e-7; p = p[np.r_[True, ok]]; e = e[ok]; w = w[ok]; m = np.c_[-e[:, 1], e[:, 0]] / w[:, None] * (-1 if ters else 1); n = len(e); cs = np.cos(np.radians(sert)); u = np.r_[0, np.cumsum(w)]; uv = S.r.random(2) * 3 if uv is None else np.asarray(uv, float); n0, n1 = m.copy(), m.copy()
    for i in range(1, n):
        if m[i] @ m[i - 1] > cs: x = birim(m[i] + m[i - 1]); n0[i] = x; n1[i - 1] = x
    D = abs(d1 - d0); P = np.stack([np.c_[p[:-1], np.full(n, d1)], np.c_[p[1:], np.full(n, d1)], np.c_[p[1:], np.full(n, d0)], np.c_[p[:-1], np.full(n, d0)]], 1); N = np.stack([n0, n1, n1, n0], 1); N = np.concatenate([N, np.zeros((n, 4, 1))], 2); X = np.stack([np.c_[u[:-1], np.zeros(n)], np.c_[u[1:], np.zeros(n)], np.c_[u[1:], np.full(n, D)], np.c_[u[:-1], np.full(n, D)]], 1); P3 = c.nok(P.reshape(-1, 3)); N3 = c.yon(N.reshape(-1, 3)); t = np.array([[0, 1, 2], [0, 2, 3]]); y = np.cross(P3[1] - P3[0], P3[2] - P3[0]) @ N3[0]; t = t if y > 0 else t[:, ::-1]
    S.ekle(mal, P3, N3, X.reshape(-1, 2) + uv, (t[None] + np.arange(n)[:, None, None] * 4).reshape(-1, 3), X.reshape(-1, 2), **q)
def kemerTasi(S, c, K, s, h, t=.32, d1=.03, d0=-.5, duvar=0., gen=.30, arka=None, mal='tas', pah=.009, oyna=.004, ton=.10, iki=None):
    """iki: almaşık taşların malzemesi. kemer halkası; d1 ön yüz, d0 derinlik, duvar: duvar yüzünün yeri; arka: arka yüzün yeri (iki yandan görünüyorsa)"""
    N_ = K.taslar(gen, t); mal_ = mal
    for i_, (m, p) in enumerate(N_):
        mal = iki if iki and ((len(N_) - 1) // 2 - i_ // 2) % 2 else mal_; n = len(p); j = S.r.uniform(-oyna, oyna); der = [None] * m + [0] + [d1 + j - duvar + .01] * (n - m - 2) + [0]; to = np.clip(.5 + S.r.normal(0, ton), .1, .9); uv = S.r.random(2) * 3; prizma(S, mal, c, p + [s, h], d1 + j, d0 if arka is None else arka, pah, der, uv=uv, ton=to)
        if arka is not None: q = (p * [-1, 1])[::-1]; c2 = c.ters(0, arka); prizma(S, mal, c2, q + [-s, h], .03 + j, 0, pah, [0] * (n - 1) + [0], uv=uv + 1, ton=to)
def sira(S, mal, c, s0, s1, h0, h1, d1, d0=-.3, boy=(.45, .85), yuk=.33, pah=.009, oyna=.004, ton=.10, yok=('arka',), gizli=('ust', 'alt'), kaydir=True, ustac=False, uclar=False, don=0., **q):
    """dikdörtgen bölgeyi sıra sıra kesme taş bloklarla örer. uclar: baştaki ve sondaki blokların yanları görünür"""
    n = max(1, int(round((h1 - h0) / yuk))); H = np.linspace(h0, h1, n + 1); lo, hi, L = [], [], s1 - s0
    for i in range(n):
        x = [s0]
        while x[-1] < s1 - 1e-6:
            b = S.r.uniform(*boy); y = x[-1] + b
            if s1 - y < boy[0] * .8: y = s1
            x.append(y)
        for a, b in zip(x[:-1], x[1:]): j = S.r.uniform(-oyna, oyna); lo.append([a, H[i], d0]); hi.append([b, H[i + 1], d1 + j])
    if not lo: return
    y = tuple(yok); g = tuple(gizli) if ustac is False else tuple(a for a in gizli if a != 'ust'); kutular(S, mal, c, lo, hi, pah, y, ton=np.clip(.5 + S.r.normal(0, ton, len(lo)), .08, .92), gizli=g + (() if uclar else ('sag', 'sol')), **q)
def tasOrgu(S, mal, c, p, d=0., yuk=.32, boy=(.40, .86), pah=.007, oyna=.0035, ton=.10, h0=None, kir=0., **q):
    """çokgen bölgeyi tek tek taşlarla örer: her taş ayrı ton ve doku yeri alır, açıklıklara göre kesilir; bütün duvar tek ışık haritası parçasıdır"""
    r = S.r; x0, y0, x1, y1 = p.bounds; h0 = y0 if h0 is None else h0; n = max(1, int(round((y1 - y0) / yuk))); yk = (y1 - y0) / n; lo, hi, pr = [], [], []; shapely.prepare(p)
    for i in range(n):
        a, b = y0 + i * yk, y0 + (i + 1) * yk; X = [x0]; f = 1 if i % 2 else .55
        while X[-1] < x1 - 1e-6:
            e = X[-1] + r.uniform(*boy) * (f if len(X) == 1 else 1)
            if x1 - e < boy[0] * .7: e = x1
            X.append(e)
        X = np.array(X); K = shapely.box(X[:-1], a, X[1:], b); ic = shapely.covers(p, K); ke = ~ic & shapely.intersects(p, K)
        for j in np.flatnonzero(ic): lo.append([X[j], a, d - .05]); hi.append([X[j + 1], b, d])
        for w in shapely.intersection(p, K[ke]):
            for g in getattr(w, 'geoms', [w]):
                if g.geom_type == 'Polygon' and g.area > .002: g = shapely.simplify(shapely.geometry.polygon.orient(g), .004); e = np.asarray(g.exterior.coords)[:-1]; pr.append(e)
    S.tekBasla(); tt = lambda m: np.clip(.5 + r.normal(0, ton, m), .06, .94)
    if lo: lo, hi = np.array(lo), np.array(hi); hi[:, 2] += r.uniform(-oyna, oyna, len(hi)); kutular(S, mal, c, lo, hi, pah, ('arka',), ton=tt(len(lo)), gizli=('ust', 'alt', 'sag', 'sol'), kir=kir, **q)
    for e in pr:
        kn = np.linalg.norm(np.roll(e, -1, 0) - e, axis=1)
        if len(e) >= 3: prizma(S, mal, c, e, d + r.uniform(-oyna, oyna), d - .05, min(pah, kn.min() * .3), [0] * len(e), uv=r.random(2) * 3, ton=float(tt(1)[0]), kir=kir)
    S.tekBit()
def derz(S, c, p, d=-.014, uc=None):
    """taşların arkasındaki harç; uc=(L, H): duvar uçlarında köşe boşluğunu kapatmak için biraz taşar"""
    if uc: p = unary_union([p, box(-.03, 0, .02, uc[1]).union(box(uc[0] - .02, 0, uc[0] + .03, uc[1])).intersection(affinity.scale(p, 1.2, 1))])
    duzlem(S, 'harc', c, p, d, 2.5, yog=.12)
def ayak(S, x, z, w, d, y0, y1, a=(1, 0, 0), mal='tas', yuk=.36, pah=.014, oyna=.003, taban=True, baslik=True, engel=True, tas='tas'):
    """dikdörtgen kesitli taş ayak: taban, sıra sıra bloklar, başlık silmesi. (x,z) merkez, w eksen boyunca, d ona dik"""
    a = birim(a); c = Cerceve([x, y0, z], a); H = y1 - y0; tb = .34 if taban else 0; bs = .24 if baslik else 0
    if taban: kutu(S, mal, c, -w / 2 - .055, w / 2 + .055, 0, tb - .06, -d / 2 - .055, d / 2 + .055, .012, ('alt',)); halka(S, mal, c, w, d, tb - .06, [(.055, 0), (.05, .02), (.02, .045), (0, .06)])
    n = max(1, int(round((H - tb - bs) / yuk))); h = np.linspace(tb, H - bs, n + 1); lo, hi = [], []
    for i in range(n):
        j = S.r.uniform(-oyna, oyna, 4)
        if i % 2 == 0 or w < .62: lo.append([-w / 2 + j[0], h[i], -d / 2 + j[1]]); hi.append([w / 2 + j[2], h[i + 1], d / 2 + j[3]])
        else: q = S.r.choice([-1, 1]) * w * .12; lo += [[-w / 2 + j[0], h[i], -d / 2 + j[1]], [q, h[i], -d / 2 + j[2]]]; hi += [[q, h[i + 1], d / 2 + j[3]], [w / 2 + j[0], h[i + 1], d / 2 + j[1]]]
    kutular(S, mal, c, lo, hi, pah, (), ton=np.clip(.5 + S.r.normal(0, .10, len(lo)), .08, .92), gizli=('ust', 'alt'))
    if baslik: halka(S, tas, c, w, d, H - bs, [(0, 0), (.018, 0), (.022, .03), (.006, .045), (.012, .07), (.05, .115), (.085, .14), (.085, .22), (.075, .24)]); g = .075; kutu(S, tas, c, -w / 2 - g, w / 2 + g, H - .02, H, -d / 2 - g, d / 2 + g, .002, ('alt', 'on', 'arka', 'sag', 'sol'))
    if engel: S.engel(c, (-w / 2 - .03, 0, -d / 2 - .03), (w / 2 + .03, H, d / 2 + .03))
def halka(S, mal, c, w, d, h, pr, **q):
    """dikdörtgen gövdenin çevresini dolanan silme"""
    k = np.array([(-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2), (-w / 2, -d / 2)]); supur(S, mal, pr, c.nok(np.c_[k[:, 0], np.full(4, h), k[:, 1]]), [c.n, c.a, -c.n, -c.a], c.b, True, **q)
class Duvar:
    def __init__(k, S, p0, p1, y0, y1, mal='kesme', kal=.5, kafes_=.7, uv=None, engel=True, arka=False, ton=None, iki=0., tas=None): k.ort_ = []; k.tas = tas; k.S = S; k.c, k.L = cephe(p0, p1, y0); k.H = y1 - y0; k.y0 = y0; k.mal = mal; k.kal = kal; k.g = kafes_; k.uv = S.r.random(2) * 9 if uv is None else uv; k.engel = engel; k.arka = arka; k.ac_ = []; k.p = box(0, 0, k.L, k.H); k.ton = S.ton + S.r.uniform(-.06, .06) if ton is None else ton; k.iki = iki
    def ac(k, p, der=.25, mal=None, dip=None, dipton=None, perv=True, gecit=None, ark=None):
        """açıklık. der: iç derinlik, dip: arka yüzün malzemesi, perv: yan yüz çizilsin mi, gecit: insan da geçer mi, ark: (kapayan yüzün malzemesi, derinliği) mermi için"""
        p = shapely.geometry.polygon.orient(p); k.ac_.append((p, der, der >= .3 and ark is None and dip is None if gecit is None else gecit, ark or (k.mal, der))); k.S.delik.append((k.c.o, k.c.a, k.c.n, np.asarray(p.exterior.coords))); q = np.asarray(p.exterior.coords)
        if der > .33: a0, _, a1, _ = p.bounds; o_ = k.c.nok([(a0 - .06, 0, .1), (a1 + .06, 0, .1), (a1 + .06, 0, -der - .06), (a0 - .06, 0, -der - .06)]); k.S.oyuk.append(Polygon(o_[:, [0, 2]])) # derin oyuk gölge gövdesinden çıkarılır
        if perv:
            i = [j for j in range(len(q) - 1) if not (abs(q[j, 1]) < 1e-6 and abs(q[j + 1, 1]) < 1e-6)]; b = [i[0]]; y = []
            for j in i[1:]:
                if j != b[-1] + 1: y.append(b); b = []
                b.append(j)
            y.append(b)
            if len(y) > 1 and y[0][0] == 0 and y[-1][-1] == len(q) - 2: y[0] = y.pop() + y[0]
            for b in y: pervaz(k.S, mal or k.mal, k.c, np.r_[q[b], q[[b[-1] + 1]]], 0, -der, ton=k.ton)
        if dip: duzlem(k.S, dip, k.c, p, -der, k.g, uv=k.S.r.random(2) * 5, ton=dipton)
    def ort(k, p): k.ort_.append(p); return p # taş örgünün altına girmeyeceği (süslemeyle örtülü) bölge
    def bitir(k):
        S = k.S; b = unary_union([a[0] for a in k.ac_]) if k.ac_ else Polygon(); p = k.p.difference(b); o = (0, -(k.y0 % k.g))
        if k.tas is not None: tasOrgu(S, k.mal, k.c, p.difference(unary_union(k.ort_)) if k.ort_ else p, **k.tas); derz(S, k.c, p, uc=(k.L, k.H))
        else: duzlem(S, k.mal, k.c, p, 0, k.g, uv=k.uv, o=o, ton=k.ton, iki=k.iki)
        if k.arka: q = affinity.scale(p, -1, 1, origin=(k.L / 2, 0)); (tasOrgu(S, k.mal, k.c.ters(k.L, -k.kal), q, **k.tas), derz(S, k.c.ters(k.L, -k.kal), q, uc=(k.L, k.H))) if k.tas is not None else duzlem(S, k.mal, k.c.ters(k.L, -k.kal), q, 0, k.g, uv=k.uv + 3, o=o, ton=k.ton)
        for dn in (k.c.kay(0, 0, -min(.06, k.kal / 2)),): duzlem(S, 'golge', dn, p, 0, 50., yog=.02) # duvarın kendisi gölge düşürür: dipten güneş sızmaz
        if k.engel:
            nis = [a for a in k.ac_ if not a[2] and a[3][1] >= .06]; k.govde('y:' if nis else '', [(shapely.simplify(a[0], .03), a[1]) for a in k.ac_ if a[2]]) # yürürken girintilere takılınmaz
            if nis: # mermi girintinin dibini görür
                k.govde('m:', [(shapely.simplify(a[0], .03), a[1] if a[2] else a[3][1]) for a in k.ac_ if a[2] or a[3][1] >= .06])
                for p, _, _, (m, d) in nis:
                    for v in disbukey(shapely.simplify(p, .03).buffer(.01, join_style=2)): [S.kati.append(('m:' + m_, np.concatenate([k.c.nok(np.c_[v, np.full(len(v), -e)]) for e in de]))) for m_, de in ((m, (d - .004, d + .04)),) + (((k.mal, (d, d + .2)),) if d + .04 > k.kal else ())]
        return k
    def govde(k, on, L):
        """duvarın dolu kısmı, derinlik derinlik dışbükey parçalar. L: (açıklık, derinlik)"""
        kal = max([k.kal] + [d for _, d in L if d < 2.5]); D = sorted({min(d, kal) for _, d in L}); s0 = 0.
        for s1 in D + ([kal] if not D or D[-1] < kal - 1e-6 else []):
            q = k.p.difference(unary_union([p for p, d in L if d >= s1 - 1e-6]))
            for w in getattr(q, 'geoms', [q]):
                if w.geom_type == 'Polygon' and w.area > 1e-4: [k.S.kati.append((on + k.mal, np.concatenate([k.c.nok(np.c_[v, np.full(len(v), -d)]) for d in (s0, s1)]))) for v in disbukey(w)]
            s0 = s1
# ---- silmeler ----
SILME = {
    'ince': [(0, 0), (.03, .012), (.045, .035), (.045, .075), (.03, .09), (0, .1)],
    'kat': [(0, 0), (.02, 0), (.028, .03), (.012, .045), (.02, .075), (.07, .11), (.095, .115), (.095, .165), (.08, .18), (0, .2)],
    'sacak': [(0, 0), (.025, 0), (.03, .04), (.015, .055), (.03, .1), (.09, .16), (.13, .18), (.13, .22), (.15, .235), (.21, .30), (.235, .31), (.235, .38), (.22, .40), (0, .43)],
    'supurgelik': [(.06, 0), (.06, .30), (.045, .33), (.02, .35), (.012, .38), (0, .39)]}
def silme(S, noktalar, y, pr='kat', mal='tas', ara=1.1, kapali=False, **q):
    """(x,z) noktalarından geçen yatay silme; dışı yürüyüş yönünün sağ eli (cephe ile aynı)"""
    P = np.array([[x, y, z] for x, z in noktalar], float); e = np.diff(np.r_[P, P[:1]] if kapali else P, axis=0); supur(S, mal, SILME.get(pr, pr) if isinstance(pr, str) else pr, P, np.cross(birim(e), YUK), YUK, kapali, ara=ara, **q)
def harpusta(S, p0, p1, y, gen=.34, yuk=.09, boy=(.6, 1.05), d=0., mal='tas', dis=.05):
    """duvar üstü kapak taşları (iki yana eğimli değil, düz)"""
    c, L = cephe(p0, p1, y); sira(S, mal, c, 0, L, 0, yuk, d + dis, d - gen, boy, yuk, .012, .006, .09, (), (), ustac=True, uclar=True)
def kose(S, x, z, a, y0, y1, uz=.56, ki=.34, yuk=.32, d=.012, mal='tas'):
    """bina köşesine almaşık uzun-kısa bloklar. a: köşeden sağa giden cephenin yönü (x,z); öbür cephe ona dik, solda"""
    c = Cerceve([x, y0, z], [a[0], 0, a[1]]); n = max(1, int(round((y1 - y0) / yuk))); H = np.linspace(0, y1 - y0, n + 1); lo, hi = [], []
    for i in range(n): u, w = (uz, ki) if i % 2 == 0 else (ki, uz); j = S.r.uniform(-.003, .003, 2); lo.append([-d + j[0], H[i], -w]); hi.append([u, H[i + 1], d + j[1]])
    kutular(S, mal, c, lo, hi, .009, ('arka',), ton=np.clip(.5 + S.r.normal(0, .1, n), .08, .92), gizli=('ust', 'alt'))
def yildiz(n, r1, r2, o=(0, 0), don=0.): f = np.arange(2 * n) * np.pi / n + don; r = np.where(np.arange(2 * n) % 2 == 0, r1, r2); return np.c_[np.cos(f) * r + o[0], np.sin(f) * r + o[1]]
def cember(n, r, o=(0, 0), don=0.): f = np.arange(n) * 2 * np.pi / n + don; return np.c_[np.cos(f) * r + o[0], np.sin(f) * r + o[1]]
def rozet(S, c, s, h, r, d=0., mal='tas'):
    """taş oyma rozet: iç içe halka, sekiz köşeli yıldız ve göbek"""
    o = c.nok([s, h, d]); torna(S, mal, [(r, 0), (r, .02), (r * .93, .034), (r * .82, .034), (r * .76, .018), (r * .76, .004)], o, 28, eksen=c.n); prizma(S, mal, c, yildiz(8, r * .72, r * .46, (s, h)), d + .030, d, .008); torna(S, mal, [(r * .26, .028), (r * .24, .044), (r * .12, .056), (0, .058)], o, 16, eksen=c.n)
# ---- ahşap ve demir parçalar ----
def demirKafes(S, c, a, b, h0, h1, d, r=.008, sx=.13, sy=.16, mal='demir', dugum=True):
    nx = max(2, int(round((b - a) / sx))); ny = max(2, int(round((h1 - h0) / sy))); X = np.linspace(a, b, nx + 1)[1:-1]; Y = np.linspace(h0, h1, ny + 1)[1:-1]
    for x in X: boru(S, mal, c.nok([(x, h0 - .02, d), (x, h1 + .02, d)]), r, 6, uc=False, yog=.4)
    for y in Y: boru(S, mal, c.nok([(a - .02, y, d + r), (b + .02, y, d + r)]), r, 6, uc=False, yog=.4)
    if dugum: g = np.array([(x, y) for x in X for y in Y]); e = r * 1.9; kutular(S, mal, c, np.c_[g - e, np.full(len(g), d - e * .4)], np.c_[g + e, np.full(len(g), d + e * 1.5)], .004, ('arka',), yog=.3)
DAMAR = {'mavi': ('satir', 1.0, (.112, .28, .449, .614, .778, .943)), 'yesil': ('satir', 1.5, (.157, .334, .541, .745, .95)), 'ahsap2': ('satir', 1.0, (.066, .219, .342, .49, .644, .801, .921)), 'tahta': ('sutun', 2.0, (.06, .167, .279, .393, .503, .615, .729, .841, .95)), 'kapi': ('sutun', 2.0, (0., .196, .397, .596, .802, .998))}
def tahtalar(S, mal, c, a, b, h0, h1, d1, kal=.03, gen=.14, pah=.003, dik=True, bosluk=.002, yok=('arka',), oyna=.002, ton=.09, don=None, **q):
    """yan yana tahtalar (dik ya da yatık); damar tahta boyunca gider"""
    L = (b - a) if dik else (h1 - h0); n = max(1, int(round(L / gen))); X = np.linspace(a if dik else h0, b if dik else h1, n + 1); lo, hi = [], []
    for x, y in zip(X[:-1], X[1:]): j = S.r.uniform(-oyna, oyna); lo.append([x + bosluk, h0, d1 - kal] if dik else [a, x + bosluk, d1 - kal]); hi.append([y - bosluk, h1, d1 + j] if dik else [b, y - bosluk, d1 + j])
    if mal in DAMAR: tur, by, dz = DAMAR[mal]; don = (tur == 'satir') == dik; k = S.r.integers(0, len(dz) - 1, n); m = (np.array(dz)[k] + np.array(dz)[k + 1]) / 2 * by; o = (np.array(lo) + np.array(hi))[:, 0 if dik else 1] / 2; q['uv'] = np.c_[S.r.random(n) * by, -m - o] if tur == 'satir' else np.c_[m - o, S.r.random(n) * by]
    kutular(S, mal, c, lo, hi, pah, yok, don=(not dik) if don is None else don, ton=np.clip(.5 + S.r.normal(0, ton, n), .1, .9), **q)
def dograma(S, c, a, b, h0, h1, d, mal='mavi', kal=.05, en=.055, orta=1, yatay=(.62,), cam='cam'):
    """pencere doğraması ve camı"""
    lo = [[a, h0, d - kal], [b - en, h0, d - kal], [a + en, h0, d - kal], [a + en, h1 - en, d - kal]]; hi = [[a + en, h1, d], [b, h1, d], [b - en, h0 + en, d], [b - en, h1, d]]; W = (b - a) / (orta + 1)
    for i in range(orta): x = a + W * (i + 1); lo.append([x - en * .5, h0 + en, d - kal]); hi.append([x + en * .5, h1 - en, d - .004])
    for y in yatay: q = h0 + (h1 - h0) * y; lo.append([a + en, q - .016, d - kal]); hi.append([b - en, q + .016, d - .01])
    kutular(S, mal, c, lo, hi, .004, ('arka',), yog=.6)
    if cam: duzlem(S, cam, c, box(a, h0, b, h1), d - kal * .7, 0, yog=.4)
def kepenkKanat(S, c, s, h0, h1, w, d, aci, yon, mal='mavi'):
    """menteşesi (s, d) olan tahta kepenk kanadı. yon +1: menteşe solda, sağa uzanır; aci: duvardan açılma (derece, 0 kapalı, 180 duvara yaslı)"""
    f = np.radians(aci); a = c.a * np.cos(f) * yon + c.n * np.sin(f); k = Cerceve(c.nok([s, 0, d]), a if yon > 0 else -a, c.b); p, q = (0, w) if yon > 0 else (-w, 0); tahtalar(S, mal, k, p + .002, q - .002, h0 + .01, h1 - .01, .014, .028, .12, yok=(), yog=.7)
    for y in (.16, .84): kutu(S, mal, k, p + .03, q - .03, h0 + (h1 - h0) * y - .04, h0 + (h1 - h0) * y + .04, .014, .034, .004, ('arka',), don=True, yog=.5); kutu(S, 'demir', k, p + .0 if yon > 0 else q - w * .8, p + w * .8 if yon > 0 else q, h0 + (h1 - h0) * y - .012, h0 + (h1 - h0) * y + .012, .032, .039, .002, ('arka',), yog=.4)
SOVE = [(.160, -.01), (.160, .030), (.124, .030), (.110, .046), (.045, .046), (.022, .06), (0, .045), (0, -.01)] # sıra önemli: ters dizilirse yüzü duvara bakar
ALIN = [(0, 0), (.025, 0), (.03, .03), (.018, .045), (.045, .075), (.09, .095), (.12, .10), (.12, .135), (.105, .15), (0, .16)]
def pencere(D, s, h, w=.95, hh=1.55, alin=True, parmak=True, kepenk=None, dogr='mavi', friz=True, aci=(172, 168)):
    """oymalı taş çerçeveli pencere: söve, denizlik, friz, taçlı sivri alınlık, demir parmaklık, doğrama, kepenk"""
    S, c = D.S, D.c; a, b = s - w / 2, s + w / 2; D.ac(box(a, h, b, h + hh), .27, ark=('cam', .21)); D.ort(box(a - .15, h - .1, b + .15, h + hh + .15 + (.22 if friz else 0))); supur(S, 'tas', SOVE, c.nok([(a, h, 0), (a, h + hh, 0), (b, h + hh, 0), (b, h, 0)]), [-c.a, c.b, c.a], c.n); kutu(S, 'tas', c, a - .22, b + .22, h - .115, h, -.27, .105, .014, ('arka',)); kutu(S, 'tas', c, a - .18, b + .18, h - .165, h - .115, -.02, .06, .01, ('arka', 'ust')); t = h + hh + .16
    if friz:
        kutu(S, 'tas', c, a - .16, b + .16, t, t + .22, -.02, .032, .006, ('arka',)); supur(S, 'tas', ALIN, c.nok([(a - .19, t + .22, .012), (b + .19, t + .22, .012)]), c.n, c.b)
        for i in np.linspace(a + .02, b - .02, 3): prizma(S, 'tas', c, yildiz(8, .075, .045, (i, t + .11)), .05, .03, .006)
        t += .38
    if alin:
        K = Kemer(w + .16, (w + .16) * .60); D.ac(K.dilim(s, t + .02, 7), .075, 'tas', 'tas'); D.ort(K.dilim(s, t + .02, 6, .15)); kemerTasi(S, c, K, s, t + .02, .17, .03, -.02, gen=.20); kutu(S, 'tas', c, a - .27, b + .27, t - .04, t + .03, -.02, .05, .008, ('arka',)); rozet(S, c, s, t + .02 + K.r * .40, w * .19, -.075)
    if parmak: demirKafes(S, c, a, b, h, h + hh, -.07)
    if dogr: dograma(S, c, a, b, h, h + hh, -.18, dogr)
    if kepenk:
        for y, ac_ in ((1, aci[0]), (-1, aci[1])): kepenkKanat(S, c, a if y > 0 else b, h, h + hh, w / 2, .06, ac_, y, kepenk)
def kapiKanat(S, c, a, b, h0, h1, d, mal='kapi', civi=True, tokmak=0):
    """tahta kapı kanadı: dikey tahtalar, yatay kuşaklar, iri başlı çiviler"""
    tahtalar(S, 'ahsap', c, a, b, h0, h1, d, .05, .15, .004, ton=.10); H = h1 - h0; ky = [h0 + H * f for f in (.09, .5, .91)]
    kutular(S, 'ahsap', c, [[a + .01, y - .06, d - .01] for y in ky], [[b - .01, y + .06, d + .022] for y in ky], .006, ('arka',), don=True, ton=.42)
    if civi: g = [(x, y + e) for y in ky for x in np.arange(a + .06, b - .03, .105) for e in (-.03, .03)]; [torna(S, 'demir', [(.016, 0), (.014, .007), (.007, .012), (0, .013)], c.nok([x, y, d + .02]), 7, eksen=c.n, yog=.3) for x, y in g]
    if tokmak: x = b - .13 if tokmak > 0 else a + .13; o = c.nok([x, h0 + H * .57, d + .012]); torna(S, 'demir', [(.05, 0), (.048, .008), (.02, .014), (.018, .03), (0, .034)], o, 14, eksen=c.n, yog=.4); f = np.linspace(0, 2 * np.pi, 17)[:-1]; boru(S, 'demir', c.nok(np.c_[x + np.sin(f) * .06, h0 + H * .57 - .052 + np.cos(f) * .06, np.full(16, d + .035)]), .008, 6, True, yog=.3)
def kapi(D, s, w=1.2, hs=1.95, r=None, h0=0., t=.34, der=.34, kanat='ahsap', acik=0, basamak=True, tac=False, dip='karanlik'):
    """kemerli taş kapı: almaşık söve blokları, kemer halkası, iki kanatlı ahşap kapı, eşik"""
    S, c = D.S, D.c; K = Kemer(w, r or w * .42); a, b = s - w / 2, s + w / 2; D.ac(K.aciklik(s, h0, hs, 8), der, 'tas', None, ark=('ahsap', der - .06)); n = max(3, int(round((hs - h0) / .33))); H = np.linspace(h0, hs, n + 1); lo, hi = [], []
    for i in range(n): u = t if i % 2 else t * 1.45; j = S.r.uniform(-.004, .004); lo += [[a - u, H[i], 0], [b, H[i], 0]]; hi += [[a, H[i + 1], .03 + j], [b + u, H[i + 1], .03 - j]]; D.ort(box(a - u + .02, H[i] - .001, b + u - .02, H[i + 1] + .001))
    kutular(S, 'tas', c, lo, hi, .009, ('arka',), ton=np.clip(.5 + S.r.normal(0, .1, len(lo)), .1, .9)); kemerTasi(S, c, K, s, hs, t, .03, -.02, gen=.27); D.ort(K.dilim(s, hs, 6, t - .02)); d = -der + .06
    if tac: q = K.egri(10, t + .02) + [s, hs]; supur(S, 'tas', [(0, 0), (0, .06), (.02, .075), (.05, .055), (.08, .05), (.09, .02), (.09, 0)], c.nok(np.c_[q, np.full(len(q), .0)]), c.yon(np.c_[birim(np.c_[-np.diff(q[:, 1]), np.diff(q[:, 0])]), np.zeros(len(q) - 1)]), c.n)
    kutu(S, 'ahsap', c, a, b, hs - .05, hs + .05, d - .05, d + .03, .008, ('arka',), don=True); e = K.egri(8) + [s, hs]; g = Polygon(np.r_[e, [[a, hs]]][::-1] if False else np.r_[e][::-1]); duzlem(S, 'ahsap', c, g.intersection(box(a, hs + .05, b, hs + 9)), d - .01, .5, uvd=np.pi / 2)
    for i in range(1, 6): f = np.pi * i / 6; boru(S, 'demir', c.nok([(s + np.cos(f) * w * .10, hs + .06 + np.sin(f) * K.r * .12, d + .01), (s + np.cos(f) * w * .47, hs + .05 + np.sin(f) * K.r * .92, d + .01)]), .007, 5, uc=False, yog=.3)
    duzlem(S, dip, c, K.aciklik(s, h0, hs, 8), -der - .01, 0, yog=.1)
    kapiKanat(S, c, a + .005, s - .004, h0 + .02, hs - .05, d, tokmak=1); kapiKanat(S, c, s + .004, b - .005, h0 + .02, hs - .05, d, tokmak=-1)
    if basamak: kutu(S, 'tas', c, a - .22, b + .22, h0 - .3, h0 + .02, -der, .24, .016, ('arka', 'alt')); S.engel(c, (a - .22, h0 - .3, -der), (b + .22, h0 + .02, .24))
