# Eşyalar: sandıklar, çarşı tezgahları, çuvallar, bakırlar, küpler, kilim yığınları, el arabası, sokak lambası, kablolar
import mermikati
from sokak import *
def yer(x, y, z, don=0.): f = np.radians(don); return Cerceve([x, y, z], [np.cos(f), 0, -np.sin(f)]) # s sağa, h yukarı, d öne (don derece, yukarıdan bakınca saat yönünün tersi)
def nesne(S, ad, x, y, z, don=0., olcek=1., *_):
    """hazır model (Poly Haven, CC0). Gövdesi modelin kendi biçiminden çıkar (nesnekati.py)"""
    S.nesne.append(dict(ad=ad, yer=[round(float(q), 3) for q in (x, y, z)], don=round(float(don), 1), olcek=float(olcek), bolge=S.bolge))
    mermikati.modeller(S, S.nesne[-1], np.array([x, y, z], float))
def ton_(S, n=None, g=.1): return np.clip(.5 + S.r.normal(0, g, n), .08, .92)
def sandik(S, x, z, y, b=1.4, h=None, don=0., mal='tahta', kap=None, capraz=True, der=None, engel=True):
    """ağır tahta sandık: tahta yüzler, çerçeve, köşe demirleri, çiviler"""
    h = h or b * .92; der = der or b; o = yer(x, y, z, don); W, D = b / 2, der / 2; e = .085 if b > 1.1 else .07; kap = kap or mal; T = float(ton_(S))
    yuz = [(o.kay(0, 0, D), W), (Cerceve(o.nok([W, 0, 0]), -o.n, o.b), D), (Cerceve(o.nok([0, 0, -D]), -o.a, o.b), W), (Cerceve(o.nok([-W, 0, 0]), o.n, o.b), D)]
    for i, (c, w) in enumerate(yuz):
        tahtalar(S, mal, c, -w + .02, w - .02, .03, h - .03, -.03, .03, .16, .003, ton=.07); lo = [[-w, 0, -.03], [-w, h - e, -.03], [-w, e, -.03], [w - e, e, -.03]]; hi = [[w, e, 0], [w, h, 0], [-w + e, h - e, 0], [w, h - e, 0]]; kutular(S, 'ahsap', c, lo, hi, .006, ('arka',), don=True, ton=ton_(S, 4, .08))
        if capraz and w > .4: L = np.hypot(2 * (w - e), h - 2 * e); a = np.arctan2(h - 2 * e, 2 * (w - e)) * (1 if i % 2 else -1); k = Cerceve(c.nok([0, h / 2, 0]), c.a * np.cos(a) + c.b * np.sin(a), -c.a * np.sin(a) + c.b * np.cos(a), c.n); kutu(S, 'ahsap', k, -L / 2 + .03, L / 2 - .03, -e * .5, e * .5, -.03, -.004, .005, ('arka',), don=True, ton=float(ton_(S)))
        g = .13; kutular(S, 'demir', c, [[-w - .003, 0, -.0], [-w - .003, h - g, 0], [w - .035, 0, 0], [w - .035, h - g, 0], [-w, 0, 0], [w - g, 0, 0], [-w, h - .035, 0], [w - g, h - .035, 0]], [[-w + .035, g, .004], [-w + .035, h, .004], [w + .003, g, .004], [w + .003, h, .004], [-w + g, .035, .004], [w, .035, .004], [-w + g, h, .004], [w, h, .004]], .0015, ('arka',), yog=.3)
    c = Cerceve(o.nok([0, h, 0]), o.a, -o.n, o.b); tahtalar(S, kap, c, -W + .01, W - .01, -D + .01, D - .01, .012, .04, .17, .004, dik=False, ton=.08); kutular(S, 'ahsap', c, [[-W * .72 - .05, -D + .02, .01], [W * .72 - .05, -D + .02, .01]], [[-W * .72 + .05, D - .02, .036], [W * .72 + .05, D - .02, .036]], .005, ('arka',))
    if engel: S.engel(o, (-W, 0, -D), (W, h + .015, D), 'ahsap')
    S.kasa.append([*np.round(o.nok([0, h / 2 + .002, 0]), 3).tolist(), float(don), round(W - .034, 3), round(h / 2 - .006, 3), round(D - .034, 3)]); return o, h + .036
