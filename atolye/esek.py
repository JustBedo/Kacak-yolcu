# Eşekarısı: savunmanın kısa makineli tabancası. Lacivert polimer kabuk, sarı şerit, kalın namlu kılıfı, kavisli şarjör, içeri sürülen iki raylı dipçik
# Köken: kabzanın üst arkası. Kurma kolu Akrep ile aynı yerde (solda)
from tabanca import *
M = 52.
sb.SM.update(sari=lambda c: sb.polimer(c, (.62, .30, .012), .52)); RENK.update(sari=((.62, .30, .012), .5, 0), lacip=((.036, .046, .062), .57, 0), aluminyumt=((.022, .023, .025), .5, .9))
def govdeE(E):
    """tek parça kabuk: yandan eğik çizgili, önde yüksek alın"""
    g = onProfil('ust', [(-17, 30, 3), (17, 30, 3), (20, 40, 5), (20, 58, 6), (12, 71, 3), (-12, 71, 3), (-20, 58, 6), (-20, 40, 5)], -70, 184, n=6); isle(g, blok('kov', (60, 112), (-40, -5), (43, 62)), yanProfil('kes', [(-71, 20), (-71, 90), (-56, 90), (-68, 56)], 60), blok('kanal', (84, 160), (14, 40), (56.2, 62.2)), silindir('ic', nk(50, 0, M), nk(190, 0, M), 11.8, 30, 0))
    isle(g, *ikiyan([(-52, 40, 3), (26, 40, 3), (46, 55, 3), (-52, 55, 3)], 18.4, 30), *ikiyan([(128, 38, 2), (176, 38, 2), (176, 48, 2), (140, 48, 2)], 18.6, 30)); E(g, 'lacip', pah=1.4, seg=4)
    for s in (-1, 1): E(yanProfil('serit', [(-50, 42, 2), (24, 42, 2), (29, 46, 1), (-50, 46, 2)], 1.2, x=s * 18.9), 'sari', pah=.3)
    a = yanProfil('alt', [(-66, 36, 2), (-66, 20, 6), (-50, 9, 6), (-8, 7.5, 3), (60, 7.5, 2), (84, 3, 4), (92, -10, 3), (91, -30, 3), (97, -36, 3), (146, -40, 4), (154, -34, 4), (160, -4, 10), (178, 10, 8), (182, 36, 2)], 32); isle(a, *ikiyan([(104, -28, 3), (144, -30, 3), (150, -2, 4), (166, 16, 5), (160, 26, 3), (104, 26, 3)], 15.0, 30), blok('sy', (103, 141), (-12.6, 12.6), (-60, 40))); isle(a, *[k for i in range(4) for k in ikiyan(yuvarla([(-40 + i * 10, 14), (-36 + i * 10, 14), (-28 + i * 10, 28), (-32 + i * 10, 28)], 1), 15.2, 30)]); E(a, 'lacip', pah=2.0, seg=4)
    E(ray('ray', -52, 180, 70.4), 'aluminyumt', pah=0)
    m = torna('surgu', [(48, 9.4), (49, 10.8), (146, 10.8), (147, 9.6)], 36, z=M); isle(m, blok('d', (66, 108), (-14, -9), (48.6, 55.6))); E(m, 'parlak', 'mekanizma', .4); E(blok('tirnakc', (98, 116), (-11.7, -9.3), (49.6, 54.6)), 'celik', 'mekanizma', .5)
    E(silindir('kolm', nk(141, 9, 59.2), nk(141, 25, 59.2), 3.6, 20, .3), 'celik', 'mekanizma', 0); E(torna2('kolt', [(0, 4.6), (1, 6.0), (4, 6.0), (5, 5.0), (12, 5.0), (14, 6.4), (18, 6.4), (20, 5.0)], nk(141, 23, 59.2), nk(141, 60, 59.2), 28), 'aluminyum', 'mekanizma', 0)
    E(yanProfil('kapak', yuva(59, 113, 30.4, 42.0, 2), 1.5, x=-20.8), 'celik', pah=.35)
    for f, z, r in ((-58, 27, 3.7), (74, 22, 2.8), (22, 22, 2.6), (170, 30, 3.4)):
        for s in (-1, 1): E(torna2('pim', [(0, r), (1.1, r), (1.6, r - .5)], nk(f, s * 15.4, z), nk(f, s * 40, z), 22), 'celik', pah=0)
    for s in (-1, 1): E(torna2('emm', [(0, 5.4), (2.0, 5.4), (2.5, 4.8)], nk(2, s * 15.4, 21), nk(2, s * 40, 21), 24), 'celik', pah=0); E(yanProfil('em', [(-1, 18, 2), (18, 16.6, 2), (20, 20.6, 1.6), (1, 24.6, 2)], 2.6, x=s * 18.8), 'celik', pah=.6)
    E(yanProfil('sarjorm', [(83, -2, 2), (91, -4, 2), (91, -28, 2), (85, -32, 2), (80, -22, 3)], 15), 'sari', pah=1.2, seg=3)
    E(serit('korkuluk', [(86, 6), (85, -9), (78, -20), (62, -23.5), (46, -22.5), (35, -16), (29, -5), (28, 8)], 14, 3.8, sik=44), 'lacip', pah=1.3, seg=3); E(serit('tetik', [(51, 14), (49, 4), (50.4, -6), (55.4, -15.5)], 7.6, 4.4, sik=22), 'celik', 'tetik', 1.2, 3)
