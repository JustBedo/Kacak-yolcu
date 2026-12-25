# Birinci şahıs kolları: ayrı ve daha yoğun dokulu eldiven + kol kumaşı. Sol kol boyanır, sağ kol aynasıdır
from saldiran import *
import malzeme as mz
from agirliklar import agirlikVer, kemikler
CIKTI = CIK
_p = {}
def parmakYer(p, v):
    """her nokta için: (parmak 0-4, boğum, kökten uzaklık m, çevre açısı (0 = sırt, + = baş parmak tarafı), eklemlere uzaklık)"""
    J, n = elCerceve(v); w = J['hand']; S = [] # (parmak, boğum, a, b, başlangıç)
    for i in range(1, 6):
        u = 0; a = w; b = J[f'finger-{i}-1']; S.append((i - 1, 0, a, b, -np.linalg.norm(b - a)))
        for j in range(1, 4): a, b = J[f'finger-{i}-{j}'], J[f'finger-{i}-{j + 1}']; S.append((i - 1, j, a, b, u)); u += np.linalg.norm(b - a)
    D = np.full((len(p), len(S)), 9.); T = np.zeros_like(D)
    for k, (i, j, a, b, u) in enumerate(S): d = b - a; t = np.clip(((p - a) @ d) / (d @ d), 0 if j else 0, 1); D[:, k] = np.linalg.norm(p - a - t[:, None] * d, axis=1) * (1.25 if j == 0 else 1.); T[:, k] = t
    k = D.argmin(1); q = np.arange(len(p)); fi = np.array([s[0] for s in S])[k]; bo = np.array([s[1] for s in S])[k]; A = np.array([s[2] for s in S])[k]; B = np.array([s[3] for s in S])[k]; ln = np.linalg.norm(B - A, axis=1); u = np.array([s[4] for s in S])[k] + T[q, k] * ln; d = birim(B - A); ileri = birim(J['finger-3-1'] - w); yan = birim(np.cross(ileri, n)); yan = yan * np.sign((J['finger-1-1'] - J['finger-3-1']) @ yan)
    nb = np.tile(n, (len(p), 1)); nb[fi == 0] = birim(n * .55 + yan * .85); nb = birim(nb - d * (nb * d).sum(1, keepdims=True)); s = np.cross(d, nb); s = s * np.where((s * yan).sum(1) < 0, -1, 1)[:, None]; r = p - A - (T[q, k] * ln)[:, None] * d; f = np.arctan2((r * s).sum(1), (r * nb).sum(1)); L = [np.linalg.norm(J[f'finger-{i}-2'] - J[f'finger-{i}-1']) for i in range(1, 6)]; L2 = [np.linalg.norm(J[f'finger-{i}-3'] - J[f'finger-{i}-2']) for i in range(1, 6)]; L, L2 = np.array(L)[fi], np.array(L2)[fi]
    return fi, bo, u, f, np.stack([u, u - L, u - L - L2], 1), (p - w) @ ileri, (p - w) @ yan, np.where(np.einsum('ij,j->i', p - w, n) > -.004, 1, -1), D.min(1)
def yuzeydeYay(o, F, s, adim=3):
    """köşe değerlerini yüzey üstünde s metre yayar (ısı akışı)"""
    from scipy.sparse import coo_matrix, diags
    from scipy.sparse.linalg import splu
    x = noktalar(o).astype(float); t = ucgenler(o); n = len(x); I, J, W = [], [], []; A = np.zeros(n)
    for k in range(3): i, j, q = t[:, k], t[:, (k + 1) % 3], t[:, (k + 2) % 3]; a, b = x[i] - x[q], x[j] - x[q]; al = np.linalg.norm(np.cross(a, b), axis=1); I.append(i); J.append(j); W.append(np.clip((a * b).sum(1) / np.maximum(al, 1e-14), 0, 6) / 2); np.add.at(A, i, al / 6)
    I, J, W = np.concatenate(I), np.concatenate(J), np.concatenate(W); L = coo_matrix((np.r_[W, W], (np.r_[I, J], np.r_[J, I])), (n, n)).tocsr(); A = np.maximum(A, 1e-12); K = splu((diags(A) + s * s / 2 / adim * (diags(np.asarray(L.sum(1)).ravel()) - L)).tocsc()); F = np.asarray(F, float)
    for _ in range(adim): F = K.solve(A * F)
    return F
