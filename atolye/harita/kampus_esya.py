# Kampüsün eşyaları: siperler, ağaçlar, sıralar, atölye ve laboratuvar donanımı, tabelalar
from kampus_kit import *
Y = Y1
_sandik = sandik
def sandik(S, x, z, y, b=1.4, h=None, don=0., mal='tahta', **q):
    """hangarda tahta sandık, kampüsün geri kalanında palet üstünde koliler"""
    if S.bolge == 'e_hangar': return _sandik(S, x, z, y, b, h, don, mal, **q)
    c = yer(x, y, z, don); w = b / 2; h = h or b * .92; kutular(S, 'ahsap', c, [[-w, .10, -w + i * b / 6 + .01] for i in range(6)] + [[-w, 0, d_] for d_ in (-w, -.05, w - .1)], [[w, .125, -w + (i + 1) * b / 6 - .01] for i in range(6)] + [[w, .10, d_ + .1] for d_ in (-w, -.05, w - .1)], .004, (), don=True); n = 2; m = max(2, int(round((h - .125) / .42))); g = (h - .125) / m; r = S.r; lo, hi = [], []
    for j in range(m):
        for i in range(n):
            for k in range(n): e = r.uniform(.004, .022, 3); lo.append([-w + i * w + e[0], .125 + j * g, -w + k * w + e[1]]); hi.append([-w + (i + 1) * w - e[2], .125 + (j + 1) * g - .003, -w + (k + 1) * w - e[1]])
    lo, hi = np.array(lo), np.array(hi); kutular(S, 'karton', c, lo, hi, .008, (), ton=ton_(S, len(lo), .16)); o = (lo + hi) / 2; q = np.c_[o[:, 0] - .028, hi[:, 1] - .001, lo[:, 2] - .002]; p = np.c_[o[:, 0] + .028, hi[:, 1] + .0015, hi[:, 2] + .002]; kutular(S, 'bez', c, q, p, 0, (), yog=.3); q[:, 1] = hi[:, 1] - .10; kutular(S, 'bez', c, q, p, 0, (), yog=.3); S.engel(c, (-w, 0, -w), (w, h, w), 'ahsap'); return c, h
def cop(S, x, z, y, don=0.):
    """silindir çöp kutusu"""
    o = [x, y, z]; torna(S, 'antrasit', [(.20, 0), (.20, .04), (.22, .05), (.22, .74), (.235, .76), (.235, .80), (.15, .82), (.14, .74)], o, 24); torna(S, 'petrol', [(.223, .30), (.223, .48)], o, 24, yog=.4); S.donel(o, [(.23, 0), (.23, .8)], 'metal', 10)
def dolapK(S, x, z, y, don=0., w=1.5, h=1.35, d=.65, mal='turuncu', teker=True):
    """çekmeceli tekerlekli takım dolabı"""
    c = yer(x, y, z, don); a = .12 if teker else .04; kutu(S, mal, c, -w / 2, w / 2, a, h, -d / 2, d / 2, .012, ()); kutu(S, 'antrasit', c, -w / 2 - .02, w / 2 + .02, h, h + .04, -d / 2 - .02, d / 2 + .02, .008, ()); n = 5; H = np.linspace(a + .05, h - .05, n + 1); lo, hi, l2, h2 = [], [], [], []
    for k in range(2):
        s0 = -w / 2 + .04 + k * (w - .06) / 2; s1 = s0 + (w - .10) / 2
        for i in range(n): lo.append([s0, H[i] + .008, d / 2]); hi.append([s1, H[i + 1] - .008, d / 2 + .018]); l2.append([s0 + .06, H[i + 1] - .05, d / 2 + .018]); h2.append([s1 - .06, H[i + 1] - .03, d / 2 + .038])
    kutular(S, mal, c, lo, hi, .005, ('arka',), yog=.6); kutular(S, 'aluminyum', c, l2, h2, .004, ('arka',), yog=.3)
    if teker: [torna(S, 'lastik', [(.02, -.025), (.058, -.022), (.06, 0), (.058, .022), (.02, .025)], c.nok([s, .06, e]), 12, eksen=c.a, yog=.2) for s in (-w / 2 + .12, w / 2 - .12) for e in (-d / 2 + .1, d / 2 - .1)]
    S.engel(c, (-w / 2 - .02, 0, -d / 2 - .02), (w / 2 + .02, h + .04, d / 2 + .04), 'metal')
