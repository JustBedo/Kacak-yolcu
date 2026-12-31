# Ufuk: haritanın dışında, çatıların üstünden görünen şehir ve tepeler. Oynanmaz: engeli, gölgesi ve ışık haritası yok
# Dört yönde dört ayrı işaret: kuzeyde ulu cami, doğuda kale, güneyde saat kulesi, batıda tuğla minareyle kümbet. python ufuk.py -> ham/h_ufuk.bin
import sys, time, numpy as np
from sokak import *
from aktar import birles, kutula
X0, X1, Z0, Z1 = -8., 80., -8., 74.
def disi(x, z): return np.hypot(np.maximum(np.maximum(X0 - x, x - X1), 0), np.maximum(np.maximum(Z0 - z, z - Z1), 0))
def dalga(x, z): return np.sin(x * .031 + 1.7) * np.sin(z * .027 + .4) * .5 + np.sin(x * .073 - z * .051) * .28 + np.sin(x * .17 + z * .13 + 2.) * .12
def boy(x, z):
    """arazinin yüksekliği"""
    d = disi(x, z); f = np.degrees(np.arctan2(x - 36, -(z - 33))) % 360; g = lambda o, s: np.exp(-(((f - o + 180) % 360 - 180) / s) ** 2); a = 13 + 30 * g(84, 24) + 13 * g(318, 34) + 9 * g(20, 30) + 6 * g(205, 40); t = np.clip((d - 26) / 135, 0, 1); t = t * t * (3 - 2 * t)
    u = np.clip((d - 230) / 260, 0, 1); return -.6 + a * t * (1 + .35 * dalga(x, z)) + 34 * u * u * (1 + .8 * dalga(x * .6, z * .6))
def arazi(S):
    f = np.linspace(0, 2 * np.pi, 145); d = np.r_[0, np.geomspace(6, 520, 33)]
    for i in range(4): # yön yön ayrı parça: bakılmayan yön çizilmez
        S.bolge = f'yon{i}'; g = f[i * 36:(i + 1) * 36 + 1] - np.pi / 4; y = np.stack([np.sin(g), -np.cos(g)], 1); k = np.max(np.abs(y) / [44., 41.], 1); b = y / k[:, None] + [36., 33.]; P = b[None] + y[None] * d[:, None, None]; x, z = P[..., 0], P[..., 1]
        kafes(S, 'arazi', np.stack([x, boy(x, z), z], -1), kir=.1, ton=.5)
def kasa(S, mal, c, w, d, h0, h1, **q):
    """çerçevenin sıfırında ortalanmış, altı üstü açık dört duvar"""
    for i in range(4): f = i * np.pi / 2; a, n = c.a * np.cos(f) + c.n * np.sin(f), c.n * np.cos(f) - c.a * np.sin(f); g, e = (w, d) if i % 2 == 0 else (d, w); k = Cerceve(c.o + n * e / 2, a, c.b, n); duzlem(S, mal, k, box(-g / 2, h0, g / 2, h1), 0, 0, **q)
def yuzler(c, w, d):
    for i in range(4): f = i * np.pi / 2; a, n = c.a * np.cos(f) + c.n * np.sin(f), c.n * np.cos(f) - c.a * np.sin(f); yield (w, d)[i % 2], Cerceve(c.o + n * (d, w)[i % 2] / 2, a, c.b, n)
def kemerli(s, h, w, hh, n=5): f = np.linspace(0, np.pi, n * 2 + 1); return Polygon(np.r_[[(s - w / 2, h), (s + w / 2, h)], np.c_[s + np.cos(f) * w / 2, h + hh - w * .62 + np.sin(f) * w * .62]])
def acik(S, c, s, h, w, hh, kemer=True, soz=.14, mal='tas', ic='camuzak'):
    """söveli karanlık pencere"""
    p = kemerli(s, h, w, hh) if kemer else box(s - w / 2, h, s + w / 2, h + hh); duzlem(S, mal, c, p.buffer(soz, join_style=2), .035, 0, kir=.1); duzlem(S, ic, c, p, .06, 0)
