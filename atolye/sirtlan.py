# Sırtlan: saldıranların dürbünlü tüfeği. Köşeli çelik gövde, zeytin yeşili polimer takım, yandan ayakla bağlı kısa kalın dürbün, kızıl bakalit şarjör, açık kemerli dipçik
# Köken: kabzanın üst arkası. Kurma kolu, şarjör ve kabza yerleri Kurt ile aynı
from tabanca import *
import ari # bakalit malzemesi
M = 56.
def govdeS(E):
    g = yanProfil('govde', [(-64, 18, 3), (-64, 52, 1), (196, 52, 1), (204, 44, 3), (204, 18, 3), (194, 9, 4), (-46, 9, 4)], 31); isle(g, *ikiyan([(84, 20, 4), (158, 20, 4), (150, 34, 4), (92, 34, 4)], 14.4, 30), *ikiyan([(-44, 17, 2), (66, 17, 2), (66, 20, 1), (-44, 20, 1)], 15.0, 30)); E(g, 'celikk', pah=.9)
    E(yanProfil('tk', [(160, 11, 3), (160, 56, 2), (206, 56, 2), (210, 48, 3), (210, 11, 3)], 36), 'celikk', pah=1.1, seg=3)
    for f, z in ((168, 20), (168, 46), (198, 33), (-50, 30), (34, 15), (74, 15), (-20, 15)):
        for y in (-1, 1): E(percin('p', f, z, y * (18 if f > 160 else 15.5), y), 'celik', pah=0)
    for f in (20, 52):
        for y in (-1, 1): E(vida('pim', f, 27, y * 15.5, y, 3.0, .8, 'yok'), 'parlak', pah=0)
    k = onProfil('kapak', [(-15.4, 48, 1), (15.4, 48, 1), (15.4, 66, 4), (8.5, 80, 4), (-8.5, 80, 4), (-15.4, 66, 4)], -62, 160, n=6); isle(k, blok('d1', (58, 124), (-30, -2), (53, 73)), blok('d2', (-4, 124), (-30, -11), (40, 58)), blok('ic', (-50, 150), (-12.6, 12.6), (40, 71))); isle(k, *[blok('o', (-44 + i * 24, -30 + i * 24), (-5.4, 5.4), (78.8, 90)) for i in range(8)]); E(k, 'celikk', pah=.8, seg=3)
    E(yanProfil('mandal', [(-22, 37, 3), (-22, 49, 5), (-8, 51, 4), (62, 47.5, 6), (116, 39.5, 2), (124, 35, 2), (120, 30.5, 2), (58, 38, 6), (-8, 38, 4)], 1.5, x=-16.6), 'celik', pah=.35); E(yanProfil('mandalt', [(108, 31.5, 1), (122, 31, 1), (122, 36, 1), (108, 37, 1)], 6, x=-19.5), 'celik', pah=.6); E(vida('mv', -13, 44, -17.2, -1, 4.6, 1.3, 'yok'), 'celik', pah=0)
    m = torna('surgu', [(4, 9), (5, 10.4), (124, 10.4), (125, 9)], 36, z=62); isle(m, blok('d', (40, 96), (-14, -7.6), (57, 67))); E(m, 'parlak', 'mekanizma', .4); E(yanProfil('kolk', [(92, 53, 2), (92, 66, 3), (112, 66, 3), (114, 53, 2)], 11, x=-13), 'celik', 'mekanizma', .8); q = np.array([(-14, -103, 59.5), (-22, -103, 60), (-32, -102, 61.5), (-40, -100, 64), (-44, -99, 65.5)]) * .001; E(boru('kol', egri(q, 16), np.interp(np.linspace(0, 1, 16), [0, .4, .6, .9, 1], [4.6, 4.2, 5.6, 6.0, 4.4]) * .001, 18), 'celik', 'mekanizma', .6, 2, 50)
    E(serit('korkuluk', [(82, 9), (80, -10), (74, -20), (62, -24.5), (44, -24), (32, -16), (28, -4), (27, 9)], 13, 2.2, sik=40), 'celik', pah=.6); E(serit('tetik', [(51, 14), (49, 4), (50.5, -6), (55.5, -15.5)], 7.5, 4.2, sik=22), 'parlak', 'tetik', 1.1, 3); E(serit('sarjorm', [(84, 12), (88, 2), (87, -8), (82, -17), (78, -19)], 13, 3.0, sik=20), 'celik', pah=.9)
