# Kirpi: 12 kalibre pompalı tüfek. Çelik gövde, dikenli tutuş kaymalı el kundağı, solda altı yedek fişek, halka gez
# Köken: kabzanın üst arkası (öteki silahlarla aynı)
from tabanca import *
M = 60.; TZ = 30. # namlu ve tüp şarjör ekseni
def govdeKi(E):
    g = onProfil('gov', [(-14, 13, 4), (14, 13, 4), (17.6, 22, 5), (17.6, 62, 6), (11.4, 73, 5), (-11.4, 73, 5), (-17.6, 62, 6), (-17.6, 22, 5)], -44, 142, n=6); isle(g, blok('kov', (52, 118), (-30, -4), (45, 64)), silindir('ic', nk(40, 0, M - 5), nk(150, 0, M - 5), 12.6, 36, 0), blok('yuk', (62, 134), (-12.4, 12.4), (0, 30)), yanProfil('kes', [(-50, 80), (-50, 58), (-44, 58), (-20, 80)], 60)); isle(g, *ikiyan([(-32, 24, 3), (32, 24, 3), (32, 28, 1), (-32, 28, 1)], 16.9, 30)); E(g, 'gricelik', pah=1.2, seg=3)
    # sürgü (pencereden görünür), fişek yatağı kapağı
    m = torna('surgu', [(44, 10.8), (45, 12.0), (124, 12.0), (125, 11.0)], 36, z=M - 5); isle(m, blok('d', (62, 100), (-16, -10.4), (51, 58))); E(m, 'parlak', 'mekanizma', .4); E(blok('tirnakc', (102, 122), (-13.0, -10.6), (52.6, 57.6)), 'celik', 'mekanizma', .5)
    E(yanProfil('kasik', [(66, 15.4, 1), (128, 15.4, 1), (132, 18.4, 1), (128, 20, 1), (66, 20, 1)], 22), 'celik', pah=.5)
    for f, z, r in ((4, 37, 3.4), (40, 37, 3.4)):
        for s in (-1, 1): E(torna2('pim', [(0, r), (1.0, r), (1.5, r - .5)], nk(f, s * 17, z), nk(f, s * 40, z), 22), 'celik', pah=0)
    E(yanProfil('alt', [(-44, 14, 2), (-42, 8, 4), (52, 7, 2), (60, 3, 3), (62, 14, 1)], 26), 'polimer', pah=1.4, seg=3); E(torna2('emn', [(0, 3.6), (32, 3.6)], nk(66, -16, 12), nk(66, 16, 12), 18), 'boyak', pah=0) if 0 else None
    E(serit('korkuluk', [(72, 12), (73, -4), (68, -16), (56, -21.5), (42, -21), (33, -15), (29.5, -5), (29, 9)], 14, 3.8, sik=44), 'polimer', pah=1.2, seg=3); E(serit('tetik', [(51, 14), (49, 4), (50.4, -6), (55.4, -15.5)], 7.8, 4.4, sik=22), 'celik', 'tetik', 1.2, 3); E(torna2('emny', [(0, 4.4), (3, 4.4), (3.6, 3.8)], nk(24, 12.6, 11.6), nk(24, 40, 11.6), 18), 'boyak', pah=0)
    E(ray('ray', -28, 122, 72.0), 'celik', pah=0)
