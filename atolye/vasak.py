# Vaşak: savunmanın susturuculu tüfeği. Gövde üstü ve el kundağı tek parça, yuvarlak uzun namlu kılıfı, kalın susturucu, iskelet dipçik, 20'lik düz şarjör
# Köken: kabzanın üst arkası. Tetik, kabza ve sürgü mandalı Pars ile aynı yerde
from tabanca import *
from pars import yanProfilUst2, govdeAlt, nisangah
M = 53.
def ustV(E):
    """arkadan kundak ucuna kadar tek parça üst gövde"""
    p = [(-12, 36, 1), (12, 36, 1), (15.4, 42, 3), (16.4, 52, 5), (14.4, 62, 4), (10.4, 70.4, 2), (-10.4, 70.4, 2), (-14.4, 62, 4), (-16.4, 52, 5), (-15.4, 42, 3)]; g = onProfil('ust', p, -34, 192, n=5)
    isle(g, blok('kov', (64, 122), (-30, 0), (44.5, 61.5)), silindir('ic', nk(40, 0, M), nk(200, 0, M), 11.4, 36, 0), yanProfil('ek', [(-35, 30), (-35, 80), (-26, 80), (-34, 56), (-34, 30)], 60)); isle(g, *ikiyan([(-22, 47, 2.5), (40, 47, 2.5), (54, 58, 2.5), (-22, 58, 2.5)], 15.0, 30)); isle(g, *ikiyan([(134, 44, 2), (186, 44, 2), (186, 60, 2), (146, 60, 2)], 15.2, 30)); E(g, 'gri', pah=.9, seg=3)
    E(yanProfil('yonl', [(44, 42, 2), (63, 42, 1), (63, 63, 1), (56, 63, 3)], 7, x=-16.4), 'gri', pah=1.8, seg=3); E(yanProfil('kapak', yuva(65, 121, 31.5, 44.5, 2), 1.5, x=-16.6), 'celik', pah=.35); E(yanProfil('kapaki', yuva(72, 114, 35, 41, 2), 1.2, x=-17.7), 'celik', pah=.35); E(silindir('mentese', nk(62, -15.4, 44.2), nk(124, -15.4, 44.2), 1.7, 14, .3), 'celik', pah=0)
    E(ray('ray', -33, 438, 69.8), 'aluminyum', pah=0)
    m = torna('surgu', [(46, 9.6), (47, 10.6), (128, 10.6), (129, 9.8)], 36, z=M); isle(m, blok('d', (70, 104), (-14, -8.8), (49.6, 56.4))); E(m, 'parlak', 'mekanizma', .4); E(blok('tirnakc', (106, 124), (-11.6, -9.4), (50.4, 55.2)), 'celik', 'mekanizma', .5)
    for i in range(3): E(torna('halka%d' % i, [(56 + i * 4, 10.6), (56.3 + i * 4, 10.95), (57.6 + i * 4, 10.95), (57.9 + i * 4, 10.6)], 36, z=M), 'celik', 'mekanizma', 0)
    k = yanProfilUst2('kurma', [(-58, -6, 3), (-60, -25, 4), (-49, -27, 3), (-44, -10, 4), (-30, -6.4), (-30, 6.4), (-44, 10, 4), (-49, 27, 3), (-60, 25, 4), (-58, 6, 3)], 58.8, 66.6); isle(k, *[blok('d', (-56.6 + i * 2.9, -55.4 + i * 2.9), sorted((s * 15, s * 40)), (65.1, 80)) for i in range(3) for s in (-1, 1)]); E(k, 'aluminyum', pah=.8)