def dolapSira(S, p0, p1, y, h=1.95, mal='panelpetrol', d=.48):
    """öğrenci dolapları: duvar boyunca"""
    c, L = cephe(p0, p1, y); n = max(1, int(round(L / .42))); w = L / n; kutu(S, 'antrasit', c, 0, L, 0, .08, 0, d - .04, .004, ('arka', 'alt')); kutu(S, 'antrasit', c, 0, L, h, h + .03, 0, d + .01, .006, ('arka',)); kutu(S, 'aluminyum', c, 0, L, .08, h, 0, d - .02, .004, ('arka', 'alt', 'ust')); X = np.arange(n) * w; lo = np.array([[x + .008, a + .008, d - .02] for x in X for a in (.08, (h + .08) / 2)]); g = (h - .08) / 2; kutular(S, mal, c, lo, lo + [w - .016, g - .016, .02], .005, ('arka',), yog=.5); kutular(S, 'aluminyum', c, lo + [w - .09, g * .45, .02], lo + [w - .06, g * .45 + .12, .04], .004, ('arka',), yog=.2); q = np.concatenate([lo + [.10, g - .12 - .035 * i, .0205] for i in range(3)]); kutular(S, 'antrasit', c, q, q + [w - .22, .012, .001], 0, ('arka',), yog=.1); S.engel(c, (0, 0, 0), (L, h + .03, d), 'metal')
def otomat(S, x, z, y, don, mal='panelpetrol'):
    """içecek otomatı"""
    c = yer(x, y, z, don); kutu(S, mal, c, -.46, .46, .06, 1.86, -.40, .38, .02, ()); kutu(S, 'antrasit', c, -.44, .44, 0, .06, -.36, .34, .004, ('alt',)); kutu(S, 'camfak', c, -.40, .18, .62, 1.72, .38, .386, .002, ('arka',)); r = S.r
    for i in range(5): kutu(S, 'aluminyum', c, -.40, .18, .64 + i * .21, .655 + i * .21, .386, .394, .001, ('arka',), yog=.2); [torna(S, ['kirmizi', 'plastikmavi', 'turuncu', 'yaprakyesil'][r.integers(4)], [(.028, 0), (.028, .12), (.02, .13), (0, .13)], c.nok([-.36 + k * .083, .66 + i * .21, .40]), 10, yog=.3) for k in range(7)]
    kutu(S, 'antrasit', c, -.34, .12, .22, .44, .38, .39, .004, ('arka',)); kutu(S, 'ledisik', c, .24, .40, 1.32, 1.46, .38, .388, .003, ('arka',)); kutu(S, 'aluminyum', c, .25, .39, 1.05, 1.24, .38, .39, .003, ('arka',)); S.engel(c, (-.46, 0, -.40), (.46, 1.86, .40), 'metal')
def bankK(S, x, z, y, don=0., w=2.2, sirt=True):
    """beton ayaklı ahşap bank"""
    c = yer(x, y, z, don); [kutu(S, 'beton', c, s - .09, s + .09, 0, .40, -.24, .24, .015, ('alt',)) for s in (-w / 2 + .3, w / 2 - .3)]; kutular(S, 'lambri', c, [[-w / 2, .40, -.24 + i * .125] for i in range(4)], [[w / 2, .445, -.24 + i * .125 + .11] for i in range(4)], .008, ())
    if sirt: kutular(S, 'lambri', c, [[-w / 2, .58 + i * .15, -.27 - i * .02] for i in range(2)], [[w / 2, .70 + i * .15, -.235 - i * .02] for i in range(2)], .008, ()); [kutu(S, 'antrasit', c, s - .02, s + .02, .3, .86, -.30, -.27, .004, (), yog=.3) for s in (-w / 2 + .3, w / 2 - .3)]; S.engel(c, (-w / 2, .4, -.32), (w / 2, .88, -.23), 'ahsap')
    S.engel(c, (-w / 2, 0, -.24), (w / 2, .445, .26), 'ahsap')