def namluKi(E):
    E(torna('namlu', [(138, 14.0), (150, 13.6), (170, 12.2), (512, 11.6), (513, 12.8), (540, 12.8), (541, 11.6)], 48, z=M, delik=9.2, derin=70), 'celik', pah=.2); E(torna('tup', [(138, 14.2), (500, 14.2), (501, 15.6), (524, 15.6), (528, 13.6)], 44, z=TZ), 'celik', pah=.3)
    for i in range(12): pass
    k = tirtil('kapak', 502, 523, 15.7, TZ, 30, .7); E(k, 'celik', pah=0)
    # namlu ile tüpü bağlayan kelepçe
    o = onProfil('kelepce', [(-15.6, 20, 5), (15.6, 20, 5), (17.4, 30, 6), (15.4, 45, 5), (15.4, 62, 6), (10, 74, 5), (-10, 74, 5), (-15.4, 62, 6), (-15.4, 45, 5), (-17.4, 30, 6)], 474, 490, n=5); E(o, 'celik', pah=1.); [E(vida('kv', 482, 45, s * 15.4, s, 3.0, 1.8), 'celik', pah=0) for s in (-1, 1)]
    # ısı kalkanı: üstü delikli kavisli sac
    n = 26; a = np.linspace(-1.15, 1.15, n); H = []
    for f in np.r_[156, np.linspace(160, 456, 60), 460]: H.append(np.stack([np.r_[16.6 * np.sin(a), 15.0 * np.sin(a[::-1])], np.full(2 * n, -f), M + np.r_[16.6 * np.cos(a), 15.0 * np.cos(a[::-1])]], 1) * .001)
    o = duzelt(loft('kalkan', np.array(H), True, (True, True))); isle(o, *[blok('d', (176 + i * 27, 193 + i * 27), (-4.4, 4.4), (M + 5, M + 30)) for i in range(10)]); isle(o, *[blok('d', (189 + i * 27, 206 + i * 27), sorted((s * 8, s * 30)), (M + 3.5, M + 9.5)) for i in range(9) for s in (-1, 1)]); E(o, 'celik', pah=.25)
    # arpacık
    E(yanProfil('arpt', [(506, 70, 1), (508, 78, 3), (516, 92, 3), (526, 93, 2), (530, 72, 2)], 5.4), 'celik', pah=.8); E(silindir('fiber', nk(507, 0, 89.6), nk(531, 0, 89.6), 1.9, 16, .4), 'boyak', pah=0)
    y = onProfil('gez', [(-9.6, 78, 1), (9.6, 78, 1), (10.4, 92, 5), (6, 99.4, 4), (-6, 99.4, 4), (-10.4, 92, 5)], -20, -14, n=5); isle(y, silindir('d', nk(-40, 0, 89.6), nk(20, 0, 89.6), 5.4, 30, 0)); E(y, 'celik', pah=.8); E(yanProfil('gezt', [(-26, 78), (-25, 82, 2), (-8, 82, 2), (-6, 78)], 21), 'celik', pah=.8)
def pompa(E):
    """kaymalı el kundağı: küçük dikenlerden tutuş, önü arkası bilezikli"""
    g = 'mekanizma'; E(torna('pom', [(212, 17.4), (215, 21.2), (221, 21.8), (224, 19.8), (342, 19.8), (345, 21.8), (352, 21.4), (355, 17.4)], 56, z=TZ, delik=0), 'polimer', g, .3)
    H = []; n = 96; F = np.arange(226, 341, .9)
    for f in F: w = np.linspace(0, 2 * np.pi, n, endpoint=False); d = np.abs(((f - 226) / 9.2) % 1 - .5) * 2; e = np.abs((w / (2 * np.pi) * 16 + (.5 if int((f - 226) / 9.2) % 2 else 0)) % 1 - .5) * 2; k = np.clip(2.6 * np.minimum(1 - d, 1 - e), 0, 1); k = k * np.interp(f, [226, 228, 338, 340], [0, 1, 1, 0]); r = 20.0 + 2.6 * k; H.append(np.stack([r * np.sin(w), np.full(n, -f), TZ + r * np.cos(w)], 1) * .001)
    E(duzelt(loft('diken', np.array(H), True, (True, True))), 'polimer', g, 0)
    for s in (-1, 1): E(blok('cubuk', (104, 216), sorted((s * 12.4, s * 14.8)), (26, 35)), 'celik', g, .4)
def fisekler(E):
    """gövdenin solunda altı yedek fişek"""
    E(yanProfil('tasiyici', yuva(-30, 118, 32, 56, 4), 4.6, x=19.6), 'polimer', pah=1.0, seg=3)
    for i in range(6):
        f = -19 + i * 25.2; E(torna2('fg', [(0, 9.4), (1, 10.0), (47, 10.0), (48, 9.2)], nk(f, 32, 24), nk(f, 32, 90), 28), 'kovank', pah=0); E(torna2('fd', [(0, 10.0), (.8, 11.2), (2.4, 11.2), (3, 10.3), (15, 10.3), (15.6, 9.9)], nk(f, 32, 12.4), nk(f, 32, 90), 30), 'pirinc', pah=0); E(torna2('fk', [(0, 2.8), (.5, 2.9), (.6, .1)], nk(f, 32, 12.5), nk(f, 32, 0), 16), 'bakir', pah=0)
        E(yanProfil('aski', yuva(f - 11.6, f + 11.6, 36, 52, 3), 22.4, x=31.6, delik=[]), 'lastik', pah=1.4, seg=3)