def sifirYolu(o, F, enaz=.02, yum_=.0012, ara=.00012):
    """yüzeyde F = 0 çizgisi: sık aralıklı noktalar ve her noktanın çizgi boyunca yeri (m)"""
    from scipy.ndimage import gaussian_filter1d
    x = noktalar(o).astype(float); t = ucgenler(o); s = F > 0; t = t[(s[t].sum(1) % 3) != 0]; K = {}; Y = {}
    for q in t.tolist():
        e = [tuple(sorted((q[k], q[(k + 1) % 3]))) for k in range(3)]; e = [k for k in e if s[k[0]] != s[k[1]]]; K.setdefault(e[0], []).append(e[1]); K.setdefault(e[1], []).append(e[0])
    for i, j in K: w = F[i] / (F[i] - F[j]); Y[(i, j)] = x[i] * (1 - w) + x[j] * w
    kal = set(K); P, S = [], []
    while kal:
        b = next((k for k in kal if len(K[k]) == 1), None) or next(iter(kal)); yol = [b]; kal.discard(b)
        while True:
            k = next((k for k in K[yol[-1]] if k in kal), None)
            if k is None: break
            yol.append(k); kal.discard(k)
        q = np.array([Y[k] for k in yol]); kapali = len(yol) > 3 and yol[0] in K[yol[-1]]; q = np.r_[q, q[:1]] if kapali else q; u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
        if u[-1] < enaz: continue
        y = np.arange(0, u[-1], ara); r = np.stack([np.interp(y, u, q[:, k]) for k in range(3)], 1); r = gaussian_filter1d(r, yum_ / ara, axis=0, mode='wrap' if kapali else 'nearest'); P.append(r); S.append(np.r_[0, np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))])
    return np.concatenate(P), np.concatenate(S)
def eldivenHatti(o, x, v, sd):
    """sırtla avucu ayıran tek kesintisiz dikiş: baş parmağın ucundan bileğe, parmak aralarından dolaşır. Dönen: köşelerdeki işaret alanı (+ avuç), çizgi, çizgi boyu"""
    fi, bo, u, f, _, _, _, _, _ = parmakYer(x, v); t = yum(-.014, .004, u); F = yuzeydeYay(o, np.clip((np.abs(f) - 1.62) * .0088, -.007, .007) * t - np.clip((sd + .06) * .0135, -.007, .007) * (1 - t), .0045); return (F, *sifirYolu(o, F))