def kilifV(E):
    """yuvarlak el kundağı: boyuna uzun yarıklar, önde dişli halka"""
    g = torna('elk', [(190, 18), (193, 22.2), (424, 22.2), (436, 20.4), (438, 19)], 72, z=50.5); isle(g, silindir('ic', nk(180, 0, 50.5), nk(460, 0, 50.5), 17.4, 48, 0), blok('ust', (180, 460), (-10.6, 10.6), (68, 90)))
    for j, w in enumerate((-2, 46, 134, 182, 226, 270, 314)):
        w = math.radians(w)
        for i in range(4):
            f = 212 + i * 54 + (27 if j % 2 else 0)
            if f + 36 > 424: continue
            r = [silindir('d', nk(f + q, 12 * math.cos(w), 50.5 + 12 * math.sin(w)), nk(f + q, 30 * math.cos(w), 50.5 + 30 * math.sin(w)), 4.1, 18, 0) for q in (4, 32)]; o = blok('b', (f + 4, f + 32), (-4.1, 4.1), (12, 30)); a = noktalar(o).astype(float); a -= np.array([0, 0, 0]); x, z = a[:, 0].copy(), a[:, 2].copy(); a[:, 0] = x * -math.sin(w) + z * math.cos(w); a[:, 2] = x * math.cos(w) + z * math.sin(w) + .0505; noktaYaz(o, a); isle(g, *r, duzelt(o))
    E(g, 'gri', pah=.6, aci=30); E(torna('somun', [(191, 17), (192, 23.6), (206, 23.6), (207.5, 22)], 12, z=50.5), 'aluminyum', pah=.7); E(torna('namlu', [(180, 11), (380, 10.6), (382, 9.4), (452, 9.4)], 40, z=M), 'celik', pah=0); E(torna('gaz', [(196, 2.4), (400, 2.4)], 14, z=65.6), 'parlak', pah=0)
    # açılı ön tutamak
    d = yanProfil('durak', [(330, 31, 1), (336, 8, 6), (348, 1, 7), (358, 3, 6), (372, 20, 10), (384, 31, 1)], 19); E(d, 'polimer', pah=3.6, seg=4)
    for f in (200, 428):
        for s in (-1, 1): E(torna2('qd', [(0, 5.2), (1, 5.2), (1.4, 4.6), (1.4, 3.4), (.3, 3.2)], nk(f, s * (22.9 if f < 300 else 21), 50.5), nk(f, s * 60, 50.5), 24), 'celik', pah=0) if f < 300 else None
def susturucu(E):
    """iki çaplı, boğumlu susturucu"""
    E(torna('bagla', [(440, 11), (441, 13.6), (462, 13.6), (463, 12)], 6, z=M), 'celik', pah=.6); E(tirtil('sust0', 462, 484, 18.6, M, 34, .6), 'matal', pah=0)
    k = [(483, 17.2), (486, 17.2), (487, 18.4)]
    for i in range(4): f = 500 + i * 42; k += [(f + 26, 18.4), (f + 27, 17.3), (f + 31, 17.3), (f + 32, 18.4)]
    k += [(672, 18.4), (674, 17.2), (677, 17.2), (678, 18.4), (690, 18.4), (693, 16.6)]; E(torna('sust1', k, 64, z=M, delik=4.6, derin=70), 'matal', pah=0)
    for i in range(6): w = i * math.pi / 3 + .2; E(silindir('sv', nk(692.4, 12.4 * math.cos(w), M + 12.4 * math.sin(w)), nk(693.6, 12.4 * math.cos(w), M + 12.4 * math.sin(w)), 1.5, 12, .2), 'celik', pah=0)
def dipcikV(E):
    """iskelet dipçik: tampon borusu, üst yanak, açık üçgen alt"""
    E(torna('kilit', [(-37, 17.6), (-38, 18.4), (-45, 18.4), (-46, 17.4)], 8, z=M), 'celik', pah=.5); E(torna('borud', [(-44, 14.8), (-228, 14.8), (-231, 13.4)], 40, z=M), 'aluminyum', pah=0)
    d = yanProfil('dipcik', [(-96, 66, 5), (-104, 72, 5), (-246, 73, 6), (-256, 69, 5), (-259, -48, 7), (-250, -57, 7), (-232, -52, 9), (-116, 26, 10), (-96, 34, 5)], 30, delik=[yuvarla([(-140, 32), (-232, 32), (-236, -32)], 9, 7)]); isle(d, silindir('b', nk(-90, 0, M), nk(-300, 0, M), 14.6, 40, 0)); isle(d, *ikiyan([(-238, 58, 2), (-116, 58, 2), (-116, 64, 2), (-238, 64, 2)], 13.8, 30)); E(d, 'polimer', pah=2.6, seg=4)
    E(kesitLoft('yanak', [(-112, 69, 11, 27, 3), (-120, 71, 15, 32, 3), (-226, 71, 15, 33, 3), (-236, 69, 11, 28, 3)], 44, 26), 'gri', pah=.8)
    p = yanProfil('taban', [(-254, 72, 6), (-267, 71, 6), (-272, 30, 30), (-270, -40, 14), (-265, -56, 6), (-251, -59, 5)], 33); isle(p, *[blok('d', (-292, -266.6 - 1.2 * math.sin((z + 56) / 130 * 3.14)), (-30, 30), (z, z + 2.6)) for z in range(-48, 66, 8)]); E(p, 'lastik', pah=2.2, seg=3)
    for s in (-1, 1): E(torna2('qd2', [(0, 6.6), (1.2, 6.6), (1.6, 6.0), (1.6, 4.6), (.4, 4.4)], nk(-245, s * 14.4, 10), nk(-245, s * 60, 10), 26), 'celik', pah=0); E(vida('dv', -108, 46, s * 14.8, s, 3.2, 1.0), 'celik', pah=0)