def alem(S, o, b=1.): torna(S, 'altin', [(.05 * b, 0), (.05 * b, .3 * b), (.20 * b, .45 * b), (.24 * b, .6 * b), (.16 * b, .78 * b), (.05 * b, .85 * b), (.13 * b, 1.02 * b), (.14 * b, 1.1 * b), (.04 * b, 1.25 * b), (.03 * b, 1.5 * b), (0, 1.9 * b)], o, 10)
def kubbe(S, o, r, mal='kursun', n=40, kasnak=0., pen=0, dilim=0, sivri=.10, al=1., dip=.5):
    o = np.asarray(o, float)
    if kasnak:
        torna(S, 'kesme', [(r * 1.05, -dip), (r * 1.05, kasnak * .84)], o, n, kir=.1); torna(S, 'tas', [(r * 1.05, kasnak * .84), (r * 1.13, kasnak * .90), (r * 1.13, kasnak), (r * .98, kasnak + .05)], o, n)
        for i in range(pen): f = (i + .5) * 2 * np.pi / pen; y = np.array([np.sin(f), 0, np.cos(f)]); acik(S, Cerceve(o + y * r * 1.05, np.cross(YUK, y), YUK), 0, kasnak * .16, r * 2.1 / pen * 1.15, kasnak * .60, soz=.10); f += np.pi / pen; y = np.array([np.sin(f), 0, np.cos(f)]); k = Cerceve(o + y * r * 1.05, np.cross(YUK, y), YUK); kutu(S, 'tas', k, -.22, .22, 0, kasnak * .82, -.1, .28, .02, ('arka', 'alt'))
    f = np.linspace(0, np.pi / 2, 13); torna(S, mal, np.c_[r * np.cos(f), kasnak + r * (1 + sivri) * np.sin(f)], o, n)
    for i in range(dilim): g = i * 2 * np.pi / dilim; q = f[:-1]; boru(S, mal, o + np.c_[np.cos(g) * r * 1.004 * np.cos(q), kasnak + r * (1 + sivri) * np.sin(q) * 1.004, np.sin(g) * r * 1.004 * np.cos(q)], .045 + r * .004, 5, uc=False)
    if al: alem(S, o + [0, kasnak + r * (1 + sivri) - .1, 0], al)
def serefe(S, o, h, r, mal='tas'):
    """minare balkonu: altı kademeli, korkuluğu delikli taş"""
    torna(S, mal, [(r, h - 1.35), (r * 1.14, h - 1.12), (r * 1.14, h - 1.0), (r * 1.32, h - .76), (r * 1.32, h - .64), (r * 1.52, h - .36), (r * 1.52, h - .24), (r * 1.74, h), (r * 1.74, h + .10)], o, 24, sert=20); torna(S, 'tas', [(r * 1.69, h + .10), (r * 1.69, h + .96), (r * 1.76, h + .98), (r * 1.76, h + 1.08), (r * 1.60, h + 1.08), (r * 1.60, h + .1), (r * .8, h + .1)], o, 24, sert=20)
    for i in range(16): f = i * np.pi / 8; y = np.array([np.sin(f), 0, np.cos(f)]); duzlem(S, 'karanlik', Cerceve(np.asarray(o) + y * r * 1.69, np.cross(YUK, y), YUK), box(-r * .19, h + .28, r * .19, h + .80), .03, 0)
def minare(S, x, z, H, r=1.35, y=None):
    y = float(boy(x, z)) - 1 if y is None else y; o = np.array([x, y, z]); hk = H * .20; c = Cerceve(o, [1, 0, 0]); kasa(S, 'kesme', c, r * 3.5, r * 3.5, 0, hk, kir=.1); kutu(S, 'tas', c, -r * 1.85, r * 1.85, hk, hk + .3, -r * 1.85, r * 1.85, .05, ('alt',)); f8 = np.pi / 8
    torna(S, 'tas', [(r * 1.80, hk + .3), (r * 1.16, hk + H * .07)], o, 8, duz=True); q = hk + H * .07; torna(S, 'tas', [(r * 1.16, q), (r * 1.22, q + .1), (r * 1.22, q + .3), (r * 1.04, q + .4)], o, 16)
    g1, g2 = H * .60, H * .775; torna(S, 'kesme', [(r * 1.02, q + .4), (r * .95, g1)], o, 16, duz=True, kir=.08); serefe(S, o, g1, r * .95); torna(S, 'kesme', [(r * .80, g1), (r * .77, g2)], o, 16, duz=True, kir=.08); serefe(S, o, g2, r * .77); torna(S, 'kesme', [(r * .64, g2), (r * .62, H * .885)], o, 16, duz=True)
    torna(S, 'tas', [(r * .62, H * .885), (r * .80, H * .892), (r * .80, H * .90)], o, 20); torna(S, 'kursun', [(r * .86, H * .90), (r * .70, H * .912), (r * .33, H * .965), (.06, H)], o, 20); alem(S, o + [0, H - .1, 0], 1.2)
    for h, rr in ((g1, r * .82), (g2, r * .66)): acik(S, Cerceve(o + [0, h + .1, rr], [1, 0, 0]), 0, 0, .55, 1.6, soz=.06)