def eldivenFP(c, v, stil, hat=None):
    """dikişli, panelli eldiven: savunanda örme sırt + süet avuç, saldıranda işlenmiş deri. df0.x: yumuşak sırt/avuç ölçüsü, df0.y: ana dikişin hangi yanı"""
    fi, bo, u, f, ek, il, yn, _, _ = parmakYer(c.p, v); sd = c.df[:, 0]; g1, g2, g3, g4 = G_(c.p, .03, 4, 301), G_(c.p, .0045, 3, 302), G_(c.p, .0012, 2, 303), G_(c.p, .00055, 2, 304); sav = stil == 'savunan'; parmak = (bo >= 1); av = np.where(parmak, yum(1.52, 1.72, np.abs(f)), yum(.02, -.14, sd)); uc_ = yum(-.0025, -.0005, ek[:, 2]) * parmak * (fi > 0); doy = np.clip(np.maximum(av, uc_), 0, 1)
    kum, der, ipl = (srgb('272c33'), srgb('3d4044'), srgb('686d73')) if sav else (srgb('6e4527'), srgb('56351e'), srgb('a08058')); m0, m1 = c.mt[:, 0], c.mt[:, 1]; dk, ik = yum(.10, .95, mz.disbukey(c, .0020)), yum(.10, .95, mz.ickey(c, .0020))
    if sav: # sırt: noktalı örme; avuç: süet
        q = np.sin(m0 * 6.2832 / .0021) * np.sin(m1 * 6.2832 / .0021); a0 = kum * (1 + .22 * q + .08 * g1 + .10 * g3)[:, None]; h0 = .00011 * q + .00003 * g4; r0 = .92 + 0 * u; a1 = der * (1 + .10 * g1 + .13 * g2 + .16 * g3)[:, None]; h1 = .00005 * g2 + .00007 * g3 + .00004 * g4; r1 = .90 + .03 * g2
    else: # deri: gözenek, ince çatlak, kullanılmış yerde koyu parlak
        gz = .55 * g2 + .45 * g3; a0 = kum * (1 + .17 * g1 + .10 * gz)[:, None]; h0 = .00007 * gz + .00003 * g4; r0 = .66 + .08 * g1 - .05 * g2; a1 = der * (1 + .15 * g1 + .12 * gz)[:, None]; h1 = .00008 * gz + .00003 * g4; r1 = .60 + .08 * g1
    a = a0 * (1 - doy)[:, None] + a1 * doy[:, None]; h = h0 * (1 - doy) + h1 * doy; r = r0 * (1 - doy) + r1 * doy
    def dikisli(x, maske, ara=.0025, yol=None, cift=False, derin=1.):
        """x: çizgiye işaretli uzaklık (m). kabarık kenar + oluk + iplik"""
        nonlocal a, h, r
        ol = np.exp(-(x / .00045) ** 2) * maske; a = a * (1 - .62 * ol)[:, None]; h = h - .00042 * derin * ol + .00026 * derin * np.exp(-((np.abs(x) - .0014) / .0010) ** 2) * maske
        for e in ((-.0020, .0020) if cift else (.0020,)): i = yum(.00036, .00012, np.abs(x - e)) * (((yol / ara) % 1) < .70) * maske; cu = yum(.0009, .0002, np.abs(x - e)) * maske; a = a * (1 - .22 * cu * (1 - i))[:, None]; a = a * (1 - i)[:, None] + (ipl * (1 + .12 * g3)[:, None]) * i[:, None]; h = h + .00016 * i - .00013 * cu * (1 - i); r = r + (.80 - r) * i * .6
    rad = .0088; ust_ = (bo == 0); dh, ih = cKDTree(hat[0]).query(c.p, distance_upper_bound=.008, workers=4); yk = np.isfinite(dh); dh = np.where(yk, dh, .008) * np.where(c.df[:, 1] > 0, 1, -1); dikisli(dh, yk * yum(-.040, -.030, il), yol=hat[1][np.where(yk, ih, 0)])
    dikisli(ek[:, 2] + .0015, parmak * (fi > 0) * yum(1.75, 1.55, np.abs(f)), yol=f * rad)
    if sav: # avuçta ikinci kat: baş parmak ağzı ve ayanın dış yanı
        yama_ = np.hypot((yn - .024) / .024, (il - .046) / .032) - 1; m = yum(.015, -.015, yama_) * ust_ * av; a = a * (1 - m)[:, None] + (srgb('1f2124') * (1 + .10 * g1 + .14 * g3)[:, None]) * m[:, None]; h = h + .00042 * m; dikisli(yama_ * .026, ust_ * av, yol=np.arctan2(yn - .024, il - .046) * .028); y2 = np.hypot((yn + .030) / .014, (il - .030) / .034) - 1; m = yum(.02, -.02, y2) * ust_ * av; a = a * (1 - m)[:, None] + (srgb('1f2124') * (1 + .10 * g1 + .14 * g3)[:, None]) * m[:, None]; h = h + .00042 * m; dikisli(y2 * .018, ust_ * av, yol=np.arctan2(yn + .030, il - .030) * .024)
        m = parmak * av * yum(-.004, -.002, ek[:, 2]) * (fi < 3); q = np.sin((u + f * rad * .6) * 6.2832 / .0024) * np.sin((u - f * rad * .6) * 6.2832 / .0024); h = h + .00013 * q * m; a = a * (1 - .28 * m)[:, None]
    else: # deri: sırtta üç pens, baş parmak kökünde kavisli parça
        for y0 in (-.017, .000, .016): dikisli(yn - y0 - .10 * (il - .05) * np.sign(y0 + 1e-9), ust_ * (1 - av) * yum(.020, .028, il) * yum(.074, .066, il), yol=il, derin=1.3)
        yama_ = np.hypot((yn - .026) / .026, (il - .040) / .036) - 1; m = yum(.015, -.015, yama_) * ust_ * av; a = a * (1 - .20 * m)[:, None]; h = h + .00040 * m; dikisli(yama_ * .029, ust_ * av, yol=np.arctan2(yn - .026, il - .040) * .030, cift=True)
    as_ = yum(.30, .85, dk + .30 * g2 + .10 * g1); a = a * (1 + (.38 if sav else .52) * as_)[:, None] + (.006 if sav else .016) * as_[:, None]; a = a * (1 - .34 * ik)[:, None]; r = r + (.03 if sav else -.10) * as_
    t = (.02 if sav else .03) + .05 * yum(.2, .9, g1) * (1 - ik); a = mz.toz(c, t, '7a6d5c')(a); return a * (.45 + .55 * c.ao)[:, None], np.clip(r, .3, 1), 0 * r, h
