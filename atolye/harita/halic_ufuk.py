# Haliç'in ufku: karşı kıyıda tarihi yarımada (Süleymaniye, Beyazıt Kulesi, Yeni Cami, Ayasofya, Sultanahmet), köprü, vapurlar; arkada Galata sırtı
#   python halic_ufuk.py -> /tmp/D_hufuk.pkl, ham/h_hufuk.bin
import pickle, sys, time
import ufuk
from ufuk import *
from aktar import birles, kutula
MX, MZ, SUY = 38., 34., -1.25
def yum(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def kiyi(x): return 236 + 13 * np.sin(x * .014 + .6) + 7 * np.sin(x * .037)
def boy(x, z):
    x = np.asarray(x, float); z = np.asarray(z, float); d = np.hypot(np.maximum(np.abs(x - MX) - 47, 0), np.maximum(np.maximum(-32 - z, z - 70), 0)); w = dalga(x, z); on = -.6 + (30 * yum((d - 6) / 130) * (1 + .3 * w)) * yum((74 - z) / 90) - 9 * yum((z - 69.8) / 2.5); k = z - kiyi(x)
    sirt = 20 + 26 * np.exp(-((x + 70) / 95.) ** 2) + 15 * np.exp(-((x - 215) / 95.) ** 2); arka = -9 + 10.5 * yum((k + 3) / 5) + sirt * yum((k - 18) / 120) * (1 + .12 * w); return np.where(z > 150, arka, on)
ufuk.boy = boy
def arazi(S):
    f = np.linspace(0, 2 * np.pi, 145); d = np.r_[0, np.geomspace(4, 480, 34)]; S.bolge = 'kara'; g = f[:73] - np.pi / 2; y = np.stack([np.sin(g), -np.cos(g)], 1); k = np.max(np.abs(y) / [44., 62.], 1); b = y / k[:, None] + [MX, 30.]; P = b[None] + y[None] * d[:, None, None]; x, z = P[..., 0], np.minimum(P[..., 1], 69.6); kafes(S, 'arazi', np.stack([x, boy(x, z), z], -1), kir=.1, ton=.5)
    for a in (-1, 1): u, v = np.meshgrid(np.linspace(0, 480, 25), np.linspace(-20, 69.9, 16)); x = MX + a * (43.5 + u); kafes(S, 'arazi', np.stack([x, boy(x, v), v], -1), ters=a > 0, kir=.1, ton=.5); kutu(S, 'andezit', Cerceve([0, 0, 0], [1, 0, 0]), *sorted((MX + a * 34, MX + a * 520)), -3, -.45, 68.5, 70.1, .02, ('alt',))
    S.bolge = 'karsi'; u, v = np.meshgrid(np.linspace(-560, 640, 121), np.r_[-4, 0, 3, 8, np.linspace(18, 420, 26)]); z = kiyi(u) + v; kafes(S, 'arazi', np.stack([u, boy(u, z), z], -1), ters=True, kir=.1, ton=.45)
    S.bolge = 'deniz'; duzlem(S, 'su', yatay([0, SUY, 0]), box(-900, -900, 1000, -66), 0, 0)
def olcekli(S, f, o, k, don=0.):
    """f'nin kurduğunu o çevresinde büyütür, döndürür"""
    b = {a: len(v) for a, v in S.yig.items()}; f(); c, s = np.cos(don), np.sin(don); M = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]); o = np.asarray(o, float)
    for a, v in S.yig.items():
        for i in range(b.get(a, 0), len(v)): q = list(v[i]); q[0] = (((q[0] - o) * k) @ M.T + o).astype('f4'); q[1] = (q[1] @ M.T).astype('f4'); v[i] = tuple(q)
