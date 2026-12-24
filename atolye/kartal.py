# Kartal: sürgülü, dürbünlü keskin nişancı tüfeği. Yeşil tek parça kundak, başparmak delikli dipçik, oluklu ağır namlu, büyük ağız freni, katlı ayaklar
# Köken: kabzanın üst arkası (öteki tüfeklerle aynı)
from tabanca import *
from pars import yanProfilUst2
M = 62.; DZ = 119. # namlu ve dürbün ekseni
def namluK(E):
    n = torna('namlu', [(178, 13.4), (258, 12.6), (262, 12.0), (756, 10.2), (760, 9.2)], 48, z=M)
    isle(n, *[silindir('oluk', nk(290, 13.6 * math.sin(a), M + 13.6 * math.cos(a)), nk(722, 12.2 * math.sin(a), M + 12.2 * math.cos(a)), 3.7, 18, 2.2) for a in np.linspace(0, 2 * np.pi, 6, endpoint=False) + .52]); E(n, 'celikk', pah=.25, aci=26); E(torna('namluk', [(174, 15.6), (175, 16.4), (198, 16.4), (202, 13.4)], 48, z=M), 'celik', pah=0)
    a = torna('agiz', [(750, 12.0), (753, 13.4), (762, 13.4), (766, 16.2), (838, 16.2), (842, 14.8)], 8, z=M, don_=math.pi / 8, delik=5.4, derin=80); isle(a, *[blok('d', (776 + 20 * i, 788 + 20 * i), (-40, 40), (M - 9, M + 7.5)) for i in range(3)]); E(a, 'celik', pah=.9)
def mekanik(E):
    g = onProfil('gov', [(-15, 44, 3), (15, 44, 3), (17.6, 52, 5), (17.6, 66, 7), (10.6, 78, 3), (-10.6, 78, 3), (-17.6, 66, 7), (-17.6, 52, 5)], -46, 178, n=5); isle(g, silindir('ic', nk(-60, 0, M), nk(168, 0, M), 11.6, 36, 0), blok('kov', (56, 144), (-30, -2), (M - 9.5, M + 9.5)), yanProfil('kes', [(-60, 58), (-60, 90), (-40, 90), (-28, 68), (-28, 58)], 60)); isle(g, *ikiyan(yuva(150, 170, 56, 62, 2.4), 16.2, 30)); E(g, 'celik', pah=.8); E(ray('ray', -26, 178, 77.4), 'celik', pah=0)
    # sürgü: kol geriye çekilmeden önce yukarı döner; dönüş ekseni namlu ekseni
    b = torna('surgu', [(-74, 7.6), (-72, 10.4), (-52, 11.2), (-46, 11.2), (-45, 9.4), (142, 9.4), (144, 8.6)], 40, z=M); isle(b, *[silindir('ol', nk(-30, 10.6 * math.sin(a), M + 10.6 * math.cos(a)), nk(130, 10.6 * math.sin(a), M + 10.6 * math.cos(a)), 2.6, 14, 1.5) for a in np.linspace(0, 2 * np.pi, 5, endpoint=False) + .3]); E(b, 'parlak', 'mekanizma', .25); E(torna('horoz', [(-84, 3.2), (-83, 5.4), (-74, 5.8), (-73, 5.0)], 24, z=M), 'celik', 'mekanizma', .4)
    E(silindir('kolk', nk(-40, 0, M), nk(-40, -17.5, M - 6), 7.2, 24, 1.2), 'celik', 'mekanizma', 0); E(silindir('kol', nk(-40, -13, M - 4.5), nk(-37, -42, M - 26), 4.3, 24, .8), 'celik', 'mekanizma', 0)
    t = torna2('topuz', [(0, 4.4), (1.5, 6.0), (5, 9.6), (11, 11.6), (17, 11.6), (22, 9.2), (24.5, 5.0)], nk(-37.6, -37, M - 22), nk(-35.6, -56, M - 36.5), 36); isle(t, *[silindir('d', nk(-37.6 + 1.2 + 12.0 * math.cos(a), -47 + 12.0 * math.sin(a) * .61, M - 29.5 - 12.0 * math.sin(a) * .79) - np.array((-.6, -5.6, 4.3)) * np.array((1, 1, 1)) * 0, nk(0, 0, 0), .01, 6, 0) for a in ()]) if 0 else None; E(t, 'polimer', 'mekanizma', 0)
    E(yanProfil('tirnakb', [(126, 58, .5), (144, 58, .5), (144, 63, .5), (126, 62, .5)], 3, x=-9), 'celik', 'mekanizma', .3)
    # emniyet
    for s in (-1, 1): E(yanProfil('emn', [(-26, 46, 2), (-10, 47, 2), (-8, 51, 2), (-24, 53, 2)], 2.6, x=s * 19.4), 'celik', pah=.6); E(torna2('emnp', [(0, 4.6), (2.4, 4.6), (3, 4.0)], nk(-20, s * 16, 50), nk(-20, s * 60, 50), 20), 'celik', pah=0)