def onS(E):
    E(torna('namlu', [(150, 9.8), (380, 9.4), (382, 8.2), (520, 7.8)], 40, z=M), 'celikk', pah=0); E(torna('gazb', [(200, 8), (372, 8)], 30, z=80), 'celik', pah=0)
    g = onProfil('elk', [(-11, 21, 4), (11, 21, 4), (21, 31, 5), (22.5, 47, 5), (21, 60, 4), (15, 82, 4), (10.5, 92, 3), (-10.5, 92, 3), (-15, 82, 4), (-21, 60, 4), (-22.5, 47, 5), (-21, 31, 5)], 208, 352, n=5); isle(g, silindir('ic', nk(190, 0, M), nk(400, 0, M), 14, 36, 0), silindir('ic2', nk(190, 0, 80), nk(400, 0, 80), 10, 30, 0), yanProfil('on', [(340, 10), (380, 10), (380, 46), (352, 46)], 60))
    for i in range(4): isle(g, *ikiyan(yuvarla([(224 + i * 31, 64), (242 + i * 31, 64), (247 + i * 31, 75), (229 + i * 31, 75)], 2.6), 13, 40)); isle(g, blok('a', (222 + i * 28, 236 + i * 28), (-7, 7), (10, 24)))
    isle(g, *ikiyan([(216, 49, 2), (344, 49, 2), (344, 54, 2), (216, 54, 2)], 21.4, 40)); E(g, 'yesil', pah=1.3, seg=3, aci=26); gz = yanProfil('gezb', [(158, 50), (158, 74, 3), (166, 80, 3), (184, 84, 6), (205, 88, 3), (205, 50)], 27); isle(gz, *ikiyan([(168, 60, 2), (196, 60, 2), (196, 70, 2), (168, 70, 2)], 12.4, 30)); E(gz, 'celikk', pah=1.1, seg=3); E(onProfil('kelepce', [(-11, 20, 4), (11, 20, 4), (22, 31, 5), (23.4, 47, 5), (22, 61, 4), (15.6, 83, 4), (11, 93.4, 3), (-11, 93.4, 3), (-15.6, 83, 4), (-22, 61, 4), (-23.4, 47, 5), (-22, 31, 5)], 204, 212, n=5), 'celik', pah=.9)
    E(yanProfil('gazblok', [(366, 44, 3), (366, 70, 2), (360, 74, 3), (360, 92, 5), (390, 92, 6), (402, 76, 5), (402, 44, 4)], 22), 'celik', pah=2., seg=3); E(torna('harbi', [(350, 2.4), (510, 2.4), (511, 3.2), (516, 3.2), (517, 2.2)], 16, z=40), 'parlak')
    E(yanProfil('arpt', [(462, 40, 3), (462, 68, 3), (470, 78, 2), (472, 92, 1), (490, 92, 1), (492, 78, 2), (500, 68, 3), (500, 40, 3)], 18), 'celik', pah=1.8, seg=3)
    for y in (-1, 1): E(yanProfil('kulak', [(470, 89), (468, 101, 3), (473, 111, 4), (488, 111, 4), (493, 101, 3), (492, 89)], 2.8, x=y * 7.6), 'celik', pah=.7)
    E(silindir('arpacik', nk(481, 0, 90), nk(481, 0, 105), 1.15, 14, .2), 'boyab', pah=0)
    a = torna('agiz', [(512, 9.6), (514, 12.4), (566, 12.4), (569, 11)], 44, z=M, delik=4.4, derin=52); isle(a, *[yanProfil('d', yuvarla([(526 + 13 * i, 51), (534 + 13 * i, 51), (534 + 13 * i, 61), (526 + 13 * i, 61)], 1.6), 60) for i in range(3)], *[blok('u', (528 + 13 * i, 533 + 13 * i), (-4, 4), (62, 90)) for i in range(3)]); E(a, 'celik', pah=.5)
