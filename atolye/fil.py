# Fil: şeritten beslenen ağır makineli. Kalın gövde, açılan üst kapak, solda mermi kutusu ve sarkan şerit, taşıma kolu, oluklu namlu, katlı ayaklar
# Köken: kabzanın üst arkası. Kurma kolu Kurt'taki yerinde (sağda)
from tabanca import *
M = 52.
def govdeF(E):
    g = onProfil('ust', [(-16, 12, 3), (16, 12, 3), (20, 20, 4), (20, 66, 1), (-20, 66, 1), (-20, 20, 4)], -66, 232, n=4); isle(g, blok('kov', (64, 128), (-40, -5), (41, 56)), blok('kanal', (34, 126), (-40, -5), (55.9, 63.4)), blok('tabla', (-10, 196), (-15.6, 40), (63, 90)), silindir('ic', nk(40, 0, M), nk(240, 0, M), 12.4, 36, 0), yanProfil('kes', [(-67, 50), (-67, 80), (-46, 80), (-60, 58)], 60))
    isle(g, *ikiyan([(-40, 24, 3), (54, 24, 3), (62, 34, 3), (-40, 34, 3)], 18.6, 30), *ikiyan([(188, 22, 3), (222, 22, 3), (222, 56, 3), (188, 56, 3)], 18.2, 30), yanProfil('d', [(70, 22, 3), (176, 22, 3), (176, 34, 3), (70, 34, 3)], 12, x=-24.4)); E(g, 'celik', pah=1.0, seg=3)
    for f, z in ((-54, 29), (-54, 56), (176, 46), (176, 24), (62, 44 - 26), (214, 62)):
        for s in (-1, 1): E(percin('p', f, z, s * 20, s, 3.0, 1.1), 'celik', pah=0)
    # besleme tablası: şeridin kaydığı oluklu sac, sayma tırnakları
    t = blok('tabla', (0, 192), (-15, 26), (61.6, 64.4)); isle(t, *[blok('o', (8, 184), (x, x + 4), (63.5, 70)) for x in (-10, 0, 10, 18)], blok('o2', (96, 128), (-7, 7), (60, 70))); E(t, 'parlak', pah=.4)
    for x in (2, 16): E(yanProfil('tirnak', [(70, 63, .5), (70, 69, 2), (92, 69, 2), (96, 63, .5)], 3.2, x=x), 'celik', pah=.5)
    # mekanizma ve kurma kolu
    m = torna('surgu', [(20, 11), (21, 12), (128, 12), (129, 11)], 40, z=M); isle(m, blok('d', (74, 110), (-16, -9.6), (47, 56))); E(m, 'parlak', 'mekanizma', .4); E(yanProfil('kolk', [(90, 56.4, 1), (90, 63, 2), (112, 63, 2), (114, 56.4, 1)], 14, x=-15), 'celik', 'mekanizma', .7); q = np.array([(-16, -101, 60), (-26, -101, 60.4), (-36, -101, 61.6), (-44, -100, 63.6), (-48, -99, 65)]) * .001; E(boru('kol', egri(q, 18), np.interp(np.linspace(0, 1, 18), [0, .45, .6, .9, 1], [4.8, 4.6, 6.2, 6.6, 4.8]) * .001, 20), 'celik', 'mekanizma', .5, 2, 50)
    E(torna2('emn', [(0, 5.6), (2, 5.6), (2.6, 5)], nk(4, 18, 20), nk(4, 60, 20), 24), 'celik', pah=0); E(yanProfil('em', [(1, 17, 2), (22, 15.6, 2), (24, 20, 1.6), (3, 24, 2)], 2.8, x=21.6), 'celik', pah=.6)
    E(serit('korkuluk', [(92, 12), (90, -8), (81, -20), (64, -24), (46, -23), (35, -16), (29, -5), (28, 10)], 14, 2.8, sik=44), 'celik', pah=.9, seg=3); E(serit('tetik', [(51, 16), (49, 5), (50.4, -6), (55.4, -16.5)], 8.4, 4.8, sik=22), 'parlak', 'tetik', 1.3, 3)
