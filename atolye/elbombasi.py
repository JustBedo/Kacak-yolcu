# El bombaları: patlayan (he), flaş, sis, yangın kutusu, gazoz şişesinden molotof; çözme kiti (kit)
# Köken: gövdenin elde tutulan ortası. f: ileri, x: sol, z: yukarı (mm). Maşa arkada (başparmağın altında), halka solda
from silahalet import *
import silahboya as sb, c4 as _c4
G = gurultu
def dik(ad, K, n=56, f=0., x=0.):
    """dikey eksende döner gövde. K: [(z, yarıçap)]"""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); H = np.array([np.stack([x + r * np.sin(a), -(f + r * np.cos(a)), np.full(n, z)], 1) for z, r in K]) * .001; return temizle(loft(ad, H, True, (True, True)), 1e-6)
def dikF(ad, z, r, fn, n=112):
    """döner gövde + yüzey işlemesi: fn(açı, z, yarıçap) -> yarıçapa eklenen (mm)"""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); H = []
    for z_, r_ in zip(z, r): q = r_ + fn(a, z_, r_); H.append(np.stack([q * np.sin(a), -q * np.cos(a), np.full(n, z_)], 1))
    return temizle(loft(ad, np.array(H) * .001, True, (True, True)), 1e-6)
def halka(ad, m, R, r, u, v, n=44, k=10): a = np.linspace(0, 2 * np.pi, n, endpoint=False); u, v = birim(np.array(u, float)), birim(np.array(v, float)); return boru(ad, (np.array(m, float) + R * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v)) * .001, r * .001, k, kapali=True)
def masa(E, yol_, en=12.5):
    """maşa: tepeden arkaya inen bükülmüş sac, ortasında kabartma"""
    p = egri(np.c_[np.array(yol_, float), np.zeros(len(yol_))], 46)[:, :2]; E(serit('masa', p, en, 1.5), 'celikk', 'masa', pah=.35); t = np.gradient(p, axis=0); nn = np.stack([-t[:, 1], t[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1, keepdims=True); m = p.mean(0); nn *= np.sign(((p - [m[0] + 30, m[1] - 20]) * nn).sum(1))[:, None]
    q = (p + nn * 1.0)[12:40]; E(serit('kab', q, en * .36, 1.3), 'celikk', 'masa', pah=.4)
def atesleyici(E, z, R, zd=-20., boyun=11.5, ust=None):
    """z: boynun başladığı yükseklik, R: maşanın yanından indiği gövde yarıçapı, zd: maşanın alt ucu"""
    E(dik('boyun', [(z - 3, boyun), (z + 1, boyun), (z + 2, boyun + 1.2), (z + 6, boyun + 1.2), (z + 7, boyun - .5), (z + 8, 8.6)], 40), 'aluminyum', pah=0); E(silindir('somun', nk(0, 0, z + 1.6), nk(0, 0, z + 6.6), boyun + 2.6, 6, .8), 'celik', pah=.4)
    E(dik('govde2', [(z + 7, 8.2), (z + 17, 8.2), (z + 17.6, 7.4), (z + 18, 7.4)], 36), 'aluminyum', pah=0); E(blok('kafa', (-9.5, 9.5), (-7.6, 7.6), (z + 13, z + 24)), 'aluminyum', pah=1.6, seg=3)
    for x in (-1, 1): E(blok('kulak', (3.2, 10.2), sorted((x * 6.6, x * 8.4)), (z + 17, z + 27.4)), 'aluminyum', pah=.8)
    E(silindir('mil', nk(7.2, -9.4, z + 24.6), nk(7.2, 9.4, z + 24.6), 1.5, 14, .3), 'parlak', pah=0)
    masa(E, ust or [(8.5, z + 25.2), (0, z + 26.2), (-10, z + 25.2), (-15.5, z + 20), (-20, z + 10), (-(R + 3) * .86, z - 3), (-(R + 3.2), z - 15), (-(R + 3.4), zd + 10), (-(R + 2.6), zd)])
    zp = z + 18.4; E(silindir('pim', nk(-3.4, -11.5, zp), nk(-3.4, 12.5, zp), 1.25, 12, .2), 'parlak', 'pim', pah=0); [E(boru('catal', egri(np.array([yer(-3.4, -10.5, zp), yer(-3.4 + s * 1.0, -13.5, zp), yer(-3.4 + s * 3.6, -16.4, zp - .6)]), 8), np.full(8, .0008), 8), 'parlak', 'pim', pah=0) for s in (-1, 1)]
    E(halka('goz', (12.5 + 2.2, 3.4, zp), 2.3, .95, (1, 0, 0), (0, 1, 0), 20, 8), 'parlak', 'pim', pah=0); E(halka('halka', (16.6, 3.4 - 1.0, zp - 12.6), 13.2, 1.15, (.16, .10, .98), (0, 1, -.10), 48, 10), 'parlak', 'halka', pah=0); E.__self__.nokta.update(goz=yer(-3.4, 14.7, zp), halka=yer(-2.4, 16.6, zp - 12.6))
def he():
    S = Silah('he'); E = S.ekle; z = np.r_[np.linspace(-34.5, -31, 5), np.linspace(-30, 31, 78), 33, 34.5]; r = np.where(np.abs(z) < 34.4, 31.5 * np.sqrt(np.clip(1 - (np.abs(z) / 37.5) ** 2.7, 0, 1)), 14.); r = np.maximum(r, 12.5); kus = lambda z: yum(6.4, 8.4, np.abs(z))
    def fn(a, z_, R):
        dl = np.abs(((a / (2 * np.pi / 12)) % 1) - .5) * (2 * np.pi / 12) * R; dl = np.pi * R / 12 - dl; dz = min(abs(abs(z_) - q) for q in (8.2, 17.6, 26.4)); o = np.maximum(np.exp(-(dl / 1.25) ** 2), np.exp(-(dz / 1.15) ** 2)); return -1.9 * o * kus(z_) * float(yum(33, 29, abs(z_))) + .5 * (1 - kus(z_)) * 0
    o = dikF('govde', z, r, fn, 144); E(o, 'zeytin', pah=0); E(dik('kusak', [(-6.6, 31.0), (-6.6, 32.1), (-5.8, 32.5), (5.8, 32.5), (6.6, 32.1), (6.6, 31.0)], 96), 'kzeytin', pah=0); E(dik('cizgi', [(-5.4, 32.4), (-5.4, 32.62), (-3.7, 32.62), (-3.7, 32.4)], 96), 'ksari', pah=0); E(dik('taban', [(-37.4, 0.4), (-37.2, 7.5), (-36.6, 8.6), (-34, 8.6)], 32), 'aluminyum', pah=0)
    atesleyici(E, 34, 32.2, -16); S.yazi += [('PATLAYICI', 3, a, 1.4, 0, 4.4, 'boyas') for a in (20, 140, 262)]; S.nokta.update(ust=yer(0, 0, 60), alt=yer(0, 0, -37)); return S
def flas():
    S = Silah('flas'); E = S.ekle; R = 22.
    o = dik('kovan', [(-42, R - 2.4), (-42, R), (30, R), (30, R - 2.4)], 72); o2 = dik('ic', [(-43, R - 2.4), (31, R - 2.4)], 60); isle(o, o2); K = []
    for j, z in enumerate((-32.5, -19, 19.5)):
        for i in range(8): a = (i + (j % 2) * .5) * np.pi / 4; d = np.array([math.sin(a), math.cos(a)]); K.append(torna2('d', [(0, 5.1), (30, 5.1)], nk(d[1] * 10, d[0] * 10, z), nk(d[1] * 40, d[0] * 40, z), 16))
    isle(o, *K); E(o, 'gricelik', pah=.45); E(dik('cekirdek', [(-41, 15.5), (29, 15.5)], 40), 'boyasiyah', pah=0)
    for z0, z1 in ((-51, -41), (28.5, 38)): h = silindir('kapak', nk(0, 0, z0), nk(0, 0, z1), R + 3.6, 6, 1.6); E(h, 'gricelik', pah=.9)
    E(dik('taban', [(-53, .4), (-53, 13), (-52, 14.5), (-50, 14.5)], 32), 'aluminyum', pah=0); E(dik('kusak', [(-10.6, R - .3), (-10.6, R + .55), (-10, R + .8), (10, R + .8), (10.6, R + .55), (10.6, R - .3)], 72), 'kbeyaz', pah=0); E(dik('cizgi', [(6.4, R + .7), (6.4, R + .95), (8.6, R + .95), (8.6, R + .7)], 72), 'kmavi', pah=0)
    atesleyici(E, 39, R + 4.4, -14, 10.5); S.yazi += [(m, 3, a, z, 0, y, 'siyah') for a in (100, 262) for m, z, y in (('FLAŞ', .6, 8.2), ('GÖZE BAKMA', -6.8, 3.2))] + [('2 SN', 3, 0, -2.4, 0, 6.4, 'siyah')]; S.nokta.update(ust=yer(0, 0, 65), alt=yer(0, 0, -53)); return S
def kutuGovde(E, R, z0, z1, mal, kivrik=1.5):
    """sac kutu: alt ve üst kenarı kıvrık, gövdede iki boğum"""
    E(dik('kutu', [(z0 + 2, R - 2.5), (z0 + 2.4, R - .6), (z0 + 5, R), (z0 + 12, R), (z0 + 13, R - .7), (z0 + 14, R - .7), (z0 + 15, R), (z1 - 15, R), (z1 - 14, R - .7), (z1 - 13, R - .7), (z1 - 12, R), (z1 - 5, R), (z1 - 2.4, R - .6), (z1 - 2, R - 2.5)], 80), mal, pah=0)
    for z, s in ((z0, 1), (z1, -1)): E(halka('kenar', (0, 0, z + s * 1.6), R - .4, kivrik, (1, 0, 0), (0, 1, 0), 80, 10), 'gricelik', pah=0); E(dik('yuz', [(z + s * 2.6, .4), (z + s * 2.6, R - 1.2), (z + s * 1.8, R - 1.0)][::s], 64), 'gricelik', pah=0)
def sis():
    S = Silah('sis'); E = S.ekle; R = 29.; kutuGovde(E, R, -62, 38, 'siskutu'); E(dik('kusak', [(-22, R - .2), (-22, R + .28), (17, R + .28), (17, R - .2)], 80), 'kbeyaz', pah=0)
    for i in range(4): a = (i + .5) * np.pi / 2; E(silindir('delik', nk(18.5 * math.cos(a), 18.5 * math.sin(a), 34.8), nk(18.5 * math.cos(a), 18.5 * math.sin(a), 36.6), 3.8, 18, .4), 'boyam', pah=0)
    atesleyici(E, 36, R + 1.2, -20); S.yazi += [(m, 3, a, z, 0, y, 'siyah') for a in (0, 122, 244) for m, z, y in (('SİS', 1.5, 13.5), ('BEYAZ DUMAN', -10.5, 4.2), ('18 SN', -17, 3.6))]; S.nokta.update(ust=yer(0, 0, 62), alt=yer(0, 0, -62)); return S
def yangin():
    S = Silah('yangin'); E = S.ekle; R = 28.
    def fn(a, z, r): return -1.5 * np.exp(-((np.abs(((a / (np.pi / 9)) % 1) - .5) - .5) * 2 / .34) ** 2) * float(yum(-33, -30, z) * yum(-9, -12, z) + yum(9, 12, z) * yum(26, 23, z)) # tutma yivleri
    z = np.r_[-44, -43, np.linspace(-41, 31, 60), 33, 34]; r = np.interp(z, [-44, -43, -41, -38, 28, 31, 33, 34], [R - 5, R - 2.4, R - .8, R, R, R - .8, R - 2.4, R - 5]); E(dikF('govde', z, r, fn, 144), 'boyag', pah=0)
    E(dik('kusak', [(-8.6, R - .3), (-8.6, R + .45), (-8, R + .7), (8, R + .7), (8.6, R + .45), (8.6, R - .3)], 80), 'kkirmizi', pah=0); E(halka('kenar', (0, 0, -42.4), R - 3.0, 1.7, (1, 0, 0), (0, 1, 0), 72, 10), 'gricelik', pah=0); E(dik('taban', [(-45, .4), (-45, 15), (-44, 16)], 40), 'gricelik', pah=0)
    for i in range(3): a = (i + .25) * np.pi * 2 / 3; E(silindir('delik', nk(17.5 * math.cos(a), 17.5 * math.sin(a), 32), nk(17.5 * math.cos(a), 17.5 * math.sin(a), 35.4), 3.6, 18, .4), 'boyak', pah=0)
    atesleyici(E, 34, R + 1.2, -20); S.yazi += [(m, 3, a, z, 0, y, 'boyab') for a in (0, 122, 244) for m, z, y in (('YANGIN', .8, 8.6), ('2200 DERECE', -5.6, 2.9))]; S.nokta.update(ust=yer(0, 0, 60), alt=yer(0, 0, -45)); return S
SISE = [(-56, .5), (-55.6, 20), (-55, 25.5), (-52, 28.4), (-48, 29.4), (-46, 29.0), (-44, 29.4), (12, 29.4), (15, 29.0), (17, 29.5), (24, 28.2), (34, 23.6), (46, 17.2), (56, 14.2), (68, 13.2), (76, 13.0), (76.6, 14.6), (81.6, 14.9), (83, 13.6), (83.4, 11.2)]
ETK, BEZ, CAK = 146., 52., -53. # etiketin ortası ve bezin sarktığı yön (0 ön, 90 sol, 180 arka): oyuncu etiketi görür, bez öne sarkar; çakmağın dönüklüğü
def molotof():
    S = Silah('molotof'); E = S.ekle; from scipy.interpolate import PchipInterpolator; K = np.array(SISE); ic = [(z, r) for z, r in SISE if z < 30]
    E(dik('sise', SISE + [(80, 10.6), (60, 11.0)], 64), 'camsise', 'cam', pah=0); sv = [(-52.5, .5), (-52, 20), (-51, 25), (-48, 26.6), (14, 26.8), (22, 25.8), (26, 24.6), (26.2, 23.6), (26.0, .5)]; E(dik('sivi', sv, 48), 'sivi', 'sivi', pah=0)
    a = (np.linspace(-150, 150, 84) + ETK) * D2; H = [np.stack([29.68 * np.sin(a), -29.68 * np.cos(a), np.full(len(a), z)], 1) for z in np.linspace(-38, 8, 12)]; H = np.array([np.concatenate([h, (h * [.992, .992, 1])[::-1]]) for h in H]) * .001; et = temizle(loft('etiket', H, True, (True, True)), 1e-6); E(et, 'etiket', pah=0)
    b = [(z, r + .35 + .22 * math.sin(z * 2.1)) for z, r in zip(np.linspace(55, 72, 22), PchipInterpolator(K[:, 0], K[:, 1])(np.linspace(55, 72, 22)))]; E(dik('bant', [(55, 12.6)] + b + [(72, 12.6)], 56), 'siyahbant', pah=0)
    # bez: ağza tıkılmış, arkaya sola sarkıyor
    dg = np.array([math.cos(BEZ * D2), math.sin(BEZ * D2), 0]); P = egri(np.array([dg * r_ + [0, 0, z] for r_, z in ((0, 62), (0, 80), (-1, 92), (5, 101), (14, 100), (20.5, 89), (23.5, 75), (27, 62), (31.5, 49), (35, 38))]), 60); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); y0 = birim(np.cross(t, dg + [0, 0, .02])); nn = np.cross(t, y0); u = np.linspace(-1, 1, 25); s = np.linspace(0, 1, 60); en = np.interp(s, [0, .22, .34, .5, .75, 1], [8.5, 9.0, 12, 14.5, 16.5, 18]); kv = np.interp(s, [0, .22, .4, .7, 1], [7.4, 7.0, 6.4, 5.4, 6.4]); H = []
    for i in range(60):
        w = u * en[i]; d = kv[i] * np.sin(u * 5.2 + s[i] * 3.1) * .55 + kv[i] * .42 * np.sin(u * 11.3 + 1 + s[i] * 5) + (1 - s[i]) * 3 * (1 - u * u); kiy = np.array([0, 0, 1.]) * (s[i] > .9) * (s[i] - .9) * 10 * 2.6 * np.sin(u * 7.1 + 2)[:, None]; w = w * (1 - .13 * np.abs(np.sin(u * 5.2 + s[i] * 3.1))); q = P[i] + w[:, None] * y0[i] + d[:, None] * nn[i] + kiy; al = .55; H.append(np.concatenate([q + nn[i] * al, (q - nn[i] * al)[::-1]]))
    H = np.array(H); H = H[..., [1, 0, 2]] * [1, -1, 1] * .001; bz = temizle(loft('bez', H, True, (True, True)), 1e-6); E(bz, 'bez', pah=0)
    S.nokta.update(ust=yer(0, 0, 100), alt=yer(0, 0, -56), fitil=yer(*(dg * 33 + [0, 0, 44])), fitil2=yer(*(dg * 16 + [0, 0, 98]))); S.yazi += [('TAŞHAN', 3, ETK, -9.5, 0, 9.5, 'boyab'), ('GAZOZU', 3, ETK, -21, 0, 7.0, 'boyab'), ('1938', 3, ETK, -31, 0, 4.0, 'boyas')]; S.yazi += [(m, 3, ETK - 100, z, 0, y, t_) for m, z, y, t_ in (('PORTAKALLI', -8, 4.6, 'boyab'), ('SOĞUK İÇİNİZ', -18, 3.6, 'boyab'), ('200 ML', -28, 3.6, 'boyas'))]; cakmak(E, 20, 46, 9); S.nokta.update(alev=yer(23.5, 41, 43), cakmak=yer(20, 46, 6)); return S
def cakmak(E, f, x, z):
    """kapağı açık pirinç çakmak; yalnız fitil yakılırken sol elde görünür"""
    def ek(o, m, **k): a = noktalar(o); k_, s2 = math.cos(CAK * D2), math.sin(CAK * D2); d = a - [x * .001, -f * .001, 0]; noktaYaz(o, np.stack([x * .001 + d[:, 0] * k_ - d[:, 1] * s2, -f * .001 + d[:, 0] * s2 + d[:, 1] * k_, a[:, 2]], 1)); return E(o, m, 'cakmak', **k)
    ek(blok('kutu', (f - 18, f + 18), (x - 6, x + 6), (z - 21, z + 15)), 'pirinc', pah=2.2, seg=3); ek(blok('ic', (f - 16.6, f + 16.6), (x - 5, x + 5), (z + 14, z + 18.4)), 'parlak', pah=.6)
    b = blok('baca', (f - 3.5, f + 14.5), (x - 4.7, x + 4.7), (z + 18, z + 31.5)); isle(b, blok('b', (f - 2.6, f + 13.6), (x - 3.8, x + 3.8), (z + 20, z + 40)), *[silindir('d', nk(f + a, x - 9, z + h), nk(f + a, x + 9, z + h), 1.25, 12, 0) for a in (1.2, 5.5, 9.8) for h in (22.6, 27.2)]); ek(b, 'parlak', pah=.25)
    ek(silindir('cark', nk(f - 9.5, x - 2.6, z + 25.5), nk(f - 9.5, x + 2.6, z + 25.5), 4.4, 26, .5), 'celikk', pah=0); [ek(blok('yanak', (f - 12.5, f - 3.4), (x + a, x + a + 1.1), (z + 18, z + 26.5)), 'parlak', pah=.3) for a in (-4.4, 3.3)]; ek(silindir('fit', nk(f + 5, x, z + 19), nk(f + 5, x, z + 29.5), 1.5, 10, .3), 'bez', pah=0)
    c, s_ = math.cos(118 * D2), math.sin(118 * D2); q = lambda P: [(f - 18 + a * c - h * s_, z + 15.4 + a * s_ + h * c, r) for a, h, r in P]; k = yanProfil('kapak', q([(0, 0, .6), (36, 0, .6), (36, 19, 2.4), (0, 19, 2.4)]), 12, x=x); isle(k, yanProfil('i', q([(1, -4, .3), (35, -4, .3), (35, 18, 1.8), (1, 18, 1.8)]), 10, x=x)); ek(k, 'pirinc', pah=.5); ek(silindir('mentese', nk(f - 18.4, x - 5, z + 15.4), nk(f - 18.4, x + 5, z + 15.4), 1.3, 12, .3), 'pirinc', pah=0)
def kit():
    """yan keski, iki tornavida ve kablo makası rulo çantada"""
    S = Silah('kit'); E = S.ekle; c = yanProfil('canta', [(-62, -48, 8), (62, -48, 8), (62, 34, 8), (-62, 34, 8)], 9, x=-9); E(c, 'kayis2', pah=2.4, seg=3); E(yanProfil('kapak', [(-60, 24, 6), (60, 24, 6), (60, 40, 9), (-60, 40, 9)], 13, x=-9), 'kayis2', pah=3, seg=3)
    for f in np.linspace(-50, 50, 7): E(yanProfil('ilmek', [(f - 7.6, -16, 2), (f + 7.6, -16, 2), (f + 7.6, -4, 2), (f - 7.6, -4, 2)], 13, x=-7), 'lastik', pah=1.4)
    for f, m, uz in ((-50, 'boyas', 70), (-33.5, 'boyak', 62)):
        E(silindir('sap', nk(f, 2, -10), nk(f, 2, -44), 6.4, 8, 2.4), m, pah=.5); E(silindir('sapuc', nk(f, 2, -44), nk(f, 2, -49), 5.2, 16, 2), 'lastik', pah=0); E(silindir('celik', nk(f, 2, -10), nk(f, 2, uz - 30), 2.2, 14, .4), 'parlak', pah=0); E(blok('uc', (f - 2.6, f + 2.6), (1.2, 2.8), (uz - 31, uz - 22)), 'parlak', pah=.3)
    for s in (-1, 1): # yan keski: iki kol, ortada perçin
        q = lambda P: [(18 + s * a, z, r) for a, z, r in P]; E(yanProfil('cene%d' % s, q([(-3, 14, 3), (9, 12, 3), (11.5, 26, 4), (8.0, 42, 3), (.2, 55, 1), (.2, 30, 1), (-6, 24, 3)]), 7, x=3.5 + s * .6), 'celikk', pah=1.0); P = np.array([(18 + s * a, 3.5, z) for a, z in ((-3, 16), (-7, 4), (-13, -14), (-16, -34), (-14, -56))], float); p = egri(np.stack([P[:, 1], -P[:, 0], P[:, 2]], 1) * .001, 30); E(boru('sap%d' % s, p, np.interp(np.linspace(0, 1, 30), [0, .2, .8, 1], [.0046, .0058, .0062, .0052]), 18), 'boyak', pah=0)
    E(silindir('percin', nk(18, -1.5, 20), nk(18, 8.6, 20), 5.2, 24, .8), 'parlak', pah=0); S.nokta.update(ust=yer(0, 0, 50)); return S
# ---- boyalar
def bez(c):
    u, v = c.mt[:, 0] / .00125, c.mt[:, 1] / .00125; w = np.sin(np.pi * u) * np.sin(np.pi * v); g1, g2 = G(c.p, .018, 3, 401), G(c.p, .004, 3, 402); a = srgb('b8ad94') * (1 + .10 * g1 + .07 * w)[:, None]; le = yum(.1, .5, G(c.p, .016, 3, 403) + 1.0 * yum(.070, .085, c.p[:, 2])); a = a * (1 - .42 * le)[:, None] + srgb('5a3d18') * (.24 * le)[:, None]; return a * (.45 + .55 * c.ao)[:, None], .92 - .30 * le + .04 * g2, 0 * g1, .00010 * w + .00016 * g2
def etiket(c):
    """gazoz etiketi: lacivert zemin, üstte altta altın şerit, ortada turuncu göbek"""
    z = c.p[:, 2] * 1000; th = (np.degrees(np.arctan2(c.p[:, 0], -c.p[:, 1])) - ETK + 540) % 360 - 180; a = np.tile(srgb('17305c'), (len(z), 1)); alt = srgb('c89a3c'); k = yum(.6, .3, np.abs(z - 5.4)) + yum(.6, .3, np.abs(z + 35.4)) + yum(.35, .1, np.abs(z - 3.4)) + yum(.35, .1, np.abs(z + 33.4)); a = a * (1 - np.clip(k, 0, 1))[:, None] + alt * np.clip(k, 0, 1)[:, None]
    e = np.hypot(th / 50, (z + 15) / 15.5); g = yum(1.02, .99, e); a = a * (1 - g)[:, None] + srgb('d4661f') * g[:, None]; h = yum(.05, .02, np.abs(e - 1.06)); a = a * (1 - h)[:, None] + alt * h[:, None]; g1, g2 = G(c.p, .012, 3, 411), G(c.p, .0014, 2, 412); y = yum(.55, .80, G(c.p, .010, 4, 413)); a = a * (1 + .07 * g1 + .04 * g2)[:, None]; a = a * (1 - .55 * y)[:, None] + srgb('b9b09b') * (.55 * y)[:, None]; return a * (.7 + .3 * c.ao)[:, None], .52 + .10 * g1 + .2 * y, 0 * z, .00002 * g2
def siyahbant(c): g1, g2 = G(c.p, .010, 3, 421), G(c.p, .0016, 2, 422); return srgb('191a1c') * (1 + .15 * g1)[:, None] * (.6 + .4 * c.ao)[:, None], .38 + .10 * g1, 0 * g1, .00005 * g2
def kordon(c):
    u, v = c.p[:, 1] / .0011, c.p[:, 2] / .0011; w = np.sin(np.pi * u) * np.sin(np.pi * v); g1 = G(c.p, .03, 3, 431); a = srgb('2b3137') * (1 + .12 * g1 + .22 * w)[:, None]; return sb.bitir(c, a, .84 + .05 * g1, 0 * g1, .00010 * w, .4, '6a5a45', .05)
def kusak(renk, pur=.42):
    """ince boyalı kuşak: seyrek çizik ve leke (ince parçada ışınla bulunan kenar aşınması yanıltır)"""
    def f(c): g1, g2 = G(c.p, .02, 3, 441), G(c.p, .0012, 2, 442); w = sb.cizik(c, 443, esik=.80) * .7 + yum(.62, .74, G(c.p, .007, 4, 445)) * .55; a = srgb(renk) * (1 + .06 * g1 + .03 * g2)[:, None]; a = a * (1 - w)[:, None] + np.float32([.16, .165, .17]) * w[:, None]; return a * (.6 + .4 * c.ao)[:, None], pur + .06 * g1 + .1 * w, .7 * w, .000012 * g2
    return f
duz_ = lambda r, p, m=0.: (lambda c: (np.tile(np.float32(r), (len(c.p), 1)), p + 0 * c.ao, m + 0 * c.ao, 0 * c.ao))
sb.SM.update(zeytin=lambda c: sb.boyali(c, '454d2c', .50), siskutu=lambda c: sb.boyali(c, '59645a', .48), boyag=lambda c: sb.boyali(c, 'b4b7b4', .44), boyam=lambda c: sb.boyali(c, '2f6fb0', .42), boyasiyah=lambda c: sb.boyali(c, '1a1b1d', .60), gricelik=lambda c: sb.celik(c, (.115, .118, .124), .36), bez=bez, etiket=etiket, siyahbant=siyahbant, kayis2=kordon, kzeytin=kusak('4b5330', .5), ksari=kusak('d0a020'), kbeyaz=kusak('d9d7d0'), kmavi=kusak('2f6fb0'), kkirmizi=kusak('b3201a'), camsise=duz_((.10, .22, .13), .08), sivi=duz_((.34, .15, .02), .15))
RENK.update(kzeytin=((.07, .085, .03), .5, 0), ksari=((.63, .35, .014), .42, 0), kbeyaz=((.7, .68, .62), .42, 0), kmavi=((.028, .16, .43), .42, 0), kkirmizi=((.45, .014, .01), .42, 0), zeytin=((.06, .075, .025), .5, 0), siskutu=((.10, .127, .102), .5, 0), boyag=((.45, .47, .45), .44, 0), boyam=((.028, .16, .43), .42, 0), boyab=((.7, .68, .62), .45, 0), boyasiyah=((.01, .01, .012), .6, 0), gricelik=((.115, .118, .124), .36, 1.), bez=((.48, .42, .30), .9, 0), etiket=((.02, .05, .13), .5, 0), siyahbant=((.01, .01, .011), .4, 0), kayis2=((.024, .031, .038), .85, 0), camsise=((.10, .22, .13), .08, 0), sivi=((.34, .15, .02), .15, 0), boyak=((.35, .012, .008), .45, 0), boyas=((.57, .33, .012), .45, 0))
HEPSI = dict(he=he, flas=flas, sis=sis, yangin=yangin, molotof=molotof, kit=kit)
if __name__ == '__main__':
    ad = sys.argv[1]
    if 'boya' in sys.argv: temiz(); sb.hazirla(HEPSI[ad](), acilar_=((-128, 22), (118, 14)), uz=.62); sys.exit()
    t = time.time(); temiz(); S = HEPSI[ad](); n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(ad, len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, f'/tmp/eb_{ad}.jpg', ((140, 14),), uz=.62, w=640, h=620, orn=14)
