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
def eldivenFP(c, v, stil):
    """dikişli, panelli taktik eldiven: parmak yan dikişleri, uç derisi, boğum kırışıkları, avuç takviyesi"""
    fi, bo, u, f, ek, il, yn, _, _ = parmakYer(c.p, v); av = c.avuc; g1, g2, g3, g4 = G_(c.p, .03, 4, 301), G_(c.p, .0045, 3, 302), G_(c.p, .0012, 2, 303), G_(c.p, .00055, 2, 304); sav = stil == 'savunan'
    kum, der, tak = (srgb('26292e'), srgb('1b1a19'), srgb('33363a')) if sav else (srgb('4a3322'), srgb('38261a'), srgb('5a4029')); w = np.sin(c.mt[:, 0] * 6.2832 / .00125) * np.sin(c.mt[:, 1] * 6.2832 / .00125); parmak = (bo >= 1); sirt = 1 - av; uc_ = yum(-.002, .001, ek[:, 2]) * parmak; doy = np.clip(av + uc_, 0, 1) if sav else np.ones(len(u)); goz = .55 * g2 + .30 * g3 # deri gözeneği
    a = (kum * (1 + .10 * w + .10 * g1 + .05 * g3)[:, None]) * (1 - doy)[:, None] + (der * (1 + .12 * g1 + .10 * goz)[:, None]) * doy[:, None]; h = .000045 * w * (1 - doy) + .00006 * goz * doy + .000015 * g4; r = (.86 + .03 * g1) * (1 - doy) + (.60 + .07 * g1 - .04 * g2) * doy
    def cizgi(x, en, der_): return -der_ * np.exp(-(x / en) ** 2)
    def dikisli(x, maske, ara=.0024, yol=None, cift=False):
        """x: çizgiye işaretli uzaklık (m). kabarık kenar + oluk + iplik"""
        nonlocal a, h, r
        ol = np.exp(-(x / .00042) ** 2) * maske; a = a * (1 - .55 * ol)[:, None]; h = h - .00030 * ol + .00016 * np.exp(-((np.abs(x) - .0013) / .0010) ** 2) * maske
        for e in ((-.0019, .0019) if cift else (.0019,)): i = yum(.00042, .00018, np.abs(x - e)) * (((yol / ara) % 1) < .64) * maske; a = a * (1 - i)[:, None] + (tak * 1.55 + .01) * i[:, None]; h = h + .00013 * i - .00010 * yum(.0008, .0002, np.abs(x - e)) * maske * (1 - i)
    # parmak yan dikişleri: sırt ile avuç arasında iki yanda
    rad = .0085; k1 = parmak * yum(.0, .006, u); dikisli((np.abs(f) - 1.62) * rad, k1, yol=u)
    # parmak ucu derisinin sınırı ve boğum panelleri
    dikisli(ek[:, 2] - .0005, parmak * (fi > 0) * yum(1.7, 1.5, np.abs(f)), yol=f * rad)
    if sav: dikisli(ek[:, 1] + .011, parmak * (fi > 0) * yum(1.45, 1.3, np.abs(f)), yol=f * rad); dikisli(ek[:, 1] - .010, parmak * (fi > 0) * yum(1.45, 1.3, np.abs(f)), yol=f * rad)
    # boğum kırışıkları: iç yüzde derin, sırtta gerilme çizgisi
    for m in range(3):
        x = ek[:, m]; ic = np.exp(-(x / .0062) ** 2) * parmak; dal = np.sin(x * 6.2832 / .0034 + 1.8 * g2 + .8 * np.sin(f * 2)); h = h + ic * .00022 * dal * (.35 + .65 * yum(.6, 2.2, np.abs(f))) * (m > 0); a = a * (1 - .16 * ic * (dal < -.2) * (m > 0))[:, None]
    # el sırtı: üç ince pens ya da panel çizgisi; avuç: takviye yaması
    ust_ = (bo == 0) * sirt * (fi > 0)
    if sav:
        dikisli(np.abs(yn + .004) - .030, ust_ * yum(.018, .026, il) * yum(.080, .072, il), yol=il); dikisli(il - .024, ust_ * yum(.034, .030, np.abs(yn + .004)), yol=yn); pa = yum(.0, .0015, .027 - np.abs(yn + .004)) * yum(0, .0015, il - .027) * yum(0, .0015, .071 - il) * ust_; a = a * (1 - pa)[:, None] + (tak * .82 * (1 + .10 * g1 + .10 * np.sin(c.mt[:, 0] * 6.2832 / .0032) * np.sin(c.mt[:, 1] * 6.2832 / .0032))[:, None]) * pa[:, None]; h = h + .00035 * pa + .00010 * pa * np.sin(c.mt[:, 0] * 6.2832 / .0032) * np.sin(c.mt[:, 1] * 6.2832 / .0032)
    else:
        for y0 in (-.017, .000, .016): dikisli(yn - y0 - .10 * (il - .05) * np.sign(y0 + 1e-9), ust_ * yum(.022, .030, il) * yum(.084, .070, il), yol=il)
    ic_ = (bo == 0) * av; yama_ = np.hypot((yn - .010) / .024, (il - .030) / .026) - 1; dikisli(yama_ * .024, ic_, yol=np.arctan2(yn - .010, il - .030) * .025, cift=False); m = yum(.02, -.02, yama_) * ic_; h = h + .00030 * m; a = a * (1 + .18 * m)[:, None]; h = h + ic_ * .00016 * np.sin((yn * .6 + il) * 6.2832 / .012 + 2.4 * g1) * yum(.02, .05, il)
    bl = yum(.012, -.004, il) * yum(-.05, -.02, il); h = h + .00045 * bl * np.sin(il * 6.2832 / .0055) * (.6 + .4 * av); a = a * (1 - .12 * bl * (np.sin(il * 6.2832 / .0055) < 0))[:, None]
    dk = yum(.1, .9, mz.disbukey(c, .0022)); as_ = yum(.25, .8, dk + .35 * g2) * (.6 if sav else 1.); a = a * (1 + .55 * as_)[:, None] + (.010 if sav else .022) * as_[:, None]; r = r + .06 * as_; t = (.03 if sav else .06) + .05 * yum(.1, .9, g1); a = mz.toz(c, t * .8, '7d6c56')(a); return a * (.42 + .58 * c.ao)[:, None], np.clip(r, .3, 1), 0 * r, h