def kapakF(E):
    """öne menteşeli kapak: kendi parçası, şarjör değişirken açılır"""
    g = onProfil('kapak', [(-20, 66.4, 1), (20, 66.4, 1), (20, 76, 2), (13, 86, 4), (-13, 86, 4), (-20, 76, 2)], -44, 198, n=4); isle(g, blok('ic', (-38, 192), (-16.6, 16.6), (60, 74)), blok('giris', (60, 176), (10, 40), (60, 75.4)), blok('cikis', (64, 172), (-40, -10), (60, 71))); isle(g, *[yanProfil('o', yuva(f, f + 30, 78.4, 82, 1.6), 60) for f in ()]); isle(g, *[blok('o', (20 + i * 26, 36 + i * 26), (-9, 9), (84.8, 99)) for i in range(6)]); E(g, 'celik', 'kapak', .9, 3)
    E(blok('besle', (70, 168), (-5, 5), (70.6, 74.6)), 'parlak', 'kapak', .8); E(blok('besle2', (100, 126), (-13, 13), (71.6, 74.4)), 'parlak', 'kapak', .8)
    E(silindir('mentese', nk(194, -23, 69), nk(194, 23, 69), 4.6, 24, .8), 'celik', 'kapak', 0); E(yanProfil('mandal', [(-58, 70, 2), (-58, 79, 3), (-44, 84, 3), (-36, 82, 2), (-40, 70, 2)], 25), 'celik', 'kapak', 1.2, 3)
    for i in range(4): E(blok('md', (-56.4 + i * 3.4, -54.6 + i * 3.4), (-11, 11), (78 + i * 1.3, 81.4 + i * 1.3)), 'celik', 'kapak', .3, 1)
    # gez kapağın üstünde
    E(yanProfil('gezt', [(-26, 84), (-26, 93, 3), (-14, 96, 3), (10, 92, 3), (16, 84)], 22), 'celik', 'kapak', 1.1, 3); y = onProfil('gez', [(-10, 92, 1), (10, 92, 1), (10, 110, 2), (-10, 110, 2)], -20, -16.4, n=4); isle(y, blok('d', (-30, 0), (-1.5, 1.5), (104.6, 120))); E(y, 'celik', 'kapak', .5)
    for s in (-1, 1): E(torna2('gv', [(0, 4.4), (3.4, 4.4), (4, 3.8)], nk(-14, s * 11, 97), nk(-14, s * 40, 97), 14), 'celik', 'kapak', 0)