def cami(S, x, z):
    y = float(boy(x, z)) - 1; o = np.array([x, y, z]); c = Cerceve(o, [1, 0, 0]); w, d, h = 27., 24., 13.; kasa(S, 'kesme', c, w, d, 0, h, kir=.1); kutu(S, 'tas', c, -w / 2 - .3, w / 2 + .3, h, h + .5, -d / 2 - .3, d / 2 + .3, .08, ('alt',)); kasa(S, 'kesme', c, w - 1, d - 1, h + .5, h + 1.4)
    for g, k in yuzler(c, w, d):
        for s in np.linspace(-g / 2 + 2.4, g / 2 - 2.4, 8): acik(S, k, s, 8.2, 1.15, 3.0); acik(S, k, s, 4.0, 1.3, 2.5, kemer=False)
        silme_ = 7.3; kutu(S, 'tas', k, -g / 2, g / 2, silme_, silme_ + .28, -.1, .16, .02, ('arka',))
    kasa(S, 'kesme', c, 19.6, 18.4, h + .4, h + 3.4, kir=.08); kutu(S, 'tas', c, -10.0, 10.0, h + 3.4, h + 3.8, -9.4, 9.4, .06, ('alt',)); kubbe(S, o + [0, h + 3.7, 0], 7.9, kasnak=3.0, pen=20, dilim=24, al=2.4)
    for sx in (-1, 1): kubbe(S, o + [sx * 9.3, h + .3, 0], 6.2, kasnak=.9, pen=14, dilim=18, sivri=-.12, al=0)
    for sz in (-1, 1): kubbe(S, o + [0, h + .3, sz * 8.2], 6.0, kasnak=.9, pen=14, dilim=18, sivri=-.12, al=0)
    for sx in (-1, 1):
        for sz in (-1, 1): q = o + [sx * 10.6, h + .5, sz * 9.6]; torna(S, 'kesme', [(1.75, 0), (1.75, 5.2)], q, 8, duz=True, kir=.08); torna(S, 'tas', [(1.75, 5.2), (1.98, 5.4), (1.98, 5.65), (1.7, 5.7)], q, 8, duz=True); kubbe(S, q + [0, 5.6, 0], 1.72, n=20, dilim=8, sivri=.25, al=1.1)
