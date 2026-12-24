# Silah boyama: kenar aşınması ışınla bulunur (köşe sayısından bağımsız), yazılar kazınır, 3 doku yazılır
from silahalet import *
from malzeme import yaziResmi, ornekle, Nokta, toz
import malzeme as mz
def _icIs(a):
    """yüzeyin içinden dışa bakan kısa ışınlar: keskin kenarda çoğu boşluğa çıkar"""
    P, N, V, F, isin, R0, tohum = a; m = trimesh.Trimesh(V, F, process=False); R = RayMeshIntersector(m); rs = np.random.default_rng(tohum); n = len(P); s = np.zeros(n, np.float32); t = np.where(np.abs(N[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]]); x = birim(np.cross(N, t)); y = np.cross(N, x)
    for i in range(isin):
        u1, u2 = (i + rs.random(n)) / isin, rs.random(n); r = np.sqrt(np.clip(u1, .15, .97)); f = u2 * 6.2832; d = x * (r * np.cos(f))[:, None] + y * (r * np.sin(f))[:, None] - N * np.sqrt(1 - r * r)[:, None]; o = P - N * 6e-5; tr, ry, pt = R.intersects_id(o, d, multiple_hits=False, return_locations=True); q = np.linalg.norm(pt - o[ry], axis=1); s[ry] += np.clip(1 - q / R0, 0, 1)
    return s / isin
def _kisaAo(a):
    P, N, V, F, isin, R0, tohum = a; m = trimesh.Trimesh(V, F, process=False); R = RayMeshIntersector(m); rs = np.random.default_rng(tohum); n = len(P); s = np.zeros((n, 2), np.float32); t = np.where(np.abs(N[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]]); x = birim(np.cross(N, t)); y = np.cross(N, x)
    for i in range(isin):
        u1, u2 = (i + rs.random(n)) / isin, rs.random(n); r = np.sqrt(u1); f = u2 * 6.2832; d = x * (r * np.cos(f))[:, None] + y * (r * np.sin(f))[:, None] + N * np.sqrt(1 - u1)[:, None]; o = P + N * 1e-4; tr, ry, pt = R.intersects_id(o, d, multiple_hits=False, return_locations=True); q = np.linalg.norm(pt - o[ry], axis=1); s[ry, 0] += np.clip(1 - q / R0[0], 0, 1) ** .5; s[ry, 1] += np.clip(1 - q / R0[1], 0, 1) ** .5
    return s / isin
def isinla(fn, P, N, V, F, isin, R0):
    from multiprocessing import get_context
    k = np.array_split(np.arange(len(P)), 4)
    with get_context('fork').Pool(4) as h: return np.concatenate(h.map(fn, [(P[i], N[i], V, F, isin, R0, j) for j, i in enumerate(k)]))
G = gurultu
def asinma(c, esik, siddet=1.):
    """kenar aşınması her yerde aynı değil: elin ve kılıfın sürttüğü bölgelerde toplanır"""
    yer = yum(-.30, .60, G(c.p, .055, 3, 203)); return yum(esik, esik + .24, c.disb * 1.25 * siddet * (.66 + .34 * yer) + .22 * G(c.p, .012, 4, 201) + .14 * G(c.p, .0016, 2, 202)) * (.30 + .70 * yer)
def cizik(c, tohum, yon=(1, .045, 1), esik=.70): q = G(c.p * np.array(yon), .0011, 2, tohum); m = yum(.05, .55, G(c.p, .030, 3, tohum + 1)); return yum(esik, esik + .18, q) * m
def bitir(c, a, r, m, h, kir=.35, tozc='5b4d3a', tozm=.05):
    k = c.cuk; g = G(c.p, .02, 4, 211); a = a * (1 - .55 * kir * 1.6 * k.clip(0, 1))[:, None]; t = np.clip(tozm * (.4 + 1.8 * k + .6 * np.clip(g, 0, 1)), 0, .5); a = a * (1 - t)[:, None] + srgb(tozc) * t[:, None]; r = r + .20 * k * kir * 2 + .3 * t; m = m * (1 - np.clip(t * 1.6 + .35 * k * kir, 0, .8)); return a * (.72 + .28 * c.ao)[:, None], r, m, h