def kundakK(E):
    g = kesitLoft('on', [(-52, 32, 34, 40, 3.4), (-30, 28, 40, 44, 3.6), (30, 23, 46, 46, 3.8), (182, 23, 46, 48, 3.8), (206, 26, 41, 50, 3.4), (238, 29.5, 34, 52, 3.0), (352, 32, 29, 49, 3.0), (374, 34, 24, 43, 2.8), (384, 36, 15, 34, 2.6)], 72, 60); isle(g, silindir('yat', nk(176, 0, M), nk(440, 0, M), 16.2, 36, 0), blok('ust', (-80, 178), (-15.8, 15.8), (43.2, 90)))
    for i in range(3): isle(g, *ikiyan(yuva(226 + i * 46, 258 + i * 46, 27, 34, 3.2), 21.5, 40))
    isle(g, blok('sy', (82, 182), (-13.6, 13.6), (-20, 30))); E(g, 'yesil', pah=.7, aci=40)
    # dipçik: üst köprü + başparmak deliği + taban
    d = yanProfil('dipcik', [(22, 42, 2), (-60, 43, 8), (-104, 49, 12), (-300, 51, 8), (-306, -72, 9), (-284, -84, 12), (-232, -74, 24), (-150, -50, 34), (-104, -72, 14), (-46, -100, 8), (-28, -92, 6), (-14, -30, 12), (8, 6, 6)], 36, delik=[yuvarla([(-16, 17), (-26, -26), (-46, -72), (-62, -76), (-112, -50), (-140, -22), (-128, 14), (-104, 20)], 11, 7)]); isle(d, *ikiyan([(-286, 22, 3), (-168, 30, 3), (-168, 37, 3), (-286, 34, 3)], 16.6, 40), *ikiyan([(-286, -46, 3), (-220, -36, 3), (-206, -10, 3), (-286, 6, 3)], 16.6, 40)); E(d, 'yesil', pah=6.5, seg=5)
    # yanak yastığı ve direkleri
    E(kesitLoft('yanak', [(-122, 74, 13, 30, 3), (-130, 76, 17, 36, 3), (-248, 76, 17, 37, 3), (-258, 74, 12, 31, 3)], 48, 30), 'polimer', pah=.8)
    for f in (-154, -226): E(silindir('direk', nk(f, 0, 44), nk(f, 0, 72), 5.6, 24, .4), 'celik', pah=0); E(torna2('ayarv', [(0, 7.4), (4.6, 7.4), (5.4, 6.4)], nk(f, -16.6, 42), nk(f, -60, 42), 12), 'polimer', pah=.3) if f == -154 else None
    p = yanProfil('taban', [(-308, 50, 6), (-324, 48, 6), (-329, 10, 40), (-327, -56, 14), (-321, -76, 6), (-306, -80, 5)], 38); isle(p, *[blok('d', (-360, -323.4 - 1.6 * math.sin((z + 80) / 130 * 3.14)), (-30, 30), (z, z + 2.8)) for z in range(-68, 46, 8)]); E(p, 'lastik', pah=2.4, seg=3)
    for i in (0, 1): E(yanProfil('ara', [(-303 - i * 2.6, 50, 5), (-305 - i * 2.6, 50, 5), (-307 - i * 2.6, -82, 5), (-305 - i * 2.6, -82, 5)], 36.6), 'polimer' if i else 'aluminyum', pah=.4)
    kabzaDokulu(E, [(12, 17, 40, 24, 3.4), (2, 15.6, 41, 27.0, 3.1), (-12, 11.6, 40, 29.2, 2.9), (-40, 3, 41, 31, 2.8), (-70, -6.4, 44, 32, 2.8), (-94, -14, 47, 33, 2.9), (-101, -16.2, 45, 30, 3.0)], on=lambda z: 1.8 * np.exp(-((z + 26) / 5.) ** 2), doku=((-12, -86), 6), mal='yesil')
    # tetik, korkuluk, şarjör yuvası ve mandalı
    E(serit('korkuluk', [(90, 4), (88, -9), (80, -18.5), (64, -22), (46, -21), (35, -15), (30, -5), (29, 8)], 12.6, 3.2, sik=44), 'aluminyum', pah=1., seg=3); E(serit('tetik', [(51, 14), (49, 4), (50.4, -6), (55.4, -15.5)], 7.4, 4.4, sik=22), 'parlak', 'tetik', 1.2, 3)
    y = yanProfil('yuva', [(82, 6, 2), (81, -10, 3), (86, -15, 3), (178, -15, 3), (183, -9, 3), (184, 6, 2)], 33); isle(y, blok('d', (88, 177), (-13, 13), (-40, 20))); E(y, 'aluminyumt', pah=1.6, seg=3); E(yanProfil('mandal', [(79, 0, 1.5), (77, -21, 2), (81, -25, 2), (86, -16, 2), (85, 0, 1)], 14), 'celik', pah=.8)
    E(yanProfil('halka', [(362, 24, 2), (360, 15, 3), (366, 10, 3), (374, 12, 3), (376, 26, 2)], 5, delik=[daire(368, 16.4, 3.3, 16)]), 'celik', pah=.8)
