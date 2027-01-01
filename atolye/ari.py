# Arı: saldıranların hafif makinelisi. Boru gövde, delikli namlu kılıfı, kızıl bakalit kabza ve el kundağı, katlanan çubuk dipçik, düz uzun şarjör
# Köken: kabzanın üst arkası (öteki silahlarla aynı)
from tabanca import *
M = 52.
def bakalit(c, desen=0):
    """koyu kızıl kahverengi, içinde bulanık damarlar olan parlak reçine"""
    g1, g2, g3, g4 = sb.G(c.p * [1, .5, 1], .022, 5, 411), sb.G(c.p, .0045, 4, 412), sb.G(c.p, .0008, 2, 413), sb.G(c.p * [1, .35, 1] + .01 * sb.G(c.p, .03, 3, 415)[:, None], .009, 3, 414); t = np.clip(.5 + .7 * g1 + .35 * g4, 0, 1); a = sb.srgb('7c3317') * t[:, None] + sb.srgb('3c150c') * (1 - t)[:, None]; a = a * (1 + .10 * g2 + .05 * g3)[:, None]; w = sb.asinma(c, .66); a = a * (1 - .5 * w)[:, None] + sb.srgb('9a5a35') * (.5 * w)[:, None]; h = .000008 * g3; r = .30 + .05 * g1 + .05 * g2 + .16 * w + .10 * sb.cizik(c, 416)
    if desen: u, v = (c.p[:, 1] + c.p[:, 2]) / .0026, (c.p[:, 1] - c.p[:, 2]) / .0026; q = np.minimum(np.abs((u % 1) - .5), np.abs((v % 1) - .5)) * 2; h = h + .00034 * sb.yum(.05, .75, q); a = a * (.62 + .44 * sb.yum(.1, .8, q))[:, None]; r = r + .08
    return sb.bitir(c, a, r, 0 * r, h, .4, '5b4632', .04)