def namluF(E):
    n = torna('namlu', [(228, 17.0), (230, 18.2), (262, 18.2), (266, 15.0), (640, 11.2), (642, 10)], 56, z=M); isle(n, *[silindir('oluk', nk(290, 15.8 * math.sin(a), M + 15.8 * math.cos(a)), nk(560, 13.8 * math.sin(a), M + 13.8 * math.cos(a)), 3.4, 16, 2) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False) + .39]); E(n, 'celikk', pah=.3, aci=26)
    a = torna('agiz', [(634, 12), (636, 14.4), (648, 14.4), (652, 13), (700, 15.6), (703, 14)], 44, z=M, delik=6.0, derin=60); isle(a, *[silindir('d', nk(658 + q * 11, 22 * math.cos(w), M + 22 * math.sin(w)), nk(658 + q * 11, 8 * math.cos(w), M + 8 * math.sin(w)), 3.2, 16, 0) for q in range(3) for w in np.linspace(0, 2 * np.pi, 8, endpoint=False)]); E(a, 'celik', pah=.4)
    E(torna('gazt', [(228, 8.6), (230, 9.4), (500, 9.4), (506, 7), (524, 7), (526, 5.6)], 32, z=27), 'celik', pah=0); E(yanProfil('gazb', [(480, 16, 3), (480, 62, 4), (486, 68, 4), (510, 68, 4), (518, 60, 4), (518, 16, 3)], 25), 'celik', pah=1.6, seg=3); E(torna2('ayarv', [(0, 6.4), (4, 6.4), (5, 5.4)], nk(498, -12, 27), nk(498, -60, 27), 10), 'celik', pah=.4)
    # arpacık
    E(yanProfil('arpt', [(484, 66), (488, 84, 3), (494, 90, 2), (504, 90, 2), (512, 66)], 12), 'celik', pah=1.2, seg=3)
    for s in (-1, 1): E(yanProfil('kulak', [(488, 86), (486, 104, 3), (492, 113, 3), (503, 113, 3), (508, 104, 3), (508, 86)], 2.8, x=s * 8), 'celik', pah=.7)
    E(silindir('arpacik', nk(498, 0, 88), nk(498, 0, 107), 1.3, 14, .2), 'boyab', pah=0)
    # taşıma kolu: yana yatık
    E(onProfil('kolb', [(-12, M + 14, 2), (12, M + 14, 2), (14, M + 24, 4), (-14, M + 24, 4)], 240, 258), 'celik', pah=1.2, seg=3); p = np.array([(-6, 249, M + 20), (-15, 250, M + 29), (-22, 256, M + 37), (-27, 268, M + 42), (-27.5, 300, M + 43), (-27.5, 356, M + 43)]); E(boru('tkol', egri(np.stack([p[:, 0], -p[:, 1], p[:, 2]], 1) * .001, 40), .0042, 18), 'celik', pah=0)
    E(tirtil('tutk', 276, 360, 11, M + 43, 20, .7), 'polimer', pah=0); o = E.__self__.l[-1]; a = noktalar(o); a[:, 0] -= .0275; noktaYaz(o, a)
def kundakF(E):
    """altta ısı siperli polimer el kundağı"""
    def el(q, f): x, z = q.T; b = .05 * np.cos((f - 236) / 17 * np.pi) * np.clip(-z / 14, 0, 1) * np.interp(f, [240, 252, 380, 392], [0, 1, 1, 0]); return np.c_[x * (1 + .5 * b), z * (1 + b)]
    h = kesitLoft('elk', [(233, 32, 46, 48, 3.6), (238, 31, 52, 53, 3.6), (300, 31, 51, 52, 3.5), (384, 33, 46, 48, 3.4), (396, 35, 38, 42, 3.2)], 64, 80, fn=el); isle(h, silindir('o', nk(220, 0, M), nk(420, 0, M), 21, 48, 0), blok('ust', (220, 420), (-60, 60), (M - 2, 120)), silindir('o2', nk(220, 0, 27), nk(420, 0, 27), 11, 30, 0))
    for i in range(5): isle(h, *ikiyan(yuvarla([(250 + i * 27, 34), (266 + i * 27, 34), (272 + i * 27, 45), (256 + i * 27, 45)], 2.4), 18, 40))
    E(h, 'yesil', pah=1.2, seg=3, aci=42); s_ = torna('siper', [(236, 20.6), (237, 21.8), (394, 20.4), (395, 19.4)], 56, z=M); isle(s_, torna('ic', [(230, 19.4), (400, 18.2)], 48, z=M), blok('alt', (200, 420), (-40, 40), (0, M + 4))); isle(s_, *[silindir('d', nk(f, 10 * math.cos(w), M + 10 * math.sin(w)), nk(f, 30 * math.cos(w), M + 30 * math.sin(w)), 4.2, 16, 0) for f in range(272, 390, 18) for w in np.radians([35, 145])]); E(s_, 'celik', pah=.4)