G_ = gurultu
def kolCikar(o, v, s0=.40):
    """gömlek/mont örgüsünden sol kolu keser"""
    k = kopya(o, 'fpkumas'); a = noktalar(k).astype(float); s = kolBoy(a)[0]; m = (kolMu(v, a) > .5) & (a[:, 0] > 0) & (s > s0); bm = bmesh.new(); bm.from_mesh(k.data); bmesh.ops.delete(bm, geom=[q for q in bm.verts if not m[q.index]], context='VERTS'); bm.to_mesh(k.data); bm.free(); return k
def ortala(k, e, uz_=.11):
    """kol ağzını eldivenin çevresine ortalar ve sıkar: bilek dönünce eldiven kumaştan taşmaz"""
    a = noktalar(k).astype(float); g = noktalar(e).astype(float); b, c = KOL[1], KOL[2]; ek = birim(c - b); s = (a - c) @ ek; sg = (g - c) @ ek; r = a - c - s[:, None] * ek; rg = g - c - sg[:, None] * ek; son = s.max(); B = np.arange(son - uz_ - .02, son + .012, .008)
    def orta(s_, r_, x): m = [r_[np.abs(s_ - q) < .010] for q in x]; return np.array([(q.max(0) + q.min(0)) / 2 if len(q) > 6 else np.full(3, np.nan) for q in m]), np.array([np.percentile(np.linalg.norm(q - (q.max(0) + q.min(0)) / 2, axis=1), 90) if len(q) > 6 else np.nan for q in m])
    def dol(x): i = np.isfinite(x) if x.ndim == 1 else np.isfinite(x[:, 0]); return np.interp(B, B[i], x[i]) if x.ndim == 1 else np.stack([np.interp(B, B[i], x[i, j]) for j in range(3)], 1)
    ck, rk = orta(s, r, B); cg, rg_ = orta(sg, rg, B); ck, cg, rk, rg_ = dol(ck), dol(cg), dol(rk), dol(rg_); f3 = lambda x: np.stack([np.interp(s, B, x[:, j]) for j in range(3)], 1); w = yum(son - uz_, son - uz_ * .35, s)[:, None]; hed = np.interp(s, B, rg_) + np.interp(s, [son - uz_, son - .02, son], [.020, .009, .0075]); m = np.interp(s, B, rk); ol = np.clip(hed / m, .55, 1.15)[:, None]
    q = (r - f3(ck)) * (1 + (ol - 1) * w) + f3(ck) * (1 - w) + f3(cg) * w; t = np.linalg.norm(q - f3(cg), axis=1); en = np.interp(s, B, rg_) + .0035; kay = np.clip(en - t, 0, .02) * (w[:, 0] > .3); q += birim(q - f3(cg)) * kay[:, None]; noktaYaz(k, c + s[:, None] * ek + q); print('kol ağzı', 'en çok kayma', round(float(np.linalg.norm(q - r, axis=1).max() * 1000), 1), 'mm'); return k
