# Kurt: ahşap kundaklı, gaz pistonlu piyade tüfeği (7.62)
from silahalet import *
def kurt():
    S = Silah('kurt'); E = S.ekle
    # gövde
    g = yanProfil('govde', [(-62, 20, 3), (-62, 50, 1), (200, 50, 1), (206, 44, 2), (206, 20, 2), (198, 10, 4), (-44, 10, 4)], 31); isle(g, *[blok('d', (92, 148), sorted((y * 14.6, y * 30)), (22, 33)) for y in (-1, 1)]); E(g, 'celik', pah=.9)
    E(yanProfil('tk', [(166, 12, 2), (166, 53, 1), (206, 53, 1), (206, 12, 2)], 35), 'celik', pah=.9)
    for f, z in ((176, 24), (176, 42), (195, 33), (-46, 24), (-46, 41), (36, 16), (72, 16)):
        for y in (-1, 1): E(percin('p', f, z, y * (17.5 if f > 160 else 15.5), y), 'celik', pah=0)
    for f, z in ((20, 33), (52, 33)):
        for y in (-1, 1): E(vida('pim', f, z, y * 15.5, y, 3.1, .8, 'yok'), 'parlak', pah=0)
    # emniyet mandalı (sağ yan)
    E(yanProfil('mandal', [(-22, 38, 3), (-22, 50, 5), (-8, 52, 4), (62, 48.5, 6), (116, 40.5, 2), (124, 36, 2), (120, 31.5, 2), (108, 33, 3), (58, 39, 6), (-8, 39, 4)], 1.5, x=-16.6), 'celik', pah=.35); E(yanProfil('mandalt', [(110, 32.5, 1), (122, 32, 1), (122, 36, 1), (110, 37, 1)], 6, x=-19.5), 'celik', pah=.6); E(vida('mv', -13, 45, -17.2, -1, 4.6, 1.3, 'yok'), 'celik', pah=0)
    # üst kapak: enine takviyeli, sağ üstte kovan boşluğu
    def kap(q, f): r = sum(np.exp(-((f - k) / 4.) ** 4) for k in (0, 26, 52)); u = 1 + .040 * r; z = q[:, 1]; return np.c_[q[:, 0] * u, np.where(z < 0, z * 0 - 1, z * u)]
    k = kesitLoft('kapak', [(-60, 50, 58, 28, 2.6), (-57, 50, 62, 30.4, 2.6), (127, 50, 62, 30.6, 2.6), (129, 50, 60, 29, 2.6)], 48, 90, fn=kap); isle(k, blok('d1', (66, 126), (-20, -2.5), (56, 80)), blok('d2', (-6, 126), (-20, -11), (40, 57.4))); E(k, 'celik', pah=.35, aci=40)
    # mekanizma: sürgü ve kurma kolu (sağda)
    m = torna('surgu', [(4, 9), (5, 10.2), (124, 10.2), (125, 9)], 36, z=62); isle(m, blok('d', (40, 96), (-14, -7.6), (57, 67))); E(m, 'parlak', 'mekanizma', .4)
    E(yanProfil('kolk', [(92, 53, 2), (92, 65, 3), (112, 65, 3), (114, 53, 2)], 11, x=-13), 'celik', 'mekanizma', .8); q = np.array([(-14, -103, 59.5), (-22, -103, 60), (-32, -102, 61.5), (-40, -100, 64.5), (-43, -99, 66.5)]) * .001; E(boru('kol', egri(q, 16), np.interp(np.linspace(0, 1, 16), [0, .6, .85, 1], [4.6, 4.1, 5.2, 4.2]) * .001, 18), 'celik', 'mekanizma', .8, 2, 50)
    # arka gez
    E(yanProfil('gez', [(128, 48), (128, 74, 2), (136, 83, 3), (162, 86, 8), (188, 77, 4), (196, 70, 2), (196, 48)], 23), 'celik', pah=.9); y = yanProfil('gezl', [(138, 85.6), (184, 82.4), (185, 84.8), (142, 88.6, 1), (138, 93.5, 1), (135, 93.5, 1), (135, 86)], 13.5); isle(y, blok('d', (130, 143), (-1.1, 1.1), (90.6, 99))); E(y, 'celik', pah=.35); E(blok('gezs', (158, 166), (-9.2, 9.2), (83.5, 87.4)), 'celik', pah=.7)
    # gaz borusu, namlu ve üst/alt el kundağı
    E(torna('gazb', [(184, 9), (352, 9)], 32, z=84), 'celik'); E(torna('namlu', [(150, 9.6), (346, 9.2), (348, 7.6), (470, 7.4), (531, 7.2)], 40, z=58), 'celik')
    def ustk(q, f): z = q[:, 1]; return np.c_[q[:, 0], np.where(z < -3, -3 + (z + 3) * .06, z)]
    u = kesitLoft('ustel', [(199, 80, 36, 34, 2.4), (203, 80, 42, 39, 2.4), (235, 80, 43, 41, 2.5), (290, 80, 42, 39.5, 2.4), (302, 80, 39, 37, 2.4)], 40, 26, fn=ustk); isle(u, *[yanProfil('d', yuva(f, f + 18, 88, 93, 2.4), 80) for f in (218, 246, 274)]); E(u, 'ahsap', pah=1.0, seg=3)
    def altk(q, f): x, z = q.T; b = np.exp(-((f - 268) / 26) ** 2); s = 1 + .10 * b * np.exp(-((z + 6) / 11) ** 2) - .055 * np.exp(-((z - 8) / 4.5) ** 2) * np.interp(f, [212, 226, 292, 303], [0, 1, 1, 0]); return np.c_[x * s, np.minimum(z, 21)]
    E(kesitLoft('altel', [(207, 51, 40, 37, 3.0), (212, 51, 45, 42, 3.0), (240, 50, 47, 46, 3.0), (270, 49, 49, 48, 3.0), (300, 50, 46, 44, 3.0), (307, 51, 42, 40, 3.0)], 52, 40, fn=altk), 'ahsap', pah=1.0, seg=3)
    b = kesitLoft('kelepce', [(306, 51, 47, 45, 3.2), (318, 51, 45, 42, 3.2)], 40); E(b, 'celik', pah=.9); E(yanProfil('kelepceu', [(298, 72), (298, 100, 6), (311, 100, 6), (311, 72)], 26), 'celik', pah=1.); E(silindir('halka1', nk(312, 23, 42), nk(312, 30, 42), 3.2), 'celik', pah=0)
    E(serit('kayisl', [(306, 30), (310, 24), (320, 22), (330, 26), (331, 36), (326, 43)], 3.2, 3.2, 27.5, sik=20), 'celik', pah=.8)
    # gaz bloğu, harbi, arpacık
    E(yanProfil('gazblok', [(334, 46, 2), (334, 69, 1), (326, 75, 2), (326, 95, 5), (350, 95, 5), (374, 70, 4), (374, 46, 3)], 20), 'celik', pah=1.8, seg=3); E(silindir('gazv', nk(338, -14, 84), nk(338, 14, 84), 2.6), 'parlak', pah=0); E(torna('harbi', [(314, 2.3), (512, 2.3), (513, 3.2), (518, 3.2), (519, 2.2)], 16, z=43), 'parlak')
    E(yanProfil('arpt', [(470, 40, 3), (470, 70, 3), (480, 78, 2), (482, 100, 1), (500, 100, 1), (501, 78, 2), (508, 70, 3), (508, 40, 3)], 18), 'celik', pah=1.8, seg=3)
    for y in (-1, 1): E(yanProfil('kulak', [(480, 97), (478, 108, 3), (482, 119, 4), (493, 122, 5), (503, 116, 4), (504, 104, 3), (502, 97)], 2.8, delik=[daire(491, 108.5, 4.2, 18)], x=y * 7.6), 'celik', pah=.7)
    E(silindir('arpacik', nk(491, 0, 98), nk(491, 0, 112.5), 1.15, 14, .2), 'celik', pah=0)
    # alev gizleyen: üç yarıklı
    a = torna('agiz', [(526, 9.6), (528, 11.2), (572, 11.2), (574, 10.0)], 40, z=58, delik=4.4, derin=40); isle(a, *[yanProfil('d', yuvarla([(540 + 10 * i, 60), (544.5 + 10 * i, 60), (548.5 + 10 * i, 72), (544 + 10 * i, 72)], 1.4), 60) for i in range(3)]); E(a, 'celik', pah=.5); E(torna('agizh', [(519, 9), (520, 10), (526, 10), (527, 9)], 6, z=58), 'celik', pah=.4)
    # dipçik
    E(kesitLoft('dipcik', [(-55, 31, 37, 26, 3.2), (-64, 30.5, 41, 29, 3.2), (-84, 29.5, 44, 31, 3.0), (-120, 26, 58, 34, 2.8), (-180, 20, 80, 37, 2.7), (-240, 13, 103, 38, 2.7), (-287, 8, 117, 37, 2.8)], 52, 44), 'ahsap', pah=1.2, seg=3); E(kesitLoft('dipplaka', [(-286.5, 8, 118.5, 38.5, 2.8), (-291, 8, 118.5, 38.5, 2.8), (-293.5, 8, 114, 34.5, 2.8)], 52), 'celik', pah=.8)
    for z in (38, -28): E(torna2('dv', [(0, 4.4), (.8, 4.4), (1.2, 3.6)], nk(-293.2, 0, z), nk(-320, 0, z), 20), 'parlak', pah=0)
    E(yanProfil('kuyruk', [(-60, 46), (-60, 53, 1), (-108, 57, 2), (-112, 55, 2), (-112, 50), (-84, 46)], 15), 'celik', pah=.8); E(serit('dhalka', [(-236, -36), (-238, -48), (-248, -54), (-258, -50), (-260, -40)], 16, 2.6, sik=18), 'celik', pah=.7)
    # kabza: yanları kesme desenli
    def kb(q, z): x, y = q.T; return np.c_[x, y + 1.3 * np.sin((z + 8) / 24 * 6.28) * (y > 0) * np.interp(z, [-88, -76, -14, -4], [0, 1, 1, 0])]
    E(dikLoft('kabza', [(12, 21, 35, 25, 3.0), (2, 18, 38, 27, 2.8), (-14, 12.5, 36.5, 28.5, 2.7), (-40, 4, 37, 30, 2.7), (-70, -6, 40, 31, 2.7), (-92, -13.5, 43.5, 31, 2.8), (-97, -15, 41, 28, 2.8)], 44, 50, fn=kb), 'polimer', pah=.8, seg=3, aci=40)
    for y in (-1, 1): E(yanProfil('kabzay', [(14, -18, 5), (22, -20, 5), (8, -76, 6), (-15, -80, 6), (2, -30, 8)], 1.2, x=y * 14.7), 'polimerd', pah=.5)
    # tetik korkuluğu, tetik, şarjör mandalı
    E(serit('korkuluk', [(82, 9.4), (80, -10), (74, -20), (62, -24.5), (44, -24), (32, -16), (28, -4), (27, 9.4)], 13, 2.0, sik=40), 'celik', pah=.6); E(serit('tetik', [(51, 14), (49, 4), (50.5, -6), (55.5, -15.5)], 7.5, 4.2, sik=22), 'celik', 'tetik', 1.1, 3); E(serit('sarjorm', [(84, 12), (88, 2), (87, -8), (82, -17), (78, -19)], 13, 3.0, sik=20), 'celik', pah=.9)
    # şarjör: kavisli, baskı oluklu
    n = 64; R0, C = 345., np.array([119. + 345, 20.]); H = []; dt = 33.
    for i in range(n):
        t = dt * i / (n - 1) * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; q = super(27, 62, 5.5, 72); u = q[:, 1] / 31; alt_ = np.interp(i / (n - 1), [.20, .27, .93, .97], [0, 1, 1, 0]); ol = sum(np.exp(-((u - w) / .085) ** 4) for w in (-.52, -.02, .48)); x = q[:, 0] * (1 - .12 * alt_ * ol * (np.abs(q[:, 0]) > 8)); H.append(np.stack([x, -(c[0] + e[0] * -q[:, 1] * -1), c[1] + e[1] * q[:, 1]], 1) * .001)
    sj = temizle(loft('sarjor', np.array(H), True, (True, True)), 1e-6); E(sj, 'celik', 'sarjor', .7, 2, 40); t = dt * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; d = np.array([math.sin(t), -math.cos(t)]); H = []
    for h, s in ((-6, 1.0), (-5.5, 1.045), (0, 1.045), (2.4, 1.03), (3.2, .97)): q = super(27 * s, 62 * s, 5.5, 72); H.append(np.stack([q[:, 0], -(c[0] + e[0] * q[:, 1] + d[0] * h), c[1] + e[1] * q[:, 1] + d[1] * h], 1) * .001)
    E(temizle(loft('sarjort', np.array(H), True, (True, True)), 1e-6), 'celik', 'sarjor', .5)
    fisek(S, 118, 0, 27, 'sarjor'); fisek(S, 121, 6, 21, 'sarjor')
    S.nokta = dict(namlu=yer(575, 0, 58), kovan=yer(96, -16, 68), sarjor=yer(119, 0, 20), destek=yer(262, 0, 28), gez=yer(136, 0, 92), arpacik=yer(491, 0, 112), dipcik=yer(-293, 0, 8), kol=yer(100, -40, 64)); S.yazi = [('KURT', 1, 40, 26, 34, 7.5, 'kazi'), ('7.62x39', 1, 40, 17.5, 26, 4.2, 'kazi'), ('S', -1, 30, 28, 4, 4.5, 'boyab'), ('A', -1, 122, 27.5, 4, 4.5, 'boyak')]
    return S
def fisek(S, f, x, z, grup, cap=5.6, boy=39, uc=17):
    """kovan arkada, mermi önde yatık fişek"""
    S.ekle(torna('kovan', [(f - boy * .75, cap - .4), (f - boy * .75 + .6, cap), (f - boy * .75 + 1.6, cap), (f - boy * .75 + 2.2, cap - .7), (f - boy * .75 + 3.4, cap), (f + boy * .04, cap - .4), (f + boy * .12, cap * .72), (f + boy * .25, cap * .70)], 20, x=x, z=z), 'pirinc', grup, 0); S.ekle(torna('mermi', [(f + boy * .24, cap * .69), (f + boy * .24 + uc * .4, cap * .62), (f + boy * .24 + uc * .8, cap * .32), (f + boy * .24 + uc, .5)], 20, x=x, z=z), 'bakir', grup, 0)
if __name__ == '__main__':
    t = time.time(); temiz(); S = kurt(); n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); RENK['polimerd'] = RENK['polimer']; onizle(S, CIK + 'kurt.jpg', ((-90, 6), (62, 16)))