def cuval(S, x, z, y, r=.25, h=.52, ic='bah1', mal='cuval', engel=True):
    """ağzı kıvrık baharat çuvalı"""
    f = S.r.uniform(.94, 1.06); o = [x, y, z]; torna(S, mal, [(r * .86, 0), (r * 1.04, h * .12), (r * 1.10 * f, h * .42), (r * 1.02, h * .78), (r * .98, h * .90), (r * 1.08, h * .93), (r * 1.13, h * .97), (r * 1.08, h * 1.02), (r * .97, h * 1.0), (r * .93, h * .90)], o, 14, yog=.5); torna(S, ic, [(r * .95, h * .92), (r * .72, h * 1.02), (r * .42, h * 1.13), (r * .16, h * 1.20), (0, h * 1.215)], o, 14, yog=.5)
    if engel: S.donel([x, y, z], [(r * .9, 0), (r * 1.08, h * .4), (r * 1.08, h), (r * .4, h * 1.13)], 'kumas')
def yigin(S, c, s, h, d, r, ic, yuk=.6): torna(S, ic, [(r, 0), (r * .74, r * yuk * .42), (r * .40, r * yuk * .80), (r * .14, r * yuk * .97), (0, r * yuk)], c.nok([s, h, d]), 14, yog=.4)
KAP = {'kazan': [(.10, 0), (.20, .02), (.255, .09), (.26, .18), (.235, .25), (.245, .27), (.27, .28), (.268, .29), (.235, .275), (.22, .24), (.24, .16), (.19, .05), (0, .035)], 'sini': [(0, .012), (.20, .010), (.28, .02), (.31, .045), (.325, .05), (.322, .058), (.30, .052), (.27, .03), (0, .022)], 'ibrik': [(.075, 0), (.08, .02), (.05, .04), (.105, .10), (.125, .17), (.10, .25), (.045, .31), (.038, .38), (.055, .41), (.05, .43), (.02, .46), (.012, .49), (0, .50)], 'tas': [(.05, 0), (.10, .03), (.135, .075), (.145, .10), (.14, .102), (.125, .075), (.08, .03), (0, .02)], 'gugum': [(.11, 0), (.12, .015), (.17, .10), (.18, .20), (.15, .30), (.085, .37), (.075, .46), (.105, .50), (.10, .51), (.065, .48), (0, .47)]}
def bakir(S, c, s, h, d, tur, mal='bakir', o=1.): torna(S, mal, np.array(KAP[tur]) * o, c.nok([s, h, d]), 22, yog=.5)
def kup(S, x, z, y, h=.9, mal='comlek', kapak=False, engel=True):
    """büyük toprak küp"""
    r = h * .36; o = [x, y, z]; torna(S, mal, [(r * .45, 0), (r * .62, h * .06), (r * .95, h * .32), (r, h * .52), (r * .88, h * .72), (r * .55, h * .87), (r * .46, h * .92), (r * .60, h * .975), (r * .62, h), (r * .50, h * .99), (r * .40, h * .92)], o, 24)
    for e in (-1, 1): f = np.linspace(0, np.pi, 8); boru(S, mal, np.array(o) + np.c_[e * (r * .50 + np.sin(f) * r * .52), h * (.70 + .11 * (1 - np.cos(f))), np.zeros(8)], r * .075, 6, yog=.4)
    if kapak: torna(S, 'ahsap2', [(r * .60, h), (r * .60, h + .03), (0, h + .035)], o, 18)
    if engel: S.donel([x, y, z], [(r * .62, 0), (r, h * .35), (r, h * .6), (r * .62, h)], 'tas')