def saatKulesi(S, x, z, H=31.):
    y = float(boy(x, z)) - 1; o = np.array([x, y, z]); c = Cerceve(o, [1, 0, 0]); k = H / 31
    kat = lambda w, a, b, m='kesme': kasa(S, m, c, w, w, a * k, b * k, kir=.08); bant = lambda w, a, e=.3, t=.45: kutu(S, 'tas', c, -w / 2 - e, w / 2 + e, a * k, a * k + t, -w / 2 - e, w / 2 + e, .06, ()); kat(6.4, 0, 9); bant(6.4, 9); kat(5.3, 9, 17.5); bant(5.3, 17.5, .25); kat(4.9, 17.5, 22.6); bant(4.9, 22.6, .55, .6); kat(4.0, 23, 23.9)
    for g, q in yuzler(c, 5.3, 5.3): acik(S, q, 0, 10.6 * k, 1.1, 2.6); acik(S, q, 0, 14.2 * k, 1.1, 2.4)
    for g, q in yuzler(c, 4.9, 4.9):
        n = q.kay(0, 20.2 * k, .03); torna(S, 'tas', [(1.75, 0), (1.75, .16), (1.50, .20), (1.46, .08)], n.o, 32, eksen=q.n); duzlem(S, 'sivabeyaz', n, shapely.Point(0, 0).buffer(1.48, 16), .07, 0, ton=.8)
        for i in range(12): f = i * np.pi / 6; d = np.array([np.sin(f), np.cos(f)]); e = np.array([d[1], -d[0]]); L = .17 if i % 3 else .30; duzlem(S, 'demir', n, Polygon([d * 1.34 + e * .04, d * 1.34 - e * .04, d * (1.34 - L) - e * .04, d * (1.34 - L) + e * .04]).buffer(0), .085, 0)
        for f, L, w in ((np.radians(305), .80, .07), (np.radians(60), 1.15, .05)): d = np.array([np.sin(f), np.cos(f)]); e = np.array([d[1], -d[0]]); duzlem(S, 'demir', n, Polygon([d * L, e * w - d * .2, -e * w - d * .2]).buffer(0), .10, 0)
    for sx in (-1, 1): # çan katı: dört ayak, arasında kemer
        for sz in (-1, 1): kutu(S, 'tas', c.kay(sx * 1.62, 0, sz * 1.62), -.38, .38, 23.9 * k, 27.2 * k, -.38, .38, .03, ('alt', 'ust'))
    for g, q in yuzler(c, 3.9, 3.9): p = box(-1.95, 26.0 * k, 1.95, 27.5 * k).difference(shapely.Point(0, 25.9 * k).buffer(1.22, 12)); prizma(S, 'tas', q, np.array(shapely.geometry.polygon.orient(p).exterior.coords)[:-1], 0, -.35, .0)
    bant(4.0, 27.4, .35, .4); torna(S, 'altin', [(.55, 24.6 * k), (.50, 24.8 * k), (.34, 25.6 * k), (.20, 26.0 * k), (0, 26.1 * k)], o, 16); torna(S, 'kursun', [(2.75, 27.8 * k), (2.45, 28.1 * k), (1.9, 29.0 * k), (1.0, 30.0 * k), (.28, 30.6 * k), (.18, 31.2 * k), (0, 31.4 * k)], o, 8, duz=True); alem(S, o + [0, H + .3, 0], 1.5)
def tuglaMinare(S, x, z, H=33., r=1.7):
    """silindir gövdeli tuğla minare: turkuaz çini kuşaklar"""
    y = float(boy(x, z)) - 1; o = np.array([x, y, z]); torna(S, 'kesme', [(r * 1.9, 0), (r * 1.9, 5.5), (r * 1.35, 7.4)], o, 8, duz=True, kir=.1); g = H * .74; torna(S, 'tugla', [(r * 1.22, 7.4), (r, g)], o, 28)
    for h in np.linspace(9.5, g - 2.6, 6): rr = r * 1.22 + (r - r * 1.22) * (h - 7.4) / (g - 7.4); torna(S, 'turkuaz', [(rr + .01, h), (rr + .06, h + .04), (rr + .055, h + .42), (rr + .005, h + .46)], o, 28); torna(S, 'tugla', [(rr + .01, h + .9), (rr + .08, h + .95), (rr + .08, h + 1.1), (rr, h + 1.15)], o, 28)
    serefe(S, o, g, r); torna(S, 'tugla', [(r * .74, g), (r * .70, H * .90)], o, 24); torna(S, 'turkuaz', [(r * .71, H * .845), (r * .755, H * .85), (r * .755, H * .885), (r * .70, H * .89)], o, 24); f = np.linspace(0, np.pi / 2, 10); torna(S, 'turkuaz', np.c_[r * .80 * np.cos(f) ** .8, H * .90 + r * 1.35 * np.sin(f)], o, 24); alem(S, o + [0, H * .90 + r * 1.32, 0], 1.3)