def durbunS(E):
    """kısa, kalın, tek büyütmeli; sol yandaki raya ayakla oturur"""
    Z = 118.
    E(yanProfil('yanray', [(-36, 24, 2), (-36, 42, 2), (62, 42, 2), (62, 24, 2)], 4.5, x=17.4), 'celik', pah=1., seg=3); a = onProfil('ayak', [(19, 22, 2), (25, 22, 2), (26, 60, 6), (22, 88, 5), (12, 98, 3), (-12, 98, 3), (-12, 94, 1), (8, 92, 4), (17, 84, 5), (19.4, 58, 4)], -26, 50, n=6); isle(a, *[yanProfil('p', yuvarla([(-14, 50), (4, 50), (4, 84), (-14, 84)], 5), 30, x=26), yanProfil('p', yuvarla([(18, 50), (38, 50), (38, 84), (18, 84)], 5), 30, x=26)]); E(a, 'aluminyum', pah=1.1, seg=3)
    E(torna2('kilit', [(0, 6), (4, 6), (5, 5)], nk(12, 24, 32), nk(12, 60, 32), 24), 'celik', pah=.3); E(yanProfil('kilitk', [(8, 28, 2), (16, 28, 2), (34, 36, 3), (32, 41, 3), (8, 36, 3)], 3, x=29.6), 'celik', pah=.7)
    g = torna('boru', [(-48, 18.6), (-46, 20.4), (62, 20.4), (70, 24.0), (74, 25.4), (104, 25.4), (105, 24.0), (104.4, 22.6)], 64, z=Z); isle(g, *[blok('y', (-34, 50), sorted((s * 19.2, s * 40)), (Z - 5, Z + 5)) for s in (-1, 1)]); E(g, 'aluminyum', pah=.4, aci=30)
    E(onProfil('alt', [(-11, 94, 1), (11, 94, 1), (13, 104, 3), (-13, 104, 3)], -30, 54), 'aluminyum', pah=1.1, seg=3)
    E(torna('gozluk', [(-44, 20.2), (-50, 22.0), (-66, 22.4), (-69, 21.2), (-69, 19.4), (-48, 18.4)], 52, z=Z), 'lastik', pah=0); E(torna('camk', [(-45.4, 18.5), (-46.2, 13), (-46.6, 7), (-46.8, .2)], 48, z=Z), 'camk', pah=0); E(torna('camo', [(100.6, 22.7), (102, 16), (102.8, 8), (103, .2)], 56, z=Z), 'cam', pah=0)
    for i in range(4): E(torna('yiv%d' % i, [(78 + i * 6, 25.3), (78.4 + i * 6, 26.2), (81.4 + i * 6, 26.2), (81.8 + i * 6, 25.3)], 56, z=Z), 'aluminyum', pah=0)
    for yon, uz_ in (((0, 0, 1), 9), ((-1, 0, 0), 9)):
        q = np.array(nk(12, 0, Z), float); d = np.array(yon, float); a = q + d * 19; b = q + d * 60; E(torna2('bask', [(0, 11.4), (3, 11.4), (3.6, 10.4)], a, b, 36), 'aluminyum', pah=0); t = torna2('bas', [(3, 9.8), (3.5, 10.6), (uz_, 10.6), (1.6 + uz_, 9.4)], a, b, 44); x = np.cross(d, (0, 1, 0)); y = np.cross(d, x); isle(t, *[silindir('t', a + d * 5 + (x * math.cos(w) + y * math.sin(w)) * 11.3, a + d * (5 + uz_) + (x * math.cos(w) + y * math.sin(w)) * 11.3, 1.3, 8, 0) for w in np.linspace(0, 2 * np.pi, 18, endpoint=False)]); E(t, 'polimer', pah=0)
    E(torna2('pil', [(0, 8.6), (5, 8.6), (6, 7.4)], nk(36, 18.5, Z + 2), nk(36, 60, Z + 2), 30), 'aluminyum', pah=.3); E(blok('pily', (30, 42), (23.8, 24.9), (Z + 1.3, Z + 2.7)), 'parlak', pah=.2)
def dipcikS(E):
    d = yanProfil('dipcik', [(-58, 50, 4), (-92, 54, 8), (-278, 60, 6), (-286, -54, 7), (-274, -62, 9), (-250, -56, 12), (-206, -30, 40), (-116, 8, 26), (-60, 12, 4)], 33, delik=[yuvarla([(-104, 23), (-196, -8), (-250, -36), (-256, 34), (-110, 37)], 8, 7)]); isle(d, *ikiyan([(-262, 45, 2), (-96, 42, 2), (-96, 46, 2), (-262, 50, 2)], 15.4, 40)); E(d, 'yesil', pah=5.0, seg=5)
    E(kesitLoft('yanak', [(-112, 58, 13, 30, 3), (-122, 62, 20, 35, 3), (-240, 65, 20, 36, 3), (-252, 62, 14, 31, 3)], 48, 28), 'polimer', pah=.8); p = yanProfil('taban', [(-284, 60, 6), (-298, 58, 6), (-303, 10, 40), (-300, -44, 14), (-294, -60, 6), (-281, -63, 5)], 35); isle(p, *[blok('d', (-330, -297.4 - 1.5 * math.sin((z + 62) / 120 * 3.14)), (-30, 30), (z, z + 2.8)) for z in range(-52, 54, 8)]); E(p, 'lastik', pah=2.2, seg=3)
    E(yanProfil('kulak', [(-56, 14, 3), (-56, 52, 2), (-74, 54, 4), (-74, 14, 4)], 35), 'celikk', pah=1.2, seg=3); E(serit('dhalka', [(-236, -44), (-240, -55), (-250, -60), (-260, -56), (-262, -48)], 14, 2.6, sik=18), 'celik', pah=.7)