def onE(E):
    """el kundağı ve kılıf: altı kamalı, ucu eğik"""
    g = onProfil('elk', [(-11, 17, 5), (11, 17, 5), (21.5, 28, 6), (22.5, 46, 6), (19, 60, 5), (12, 71, 3), (-12, 71, 3), (-19, 60, 5), (-22.5, 46, 6), (-21.5, 28, 6)], 185, 268, n=6); isle(g, silindir('ic', nk(170, 0, M), nk(300, 0, M), 14.6, 36, 0), yanProfil('on', [(256, 5), (290, 5), (290, 50), (272, 50)], 70), blok('kanal', (170, 206), (14, 40), (56.2, 62.2)))
    for i in range(3): isle(g, *ikiyan(yuvarla([(200 + i * 20, 30), (210 + i * 20, 30), (217 + i * 20, 44), (207 + i * 20, 44)], 2.2), 16, 40))
    E(g, 'lacip', pah=1.3, seg=4); E(yanProfil('kama', [(246, 20, 2), (250, 2, 6), (256, -10, 6), (266, -9, 5), (268, 4, 6), (268, 20, 2)], 20), 'lacip', pah=3.0, seg=4); E(ray('ray2', 186, 262, 70.4), 'aluminyumt', pah=0)
    b = torna('agiz', [(240, 13.0), (262, 13.0), (264, 15.2), (318, 15.2), (322, 13.2)], 52, z=M, delik=4.9, derin=46); isle(b, *[yanProfil('d', yuvarla([(276 + i * 13, 46), (282 + i * 13, 46), (286 + i * 13, 58), (280 + i * 13, 58)], 1.6), 60) for i in range(3)], *[blok('u', (277 + 13 * i, 283 + 13 * i), (-5, 5), (60, 90)) for i in range(3)]); E(b, 'celik', pah=.5); E(torna('bant', [(266.6, 15.1), (267, 15.7), (271, 15.7), (271.4, 15.1)], 52, z=M), 'sari', pah=0)
def nisanE(E):
    """rayda küçük, açık çerçeveli kırmızı nokta"""
    E(yanProfil('nokt', [(8, 77), (8, 86, 3), (16, 89, 3), (52, 89, 3), (58, 84, 3), (58, 77)], 25), 'polimer', pah=1.3, seg=3); c = onProfil('cerceve', [(-15, 86, 2), (15, 86, 2), (16.4, 100, 4), (13, 118, 7), (-13, 118, 7), (-16.4, 100, 4)], 42, 50, n=6); isle(c, onProfil('bos', [(-12.4, 91, 2), (12.4, 91, 2), (13.4, 101, 3), (10.8, 115, 5.4), (-10.8, 115, 5.4), (-13.4, 101, 3)], 30, 60, n=6)); E(c, 'polimer', pah=.9, seg=3); E(onProfil('camn', [(-12.6, 90.8, 2), (12.6, 90.8, 2), (13.6, 101, 3), (11, 115.2, 5.4), (-11, 115.2, 5.4), (-13.6, 101, 3)], 45, 46, n=6), 'cam', pah=0) if 0 else None
    E(torna2('ayar', [(0, 4.4), (2.4, 4.4), (3, 3.8)], nk(24, -12, 84), nk(24, -40, 84), 18), 'aluminyum', pah=.2); E(torna2('mercekk', [(0, 3.2), (1, 3.2), (1.2, 2.2), (.5, 1.8)], nk(20, 0, 88.5), nk(20, 0, 120), 20), 'celik', pah=0)
    for s in (-1, 1): E(yanProfil('arka', [(-44, 77), (-44, 86, 2), (-36, 91, 2), (-30, 91, 2), (-28, 77)], 5, x=s * 7.4), 'polimer', pah=.8)
    E(yanProfil('on', [(226, 77), (228, 88, 2), (234, 91, 2), (244, 88, 2), (248, 77)], 8), 'polimer', pah=.9)