G_ = gurultu
def kolFP(c, taban, cev, mont=False):
    """kol kumaşı: çözgü-atkı dokusu, ripstop karesi (gömlek), dikişli yan birleşme, kıvrım sırtında solma"""
    b = srgb(taban); g0, g1, g2, g3 = G_(c.p, .11, 3, 311), G_(c.p, .035, 4, 312), G_(c.p, .0045, 3, 313), G_(c.p, .0011, 2, 314); m0, m1 = c.mt[:, 0], c.mt[:, 1]; dk, ik = yum(.05, .95, mz.disbukey(c, .0060)), yum(.05, .95, mz.ickey(c, .0060))
    if mont: q = np.sin((m0 + m1) * 6.2832 / .0017); a = b * (1 + .13 * q + .10 * g0 + .08 * g1 + .09 * g3)[:, None]; h = .00008 * q + .00003 * g3 # çapraz dokuma
    else: q = np.sin(m0 * 6.2832 / .0012) * np.sin(m1 * 6.2832 / .0012); rip = yum(.86, .97, np.maximum(mz.aralik(m0, .0058), mz.aralik(m1, .0058))); a = b * (1 + .10 * q + .09 * g0 + .07 * g1 + .09 * g3)[:, None]; a = a * (1 + .16 * rip)[:, None]; h = .00005 * q + .00010 * rip + .00003 * g3
    a = a * (1 + .30 * dk * (.6 + .4 * g1) - .26 * ik)[:, None] + (.0035 * dk)[:, None]; r = .93 - .03 * dk + 0 * g0; d = np.minimum(np.abs(m0), np.abs(cev - m0)); x = np.where(m0 < cev / 2, m0, m0 - cev)
    ol = np.exp(-((x - .0075) / .0005) ** 2); a = a * (1 - .5 * ol)[:, None]; h = h + .0006 * yum(.0082, .0072, x) * yum(-.0006, .0004, x) - .0002 * ol
    for e in (.0014, .0060): i = yum(.00050, .00022, np.abs(x - e)) * (((m1 / .0029) % 1) < .64); a = a * (1 - .25 * yum(.0011, .0002, np.abs(x - e)))[:, None]; a = a * (1 - i)[:, None] + (b * 2.1 + .02) * i[:, None]; h = h + .00016 * i - .00016 * yum(.0010, .0002, np.abs(x - e)) * (1 - i)
    h = h + .00022 * G_(c.p, .0085, 2, 315) * np.exp(-(d / .013) ** 2) # dikiş boyunca büzülme
    lek = yum(.25, .9, g1 + .5 * g0); a = mz.toz(c, .035 + .06 * lek, '8a7b66')(a); return a * (.50 + .50 * c.ao)[:, None], r, 0 * r, h
