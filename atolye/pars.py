# Pars: savunmanın 5.56'lık tüfeği. Düz raylı gövde, içi boş yarıklı el kundağı, ayarlı dipçik, polimer şarjör
# Köken: kabzanın üst arkası. Kurt ile aynı tetik ve kabza yerleri, böylece sağ el aynı durur
from tabanca import *
M = 53. # namlu ekseni
def govdeUst(E):
    g = onProfil('ust', [(-12.4, 36, 1), (12.4, 36, 1), (14.4, 42, 3), (14.4, 58, 4), (10.6, 70, 3), (-10.6, 70, 3), (-14.4, 58, 4), (-14.4, 42, 3)], -34, 176, n=4)
    isle(g, blok('kov', (64, 122), (-30, 2), (44.5, 61.5))); isle(g, yanProfil('ek', [(-35, 30), (-35, 80), (-27, 80), (-34, 58), (-34, 30)], 60)); isle(g, *ikiyan([(24, 60.5, 1), (170, 60.5, 1), (170, 63.0, 1), (24, 63.0, 1)], 12.6, 30), yanProfil('d', [(128, 47, 2), (168, 47, 2), (160, 55, 2), (134, 55, 2)], 20, x=22.8), yanProfil('d', [(8, 46, 2), (52, 46, 2), (44, 54, 2), (14, 54, 2)], 20, x=22.8)); E(g, 'aluminyum', pah=.8)
    E(ray('ray', -33, 176, 69.4), 'aluminyum', pah=0)
    # kovan yönlendirici, toz kapağı (açık), menteşesi
    E(yanProfil('yonl', [(46, 43, 2), (63, 43, 1), (63, 62, 1), (57, 62, 3)], 8, x=-16.6), 'aluminyum', pah=1.6, seg=3); E(yanProfil('kapak', yuva(65, 121, 31.5, 44.5, 2), 1.5, x=-17.4), 'celik', pah=.35); E(yanProfil('kapaki', yuva(74, 112, 35, 41, 2), 1.2, x=-18.5), 'celik', pah=.35); E(silindir('mentese', nk(62, -15.4, 44.2), nk(124, -15.4, 44.2), 1.7, 14, .3), 'celik', pah=0)
    # mekanizma: taşıyıcı ve tırnak
    m = torna('surgu', [(46, 9.6), (47, 10.6), (128, 10.6), (129, 9.8)], 36, z=M); isle(m, blok('d', (70, 104), (-14, -8.8), (49.6, 56.4))); E(m, 'parlak', 'mekanizma', .4); E(blok('tirnakc', (106, 124), (-11.6, -9.4), (50.4, 55.2)), 'celik', 'mekanizma', .5)
    for i in range(3): E(torna('halka%d' % i, [(56 + i * 4, 10.6), (56.3 + i * 4, 10.95), (57.6 + i * 4, 10.95), (57.9 + i * 4, 10.6)], 36, z=M), 'celik', 'mekanizma', 0)
    # kurma kolu: arkada, iki yandan tutulur
    k = yanProfilUst2('kurma', [(-56, -5, 2), (-56, -22.5, 3), (-47, -23.5, 2), (-44, -9, 3), (-30, -6.4), (-30, 6.4), (-44, 9, 3), (-47, 23.5, 2), (-56, 22.5, 3), (-56, 5, 2)], 58.6, 66.4); isle(k, *[blok('d', (-54.6 + i * 2.9, -53.4 + i * 2.9), sorted((s * 14.5, s * 40)), (64.9, 80)) for i in range(3) for s in (-1, 1)]); E(k, 'aluminyum', pah=.7)
def yanProfilUst2(ad, p, z0, z1):
    """üstten görünüş (f, x) çokgeninden z boyunca katı"""
    o = yanProfil(ad, p, abs(z1 - z0)); a = noktalar(o).astype(float); noktaYaz(o, np.stack([a[:, 2], a[:, 1], a[:, 0] + (z0 + z1) * .0005], 1)); return duzelt(o)
