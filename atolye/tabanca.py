# Tabancalar: Kumru (susturuculu, savunan), Serçe (geniş şarjörlü, saldıran), Şahin (ağır, .50)
# Köken: kabzanın üst arkası. Sürgü 'mekanizma' parçasıdır, geri kayar; namlu gövdeyle durur
from silahalet import *
from silahalet import _pch
import silahboya as sb
def onProfil(ad, p, f0, f1, r=0., n=5):
    """önden görünüş (x, z[, r]) çokgeninden f boyunca uzayan katı"""
    o = yanProfil(ad, p, abs(f1 - f0), r=r, n=n); a = noktalar(o).astype(float); noktaYaz(o, np.stack([-a[:, 1], -(a[:, 0] + (f0 + f1) * .0005), a[:, 2]], 1)); return duzelt(o)
def duzelt(o): bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def ikiyan(p, x0, x1): return [yanProfil('d', p, x1 - x0, x=s * (x0 + x1) / 2) for s in (-1, 1)]
def tirnak(f0, n, adim_, en, z0, z1, x0, egim_=0.): return [k for i in range(n) for k in ikiyan([(f0 + i * adim_, z0), (f0 + i * adim_ + en, z0), (f0 + i * adim_ + en + egim_, z1), (f0 + i * adim_ + egim_, z1)], x0, x0 + 12)]
def tirtil(ad, f0, f1, r, z, n=36, der=.45, pay=1.2):
    """tutamaklı halka: çevresi boyuna oluklu"""
    def fn(q, f): a = np.arctan2(q[:, 1], q[:, 0]); k = np.interp(f, [f0, f0 + pay, f1 - pay, f1], [0, 1, 1, 0]); return q * (1 - der / r * k * (.5 + .5 * np.sign(np.cos(a * n)) * np.abs(np.cos(a * n)) ** .35))[:, None]
    return kesitLoft(ad, [(f0, z, 2 * r - 1, 2 * r - 1, 2), (f0 + .5, z, 2 * r, 2 * r, 2), (f1 - .5, z, 2 * r, 2 * r, 2), (f1, z, 2 * r - 1, 2 * r - 1, 2)], n * 6, 14, fn=fn)
def gezArpacik(E, fa, fg, z, nok='boyab', g=1.):
    """üç noktalı nişangâh"""
    a = yanProfil('arpacik', [(fa - 5, z), (fa - 4, z + 4.6, .5), (fa + 1.5, z + 5.2, .6), (fa + 6, z)], 3.6 * g); E(a, 'celik', 'mekanizma', .25); E(torna2('an', [(0, 1.15), (.35, 1.15), (.5, .8)], nk(fa - 4.75, 0, z + 2.75), nk(fa - 40, 0, z + 2.75), 14), nok, 'mekanizma', 0)
    o = onProfil('gez', [(-9.6 * g, z), (9.6 * g, z), (7.6 * g, z + 5.6, .8), (-7.6 * g, z + 5.6, .8)], fg - 4.5, fg + 7); isle(o, blok('d', (fg - 20, fg + 20), (-2.0, 2.0), (z + 1.9, z + 20))); E(o, 'celik', 'mekanizma', .4)
    for x in (-1, 1): E(torna2('gn', [(0, 1.1), (.35, 1.1), (.5, .8)], nk(fg - 4.4, x * 4.6, z + 3.2), nk(fg - 40, x * 4.6, z + 3.2), 14), nok, 'mekanizma', 0)