def mansetFP(c, taban, mont=False):
    """mt: x = kesit boyunca (el tarafından dirseğe), y = kol çevresinde"""
    b = srgb(taban); g1, g2, g3 = G_(c.p, .035, 4, 321), G_(c.p, .0045, 3, 322), G_(c.p, .0011, 2, 323); s, t = c.mt[:, 0], c.mt[:, 1]; dk = yum(.05, .9, mz.disbukey(c, .0025))
    if mont: # örme: kabarık çubuklar, aralarında oluk, küçük ilmekler
        f = (t / .0030) % 1; k = np.abs(f - .5) * 2; cub = np.sqrt(np.clip(1 - k ** 2, 0, 1)); il = np.abs((((s + np.abs(f - .5) * .0011) / .00125) % 1) - .5) * 2; a = b * (.42 + .66 * cub)[:, None] * (1 + .16 * (il - .5) * cub + .08 * g1 + .10 * g3)[:, None]; h = .00062 * cub + .00012 * il * cub; r = .96 + 0 * s; a = a * (1 + .20 * dk)[:, None]
    else:
        q = np.sin(s * 6.2832 / .0012) * np.sin(t * 6.2832 / .0012); rip = yum(.86, .97, np.maximum(mz.aralik(s, .0058), mz.aralik(t, .0058))); a = b * (1 + .10 * q + .08 * g1 + .09 * g3)[:, None] * (1 + .14 * rip)[:, None]; h = .00005 * q + .00009 * rip; r = .93 + 0 * s
        for e in (.0058, .0085, .0420): i = yum(.00050, .00022, np.abs(s - e)) * (((t / .0029) % 1) < .64); ku = yum(.0012, .0002, np.abs(s - e)); a = a * (1 - .26 * ku)[:, None]; a = a * (1 - i)[:, None] + (b * 2.1 + .02) * i[:, None]; h = h + .00017 * i - .00022 * ku * (1 - i)
        a = a * (1 + .55 * dk * yum(-.4, .6, g2))[:, None] + (.010 * dk)[:, None]
    a = mz.toz(c, .035 + .05 * yum(.2, .9, g1), '8a7b66')(a); return a * (.42 + .58 * c.ao)[:, None], r, 0 * r, h
def cirtFP(c, taban):
    """cırtlı dil: sık halka dokusu, kenarı çift dikişli"""
    b = srgb(taban); g1, g2, g3 = G_(c.p, .02, 3, 331), G_(c.p, .0014, 2, 332), G_(c.p, .0006, 2, 333); a = b * (1 + .10 * g1 + .30 * g2 + .16 * g3)[:, None]; h = .00016 * g2 + .00006 * g3; i, o = mz.dikis(c, .0024, .0027, .64, .00050); dk = yum(.05, .9, mz.disbukey(c, .0022)); a = a * (1 - .4 * o)[:, None]; a = a * (1 - i)[:, None] + (b * 2.6 + .03) * i[:, None]; h = h - .00040 * o + .00034 * i; a = a * (1 + .5 * dk)[:, None]; a = mz.toz(c, .03 + .05 * yum(.1, .9, g1), '8a7b66')(a); return a * (.45 + .55 * c.ao)[:, None], .95 + 0 * g1, 0 * g1, h
def kaucukFP(c, taban='1a1b1d'):
    """kalıp kauçuk: mat, köşesi aşınınca grileşir, oluklarda toz"""
    b = srgb(taban); g1, g2, g3 = G_(c.p, .02, 4, 341), G_(c.p, .0030, 3, 342), G_(c.p, .0007, 2, 343); dk, ik = yum(.10, .9, mz.disbukey(c, .0013) + .18 * g2), yum(.05, .8, mz.ickey(c, .0013)); a = b * (1 + .10 * g1 + .07 * g3)[:, None]; a = a * (1 + .85 * dk)[:, None] + (.012 * dk)[:, None]; a = mz.toz(c, .02 + .16 * ik * yum(-.4, .5, g1), '8a7b66')(a); return a * (.5 + .5 * c.ao)[:, None], np.clip(.66 + .06 * g1 - .10 * dk, .3, 1), 0 * g1, .00004 * g3 + .00003 * g2