def bariyer(S, x, z, y, don=0.): nesne(S, 'concrete_road_barrier', x, y, z, don, 1.18)
def betonBlok(S, x, z, y, don=0., w=2.0, h=1.2, d=.7, mal='beton', bant=True):
    """bekleme bloğu: siper olan sade beton kütle"""
    c = yer(x, y, z, don); kutu(S, mal, c, -w / 2, w / 2, 0, h, -d / 2, d / 2, .03, ('alt',)); bant and [kutu(S, 'panelpetrol', c, -w / 2 - .004, w / 2 + .004, h - .26, h - .14, -d / 2 - .004, d / 2 + .004, .004, ('ust', 'alt'))]; S.engel(c, (-w / 2, 0, -d / 2), (w / 2, h, d / 2))
def afisPano(S, x, z, y, don, no=(13, 14)):
    """iki ayaklı duyuru panosu; boyu geçilmez, arkasına saklanılır"""
    c = yer(x, y, z, don); [kutu(S, 'antrasit', c, s - .05, s + .05, 0, 2.25, -.05, .05, .006, ('alt',)) for s in (-1.05, 1.05)]; kutu(S, 'aluminyum', c, -1.0, 1.0, .35, 2.15, -.06, .06, .012, ())
    for q in (c, c.ters(0, 0)): duzlem(S, 'keche', q, box(-.93, .42, .93, 1.55), .063, .9); panoYuz(S, q, 0, 1.62, 1.86, .465, no[0], .064); [duzlem(S, m, q, box(a, b, a + w, b + h), .066 + .0005 * i, 0) for i, (m, a, b, w, h) in enumerate((('beyaz', -.85, .6, .42, .60), ('turuncu', -.36, .78, .34, .48), ('beyaz', .05, .56, .30, .42), ('plastikmavi', .42, .66, .44, .62), ('beyaz', -.30, .48, .28, .22)))]
    S.engel(c, (-1.1, 0, -.07), (1.1, 2.2, .07), 'metal')
def cicekli(S, x0, x1, z0, z1, y, n=14, boy=.55):
    """bitki kutusunun içine alçak çalılar"""
    r = S.r
    for _ in range(n): x, z = r.uniform(x0 + .3, x1 - .3), r.uniform(z0 + .3, z1 - .3); cali(S, x, z, y, .26, boy * r.uniform(.8, 1.2), 'sarmasik' if r.random() < .72 else 'begonvil', 12)
def yesilKutu(S, x0, x1, z0, z1, y, h, n=14, boy=.55): import kampus; kampus.yesilSet(S, x0, x1, z0, z1, y, h); cicekli(S, x0, x1, z0, z1, y + h - .1, n, boy)
def laboratuvarTezgah(S, x0, x1, z, y, d=.75, h=.92):
    kasaDk(S, 'panelpetrol', x0 + .04, x1 - .04, y, y + h - .05, z - d / 2 + .05, z + d / 2 - .05, .01, ('alt',)); kasaDk(S, 'antrasit', x0, x1, y + h - .05, y + h, z - d / 2, z + d / 2, .008, ()); govdeKutu(S, x0, x1, y, y + h, z - d / 2, z + d / 2, 'ahsap'); n = int((x1 - x0) / .6)
    for e in (-1, 1): c = Cerceve([(x0 + x1) / 2, y, z + e * (d / 2 - .05)], [e, 0, 0]); w = (x1 - x0 - .16) / n; kutular(S, 'beyaz', c, [[-(x1 - x0) / 2 + .08 + i * w + .01, .1, 0] for i in range(n)], [[-(x1 - x0) / 2 + .08 + (i + 1) * w - .01, h - .09, .018] for i in range(n)], .005, ('arka',), yog=.4); kutular(S, 'aluminyum', c, [[-(x1 - x0) / 2 + .08 + i * w + w / 2 - .08, h - .18, .018] for i in range(n)], [[-(x1 - x0) / 2 + .08 + i * w + w / 2 + .08, h - .16, .038] for i in range(n)], .004, ('arka',), yog=.2)