def govdeAlt(E):
    g = yanProfil('alt', [(-32, 37, 1), (-33, 25, 4), (-25, 12, 5), (-8, 8.5, 3), (60, 8.5, 2), (88, 3, 4), (94, -4, 2), (172, -4, 2), (176, 22, 3), (176, 37, 1)], 23.6); isle(g, *ikiyan([(100, 9, 2), (166, 9, 2), (170, 28, 3), (104, 28, 3)], 11.0, 30)); E(g, 'aluminyumt', pah=.9)
    y = yanProfil('yuva', [(92, 7, 2), (91, -24, 3), (98, -29, 3), (160, -33, 3), (167, -27, 3), (171, 7, 3)], 28); isle(y, *[k for i in range(4) for k in ikiyan(yuvarla([(153 + i * .4, -4 - i * 5.4), (171, -4 - i * 5.4 - .8), (171, -6.6 - i * 5.4 - .8), (153 + i * .4, -6.6 - i * 5.4)], 0), 13.1, 30)]); E(y, 'aluminyumt', pah=1.3, seg=3); E(yanProfil('agizl', [(88, -21, 2), (95, -31, 3), (162, -36.5, 3), (171, -29, 3), (170, -23, 2), (98, -16, 2)], 31), 'aluminyumt', pah=1.8, seg=3)
    for f, z, r in ((-22, 30.5, 3.7), (167, 31, 3.7), (22, 22, 2.6), (48, 19.5, 2.6)):
        for s in (-1, 1): E(torna2('pim', [(0, r), (1.2, r), (1.7, r - .5)], nk(f, s * 11, z), nk(f, s * 40, z), 22), 'celik', pah=0)
    # emniyet, sürgü mandalı (sol), şarjör mandalı (sağ)
    for s in (-1, 1): E(torna2('emm', [(0, 5.2), (1.9, 5.2), (2.4, 4.7)], nk(4, s * 11.3, 24), nk(4, s * 40, 24), 24), 'celik', pah=0); E(yanProfil('em', [(1, 20.6, 2), (21, 21.6, 2), (23, 25.6, 1.6), (3, 27.6, 2)], 2.6, x=s * 14.4), 'celik', pah=.6)
    b = yanProfil('mandal', [(80, 12, 1.5), (86, 12, 1.5), (87, 22, 2), (97, 25, 3), (97.5, 38, 3.5), (82, 39, 3), (80.6, 24, 2)], 3.4, x=14.2); isle(b, *[blok('d', (84.5, 99), (15.2, 30), (27.6 + i * 3., 28.8 + i * 3.)) for i in range(3)]); E(b, 'celik', pah=.6)
    E(yanProfil('sarjorm', yuva(74.5, 85, 9.6, 19, 2.6), 5, x=-13.6), 'celik', pah=.8); E(yanProfil('citir', [(70, 6, 2), (89, 5, 2), (89.5, 23, 3), (86.8, 23, 1), (86.6, 8, 2), (72.6, 8.4, 2), (72.6, 22, 1), (70, 22, 2)], 3.6, x=-12.8), 'aluminyum', pah=.7)
    E(serit('korkuluk', [(90, 4), (88, -9), (80, -18.5), (64, -22), (46, -21), (35, -15), (30, -5), (29, 8)], 12.6, 3.2, sik=44), 'aluminyum', pah=1., seg=3); E(serit('tetik', [(51, 14), (49, 4), (50.4, -6), (55.4, -15.5)], 7.6, 4.4, sik=22), 'celik', 'tetik', 1.2, 3)
    # arka plaka ve kayış halkası
    E(onProfil('plaka', [(-11, 20, 4), (11, 20, 4), (16, 40, 6), (16, 60, 8), (-16, 60, 8), (-16, 40, 6)], -38.5, -33.6), 'celik', pah=.8); o = yanProfil('halka', [(-38, 26, 2), (-47, 22, 4), (-49, 12, 4), (-41, 9, 3), (-33, 14, 3)], 4, delik=[daire(-42, 16.4, 3.9, 18)], x=0); E(o, 'celik', pah=.9)