def sarjor(E, K, z0, z1, en, der, taban, kursun=(5, 30, 11)):
    """kabza eksenine paralel kutu şarjör; K(z) -> eksenin f yeri"""
    E(dikLoft('sarjor', [(z0, K(z0), der, en, 6), ((z0 + z1) / 2, K((z0 + z1) / 2), der, en, 6), (z1 - 5, K(z1 - 5), der, en, 6), (z1, K(z1), der - 1, en - 4, 5)], 44, 24), 'celik', 'sarjor', .4)
    for x in (-1, 1):
        for i in range(5): z = z0 + 14 + i * 13; E(torna2('delik', [(0, 1.5), (.25, 1.5)], nk(K(z) - der * .22, x * (en / 2 - .1), z), nk(K(z) - der * .22, x * (en / 2 + 9), z), 12), 'pirinc', 'sarjor', 0)
    E(dikLoft('tabla', taban, 44), 'polimer', 'sarjor', 1.1, 3); zt = z1 + 1.4
    k0, L, mL = kursun; f = K(z1) + 2
    E(torna('kovan', [(f - L * .55, k0 - .4), (f - L * .55 + .5, k0), (f - L * .55 + 1.4, k0), (f - L * .55 + 1.9, k0 - .6), (f - L * .55 + 2.8, k0 - .05), (f + L * .10, k0 - .15), (f + L * .102, k0 - .5)], 22, x=0, z=zt), 'pirinc', 'fisek', 0); E(torna('mermi', [(f + L * .10, k0 - .35), (f + L * .10 + mL * .35, k0 - .5), (f + L * .10 + mL * .75, k0 * .62), (f + L * .10 + mL * .96, k0 * .25), (f + L * .10 + mL, .3)], 22, x=0, z=zt), 'bakir', 'fisek', 0)
def kabzaDokulu(E, S_, on=None, doku=((-10, -80), 6.5), mal='polimer'):
    """kabza + yanlarda tırtıklı yüzey; S_: (z, f merkezi, derinlik, genişlik, üs)"""
    def fn(q, z): x, y = q.T; return np.c_[x, y + (0 if on is None else on(z)) * np.clip(y / 20, 0, 1) ** 2]
    E(dikLoft('kabza', S_, 56, 64, fn=fn), mal, pah=.7, seg=3, aci=40); S = np.array(S_, float); z0, z1 = doku[0]; f_ = lambda z, i: _pch(S[0, 0] - S[:, 0], S[:, i], S[0, 0] - z)
    for x in (-1, 1):
        d = [(f_(z, 1) - f_(z, 2) * .33, z, 4) for z in (z0, z1)]; u = [(f_(z, 1) + f_(z, 2) * .30, z, 4) for z in (z1, z0)]; o = bol(yanProfil('doku', d + u, 1.3, x=0), 3.0); a = noktalar(o).astype(float); z = a[:, 2] * 1000; f = -a[:, 1] * 1000; r = np.clip((f - f_(z, 1)) / (f_(z, 2) / 2), -1, 1); us = f_(z, 4); w = f_(z, 3) / 2 * (1 - np.abs(r) ** us) ** (1 / us); a[:, 0] = x * (w * .001 + np.where(a[:, 0] * x > 0, .00055, -.0012)); noktaYaz(o, a); E(duzelt(o), 'polimerd', pah=0)
def bol(o, en):
    """uzun yüzleri kafes gibi böler: kavisli yüzeye oturabilsin"""
    bm = bmesh.new(); bm.from_mesh(o.data); a = np.array([v.co[:] for v in bm.verts]) * 1000
    for e in (1, 2):
        no = [0, 0, 0]; no[e] = 1
        for q in np.arange(a[:, e].min() + en, a[:, e].max(), en): c = [0, 0, 0]; c[e] = q * .001; bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=c, plane_no=no)
    bm.to_mesh(o.data); bm.free(); return o
def kumanda(E, sr, md, em=None, x=13.2):
    """sürgü tutucu, şarjör mandalı, emniyet"""
    f, z = sr; E(yanProfil('surgut', [(f - 13, z - 2.4, 1.5), (f + 16, z - 3.4, 2), (f + 19, z + 1.8, 2), (f - 3, z + 3.0, 1.5), (f - 13, z + 3.6, 1.5)], 2.0, x=x + .7), 'celik', pah=.5)
    for i in range(4): E(blok('srd', (f - 11.6 + i * 2.6, f - 10.4 + i * 2.6), (x + 1.4, x + 2.5), (z - 1.6, z + 2.9)), 'celik', pah=.25, seg=1)
    f, z = md
    for s in (-1, 1): E(torna2('mandal', [(0, 4.1), (1.3, 4.1), (1.8, 3.5)], nk(f, s * (x - .4), z), nk(f, s * (x + 9), z), 22), 'celik', pah=0)
    if em: f, z = em; E(silindir('emm', nk(f, x - .5, z), nk(f, x + 2.2, z), 4.2, 22, .5), 'celik', pah=0); E(yanProfil('em', [(f - 3, z - 3, 2), (f + 17, z - 1.5, 2), (f + 18.5, z + 2, 1.5), (f - 1, z + 4, 2)], 2.2, x=x + 1.8), 'celik', pah=.5)