# ---- yerler ----
def savunma(S):
    S.bolge = 'e_savunma'; [bankK(S, x, 2.75, Y, 0) for x in (32.5, 50.8)]; yesilKutu(S, 33.2, 36.2, 11.0, 12.4, Y, .55); yesilKutu(S, 48.2, 51.2, 11.0, 12.4, Y, .55); [gencAgac(S, x, 11.7, Y + .4, 4.4, t, False) for x, t in ((34.7, 3), (49.7, 4))]; totem(S, 41.6, 3.9, Y, 0, (0, 10)); cop(S, 35.2, 2.8, Y); nesne(S, 'outdoor_table_chair_set_01', 48.0, Y, 5.2, 30); nesne(S, 'outdoor_table_chair_set_01', 34.0, Y, 5.6, 110); [halkaLamba(S, x, z, Y) for x, z in ((30.2, 12.1), (52.8, 12.1))]
def meydan(S):
    S.bolge = 'e_meydan'; [gencAgac(S, x, z, Y + .3, 4.8, t, False) for x, z, t in ((35.2, 27.5, 11), (48.8, 33.5, 12))]; [cali(S, x + a, z + b, Y + .36, .28, .5, 'sarmasik', 14) for x, z in ((35.2, 27.5), (48.8, 33.5)) for a, b in ((.6, .3), (-.5, .5), (.1, -.75), (-.7, -.3))]; betonBlok(S, 36.1, 34.6, Y, 0, 2.2, 1.2); betonBlok(S, 47.9, 24.2, Y, 90, 2.2, 1.2); afisPano(S, 47.6, 18.4, Y, 20); yesilKutu(S, 38.6, 41.0, 20.6, 21.9, Y, .95, 10); bankK(S, 34.0, 32.2, Y, 90); bankK(S, 50.1, 28.6, Y, -90); totem(S, 37.4, 38.9, Y, 0, (1, 7)); [halkaLamba(S, x, z, Y) for x, z in ((36.9, 23.2), (47.1, 35.6), (36.9, 38.2))]; cop(S, 50.3, 31.2, Y); sandik(S, 44.4, 37.2, Y, 1.25, don=12, mal='tahta'); nesne(S, 'potted_plant_02', 33.8, Y, 24.4, 0, 1.2); nesne(S, 'potted_plant_02', 50.3, Y, 22.2, 60, 1.2)
def teras(S):
    """A alanı siperleri"""
    S.bolge = 'e_teras'; o, h = sandik(S, 64.6, 10.2, Y, 1.45, don=6); sandik(S, 64.7, 10.25, Y + h, 1.05, don=-14); sandik(S, 66.1, 9.9, Y, 1.1, don=-4, mal='ahsap2'); betonBlok(S, 70.6, 14.9, Y, 0, 2.6, 1.25); betonBlok(S, 66.2, 16.6, Y, 90, 2.0, 1.25); yesilKutu(S, 70.0, 73.0, 5.0, 6.4, Y, .95, 12); yesilKutu(S, 62.0, 63.2, 12.6, 15.8, Y, .6, 10); afisPano(S, 63.6, 4.6, Y, 0, (14, 13)); totem(S, 73.6, 20.0, Y, -90, (3, 12)); bariyer(S, 68.4, 20.0, Y, 4); bariyer(S, 70.3, 20.15, Y, -3); [bankK(S, 74.5, z, Y, -90) for z in (13.4, 9.6)]; [halkaLamba(S, x, z, Y) for x, z in ((61.0, 21.2), (73.9, 6.8), (72.6, 25.6))]
    gencAgac(S, 63.2, 23.2, Y + .3, 4.6, 21, False); gencAgac(S, 78, 24.4, Y + .3, 4.2, 22, False); [cali(S, x + a, z + b, Y + .36, .28, .5, 'sarmasik', 14) for x, z in ((63.2, 23.2), (78, 24.4)) for a, b in ((.7, .3), (-.6, .5), (.1, -.8))]; cop(S, 61.0, 5.0, Y); nesne(S, 'wooden_military_crate', 66.2, Y + 1.05, 9.9, 20, 1.); nesne(S, 'outdoor_table_chair_set_01', 72.0, Y, 24.2, 70)