def saksi(S, x, z, y, r=.22, h=.34, bitki=None, mal='comlek'):
    o = [x, y, z]; torna(S, mal, [(r * .68, 0), (r * .94, h * .80), (r * 1.06, h * .82), (r * 1.08, h * .98), (r * 1.02, h), (r * .92, h), (r * .88, h * .86)], o, 20); torna(S, 'toprak', [(r * .92, h * .86), (0, h * .90)], o, 14, yog=.3)
def rulo(S, c, s, h, d, L=1.5, r=.13, mal='kilim1', eksen=(1, 0, 0)):
    """rulo yapılmış kilim; eksen çerçeve eksenlerinde"""
    e = c.yon(np.array(eksen, float)); o = c.nok([s, h, d]); f = np.linspace(0, 2 * np.pi, 15); y = birim(np.cross(e, YUK if abs(e[1]) < .9 else [1., 0, 0])); z = np.cross(e, y); t = np.linspace(-L / 2, L / 2, 3); rr = r * (1 + .03 * np.sin(f * 3)); P = o + t[:, None, None] * e + (np.cos(f) * rr)[None, :, None] * y + (np.sin(f) * rr)[None, :, None] * z; N = np.cross(P[0, 1] - P[0, 0], P[1, 0] - P[0, 0]); kafes(S, mal, P, U=np.stack(np.broadcast_arrays(.08 + .84 * f[None] / (2 * np.pi), .07 + .86 * (t[:, None] / L + .5)), -1), ters=bool(N @ (P[0, 0] - o) < 0), yog=.5)
    for sg in (-1, 1): torna(S, 'bez1', [(r * .97, 0), (r * .5, .004), (0, .0)], o + e * sg * L / 2, 14, eksen=e * sg, yog=.3); a = np.linspace(0, 5 * np.pi, 30); q = o + e * sg * (L / 2 + .003) + ((r * .95 * (1 - a / a[-1]))[:, None]) * (np.cos(a)[:, None] * y + np.sin(a)[:, None] * z); boru(S, 'ip', q, .005, 3, uc=False, yog=.1)
def katli(S, c, s, h, d, w=.9, der=.6, n=5):
    """üst üste katlanmış kilimler"""
    y = h
    for i in range(n):
        t = S.r.uniform(.045, .07); j = S.r.uniform(-.02, .02, 2); mal = f'kilim{S.r.integers(1, 5)}'; a, b, g = w / 2 + j[0], der / 2 + j[1], t / 2; f = np.linspace(-np.pi / 2, np.pi / 2, 6); pr = np.r_[[[-b + .04, 0]], np.c_[b - g + np.cos(f) * g, g + np.sin(f) * g], [[-b + .04, t]]]; X = np.array([-a, a]); P = c.nok(np.stack([np.broadcast_to(s + X[None], (len(pr), 2)), np.broadcast_to(y + pr[:, 1:], (len(pr), 2)), np.broadcast_to(d + pr[:, :1], (len(pr), 2))], -1).reshape(-1, 3)).reshape(len(pr), 2, 3); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]; kafes(S, mal, P, U=np.stack(np.broadcast_arrays(np.array([.1, .9])[None], .1 + (u / u[-1])[:, None] * .8), -1), cift=True, yog=.5)
        for e in (-1, 1): k = Cerceve(c.nok([s + e * a, y, d]), c.n * -e, c.b); prizma(S, 'bez1', k, [(-b, .004), (b - g, .004), (b - g, t - .004), (-b, t - .004)], 0, -.01, 0, [0] * 4, yog=.3)
        y += t
    S.engel(c, (s - w / 2, h, d - der / 2), (s + w / 2, y, d + der / 2), 'm:kumas')
    return y