def kumru():
    S = Silah('kumru'); E = S.ekle; M = 34.
    # sürgü: kırık yüzeyli, eğik tırnaklı
    g = onProfil('surgu', [(-13.2, 20.6, .7), (13.2, 20.6, .7), (13.2, 36.4, 1.4), (9.8, 45.4, 1.6), (-9.8, 45.4, 1.6), (-13.2, 36.4, 1.4)], -13, 166, n=3)
    isle(g, yanProfil('d', [(-14, 10), (-14, 25), (-9.6, 36), (-9.6, 60), (-30, 60), (-30, 10)], 60), yanProfil('d2', [(167, 10), (167, 60), (163, 60), (163, 40), (165.6, 28), (165.6, 10)], 60)); isle(g, silindir('nd', nk(40, 0, M), nk(190, 0, M), 8.1, 36, 0), silindir('yd', nk(120, 0, 25), nk(190, 0, 25), 4.3, 20, 0)); isle(g, blok('kov', (62, 97), (-30, 3.4), (33.2, 70)))
    isle(g, *tirnak(-6, 8, 4.2, 2.0, 21.6, 43.0, 12.45, 3.6)); isle(g, *tirnak(126, 6, 4.2, 2.0, 21.6, 36, 12.45, 2.4)); isle(g, blok('ust', (4, 156), (-3.2, 3.2), (44.9, 60))); E(g, 'celik', 'mekanizma', .45, 2, 28); E(blok('ustd', (5, 155), (-3.0, 3.0), (44.2, 44.95)), 'celikk', 'mekanizma', 0)
    for i in range(24): E(blok('ustc', (8 + i * 6.1, 9.2 + i * 6.1), (-3.0, 3.0), (44.5, 45.25)), 'celik', 'mekanizma', 0)
    E(blok('tirnakc', (60, 78), (-13.9, -11.8), (34.4, 38.4)), 'celik', 'mekanizma', .4); gezArpacik(E, 154, -3, 45.0)
    # namlu, yatak, yay kılavuzu
    E(torna('namlu', [(60, 7.7), (176, 7.7)], 36, z=M), 'parlak', pah=0); E(blok('yatak', (59, 98), (-8.4, 8.4), (24, 43.6)), 'parlak', pah=.8); E(torna('kilavuz', [(100, 3.9), (163.6, 3.9), (164.2, 3.2)], 20, z=25), 'celik', pah=0)
    for i in range(6): E(torna('dis%d' % i, [(167.5 + i * 1.5, 7.2), (168.1 + i * 1.5, 7.95), (168.7 + i * 1.5, 7.2)], 30, z=M), 'celik', pah=0)
    # susturucu
    E(tirtil('sust0', 176, 196, 16.6, M, 30, .55), 'matal', pah=0); E(torna('sust1', [(195.6, 15.4), (198, 15.4), (199, 16.2), (355, 16.2), (356, 15.5), (358, 15.5), (359, 16.2), (368, 16.2), (370.5, 14.6)], 56, z=M, delik=5.4, derin=60), 'matal', pah=0)
    # gövde (polimer): kuyruk, toz kapağı, raylar
    b = yanProfil('govde', [(-13, 20.3), (-24, 18.6, 2.5), (-28.5, 14.2, 2.5), (-24, 9.8, 3), (-9, 6.5, 8), (0, -4, 5), (40, -4, 2), (62, 3.2, 6), (86, 4.6, 5), (98, 6.6, 3), (156, 6.6, 2), (159, 20.3, 2)], 25.4); isle(b, *[blok('d', (f, f + 5.4), (-30, 30), (2, 9.6)) for f in (112, 124, 136, 148)]); isle(b, *ikiyan([(104, 10.6), (170, 10.6), (170, 13.6), (104, 13.6)], 11.2, 30)); E(b, 'polimer', pah=1.3, seg=3)
    E(serit('korkuluk', [(100, 7), (101.5, -5), (98, -17), (88, -24.4), (70, -26), (52, -24.8), (42, -19), (38, -9), (38, 0)], 11.5, 3.4, sik=44), 'polimer', pah=1.1, seg=3); E(serit('tetik', [(64, 10), (61, 2), (60.8, -7), (65, -16.5)], 7.4, 4.4, sik=20), 'celik', 'tetik', 1.2, 3)
    kabzaDokulu(E, [(9, 21, 45, 25.4, 3.4), (0, 21.6, 45.4, 27.6, 3.1), (-12, 19.6, 46.4, 29.4, 2.9), (-34, 13.6, 48, 30.6, 2.8), (-60, 6.4, 50, 31, 2.8), (-84, -.4, 52, 31, 2.9), (-91, -2.6, 52.6, 30.6, 3.0)], on=lambda z: 1.3 * np.exp(-((z + 27) / 5.) ** 2) + 1.5 * np.exp(-((z + 48.5) / 5.) ** 2) + 1.4 * np.exp(-((z + 70) / 5.) ** 2)); K = lambda z: 19.2 + z * .275
    sarjor(E, K, -92, 17, 22, 34, [(-91.4, K(-91.4) - 1.6, 53, 30.6, 3.2), (-98, K(-98) - 1.2, 54.5, 31.4, 3.4), (-103, K(-103) - .8, 55, 29, 3.4)]); kumanda(E, (58, 15.4), (35.5, -9.5), (6, 15.8), 12.7)
    # horoz ve pimler
    E(yanProfil('horoz', [(-10, 22, 1), (-10, 32, 2), (-18, 39.5, 3), (-25, 40, 2), (-26, 35.6, 2), (-19, 31, 3), (-17, 22, 1)], 7), 'celik', pah=.8)
    for f, z in ((48, 9.4), (74, 11.6), (3, 4)):
        for y in (-1, 1): E(percin('pim', f, z, y * 12.7, y, 2.1, .4), 'celik', pah=0)
    S.nokta = dict(namlu=yer(372, 0, M), kovan=yer(80, -14, 40), sarjor=yer(K(-60), 0, -60), gez=yer(-3, 0, 50.6), arpacik=yer(154, 0, 50.2), tetik=yer(60, 0, -7), arka=yer(0, 0, -2)); S.yazi = [('KUMRU', 1, 48, 30.2, 34, 7.0, 'kazi'), ('9x19', 1, 106, 28.6, 20, 4.2, 'kazi'), ('9 mm SESSİZ', 1, 300, M, 60, 5.0, 'kazi'), ('9 mm SESSİZ', -1, 300, M, 60, 5.0, 'kazi'), ('S', 1, 1, 9.2, 4, 3.4, 'boyab')]
    return S
