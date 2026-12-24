# Akrep: 9 mm makineli tabanca. Kum rengi polimer gövde, önde kavisli şarjör, soldan kurma kolu, yana katlanan iskelet dipçik
# Köken: kabzanın üst arkası (öteki silahlarla aynı)
from tabanca import *
M = 52.
def govdeA(E):
    g = onProfil('ust', [(-14, 34, 2), (14, 34, 2), (18.4, 41, 4), (18.4, 60, 5), (11.4, 71, 3), (-11.4, 71, 3), (-18.4, 60, 5), (-18.4, 41, 4)], -58, 150, n=5); isle(g, blok('kov', (60, 112), (-30, -4), (44, 61)), yanProfil('kes', [(-60, 30), (-60, 90), (-50, 90), (-58, 60)], 60), blok('kanal', (84, 160), (14.6, 30), (56.4, 62.0)), silindir('ic', nk(56, 0, M), nk(160, 0, M), 11.8, 30, 0))
    isle(g, *ikiyan([(-44, 47, 2), (44, 47, 2), (36, 55, 2), (-44, 55, 2)], 17.2, 30), *ikiyan([(118, 44, 2), (146, 44, 2), (146, 52, 2), (126, 52, 2)], 17.2, 30)); E(g, 'kumbej', pah=1.1, seg=3)
    E(ray('ray', -50, 236, 70.4), 'aluminyumt', pah=0); a = yanProfil('alt', [(-56, 38, 1), (-57, 20, 5), (-44, 10, 6), (-8, 7.5, 3), (62, 7.5, 2), (84, 4, 3), (92, -6, 3), (92, -22, 3), (98, -27, 3), (142, -31, 3), (149, -26, 3), (150, 38, 1)], 30.4); isle(a, *ikiyan([(100, -2, 2), (142, -4, 2), (142, 28, 3), (100, 28, 3)], 14.4, 30), *ikiyan([(66, 14, 2), (92, 12, 2), (92, 30, 2), (72, 30, 2)], 14.4, 30), blok('sy', (103, 141), (-12.6, 12.6), (-60, 40))); E(a, 'kumbej', pah=1.8, seg=3)
    E(yanProfil('agizl', [(90, -20, 2), (95, -29, 3), (144, -33.6, 3), (152, -28, 3), (151, -20, 2)], 33), 'kumbej', pah=1.7, seg=3) if 0 else None
    # mekanizma: sağda kovan atma penceresinden görünen sürgü, solda kurma kolu
    m = torna('surgu', [(48, 9.4), (49, 10.6), (146, 10.6), (147, 9.6)], 36, z=M); isle(m, blok('d', (66, 108), (-14, -9), (48.6, 55.6))); E(m, 'parlak', 'mekanizma', .4); E(blok('tirnakc', (98, 116), (-11.5, -9.3), (49.6, 54.6)), 'celik', 'mekanizma', .5)
    E(silindir('kolm', nk(141, 9, 59.2), nk(141, 25, 59.2), 3.6, 20, .3), 'celik', 'mekanizma', 0); t = torna2('kolt', [(0, 4.4), (1, 5.6), (19, 6.6), (21, 5.4)], nk(141, 22, 59.2), nk(141, 60, 59.2), 28); isle(t, *[silindir('d', nk(141 + 6.9 * math.cos(w), 25, 59.2 + 6.9 * math.sin(w)), nk(141 + 7.4 * math.cos(w), 40, 59.2 + 7.4 * math.sin(w)), 1.0, 8, 0) for w in np.linspace(0, 2 * np.pi, 12, endpoint=False)]); E(t, 'polimer', 'mekanizma', .3)
    E(yanProfil('kapak', yuva(61, 111, 33.4, 43.0, 2), 1.5, x=-18.9), 'celik', pah=.35); E(silindir('mentese', nk(59, -18, 43.2), nk(113, -18, 43.2), 1.6, 14, .3), 'celik', pah=0)
    for f, z, r in ((-46, 29, 3.7), (72, 23, 2.8), (146, 34, 3.4), (22, 24, 2.6)):
        for s in (-1, 1): E(torna2('pim', [(0, r), (1.1, r), (1.6, r - .5)], nk(f, s * 14.6, z), nk(f, s * 40, z), 22), 'celik', pah=0)
    for s in (-1, 1): E(torna2('emm', [(0, 5.4), (2.0, 5.4), (2.5, 4.8)], nk(2, s * 14.6, 22), nk(2, s * 40, 22), 24), 'celik', pah=0); E(yanProfil('em', [(-1, 18.8, 2), (18, 17.6, 2), (20, 21.8, 1.6), (1, 25.6, 2)], 2.6, x=s * 18), 'celik', pah=.6)
    E(yanProfil('sarjorm', [(82, -2, 2), (90, -4, 2), (90, -25, 2), (84, -29, 2), (80, -20, 3)], 15), 'polimer', pah=1.2, seg=3)
    E(serit('korkuluk', [(84, 6), (84, -8), (77, -18.5), (62, -22), (46, -21), (35, -15), (30, -5), (29, 8)], 13.6, 3.6, sik=44), 'kumbej', pah=1.2, seg=3); E(serit('tetik', [(51, 14), (49, 4), (50.4, -6), (55.4, -15.5)], 7.6, 4.4, sik=22), 'celik', 'tetik', 1.2, 3)