def hangar(S):
    """B alanı siperleri ve atölye donanımı"""
    S.bolge = 'e_hangar'; o, h = sandik(S, 9.6, 17.6, Y, 1.55, don=4); sandik(S, 9.5, 17.6, Y + h, 1.1, don=-12, mal='ahsap2'); sandik(S, 11.1, 17.9, Y, 1.15, don=9, mal='ahsap2'); sandik(S, 19.0, 9.3, Y, 1.45, don=-6); dolapK(S, 18.8, 16.6, Y, 80); dolapK(S, 7.0, 9.6, Y, 90, mal='kirmizi'); dolapK(S, 4.0, 14.0, Y, 90, 2.2, 1.0, .7, 'plastikmavi', False); dolapK(S, 4.0, 17.0, Y, 90, 1.5, 1.35); nesne(S, 'portable_generator', 21.6, Y, 13.2, 40, 1.35); nesne(S, 'tool_cart', 12.0, Y, 9.2, 200, 1.1); nesne(S, 'metal_tool_chest', 4.1, Y + 1.22, 14.4, 90); nesne(S, 'ladder_sectioned_01', 25.4, Y, 14.6, -90, 1.4); bariyer(S, 14.4, 21.6, Y, 5); bariyer(S, 16.3, 21.7, Y, -4)
    [nesne(S, 'Barrel_01', x, Y, z, t, 1.05) for x, z, t in ((24.9, 24.8, 0), (24.1, 25.0, 60), (25.0, 24.0, 120), (4.1, 4.2, 30), (4.9, 4.1, 80))]; [nesne(S, 'old_tyre', 4.5, Y + i * .2, 24.6, 40 * i) for i in range(3)]; [nesne(S, 'korean_fire_extinguisher_01', x, Y, z, d) for x, z, d in ((25.7, 11.2, -90), (3.4, 20.6, 90))]; nesne(S, 'propane_tank', 24.9, Y, 4.6, 0); nesne(S, 'hand_truck', 22.4, Y, 4.1, 10); nesne(S, 'wooden_crate_01', 21.0, Y, 4.6, 12, 1.2); nesne(S, 'wooden_military_crate', 6.2, Y, 23.8, 100, 1.2)
    o = yer(4.1, Y, 9.4, 90); kutu(S, 'lambri', o, -1.6, 1.6, .86, .93, -.42, .42, .008, ()); [kutu(S, 'antrasit', o, s - .04, s + .04, 0, .86, d - .04, d + .04, .004, ('alt',), yog=.3) for s in (-1.5, 1.5) for d in (-.35, .35)]; kutu(S, 'antrasit', o, -1.55, 1.55, .25, .29, -.38, .38, .005, ()); S.engel(o, (-1.6, 0, -.42), (1.6, .93, .42), 'ahsap'); torna(S, 'aluminyum', [(.30, 0), (.34, .05), (.34, .5), (.22, .62), (.10, .66), (0, .66)], o.nok([-.7, .93, 0]), 24); torna(S, 'antrasit', [(.05, 0), (.05, .86), (0, .86)], o.nok([-.7, .93, 0]), 14); nesne(S, 'classic_laptop', 4.1, Y + .93, 8.4, 90) # motor parçası
def muhendislik(S):
    S.bolge = 'e_muhendislik'; dolapSira(S, (3.02, 31.0), (3.02, 28.05), 0, mal='turuncu'); dolapSira(S, (19.98, 39.2), (19.98, 43.2), 0); dolapSira(S, (3.02, 43.2), (3.02, 39.4), 0); otomat(S, 19.5, 31.0, 0, -90); otomat(S, 19.5, 32.1, 0, -90, 'kirmizi'); afisPano(S, 11.4, 36.0, 0, 90); betonBlok(S, 6.0, 36.2, 0, 0, 2.2, 1.05, .8, 'lambri', False); o, h = sandik(S, 16.6, 40.6, 0, 1.4, don=5); sandik(S, 15.2, 41.0, 0, 1.0, don=-8, mal='ahsap2'); nesne(S, 'sofa_03', 11.8, 0, 42.6, 180); nesne(S, 'potted_plant_02', 13.7, 0, 42.6, 0, 1.3); nesne(S, 'potted_plant_02', 3.8, 0, 32.6, 0, 1.3)
    [(nesne(S, 'SchoolDesk_01', x, 0, z, d), nesne(S, 'SchoolChair_01', x + .1, 0, z + .75, d + 180)) for x, z, d in ((17.8, 34.0, 10), (6.4, 40.6, -15))]; nesne(S, 'korean_fire_extinguisher_01', 19.6, 0, 34.4, -90); cop(S, 9.5, 28.6, 0)