def tezgah(S, x, z, y, don=0., tente_='tente1', tur='baharat', w=3.0, der=1.2):
    """çarşı tezgahı: ahşap masa, dört direk, çizgili güneşlik, mallar"""
    o = yer(x, y, z, don); W, D = w / 2, der / 2; r = S.r; H = .88; P = [(-W + .05, -D + .05, 2.55), (W - .05, -D + .05, 2.55), (-W + .05, D - .05, 2.12), (W - .05, D - .05, 2.12)]
    for a, b, h in P: kutu(S, 'ahsap', o, a - .04, a + .04, 0, h, b - .04, b + .04, .006, ('alt',))
    c = Cerceve(o.nok([0, H, 0]), o.a, -o.n, o.b); tahtalar(S, 'ahsap2', c, -W, W, -D, D, 0, .045, .20, .004, dik=False, yok=()); on = o.kay(0, 0, D - .03); tahtalar(S, 'tahta', on, -W + .06, W - .06, .10, H - .06, 0, .02, .15); ar = Cerceve(o.nok([0, 0, -D + .03]), -o.a, o.b); tahtalar(S, 'tahta', ar, -W + .06, W - .06, .10, H - .06, 0, .02, .15)
    for e in (-1, 1): k = Cerceve(o.nok([e * (W - .03), 0, 0]), -o.n * e, o.b); tahtalar(S, 'tahta', k, -D + .06, D - .06, .10, H - .06, 0, .02, .15)
    for a, b in ((0, 1), (2, 3), (0, 2), (1, 3)): p, q = P[a], P[b]; boru(S, 'ahsap', o.nok([(p[0], p[2] - .04, p[1]), (q[0], q[2] - .04, q[1])]), .025, 6, yog=.3)
    g = .28; n = 10; u, v = np.meshgrid(np.linspace(-W - g, W + g, 4 * n + 1), np.linspace(-D - .30, D + .42, 8)); hh = 2.60 - (v + D) / der * .43; hh = hh - .05 * np.sin((u / w + .5) * np.pi * 2) ** 2 + .0; Q = o.nok(np.stack([u, hh, v], -1).reshape(-1, 3)).reshape(*u.shape, 3); kafes(S, tente_, Q[::-1], U=np.stack([u + W + g, v + D], -1)[::-1], cift=True)
    for sg, vv in ((1, D + .42), (-1, -D - .30)): k = np.linspace(-W - g, W + g, 4 * n + 1); h0 = 2.60 - (vv + D) / der * .43 - .05 * np.sin((k / w + .5) * np.pi * 2) ** 2; ds = .17 * (.7 + .3 * np.abs(np.sin((k + W + g) / .38 * np.pi))); q = np.stack([np.stack([k, h0 - t * ds, np.full_like(k, vv)], -1) for t in (0, 1)]); kafes(S, tente_, o.nok(q.reshape(-1, 3)).reshape(q.shape), U=np.stack([np.tile(k + W + g, (2, 1)), np.array([0, 1])[:, None] * ds], -1), cift=True)
    S.engel(o, (-W, 0, -D), (W, H, D), 'ahsap')
    if tur == 'baharat': # eğik tahta gözler, renkli yığınlar
        B = ['bah1', 'bah2', 'bah3', 'bah4', 'bah5', 'bah6', 'bah7']; n = int(w / .46)
        for j, d in enumerate((-.30, .12)):
            for i in range(n): s = -W + .12 + (i + .5) * (w - .24) / n; k = .19; q = o.kay(s, H + .02 + (.10 if j == 0 else 0), d); kutular(S, 'ahsap2', q, [[-k, 0, -k], [-k, 0, k - .015], [-k, 0, -k], [k - .015, 0, -k]], [[k, .10, -k + .015], [k, .10, k], [-k + .015, .10, k], [k, .10, k]], .003, ('alt',), yog=.4); yigin(S, q, 0, .06, 0, k * 1.0, B[r.integers(len(B))], .85); (j == 0) and kutu(S, 'ahsap2', q, -k, k, -.10, 0, -k, k, .003, ('alt', 'arka'), yog=.3)
        for i in range(4): cuval(S, *o.nok([-W + .35 + i * .62, 0, D + .34])[[0, 2]], y, r.uniform(.20, .26), r.uniform(.42, .56), B[r.integers(len(B))])
    elif tur == 'bakir':
        for i in range(9): bakir(S, o, -W + .3 + i * (w - .6) / 8 + r.uniform(-.04, .04), H, r.uniform(-.32, .30), r.choice(['kazan', 'ibrik', 'tas', 'gugum']), o=r.uniform(.8, 1.15))
        for i in range(5): s = -W + .4 + i * (w - .8) / 4; k = Cerceve(o.nok([s, 1.95, -D + .06]), o.a, o.b); torna(S, 'bakir', np.array(KAP['sini']) * r.uniform(.7, 1.0), k.nok([0, 0, 0]), 24, eksen=o.n, yog=.4)
        [(bakir(S, o, s, 0, D + .3, 'gugum', o=1.5), S.donel(o.nok([s, 0, D + .3]), [(.24, 0), (.24, .7)], 'y:metal', 8)) for s in (-W + .4, -W + .95)]; bakir(S, o, W - .5, 0, D + .36, 'kazan', o=1.5); S.donel(o.nok([W - .5, 0, D + .36]), [(.36, 0), (.36, .42)], 'y:metal', 8)
    elif tur == 'kilim':
        for i in range(3): katli(S, o, -W + .55 + i * .95, H, -.02, .82, .62, r.integers(3, 8))
        for i in range(3): kilim(S, o.kay(0, 0, D + .035), -W + .5 + i * .98, H + .02, .82, .80, .01, f'kilim{(i + int(x)) % 4 + 1}')
        for i in range(4): rulo(S, o, W + .25 + (i % 2) * .27, .75, -.3 + i * .16, 1.5, .12, f'kilim{i % 4 + 1}', (.05 * (i - 1), 1, -.06))
        S.engel(o, (W, 0, -.5), (W + .62, 1.5, .4), 'y:kumas')
    elif tur == 'comlek':
        for i in range(8): kup(S, *o.nok([-W + .28 + i * (w - .55) / 7, 0, r.uniform(-.28, .28)])[[0, 2]], y + H, r.uniform(.26, .46), engel=False)
        for i in range(3): kup(S, *o.nok([-W + .4 + i * .62, 0, D + .42])[[0, 2]], y, r.uniform(.6, .85))
    return o