def kundakEl(E):
    ok = [(-9, 27.5, 3), (9, 27.5, 3), (20.6, 38.5, 4), (21.8, 50, 4), (20.6, 61.5, 4), (11.2, 70, 2), (-11.2, 70, 2), (-20.6, 61.5, 4), (-21.8, 50, 4), (-20.6, 38.5, 4)]; g = onProfil('elk', ok, 177, 408, n=4); isle(g, silindir('ic', nk(170, 0, 50.5), nk(430, 0, 50.5), 17.2, 40, 0))
    for i in range(5): isle(g, *ikiyan(yuva(186 + i * 44, 220 + i * 44, 46.4, 53.6, 3.5), 14, 40)); isle(g, blok('d', (190 + i * 44, 216 + i * 44), (-3.5, 3.5), (10, 40)))
    for i in range(5): isle(g, *ikiyan(yuvarla([(192 + i * 44, 60.6), (212 + i * 44, 60.6), (216 + i * 44, 66.4), (196 + i * 44, 66.4)], 1.5), 8, 40)); isle(g, *ikiyan(yuvarla([(192 + i * 44, 33.6), (212 + i * 44, 33.6), (216 + i * 44, 39.4), (196 + i * 44, 39.4)], 1.5), 8, 40))
    isle(g, *[yanProfil('on', [(400, 20), (420, 20), (420, 45), (409, 45)], 60)]); E(g, 'lacia', pah=.7, aci=26); E(ray('ray2', 178, 406, 69.4), 'aluminyum', pah=0); E(torna('somun', [(176.5, 15.5), (178, 16.6), (186, 16.6), (187, 15)], 24, z=50.5), 'celik', pah=.3)
    E(torna('namlu', [(170, 10), (352, 9.4), (353, 8.2), (496, 8.0), (498, 7.2)], 40, z=M), 'celik', pah=0); E(torna('gaz', [(180, 2.5), (342, 2.5)], 14, z=66), 'parlak', pah=0); E(yanProfil('gazb', [(336, 44, 2), (336, 66, 2), (358, 66, 3), (358, 44, 2)], 19), 'celik', pah=1.2)
    for f in (182.5, 402.5):
        for s in (-1, 1): E(vida('kv', f, 50, s * 21.6, s, 2.5, .7), 'parlak', pah=0)
    # el durağı
    E(yanProfil('durak', [(318, 28.6, 1), (322, 13, 5), (330, 9.5, 4), (336, 13, 5), (352, 28.6, 1)], 17), 'lacip', pah=2.2, seg=3)
    # ağız: üç yarıklı, çentikli
    a = torna('agiz', [(494, 9.4), (496, 10.9), (546, 10.9), (548, 9.9)], 40, z=M, delik=3.9, derin=46); isle(a, *[yanProfil('d', yuvarla([(508 + 11 * i, 40), (513.4 + 11 * i, 40), (516.4 + 11 * i, 66), (511 + 11 * i, 66)], 1.2), 60) for i in range(3)]); E(a, 'celik', pah=.5); E(torna('agizh', [(489, 9.2), (490, 10), (494, 10), (495, 9.2)], 6, z=M), 'celik', pah=.4)
def nisangah(E):
    """katlanır gez ve arpacık, rayın üstünde"""
    E(yanProfil('gezt', [(-26, 76), (-26, 86, 3), (-16, 88.4, 3), (0, 86, 3), (4, 76)], 22.6), 'polimer', pah=1.2, seg=3); y = onProfil('gez', [(-8.4, 84, 1), (8.4, 84, 1), (9.4, 100, 4), (5, 106, 3), (-5, 106, 3), (-9.4, 100, 4)], -13.6, -9.4, n=4); isle(y, silindir('d', nk(-30, 0, 98.6), nk(20, 0, 98.6), 2.6, 20, 0), silindir('d', nk(-30, 0, 98.6), nk(-12.2, 0, 98.6), 5.2, 26, 0)); E(y, 'celik', pah=.6)
    for s in (-1, 1): E(torna2('gezd', [(0, 5.4), (3.4, 5.4), (4, 4.8)], nk(-12, s * 10.8, 84), nk(-12, s * 40, 84), 20), 'celik', pah=0)
    E(yanProfil('arpt', [(370, 76), (370, 86, 3), (398, 86, 3), (400, 76)], 22.6), 'polimer', pah=1.2, seg=3)
    for s in (-1, 1): E(yanProfil('kulak', [(377, 84), (376, 98, 3), (380, 109, 4), (388, 110.5, 3), (393, 104, 5), (395, 84)], 2.8, delik=[daire(385.6, 100, 3.6, 18)], x=s * 7.8), 'celik', pah=.7)
    E(silindir('arpacik', nk(385, 0, 86), nk(385, 0, 102), 1.2, 14, .2), 'celik', pah=0); E(silindir('arpt2', nk(385, 0, 84), nk(385, 0, 92), 2.6, 18, .3), 'celik', pah=0)