def ayrinti(E):
    for s in (-1, 1):
        o = bol(yanProfil('yama', yuvarla([(98, 8), (174, 8), (196, 14), (196, 30), (98, 34)], 4, 5), 1.2), 4.); a = noktalar(o).astype(float); f = -a[:, 1] * 1000; z = a[:, 2] * 1000; g = np.interp(f, [30, 182, 206], [46, 48, 50]) / 2; h = np.interp(f, [30, 182, 206], [46, 46, 41]) / 2; zc = np.interp(f, [30, 182, 206], [23, 23, 26]); us = 3.7; w = g * (1 - np.clip(np.abs((z - zc) / h), 0, .97) ** us) ** (1 / us); a[:, 0] = s * (w + np.where(a[:, 0] * s > 0, .5, -1.4)) * .001; noktaYaz(o, a); E(duzelt(o), 'polimerd', pah=0)
        for f, z in ((-34, 34), (58, 34), (196, 36)): E(vida('kv', f, z, s * 21.6, s, 3.6, 1.6), 'celik', pah=0)
        E(torna2('qd', [(0, 6.8), (1.4, 6.8), (1.8, 6.2), (1.8, 4.6), (.4, 4.4)], nk(-262, s * 17.4, -12), nk(-262, s * 60, -12), 26), 'celik', pah=0)
    E(torna2('kol2', [(0, 5.4), (3, 6.8), (9, 6.8), (10, 5.8)], nk(-306, 0, 4), nk(-298, 0, 4), 16), 'celik', pah=0) if 0 else None
def ayaklar(E):
    """öne katlanmış iki ayak"""
    E(yanProfil('mafsal', [(198, 13, 2), (200, 2, 4), (222, 0, 4), (230, 6, 3), (230, 15, 2)], 44), 'aluminyum', pah=2., seg=3); E(silindir('mil', nk(214, -25.5, 6.6), nk(214, 25.5, 6.6), 4.2, 20, .8), 'celik', pah=0)
    for s in (-1, 1):
        E(silindir('ayak', nk(210, s * 21, 5.6), nk(326, s * 19.6, 11), 5.6, 22, .8), 'aluminyum', pah=0); E(silindir('ayak2', nk(322, s * 19.6, 10.8), nk(378, s * 19.0, 13.4), 4.1, 20, .5), 'parlak', pah=0); E(silindir('bilezik', nk(318, s * 19.7, 10.6), nk(330, s * 19.5, 11.2), 7.0, 22, 1.2), 'polimer', pah=0); E(silindir('pabuc', nk(376, s * 19.1, 13.2), nk(394, s * 18.8, 14.1), 7.2, 20, 2.4), 'lastik', pah=0)