def serce():
    S = Silah('serce'); E = S.ekle; M = 32.5
    g = onProfil('surgu', [(-13.4, 20.4, .6), (13.4, 20.4, .6), (13.4, 41.2, 1.8), (10.2, 44.4, 1.4), (-10.2, 44.4, 1.4), (-13.4, 41.2, 1.8)], -14, 170, n=3); isle(g, yanProfil('d2', [(171, 10), (171, 60), (161, 60), (166.4, 41), (169, 30), (169, 10)], 60)); isle(g, *ikiyan([(150, 20), (171, 20), (171, 30), (158, 30)], 11.6, 30)); isle(g, silindir('nd', nk(40, 0, M), nk(190, 0, M), 7.7, 36, 0), silindir('yd', nk(120, 0, 24.2), nk(190, 0, 24.2), 3.9, 20, 0)); isle(g, blok('kov', (64, 97), (-30, 4.0), (32.4, 70)))
    isle(g, *tirnak(-9, 7, 4.9, 2.4, 21.4, 42.2, 12.6)); isle(g, *tirnak(124, 4, 4.9, 2.4, 21.4, 42.2, 12.6)); isle(g, *ikiyan([(29, 34.2, 1), (118, 34.2, 1), (116, 37.6, 1), (31, 37.6, 1)], 12.7, 30)); E(g, 'gricelik', 'mekanizma', .5, 2, 28); E(onProfil('arkak', [(-10.6, 21, 1), (10.6, 21, 1), (10.6, 40, 2), (-10.6, 40, 2)], -15.2, -13), 'polimer', 'mekanizma', .5)
    E(blok('tirnakc', (62, 79), (-14.1, -12), (33.6, 37.4)), 'celik', 'mekanizma', .4); gezArpacik(E, 158, -5, 44.2, 'boyay', .96)
    E(torna('namlu', [(60, 7.3), (171.6, 7.3), (172.4, 6.6)], 36, z=M, delik=4.5, derin=60), 'parlak', pah=0); E(blok('yatak', (61, 98), (-8.8, 8.8), (24, 42.9)), 'parlak', pah=.8); E(torna('kilavuz', [(100, 3.5), (169.6, 3.5), (170, 2.6)], 20, z=24.2), 'celik', pah=0)
    b = yanProfil('govde', [(-14, 20.1), (-20, 19, 2), (-27, 13.4, 3), (-21, 9, 4), (-7, 5.4, 8), (0, -4, 5), (40, -4, 2), (60, 3, 6), (84, 4.2, 5), (96, 6.0, 3), (160, 6.0, 5), (164, 13, 3), (164, 20.1, 1)], 26); isle(b, *[blok('d', (f, f + 5.4), (-30, 30), (2, 9.0)) for f in (118, 132)]); isle(b, *ikiyan([(108, 10.4), (172, 10.4), (172, 13.2), (108, 13.2)], 11.4, 30)); E(b, 'kumbej', pah=1.4, seg=3)
    E(serit('korkuluk', [(98, 6.6), (103, -4), (102.4, -15), (96, -24.4), (76, -26), (54, -25), (43, -19), (38.6, -9), (38, 0)], 12.5, 3.6, sik=44), 'kumbej', pah=1.1, seg=3); E(serit('tetik', [(64, 10), (61.4, 2), (61.2, -7), (64.4, -16)], 7.6, 4.6, sik=20), 'polimer', 'tetik', 1.2, 3); E(serit('tetikic', [(62.4, 4), (62.6, -2), (63, -7), (65.2, -12.6)], 2.6, 3.4, sik=14), 'polimer', 'tetik', .6)
    kabzaDokulu(E, [(9, 21, 45.4, 26, 3.6), (0, 21.8, 45.8, 28, 3.3), (-12, 20, 46.8, 29.8, 3.1), (-34, 14.2, 48.6, 30.8, 3.0), (-60, 6.6, 50.6, 31, 3.0), (-82, 0, 52, 31, 3.1), (-88, -1.8, 52.4, 30.8, 3.2)], on=lambda z: 1.5 * np.exp(-((z + 30) / 4.) ** 2) + 1.6 * np.exp(-((z + 54) / 4.) ** 2), mal='kumbej'); K = lambda z: 20.2 + z * .285
    sarjor(E, K, -122, 17, 22.6, 34.4, [(-120, K(-120) - .8, 41, 27.4, 4), (-127, K(-127) - .4, 42.5, 28.2, 4), (-131, K(-131), 41, 26, 4)]); kumanda(E, (58, 15.0), (35.5, -9.5), None, 13); E(dikLoft('uzatma', [(-88.4, K(-88.4) - .6, 40, 27, 4), (-119.5, K(-119.5) - .6, 40, 27, 4)], 44, 8, fn=lambda q, z: q * (1 - .03 * (np.abs(((z + 88) / 5.2) % 1 - .5) < .18))), 'polimer', 'sarjor', .6)
    E(torna2('secici', [(0, 3.6), (1.6, 3.6), (2, 3.1)], nk(4, 12.4, 31), nk(4, 40, 31), 20), 'celik', 'mekanizma', 0); E(yanProfil('secicik', [(1, 29.4, 1), (13, 30.2, 1), (13, 32.2, 1), (1, 32.8, 1)], 1.8, x=14.2), 'celik', 'mekanizma', .4)
    for f, z in ((47, 9), (72, 11.4), (6, 5)):
        for y in (-1, 1): E(percin('pim', f, z, y * 13, y, 2.1, .4), 'celik', pah=0)
    S.nokta = dict(namlu=yer(173, 0, M), kovan=yer(80, -14, 39), sarjor=yer(K(-60), 0, -60), gez=yer(-5, 0, 49.8), arpacik=yer(158, 0, 49.4), tetik=yer(60.4, 0, -7), arka=yer(0, 0, -2)); S.yazi = [('SERÇE', 1, 46, 27.4, 30, 6.2, 'kazi'), ('9x19', 1, 100, 27.4, 18, 4.4, 'kazi'), ('TEK · ÜÇLÜ', 1, 5, 24.6, 20, 2.6, 'boyab')]
    return S