def isikKutusu(E):
    """rayda ışık ve işaretleyici kutusu"""
    g = onProfil('kutu', [(-18.5, 79.4, 2), (18.5, 79.4, 2), (18.5, 92, 4), (13, 96.6, 3), (-13, 96.6, 3), (-18.5, 92, 4)], 300, 356, n=4); isle(g, *tirnak(306, 7, 4.2, 2, 82, 91, 17.8), blok('d', (309, 345), (-6, 6), (95.6, 120))); E(g, 'gri', pah=1.2, seg=3); E(blok('dugme', (312, 326), (-4.6, 4.6), (95, 97.2)), 'lastik', pah=.9); E(blok('dugme2', (330, 342), (-4.6, 4.6), (95, 97.0)), 'lastik', pah=.9)
    E(yanProfil('kel', [(310, 71, 1), (310, 80, 1), (346, 80, 1), (346, 71, 1)], 25.6), 'aluminyum', pah=1.)
    for x, r in ((9.4, 6.4), (-9.8, 5.2)): E(torna('yuvac', [(355, r + 1.6), (358.5, r + 1.6), (359.4, r + .8), (359.4, r), (357, r)], 28, x=x, z=87.4), 'aluminyum', pah=0); E(torna('mercek', [(355, r), (357.6, r), (358.2, r * .5), (358.4, .2)], 28, x=x, z=87.4), 'cam', pah=0)
    E(vida('kvd', 328, 75.4, -12.8, -1, 4.2, 3.2, 'duz'), 'celik', pah=0)
def dipcik(E):
    E(torna('kilit', [(-37, 17.6), (-38, 18.4), (-45, 18.4), (-46, 17.4)], 8, z=M), 'celik', pah=.5); E(torna('boru', [(-44, 14.8), (-196, 14.8), (-199, 13.4)], 40, z=M), 'aluminyum', pah=0)
    d = yanProfil('dipcik', [(-106, 68, 5), (-116, 74, 5), (-238, 74, 5), (-250, 70, 4), (-254, -38, 5), (-243, -46, 5), (-229, -42, 7), (-208, -16, 16), (-152, 27, 14), (-106, 31, 5)], 34); isle(d, yanProfil('pen', [(-236, -22, 5), (-235, 24, 6), (-172, 27.4, 6), (-206, -1, 14)], 60)); isle(d, *ikiyan([(-228, 34, 2), (-128, 36, 2), (-128, 39, 1), (-228, 37.6, 1)], 15.4, 40), *ikiyan([(-228, 41, 2), (-128, 43, 2), (-128, 46, 1), (-228, 44.6, 1)], 15.4, 40)); E(d, 'lacip', pah=3., seg=4)
    E(kesitLoft('yanak', [(-120, 69, 12, 32, 3), (-128, 71, 15, 36.5, 3), (-226, 71, 15, 37.5, 3), (-238, 69, 11, 33, 3)], 44, 26), 'lacip', pah=.8)
    p = yanProfil('taban', [(-250, 72, 6), (-263, 71, 6), (-268, 40, 30), (-267, -30, 14), (-262, -44, 6), (-248, -47, 5)], 35.6); isle(p, *[blok('d', (-290, -262.8 - 1.2 * math.sin((z + 50) / 125 * 3.14)), (-30, 30), (z, z + 2.6)) for z in range(-38, 66, 8)]); E(p, 'lastik', pah=2.2, seg=3)
    E(yanProfil('ayar', [(-126, 32, 2), (-130, 22, 3), (-160, 8.5, 4), (-166, 12, 3), (-146, 28, 4)], 13), 'polimer', pah=1.4, seg=3)
    for s in (-1, 1): E(torna2('qd', [(0, 6.6), (1.2, 6.6), (1.6, 6.0), (1.6, 4.6), (.4, 4.4)], nk(-240, s * 16.4, 52), nk(-240, s * 60, 52), 26), 'celik', pah=0)