def durbun(E):
    Z = DZ
    for f in (-6, 104): # halkalar
        h = onProfil('halkad', [(-15, 77, 2), (15, 77, 2), (15, 92, 3), (21, 104, 5), (21, 130, 8), (12, 138.4, 5), (-12, 138.4, 5), (-21, 130, 8), (-21, 104, 5), (-15, 92, 3)], f, f + 19, n=5); isle(h, silindir('d', nk(f - 5, 0, Z), nk(f + 25, 0, Z), 15.6, 40, 0), *[blok('d', (f - 5, f + 25), sorted((s * 18.6, s * 40)), (Z - .8, Z + .8)) for s in (-1, 1)]); E(h, 'aluminyum', pah=.8)
        for s in (-1, 1): E(vida('hv', f + 9.5, 136.5, s * 18.4, s, 2.4, .8), 'celik', pah=0) if 0 else None; E(vida('rv', f + 9.5, 84, s * 15, s, 4.0, 2.6, 'duz'), 'celik', pah=0)
    E(torna('boru', [(-36, 14.0), (-34, 15.2), (24, 15.2), (24.6, 18.2), (64, 18.2), (64.6, 15.2), (124, 15.2), (150, 24.5), (152, 27.6), (232, 27.6), (236, 28.6), (246, 28.6), (247, 27.2), (246.6, 25.0)], 64, z=Z, delik=0), 'aluminyum', pah=0)
    E(torna('okuler', [(-34, 15.4), (-46, 19.4), (-50, 21.6), (-84, 21.6), (-85, 22.6), (-97, 22.6), (-98.4, 21.6), (-98.4, 19.6), (-92, 18.9)], 56, z=Z), 'aluminyum', pah=0); E(tirtil('odak', -83, -53, 22.8, Z, 48, .7), 'polimer', pah=0); E(torna('gozluk', [(-96, 20.2), (-99, 23.4), (-107, 23.8), (-110, 22.4), (-110, 20.4), (-98, 19.4)], 48, z=Z), 'lastik', pah=0)
    E(torna('camk', [(-92.4, 18.95), (-93.2, 14), (-93.8, 8), (-94, .2)], 48, z=Z), 'camk', pah=0); E(torna('camo', [(241.6, 25.1), (243, 18), (243.8, 9), (244, .2)], 56, z=Z), 'cam', pah=0)
    for i in range(3): E(torna('yiv%d' % i, [(158 + i * 5, 27.6), (158.4 + i * 5, 28.2), (161 + i * 5, 28.2), (161.4 + i * 5, 27.6)], 56, z=Z), 'aluminyum', pah=0)
    # ayar başlıkları: üst, sağ, sol
    for yon, uz_ in (((0, 0, 1), 21), ((-1, 0, 0), 17), ((1, 0, 0), 15)):
        q = np.array(nk(44, 0, Z), float); d = np.array(yon, float); a = q + d * 15; b = q + d * 60; E(torna2('bask', [(0, 13.0), (4, 13.0), (4.6, 11.6)], a, b, 40), 'aluminyum', pah=0); t = torna2('bas', [(4, 11.2), (4.5, 12.2), (4.5 + uz_ - 3, 12.2), (4.5 + uz_, 10.8)], a, b, 48); x = np.cross(d, (0, 1, 0)) if abs(d[1]) < .5 else np.array((1., 0, 0)); y = np.cross(d, x); isle(t, *[silindir('t', a + d * 9 + (x * math.cos(w) + y * math.sin(w)) * 13.1, a + d * (3 + uz_) + (x * math.cos(w) + y * math.sin(w)) * 13.1, 1.5, 8, 0) for w in np.linspace(0, 2 * np.pi, 20, endpoint=False)]); E(t, 'polimer', pah=0)
def sarjorK(E, S):
    g = yanProfil('sarjor', [(92, 24, 1), (92, -26, 5), (98, -33, 5), (166, -33, 5), (173, -26, 5), (173, 24, 1)], 25); isle(g, *ikiyan([(104, -27, 2), (160, -27, 2), (160, -18, 2), (104, -18, 2)], 11.6, 30), blok('ag', (98, 169), (-8, 8), (18, 40))); E(g, 'celikk', 'sarjor', 1.2, 3); E(yanProfil('sarjort', [(89, -30, 2), (89, -38, 3), (94, -42, 4), (172, -42, 4), (177, -37, 3), (176, -30, 2)], 28), 'polimer', 'sarjor', 1.6, 3)
    from kurt import fisek; fisek(S, 128, 0, 27, 'fisek', 6.2, 44, 22)
def kartal():
    S = Silah('kartal'); E = S.ekle; namluK(E); mekanik(E); kundakK(E); ayaklar(E); ayrinti(E); durbun(E); sarjorK(E, S)
    S.nokta = dict(namlu=yer(844, 0, M), kovan=yer(98, -16, 64), sarjor=yer(132, 0, -34), destek=yer(286, 0, 16), dipcik=yer(-328, 0, 10), topuz=yer(-36.4, -47.5, M - 30), eksen=yer(0, 0, M), durbun=yer(-110, 0, DZ))
    S.yazi = [('KARTAL', 1, 92, 59, 46, 7.4, 'boyab'), ('8.6x70', 1, 24, 59, 26, 4.4, 'boyab'), ('07', -1, 164, 48.6, 26, 5.0, 'boyab'), ('S', 1, -28, 56.5, 4, 3.4, 'boyab'), ('A', 1, -8, 56.5, 4, 3.4, 'boyak')]
    return S
if __name__ == '__main__':
    t = time.time(); temiz(); S = kartal()
    if 'boya' in sys.argv: sb.hazirla(S, uz=2.2); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); [RENK.setdefault(a, b) for a, b in dict(yesil=((.048, .058, .032), .58, 0), celikk=((.028, .029, .032), .46, 1.), aluminyumt=((.022, .023, .025), .5, .9), camk=((.05, .008, .006), .05, .6)).items()]; onizle(S, '/tmp/w_kartal.jpg', ((-90, 6), (60, 18)), uz=2.15, w=1300, h=520, orn=8)