def celik(c, b=(.058, .060, .066), pur=.40, esik=.66):
    g1, g2, g3 = G(c.p, .06, 4, 221), G(c.p, .006, 3, 222), G(c.p, .0009, 2, 223); el = yum(.1, .9, G(c.p, .035, 3, 224)); a = np.float32(b) * (1 + .12 * g1 + .07 * g2)[:, None]; w = asinma(c, esik); cz = cizik(c, 225); w2 = np.clip(.85 * w + .26 * cz * (c.cuk < .2), 0, 1); a = a * (1 - w2)[:, None] + np.float32([.30, .295, .285]) * (w2 * (.85 + .15 * g3))[:, None]; r = pur + .07 * g1 + .05 * g2 + .05 * el - .12 * w2; return bitir(c, a, r, .96 + 0 * r, .000010 * g3 + .000012 * g2 - .000018 * cz)
def parlak(c):
    g1, g2 = G(c.p, .03, 3, 231), G(c.p * [1, .12, 1], .0010, 2, 232); a = np.float32([.40, .395, .385]) * (1 + .06 * g1 + .10 * g2)[:, None]; return bitir(c, a, .27 + .06 * g1 + .07 * g2, 1 + 0 * g1, .000008 * g2, .5, '3a3026', .03)
def aluminyum(c, b=(.040, .041, .044), esik=.70, cz=.45):
    g1, g2, g3 = G(c.p, .05, 4, 241), G(c.p, .004, 3, 242), G(c.p, .0006, 2, 243); a = np.float32(b) * (1 + .08 * g1 + .06 * g2 + .05 * g3)[:, None]; w = np.clip(asinma(c, esik) + cz * cizik(c, 245), 0, 1); a = a * (1 - w)[:, None] + np.float32([.46, .46, .465]) * w[:, None]; return bitir(c, a, .50 + .05 * g1 + .04 * g2 - .12 * w, .88 + .1 * w, .000012 * g3)
def polimer(c, b=(.017, .0172, .018), pur=.56, desen=0):
    g1, g2, g3 = G(c.p, .05, 4, 251), G(c.p, .005, 3, 252), G(c.p, .00075, 2, 253); a = np.float32(b) * (1 + .10 * g1 + .08 * g2 + .06 * g3)[:, None]; w = asinma(c, .62) * .6; cz = cizik(c, 255) * .5; a = a * (1 + 1.0 * w + .7 * cz)[:, None] + .008 * (w + .6 * cz)[:, None]; h = .000026 * g3; r = pur + .05 * g1 + .04 * g2 - .10 * w + .06 * cz
    if desen: # baklava kesme: el tutan yüzeyler
        u, v = (c.p[:, 1] + c.p[:, 2]) / .0021, (c.p[:, 1] - c.p[:, 2]) / .0021; q = np.minimum(np.abs((u % 1) - .5), np.abs((v % 1) - .5)) * 2; h = h + .00030 * yum(.05, .75, q); a = a * (.72 + .38 * yum(.1, .8, q))[:, None]; r = r + .08
    return bitir(c, a, r, 0 * r, h, .3, '6a5a45', .05)