def laboratuvar(S):
    S.bolge = 'e_laboratuvar'; laboratuvarTezgah(S, 22.2, 25.4, 34.75, 0, .75); laboratuvarTezgah(S, 23.2, 26.4, 38.4, 0, .75); h = .92; nesne(S, 'industrial_microscope', 23.0, h, 34.7, 180); nesne(S, 'industrial_microscope', 25.4, h, 38.4, 0); [nesne(S, 'chemistry_set', x, h, z, d) for x, z, d in ((24.3, 34.8, 10), (24.4, 38.3, 200))]; nesne(S, 'classic_laptop', 23.7, h, 38.4, 170, .8); nesne(S, 'korean_fire_extinguisher_01', 20.8, 0, 38.6, 90)
def amfi(S):
    S.bolge = 'e_amfi'; c = yer(57.2, Y, 18.4, 0); kutu(S, 'lambri', c, -.45, .45, 0, 1.05, -.28, .28, .015, ('alt',)); kutu(S, 'panelpetrol', c, -.40, .40, .2, .9, .28, .29, .004, ('arka',)); S.engel(c, (-.45, 0, -.28), (.45, 1.05, .28), 'ahsap'); nesne(S, 'classic_laptop', 57.2, Y + 1.05, 18.4, 180, .8); nesne(S, 'projector_screen', 53.0, Y + .44, 18.3, 20)
def toren(S):
    S.bolge = 'e_toren'
    for i, x in enumerate((36.3, 47.7)):
        for j, z in enumerate((48.9, 56.1)): gencAgac(S, x, z, .4, 5.0, 31 + i * 2 + j, False); cicekli(S, x - .8, x + .8, z - 1.7, z + 1.7, .45, 9, .5)
    betonBlok(S, 42.0, 53.6, 0, 0, 2.6, 1.25); sandik(S, 34.2, 52.6, 0, 1.35, don=5); betonBlok(S, 49.6, 50.6, 0, 90, 2.0, 1.2); [halkaLamba(S, x, z, 0) for x, z in ((34.0, 46.4), (50.0, 46.4), (34.0, 58.6), (50.0, 58.6))]; [bankK(S, x, z, 0, d) for x, z, d in ((33.7, 49.0, 90), (50.3, 56.0, -90))]; cop(S, 50.3, 53.8, 0)
def bati(S):
    S.bolge = 'e_bati'; nesne(S, 'covered_car', 5.6, 0, 55.4, 90, 1.); betonBlok(S, 10.6, 50.4, 0, 90, 2.2, 1.2); [halkaLamba(S, x, z, 0) for x, z in ((4.7, 49.6), (11.3, 57.0))]; yesilKutu(S, 4.4, 5.8, 45.0, 48.4, 0, .55, 9); gencAgac(S, 5.1, 46.7, .4, 4.6, 41, False); cop(S, 11.4, 46.0, 0); sandik(S, 7.2, 51.6, 0, 1.1, don=8, mal='ahsap2')
    for i in range(6): x = 11.75; z = 52.6 + i * .5; boru(S, 'aluminyum', [(x, 0, z), (x, .75, z), (x - .6, .75, z), (x - .6, 0, z)], .022, 8, yog=.3) # bisiklet demirleri
    S.engel(Cerceve([11.1, 0, 52.5], [1, 0, 0]), (0, 0, 0), (.7, .8, 2.7), 'y:metal')