def onA(E):
    g = onProfil('elk', [(-10, 20, 4), (10, 20, 4), (20.5, 30, 5), (21.6, 46, 5), (18.4, 61, 5), (11.4, 71, 3), (-11.4, 71, 3), (-18.4, 61, 5), (-21.6, 46, 5), (-20.5, 30, 5)], 150.6, 236, n=5); isle(g, silindir('ic', nk(145, 0, M), nk(260, 0, M), 14.2, 36, 0), blok('kanal', (140, 214), (14.6, 30), (56.4, 62.0)), yanProfil('on', [(228, 10), (260, 10), (260, 40), (244, 40)], 60))
    for i in range(3): isle(g, *ikiyan(yuvarla([(162 + i * 22, 28), (174 + i * 22, 28), (180 + i * 22, 42), (168 + i * 22, 42)], 2.4), 15, 40))
    E(g, 'kumbej', pah=1.1, seg=3); E(yanProfil('kama', [(186, 24, 2), (190, 6, 5), (197, -13, 6), (212, -12, 6), (217, 4, 6), (226, 24, 2)], 19), 'polimer', pah=3.4, seg=4)
    E(torna('namlu', [(150, 9.2), (244, 9.2), (245, 7.6), (252, 7.6)], 36, z=M), 'celik', pah=0); a = torna('agiz', [(248, 9.6), (250, 11.4), (256, 11.6), (292, 11.0), (294, 9.6)], 40, z=M, delik=4.8, derin=38); isle(a, *[silindir('y', nk(262, 13 * math.cos(w), M + 13 * math.sin(w)), nk(300, 13 * math.cos(w), M + 13 * math.sin(w)), 2.7, 12, 0) for w in np.linspace(0, 2 * np.pi, 5, endpoint=False) + .3]); E(a, 'celik', pah=.4)
    for s in (-1, 1): E(vida('kv', 157, 66, s * 13.8, s, 2.4, 1.6), 'celik', pah=0) if 0 else None
def nisanA(E):
    E(yanProfil('gezt', [(-40, 77), (-40, 85, 3), (-32, 88, 3), (-16, 86, 3), (-10, 77)], 22), 'polimer', pah=1.2, seg=3); y = onProfil('gez', [(-8, 84, 1), (8, 84, 1), (9, 98, 4), (4.6, 104, 3), (-4.6, 104, 3), (-9, 98, 4)], -30, -25.6, n=4); isle(y, silindir('d', nk(-50, 0, 96.6), nk(20, 0, 96.6), 2.6, 20, 0), silindir('d', nk(-50, 0, 96.6), nk(-28.4, 0, 96.6), 5.0, 26, 0)); E(y, 'celik', pah=.6)
    E(yanProfil('arpt', [(206, 77), (206, 85, 3), (230, 85, 3), (232, 77)], 21), 'polimer', pah=1.2, seg=3)
    for s in (-1, 1): E(yanProfil('kulak', [(211, 83), (210, 96, 3), (214, 106, 4), (222, 107, 3), (226, 101, 5), (228, 83)], 2.8, x=s * 7.4), 'celik', pah=.7)
    E(silindir('arpacik', nk(219, 0, 84), nk(219, 0, 99.6), 1.2, 14, .2), 'boyab', pah=0); E(silindir('arpt2', nk(219, 0, 82), nk(219, 0, 90), 2.6, 18, .3), 'celik', pah=0)
def dipcikA(E):
    E(yanProfil('mafsal', [(-57, 20, 2), (-57, 62, 2), (-72, 62, 5), (-76, 50, 4), (-76, 28, 4), (-68, 20, 4)], 27), 'aluminyumt', pah=1.4, seg=3); E(silindir('mil', nk(-68, 12.5, 16), nk(-68, 12.5, 66), 4.4, 20, .8), 'celik', pah=0); E(torna2('dgm', [(0, 6), (2, 6), (2.6, 5.4)], nk(-66, 13, 41), nk(-66, 60, 41), 22), 'celik', pah=0)
    d = yanProfil('dipcik', [(-72, 58, 3), (-80, 61, 5), (-232, 63, 9), (-250, 58, 6), (-252, -34, 7), (-242, -42, 6), (-228, -38, 9), (-214, -8, 18), (-168, 24, 16), (-84, 27, 5), (-72, 30, 3)], 17, delik=[yuvarla([(-94, 38), (-164, 36), (-210, 14), (-232, -16), (-238, 6), (-236, 48), (-100, 49)], 6, 6)]); E(d, 'polimer', pah=3.4, seg=4)
    E(kesitLoft('yanak', [(-112, 59, 8, 20, 3), (-120, 61, 11, 25, 3), (-226, 62, 11, 26, 3), (-236, 60, 8, 21, 3)], 40, 26), 'lastik', pah=.6); p = yanProfil('taban', [(-249, 60, 5), (-262, 58, 6), (-266, 20, 30), (-264, -30, 14), (-259, -44, 6), (-247, -46, 4)], 27); isle(p, *[blok('d', (-290, -260.8 - 1.0 * math.sin((z + 46) / 104 * 3.14)), (-30, 30), (z, z + 2.6)) for z in range(-36, 54, 8)]); E(p, 'lastik', pah=2.0, seg=3)