def fpKur(kim):
    v = govdeKur(); T = Parcalar(); e = eldiven(v, sev=3); J, n = elCerceve(v); elSirt.y = None; uvAc(e, dikis=dikisKenar(e, lambda q: elSirt(q, e, n, J))); E = eldivenParca(v, e); E['eldiven'] = [e]
    if kim == 'saldiran': [bpy.data.objects.remove(o) for o in E['kaucuk']]; E['kaucuk'] = []
    T.ekle(E, 'ust'); g = sakla('gomlek2' if kim == 'savunan' else 'mont5', None); k = ortala(kolCikar(g, v), e); bpy.data.objects.remove(g); T.ekle({'kumas' if kim == 'savunan' else 'mont': [k]}, 'ust')
    for o in T.l:
        if 'metre' not in o.data.uv_layers: uvAc(o)
    return v, T, n
def fpBoya(kim, W=2048):
    v, T, n = fpKur(kim); M = dict(mz.MALZEME); M['eldiven'] = lambda c: eldivenFP(c, v, kim)
    if kim == 'saldiran': M.update(dokuma=lambda c: mz.dokuma(c, '3a3125'), cirt=lambda c: mz.cirt(c, '2a2620'))
    def avuc(c): return mz.yum(-.02, -.25, c.n @ n)
    ag = dict(eldiven=1.9, kaucuk=1.8, dokuma=1.5, cirt=1.5, kumas=1., mont=1.); uc = dict(eldiven=15000, kumas=9000, mont=9000, kaucuk=.8, dokuma=.8, cirt=.8); L = mz.boyaTakim('fp_' + kim, T.l, T.l, W, ek={'avuc': avuc}, agirlik_=ag, uc=uc, malz=M)
    for o, q in zip(L, T.l): o.name = q.name + '#'; o['mal'] = q['mal']; o['grup'] = q['grup']
    agirlikVer(L, v, kim); K = kemikler(); S = {}
    k = birlestir(L, 'fp'); m = k.data
    for l in list(m.uv_layers):
        if l.name != 'UVMap': m.uv_layers.remove(l)
    m.calc_loop_triangles(); m.calc_tangents(uvmap='UVMap'); nl = len(m.loops); g3 = lambda s, a, n_: (lambda q: (s.foreach_get(a, q), q)[1])(np.empty(nl * n_, np.float32)).reshape(-1, n_); lv = np.empty(nl, np.int32); m.loops.foreach_get('vertex_index', lv); co = noktalar(k); nr, tg, bs, uv = g3(m.corner_normals, 'vector', 3), g3(m.loops, 'tangent', 3), g3(m.loops, 'bitangent_sign', 1), g3(m.uv_layers['UVMap'].uv, 'vector', 2); lt = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('loops', lt); X = np.zeros((len(co), len(K)), np.float32); gi = [K.index(q.name) for q in k.vertex_groups]
    for q in m.vertices:
        for e in q.groups: X[q.index, gi[e.group]] = e.weight
    i = np.argsort(-X, 1)[:, :4]; w = np.take_along_axis(X, i, 1); w /= np.maximum(w.sum(1, keepdims=True), 1e-9); A = np.concatenate([lv[:, None].astype(np.float32), np.round(uv * 16384), np.round(nr * 127), np.round(tg * 31), bs], 1); _, ilk, ters = np.unique(A, axis=0, return_index=True, return_inverse=True); d = lv[ilk]; f = ters.ravel()[lt].reshape(-1, 3); ay = np.array([-1, 1, 1], np.float32); cev = np.array([K.index(a[:-1] + 'r') if a.endswith('_l') else j for j, a in enumerate(K)]); p = co[d]; nn = nr[ilk]; tt = np.c_[tg[ilk], bs[ilk]]
    S.update(l_p=p, l_n=nn, l_t=tt, l_uv=uv[ilk], l_k=i[d].astype(np.uint8), l_w=w[d], l_f=f, r_p=p * ay, r_n=nn * ay, r_t=np.c_[tt[:, :3] * ay, -tt[:, 3]], r_uv=uv[ilk], r_k=cev[i[d]].astype(np.uint8), r_w=w[d], r_f=f[:, ::-1]); np.savez(CIKTI + f'fp_{kim}.npz', **S); print(kim, 'köşe', len(p), 'üçgen', len(f), flush=True)
if __name__ == '__main__': t = time.time(); temiz(); fpBoya(sys.argv[1], int(os.environ.get('W', '2048'))); print('toplam', round(time.time() - t, 1))