def kumbet(S, x, z, r=5.2, H=11.):
    """on iki yüzlü, taş külahlı türbe"""
    y = float(boy(x, z)) - 1; o = np.array([x, y, z]); torna(S, 'kesme', [(r * 1.12, 0), (r * 1.12, 3.2), (r, 3.6)], o, 12, duz=True); torna(S, 'kesme', [(r, 3.6), (r, H)], o, 12, duz=True, kir=.08); torna(S, 'tas', [(r, H), (r * 1.09, H + .25), (r * 1.09, H + .6)], o, 12, duz=True); torna(S, 'kesme', [(r * 1.12, H + .6), (.12, H + r * 1.55)], o, 12, duz=True, ton=.42); alem(S, o + [0, H + r * 1.52, 0], 1.6)
    for i in range(12): f = (i + .5) * np.pi / 6; q = np.array([np.sin(f), 0, np.cos(f)]); acik(S, Cerceve(o + q * r * np.cos(np.pi / 12), np.cross(YUK, q), YUK), 0, 4.6, r * .26, 4.6, soz=.2, ic='tas' if i % 3 else 'karanlik')
def kale(S):
    """doğudaki kayalık tepede sur ve kuleler"""
    f = np.radians([61, 67, 73, 79, 85, 91, 97, 103, 109]); u = np.array([150, 141, 136, 139, 133, 137, 134, 142, 152.]); P = np.c_[36 + np.sin(f) * u, 33 - np.cos(f) * u]; h = np.array([float(boy(*p)) for p in P])
    for i in range(len(P) - 1):
        p, q = P[i], P[i + 1]; t = max(h[i], h[i + 1]) + 7.; c, L = cephe(p, q, 0); c = c if c.n @ [36 - p[0], 0, 33 - p[1]] > 0 else Cerceve([q[0], 0, q[1]], -c.a); a = min(h[i], h[i + 1]) - 5; duzlem(S, 'moloz', c, box(0, a, L, t), 0, 0, kir=.12)
        for s in np.arange(.4, L - .6, 1.9): kutu(S, 'moloz', c, s, s + 1.1, t - .05, t + 1.0, -.7, 0, .03, ('alt',))
    for i, (p, y) in enumerate(zip(P, h)):
        k = [1.0, 1.25, 1.0, 1.7, 1.1, 1.45, 1.0, 1.2, 1.0][i]; r = 3.6 + k; t = y + 7 + 5.5 * k; o = np.array([p[0], 0, p[1]])
        if i % 2: torna(S, 'moloz', [(r * 1.12, y - 6), (r, y + 3), (r, t)], o, 18, kir=.1); torna(S, 'kaba', [(r, t), (r * 1.10, t + .5), (r * 1.10, t + 1.2)], o, 18); [kutu(S, 'kaba', Cerceve(o + np.array([np.sin(g), 0, np.cos(g)]) * r * 1.10, [np.cos(g), 0, -np.sin(g)]), -.55, .55, t + 1.1, t + 2.3, -.7, 0, .03, ('alt',)) for g in np.arange(0, 6.2, 2 * np.pi / 12)]
        else:
            c = Cerceve(o, birim([p[1] - 33, 0, -(p[0] - 36)])); w = r * 1.8; kasa(S, 'moloz', c, w, w, y - 6, t, kir=.1); kutu(S, 'kaba', c, -w / 2 - .4, w / 2 + .4, t, t + 1.0, -w / 2 - .4, w / 2 + .4, .05, ('alt',))
            for g, q in yuzler(c, w + .8, w + .8): [kutu(S, 'kaba', q, s, s + 1.1, t + .95, t + 2.1, -.7, 0, .03, ('alt',)) for s in np.arange(-g / 2, g / 2 - .9, 1.95)]; acik(S, q, 0, t - 4.4, .8, 2.0, soz=.12)
    p = P[3]; boru(S, 'demir', [(p[0], h[3] + 14, p[1]), (p[0], h[3] + 26, p[1])], .09, 6)
