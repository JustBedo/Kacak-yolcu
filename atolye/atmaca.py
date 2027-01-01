# Atmaca: hafif, sürgülü keskin nişancı tüfeği. Ceviz kundak, yanda abanoz uç, ince parlak namlu, küçük dürbün, 10'luk şarjör
# Köken: kabzanın üst arkası. Sürgü topuzu, tetik ve şarjör ağzı Kartal ile aynı yerde
from tabanca import *
M = 62.; DZ = 113.
def ceviz(c):
    """yağlanmış koyu ceviz: iri dalgalı damar, içinde kara çizgiler"""
    p = c.p; eg = .010 * sb.G(p * [1, .30, 1], .085, 3, 421) + .0025 * sb.G(p * [1, .2, 1], .020, 3, 422); d = np.stack([p[:, 0] * .8 + eg, p[:, 1] * .045, p[:, 2] + eg], 1); g1, g2, g3 = sb.G(d, .0105, 4, 423), sb.G(d, .0026, 3, 424), sb.G(p * [1, .05, 1] + eg[:, None] * [1, 0, 1], .00045, 2, 425); t = np.clip(.52 + .62 * g1 + .22 * g2, 0, 1); a = sb.srgb('7d4a27') * t[:, None] + sb.srgb('36200f') * (1 - t)[:, None]; kara = sb.yum(.30, .62, sb.G(d, .0068, 3, 426)); a = a * (1 - .45 * kara)[:, None] * (1 + .10 * g3)[:, None]
    w = sb.asinma(c, .70); a = a * (1 - .45 * w)[:, None] + sb.srgb('a87a4c') * (.45 * w)[:, None]; return sb.bitir(c, a, .40 + .06 * g1 + .05 * g3 + .12 * w, 0 * g1, .000016 * g3, .4, '5b4632', .04)
def cevizd(c):
    """el tutan yerde ince baklava kesme"""
    a, r, m, h = ceviz(c); u, v = (c.p[:, 1] + .55 * c.p[:, 2]) / .0023, (c.p[:, 1] - .55 * c.p[:, 2]) / .0023; q = np.minimum(np.abs((u % 1) - .5), np.abs((v % 1) - .5)) * 2; return a * (.55 + .45 * sb.yum(.1, .8, q))[:, None], r + .16, m, h + .00032 * sb.yum(.05, .75, q)
sb.SM.update(ceviz=ceviz, cevizd=cevizd, abanoz=lambda c: sb.ahsap(c, '241a16', '120d0b', .34)); RENK.update(ceviz=((.14, .055, .022), .4, 0), cevizd=((.12, .045, .018), .5, 0), abanoz=((.02, .014, .012), .35, 0), celikk=((.028, .029, .032), .46, 1.), aluminyumt=((.022, .023, .025), .5, .9), camk=((.05, .008, .006), .05, .6))
def namluA(E):
    E(torna('namlu', [(176, 13.6), (206, 13.6), (224, 11.4), (300, 9.6), (640, 7.9), (641, 7.9)], 56, z=M), 'celikk', pah=0)
    E(torna('namluk', [(172, 15.6), (173, 16.2), (184, 16.2), (187, 13.8)], 48, z=M), 'celik', pah=0)
    a = torna('agiz', [(636, 8.4), (638, 10.4), (646, 10.4), (648, 11.6), (694, 11.6), (697, 10.0)], 40, z=M, delik=4.2, derin=50); isle(a, *[silindir('d', nk(656 + 9 * i, 15 * math.cos(w), M + 15 * math.sin(w)), nk(656 + 9 * i, 6 * math.cos(w), M + 6 * math.sin(w)), 2.3, 14, 0) for i in range(4) for w in (.0, .785, 1.571, 2.356, 3.1416)]); E(a, 'celikk', pah=.35)