def sarjorA(E, S):
    """9 mm: ince, hafif öne kavisli, yanında mermi delikleri"""
    n = 120; R0 = 640.; C = np.array([122. + R0, 10.]); dt = 15.8; H = []
    for i in range(n):
        u = i / (n - 1); t = dt * u ** 1.15 * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; q = super(22.6, 35.5, 6, 72); y = q[:, 1] / 17.75; k = np.interp(u, [.17, .20, .94, .96], [0, 1, 1, 0]); kab = np.exp(-(y / .30) ** 6) * k; x = q[:, 0] * (1 + .055 * kab * (np.abs(q[:, 0]) > 7)) * np.interp(u, [0, .14, .17], [.94, .94, 1]); H.append(np.stack([x, -(c[0] - e[0] * q[:, 1]), c[1] + e[1] * q[:, 1]], 1) * .001)
    E(duzelt(temizle(loft('sarjor', np.array(H), True, (True, True)), 1e-6)), 'polimer', 'sarjor', .5, 2, 40); t = dt * D2; e = np.array([-math.cos(t), -math.sin(t)]); c = C + R0 * e; d = np.array([math.sin(t), -math.cos(t)]); H = []
    for h, s in ((-12, 1.0), (-11, 1.08), (-3, 1.10), (4, 1.14), (6.4, 1.10), (7.6, 1.0)): q = super(22.6 * s + 1.4, 35.5 * s + 1, 5.5, 72); H.append(np.stack([q[:, 0], -(c[0] - e[0] * q[:, 1] + d[0] * h), c[1] + e[1] * q[:, 1] + d[1] * h], 1) * .001)
    E(duzelt(temizle(loft('sarjort', np.array(H), True, (True, True)), 1e-6)), 'kumbej', 'sarjor', .6)
    for i in range(6): # mermi sayma delikleri: arkadan ve yandan görünen pirinç
        q = .28 + .115 * i; t = dt * q ** 1.15 * D2; c = C + R0 * np.array([-math.cos(t), -math.sin(t)])
        for s in (-1, 1): E(torna2('gos', [(0, 2.5), (.5, 2.5), (.5, 1.9), (.15, 1.8)], nk(c[0] - 1, s * 11.7, c[1]), nk(c[0] - 1, s * 40, c[1]), 16), 'pirinc', 'sarjor', 0)
    from kurt import fisek; fisek(S, 122, -2.0, 15.5, 'fisek', 4.9, 19, 9); fisek(S, 121.6, 2.6, 10.6, 'fisek', 4.9, 19, 9)
def akrep():
    S = Silah('akrep'); E = S.ekle; govdeA(E); onA(E); nisanA(E); dipcikA(E); sarjorA(E, S)
    kabzaDokulu(E, [(12, 17, 40, 25, 3.4), (2, 15.6, 41, 27.2, 3.1), (-12, 11.6, 40, 28.8, 2.9), (-40, 3, 41, 30, 2.8), (-70, -6.4, 43.4, 31, 2.8), (-92, -13.4, 45.6, 31, 2.9), (-99, -15.6, 44, 28.6, 3.0)], on=lambda z: 1.6 * np.exp(-((z + 26) / 5.) ** 2), doku=((-10, -86), 6), mal='kumbej'); E(yanProfil('kuyruk', [(-6, 12, 1), (-24, 15, 3), (-33, 11, 3.5), (-25, 3, 6), (-9, -6, 8), (6, -8, 2), (8, 12, 1)], 21), 'kumbej', pah=3., seg=4)
    S.nokta = dict(namlu=yer(296, 0, M), kovan=yer(88, -18, 53), sarjor=yer(122, 0, -30), destek=yer(198, 0, 14), gez=yer(-28, 0, 96.6), arpacik=yer(219, 0, 99.6), dipcik=yer(-264, 0, 10), kol=yer(141, 30, 59))
    S.yazi = [('AKREP', 1, -4, 51, 40, 5.8, 'boyab'), ('AKREP', -1, -4, 51, 40, 5.8, 'boyab'), ('9x19', 1, 121, 20, 22, 4.4, 'kazi'), ('9x19', -1, 121, 20, 22, 4.4, 'kazi'), ('S', 1, -10, 29.5, 4, 3.4, 'boyab'), ('A', 1, 21, 13.8, 4, 3.4, 'boyak')]
    return S
if __name__ == '__main__':
    t = time.time(); temiz(); S = akrep()
    if 'boya' in sys.argv: sb.hazirla(S, uz=1.35); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); [RENK.setdefault(a, b) for a, b in dict(aluminyumt=((.022, .023, .025), .5, .9)).items()]; onizle(S, '/tmp/w_akrep.jpg', ((-90, 6), (60, 18)), uz=1.32, w=1200, h=580, orn=8)