def sarjorP(E, S):
    """hafif kavisli polimer şarjör: üstü düz, altı tırtıklı"""
    n = 150; R0 = 560.; C = np.array([131. + R0, 14.]); dt = 18.4; H = []
    for i in range(n):
        u = i / (n - 1); t = dt * u ** 1.25 * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; q = super(23.4, 60.5, 6, 80); y = q[:, 1] / 30.25; k = np.interp(u, [.24, .27, .93, .95], [0, 1, 1, 0]); oluk = sum(np.exp(-((y - w) / .06) ** 4) for w in (-.55, .52)); cap = np.clip(.5 + 2.2 * np.sin(u * 75.4 - 1.2), 0, 1) * (np.abs(y) < .42) * np.interp(u, [.36, .37, .905, .915], [0, 1, 1, 0]); x = q[:, 0] * (1 - .12 * k * oluk * (np.abs(q[:, 0]) > 8) - .085 * cap * (np.abs(q[:, 0]) > 8)); x = x * np.interp(u, [0, .20, .235, .27], [.84, .84, .93, 1]); g = 1 + .02 * k; H.append(np.stack([x, -(c[0] - e[0] * q[:, 1] * g), c[1] + -e[1] * q[:, 1] * -1 * g], 1) * .001)
    o = temizle(loft('sarjor', np.array(H), True, (True, True)), 1e-6); E(duzelt(o), 'lacip', 'sarjor', .5, 2, 40); t = dt * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; d = np.array([math.sin(t), -math.cos(t)]); H = []
    for h, s in ((-13, 1.0), (-12, 1.075), (-3, 1.085), (4, 1.11), (6.4, 1.08), (7.6, 1.0)): q = super(23.4 * s + 1.5, 60.5 * s, 5.5, 80); H.append(np.stack([q[:, 0], -(c[0] - e[0] * q[:, 1] + d[0] * h), c[1] + e[1] * q[:, 1] + d[1] * h], 1) * .001)
    E(duzelt(temizle(loft('sarjort', np.array(H), True, (True, True)), 1e-6)), 'polimer', 'sarjor', .6)
    for i in range(6): q = .30 + .10 * i; t = dt * q ** 1.25 * D2; c = C + R0 * np.array([-math.cos(t), -math.sin(t)]); E(torna2('gos', [(0, 2.0), (.35, 2.0)], nk(c[0] - 21.5, 11.0, c[1]), nk(c[0] - 21.5, 40, c[1]), 14), 'pirinc', 'sarjor', 0) if 0 else None
    from kurt import fisek; fisek(S, 134, -2.4, 21, 'fisek', 4.8, 34, 17); fisek(S, 133, 3.2, 15.5, 'fisek', 4.8, 34, 17)
def pars():
    S = Silah('pars'); E = S.ekle; govdeUst(E); govdeAlt(E); kundakEl(E); nisangah(E); isikKutusu(E); dipcik(E); sarjorP(E, S)
    kabzaDokulu(E, [(12, 17, 40, 24, 3.4), (2, 15.6, 41, 26.6, 3.1), (-12, 11.6, 40, 28.6, 2.9), (-40, 3, 41, 30, 2.8), (-70, -6.4, 43.4, 31, 2.8), (-92, -13.4, 45.6, 31, 2.9), (-99, -15.6, 44, 28.6, 3.0)], on=lambda z: 1.6 * np.exp(-((z + 26) / 5.) ** 2), doku=((-10, -86), 6), mal='lacip'); E(yanProfil('kuyruk', [(-6, 12, 1), (-22, 13, 3), (-31, 9, 3.5), (-24, 2, 6), (-9, -6, 8), (6, -8, 2), (8, 12, 1)], 21), 'lacip', pah=3., seg=4)
    S.nokta = dict(namlu=yer(549, 0, M), kovan=yer(92, -16, 56), sarjor=yer(131, 0, -30), destek=yer(262, 0, 30), gez=yer(-12, 0, 98.6), arpacik=yer(385, 0, 102), dipcik=yer(-267, 0, 20), mandal=yer(90, 16, 32), kol=yer(-50, 18, 62))
    S.yazi = [('PARS', 1, 138, 18.6, 36, 8, 'boyab'), ('5.56x45', 1, 122, -7, 30, 4.4, 'boyab'), ('TİM 07', -1, 140, 18.6, 36, 6.4, 'boyab'), ('ATMACA', -1, 122, -7, 30, 4.4, 'boyab'), ('S', 1, -1, 31.5, 4, 3.4, 'boyab'), ('A', 1, 22, 17, 4, 3.4, 'boyak'), ('1', 1, 12, 32, 4, 3.4, 'boyab'), ('IŞIK', 2, 319, 0, 12, 3, 'boyab')]
    return S
if __name__ == '__main__':
    t = time.time(); temiz(); S = pars()
    if 'boya' in sys.argv: sb.hazirla(S, uz=1.55); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); [RENK.setdefault(a, b) for a, b in dict(gri=((.07, .072, .076), .56, 0), lacip=((.036, .046, .062), .57, 0), lacipd=((.036, .046, .062), .57, 0), lacia=((.040, .050, .066), .5, .9)).items()]; onizle(S, '/tmp/w_pars.jpg', ((-90, 6), (58, 18)), uz=1.55, w=1300, h=600, orn=10)