def fpKur(kim):
    """yeni kol: benzetilmiş kumaş + buruşan eldiven + manşet, bant ve koruyucular (dinlenme pozunda)"""
    import fpgiysi as fg
    v = govdeKur(); J, n = elCerceve(v); sav = kim == 'savunan'; K = fg.Kol(v, n); L = []; o, b = fg.kolKumas(K, 'gomlek' if sav else 'mont', 7, cok=1.6 if sav else 1.5, egil=5e-6 if sav else 2.5e-6, dk=1.2 if sav else 1.05); x = noktalar(o).astype(float); o['mal'] = 'kumas' if sav else 'mont'; bpy.data.objects.remove(K.ten); AG = {'kol': (cKDTree(x), b['W'])}; L.append(o)
    e, _, W, _ = fg.eldivenKumas(v, 2); x = noktalar(e).astype(float); AG['eldiven'] = (cKDTree(x), W); k = kopya(e, 'duz'); yumusat(k, 70, .6); d = normaller(k) @ n; el = fg.agirlik(v, x); bpy.data.objects.remove(k); at = np.full((len(x), 3), 0., np.float32); F, hp, hs = eldivenHatti(e, x, v, d); AG['hat'] = (hp, hs); at[:, 0] = d; at[:, 1] = F * 100; kucuk = e.data.attributes.new('df0', 'FLOAT_VECTOR', 'POINT'); kucuk.data.foreach_set('vector', at.ravel()); P = fg.eldivenParcalari(v, e, K, kim); P.update({k_: P.get(k_, []) + l for k_, l in fg.manset(K, kim).items()})
    y = cKDTree(x); uvAc(e, dikis=dikisKenar(e, lambda q: (d[y.query(q, k=8)[1]].mean(1) > -.06).astype(int))); kucult(e, 1); kucult(o, 1); e['mal'] = 'eldiven'; L.append(e)
    for k_, l in P.items():
        for q in l: q['mal'] = k_; L.append(q)
    for q in L:
        q['grup'] = 'ust'
        if 'metre' not in q.data.uv_layers: uvAc(q)
    return v, L, n, AG, b['cev']
def fpAgirlik(o, v, AG):
    """köşe ağırlıkları: kumaş ve eldiven benzetmedeki ağırlıklarla, sert parçalar tek kemik takımıyla"""
    import fpgiysi as fg
    p = noktalar(o).astype(float); ad = o.name
    if o['mal'] in ('kumas', 'mont'): i = AG['kol'][0].query(p)[1]; return AG['kol'][1][i]
    if ad.startswith(('manset', 'mandil')): return fg.agKol(np.full(len(p), L_ON_ - .05))
    d, i = AG['eldiven'][0].query(p, k=1 if o['mal'] == 'eldiven' else 12); W = AG['eldiven'][1][i]; W = W if W.ndim == 2 else W.mean(1)
    if ad.startswith(('ped', 'sirtp')): W = np.repeat(W.mean(0, keepdims=True), len(p), 0); W[W < .12 * W.max()] = 0
    return fg.dort(W)