def evcik(S, x, z, w, d, H, f, mal, cati, q_):
    yakin = q_ < 32; r = S.r; y = float(min(boy(x + a * w * .6, z + b * d * .6) for a in (-1, 1) for b in (-1, 1))) - .6; c = Cerceve([x, y, z], [np.cos(f), 0, np.sin(f)]); t = float(r.uniform(.25, .8)); H += .6; kasa(S, mal, c, w, d, 0, H, kir=.12, ton=t); renk = r.choice(['mavi', 'ahsap2', 'yesil', 'ahsap'])
    for g, q in yuzler(c, w, d):
        n = max(1, int((g - 1.2) / r.uniform(2.0, 2.7)))
        for h in np.arange(1.5, H - 1.7, 3.0):
            for s in (np.arange(n) - (n - 1) / 2) * (g - 1.4) / n:
                if r.random() < .12: continue
                k = q_ < 45 and mal in ('kesme', 'kaba') and r.random() < .7; acik(S, q, s, h, .95, 1.55, kemer=k, soz=.13, mal='tas' if mal != 'siva' else 'sivabeyaz')
                if yakin and not k and r.random() < .6: [kutu(S, renk, q, s + e * .74 - .24, s + e * .74 + .24, h, h + 1.55, 0, .05, 0, ('arka',)) for e in (-1, 1)]
    if cati == 'kirma':
        e = .55; a, b = w / 2 + e, d / 2 + e; m = min(a, b); t_ = H + m * .46; k = max(0., a - b), max(0., b - a); u = [c.nok([k[0], t_, k[1]]), c.nok([-k[0], t_, -k[1]])]; K = [c.nok(q) for q in ((-a, H, b), (a, H, b), (a, H, -b), (-a, H, -b))]
        if a >= b: Y = ([K[0], K[1], u[0], u[1]], [K[1], K[2], u[0]], [K[2], K[3], u[1], u[0]], [K[3], K[0], u[1]])
        else: Y = ([K[0], K[1], u[0]], [K[1], K[2], u[1], u[0]], [K[2], K[3], u[1]], [K[3], K[0], u[0], u[1]])
        for P in Y: P = np.array(P); aa = birim(P[1] - P[0]); nn = birim(np.cross(P[1] - P[0], P[2] - P[0])); k = Cerceve(P[0], aa, np.cross(nn, aa), nn); duzlem(S, 'kiremit', k, Polygon(np.c_[(P - P[0]) @ k.a, (P - P[0]) @ k.b]), 0, 0, kir=.1, ton=t)
        kutu(S, 'ahsap2', c, -a, a, H - .14, H + .01, -b, b, 0, ()); s = r.uniform(-.3, .3) * w; kutu(S, 'siva', c, s - .3, s + .3, H, t_ + .9, -.3, .3, 0, ('alt',)); kutu(S, 'tas', c, s - .38, s + .38, t_ + .9, t_ + 1.02, -.38, .38, 0, ())
    else:
        duzlem(S, 'cati', Cerceve(c.nok([0, H, 0]), c.a, -c.n, c.b), box(-w / 2, -d / 2, w / 2, d / 2), 0, 0, kir=.2); kasa(S, mal, c, w, d, H, H + .7, ton=t); kasa(S, mal, Cerceve(c.o, c.a, c.b, c.n), w - .5, d - .5, H, H + .7, ton=t); kutu(S, 'tas', c, -w / 2 - .06, w / 2 + .06, H + .7, H + .8, -d / 2 - .06, d / 2 + .06, 0, ('alt',)) if yakin else None
        s, v = r.uniform(-.25, .25) * w, r.uniform(-.25, .25) * d
        if r.random() < .55: q = c.nok([s, H, v]); torna(S, 'oluk', [(0, .5), (.55, .52), (.6, .6), (.6, 1.8), (.5, 1.92), (0, 2.0)], q, 12)
        else: kutu(S, mal, c, s - 1.3, s + 1.3, H, H + 2.3, v - 1.2, v + 1.2, 0, ('alt',), ton=t)
def agac(S, x, z, h, mal):
    r = S.r; y = float(boy(x, z)) - .3; f = np.linspace(0, 2 * np.pi, 10)
    if mal == 'selvi':
        t = np.linspace(0, 1, 9); R_ = h * .115 * np.sin(np.pi * np.clip(t * .94 + .055, 0, 1) ** .62) ** .8; R_[-1] = .02; g = 1 + r.uniform(-.22, .22, (9, 10)); g[:, -1] = g[:, 0]; kafes(S, mal, np.stack([x + np.cos(f)[None] * R_[:, None] * g, np.repeat((y + .5 + t * h)[:, None], 10, 1), z + np.sin(f)[None] * R_[:, None] * g], -1), ters=True, kir=.0, ton=float(r.uniform(.3, .7)))
    else:
        for i in range(3):
            q = r.uniform(-.30, .30, 3) * h; b = h * r.uniform(.30, .42); t = np.linspace(-np.pi / 2, np.pi / 2, 6); g = 1 + r.uniform(-.2, .2, (6, 10)); g[:, -1] = g[:, 0]; R_ = b * np.cos(t); kafes(S, mal, np.stack([x + q[0] + np.cos(f)[None] * R_[:, None] * g, y + h * .72 + q[1] * .4 + b * .95 * np.sin(t)[:, None] * g, z + q[2] + np.sin(f)[None] * R_[:, None] * g], -1), ters=True, ton=float(r.uniform(.3, .7)))