def mekanikA(E):
    """yuvarlak, sade gövde; sağda kovan penceresi"""
    g = onProfil('gov', [(-14, 45, 3), (14, 45, 3), (16.8, 54, 6), (16.8, 66, 8), (9, 77, 4), (-9, 77, 4), (-16.8, 66, 8), (-16.8, 54, 6)], -48, 176, n=6); isle(g, silindir('ic', nk(-60, 0, M), nk(168, 0, M), 11.6, 36, 0), blok('kov', (56, 140), (-30, -1), (M - 9, M + 11)), yanProfil('kes', [(-60, 56), (-60, 90), (-38, 90), (-26, 66), (-26, 56)], 60)); isle(g, *ikiyan(yuvarla([(148, 57), (172, 57), (172, 63), (152, 63)], 1.4), 15.6, 30)); E(g, 'celikk', pah=.8, seg=3)
    b = torna('surgu', [(-78, 7.0), (-75, 10.2), (-52, 11.2), (-46, 11.2), (-45, 9.4), (142, 9.4), (144, 8.6)], 44, z=M); E(b, 'parlak', 'mekanizma', .25); E(torna('horoz', [(-88, 2.6), (-87, 4.6), (-79, 5.2), (-78, 4.6)], 24, z=M), 'celik', 'mekanizma', .4)
    for i in range(7): E(torna('yuz%d' % i, [(-20 + i * 9, 9.4), (-19.5 + i * 9, 9.62), (-15 + i * 9, 9.62), (-14.5 + i * 9, 9.4)], 40, z=M), 'parlak', 'mekanizma', 0)
    E(silindir('kolk', nk(-40, 0, M), nk(-40, -17.5, M - 6), 6.8, 24, 1.2), 'parlak', 'mekanizma', 0); p = egri(np.array([(-13, 40, M - 4.5), (-22, 39.5, M - 10), (-33, 38, M - 18.5), (-43, 37, M - 27)]) * .001, 20); E(boru('kol', p, np.interp(np.linspace(0, 1, 20), [0, .5, 1], [4.6, 3.6, 4.0]) * .001, 22), 'parlak', 'mekanizma', 0)
    E(torna2('topuz', [(0, 3.8), (1.6, 5.6), (5, 8.8), (10, 10.7), (14, 10.9), (19, 9.0), (22.5, 5.2), (23.6, 2)], nk(-37.6, -37, M - 22), nk(-35.6, -56, M - 36.5), 40), 'parlak', 'mekanizma', 0)
    E(yanProfil('emnk', [(-43, 51, 2), (-32, 52, 2), (-26, 60, 2), (-30, 63, 2), (-42, 57, 2)], 3.0, x=-18.2), 'parlak', pah=.7); E(torna2('emnp', [(0, 4.2), (2.4, 4.2), (3, 3.6)], nk(-37, -15, 54), nk(-37, -60, 54), 20), 'celik', pah=0)
    # dürbün yuvaları
    for f in (-10, 128): E(onProfil('taban%d' % f, [(-10, 74, 1), (10, 74, 1), (11.5, 79, 2), (11.5, 84, 2), (-11.5, 84, 2), (-11.5, 79, 2)], f - 3, f + 27, n=4), 'celikk', pah=.9, seg=3)