def dipcikE(E):
    E(onProfil('arkak', [(-17, 24, 5), (17, 24, 5), (20, 44, 5), (16, 64, 6), (-16, 64, 6), (-20, 44, 5)], -84, -69, n=5), 'aluminyumt', pah=1.6, seg=3)
    for s in (-1, 1): r = yanProfil('ray_d', [(-80, 50, 1), (-80, 58, 1), (-236, 58, 1), (-236, 50, 1)], 5, x=s * 14.4); isle(r, *[blok('c', (-100 - i * 22, -92 - i * 22), (-30, 30), (47, 52.2)) for i in range(6)]); E(r, 'aluminyum', pah=.7)
    d = yanProfil('dipcik', [(-226, 66, 4), (-238, 68, 5), (-250, 66, 5), (-254, -28, 7), (-246, -40, 6), (-236, -36, 6), (-230, -4, 16), (-222, 34, 8)], 37); isle(d, *ikiyan([(-246, 44, 2), (-236, 44, 2), (-242, -14, 2), (-249, -14, 2)], 17, 30)); E(d, 'lacip', pah=2.6, seg=4); E(yanProfil('serit2', [(-244, 62, 1), (-240, 62, 1), (-240, 50, 1), (-244, 50, 1)], 37.6), 'sari', pah=.3); p = yanProfil('taban', [(-249, 66, 5), (-262, 64, 6), (-266, 20, 30), (-264, -26, 12), (-258, -39, 6), (-247, -41, 4)], 35.6); isle(p, *[blok('d', (-290, -260.8 - 1.2 * math.sin((z + 40) / 104 * 3.14)), (-30, 30), (z, z + 2.6)) for z in range(-32, 60, 8)]); E(p, 'lastik', pah=2.0, seg=3)
def sarjorE(E, S):
    """yarı saydam duman rengi görünümlü, içinden mermi sırası seçilen kavisli şarjör"""
    n = 110; R0 = 470.; C = np.array([122. + R0, 10.]); dt = 19.5; H = []
    for i in range(n):
        u = i / (n - 1); t = dt * u ** 1.1 * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; q = super(22.6, 35.5, 6, 72); y = q[:, 1] / 17.75; k = np.interp(u, [.26, .30, .92, .95], [0, 1, 1, 0]); bog = np.exp(-(((u * 8.2) % 1 - .5) / .16) ** 4) * k; x = q[:, 0] * (1 + .060 * bog * (np.abs(q[:, 0]) > 7)) * np.interp(u, [0, .14, .17], [.94, .94, 1]); H.append(np.stack([x, -(c[0] - e[0] * q[:, 1] * (1 + .03 * bog)), c[1] + e[1] * q[:, 1]], 1) * .001)
    E(duzelt(temizle(loft('sarjor', np.array(H), True, (True, True)), 1e-6)), 'lacip', 'sarjor', .5, 2, 40); t = dt * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; d = np.array([math.sin(t), -math.cos(t)]); H = []
    for h, s in ((-12, 1.0), (-11, 1.08), (-3, 1.10), (4, 1.14), (6.4, 1.10), (7.6, 1.0)): q = super(22.6 * s + 1.4, 35.5 * s + 1, 5.5, 72); H.append(np.stack([q[:, 0], -(c[0] - e[0] * q[:, 1] + d[0] * h), c[1] + e[1] * q[:, 1] + d[1] * h], 1) * .001)
    E(duzelt(temizle(loft('sarjort', np.array(H), True, (True, True)), 1e-6)), 'sari', 'sarjor', .6)
    from kurt import fisek; fisek(S, 122, -2.0, 15.5, 'fisek', 4.9, 19, 9); fisek(S, 121.6, 2.6, 10.6, 'fisek', 4.9, 19, 9)
def esek():
    S = Silah('esek'); E = S.ekle; govdeE(E); onE(E); nisanE(E); dipcikE(E); sarjorE(E, S)
    kabzaDokulu(E, [(12, 17, 41, 26, 3.4), (2, 15.6, 41.4, 28, 3.1), (-12, 11.6, 40, 29.4, 2.9), (-40, 3, 41, 30.4, 2.8), (-70, -6.4, 43.4, 31.4, 2.8), (-92, -13.4, 45.6, 31.4, 2.9), (-99, -15.6, 44, 28.6, 3.0)], on=lambda z: 1.6 * np.exp(-((z + 26) / 5.) ** 2), doku=((-10, -86), 6), mal='lacip'); E(yanProfil('kuyruk', [(-6, 12, 1), (-24, 15, 3), (-34, 11, 3.5), (-26, 3, 6), (-9, -6, 8), (6, -8, 2), (8, 12, 1)], 22), 'lacip', pah=3., seg=4)
    S.nokta = dict(namlu=yer(324, 0, M), kovan=yer(86, -22, 53), sarjor=yer(122, 0, -36), destek=yer(212, 0, 17), gez=yer(-36, 0, 90), arpacik=yer(236, 0, 91), dipcik=yer(-265, 0, 10), kol=yer(141, 30, 59))
    S.yazi = [('EŞEKARISI', 1, -12, 51.4, 48, 5.6, 'boyab'), ('EŞEKARISI', -1, -12, 51.4, 48, 5.6, 'boyab'), ('TİM 04', 1, 124, -14, 26, 5.4, 'boyas'), ('9x19', -1, 124, -14, 22, 4.8, 'boyas'), ('S', 1, -10, 26, 4, 3.4, 'boyab'), ('A', 1, 23, 13, 4, 3.4, 'boyak')]
    return S
if __name__ == '__main__':
    t = time.time(); temiz(); S = esek()
    if 'boya' in sys.argv: sb.hazirla(S, uz=1.3); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/w_esek.jpg', ((-90, 6), (55, 20)), uz=1.3, w=1200, h=560, orn=6)