def bank(S, x, z, y, don=0., w=1.7): o = yer(x, y, z, don); [kutu(S, 'tas', o, e * w * .36 - .09, e * w * .36 + .09, 0, .40, -.18, .18, .012, ('alt',)) for e in (-1, 1)]; kutu(S, 'tas', o, -w / 2, w / 2, .40, .49, -.22, .22, .014, ()); S.engel(o, (-w / 2, 0, -.22), (w / 2, .49, .22), 'y:tas'); S.engel(o, (-w / 2, .40, -.22), (w / 2, .49, .22), 'm:tas'); [S.engel(o, (e * w * .36 - .09, 0, -.18), (e * w * .36 + .09, .42, .18), 'm:tas') for e in (-1, 1)]
def tabure(S, x, z, y, don=0., mal='kilim1'):
    o = yer(x, y, z, don); k = .17; h = .33
    for a in (-1, 1):
        for b in (-1, 1): kutu(S, 'ahsap2', o, a * k - .02, a * k + .02, 0, h, b * k - .02, b * k + .02, .004, ('alt',), yog=.3)
    for e in (.10, h - .05): [kutu(S, 'ahsap2', o, -k, k, e, e + .03, b * k - .01, b * k + .01, .003, (), don=True, yog=.3) for b in (-1, 1)]; [kutu(S, 'ahsap2', o, a * k - .01, a * k + .01, e, e + .03, -k, k, .003, (), don=True, yog=.3) for a in (-1, 1)]
    g = np.linspace(-1, 1, 5); u, v = np.meshgrid(g, g); P = o.nok(np.stack([u * (k + .02), h + .035 * (1 - u ** 4) * (1 - v ** 4) + .005, v * (k + .02)], -1).reshape(-1, 3)).reshape(5, 5, 3); N = np.cross(P[0, 1] - P[0, 0], P[1, 0] - P[0, 0]); kafes(S, mal, P, U=np.stack([.3 + .2 * u, .5 + .12 * v], -1), ters=bool(N[1] < 0), yog=.4); S.engel(o, (-k - .02, 0, -k - .02), (k + .02, h + .03, k + .02), 'ahsap')