def kundakA(E):
    g = kesitLoft('on', [(-54, 33, 33, 37, 2.8), (-30, 29, 39, 41, 3.0), (30, 24, 44, 44, 3.1), (110, 23, 46, 46.5, 3.2), (186, 26, 42, 46, 3.0), (230, 31, 37, 46, 2.7), (330, 36, 30, 42, 2.5), (398, 39.5, 24.5, 36.5, 2.4)], 76, 64); isle(g, torna('yat', [(170, 15.8), (207, 15.8), (226, 13.6), (440, 11.6)], 40, z=M), blok('ust', (-80, 172), (-14.6, 14.6), (45.6, 90)), blok('ust2', (170, 440), (-40, 40), (57.5, 90)))
    isle(g, blok('sy', (82, 182), (-13.4, 13.4), (-20, 32)), blok('kovp', (52, 146), (-40, -10), (47.5, 80))); E(g, 'ceviz', pah=.9, aci=40)
    u = kesitLoft('uc', [(398, 39.5, 24.5, 36.5, 2.4), (400, 39.5, 25.6, 37.8, 2.4), (424, 41.6, 23, 35, 2.3), (436, 44, 18, 29, 2.2), (441, 46, 12, 21, 2.0)], 76, 30); isle(u, silindir('y', nk(390, 0, M), nk(460, 0, M), 11.8, 40, 0), blok('ust2', (390, 460), (-40, 40), (57.5, 90))); E(u, 'abanoz', pah=.6, aci=40); E(kesitLoft('ayrac', [(396.6, 39.5, 25.2, 37.4, 2.4), (398.6, 39.5, 25.2, 37.4, 2.4)], 76), 'kemik', pah=.2) if 0 else None
    # dipçik: yanak çıkıntılı, kabzaya akan
    d = yanProfil('dipcik', [(20, 43, 2), (-58, 44, 8), (-92, 49, 14), (-124, 62, 14), (-292, 64, 6), (-298, -58, 7), (-286, -66, 10), (-196, -38, 40), (-118, -24, 24), (-80, -46, 16), (-50, -96, 8), (-30, -92, 6), (-14, -30, 12), (8, 6, 6)], 34, delik=[yuvarla([(-4, 19), (-14, -24), (-34, -68), (-52, -70), (-88, -30), (-112, 4), (-104, 22)], 10, 7)]); E(d, 'ceviz', pah=8.5, seg=6)
    def yn(q, f): x, z = q.T; return np.c_[x, z]
    E(kesitLoft('yanak', [(-116, 52, 16, 20, 2.4, 6), (-132, 52, 27, 29, 2.6, 7), (-200, 51, 31, 33, 2.6, 7), (-252, 50, 27, 30, 2.6, 6), (-270, 50, 15, 18, 2.4, 5)], 48, 36), 'ceviz', pah=.9)
    E(yanProfil('ara', [(-293, 63.6, 5), (-297, 63.6, 5), (-303, -60, 6), (-299, -60, 6)], 34.6), 'abanoz', pah=.5); p = yanProfil('taban', [(-297, 64, 5), (-314, 62, 7), (-320, 20, 50), (-318, -48, 14), (-312, -62, 6), (-301, -62, 5)], 35); isle(p, *[blok('d', (-350, -314.6 - 1.6 * math.sin((z + 62) / 126 * 3.14)), (-30, 30), (z, z + 2.8)) for z in range(-52, 58, 8)]); E(p, 'lastik', pah=2.6, seg=4)
    kabzaDokulu(E, [(12, 17, 40, 24, 3.0), (2, 15.6, 41, 27.0, 2.7), (-12, 11.6, 40, 29.2, 2.5), (-40, 3, 40, 30.6, 2.4), (-70, -6.4, 42, 31.4, 2.4), (-90, -12.8, 44, 32, 2.5), (-97, -15, 41, 28, 2.6)], doku=((-12, -82), 6), mal='ceviz'); [o.__setitem__('mal', 'cevizd') for o in E.__self__.l if o.name.split('.')[0] == 'doku']
    E(dikLoft('kabzau', [(-96.6, -14.8, 41.6, 28.6, 2.6), (-98, -15.3, 42.6, 29.6, 2.6), (-103, -16.8, 41.6, 28.4, 2.6)], 56), 'abanoz', pah=.9, seg=3)
    for s in (-1, 1): # ön kundakta kesme desen
        o = bol(yanProfil('doku', yuvarla([(214, 22), (330, 29), (342, 36), (330, 44), (222, 42), (204, 34)], 4, 5), 1.2), 4.); a = noktalar(o).astype(float); f = -a[:, 1] * 1000; z = a[:, 2] * 1000; it = lambda v: np.interp(f, [186, 230, 330, 398], v); w = it([46, 46, 42, 36.5]) / 2 * (1 - np.clip(np.abs((z - it([26, 31, 36, 39.5])) / (it([42, 37, 30, 24.5]) / 2)), 0, .97) ** 2.6) ** (1 / 2.6); a[:, 0] = s * (w + np.where(a[:, 0] * s > 0, .6, -1.6)) * .001; noktaYaz(o, a); E(duzelt(o), 'cevizd', pah=0)
    E(serit('korkuluk', [(90, 4), (88, -9), (80, -18.5), (64, -22), (46, -21), (35, -15), (30, -5), (29, 8)], 11.5, 2.6, sik=44), 'celikk', pah=.9, seg=3); E(serit('tetik', [(51, 14), (49, 4), (50.4, -6), (55.4, -15.5)], 7.0, 4.0, sik=22), 'parlak', 'tetik', 1.2, 3)
    y = yanProfil('yuva', [(26, 5, 1), (26, 1, 1), (84, 1, 1), (85, -7, 2), (88, -9, 2), (178, -8, 2), (181, -5, 2), (200, 6, 2), (200, 10, 1)], 30); isle(y, blok('d', (88, 177), (-12.8, 12.8), (-40, 20))); E(y, 'celikk', pah=1.1, seg=3); E(yanProfil('mandal', [(80, 0, 1.5), (78, -17, 2), (82, -21, 2), (86, -13, 2), (85, 0, 1)], 13), 'celik', pah=.8)
    for f, z0 in ((372, 27.4), (-248, -56)): E(silindir('kmil', nk(f, 0, z0 + 3), nk(f, 0, z0 - 4), 3.0, 18, .5), 'celik', pah=0); E(serit('kayish', [(f - 9, z0 - 3), (f - 11, z0 - 12), (f - 5, z0 - 17), (f + 5, z0 - 17), (f + 11, z0 - 12), (f + 9, z0 - 3), (f, z0 - 2)], 3, 3, sik=34, kapali=False), 'celik', pah=.7)