def sahin():
    S = Silah('sahin'); E = S.ekle; M = 41.
    # namlu bloğu sabit: üçgene yakın kesit, üstü raylı, havalandırma yarıkları
    b = onProfil('blokn', [(-8, 27, 1.5), (8, 27, 1.5), (15.4, 34, 3), (15.4, 42, 3), (9, 55.4, 2), (-9, 55.4, 2), (-15.4, 42, 3), (-15.4, 34, 3)], 92, 246, n=4); isle(b, silindir('nd', nk(180, 0, M), nk(260, 0, M), 6.9, 30, 0)); isle(b, *[blok('r', (100 + i * 10, 105.2 + i * 10), (-20, 20), (52.8, 60)) for i in range(14)]); isle(b, *ikiyan([(150, 44, 2), (222, 44, 2), (218, 48.6, 2), (154, 48.6, 2)], 11.5, 30)); E(b, 'saten', pah=.8, seg=2, aci=28); E(torna('namlu', [(100, 9), (247.4, 9), (248.4, 8.2)], 6, z=M, delik=6.4, derin=70), 'saten', pah=.4)
    # sürgü: arkada geniş, önde iki kol
    g = onProfil('surgu', [(-16.2, 20.6, 1), (16.2, 20.6, 1), (16.2, 40, 3), (10.6, 53.4, 2), (-10.6, 53.4, 2), (-16.2, 40, 3)], -16, 168, n=4); isle(g, blok('on', (90, 200), (-30, 30), (33.4, 80))); isle(g, yanProfil('d', [(-17, 10), (-17, 24), (-11, 46), (-11, 80), (-40, 80), (-40, 10)], 60)); isle(g, blok('kov', (56, 92), (-40, 6.4), (36, 80))); isle(g, *tirnak(-10, 9, 4.0, 2.1, 22.5, 46.4, 14.9, 4.2)); E(g, 'saten', 'mekanizma', .7, 2, 28); E(torna('igne', [(30, 7.6), (92, 7.6)], 30, z=M), 'parlak', 'mekanizma', 0); gezArpacik(E, 60 - 60, 2, 53.0, 'boyab', 1.05) if 0 else None
    a = yanProfil('arpacik', [(226, 54.4), (228, 60.8, .6), (236, 61.4, .8), (243, 54.4)], 4.2); E(a, 'celik', pah=.3); o = onProfil('gez', [(-10.4, 53), (10.4, 53), (8.6, 61.2, .8), (-8.6, 61.2, .8)], -7, 6); isle(o, blok('d', (-30, 30), (-2.3, 2.3), (57.4, 80))); E(o, 'celik', 'mekanizma', .4); E(torna2('an', [(0, 1.2), (.35, 1.2), (.5, .8)], nk(228.4, 0, 58), nk(200, 0, 58), 14), 'boyak', pah=0)
    for x in (-1, 1): E(torna2('gn', [(0, 1.15), (.35, 1.15), (.5, .8)], nk(-6.8, x * 5.2, 58.4), nk(-40, x * 5.2, 58.4), 14), 'boyab', 'mekanizma', 0)
    f = yanProfil('govde', [(-15, 20.2), (-26, 18.4, 3), (-31, 13, 3), (-25, 8.4, 3), (-9, 5.4, 8), (0, -5, 5), (40, -5, 2), (64, 4, 6), (92, 5, 5), (104, 8, 4), (238, 12.4, 5), (240, 26.6, 2), (171, 26.6, 1), (170, 20.2, 1)], 27); isle(f, *ikiyan([(112, 14.6, 1.5), (230, 18.2, 1.5), (230, 21.8, 1.5), (112, 18.4, 1.5)], 12.5, 30)); E(f, 'saten', pah=1.4, seg=3)
    E(serit('korkuluk', [(106, 8), (110, -4), (108, -17), (99, -26.6), (78, -28.6), (56, -27.4), (44, -20), (39.6, -9), (39, 0)], 12.5, 4.0, sik=44), 'saten', pah=1.2, seg=3); E(serit('tetik', [(66, 11), (62.4, 2), (62.4, -8), (67.4, -18.5)], 8.4, 5, sik=20), 'celik', 'tetik', 1.3, 3)
    kabzaDokulu(E, [(9, 22, 49, 27, 3.6), (0, 22.8, 49.4, 29.6, 3.3), (-12, 21, 50.4, 32, 3.0), (-34, 15.4, 52, 33.6, 2.9), (-60, 8.4, 54, 34, 2.9), (-86, 1.4, 56, 34, 3.0), (-94, -.8, 56.6, 33.4, 3.1)], doku=((-8, -84), 6), mal='polimer'); K = lambda z: 21.6 + z * .27
    sarjor(E, K, -95, 16, 25, 38, [(-94.4, K(-94.4) - 1.4, 57, 33.4, 3.2), (-100, K(-100) - 1.2, 58.4, 34, 3.4), (-104, K(-104) - 1, 57, 31, 3.4)], (6.9, 33, 15)); kumanda(E, (60, 15.2), (37.5, -9.5), (4, 30.5) if 0 else None, 13.5)
    E(silindir('emm', nk(4, -17.4, 36), nk(4, 17.4, 36), 4.6, 24, .5), 'celik', 'mekanizma', 0)
    for x in (-1, 1): E(yanProfil('em', [(0, 33, 2), (22, 33.8, 2), (23, 37.6, 1.5), (2, 39.6, 2)], 2.6, x=x * 18.2), 'celik', 'mekanizma', .6)
    E(yanProfil('horoz', [(-12, 22, 1), (-12, 36, 2), (-20, 45, 3), (-29, 46, 2), (-30.5, 41, 2), (-22, 35, 3), (-20, 22, 1)], 8.4), 'celik', pah=.9)
    for f_, z in ((50, 9), (78, 11.6), (3, 4)):
        for y in (-1, 1): E(percin('pim', f_, z, y * 13.5, y, 2.4, .4), 'celik', pah=0)
    S.nokta = dict(namlu=yer(249, 0, M), kovan=yer(74, -14, 46), sarjor=yer(K(-60), 0, -60), gez=yer(-1, 0, 60.4), arpacik=yer(233, 0, 60.6), tetik=yer(61.6, 0, -8), arka=yer(0, 0, -2)); S.yazi = [('ŞAHİN', 1, 172, 38.4, 44, 8.0, 'kazi'), ('.50 AĞIR', -1, 172, 38.4, 40, 6.4, 'kazi'), ('No 0453', 1, 62, 27.6, 30, 4.6, 'kazi')]
    return S