def ayakF(E):
    E(onProfil('ayakb', [(-20, 14, 3), (20, 14, 3), (20, 2, 4), (-20, 2, 4)], 440, 466), 'celik', pah=1.6, seg=3); E(torna('ayakh', [(436, 11), (437, 12.6), (469, 12.6), (470, 11)], 36, z=27 - 4), 'celik', pah=0)
    for s in (-1, 1): # öne katlı: el kundağını boş bırakır
        E(silindir('ayak', nk(452, s * 22, 8), nk(596, s * 21, 19), 5.4, 22, .8), 'celik', pah=0); E(silindir('ayak2', nk(592, s * 21, 18.7), nk(634, s * 20.6, 22), 4.0, 20, .5), 'parlak', pah=0); E(silindir('bilezik', nk(584, s * 21.1, 18), nk(598, s * 21, 19.2), 6.8, 22, 1.2), 'celik', pah=0); E(yanProfil('pabuc', [(630, 27, 3), (642, 27, 3), (647, 18, 3), (640, 13, 3), (629, 17, 3)], 13, x=s * 20.6), 'celik', pah=1.4, seg=3); E(silindir('mil', nk(452, s * 15, 8), nk(452, s * 29, 8), 4.2, 20, .8), 'parlak', pah=0)
def dipcikF(E):
    E(onProfil('baglanti', [(-17, 18, 4), (17, 18, 4), (18.6, 40, 4), (17, 62, 4), (-17, 62, 4), (-18.6, 40, 4)], -80, -65), 'celik', pah=1.2, seg=3)
    d = yanProfil('dipcik', [(-78, 62, 4), (-98, 68, 10), (-296, 70, 6), (-304, -62, 8), (-292, -72, 10), (-262, -66, 14), (-216, -18, 30), (-116, 12, 20), (-78, 17, 4)], 36, delik=[yuvarla([(-150, 26), (-252, 6), (-270, -24), (-274, 30), (-156, 34)], 6, 6)]); isle(d, *ikiyan([(-284, 42, 3), (-104, 42, 3), (-104, 54, 3), (-284, 54, 3)], 16.8, 40)); E(d, 'yesil', pah=5.0, seg=5)
    E(kesitLoft('yanak', [(-124, 67, 12, 32, 3), (-132, 69, 16, 37, 3), (-262, 70, 16, 38, 3), (-272, 68, 12, 32, 3)], 48, 26), 'polimer', pah=.8); p = yanProfil('taban', [(-302, 70, 6), (-317, 68, 6), (-322, 10, 44), (-320, -52, 14), (-314, -70, 6), (-300, -73, 5)], 38); isle(p, *[blok('d', (-350, -316.6 - 1.6 * math.sin((z + 72) / 140 * 3.14)), (-30, 30), (z, z + 2.8)) for z in range(-62, 64, 8)]); E(p, 'lastik', pah=2.4, seg=3)
    E(serit('omuzd', [(-300, 70), (-306, 77), (-322, 77), (-334, 72)], 30, 3.2, sik=20), 'celik', pah=1.)