def dipcikKi(E):
    d = yanProfil('dipcik', [(-42, 62, 3), (-60, 66, 8), (-116, 58, 20), (-282, 56, 8), (-288, -62, 9), (-268, -74, 12), (-220, -62, 26), (-130, -24, 40), (-70, 4, 24), (-42, 12, 3)], 35); isle(d, *ikiyan([(-270, -44, 3), (-196, -26, 3), (-150, 0, 3), (-150, 34, 3), (-270, 34, 3)], 16.2, 40)); E(d, 'polimer', pah=6.5, seg=5)
    p = yanProfil('taban', [(-287, 56, 6), (-303, 54, 6), (-309, 14, 40), (-307, -48, 14), (-301, -68, 6), (-286, -72, 5)], 37); isle(p, *[blok('d', (-340, -303.4 - 1.6 * math.sin((z + 72) / 126 * 3.14)), (-30, 30), (z, z + 2.8)) for z in range(-60, 52, 8)]); E(p, 'lastik', pah=2.4, seg=3)
    kabzaDokulu(E, [(12, 17, 40, 25, 3.4), (2, 15.6, 41, 27.2, 3.1), (-12, 11.6, 40, 29, 2.9), (-40, 3, 41, 31, 2.8), (-70, -6.4, 43.4, 32, 2.8), (-92, -13.4, 45.6, 32, 2.9), (-99, -15.6, 44, 29.4, 3.0)], on=lambda z: 1.6 * np.exp(-((z + 26) / 5.) ** 2), doku=((-10, -86), 6), mal='polimer'); E(yanProfil('kuyruk', [(-6, 12, 1), (-26, 15, 3), (-35, 12, 3.5), (-26, 3, 6), (-9, -6, 8), (6, -8, 2), (8, 12, 1)], 22), 'polimer', pah=3., seg=4)
    E(yanProfil('halka', [(-236, -62, 2), (-241, -74, 3), (-235, -80, 3), (-227, -78, 3), (-224, -62, 2)], 5, delik=[daire(-233.4, -73, 3.3, 16)]), 'celik', pah=.8)
def elFisek(E):
    """elde taşınan, yükleme ağzına giden fişek: ucu öne bakar. Köken gövdenin altında, ağzın önünde"""
    f, z = 60., 10.; E(torna('ef', [(f + 15, 9.9), (f + 60, 9.9), (f + 61, 8.6), (f + 61.4, .2)], 30, z=z), 'kovank', 'fisek', 0); E(torna('ed', [(f, .2), (f, 10.2), (f + .8, 11.2), (f + 2.4, 11.2), (f + 3, 10.3), (f + 15, 10.3), (f + 15.6, 9.9)], 32, z=z), 'pirinc', 'fisek', 0); E(torna('ek', [(f - .4, .2), (f - .4, 2.9), (f + .4, 3.0)], 16, z=z), 'bakir', 'fisek', 0)
def kirpi():
    S = Silah('kirpi'); E = S.ekle; govdeKi(E); namluKi(E); pompa(E); fisekler(E); dipcikKi(E); elFisek(E)
    S.nokta = dict(namlu=yer(541, 0, M), kovan=yer(86, -18, 55), sarjor=yer(98, 0, 12), destek=yer(284, 0, TZ), gez=yer(-17, 0, 89.6), arpacik=yer(518, 0, 89.6), dipcik=yer(-306, 0, 0))
    S.yazi = [('KİRPİ', -1, 6, 48, 40, 7.4, 'boyab'), ('12 KAL.', -1, 6, 33, 26, 4.6, 'boyab')]
    return S
if __name__ == '__main__':
    t = time.time(); temiz(); S = kirpi()
    if 'boya' in sys.argv: sb.hazirla(S, uz=1.75); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); [RENK.setdefault(a, b) for a, b in dict(kovank=((.27, .012, .009), .42, 0), gricelik=((.10, .10, .105), .42, 1.)).items()]; onizle(S, '/tmp/w_kirpi.jpg', ((-90, 6), (60, 18)), uz=1.72, w=1200, h=520, orn=8)