sb.SM.update(bakalit=bakalit, bakalitd=lambda c: bakalit(c, 1)); RENK.update(bakalit=((.17, .035, .012), .3, 0), bakalitd=((.15, .03, .011), .4, 0))
def govdeR(E):
    g = torna('boru', [(-66, 16.6), (-64, 18.4), (178, 18.4), (180, 17.4)], 56, z=M); isle(g, silindir('ic', nk(-54, 0, M), nk(190, 0, M), 15.2, 40, 0), blok('kov', (64, 112), (-30, -5), (M - 7.5, M + 9)), blok('kanal', (84, 160), (12, 30), (56.4, 62.0))); E(g, 'celik', pah=.5)
    for f in (-58, 20, 172): E(torna('kusak', [(f - 4, 18.3), (f - 3.4, 19.3), (f + 3.4, 19.3), (f + 4, 18.3)], 56, z=M), 'celik', pah=0)
    k = torna('kapakb', [(-82, 9), (-80, 13), (-76, 15.6), (-75, 18.9), (-66, 18.9), (-65, 18)], 56, z=M); isle(k, *[silindir('t', nk(-80, 19.6 * math.cos(w), M + 19.6 * math.sin(w)), nk(-60, 19.6 * math.cos(w), M + 19.6 * math.sin(w)), 1.6, 10, 0) for w in np.linspace(0, 2 * np.pi, 20, endpoint=False)]); E(k, 'celik', pah=.35)
    # alt kasa: bükme sac, kenarı kaynaklı
    a = yanProfil('alt', [(-62, 42, 1), (-62, 20, 6), (-50, 10, 7), (-8, 7.5, 3), (64, 7.5, 2), (86, 5, 3), (94, -4, 3), (150, -6, 3), (160, 8, 6), (164, 42, 1)], 27); isle(a, silindir('oy', nk(-90, 0, M), nk(200, 0, M), 17.9, 48, 0), *ikiyan([(-44, 17, 3), (60, 15, 3), (60, 26, 3), (-44, 28, 3)], 12.7, 30), blok('sy', (102, 142), (-12, 12), (-30, 30))); E(a, 'celik', pah=1.3, seg=3)
    y = yanProfil('yuva', [(96, 8, 2), (95, -32, 3), (100, -37, 3), (143, -39, 3), (149, -33, 3), (152, 8, 3)], 30.5); isle(y, blok('sy', (103, 141.5), (-12, 12), (-60, 20)), *ikiyan([(104, -28, 2), (141, -30, 2), (142, -2, 2), (104, -2, 2)], 14.4, 30)); E(y, 'celik', pah=1.4, seg=3)
    # mekanizma
    m = torna('surgu', [(46, 12.6), (47, 14.4), (150, 14.4), (151, 13.2)], 40, z=M); isle(m, blok('d', (72, 108), (-18, -12.2), (M - 4, M + 4))); E(m, 'parlak', 'mekanizma', .4); E(blok('tirnakc', (98, 116), (-15.1, -12.4), (M - 2.4, M + 2.6)), 'celik', 'mekanizma', .5)
    E(silindir('kolm', nk(141, 12, 59.2), nk(141, 25, 59.2), 3.6, 20, .3), 'celik', 'mekanizma', 0); t = torna2('kolt', [(0, 4.2), (1, 5.4), (6, 5.0), (19, 6.6), (22, 6.0), (23.5, 4.2)], nk(141, 22, 59.2), nk(141, 60, 59.2), 30); E(t, 'celik', 'mekanizma', 0)
    for f, z, r in ((-46, 22, 3.6), (22, 21, 2.6), (52, 20, 2.6), (156, 16, 3.2)):
        for s in (-1, 1): E(torna2('pim', [(0, r), (1.1, r), (1.6, r - .5)], nk(f, s * 12.4, z), nk(f, s * 40, z), 22), 'parlak' if r < 3 else 'celik', pah=0)
    E(torna2('emm', [(0, 5.4), (2.0, 5.4), (2.5, 4.8)], nk(2, 13, 21), nk(2, 40, 21), 24), 'celik', pah=0); E(yanProfil('em', [(-1, 18, 2), (20, 16.6, 2), (22, 20.6, 1.6), (1, 24.6, 2)], 2.6, x=16.2), 'celik', pah=.6)
    E(yanProfil('sarjorm', [(84, 4, 2), (92, 2, 2), (93, -30, 2), (88, -35, 2), (82, -27, 3)], 16), 'celik', pah=1.2, seg=3)
    E(serit('korkuluk', [(88, 6), (86, -9), (78, -20.5), (62, -24), (46, -23), (35, -16), (29, -5), (28, 8)], 13.4, 2.6, sik=44), 'celik', pah=.8, seg=3); E(serit('tetik', [(51, 14), (49, 4), (50.4, -6), (55.4, -15.5)], 7.6, 4.4, sik=22), 'parlak', 'tetik', 1.2, 3)
def onR(E):
    """delikli soğutma kılıfı, altında bakalit el kundağı"""
    k = torna('kilif', [(176, 15.4), (177, 16.4), (330, 16.4), (331, 15.4)], 56, z=M); isle(k, silindir('ic', nk(170, 0, M), nk(340, 0, M), 14.4, 40, 0))
    for j, w in enumerate(np.radians([20, 55, 90, 125, 160])):
        for i in range(6 if j % 2 == 0 else 5): f = 194 + i * 23 + (0 if j % 2 == 0 else 11.5); isle(k, silindir('d', nk(f, 8 * math.cos(w), M + 8 * math.sin(w)), nk(f, 26 * math.cos(w), M + 26 * math.sin(w)), 5.0, 18, 0))
    E(k, 'celik', pah=.45, aci=40); E(torna('namlu', [(150, 8.6), (326, 8.2), (328, 7.4), (352, 7.4)], 40, z=M), 'parlak', pah=0)
    def el(q, f): x, z = q.T; b = .07 * np.cos((f - 200) / 15.5 * np.pi) * np.clip(-z / 10, 0, 1) * np.interp(f, [190, 200, 292, 302], [0, 1, 1, 0]); return np.c_[x * (1 + .4 * b), z * (1 + b)]
    h = kesitLoft('elk', [(180, 42, 30, 37, 3.2), (184, 41, 36, 42, 3.2), (240, 40, 38, 43.5, 3.2), (300, 41, 35, 42, 3.2), (307, 43, 26, 36, 3.0)], 60, 70, fn=el); isle(h, silindir('o', nk(170, 0, M), nk(330, 0, M), 16.5, 48, 0), blok('ust', (170, 330), (-40, 40), (M + 4, 100))); isle(h, *ikiyan(yuva(196, 290, 42.6, 45.8, 1.5), 19.6, 40)); E(h, 'bakalit', pah=1.0, seg=3, aci=45)
    for f in (192, 296): E(torna2('v', [(0, 4), (1, 4), (1.4, 3.4)], nk(f, 0, 24), nk(f, 0, 0), 20), 'celik', pah=0) if 0 else None
    E(torna('bilezik', [(308, 17.6), (310, 18.8), (324, 18.8), (326, 17.6)], 56, z=M), 'celik', pah=0)
    a = torna('agiz', [(346, 9.0), (348, 11.8), (380, 11.8), (383, 10.2)], 40, z=M, delik=4.8, derin=34); isle(a, *[yanProfil('d', yuvarla([(354 + 9 * i, M + 2), (359 + 9 * i, M + 2), (361 + 9 * i, 80), (356 + 9 * i, 80)], 1), 60) for i in range(3)]); E(a, 'celik', pah=.5)
    # kayış halkası, dipte
    E(serit('kayisl', [(312, 32), (316, 24), (326, 22), (334, 27), (333, 36)], 3.0, 3.0, 17.6, sik=18), 'celik', pah=.7)
