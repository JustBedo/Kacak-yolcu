# Bomba: çelik tepside beş kalıp patlayıcı, üstünde eğimli denetim kutusu (gösterge, tuş takımı, korumalı anahtar), iki yanda tutamak
# Köken: tepsinin alt ortası. f: tutanın ilerisi, x: solu, z: yukarı (mm)
from silahalet import *
import silahboya as sb
G = gurultu
KUTU = dict(f0=-64., f1=60., x=78., z0=52., z1=63., z2=86.) # denetim kutusu: yakın kenar alçak, uzak kenar yüksek
EG = math.atan2(KUTU['z2'] - KUTU['z1'], KUTU['f1'] - KUTU['f0'])
EKRAN = (30., 27., 84., 26.) # orta x, orta v, en, boy
TUS = {}; _s = ['123', '456', '789', '*0#']
for i_ in range(4):
    for j_ in range(3): TUS[_s[i_][j_]] = (-30. - 16.4 * j_, 39. - 16.4 * i_)
def panelNokta(x, v, h=0.):
    """panel üzerindeki (x sol +, v ileri +, h dışa) noktası -> (f, x, z) mm"""
    c, s = math.cos(EG), math.sin(EG); m = ((KUTU['f0'] + KUTU['f1']) / 2, (KUTU['z1'] + KUTU['z2']) / 2); return m[0] + v * c - h * s, x, m[1] + v * s + h * c
def egik(o):
    """yatay düzlemde (f=v, z=h) kurulan parçayı panele yatırır"""
    a = noktalar(o).astype(float) * 1000; v, h = -a[:, 1], a[:, 2]; c, s = math.cos(EG), math.sin(EG); m = ((KUTU['f0'] + KUTU['f1']) / 2, (KUTU['z1'] + KUTU['z2']) / 2); noktaYaz(o, np.stack([a[:, 0], -(m[0] + v * c - h * s), m[1] + v * s + h * c], 1) * .001); return o
def yanLoft(ad, S, n=40, ara=0, fn=None):
    """x boyunca kesitler: (x, z merkezi, yükseklik, f genişliği, üs, f merkezi)"""
    o = kesitLoft(ad, S, n, ara, fn=fn); a = noktalar(o).copy(); noktaYaz(o, np.stack([-a[:, 1], a[:, 0], a[:, 2]], 1)); return o