L_ON_ = float(np.linalg.norm(KOL[2] - KOL[1]))
def fpBoya(kim, W=2048):
    v, T, n, AG, cev = fpKur(kim); sav = kim == 'savunan'; M = dict(mz.MALZEME); M.update(eldiven=lambda c: eldivenFP(c, v, kim, AG['hat']), kumas=lambda c: kolFP(c, '222d3f', cev), mont=lambda c: kolFP(c, '42422a', cev, True), manset=lambda c: mansetFP(c, '202a3a' if sav else '2f301c', not sav), cirt=lambda c: cirtFP(c, '1c1e21'), kaucuk=kaucukFP, dokuma=lambda c: mz.dokuma(c, '202225' if sav else '2c241b'), deri3=lambda c: (lambda t: (t[0], t[1], t[2], t[3]))(eldivenDeri3(c)))
    ag = dict(eldiven=1.75, kaucuk=1.55, dokuma=1.5, cirt=1.5, manset=1.35, deri3=1.6, kumas=1., mont=1.); uc = dict(eldiven=17000, kumas=9500, mont=9500, kaucuk=.24, dokuma=2200, cirt=1400, manset=3600, deri3=.26); L = mz.boyaTakim('fp_' + kim, T, T, W, ek={'avuc': lambda c: 0 * c.p[:, 0]}, agirlik_=ag, uc=uc, malz=M); K = kemikler(); S = {}; X = []
    for o, q in zip(L, T): o['mal'] = q['mal']; o.name = q.name + '#'; X.append(fpAgirlik(o, v, AG))
    X = np.concatenate(X); k = birlestir(L, 'fp'); m = k.data
    for l in list(m.uv_layers):
        if l.name != 'UVMap': m.uv_layers.remove(l)
    m.calc_loop_triangles(); m.calc_tangents(uvmap='UVMap'); nl = len(m.loops); g3 = lambda s, a, n_: (lambda q: (s.foreach_get(a, q), q)[1])(np.empty(nl * n_, np.float32)).reshape(-1, n_); lv = np.empty(nl, np.int32); m.loops.foreach_get('vertex_index', lv); co = noktalar(k); nr, tg, bs, uv = g3(m.corner_normals, 'vector', 3), g3(m.loops, 'tangent', 3), g3(m.loops, 'bitangent_sign', 1), g3(m.uv_layers['UVMap'].uv, 'vector', 2); lt = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('loops', lt); assert len(X) == len(co), (len(X), len(co))
    i = np.argsort(-X, 1)[:, :4]; w = np.take_along_axis(X, i, 1); w /= np.maximum(w.sum(1, keepdims=True), 1e-9); A = np.concatenate([lv[:, None].astype(np.float32), np.round(uv * 16384), np.round(nr * 127), np.round(tg * 31), bs], 1); _, ilk, ters = np.unique(A, axis=0, return_index=True, return_inverse=True); d = lv[ilk]; f = ters.ravel()[lt].reshape(-1, 3); ay = np.array([-1, 1, 1], np.float32); cev_ = np.array([K.index(a[:-1] + 'r') if a.endswith('_l') else j for j, a in enumerate(K)]); p = co[d]; nn = nr[ilk]; tt = np.c_[tg[ilk], bs[ilk]]
    S.update(l_p=p, l_n=nn, l_t=tt, l_uv=uv[ilk], l_k=i[d].astype(np.uint8), l_w=w[d], l_f=f, r_p=p * ay, r_n=nn * ay, r_t=np.c_[tt[:, :3] * ay, -tt[:, 3]], r_uv=uv[ilk], r_k=cev_[i[d]].astype(np.uint8), r_w=w[d], r_f=f[:, ::-1]); np.savez(CIKTI + f'fp_{kim}.npz', **S); print(kim, 'köşe', len(p), 'üçgen', len(f), flush=True)
def eldivenDeri3(c):
    """saldıranın dolgulu deri parçaları: kenarı dikişli"""
    b = srgb('4c2e1a'); g1, g2, g3 = G_(c.p, .03, 4, 351), G_(c.p, .0045, 3, 352), G_(c.p, .0012, 2, 353); gz = .55 * g2 + .45 * g3; dk, ik = yum(.10, .9, mz.disbukey(c, .0022) + .2 * g2), yum(.1, .9, mz.ickey(c, .0022)); a = b * (1 + .16 * g1 + .11 * gz)[:, None]; i, o = mz.dikis(c, .0024, .0027, .64, .00048); a = a * (1 + .60 * dk - .3 * ik)[:, None] + (.014 * dk)[:, None]; a = a * (1 - .4 * o)[:, None]; a = a * (1 - i)[:, None] + srgb('a08058') * i[:, None]; h = .00008 * gz - .00036 * o + .00028 * i; a = mz.toz(c, .03 + .04 * yum(.2, .9, g1), '7a6d5c')(a); return a * (.45 + .55 * c.ao)[:, None], np.clip(.60 + .08 * g1 - .10 * dk, .3, 1), 0 * g1, h
if __name__ == '__main__': t = time.time(); temiz(); fpBoya(sys.argv[1], int(os.environ.get('W', '2048'))); print('toplam', round(time.time() - t, 1))