def masa(S, x, z, y, r=.33, h=.52, cay=True):
    """alçak çay masası, üstünde bakır sini ve bardaklar"""
    o = [x, y, z]; c = yer(x, y, z, S.r.uniform(0, 90)); [boru(S, 'ahsap2', c.nok([(a * r * .75, 0, b * r * .75), (-a * r * .45, h - .02, -b * r * .45)]), .017, 6, yog=.3) for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1))]; torna(S, 'bakir', np.array([(0, .0), (.30, 0), (.34, .012), (.36, .03), (.365, .032), (.355, .022), (.33, .010), (0, .008)]) * [r / .33, 1], np.array(o) + [0, h, 0], 26)
    if cay:
        for i in range(3): f = i * 2.1 + S.r.random(); p = np.array(o) + [np.cos(f) * r * .55, h + .01, np.sin(f) * r * .55]; torna(S, 'porselen', [(0, 0), (.045, .002), (.055, .010), (.052, .010), (0, .005)], p, 14, yog=.3); torna(S, 'cay', [(.017, .008), (.021, .02), (.016, .045), (.022, .075), (0, .075)], p, 10, yog=.3)
    S.engel(c, (-r, 0, -r), (r, h + .03, r), 'y:metal'); S.donel(o, [(r, h - .01), (r, h + .03)], 'm:metal'); S.donel(o, [(.16, 0), (.05, h * .5), (.16, h - .02)], 'm:ahsap', 6)