def kablo(ad, P, r=1.15, sik=26): return boru(ad, egri(np.array([yer(*p) for p in P]), sik), np.full(sik, r * .001), 10)
def c4():
    S = Silah('c4'); E = S.ekle
    # tepsi: kenarları kıvrık sac
    t = yanProfil('tepsi', [(-101, 24, 1), (-101, 2, 5), (-94, 0, 4), (94, 0, 4), (101, 2, 5), (101, 24, 1), (98.4, 24, 1), (98.4, 4.5, 4), (93, 2.6, 3), (-93, 2.6, 3), (-98.4, 4.5, 4), (-98.4, 24, 1)], 226); isle(t, *[yanProfil('d', yuva(f - 13, f + 13, -5, 9, 0), 40, x=0) for f in ()]); E(t, 'celik', pah=.5)
    for x in (-1, 1):
        k = yanProfil('yan', [(-95, 1, 2), (95, 1, 2), (95, 27, 8), (62, 40, 8), (-62, 40, 8), (-95, 27, 8)], 2.4, x=x * 113.6); isle(k, *[yanProfil('d', yuva(f - 9, f + 9, 9, 17, 3.9), 30, x=x * 113.6) for f in (-72, 72)]); E(k, 'celik', pah=.5)
        for f in (-84, 84): E(vida('v', f, 7.5, x * 114.8, x, 3.2, 1.3), 'parlak', pah=0)
        # tutamak
        P = np.array([yer(f, x * a, z) for f, a, z in ((-50, 112, 29), (-50, 124, 29), (-49, 131, 29.5), (-44, 135.5, 30), (-36, 136.5, 30), (36, 136.5, 30), (44, 135.5, 30), (49, 131, 29.5), (50, 124, 29), (50, 112, 29))]); E(boru('tutamak', egri(P, 60), np.full(60, .0040), 18), 'parlak', pah=0)
        def kl(q, f): return q * (1 + .030 * math.cos(f * 6.2832 / 6.5))
        g = kesitLoft('kilif', [(-35, 30, 17, 17, 2.1, x * 136.5), (-33, 30, 19, 19, 2.1, x * 136.5), (33, 30, 19, 19, 2.1, x * 136.5), (35, 30, 17, 17, 2.1, x * 136.5)], 26, 84, fn=kl); E(g, 'lastik', pah=0)
        for f in (-50, 50): E(silindir('somun', nk(f, x * 114.4, 29), nk(f, x * 118.4, 29), 7.2, 6, .6), 'parlak', pah=.3)
    # beş kalıp: mumlu kâğıda sarılı, uçları katlı
    rs = np.random.default_rng(5)
    for i, f in enumerate(np.linspace(-75, 75, 5)):
        us = 6.; b = yanLoft('kalip%d' % i, [(-108, 25, 34, 28, 3.2, f), (-106.4, 25, 41, 34, 4.4, f), (-101, 25, 44, 36.6, us, f), (101, 25, 44, 36.6, us, f), (106.4, 25, 41, 34, 4.4, f), (108, 25, 34, 28, 3.2, f)], 72, 110); a = noktalar(b).astype(float); n = G(a + i * .31, .017, 3, 40 + i) * .55 + G(a * [.35, 1, 1] + i * .7, .006, 3, 60 + i) * .22; m = np.array([0, -f * .001, .025]); d = a - m; d[:, 0] = 0; a += birim(d) * (n * .001)[:, None]; a[:, 2] += .0004 * rs.normal(); noktaYaz(b, a); b['olc'] = .8; E(b, 'paket', pah=0)
        # uç bantları
        for x in (-1, 1): k = yanLoft('bant%d' % i, [(x * 78 - 0, 25, 45.0, 37.5, us, f), (x * 92, 25, 45.0, 37.5, us, f)][::x], 72, 6); a = noktalar(k).astype(float); q = a - m; q[:, 0] = 0; a += birim(q) * .00042 + birim(q) * ((G(a + i * .31, .017, 3, 40 + i) * .55) * .001)[:, None]; noktaYaz(k, a); k['olc'] = .5; E(k, 'bant', pah=0)
    # kayışlar ve tokaları
    for x in (-52, 52):
        yol_ = [(-103.4, 5), (-104.2, 26), (-101, 43, ), (-92, 49.0), (-75, 49.4), (0, 49.4), (75, 49.4), (92, 49.0), (101, 43), (104.2, 26), (103.4, 5), (98, -1.4), (0, -1.6), (-98, -1.4)]; k = serit('kayis', yol_ + [yol_[0]], 25, 1.7, x, sik=150); k['olc'] = .8; E(k, 'kayis', pah=0)
        E(yanProfil('toka', [(-110, 12, 2), (-110, 40, 2), (-105.0, 40, 1.5), (-105.0, 12, 1.5)], 33, x=x), 'polimer', pah=1.1); E(blok('tokad', (-111.2, -109), (x - 9, x + 9), (18, 34)), 'polimer', pah=.8); E(serit('uc', [(-108.6, 12), (-110, 4), (-111.6, -.5 + 2)], 24, 1.6, x, sik=8), 'kayis', pah=.2)
    # denetim kutusu: eğimli gövde, kenarı fitilli
    K = KUTU; g = yanProfil('kutu', [(K['f0'], K['z0'], 3), (K['f1'], K['z0'], 3), (K['f1'], K['z2'], 5), (K['f0'], K['z1'], 4)], 2 * K['x']); u = K['x']
    egs = lambda ad, x, v, h, r=0: egik(yanProfilUst(ad, x, v, h, r)); isle(g, egs('d', (EKRAN[0] - 45, EKRAN[0] + 45), (EKRAN[1] - 15.5, EKRAN[1] + 15.5), (-3.2, 9), 3)); isle(g, egs('d', (-30 - 2 * 16.4 - 9.6, -30 + 9.6), (39 - 3 * 16.4 - 9.6, 39 + 9.6), (-1.6, 9), 3)); isle(g, *[egik(torna2('d', [(0, 1.3), (9, 1.3)], nk(-47 - 5 * (j // 5), 58 - 4.6 * (j % 5) , -3), nk(-47 - 5 * (j // 5), 58 - 4.6 * (j % 5), 6), 10)) for j in range(0)]); E(g, 'panel', pah=2.2, seg=3)
    E(yanProfil('fitil', [(K['f0'] - 1.6, K['z0'] - 1, 2), (K['f1'] + 1.6, K['z0'] - 1, 2), (K['f1'] + 1.6, K['z0'] + 4, 2), (K['f0'] - 1.6, K['z0'] + 4, 2)], 2 * u + 3.2), 'lastik', pah=.8)
    for x in (-1, 1):
        for v in (-1, 1): p = panelNokta(x * (u - 6.5), v * 55.5, 0); E(egik(torna2('kv', [(0, 3.4), (2.4, 3.4), (2.9, 2.6)], nk(v * 55.5, x * (u - 6.5), -1.2), nk(v * 55.5, x * (u - 6.5), 9), 22)), 'parlak', pah=0); E(egik(torna2('kvd', [(0, 1.7), (.22, 1.7)], nk(v * 55.5, x * (u - 6.5), 1.62), nk(v * 55.5, x * (u - 6.5), 9), 6)), 'lastik', pah=0)
    # gösterge: çerçeve, cam ve arka ışıklı yüzey (ayrı parça)
    c = yanProfilUst('cerceve', (EKRAN[0] - 45, EKRAN[0] + 45), (EKRAN[1] - 15.5, EKRAN[1] + 15.5), (-3.1, 1.3), 3); isle(c, yanProfilUst('d', (EKRAN[0] - EKRAN[2] / 2, EKRAN[0] + EKRAN[2] / 2), (EKRAN[1] - EKRAN[3] / 2, EKRAN[1] + EKRAN[3] / 2), (-9, 9), 1.5)); E(egik(c), 'polimer', pah=.7); e = blok('ekran', (EKRAN[1] - EKRAN[3] / 2 - .5, EKRAN[1] + EKRAN[3] / 2 + .5), (EKRAN[0] - EKRAN[2] / 2 - .5, EKRAN[0] + EKRAN[2] / 2 + .5), (-3., -1.2)); E(egik(e), 'cam', 'ekran', pah=0)
    # tuşlar
    for k, (x, v) in TUS.items(): o = yanProfilUst('tus' + k, (x - 6.3, x + 6.3), (v - 6.3, v + 6.3), (-1.8, 2.9), 2.2); E(egik(o), 'tusk' if k == '*' else 'tusy' if k == '#' else 'tus', pah=1.0, seg=3)
    # korumalı anahtar: kırmızı kapak kalkık durur
    x, v = 54., -29.; E(egik(yanProfilUst('altlik', (x - 10, x + 10), (v - 17, v + 15), (-.5, 1.6), 3)), 'aluminyum', pah=.5); E(egik(torna2('somun', [(0, 6.4), (2.6, 6.4), (3, 5.8)], nk(v, x, 1), nk(v, x, 20), 6)), 'parlak', pah=.2); E(egik(torna2('kol', [(0, 2.6), (3, 2.3), (12, 2.9), (15.5, 3.2), (17, 2.2)], nk(v, x, 2.5), nk(v - 7, x, 20), 18)), 'parlak', pah=0)
    kp = yanProfil('kapak', [(v + 9, 1.2, 1), (v + 15.5, 1.2, 1), (v + 17, 9, 3), (v + 23.5, 24, 4), (v + 16.5, 27.5, 4), (v + 8.5, 11, 2)], 17.5, x=x); isle(kp, yanProfil('d', [(v + 5, 5), (v + 13, 5), (v + 19.3, 23.5), (v + 11.5, 27)], 13.4, x=x)); E(egik(kp), 'boyak', pah=.8); E(egik(silindir('mil', nk(v + 12.2, x - 10, 3.4), nk(v + 12.2, x + 10, 3.4), 1.5, 14)), 'parlak', pah=0)
    # ışık ve anahtar yuvası, uyarı plakası, hoparlör
    x, v = 22., -8.; E(egik(torna2('ledy', [(0, 5.6), (2.2, 5.6), (2.8, 4.9), (2.8, 3.4), (1.2, 3.2)], nk(v, x, -.2), nk(v, x, 9), 28)), 'parlak', pah=0); E(egik(torna2('led', [(0, 3.2), (3.2, 3.2), (4.8, 2.6), (5.7, 1.5), (6, .2)], nk(v, x, .2), nk(v, x, 9), 22)), 'ledk', 'led', pah=0)
    x, v = 22., -31.; E(egik(torna2('kilit', [(0, 8.2), (2.4, 8.2), (3.2, 7.4), (3.2, 5.6), (2.5, 5.4)], nk(v, x, -.2), nk(v, x, 9), 34)), 'parlak', pah=0); E(egik(torna2('kiliti', [(0, 5.5), (2.9, 5.5)], nk(v, x, -.2), nk(v, x, 9), 26)), 'pirinc', pah=0); E(egik(blok('anahtar', (v - 5.5, v + 5.5), (x - 1.1, x + 1.1), (2, 17))), 'parlak', pah=.5); E(egik(yanProfil('anahtarb', yuva(v - 9.5, v + 9.5, 13, 27, 5), 2.0, delik=[daire(v, 21.5, 2.6, 16)], x=x)), 'parlak', pah=.4)
    E(egik(yanProfilUst('plaka', (36, 72), (-58, -48), (-.4, .8), 1.5)), 'boyas', pah=.25)
    for j in range(15): a_, b_ = j % 5, j // 5; E(egik(torna2('hop%d' % j, [(0, 1.45), (.35, 1.45)], nk(-46 - 4.6 * b_, -38 - 4.6 * a_, .02), nk(-46 - 4.6 * b_, -38 - 4.6 * a_, 9), 12)), 'lastik', pah=0)
    # anten
    a, b = nk(K['f1'] - 9, 64, 80), nk(K['f1'] + 3, 70, 178); E(torna2('anten', [(0, 6.2), (9, 6.2), (10, 5.2), (16, 5.0), (18, 3.6), (84, 3.1), (90, 2.9), (93.5, 1.6)], a, b, 22), 'lastik', pah=0); E(torna2('antenb', [(6.5, 6.7), (10.5, 6.7), (11, 6.2)], a, b, 22), 'pirinc', pah=0)
    # fünyeler (sol) ve kabloları
    rk = ['kablok', 'kabloy', 'kablom', 'kablos', 'kablok']
    for i, f in enumerate(np.linspace(-75, 75, 5)):
        x0 = 99.; E(silindir('funye%d' % i, nk(f, x0, 34), nk(f, x0, 60), 3.3, 18, .5), 'parlak', pah=0); E(torna2('funyek%d' % i, [(0, 3.9), (5, 3.9), (6, 2.6)], nk(f, x0, 57), nk(f, x0, 80), 16), rk[i], pah=0); zz = 60 + rs.uniform(0, 6); fy = np.clip(f * .55 + rs.uniform(-6, 6), -46, 46)
        for j, dx in enumerate((-1.3, 1.3)): E(kablo('k%d%d' % (i, j), [(f + dx, x0, 62), (f + dx, x0 + 1, 71), (f * .92 + dx * 1.6, x0 - 2, 82 + 2 * j + 2 * (i % 2)), (f * .75 + fy * .25, x0 - 9, 84 + 3 * j), (fy + dx, x0 - 16, 74 + 2 * j), (fy + dx * 1.2, u + 1, zz)], 1.15), rk[i] if j == 0 else 'lastik', pah=0)
        E(torna2('gecis%d' % i, [(0, 3.4), (2.6, 3.4), (3.6, 2.4)], nk(fy, u - .6, zz), nk(fy, u + 9, zz), 16), 'lastik', pah=0)
    # pil takımı (sağ): dört hücre, maviyle sarılı
    for i in range(3):
        o = torna('pil%d' % i, [(-34 + 0, 8.2), (-33, 9.2), (33, 9.2), (34, 8.2)], 28, x=-93, z=57.4); a = noktalar(o); a[:, 1] += -(-41 + 41 * i) * 0; noktaYaz(o, a); a[:, 0] += [0, -.0, 0][i]; bpy.data.objects.remove(o)
    pil = kesitLoft('pil', [(-50, 58, 15, 25, 2.6, -92.5), (-48.6, 58, 18.6, 28.6, 2.9, -92.5), (48.6, 58, 18.6, 28.6, 2.9, -92.5), (50, 58, 15, 25, 2.6, -92.5)], 48, 44, fn=lambda q, f: np.c_[q[:, 0], q[:, 1] * (1 - .085 * np.exp(-(q[:, 0] / 1.6) ** 2)) * (1 - .035 * np.exp(-((abs(f)) / 1.6) ** 2))]); E(pil, 'pilk', pah=0); E(serit('pilb', [(-20, 67.6), (20, 67.6)], 30.2, .5, -92.5), 'boyas', pah=.1)
    for j, m_ in enumerate(('kablok', 'lastik')): E(kablo('pk%d' % j, [(49, -90 - 5 * j, 58), (58, -90 - 5 * j, 59 + j), (66, -84 - 2 * j, 66 + 2 * j), (64, -70, 72 + 3 * j), (61, -60 + 5 * j, 70 + 1 * j)], 1.35), m_, pah=0)
    for f in (-28, 28): E(serit('kelepce', [(f, 0)] * 1 + [(f, 1)], 1, 1, 0) if 0 else blok('kel', (f - 2, f + 2), (-108.5, -76.5), (66.7, 68.3)), 'polimer', pah=.4)
    S.nokta = dict(sol=yer(0, 136.5, 30), sag=yer(0, -136.5, 30), led=yer(*panelNokta(22, -8, 5)), ekran=yer(*panelNokta(EKRAN[0], EKRAN[1], -1.2)), **{'tus' + k: yer(*panelNokta(x, v, 2.9)) for k, (x, v) in TUS.items() if k.isdigit()}, tusd=yer(*panelNokta(*TUS['#'], 2.9)), anahtar=yer(*panelNokta(54, -33, 18)))
    S.yazi = [(k, 2, *panelNokta(x, v)[:1], x, 9, 7.2, 'siyah') for k, (x, v) in TUS.items() if k not in '*#'] + [('X', 2, panelNokta(0, TUS['*'][1])[0], TUS['*'][0], 9, 6.4, 'boyab'), ('OK', 2, panelNokta(0, TUS['#'][1])[0], TUS['#'][0], 9, 5.6, 'boyab'), ('DİKKAT', 2, panelNokta(0, -51)[0], 54, 30, 4.4, 'siyah'), ('BOMBA DÜZENEĞİ', 2, panelNokta(0, -55.4)[0], 54, 30, 2.9, 'siyah'), ('KUR', 2, panelNokta(0, -41.6)[0], 54, 9, 3.4, 'boyab'), ('HAZIR', 2, panelNokta(0, 1.4)[0], 22, 9, 3.2, 'boyab')]
    for i, f in enumerate(np.linspace(-75, 75, 5)): S.yazi.append(('PATLAYICI MADDE  0.57 KG', 3, f, 24, 90, 5.6, 'sari')) if 0 else None
    S.yazi += [('PATLAYICI MADDE', 2, f, 0, 90, 7., 'boyas') for f in (-75, 75)]
    return S
def yanProfilUst(ad, x, v, h, r=0):
    """üstten görünüş dikdörtgeni: x aralığı, v (ileri) aralığı, h (yükseklik) aralığı; köşeleri r ile yuvarlak"""
    x, v = sorted(x), sorted(v); o = yanProfil(ad, yuva(x[0], x[1], v[0], v[1], r) if r else [(x[0], v[0]), (x[1], v[0]), (x[1], v[1]), (x[0], v[1])], h[1] - h[0]); a = noktalar(o).astype(float) # (kal, -f, z) -> f: x, z: v
    b = np.stack([-a[:, 1], -a[:, 2], a[:, 0] + (h[0] + h[1]) * .0005], 1); noktaYaz(o, b); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def paket(c):
    """mumlu kâğıt: kırışıklar, yağ lekesi, kenarda açılma"""
    g1, g2 = G(c.p, .03, 4, 301), G(c.p, .004, 3, 302); k1 = 1 - np.abs(G(c.p * [1, 1.5, 1.5], .016, 3, 303)) * 2.2; k2 = 1 - np.abs(G(c.p * [.6, 1, 1], .0055, 3, 304)) * 2.4; kir = yum(.72, 1., k1) * .7 + yum(.70, 1., k2) * .4; a = srgb('565a34') * (1 + .16 * g1 + .07 * g2)[:, None]; le = yum(.25, .6, G(c.p, .05, 3, 305)); a = a * (1 - .28 * le)[:, None]; w = sb.asinma(c, .62) * .5 + .35 * kir; a = a * (1 + .55 * w)[:, None] + .012 * w[:, None]; return sb.bitir(c, a, .50 + .10 * g1 - .14 * le + .10 * kir, 0 * g1, .00016 * kir + .00003 * g2, .4, '6a5a45', .06)
def bant(c): g1, g2 = G(c.p, .012, 3, 311), G(c.p * [.4, 1, 1], .0016, 2, 312); a = srgb('b9a06a') * (1 + .10 * g1 + .05 * g2)[:, None]; w = sb.asinma(c, .6) * .5; a = a * (1 - .3 * w)[:, None]; return sb.bitir(c, a, .40 + .06 * g1, 0 * g1, .00004 * g2, .5, '4a3a28', .05)
def kayis(c):
    u, v = c.p[:, 0] / .00125, (c.p[:, 1] + c.p[:, 2]) / .0014; q = np.abs(np.sin(np.pi * u)) * np.abs(np.sin(np.pi * v + np.pi * np.floor(u) * .5)); g1 = G(c.p, .02, 3, 321); a = srgb('7d6a48') * (1 + .10 * g1)[:, None] * (.70 + .36 * q)[:, None]; return sb.bitir(c, a, .86 + .05 * g1, 0 * g1, .00016 * q, .35, '4a3a28', .06)
def renkli(r, pur=.42): return lambda c: sb.polimer(c, tuple(srgb(r)), pur)
sb.SM.update(paket=paket, bant=bant, kayis=kayis, panel=lambda c: sb.boyali(c, '3a3f41', .55), tus=renkli('cfccc0', .50), tusk=renkli('9c241c', .5), tusy=renkli('2f6e35', .5), kablok=renkli('a3201a', .38), kabloy=renkli('c9a21e', .38), kablom=renkli('1f4f9c', .38), kablos=renkli('3b7f3a', .38), pilk=renkli('1d4c8f', .30), ledk=lambda c: sb.mercek(c, (.30, .010, .006)))
RENK.update(paket=((.09, .10, .035), .5, 0), bant=((.48, .35, .15), .4, 0), kayis=((.2, .145, .065), .85, 0), panel=((.042, .05, .053), .55, .1), tus=((.62, .6, .52), .5, 0), tusk=((.33, .02, .012), .5, 0), tusy=((.03, .16, .035), .5, 0), kablok=((.36, .015, .01), .38, 0), kabloy=((.58, .36, .015), .38, 0), kablom=((.015, .08, .33), .38, 0), kablos=((.045, .21, .042), .38, 0), pilk=((.012, .073, .27), .3, 0), ledk=((.4, .01, .01), .1, .3), boyas=((.57, .33, .012), .45, 0))
if __name__ == '__main__':
    if 'boya' in sys.argv: temiz(); sb.hazirla(c4(), acilar_=((180, 50), (-128, 26)), uz=.95); sys.exit()
    t = time.time(); temiz(); S = c4(); n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/c4.jpg', ((0, 42), (-128, 26)), uz=.95, w=1100, h=700, orn=16)