def nisanR(E):
    E(yanProfil('arpt', [(306, 66), (308, 76, 2), (314, 82, 2), (328, 82, 2), (332, 66)], 15), 'celik', pah=1.1, seg=3)
    h = torna('kulak', [(312, 9.0), (313, 10.0), (327, 10.0), (328, 9.0)], 40, z=91); isle(h, silindir('d', nk(300, 0, 91), nk(340, 0, 91), 8.0, 36, 0), blok('u', (300, 340), (-3, 3), (97, 110))); E(h, 'celik', pah=.3); E(silindir('arpacik', nk(320, 0, 80), nk(320, 0, 92.2), 1.25, 14, .2), 'boyab', pah=0)
    E(yanProfil('gezt', [(-34, 66), (-34, 76, 3), (-28, 80, 3), (-8, 80, 3), (-2, 66)], 19), 'celik', pah=1.1, seg=3); y = onProfil('gez', [(-7.4, 78, 1), (7.4, 78, 1), (8, 93, 3), (4, 97, 2), (-4, 97, 2), (-8, 93, 3)], -22, -18.6, n=4); isle(y, silindir('d', nk(-50, 0, 91), nk(20, 0, 91), 2.5, 20, 0)); E(y, 'celik', pah=.5)
    for s in (-1, 1): E(yanProfil('gezk', [(-30, 78), (-28, 92, 4), (-20, 99, 4), (-12, 92, 4), (-10, 78)], 2.2, x=s * 10), 'celik', pah=.6)
def dipcikR(E):
    """iki çelik çubuk ve kıvrık omuzluk"""
    E(onProfil('mafsal', [(-15, 30, 5), (15, 30, 5), (15, 20, 4), (-15, 20, 4)], -78, -58), 'celik', pah=1.4, seg=3)
    for s in (-1, 1): p = np.array([(-58, s * 18.6, 30), (-80, s * 19.4, 31), (-120, s * 19.6, 33), (-200, s * 19.6, 34), (-246, s * 19.4, 34), (-258, s * 18.6, 28), (-262, s * 17.6, 14)]); E(boru('cubuk', egri(np.stack([p[:, 1], -p[:, 0], p[:, 2]], 1) * .001, 60), .0042, 20), 'celik', pah=0); E(torna2('dm', [(0, 8), (4, 8), (5, 7)], nk(-64, s * 15, 30), nk(-64, s * 40, 30), 28), 'celik', pah=0)
    o = yanProfil('omuz', [(-252, 44, 5), (-262, 46, 5), (-270, 20, 30), (-268, -42, 12), (-262, -58, 5), (-254, -56, 4), (-260, -38, 10), (-261, 18, 30)], 44); isle(o, *[blok('y', (-290, -240), (-9, 9), (z, z + 15)) for z in (-34, -12, 10)]); E(o, 'celik', pah=1.6, seg=3); E(silindir('kiris', nk(-196, -19.6, 34), nk(-196, 19.6, 34), 3.4, 18, .2), 'celik', pah=0)
    E(kesitLoft('yanak', [(-118, 35, 12, 47, 3.4), (-122, 35, 15, 50, 3.4), (-186, 35, 15, 50, 3.4), (-190, 35, 12, 47, 3.4)], 48, 20), 'bakalit', pah=.9)