def durbunA(E):
    Z = DZ
    for f in (-6, 132):
        h = torna('halkad%d' % f, [(f, 15.6), (f + .8, 16.6), (f + 18.2, 16.6), (f + 19, 15.6)], 48, z=Z); isle(h, *[blok('d', (f - 5, f + 25), sorted((s * 13, s * 40)), (Z - .6, Z + .6)) for s in (-1, 1)]); E(h, 'celikk', pah=.3); E(yanProfil('halkab%d' % f, [(f, 82, 1), (f, Z - 10), (f + 19, Z - 10), (f + 19, 82, 1)], 17), 'celikk', pah=1.2, seg=3)
        for s in (-1, 1): E(onProfil('kulakd', [(s * 13, Z - 6, 1), (s * 21, Z - 5, 2), (s * 21, Z + 5, 2), (s * 13, Z + 6, 1)], f + 2, f + 17), 'celikk', pah=.7); E(torna2('hv', [(0, 2.3), (.9, 2.3), (1.3, 1.8)], nk(f + 9.5, s * 17.6, Z + 5), nk(f + 9.5, s * 17.6, Z + 40), 16), 'parlak', pah=0)
    E(torna('boru', [(-40, 12.0), (-38, 12.9), (48, 12.9), (48.6, 15.4), (84, 15.4), (84.6, 12.9), (160, 12.9), (190, 20.4), (192, 22.6), (240, 22.6), (241, 21.4), (240.4, 20.2)], 64, z=Z), 'celikk', pah=0)
    E(torna('okuler', [(-38, 13.2), (-52, 18.0), (-56, 20.0), (-90, 20.0), (-91, 21.2), (-97, 21.2), (-98.4, 20.4), (-98.4, 19.4), (-92, 18.9)], 56, z=Z), 'celikk', pah=0); E(tirtil('odak', -88, -62, 21.2, Z, 40, .7), 'celik', pah=0); E(torna('gozluk', [(-96, 20.0), (-99, 22.4), (-106, 22.8), (-109, 21.6), (-109, 19.9), (-98, 19.2)], 48, z=Z), 'lastik', pah=0)
    E(torna('camk', [(-92.4, 18.95), (-93.2, 14), (-93.8, 8), (-94, .2)], 48, z=Z), 'camk', pah=0); E(torna('camo', [(236.6, 20.3), (238, 14), (238.6, 7), (238.8, .2)], 56, z=Z), 'cam', pah=0)
    E(torna('halkap', [(228, 22.5), (228.4, 23.2), (233, 23.2), (233.4, 22.5)], 56, z=Z), 'pirinc', pah=0); E(torna('halkap2', [(-60, 20.6), (-59.7, 21.1), (-58, 21.1), (-57.6, 19.8)], 56, z=Z), 'pirinc', pah=0)
    for yon, uz_ in (((0, 0, 1), 12), ((-1, 0, 0), 11)):
        q = np.array(nk(66, 0, Z), float); d = np.array(yon, float); a = q + d * 13; b = q + d * 60; E(torna2('bask', [(0, 10.6), (4, 10.6), (4.6, 9.8)], a, b, 40), 'celikk', pah=0); t = torna2('bas', [(4, 9.4), (4.5, 10.4), (4.5 + uz_ - 2, 10.4), (4.5 + uz_, 9.0)], a, b, 48); x = np.cross(d, (0, 1, 0)); y = np.cross(d, x); isle(t, *[silindir('t', a + d * 7 + (x * math.cos(w) + y * math.sin(w)) * 11.1, a + d * (3 + uz_) + (x * math.cos(w) + y * math.sin(w)) * 11.1, 1.2, 8, 0) for w in np.linspace(0, 2 * np.pi, 22, endpoint=False)]); E(t, 'celikk', pah=0)