RENK.update(saten=((.45, .45, .455), .24, 1.), matal=((.03, .031, .034), .5, .9), celikk=((.018, .019, .021), .45, 1.), gricelik=((.11, .112, .118), .36, 1.), kumbej=((.165, .118, .070), .58, 0), krom=((.42, .42, .43), .2, 1.), boyay=((.05, .35, .08), .4, 0), polimerd=((.013, .013, .0135), .6, 0))
def saten(c):
    """fırçalanmış nikel: boyuna ince çizgi, az toz"""
    g1, g2, g3 = sb.G(c.p, .05, 3, 331), sb.G(c.p * [1, .03, 1], .00035, 2, 332), sb.G(c.p * [1, .10, 1], .0016, 2, 333); w = sb.asinma(c, .70) * .6; a = np.float32([.46, .455, .45]) * (1 + .025 * g1 + .05 * g2 + .03 * g3)[:, None] * (1 + .28 * w)[:, None]; return sb.bitir(c, a, .235 + .03 * g1 + .05 * g2 + .02 * g3 - .05 * w, 1 + 0 * g1, .0000035 * g2, .42, '2c241b', .008)
sb.SM.update(saten=saten, matal=lambda c: sb.aluminyum(c, (.030, .031, .034), .74, .08), gricelik=lambda c: sb.celik(c, (.090, .092, .098), .36))
if __name__ == '__main__':
    if sys.argv[1] == 'boya':
        for ad in sys.argv[2:]: temiz(); sb.hazirla(globals()[ad](), uz=dict(kumru=1.1, serce=.85, sahin=.95)[ad])
        sys.exit()
    for ad in sys.argv[1:]:
        t = time.time(); temiz(); S = globals()[ad](); n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(ad, len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, f'/tmp/w_{ad}.jpg', ((-90, 8), (52, 16)), uz=dict(kumru=1.15, serce=.75, sahin=.85)[ad], w=1100, h=620, orn=14)