def ahsap(c, b1='6b3f24', b2='3a2013', cila=.42):
    """cilalı lamine ağaç: damar f boyunca, katman çizgileri, kenarda cila atmış"""
    p = c.p; eg = .0035 * G(p * [1, .25, 1], .035, 2, 261); d = np.stack([p[:, 0] + eg, p[:, 1] * .055, p[:, 2] + eg], 1); g1, g2, g3 = G(d, .0060, 4, 262), G(d, .0016, 3, 263), G(d * [1, .5, 1], .0006, 2, 264); kat = yum(.86, 1., np.abs((((p[:, 0] + eg * .3) / .0036) % 1) - .5) * 2); t = np.clip(.5 + .55 * g1 + .25 * g2, 0, 1); a = srgb(b1) * t[:, None] + srgb(b2) * (1 - t)[:, None]; a = a * (1 - .30 * kat)[:, None]; por = yum(.45, .9, g3); a = a * (1 - .35 * por)[:, None]; w = asinma(c, .60, 1.1); vur = yum(.55, .70, G(p, .008, 3, 266)) * yum(.0, .6, G(p, .05, 3, 267)); a = a * (1 - w)[:, None] + srgb('a87a4c') * (w * (.75 + .35 * t))[:, None]; a = a * (1 - .45 * vur)[:, None]; r = cila + .05 * g2 + .28 * w + .22 * vur + .10 * por; h = -.000030 * por - .00005 * vur - .000016 * kat; return bitir(c, a, r, 0 * r, h, .35, '3a2a1a', .03)
def lastik(c): g1, g2 = G(c.p, .02, 3, 271), G(c.p, .0009, 2, 272); return bitir(c, np.float32([.012, .012, .0125]) * (1 + .12 * g1 + .1 * g2)[:, None], .82 + .05 * g1, 0 * g1, .00003 * g2, .3, '6a5a45', .06)
def metalik(c, renk, pur): g1, g2 = G(c.p, .006, 3, 281), G(c.p, .0009, 2, 282); a = np.float32(renk) * (1 + .10 * g1 + .05 * g2)[:, None]; return bitir(c, a, pur + .06 * g1, 1 + 0 * g1, .000006 * g2, .6, '2a1c0c', .02)
def boyali(c, renk, pur=.45, met=0.):
    g1, g2 = G(c.p, .03, 4, 291), G(c.p, .0010, 2, 292); w = asinma(c, .70); a = srgb(renk) * (1 + .07 * g1 + .04 * g2)[:, None]; a = a * (1 - w)[:, None] + np.float32([.30, .30, .30]) * w[:, None]; return bitir(c, a, pur + .05 * g1 - .05 * w, met + .9 * w, .000012 * g2)
def mercek(c, renk=(.012, .010, .030)): r = np.hypot(*(c.p[:, [0, 2]] - np.median(c.p[:, [0, 2]], 0)).T); return np.tile(np.float32(renk), (len(r), 1)), .045 + 0 * r, .55 + 0 * r, 0 * r
def gozcami(c):
    """dürbünün göze bakan camı: ortası kara, kenarı mor kaplamalı, sol üstte ince bir yansıma"""
    q = c.p[:, [0, 2]]; x, z = ((q - (q.min(0) + q.max(0)) / 2) / .0189).T; r = np.hypot(x, z); f = np.arctan2(z, x)
    a = np.float32([.0045, .0055, .0075]) + np.float32([.018, .010, .040]) * yum(.45, .95, r)[:, None]; hilal = yum(.90, .82, r) * yum(.80, 1.04, np.hypot(x + .20, z + .26)) * yum(1.45, .55, np.abs(f - .85)); a = a + np.float32([.085, .115, .165]) * hilal[:, None] + np.float32([.030, .050, .060]) * (yum(.62, .56, np.hypot(x + .30, z + .42)) * yum(.40, .60, np.hypot(x + .22, z + .34)) * .8)[:, None]
    c.ao = c.ao * .30; return a * (1 - .75 * yum(.90, 1.0, r))[:, None], .07 + 0 * r, 0 * r, 0 * r