def buyukCami(S, x, z, k, M, don=0., ek=0.):
    """M: minarelerin (x, z, boy) yerleri; caminin kendi ölçüsünde"""
    y = float(boy(x, z)) + ek
    if ek > 2:
        kasa(S, 'kesme', Cerceve([x, y, z], [1, 0, 0]), 44 * k, 42 * k, -30, 1.5, kir=.1); c = Cerceve([x, y, z], [1, 0, 0]); kutu(S, 'tas', c, -22 * k - .5, 22 * k + .5, 1.2, 2.0, -21 * k - .5, 21 * k + .5, .1, ('alt',))
        for g, q in yuzler(c, 44 * k, 42 * k): # istinat duvarı: payandalar, iki sıra kemerli medrese penceresi, kat silmesi
            n = int(g // 7.5); a = g / n; kutu(S, 'tas', q, -g / 2, g / 2, -9.1, -8.5, 0, .4, .05, ('arka',))
            for i in range(n): acik(S, q, (i + .5) * a - g / 2, -6.8, 2.6, 5.0); acik(S, q, (i + .5) * a - g / 2, -15.5, 2.6, 5.0)
            [kutu(S, 'kesme', q, i * a - g / 2 - .8, i * a - g / 2 + .8, -30, -.6, 0, 1.3, .1, ('arka',)) for i in range(n + 1)]
    olcekli(S, lambda: (camiY(S, x, z, y - 1), [minare(S, x + a, z + b, h, 1.2, y - 1) for a, b, h in M]), (x, y, z), k, don)
def camiY(S, x, z, y): e = ufuk.boy; ufuk.boy = lambda *_: y + 1; cami(S, x, z); ufuk.boy = e
def ayasofya(S, x, z, k=1.5):
    y = float(boy(x, z)) - 1; o = np.array([x, y, z]); c = Cerceve(o, [1, 0, 0])
    def f():
        for w, d, a, b, m in ((36, 32, 0, 11, 'sivapembe'), (24, 30, 11, 18, 'sivapembe'), (20, 20, 18, 21.5, 'sivapembe')): kasa(S, m, c, w, d, a, b, kir=.1); kutu(S, 'kursun', c, -w / 2 - .3, w / 2 + .3, b, b + .5, -d / 2 - .3, d / 2 + .3, .05, ('alt',))
        for g, q in yuzler(c, 36, 32): [acik(S, q, s, 5, 1.6, 3.6) for s in np.linspace(-g / 2 + 3, g / 2 - 3, 7)]
        for g, q in yuzler(c, 24, 30): [acik(S, q, s, 12.4, 1.5, 3.4) for s in np.linspace(-g / 2 + 3, g / 2 - 3, 6)]
        [kutu(S, 'sivapembe', c, a - 2.2, a + 2.2, 0, 19, b - 5, b + 5, .1, ('alt',)) for a in (-9, 9) for b in (-17, 17)]; kubbe(S, o + [0, 21.6, 0], 9.6, kasnak=2.4, pen=28, dilim=32, sivri=-.18, al=2.4); [kubbe(S, o + [0, 14, s * 10], 8.6, kasnak=.6, pen=0, dilim=20, sivri=-.1, al=0) for s in (-1, 1)]; [minare(S, x + a, z + b, 40, 1.7, y) for a in (-23, 23) for b in (-19, 19)]
    olcekli(S, f, o, k)
def beyazitKulesi(S, x, z, H=52.):
    y = float(boy(x, z)) - 1; o = np.array([x, y, z]); torna(S, 'sovebeyaz', [(6, 0), (6, 5), (4.4, 6), (3.6, 30), (4.6, 31), (4.8, 32), (4.8, 36), (5.2, 36.4), (3.9, 36.6), (3.9, 40.4), (4.3, 40.8), (3.1, 41), (3.1, 44.4), (3.5, 44.8), (2.3, 45), (2.3, 48), (2.7, 48.4), (.2, 51), (.1, 57), (0, 57)], o, 24, sert=25); [duzlem(S, 'camuzak', yonK(o, r + .03, i * np.pi / 6), box(-.6, a, .6, a + 2.2), .02, 0) for r, a in ((4.8, 33), (3.9, 37.4), (3.1, 41.8), (2.3, 45.6)) for i in range(12)]
def yonK(o, r, f): n = np.array([np.sin(f), 0, np.cos(f)]); return Cerceve(np.asarray(o) + n * r, np.cross(YUK, n), YUK, n)
def kopru(S, x, z0, z1):
    """Galata Köprüsü: alçak kemerli ayaklar, ortada açılan göz, dört kule, korkuluk ve olta atanlar"""
    S.bolge = 'kopru'; c = Cerceve([x, 0, z0], [0, 0, 1], YUK); L = z1 - z0; n = 11; g = L / n
    for i in range(n + 1): kutu(S, 'betonkaba', c, i * g - 1.2, i * g + 1.2, -4, 4.4, -8.5, 8.5, .1, ('alt',))
    for e, k in ((1, c.kay(0, 0, 8.5)), (-1, c.ters(L, -8.5) if False else Cerceve(c.nok([L, 0, -8.5]), -c.a, YUK))):
        p = box(0, 3.0, L, 6.4).difference(unary_union([shapely.Point(i * g + g / 2, -3.2).buffer(8.4, 24) for i in range(n)])); duzlem(S, 'sovebeyaz', k, p, 0, 0); boru(S, 'korkuluk', k.nok([(0, 7.4, 0), (L, 7.4, 0)]), .08, 5); kutular(S, 'korkuluk', k, [[s, 6.4, -.05] for s in np.arange(0, L, 1.6)], [[s + .10, 7.4, .05] for s in np.arange(0, L, 1.6)], 0, ('alt',)); kutu(S, 'turkuazboya', k, 0, L, 2.9, 3.25, -.5, .06, 0, ('arka',))
    kutu(S, 'asfalt', c, 0, L, 6.2, 6.5, -8.6, 8.6, .05, ())
    for s in (L * .44, L * .56):
        for d in (-9.6, 9.6): q = c.kay(s, 0, d); kutu(S, 'sovebeyaz', q, -2.2, 2.2, -4, 10.5, -1.8, 1.8, .08, ('alt',)); kutu(S, 'kursun', q, -2.5, 2.5, 10.5, 11, -2.1, 2.1, .1, ()); kutu(S, 'camuzak', q, -2.26, 2.26, 7.2, 9.6, -1.4, 1.4, 0, ('alt', 'ust')); torna(S, 'kursun', [(2.4, 11), (.1, 13)], q.o, 4, True, ref=[1, 0, 1])
def vapur(S, x, z, don=0., y=SUY, L=36., yakin=False):
    """şehir hatları vapuru: siyah tekne, beyaz üst yapı, iki sıra pencere, sarı bacada kırmızı çapa kuşağı"""
    f = np.radians(don); c = Cerceve([x, y, z], [np.cos(f), 0, -np.sin(f)]); W = 4.2; t = np.linspace(-1, 1, 25); en = W * (1 - np.abs(t) ** 3.2 * .86); h = 1.9 + 1.0 * np.abs(t) ** 3
    for e in (-1, 1): # tekne sacı
        for m, a, b, k in (('korkuluk', 0., .62, .90), ('ucakbeyaz', .62, 1., 1.)):
            v = np.array([a, b])[:, None]; P = c.nok(np.stack(np.broadcast_arrays(t[None] * L / 2 * (.95 + .05 * v), -.8 + (h[None] + .8) * v, e * en[None] * (.80 + .20 * v)), -1).reshape(-1, 3)).reshape(2, 25, 3); kafes(S, m, P, ters=e < 0)
        boru(S, 'kirmizitas', c.nok(np.c_[t * L / 2 * .985, h * .62 - .28, e * en * .935]), .07, 5)
    g = Polygon(np.r_[np.c_[t * L / 2, en], np.c_[t * L / 2, -en][::-1]]); duzlem(S, 'ahsap2', Cerceve(c.nok([0, 1.95, 0]), c.a, -c.n, c.b), g, 0, 0)
    for a, b, y0, y1, w in ((-14.2, 14.2, 1.95, 4.35, 3.75), (-12.4, 12.8, 4.45, 6.85, 3.5), (-3.4, 3.8, 6.95, 9.0, 2.0)):
        kutu(S, 'ucakbeyaz', c, a, b, y0, y1, -w, w, .12, ('alt',)); kutu(S, 'ucakbeyaz', c, a - 1.0, b + 1.0, y1, y1 + .10, -w - .35, w + .35, .03, ()); n = int((b - a) / 1.25); X = a + (np.arange(n) + .5) * (b - a) / n
        for e in (-1, 1): k = Cerceve(c.nok([0, 0, e * w]), c.a * e, YUK); [(duzlem(S, 'camfak', k, box(q * e - .42, y0 + .85, q * e + .42, y1 - .42).buffer(.06), .012, 0, yog=.3), yakin and cerceveS(S, k, q * e - .5, y0 + .77, q * e + .5, y1 - .34)) for q in X]
    for y0, w, a, b in ((4.45, 3.95, -14.8, 15), (6.95, 3.7, -13.2, 13.6)):
        for e in (-1, 1): [boru(S, 'ucakbeyaz', c.nok([(a, y0 + h_, e * w), (b, y0 + h_, e * w)]), .028, 5) for h_ in (.35, .7, 1.05)]; [boru(S, 'ucakbeyaz', c.nok([(q, y0, e * w), (q, y0 + 1.05, e * w)]), .028, 5, uc=False) for q in np.arange(a, b + .1, 1.5)]
    q = c.nok([-1.2, 6.9, 0]); u = birim(YUK + c.a * -.10); torna(S, 'sariboya', [(1.25, 0), (1.15, 3.2)], q, 24, eksen=u); torna(S, 'kirmizitas', [(1.17, 3.2), (1.13, 3.9)], q, 24, eksen=u); torna(S, 'korkuluk', [(1.15, 3.9), (1.10, 4.9), (.9, 4.9)], q, 24, eksen=u)
    for s, H in ((9, 14.5), (-10.5, 13)): boru(S, 'ucakbeyaz', c.nok([(s, 6.9, 0), (s, H, 0)]), .09, 7); boru(S, 'kablo', c.nok([(s, H - .4, 0), (s + (5 if s > 0 else -5), 3, 0)]), .02, 4, uc=False)
    if yakin: [torna(S, 'kirmizi', [(.20, -.05), (.34, -.05), (.34, .05), (.20, .05), (.20, -.05)], c.nok([s, 5.0, e * 3.98]), 16, eksen=c.n, yog=.3) for s in (-9, -3, 3, 9) for e in (-1, 1)]; [torna(S, 'lastik', [(.22, -.14), (.44, -.14), (.48, 0), (.44, .14), (.22, .14)], c.nok([s, .75, e * 4.15]), 18, eksen=c.n, yog=.3) for s in np.arange(-11, 12, 3.6) for e in (-1, 1)]
def cerceveS(S, k, a, h0, b, h1): kutular(S, 'dogbeyaz', k, [[a, h0 + .07, 0], [b - .07, h0 + .07, 0], [a, h0, 0], [a, h1 - .07, 0]], [[a + .07, h1 - .07, .035], [b, h1 - .07, .035], [b, h0 + .07, .035], [b, h1, .035]], .008, ('arka',), yog=.3)
def yarimada(S):
    """karşı kıyı: kat kat kırmızı damlı evler, kıyıda hanlar, tepede camiler"""
    r = np.random.default_rng(5); c = Cerceve([0, 0, 0], [1, 0, 0]); dolu = [(-70, kiyi(-70) + 118, 44), (74, kiyi(74) + 26, 40), (6, kiyi(6) + 108, 12), (196, kiyi(196) + 96, 42), (292, kiyi(292) + 104, 42)]; S.bolge = 'karsiev'; X, Zz, Q = [], [], []
    for k in np.arange(4, 250, 10.5):
        for x in np.arange(-552, 624, 12.5): X.append(x + r.uniform(-3, 3)); Q.append(k + r.uniform(-2.5, 2.5))
    X, Q = np.array(X), np.array(Q); Z = kiyi(X) + Q; ok = np.ones(len(X), bool)
    for a, b, d in dolu: ok &= np.hypot(X - a, Z - b) > d
    ok &= r.random(len(X)) < .93; X, Q, Z = X[ok], Q[ok], Z[ok]; n = len(X); w = r.uniform(8, 13, n); d = r.uniform(8, 11, n); h = np.where(Q < 16, r.uniform(8, 12.5, n), r.uniform(6.5, 11.5, n)) * np.where((np.abs(X + 70) < 60) & (Q > 40) & (Q < 118), .72, 1); y = boy(X, Z); m = r.random(n)
    for ad, u, v in (('sivasari', 0, .22), ('sivabeyaz', .22, .42), ('blgri', .42, .56), ('blpembe', .56, .64), ('blkrem', .64, .84), ('kesme', .84, 1)): q = (m >= u) & (m < v); kutular(S, ad, c, np.c_[X - w / 2, y - 5, Z - d / 2][q], np.c_[X + w / 2, y + h, Z + d / 2][q], 0, ('alt', 'arka'), kir=.08, ton=rr_(r, q.sum()))
    kir = r.random(n) < .82; kutular(S, 'evdam', c, np.c_[X - w / 2 - .5, y + h, Z - d / 2 - .5][kir], np.c_[X + w / 2 + .5, y + h + 1.7, Z + d / 2 + .5][kir], 1.6, ('alt',), kir=.05); on = Cerceve([0, 0, 0], [-1, 0, 0]) # haritaya bakan yüzler -z
    lo, hi = [], []
    for i in range(n):
        for k in np.arange(1.2, h[i] - 1.6, 3.0): t = max(2, int(w[i] / 2.4)); [(lo.append([-(X[i] + (j + .5 - t / 2) * w[i] / t) - .5, y[i] + k, -Z[i] + d[i] / 2]), hi.append([-(X[i] + (j + .5 - t / 2) * w[i] / t) + .5, y[i] + k + 1.7, -Z[i] + d[i] / 2 + .05])) for j in range(t)]
    kutular(S, 'camuzak', on, lo, hi, 0, ('arka', 'alt', 'ust', 'sag', 'sol'))
    for e in (1, -1): # haritaya dönük yan yüzler: batıdaki evin doğusu, doğudakinin batısı
        yn = Cerceve([0, 0, 0], [0, 0, -e]); lo, hi = [], []
        for i in np.flatnonzero((X < MX) == (e > 0)):
            t = max(2, int(d[i] / 2.6)); f = e * X[i] + w[i] / 2
            for k in np.arange(1.2, h[i] - 1.6, 3.0): [(lo.append([-e * Z[i] + (j + .5 - t / 2) * d[i] / t - .5, y[i] + k, f]), hi.append([-e * Z[i] + (j + .5 - t / 2) * d[i] / t + .5, y[i] + k + 1.7, f + .05])) for j in range(t)]
        kutular(S, 'camuzak', yn, lo, hi, 0, ('arka', 'alt', 'ust', 'sag', 'sol'))
    print('karşı ev', n)
    S.bolge = 'camiler'; buyukCami(S, -70, dolu[0][1], 1.75, [(-20, -16, 44), (20, -16, 44), (-20, 14, 52), (20, 14, 52)], ek=17.); buyukCami(S, 74, dolu[1][1], 1.35, [(-18, 13, 44), (18, 13, 44)], ek=3.); buyukCami(S, 292, dolu[4][1], 1.6, [(-19, -14, 46), (19, -14, 46), (-19, 14, 46), (19, 14, 46), (-30, 14, 38), (30, 14, 38)], ek=10.); ayasofya(S, 196, dolu[3][1]); beyazitKulesi(S, 6, dolu[2][1])
    S.bolge = 'karsiagac'
    for i in range(760):
        x = r.uniform(-555, 630); q = r.uniform(4, 240) if i % 3 else r.uniform(2, 14); z = kiyi(x) + q; hh = r.uniform(6, 12); torna(S, 'yaprakkoyu', [(.3, 0), (hh * .32, hh * .35), (hh * .30, hh * .6), (0, hh)], [x, float(boy(x, z)) - .5, z], 6, ton=r.uniform(.2, .8))
def rr_(r, n): return np.clip(.5 + r.normal(0, .15, n), .1, .9)
def galataSirti(S):
    """haritanın arkasındaki sırt: evler, araya serpilmiş ağaçlar"""
    r = S.r; dolu = []; n = 0
    for ic, dis, deneme in ((9, 34, 500), (34, 80, 500), (80, 170, 700)):
        for _ in range(deneme):
            f = r.uniform(-1.75, 1.75); u = r.uniform(45, 270); x, z = MX + np.sin(f) * u, 20 - np.cos(f) * u; q = max(abs(x - MX) - 46, -34 - z, 0.)
            if not ic < q < dis or z > 56: continue
            w, d = r.uniform(7.5, 12, 2); b = np.hypot(w, d) / 2
            if any(np.hypot(x - a[0], z - a[1]) < b * .86 + a[2] for a in dolu): continue
            dolu.append((x, z, b * .86)); S.bolge = 'sirt%d' % (0 if x < 10 else 2 if x > 66 else 1); evcik(S, x, z, w, d, r.choice([9.2, 12.0, 15.0], p=[.4, .4, .2]), r.normal(0, .15), r.choice(['blkrem', 'blgri', 'blturkuaz', 'blhardal', 'blpembe', 'sivasari', 'kaba', 'blbordo']), 'kirma' if r.random() < .8 else 'duz', q); n += 1
    print('sırt ev', n)
def ufukKur():
    S = Sahne(17); arazi(S); yarimada(S); kopru(S, 126, 70, 246); S.bolge = 'vapur'; vapur(S, 62, 76.4, 0, yakin=True); vapur(S, -34, 138, 24); vapur(S, 78, 176, -14); galataSirti(S)
    return S
if __name__ == '__main__':
    t = time.time(); S = ufukKur(); D = birles(S); pickle.dump(D, open('/tmp/D_hufuk.pkl', 'wb')); kutula(S, D, 'hufuk'); print('ufuk %.0f sn, %d üçgen' % (time.time() - t, sum(len(d['t']) for d in D.values())))