def camlik(S):
    S.bolge = 'e_camlik'; import kampus; r = np.random.default_rng(77); T = Sahne(1); T.bolge = 'x'; kampus.camlik(T); gx, gz, gy = T.yamac; yuk = lambda x, z: float(gy[np.abs(gx - x).argmin(), np.abs(gz - z).argmin()])
    for i, (x, z) in enumerate([(77.4, 30.0), (79.2, 37.0), (77.0, 43.0), (79.4, 49.6), (77.6, 56.0)]): servi(S, x, z, yuk(x, z) - .1, 4.6 + (i * 37 % 7) * .22, 50 + i)
    N = np.c_[r.uniform(75.0, 81, 900), np.zeros(900), r.uniform(27.6, 59.6, 900)]; N[:, 1] = [yuk(a, b) for a, _, b in N]; otlar(S, N, .16); betonBlok(S, 67.6, 36.4, Y, 90, 2.4, 1.2); betonBlok(S, 72.6, 31.6, Y, 0, 2.2, 1.2); sandik(S, 73.2, 53.0, 0, 1.4, don=-5); bariyer(S, 67.5, 49.0, 0, 90); bariyer(S, 67.5, 57.4, 0, 88); betonBlok(S, 71.6, 47.4, 0, 0, 2.0, 1.2); [bankK(S, x, z, y, d) for x, z, y, d in ((66.7, 31.0, Y, 90), (66.7, 53.4, 0, 90))]; [halkaLamba(S, x, z, y) for x, z, y in ((74.0, 28.4, Y), (74.0, 38.6, Y), (66.6, 46.6, 0), (74.0, 58.6, 0))]; totem(S, 73.9, 34.4, Y, -90, (12, 3))
def orta(S):
    S.bolge = 'e_orta'; import kampus; T = Sahne(1); T.bolge = 'x'; kampus.orta(T); gx, gz, gy = T.tepe; yuk = lambda x, z: float(gy[np.abs(gx - x).argmin(), np.abs(gz - z).argmin()]); r = np.random.default_rng(78)
    for i, (x, z) in enumerate([(54.0, 31.6), (62.8, 33.0), (58.6, 37.8), (54.4, 43.6), (62.4, 47.2), (56.6, 52.4), (62.8, 56.4), (53.6, 57.4)]): gencAgac(S, x, z, yuk(x, z) - .08, 4.0 + (i * 31 % 9) * .12, 90 + i) if i % 3 else servi(S, x, z, yuk(x, z) - .1, 4.2, 90 + i)
    N = np.c_[r.uniform(51.6, 65.4, 1100), np.zeros(1100), r.uniform(28.9, 59.4, 1100)]; N[:, 1] = [yuk(a, b) for a, _, b in N]; otlar(S, N, .13)
    for z, y in ((28.9, Y), (45.4, 0)): pass
def giris(S):
    S.bolge = 'e_giris'; [halkaLamba(S, x, 66.9, 0, 5.2) for x in (7, 17, 27, 57, 67, 77)]
    for i, x in enumerate((15.0, 30.0, 70.0)): yesilKutu(S, x - 1.7, x + 1.7, 64.6, 66.0, 0, .55, 9); gencAgac(S, x, 65.3, .4, 5.0, 61 + i, False)
    nesne(S, 'covered_car', 22.0, 0, 72.4, 0); [bariyer(S, x, 63.2, 0, d) for x, d in ((9.4, 85), (52.8, 92))]; sandik(S, 31.0, 62.6, 0, 1.4, don=6); sandik(S, 72.4, 64.6, 0, 1.2, don=-8, mal='ahsap2'); cop(S, 55.0, 71.0, .0); totem(S, 51.8, 66.6, 0, 180, (11, 10)); totem(S, 13.0, 61.2, 0, 180, (1, 2))
    [torna(S, 'antrasit', [(.09, 0), (.09, .85), (.06, .92), (0, .92)], [x, 0, 67.1], 14) or S.donel([x, 0, 67.1], [(.09, 0), (.09, .9)], 'metal', 8) for x in (31, 32.6, 34.2, 49.6, 53.5, 55)]
def duvarUstu(S):
    S.bolge = 'e_genel'; [nesne(S, 'exterior_aircon_unit', x, h, z, d) for x, z, h, d in ((12.25, 47.2, 3.6, 90), (65.8, 50.4, 3.6, 90), (27.0, 60.25, 3.7, 0), (29.25, 3.6, Y + 2.9, 90))]
HEPSI = [savunma, meydan, teras, hangar, muhendislik, laboratuvar, amfi, toren, orta, bati, camlik, giris]