SM = dict(celik=celik, celikk=lambda c: celik(c, (.040, .042, .047), .46), parlak=parlak, aluminyum=aluminyum, polimer=polimer, polimerd=lambda c: polimer(c, desen=1), kumbej=lambda c: polimer(c, (.165, .118, .070), .58), yesil=lambda c: polimer(c, (.048, .054, .032), .58), gri=lambda c: polimer(c, (.070, .072, .076), .56), lacip=lambda c: polimer(c, (.036, .046, .062), .57), lacipd=lambda c: polimer(c, (.036, .046, .062), .57, desen=1), lacia=lambda c: aluminyum(c, (.040, .050, .066), .74, .20), aluminyumt=lambda c: aluminyum(c, esik=1.06, cz=.24), ahsap=ahsap, koyuahsap=lambda c: ahsap(c, '5a331c', '2c160b', .30), lastik=lastik, pirinc=lambda c: metalik(c, (.66, .44, .15), .26), bakir=lambda c: metalik(c, (.58, .27, .13), .30), krom=lambda c: metalik(c, (.52, .52, .53), .14), cam=mercek, camk=gozcami, boyak=lambda c: boyali(c, 'a01812'), boyab=lambda c: boyali(c, 'd8d6cf'), boyay=lambda c: boyali(c, '1f6b2a'), boyas=lambda c: boyali(c, 'c79a1c'), kovank=lambda c: boyali(c, '8e1b17', .40))
_yz = {}
def yaziAlfa(metin, kalin=600):
    if (metin, kalin) not in _yz:
        from PIL import Image, ImageDraw, ImageFont
        yaziResmi('A', .01, .01); f = ImageFont.truetype('/tmp/saira.ttf', 160)
        try: f.set_variation_by_axes([kalin] if len(f.get_variation_axes()) == 1 else [100, kalin])
        except Exception: pass
        b = f.getbbox(metin); im = Image.new('L', (b[2] - b[0] + 20, b[3] - b[1] + 20)); ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), metin, 255, f); _yz[(metin, kalin)] = np.asarray(im, np.float32) / 255
    return _yz[(metin, kalin)]
def yaziBas(S, c, a, r, m, h):
    for metin, yan, f, z, gen, yuk, tip in S.yazi:
        al = yaziAlfa(metin); H, W = al.shape; yy = yuk * .001 * H / (H - 20); xx = yy * W / H; fx = -c.p[:, 1] - f * .001
        if yan == 2: u = .5 - (c.p[:, 0] - z * .001) / xx; v = .5 - fx / yy; k = (u > 0) & (u < 1) & (v > 0) & (v < 1) & (c.n[:, 2] > .80) # üst yüz, arkadan okunur; z alanı x yeridir
        elif yan == 3: # dikey silindire sarılı yazı: f alanı açıdır (0 ön, 90 sol)
            rr = np.hypot(c.p[:, 0], c.p[:, 1]); th = np.degrees(np.arctan2(c.p[:, 0], -c.p[:, 1])) - f; th = (th + 180) % 360 - 180; u = th * np.pi / 180 * rr / xx + .5; v = .5 - (c.p[:, 2] - z * .001) / yy; k = (u > 0) & (u < 1) & (v > 0) & (v < 1) & ((c.n[:, 0] * c.p[:, 0] + c.n[:, 1] * c.p[:, 1]) / np.maximum(rr, 1e-6) > .85)
        else: u = (-fx if yan > 0 else fx) / xx + .5; v = .5 - (c.p[:, 2] - z * .001) / yy; k = (u > 0) & (u < 1) & (v > 0) & (v < 1) & (c.n[:, 0] * yan > .80)
        if not k.any(): continue
        q = np.zeros(len(u), np.float32); q[k] = cv2.remap(al, (u[k] * W - .5).astype(np.float32)[None], (v[k] * H - .5).astype(np.float32)[None], cv2.INTER_LINEAR)[0] if k.sum() < 32000 else ornekle(al[..., None].repeat(3, 2), (u[k] * W).astype(np.float32), (v[k] * H).astype(np.float32))[:, 0]
        if tip == 'kazi': a = a * (1 - .55 * q)[:, None]; h = h - .00010 * q; r = r + .15 * q
        else: b = srgb({'boyab': 'd9d7d0', 'boyak': 'b3201a', 'boyas': 'd0a020', 'siyah': '17181a'}[tip]); a = a * (1 - q)[:, None] + b * q[:, None]; m = m * (1 - q); r = r * (1 - q) + .5 * q
    return a, r, m, h