def sarjorR(E, S):
    """düz, iki sıra 9 mm; sacında uzun oluklar ve sayma delikleri"""
    K = lambda z: 122 - (z - 6) * .035; n = 90; H = []
    for i in range(n):
        u = i / (n - 1); z = 14 - 178 * u; q = super(22.8, 35.5, 7, 76); y = q[:, 1] / 17.75; k = np.interp(z, [-150, -146, -48, -44], [0, 1, 1, 0]); ol = np.exp(-((y - .36) / .13) ** 4) + np.exp(-((y + .36) / .13) ** 4); x = q[:, 0] * (1 - .13 * k * ol * (np.abs(q[:, 0]) > 7)); H.append(np.stack([x, -(K(z) + q[:, 1]), np.full(76, z)], 1) * .001)
    E(duzelt(temizle(loft('sarjor', np.array(H), True, (True, True)), 1e-6)), 'celik', 'sarjor', .5, 2, 40)
    E(dikLoft('sarjort', [(-158, K(-158), 37.5, 24.8, 7), (-160, K(-160), 39, 26.2, 7), (-167, K(-167), 39, 26.2, 7), (-169, K(-169), 37, 24.4, 7)], 76), 'bakalit', 'sarjor', .6)
    for i in range(6):
        z = -58 - i * 16.5
        for s in (-1, 1): E(torna2('gos', [(0, 2.3), (.5, 2.3), (.5, 1.7), (.15, 1.6)], nk(K(z), s * 11.0, z), nk(K(z), s * 40, z), 16), 'pirinc', 'sarjor', 0)
    from kurt import fisek; fisek(S, 122, -2.0, 19.5, 'fisek', 4.9, 19, 9); fisek(S, 121.6, 2.6, 14.6, 'fisek', 4.9, 19, 9)
def ari():
    S = Silah('ari'); E = S.ekle; govdeR(E); onR(E); nisanR(E); dipcikR(E); sarjorR(E, S)
    kabzaDokulu(E, [(10, 17, 38, 25, 3.2), (2, 15.6, 40, 27.2, 3.0), (-12, 11.6, 39.4, 29, 2.8), (-40, 3, 40.4, 30.4, 2.7), (-70, -6.4, 42.6, 31.4, 2.7), (-90, -12.8, 44.6, 31.4, 2.8), (-97, -15, 42, 28, 2.9)], on=lambda z: 1.6 * np.exp(-((z + 26) / 5.) ** 2), doku=((-12, -84), 6), mal='bakalit'); [o.__setitem__('mal', 'bakalitd') for o in S.l if o.name.split('.')[0] == 'doku']
    E(yanProfil('kuyruk', [(-6, 12, 1), (-24, 15, 3), (-32, 11, 3.5), (-25, 3, 6), (-9, -6, 8), (6, -8, 2), (8, 12, 1)], 20), 'celik', pah=2.6, seg=4)
    S.nokta = dict(namlu=yer(385, 0, M), kovan=yer(88, -20, 54), sarjor=yer(122, 0, -36), destek=yer(244, 0, 21), gez=yer(-20, 0, 91), arpacik=yer(320, 0, 92.2), dipcik=yer(-268, 0, 0), kol=yer(141, 30, 59))
    S.yazi = [('ARI', 1, 10, 21.5, 20, 6.4, 'kazi'), ('9x19', -1, 24, 21, 22, 4.4, 'kazi'), ('No 1187', -1, 122, -16, 24, 4.2, 'kazi'), ('S', 1, -14, 22, 4, 3.6, 'boyab'), ('A', 1, 28, 18.4, 4, 3.6, 'boyak')]
    return S
if __name__ == '__main__':
    t = time.time(); temiz(); S = ari()
    if 'boya' in sys.argv: sb.hazirla(S, uz=1.5); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/w_ari.jpg', ((-90, 6), (60, 18)), uz=1.5, w=1200, h=580, orn=8)