def sarjorA(E, S):
    """10'luk, hafif eğik sac şarjör"""
    g = yanProfil('sarjor', [(92, 24, 1), (94, -46, 5), (100, -53, 5), (166, -48, 5), (173, -41, 5), (173, 24, 1)], 24.6); isle(g, *ikiyan([(106, -45, 2), (160, -41, 2), (160, -14, 2), (106, -14, 2)], 11.5, 30), blok('ag', (98, 169), (-8, 8), (18, 40))); E(g, 'celikk', 'sarjor', 1.2, 3); E(yanProfil('sarjort', [(91, -48, 2), (92, -56, 3), (97, -60, 4), (172, -54, 4), (176, -49, 3), (175, -42, 2)], 27), 'celik', 'sarjor', 1.4, 3)
    from kurt import fisek; fisek(S, 126, 0, 27, 'fisek', 5.9, 42, 20)
def atmaca():
    S = Silah('atmaca'); E = S.ekle; namluA(E); mekanikA(E); kundakA(E); durbunA(E); sarjorA(E, S)
    S.nokta = dict(namlu=yer(698, 0, M), kovan=yer(98, -16, 64), sarjor=yer(132, 0, -50), destek=yer(270, 0, 15), dipcik=yer(-319, 0, 6), topuz=yer(-36.4, -46.5, M - 29.4), eksen=yer(0, 0, M), durbun=yer(-109, 0, DZ))
    S.yazi = [('ATMACA', 1, 112, 60, 42, 6.6, 'kazi'), ('7.62x51', 1, 40, 60, 26, 4.4, 'kazi'), ('No 0219', -1, 160, 50.6, 22, 3.6, 'kazi'), ('3-9', 1, 20, DZ, 14, 4.6, 'boyab')]
    return S
if __name__ == '__main__':
    t = time.time(); temiz(); S = atmaca()
    if 'boya' in sys.argv: sb.hazirla(S, uz=2.0); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/w_atmaca.jpg', ((-90, 6), (60, 18)), uz=2.0, w=1200, h=480, orn=6)