def sehir(S, dolu):
    r = S.r; n = 0; YON = lambda x, z: int(((np.degrees(np.arctan2(x - 36, -(z - 33))) + 45) % 360) // 90)
    for ic, dis, deneme, gen in ((9, 30, 900, (7., 11.)), (30, 75, 900, (7., 12.)), (75, 190, 1500, (7.5, 13.))):
        for _ in range(deneme):
            f = r.uniform(0, 2 * np.pi); u = r.uniform(30, 260); x, z = 36 + np.sin(f) * u, 33 - np.cos(f) * u; q = float(disi(x, z))
            if not ic < q < dis: continue
            w, d = r.uniform(*gen, 2); b = np.hypot(w, d) / 2
            if any(np.hypot(x - a[0], z - a[1]) < b * .86 + a[2] for a in dolu): continue
            uz = np.degrees(f); H = r.choice([6.2, 9.2, 12.0], p=[.35, .5, .15] if q > 30 else [.25, .6, .15]); dolu.append((x, z, b * .86)); S.bolge = f'yon{YON(x, z)}'; evcik(S, x, z, w, d, H, round(f / (np.pi / 2)) * np.pi / 2 + r.normal(0, .10 if q < 30 else .3), r.choice(['kesme', 'siva', 'sivatas', 'sivasari', 'moloz', 'sivabeyaz', 'kaba', 'sivapembe'], p=[.26, .16, .12, .10, .12, .08, .12, .04]), 'kirma' if r.random() < .5 else 'duz', q); n += 1
    m = 0
    for _ in range(1500):
        f = r.uniform(0, 2 * np.pi); u = r.uniform(40, 300); x, z = 36 + np.sin(f) * u, 33 - np.cos(f) * u; q = float(disi(x, z))
        if q < 10 or any(np.hypot(x - a[0], z - a[1]) < a[2] + 1.2 for a in dolu): continue
        S.bolge = f'yon{YON(x, z)}'; t = 'selvi' if r.random() < .5 else 'zeytin'
        for _ in range(r.integers(1, 5)): # küme küme
            a, b = x + r.normal(0, 3.4), z + r.normal(0, 3.4)
            if disi(a, b) > 9 and not any(np.hypot(a - c[0], b - c[1]) < c[2] + .8 for c in dolu): agac(S, a, b, r.uniform(8, 14) if t == 'selvi' else r.uniform(5, 8), t); m += 1
        dolu.append((x, z, 3.))
        if m > 380: break
    print('ev', n, 'ağaç', m)
def ufuk():
    S = Sahne(23); arazi(S); S.bolge = 'yon0'; cami(S, 45, -46); minare(S, 62, -27, 43); minare(S, 27, -31, 38, 1.25); S.bolge = 'yon1'; kale(S); S.bolge = 'yon2'; saatKulesi(S, 55, 93); S.bolge = 'yon3'; tuglaMinare(S, -23, 60); kumbet(S, -31, 47)
    sehir(S, [(45, -46, 20), (62, -27, 5), (27, -31, 5), (55, 93, 6), (-23, 60, 6), (-31, 47, 9)] + [(36 + np.sin(f) * u, 33 - np.cos(f) * u, 9) for f in np.radians(np.arange(58, 113, 3)) for u in (134, 146)]); return S
if __name__ == '__main__':
    t0 = time.time(); S = ufuk(); D = birles(S); print(kutula(S, D, 'ufuk'), '%.0f sn' % (time.time() - t0)); from collections import Counter; C = Counter(); [C.update({m: len(d['t'])}) for (b, m), d in D.items()]; print(C.most_common())