def kutuF(E, S):
    """100'lük kutu, gövdenin altında sola taşar; şerit yandan yukarı girer"""
    E(yanProfil('kutuk', [(84, 14, 1), (82, -6, 3), (88, -13, 3), (176, -13, 3), (182, -6, 3), (180, 14, 1)], 32), 'celik', pah=1.3, seg=3)
    g = onProfil('sarjor', [(-20, -16, 5), (60, -16, 5), (62, -30, 6), (60, -116, 12), (48, -126, 10), (-10, -126, 10), (-22, -114, 10), (-23, -30, 6)], 80, 184, n=6); isle(g, *[yanProfil('o', yuva(f, f + 14, -108, -40, 4), 8, x=x) for f in (94, 120, 146) for x in (64.6, -25.6)]); isle(g, *[blok('o', (92, 172), (x, x + 6), (-130, -124.6)) for x in (0, 14, 28)]); E(g, 'yesil', 'sarjor', 1.8, 3)
    k = onProfil('sarjort', [(-24, -12, 3), (36, -12, 2), (36, -24, 2), (-24, -24, 3)], 77, 187, n=4); E(k, 'celik', 'sarjor', 1.2, 3); E(onProfil('agizk', [(35, -11, 2), (41, -11, 1), (41, -24, 1), (35, -24, 1)], 88, 176), 'celik', 'sarjor', .8); E(onProfil('agizd', [(55, -9, 1), (61, -9, 2), (64, -28, 2), (58, -28, 1)], 84, 180), 'celik', 'sarjor', .8)
    for f in (108, 156): E(yanProfil('toka', [(f - 9, -20, 2), (f + 9, -20, 2), (f + 9, -42, 3), (f - 9, -42, 3)], 3, x=-24.4), 'celik', 'sarjor', .7); E(silindir('tokam', nk(f - 10, -25, -24), nk(f + 10, -25, -24), 2.4, 14, .4), 'parlak', 'sarjor', 0)
    E(serit('tutamak', [(104, -125), (106, -134), (116, -138), (148, -138), (158, -134), (160, -125)], 13, 3.4, sik=30, x=18), 'polimer', 'sarjor', .9)
    from kurt import fisek; L = egri(np.array([(-7, 69.4, 0), (14, 69.4, 0), (26, 69.0, 0), (38, 64, 0), (47, 53, 0), (50.5, 38, 0), (50.5, 16, 0), (49.5, -8, 0), (48.5, -24, 0)], float), 12)
    for x, z, _ in L:
        fisek(S, 138, x, z, 'fisek', 5.7, 48, 20); E(torna('halkaf', [(118, 6.0), (118.4, 6.7), (129, 6.7), (129.4, 6.0)], 18, x=x, z=z), 'celik', 'fisek', 0)
    for (x0, z0, _), (x1, z1, _) in zip(L[:-1], L[1:]): E(silindir('baglaf', nk(122.5, x0, z0) if 0 else nk(123.6, x0 * .6 + x1 * .4, z0 * .6 + z1 * .4), nk(123.6, x0 * .4 + x1 * .6, z0 * .4 + z1 * .6), 4.4, 10, .2), 'celik', 'fisek', 0)
def fil():
    S = Silah('fil'); E = S.ekle; govdeF(E); kapakF(E); namluF(E); kundakF(E); ayakF(E); dipcikF(E); kutuF(E, S)
    kabzaDokulu(E, [(12, 17, 40, 25, 3.4), (2, 15.6, 41, 27.2, 3.1), (-12, 11.6, 40, 29, 2.9), (-40, 3, 41, 30.6, 2.8), (-70, -6.4, 43.4, 31.4, 2.8), (-92, -13.4, 45.6, 31.4, 2.9), (-99, -15.6, 44, 28.6, 3.0)], on=lambda z: 1.6 * np.exp(-((z + 26) / 5.) ** 2), doku=((-10, -86), 6), mal='polimer'); E(yanProfil('kuyruk', [(-6, 13, 1), (-24, 16, 3), (-33, 12, 3.5), (-25, 3, 6), (-9, -6, 8), (6, -8, 2), (8, 13, 1)], 22), 'polimer', pah=3., seg=4)
    S.nokta = dict(namlu=yer(705, 0, M), kovan=yer(96, -22, 49), sarjor=yer(132, 20, -70), destek=yer(300, 0, 5), gez=yer(-18, 0, 104), arpacik=yer(498, 0, 107), dipcik=yer(-321, 0, 0), kol=yer(100, -40, 64), mentese=yer(194, 0, 69))
    S.yazi = [('FİL', 1, 6, 48, 30, 11, 'boyab'), ('7.62x51', 1, 40, 47, 28, 5, 'boyab'), ('100', 1, 132, -32, 24, 8, 'boyab'), ('100', -1, 132, -32, 24, 8, 'boyab'), ('FİL', -1, 6, 48, 30, 11, 'boyab'), ('S', 1, -10, 19.6, 4, 4, 'boyab'), ('A', 1, 30, 16, 4, 4, 'boyak')]
    return S
RENK.update(yesil=((.048, .058, .032), .58, 0), celikk=((.028, .029, .032), .46, 1.))
if __name__ == '__main__':
    t = time.time(); temiz(); S = fil()
    if 'boya' in sys.argv: sb.hazirla(S, uz=2.0); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/w_fil.jpg', ((-90, 6), (55, 20)), uz=2.05, w=1200, h=520, orn=6)