def sarjorS(E):
    """bakalit: derin boyuna oluklar, koyu çelik ağız"""
    n = 90; R0, C = 345., np.array([119. + 345, 20.]); H = []; dt = 33.
    for i in range(n):
        u_ = i / (n - 1); t = dt * u_ * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; q = super(27.4, 62, 5, 84); u = q[:, 1] / 31; k = np.interp(u_, [.24, .29, .90, .94], [0, 1, 1, 0]); ol = np.exp(-((u + .46) / .20) ** 6) + np.exp(-((u - .20) / .28) ** 6); x = q[:, 0] * (1 - .10 * k * ol * (np.abs(q[:, 0]) > 8)) * np.interp(u_, [0, .18, .20], [.95, .95, 1]); H.append(np.stack([x, -(c[0] + e[0] * q[:, 1]), c[1] + e[1] * q[:, 1]], 1) * .001)
    E(temizle(loft('sarjor', np.array(H), True, (True, True)), 1e-6), 'bakalit', 'sarjor', .8, 3, 40); t = dt * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; d = np.array([math.sin(t), -math.cos(t)]); H = []
    for h, s in ((-7, 1.0), (-6, 1.05), (0, 1.055), (4.4, 1.04), (5.6, .97)): q = super(27.4 * s, 62 * s, 5, 84); H.append(np.stack([q[:, 0], -(c[0] + e[0] * q[:, 1] + d[0] * h), c[1] + e[1] * q[:, 1] + d[1] * h], 1) * .001)
    E(temizle(loft('sarjort', np.array(H), True, (True, True)), 1e-6), 'bakalit', 'sarjor', .6)
def sirtlan():
    from kurt import fisek
    S = Silah('sirtlan'); E = S.ekle; govdeS(E); onS(E); durbunS(E); dipcikS(E); sarjorS(E); fisek(S, 118, 0, 27, 'fisek'); fisek(S, 121, 6, 21, 'fisek')
    kabzaDokulu(E, [(12, 20, 38, 25, 3.2), (2, 17, 39.4, 27, 3.0), (-14, 11.6, 39, 29, 2.8), (-40, 3, 40, 30.4, 2.7), (-70, -7, 42.6, 31.4, 2.7), (-92, -14, 45, 31.4, 2.8), (-98, -15.8, 43, 28.4, 2.9)], on=lambda z: 1.7 * np.exp(-((z + 27) / 5.) ** 2), doku=((-12, -86), 6), mal='yesil'); E(yanProfil('kuyruk', [(-6, 12, 1), (-20, 12, 2), (-28, 8, 3), (-22, 1, 6), (-9, -6, 8), (6, -8, 2), (8, 12, 1)], 20), 'yesil', pah=2.6, seg=4)
    S.nokta = dict(namlu=yer(571, 0, M), kovan=yer(96, -16, 68), sarjor=yer(119, 0, 20), destek=yer(276, 0, 21), gez=yer(-40, 0, 118), arpacik=yer(481, 0, 105), dipcik=yer(-302, 0, 0), kol=yer(100, -40, 64), durbun=yer(-69, 0, 118))
    S.yazi = [('SIRTLAN', 1, 122, 42.5, 44, 6.2, 'kazi'), ('5.45x39', -1, 176 - 54, 15, 28, 3.8, 'kazi'), ('S', -1, 30, 32, 4, 4.5, 'boyab'), ('A', -1, 126, 42, 4, 4.5, 'boyak'), ('KESKİN GÖZ 3x', -1, 88, 118, 26, 3.6, 'boyab')]
    return S
RENK.update(yesil=((.048, .058, .032), .58, 0), celikk=((.028, .029, .032), .46, 1.), camk=((.05, .008, .006), .05, .6))
if __name__ == '__main__':
    t = time.time(); temiz(); S = sirtlan()
    if 'boya' in sys.argv: sb.hazirla(S, uz=1.75); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/w_sirtlan.jpg', ((-90, 6), (55, 20)), uz=1.75, w=1200, h=540, orn=6)