def boyaSilah(S, W=2048, cik=None, agirlik=None, isin=28):
    t0 = time.time(); cik = cik or CIK; l = S.l; adlar = sorted({o['mal'] for o in l}); ag = dict(fisek=.7); ag.update(agirlik or {})
    for o in l:
        t_ = degis(o, 'TRIANGULATE', ad='u', quad_method='BEAUTY', ngon_method='BEAUTY', keep_custom_normals=True); uygula(o, 'u'); uvAc(o, 50); s = ag.get(o['mal'], 1.) * o.get('olc', 1.)
        if s != 1: m = o.data; a = np.empty(len(m.loops) * 2, np.float32); m.uv_layers['metre'].uv.foreach_get('vector', a); m.uv_layers['metre'].uv.foreach_set('vector', a * s)
    os.environ['PAKET'] = 'AABB'; ol = paketle(l, .0016); mpp = 1 / (ol * W); U, Q = [], []
    for i, o in enumerate(l): d = veri(o); f = np.empty((len(d['uv']), 3, 11), np.float32); f[..., :3] = d['p']; f[..., 3:6] = d['n']; f[..., 6:8] = d['mt']; f[..., 8] = i; f[..., 9] = adlar.index(o['mal']); f[..., 10] = 0; U.append(d['uv']); Q.append(f)
    D, M = raster(np.concatenate(U), np.concatenate(Q), W); V, F, k = [], [], 0
    for o in l: a = noktalar(o, True); q = ucgenler(o); V.append(a); F.append(q + k); k += len(a)
    V, F = np.concatenate(V).astype(np.float64), np.concatenate(F); m2 = M[::2, ::2]; P = D[::2, ::2, :3][m2].astype(np.float64); N = birim(D[::2, ::2, 3:6][m2].astype(np.float64)); K = isinla(_kisaAo, P, N, V, F, isin, (.10, .009)); C = isinla(_icIs, P, N, V, F, 16, .0032)
    def geri(x, y=.7): A = np.zeros(m2.shape, np.float32); A[m2] = x; A = dolgu(A, m2); return cv2.resize(cv2.GaussianBlur(A, (0, 0), y), (W, W), interpolation=cv2.INTER_LINEAR)
    ao, cuk, dis = 1 - geri(K[:, 0]), geri(K[:, 1]), geri(C); t1 = time.time(); R = np.zeros((W, W, 3), np.float32); X = np.zeros((W, W, 3), np.float32); H = np.zeros((W, W), np.float32)
    # düz yüzeyde iç ışınların payı sıfıra yakındır; kenarda yükselir
    for j, mk in enumerate(adlar):
        q = M & (np.round(D[..., 9]) == j)
        if not q.any(): continue
        E = D[q]; c = Nokta(); c.p = E[:, :3].astype(np.float64); c.n = birim(E[:, 3:6]); c.mt = E[:, 6:8]; c.id = np.round(E[:, 8]); c.ao = ao[q].clip(0, 1); c.cuk = np.clip(cuk[q] * 1.6 - .12, 0, 1); c.disb = np.clip(dis[q] * 3.2, 0, 1); a, r, m_, h = SM[mk](c); a, r, m_, h = yaziBas(S, c, a, r, m_, h); R[q] = np.clip(a, .002, 1); X[q] = np.stack([c.ao, np.clip(r, .05, 1), np.clip(m_, 0, 1)], 1); H[q] = h
    gx, gy = yuksekNormal(H, M, ol * W); gx, gy = np.clip(gx, -1, 1), np.clip(gy, -1, 1); NT = birim(np.stack([-gx, -gy, np.ones_like(gx)], -1)); NT = dolgu(NT, M); R = dolgu(R, M); X = dolgu(X, M); to8 = lambda a: np.clip(a * 255 + .5, 0, 255).astype(np.uint8); ad = 'w_' + S.ad
    cv2.imwrite(cik + ad + '_renk.png', to8(srgbYaz(R))[::-1, :, ::-1]); cv2.imwrite(cik + ad + '_orm.png', to8(X)[::-1, :, ::-1]); cv2.imwrite(cik + ad + '_nor.png', to8(NT * .5 + .5)[::-1, :, ::-1]); print(S.ad, 'doluluk', round(float(M.mean()), 2), 'piksel', round(mpp * 1000, 2), 'mm', round(time.time() - t0, 1), 'sn', flush=True)