def araba(S, x, z, y, don=0.):
    """iki tekerlekli yük arabası (at arabası), içinde rulo kilimler ve çuvallar"""
    o = yer(x, y, z, don); L, W, h = 1.5, .75, .72; c = Cerceve(o.nok([0, h, 0]), o.a, -o.n, o.b); tahtalar(S, 'ahsap2', c, -L, L, -W, W, 0, .05, .2, .004, dik=False, yok=())
    for e in (-1, 1): k = Cerceve(o.nok([0, h, e * W]), o.a * e, o.b); tahtalar(S, 'tahta', k, -L, L, .02, .50, 0, .03, .16, dik=False, yok=()); kutular(S, 'ahsap', k, [[s - .035, -.08, 0] for s in (-L + .1, -.5, .5, L - .1)], [[s + .035, .54, .035] for s in (-L + .1, -.5, .5, L - .1)], .005, ('arka',))
    for e in (-1, 1): k = Cerceve(o.nok([e * L, h, 0]), -o.n * e, o.b); tahtalar(S, 'tahta', k, -W, W, .02, .46, 0, .03, .16, dik=False, yok=())
    for e in (-1, 1):
        q = o.nok([0, .62, e * (W + .13)]); n = 40; torna(S, 'ahsap', [(.52, -.03), (.62, -.035), (.62, .035), (.52, .03), (.52, -.03)], q, n, eksen=o.n, sert=20); torna(S, 'demir', [(.62, -.037), (.632, -.037), (.632, .037), (.62, .037)], q, n, eksen=o.n, sert=20, yog=.4); torna(S, 'ahsap', [(0, -.10), (.09, -.10), (.11, 0), (.09, .10), (0, .10)], q, 14, eksen=o.n); torna(S, 'demir', [(.05, .10), (.05, .14), (0, .145)], q, 10, eksen=o.n * e, yog=.3)
        for i in range(12): f = i * np.pi / 6; d = o.a * np.cos(f) + o.b * np.sin(f); boru(S, 'ahsap', [q + d * .08, q + d * .54], .020, 6, uc=False, yog=.3)
    boru(S, 'demir', o.nok([(0, .62, -W - .2), (0, .62, W + .2)]), .03, 8, yog=.3)
    for e in (-1, 1): boru(S, 'ahsap', o.nok([(L - .4, h - .05, e * W * .62), (L + .9, h - .12, e * W * .62), (L + 2.0, .30, e * W * .55)]), .038, 8, yog=.5)
    kutu(S, 'ahsap', o, L + 1.55, L + 1.62, 0, .52, -.05, .05, .006, ('alt',), yog=.4)
    for i in range(6): rulo(S, o, -.75 + (i % 3) * .55, h + .16 + (i // 3) * .25, S.r.uniform(-.1, .1), 1.32, S.r.uniform(.11, .15), f'kilim{i % 4 + 1}', (.05, 0, 1))
    S.engel(o, (-L, h - .1, -W), (L, h + .52, W), 'ahsap'); S.engel(o, (-.62, 0, -W - .2), (.62, 1.24, W + .2), 'y:ahsap'); S.engel(o, (L, .3, -W * .7), (L + 1.6, h + .02, W * .7), 'y:ahsap'); [S.engel(o, (a, b, e * (W + .13) - .045), (c_, d, e * (W + .13) + .045), 'm:ahsap') for e in (-1, 1) for a, b, c_, d in ((-.44, .18, .44, 1.06), (-.60, .42, .60, .82), (-.22, .02, .22, 1.22))]
def lambaDirek(S, x, z, y, h=3.5, kol=2, don=0.):
    """dökme demir sokak lambası"""
    o = [x, y, z]; torna(S, 'demir', [(.17, 0), (.17, .10), (.13, .16), (.11, .42), (.13, .46), (.085, .54), (.06, .62), (.05, 1.2), (.065, 1.24), (.045, 1.30), (.040, h - .2), (.06, h - .15), (.035, h - .05), (.02, h + .25), (.035, h + .30), (0, h + .36)], o, 14); c = yer(x, y, z, don)
    for i in range(kol): e = 1 if i == 0 else -1; f = np.linspace(0, np.pi, 10); q = np.c_[e * (.03 + (1 - np.cos(f)) * .22), h - .18 + np.sin(f) * .20 + f / np.pi * .06, np.zeros(10)]; boru(S, 'demir', c.nok(q), .014, 6, yog=.4); p = c.nok(q[-1]); fener(S, p[0], p[1] - .50, p[2], ask=.07)
    S.engel(c, (-.11, 0, -.11), (.11, h, .11), 'y:metal'); S.donel(o, [(.17, 0), (.13, .46)], 'm:metal', 8); S.donel(o, [(.085, .46), (.05, 1.), (.045, h)], 'm:metal', 8)
def kabloHat(S, c, noktalar, h, d=.035, sark=.06, n=5):
    """duvar boyunca kroşelerle giden kablo demeti"""
    for a, b in zip(noktalar[:-1], noktalar[1:]):
        for i in range(S.r.integers(1, 4)): kablo(S, c.nok([a, h + i * .025, d + i * .008]), c.nok([b, h + i * .025, d + i * .008]), sark * S.r.uniform(.6, 1.5), .006, n)
    for s in noktalar: kutu(S, 'demir', c, s - .012, s + .012, h - .02, h + .08, 0, d + .03, .003, ('arka',), yog=.2)