def sarjorV(E, S):
    """20'lik kısa düz şarjör: enine basamaklı, mermi penceresi"""
    K = lambda z: 131 + (z + 4) * -.10; n = 80; H = []
    for i in range(n):
        u = i / (n - 1); z = 16 - 112 * u; q = super(23.4, 60.5, 6.5, 80); y = q[:, 1] / 30.25; k = np.interp(z, [-90, -86, -42, -38], [0, 1, 1, 0]); cap = (.5 + .5 * np.tanh(5 * np.sin((z + y * 7) * .9))) * (np.abs(y) < .62); x = q[:, 0] * (1 - .09 * k * cap * (np.abs(q[:, 0]) > 8)) * np.interp(z, [-38, -33], [1, .90]); H.append(np.stack([x, -(K(z) + q[:, 1]), np.full(80, z)], 1) * .001)
    E(duzelt(temizle(loft('sarjor', np.array(H), True, (True, True)), 1e-6)), 'gri', 'sarjor', .5, 2, 40); E(dikLoft('sarjort', [(-94, K(-94), 62, 25, 6), (-96, K(-96), 64.5, 27.4, 6), (-104, K(-104), 66, 27.6, 6), (-106.5, K(-106), 63, 25, 6)], 80), 'polimer', 'sarjor', .7)
    from kurt import fisek; fisek(S, 134, -2.4, 22, 'fisek', 4.8, 34, 17); fisek(S, 133, 3.2, 16.5, 'fisek', 4.8, 34, 17)
def vasak():
    S = Silah('vasak'); E = S.ekle; ustV(E); govdeAlt(E); kilifV(E); susturucu(E); nisangah(E); dipcikV(E); sarjorV(E, S)
    kabzaDokulu(E, [(12, 17, 40, 24, 3.4), (2, 15.6, 41, 26.6, 3.1), (-12, 11.6, 40, 28.6, 2.9), (-40, 3, 41, 30, 2.8), (-70, -6.4, 43.4, 31, 2.8), (-92, -13.4, 45.6, 31, 2.9), (-99, -15.6, 44, 28.6, 3.0)], on=lambda z: 1.6 * np.exp(-((z + 26) / 5.) ** 2), doku=((-10, -86), 6), mal='polimer'); E(yanProfil('kuyruk', [(-6, 12, 1), (-22, 13, 3), (-31, 9, 3.5), (-24, 2, 6), (-9, -6, 8), (6, -8, 2), (8, 12, 1)], 21), 'polimer', pah=3., seg=4)
    S.nokta = dict(namlu=yer(695, 0, M), kovan=yer(92, -16, 56), sarjor=yer(131, 0, -30), destek=yer(290, 0, 28.3), gez=yer(-12, 0, 98.6), arpacik=yer(385, 0, 102), dipcik=yer(-271, 0, 20), mandal=yer(90, 16, 32), kol=yer(-50, 18, 62))
    S.yazi = [('VAŞAK', 1, 138, 18.6, 38, 8, 'boyab'), ('7.62 SESSİZ', 1, 122, -7, 34, 4.2, 'boyab'), ('TİM 11', -1, 140, 18.6, 36, 6.4, 'boyab'), ('S', 1, -1, 31.5, 4, 3.4, 'boyab'), ('A', 1, 22, 17, 4, 3.4, 'boyak'), ('1', 1, 12, 32, 4, 3.4, 'boyab'), ('SICAK YÜZEY', 1, 656, M, 34, 4.4, 'boyas'), ('SICAK YÜZEY', -1, 656, M, 34, 4.4, 'boyas')]
    return S
RENK.update(gri=((.07, .072, .076), .56, 0), aluminyumt=((.022, .023, .025), .5, .9))
if __name__ == '__main__':
    t = time.time(); temiz(); S = vasak()
    if 'boya' in sys.argv: sb.hazirla(S, uz=1.95); sys.exit()
    n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/w_vasak.jpg', ((-90, 6), (58, 18)), uz=1.95, w=1200, h=500, orn=6)