def yazSilah(S, cik=None):
    """oyun için: grup başına köşe dizileri + işaret noktaları"""
    cik = cik or CIK; D = {}
    for g in dict.fromkeys(o['grup'] for o in S.l):
        P, N, T, U, F, k = [], [], [], [], [], 0
        for o in S.l:
            if o['grup'] != g: continue
            m = o.data; m.calc_loop_triangles(); m.calc_tangents(uvmap='UVMap'); nl = len(m.loops); lv = np.empty(nl, np.int32); m.loops.foreach_get('vertex_index', lv); g3 = lambda s, a, n: (lambda q: (s.foreach_get(a, q), q)[1])(np.empty(nl * n, np.float32)).reshape(-1, n); co = noktalar(o)[lv]; nr = g3(m.corner_normals, 'vector', 3); tg = g3(m.loops, 'tangent', 3); bs = g3(m.loops, 'bitangent_sign', 1); uv = g3(m.uv_layers['UVMap'].uv, 'vector', 2); lt = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('loops', lt); A = np.concatenate([lv[:, None], np.round(uv * 16384), np.round(nr * 200), np.round(tg * 40), bs], 1); _, ilk, ters = np.unique(A, axis=0, return_index=True, return_inverse=True); P.append(co[ilk]); N.append(nr[ilk]); T.append(np.c_[tg[ilk], bs[ilk]]); U.append(uv[ilk]); F.append(ters.ravel()[lt].reshape(-1, 3) + k); k += len(ilk)
        for a, b in zip('pntuf', (P, N, T, U, F)): D[f'{g}_{a}'] = np.concatenate(b)
    for a, b in S.nokta.items(): D['nokta_' + a] = np.asarray(b, float)
    np.savez(cik + f'silah_{S.ad}.npz', **D); print(S.ad, {a[:-2]: (len(D[a[:-2] + '_p']), len(D[a])) for a in D if a.endswith('_f')}, flush=True)
def bak3(S, yol, **k):
    m = mz.dokuluMal('w_' + S.ad)
    for o in S.l:
        u = o.data.uv_layers
        if 'metre' in u: u.remove(u['metre'])
        u['UVMap'].active_render = True
    for o in S.l: o.data.materials.clear(); o.data.materials.append(m); o['mal_'] = o['mal']; o['mal'] = 'doku'
    bpy.data.materials.new('doku'); eski = globals().get('ver'); import silahalet as sa; sa.ver = lambda o, m_: None; onizle(S, yol, **k); sa.ver = eski
def hazirla(S, **k):
    """boya, oyun verisini yaz, dokulu önizleme çek"""
    t = time.time(); boyaSilah(S, int(os.environ.get('W', '2048'))); yazSilah(S); 'BAKMA' in os.environ or bak3(S, CIK + S.ad + '_d.jpg', **dict(dict(acilar_=((-90, 6), (62, 16))), **k)); print('toplam', round(time.time() - t, 1), flush=True)
if __name__ == '__main__':
    import importlib; t = time.time(); temiz(); ad = sys.argv[1]; m = importlib.import_module(sys.argv[2] if len(sys.argv) > 2 else ad); S = getattr(m, ad)(); boyaSilah(S, int(os.environ.get('W', '2048'))); yazSilah(S); bak3(S, CIK + ad + '_d.jpg', acilar_=((-90, 6), (62, 16))); print('toplam', round(time.time() - t, 1))
