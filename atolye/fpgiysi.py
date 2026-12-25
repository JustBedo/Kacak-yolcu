# Birinci şahıs kol kumaşı: gözün önündeki tutuş pozunda gerçek kumaş gibi benzetilir, sonra kemiklerin dinlenme pozuna geri alınır
from saldiran import *
from agirliklar import kemikler, TWIST
POZ = CIK + 'fp_poz.npz' # sol kolun tüfek tutuş pozu (kemik matrisleri, göz kökenli)
E_BIL = birim(KOL[2] - KOL[1]); L_ON = float(np.linalg.norm(KOL[2] - KOL[1])); L_UST = float(np.linalg.norm(KOL[1] - KOL[0]))
def kolYol(t, r=.055):
    """t: dirsekten bileğe doğru metre (eksi = üst kol). Dirsek yumuşak dönen eksen: yer, teğet"""
    t = np.asarray(t, float); a, b = birim(KOL[1] - KOL[0]), E_BIL; k = np.linspace(-3, 3, 25); g = np.exp(-k * k / 2); g /= g.sum(); q = t[..., None] + k * r; p = (np.where(q[..., None] < 0, q[..., None] * a, q[..., None] * b) * g[:, None]).sum(-2) + KOL[1]; d = birim((np.where(q[..., None] < 0, a, b) * g[:, None]).sum(-2)); return p, d
def kolCerceve(t, n):
    """eksen takımı: x = elin sırtı, y = baş parmak tarafı (bilekte), dirsekten geriye burulmadan taşınır"""
    p, d = kolYol(t); X = np.zeros_like(p); i0 = int(np.argmin(np.abs(t - L_ON))); X[i0] = birim(n - d[i0] * (n @ d[i0]))
    for s, son in ((-1, -1), (1, len(t))):
        for i in range(i0 + s, son, s): q = X[i - s]; X[i] = birim(q - d[i] * (q @ d[i]))
    Y = np.cross(d, X); return p, d, X, Y
def agKol(t, W0=None):
    """kol boyunca ağırlık: dirsek geçişi + dönmenin manşete kadar yayılması. t: dirsekten metre. Geçiş dar olursa dirseğin içinde kumaş ters döner"""
    K = kemikler(); t = np.asarray(t, float); W = np.zeros((len(t), len(K)), np.float32); alt = yum(-.100, .100, t); f = np.clip((t / L_ON - .06) / .62, 0, 1); u = 1 - np.clip(((t + L_UST) / L_UST - .05) / .75, 0, 1); W[:, K.index('upperarm_l')] = (1 - alt) * (1 - u); W[:, K.index('upperarm_twist_l')] = (1 - alt) * u; W[:, K.index('lowerarm_l')] = alt * np.clip(1 - 2 * f, 0, 1); W[:, K.index('lowerarm_orta_l')] = alt * (1 - np.abs(2 * f - 1)); W[:, K.index('lowerarm_twist_l')] = alt * np.clip(2 * f - 1, 0, 1); return W
def agTen(v, p):
    """eldiven ve ten: gövdenin ağırlıkları, ama ön kol bölümü kumaşla aynı dönsün, manşetin altında el etkisi kalmasın"""
    K = kemikler(); W = np.c_[agirlik(v, p, 8, .02), np.zeros((len(p), len(TWIST)), np.float32)]; el = [j for j, a in enumerate(K) if a.split('_')[0] in ('hand', 'thumb', 'index', 'middle', 'ring', 'pinky')]; t = (p - KOL[1]) @ E_BIL; e = W[:, el].sum(1); g = yum(L_ON - .034, L_ON - .004, t); hed = np.where(t < L_ON + .02, e * g, e); hed = np.where(e > .999, 1, hed); W2 = np.zeros_like(W); W2[:, el] = W[:, el] * (hed / np.maximum(e, 1e-6))[:, None]; return W2 + agKol(t) * (1 - hed)[:, None]
def dort(W):
    i = np.argsort(-W, 1)[:, 4:]; W = W.copy(); np.put_along_axis(W, i, 0, 1); return W / np.maximum(W.sum(1, keepdims=True), 1e-9)
def pozMat():
    q = np.load(POZ); return q['G'] @ np.linalg.inv(q['M'])
def karis(W, B): return np.einsum('nk,kij->nij', W, B)
def pozla(p, M): return np.einsum('nij,nj->ni', M[:, :3, :3], p) + M[:, :3, 3]
def gerial(x, M): return np.linalg.solve(M[:, :3, :3], (x - M[:, :3, 3])[..., None])[..., 0]
def izgara(ad, P, UV=None):
    """(halka, nokta, 3) kapalı boru; UV malzeme koordinatı (metre), dikiş nokta 0'da"""
    a, b = P.shape[:2]; i = np.arange(a - 1)[:, None]; j = np.arange(b)[None]; j2 = (j + 1) % b; c0 = P[a // 2].mean(0); q0 = np.cross(P[a // 2, 1] - P[a // 2, 0], P[a // 2 + 1, 0] - P[a // 2, 0]); ters = q0 @ (P[a // 2, 0] - c0) < 0; F = np.stack([i * b + j, i * b + j2, (i + 1) * b + j2, (i + 1) * b + j], -1).reshape(-1, 4); F = F[:, ::-1] if ters else F; m = bpy.data.meshes.new(ad); m.vertices.add(a * b); m.vertices.foreach_set('co', P.reshape(-1, 3).astype(np.float32).ravel()); m.loops.add(len(F) * 4); m.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start', np.arange(len(F), dtype=np.int32) * 4); m.update(calc_edges=True); m.validate(); o = bpy.data.objects.new(ad, m); bpy.context.scene.collection.objects.link(o); m.shade_smooth()
    if UV is not None: u, w = UV; J = np.stack([j + 0 * i, j + 1 + 0 * i, j + 1 + 0 * i, j + 0 * i], -1).reshape(-1, 4); I_ = np.stack([i + 0 * j, i + 0 * j, i + 1 + 0 * j, i + 1 + 0 * j], -1).reshape(-1, 4); J, I_ = (J[:, ::-1].reshape(-1), I_[:, ::-1].reshape(-1)) if ters else (J.reshape(-1), I_.reshape(-1)); l = m.uv_layers.new(name='metre'); l.uv.foreach_set('vector', np.stack([u[J], w[I_]], 1).astype(np.float32).ravel())
    return o
class Kol:
    """kolun yüzeyi eksen çevresinde: yarıçap tablosu"""
    def __init__(s, v, n, t=np.arange(-.19, L_ON + .012, .004), m=96):
        s.v, s.n, s.t = v, n, t; e = parca('kolten', v, yuzler({'body'})); a = noktalar(e).astype(float); q = kolBoy(a)[0]; bm = bmesh.new(); bm.from_mesh(e.data); bmesh.ops.delete(bm, geom=[x for x in bm.verts if not (a[x.index, 0] > .10 and q[x.index] > .05)], context='VERTS'); bm.to_mesh(e.data); bm.free(); s.ten = e; y = Yuzey(e); s.f = np.linspace(0, 2 * np.pi, m, endpoint=False); s.p, s.d, s.X, s.Y = kolCerceve(t, n); R = np.full((len(t), m), np.nan)
        for i in range(len(t)):
            for j in range(m):
                d = s.X[i] * np.cos(s.f[j]) + s.Y[i] * np.sin(s.f[j]); h, _ = y.isin(s.p[i] + d * .10, -d, .099); R[i, j] = np.linalg.norm(h - s.p[i]) if h is not None else np.nan
        k = np.isnan(R); R[k] = np.nanmedian(R); s.R = ndi.gaussian_filter(R, (2.2, 2.5), mode=('nearest', 'wrap'))
    def yari(s, t, f):
        """yumuşatılmış ten yarıçapı"""
        i = np.interp(t, s.t, np.arange(len(s.t))); j = (np.asarray(f) / (2 * np.pi) * len(s.f)); return ndi.map_coordinates(np.c_[s.R, s.R[:, :2]], [np.asarray(i), np.asarray(j) % len(s.f)], order=1, mode='nearest')
    def cer(s, t): return [np.stack([np.interp(t, s.t, q[:, k]) for k in range(3)], -1) for q in (s.p, s.d, s.X, s.Y)]
    def yer(s, t, f, r): p, d, X, Y = s.cer(t); return p + (X * np.cos(f)[..., None] + birim(Y) * np.sin(f)[..., None]) * np.asarray(r)[..., None]
MAN = dict(uc=.026, boy=.046, ic=.0062, kal=.0024) # manşet: bilekten uzaklık, genişlik, tenle ara, kalınlık
def kolKumas(K, tur='gomlek', tohum=3, n=132, sik=.0029, kare=70, ustu=-.155, B=None, ad='kol', cok=1., egil=6e-5, dk=1.):
    """bol kesilmiş kol: manşete büzülür, tutuş pozunda benzetilir"""
    v = K.v; B = pozMat() if B is None else B; bas = L_ON - MAN['uc'] - MAN['boy'] + .003; T = np.arange(bas, ustu, -sik); m = len(T); f = np.linspace(0, 2 * np.pi, n, endpoint=False) + np.pi * .5; TT, FF = np.meshgrid(T, f, indexing='ij'); rs = K.yari(TT, FF); mont = tur == 'mont'; dus = bas - TT; ease = np.interp(dus, [0, .008, .03, .06, .12, .20, .32], [.0080, .0135, .0150, .0125, .0105, .0115, .0135] if not mont else [.0080, .0170, .0225, .0215, .0165, .0165, .0190]); G = Rast(tohum); r = rs + ease; r = ndi.gaussian_filter(r, (3, 5), mode=('nearest', 'wrap')); r[0] = K.yari(TT[0], FF[0]) + MAN['ic'] + MAN['kal'] * .4; P = K.yer(TT, FF, r); cev = np.linalg.norm(np.roll(P, -1, 1) - P, axis=2).sum(1).mean(); boyu = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1))]; fz = 1.17 if not mont else 1.15
    o = izgara(ad, P, (np.linspace(0, cev, n + 1), boyu * fz)); x = noktalar(o).astype(float); W = dort(agKol(np.repeat(T, n))); M = karis(W, B); x0 = pozla(x, M)
    # poz verilmiş ten + eldivenin manşet altındaki payı: uzaklık alanı
    te = kopya(K.ten, 'tenpoz'); a = noktalar(te).astype(float); nn = normaller(te); ta = (a - KOL[1]) @ E_BIL; noktaYaz(te, pozla(a + nn * (.0022 * yum(L_ON - .09, L_ON - .06, ta))[:, None], karis(agTen(v, a), B))); lo, hi = x0.min(0) - .03, x0.max(0) + .03; A = Alan([te], lo, hi, .004); bpy.data.objects.remove(te)
    ax = birim(np.gradient(x.reshape(m, n, 3), axis=0)).reshape(-1, 3); agac = cKDTree(x); du = np.repeat(dus[:, 0], n)
    def buyu(q, d):
        i = agac.query(q, workers=4)[1]; c = (d * ax[i]).sum(1) ** 2; s = du[i]; bo = np.interp(s, [0, .02, .07, .12, .17, .24, .34], [1.10, 1.20, 1.20, 1.13, 1.13, 1.17, 1.10] if not mont else [1.12, 1.20, 1.17, 1.12, 1.12, 1.16, 1.10]); en = np.interp(s, [0, .006, .035, .1, .3], [1.06, 1.13, 1.07, 1.035, 1.03]); return (1 + (bo - 1) * cok) * c + en * (1 - c) + .050 * G(q, .055) + .030 * G(q + 7, .025)
    pim = np.zeros(len(x), bool); pim[:n] = True; pim[-2 * n:] = True; dmin = np.full(len(x), .0030); dmax = dk * np.interp(du, [0, .008, .03, .10, .3], [.0120, .0165, .0195, .0190, .026] if not mont else [.0130, .0210, .0290, .027, .034]); benzet(o, A, pim=pim, buyu=buyu, kare=kare, alt=18, x0=x0, egil=egil, yercekim=.55, surt=.55, sonum=.98, kendi=.0034, kendiAra=5, dmin=dmin, dmax=dmax, tohum=tohum, titre=.0006)
    yumusat(o, 1, .35); poz = noktalar(o).astype(float).copy(); y = gerial(poz, M).reshape(m, n, 3); g = yum(.085, .045, np.abs(T))[:, None, None]; noktaYaz(o, (y * (1 - g) + ndi.gaussian_filter(y, (2, 3, 0), mode=('nearest', 'wrap', 'nearest')) * g).reshape(-1, 3)) # dirsekteki sık kıvrımlar başka pozda birbirine girer
    return o, dict(T=T, n=n, W=W, B=B, poz=poz, cev=cev)
# ---- eldiven: parmaklar yarı kapalıyken benzetilir, boğum içindeki kırışıklar kendiliğinden oluşur
KIVRIK = dict(thumb=(12, 20, 30, 6, 0), index=(30, 44, 26, 4), middle=(34, 46, 28, 1), ring=(36, 46, 28, -3), pinky=(38, 44, 26, -8))
def elPoz(A):
    """parmak açıları -> 59 kemik matrisi; el kemiği ve kol dinlenmede kalır"""
    import tutus as tu
    I = tu.Iskelet(); E = tu.El(I, 'l'); Q, T = E.yerel(A); B = np.tile(np.eye(4), (I.n, 1, 1))
    for i, k in enumerate(E.kem): B[I.no[k], :3, :3] = Q[i]; B[I.no[k], :3, 3] = T[i] - Q[i] @ E.p0[i]
    return B
def taubin(o, tur=6, l=.5, m=-.53, maske=None):
    for _ in range(tur): yumusat(o, 1, l, maske); yumusat(o, 1, m, maske)
def eldivenGovde(v, sev=2, bilek=.056):
    """elin yüzeyi: tırnak ve deri ayrıntısı silinir, parmak uçları dolgunlaşır"""
    K = agirlikKur(v); e = [j for j, a in enumerate(K['ad']) if a.split('_')[0] in ('hand', 'thumb', 'index', 'middle', 'ring', 'pinky')]; F = yuzler({'body'}); c = np.array([v[f].mean(0) for f in F]); k = np.nonzero(c[:, 0] > .40)[0]; W = agirlik(v, c[k])[:, e].sum(1); t = (c[k] - KOL[1]) @ E_BIL; o = parca('eldiven', v, [F[i] for i, w, q in zip(k, W, t) if w > .5 or q > L_ON - bilek]); kucult(o, sev); a = noktalar(o).astype(float); yumusat(o, 9, .55); d = noktalar(o).astype(float) - a; n = normaller(o).astype(float); noktaYaz(o, noktalar(o) - n * np.clip((d * n).sum(1), -.0012, 0)[:, None] * .75); return o
def eldivenKumas(v, sev=2, A=KIVRIK, kare=45, cok=1., egil=4e-6, tohum=5):
    """deriyi içeride bırakan, kıvrık pozda buruşan eldiven. Dönen: (nesne dinlenmede, pozlu noktalar)"""
    import fpkol as fk
    o = eldivenGovde(v, sev); x = noktalar(o).astype(float); n = normaller(o).astype(float); fi, bo, u, f, ek, il, yn, sirt, _ = fk.parmakYer(x, v); el = (x - KOL[1]) @ E_BIL - L_ON; par = bo >= 1; W = dort(agTen(v, x)); B = elPoz(A); M = karis(W, B); ten = kopya(o, 'eltenpoz'); noktaYaz(ten, pozla(x, M)); xp = noktalar(ten).astype(float); lo, hi = xp.min(0) - .012, xp.max(0) + .012; S = Alan([ten], lo, hi, .0019, bant=.02, sik=.0010); np_ = normaller(ten).astype(float); bpy.data.objects.remove(ten)
    ic = np.where(par, yum(1.2, 2.2, np.abs(f)), yum(.2, -.4, n @ elCerceve(v)[1])); pay = .0014 + .0004 * ic + .0006 * yum(-.004, .006, ek[:, 2]) * par + .0007 * yum(-.022, -.040, el); noktaYaz(o, x + n * pay[:, None]); G = Rast(tohum, 30); T = cKDTree(x); J, nn = elCerceve(v); w0 = J['hand']; eks_ = np.where(par[:, None], 0, 0.) + 0.; yonler = np.tile(birim(J['finger-3-1'] - w0), (len(x), 1))
    for i in range(1, 6):
        for j in range(1, 4): k = (fi == i - 1) & (bo == j); yonler[k] = birim(J[f'finger-{i}-{j + 1}'] - J[f'finger-{i}-{j}'])
    def buyu(q, d): i = T.query(q, workers=4)[1]; c = (d * yonler[i]).sum(1) ** 2; ucu = yum(.006, -.004, ek[i, 2]); bo_ = np.where(par[i], 1 + .055 * ucu, 1.045); en = np.where(par[i], 1.02, 1.035); return 1 + cok * ((bo_ - 1) * c + (en - 1) * (1 - c) + (.030 * G(q, .022) + .018 * G(q + 3, .011)) * np.where(par[i], .35 + .65 * ucu, 1.))
    x0 = xp + np_ * (pay * 1.15)[:, None]; pim = el < -.050; dmin = .0011 + .0003 * ic; dmax = np.where(par, .0021 + .0024 * ic, .0024 + .0026 * ic) + .0008 * yum(-.005, -.03, el); benzet(o, S, pim=pim, buyu=buyu, enaz=x0, kare=kare, alt=20, x0=x0, egil=egil, yercekim=0., surt=.45, sonum=.95, kendi=.0014, kendiAra=5, dmin=dmin, dmax=dmax, tohum=tohum, titre=.00025); yumusat(o, 1, .3); poz = noktalar(o).astype(float).copy(); noktaYaz(o, gerial(poz, M)); return o, poz, W, B
# ---- manşet, bilek bandı ve kauçuk koruyucular
def bant(ad, K, t0, t1, ic, kal, fi0, tur_=2 * np.pi, bind=.0, n=150, sarma=.0, kivrim=None, seg=10, tohum=2, dal=.0006, dar=0.):
    """kol çevresinde kalın bant: kesiti yuvarlak kenarlı, uçları üst üste binebilir. t0 el tarafı, t1 dirsek tarafı"""
    f = np.linspace(0, tur_ + bind, n, endpoint=bind > 0 or tur_ < 6.28); w = np.linspace(0, 1, seg); r_ = min(.45 * kal, .0011); dis = [(0, r_)] + [(q, kal) for q in (.03, .07, *np.linspace(.13, .87, seg), .93, .97)] + [(1, r_)]; icy = [(q, 0) for q in np.linspace(.97, .03, 6)]; H = []; G = Rast(tohum); kes = dis + icy
    for q, h in kes:
        t = t0 + (t1 - t0) * q; T = np.full(len(f), t); rr = K.yari(T, f + fi0) + ic - dar * yum(.70, 1., q); hh = np.full(len(f), h); hh = hh + (kivrim(q, f) if kivrim and h > 0 else 0); P = K.yer(T, f + fi0, rr + hh + sarma * f / (2 * np.pi)); H.append(P + (P - K.yer(T, f + fi0, rr * 0)) / np.maximum(rr, 1e-6)[:, None] * (dal * G(P, .05))[:, None])
    H = np.stack(H, 1); kap = bind > 0 or tur_ < 6.28; o = loft(ad, H, True, (kap, kap), not kap); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def kabart(ad, yz, m, U, V_, N, a, b, yuk, kose=.55, nx=30, ny=20, etek=.0010, pay=.0002, kiv=None):
    """yüzeye oturan kabartma parça: m merkez, U boy (yarı a), V_ en (yarı b); yuk(x,y,kenar uzaklığı m) yükseklik"""
    sx = np.sin(np.linspace(-1, 1, nx) * np.pi / 2); sy = np.sin(np.linspace(-1, 1, ny) * np.pi / 2); X, Y = np.meshgrid(sx, sy, indexing='ij'); S = X * np.sqrt(1 - kose * Y * Y / 2) * a; T = Y * np.sqrt(1 - kose * X * X / 2) * b
    if kiv is not None: S, T = kiv(S, T, X, Y)
    kn = np.minimum((1 - np.abs(X)) * a, (1 - np.abs(Y)) * b); P = np.zeros(X.shape + (3,)); Nn = np.zeros_like(P)
    for i in range(nx):
        for j in range(ny):
            q = m + U * S[i, j] + V_ * T[i, j]; p, nn = yz.isin(q + N * .025, -N, .05)
            if p is None: p, nn = yz.yakin(q)
            P[i, j], Nn[i, j] = p, nn
    for _ in range(3): Nn[1:-1, 1:-1] = (Nn[1:-1, 1:-1] * 2 + Nn[:-2, 1:-1] + Nn[2:, 1:-1] + Nn[1:-1, :-2] + Nn[1:-1, 2:]) / 6
    Nn = birim(Nn); H = yuk(X, Y, kn) * yum(-.0001, .0011, kn) ** .6; H[(X.astype(int) != 0) * 0 == 1] = 0; P = P + Nn * (H + pay)[..., None]; k = np.zeros(X.shape, bool); k[0] = k[-1] = True; k[:, 0] = k[:, -1] = True; P[k] -= Nn[k] * (etek + pay); i, j = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1), indexing='ij'); F = np.stack([i * ny + j, (i + 1) * ny + j, (i + 1) * ny + j + 1, i * ny + j + 1], -1).reshape(-1, 4); nn = np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0]) if 0 else np.cross(P[nx // 2 + 1, ny // 2] - P[nx // 2, ny // 2], P[nx // 2, ny // 2 + 1] - P[nx // 2, ny // 2]); F = F if nn @ N > 0 else F[:, ::-1]; o = nesne(ad, P.reshape(-1, 3), F.tolist()); u = o.data.uv_layers.new(name='metre'); lv = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', lv); u.uv.foreach_set('vector', np.stack([S.ravel()[lv], T.ravel()[lv]], 1).astype(np.float32).ravel()); return o
def kaburga(x, per, gen, der): c = np.abs(((x / per + .5) % 1) - .5) * per; return -der * yum(gen, gen * .35, c)
def eldivenParcalari(v, g, K, kim):
    """dinlenme pozundaki eldivenin üstüne: boğum koruyucu, parmak sırtı pedleri, bilek bandı ve çekme dili"""
    P = {'kaucuk': [], 'dokuma': [], 'cirt': [], 'deri3': []}; J, n = elCerceve(v); w = J['hand']; k = kopya(g, 'duz'); yumusat(k, 14, .6); y = Yuzey(k); bpy.data.objects.remove(k); M = [J[f'finger-{i}-1'] for i in range(2, 6)]; ileri = birim(J['finger-3-1'] - w); ileri = birim(ileri - n * (ileri @ n)); yan = np.cross(n, ileri); yan *= np.sign(yan @ (J['finger-2-1'] - J['finger-5-1'])); sav = kim == 'savunan'
    # boğum koruyucu: dört kubbe, aralarında esneme olukları; saldıranda dolgulu deri
    uc = [M[0] + (M[0] - M[1]) * .42] + M + [M[3] + (M[3] - M[2]) * .40]; eg_ = egri(np.array(uc), 81); Lk = uz(eg_); nx, ny = (128, 46); sx = np.sin(np.linspace(-1, 1, nx) * np.pi / 2) * .5 + .5; sy = np.sin(np.linspace(-1, 1, ny) * np.pi / 2); us = np.array([np.argmin(np.linalg.norm(eg_ - q, axis=1)) / 80 for q in M]); kub = lambda u: np.max([np.clip(1 - ((u - c) / (.105 if sav else .125)) ** 2, 0, 1) for c in us], 0); PP = np.zeros((nx, ny, 3)); NN = np.zeros_like(PP); X, Y = np.meshgrid(sx, sy, indexing='ij'); kb = kub(X); uzO = .0125 + .0045 * kb ** .7; uzA = .0125 + .0015 * kb; ya = np.sqrt(np.clip(1 - np.clip(np.abs(X * 2 - 1) - .80, 0, 1) ** 2 / .04 * .45, 0, 1)); S = np.where(Y > 0, Y * uzO, Y * uzA) * ya
    for i in range(nx):
        c = np.array([np.interp(sx[i], np.linspace(0, 1, 81), eg_[:, a]) for a in range(3)])
        for j in range(ny):
            q = c + ileri * S[i, j]; p, nn = y.isin(q + n * .03, -n, .06); PP[i, j], NN[i, j] = (p, nn) if p is not None else y.yakin(q)
    for _ in range(6):
        for A_ in (PP, NN): A_[1:-1, 1:-1] = (A_[1:-1, 1:-1] * 2 + A_[:-2, 1:-1] + A_[2:, 1:-1] + A_[1:-1, :-2] + A_[1:-1, 2:]) / 6
    NN = birim(NN); kn = np.minimum(np.minimum(X, 1 - X) * Lk, (1 - np.abs(Y)) * .015); H = (.0022 + .0040 * kb * np.clip(1 - (np.abs(Y) / 1.05) ** 2.2, 0, 1)) if sav else (.0016 + .0034 * np.clip(kb * 1.6, 0, 1) ** .6 * np.clip(1 - np.abs(Y) ** 3, 0, 1))
    if sav: H = H + kaburga(S - .0050, .0100, .0011, .0011) * yum(.25, .6, kb) * (np.abs(S) < .0105); H = H - .0014 * (1 - yum(.0, .25, kb))
    H = H * yum(-.0001, .0012, kn) ** .6; P0 = PP + NN * (H + .0002)[..., None]; kk = np.zeros((nx, ny), bool); kk[0] = kk[-1] = True; kk[:, 0] = kk[:, -1] = True; P0[kk] -= NN[kk] * .0013; i, j = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1), indexing='ij'); F = np.stack([i * ny + j, (i + 1) * ny + j, (i + 1) * ny + j + 1, i * ny + j + 1], -1).reshape(-1, 4); a = P0[nx // 2, ny // 2]; q = np.cross(P0[nx // 2 + 1, ny // 2] - a, P0[nx // 2, ny // 2 + 1] - a); F = F if q @ n > 0 else F[:, ::-1]; o = nesne('eklem', P0.reshape(-1, 3), F.tolist()); u = o.data.uv_layers.new(name='metre'); lv = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', lv); u.uv.foreach_set('vector', np.stack([(X * Lk).ravel()[lv], S.ravel()[lv]], 1).astype(np.float32).ravel()); P['kaucuk' if sav else 'deri3'].append(o)
    # parmak sırtı
    if sav:
        for i in range(1, 6):
            for j in ((1, 2) if i > 1 else (1, 2)):
                a, b = J[f'finger-{i}-{j}'], J[f'finger-{i}-{j + 1}']; l = np.linalg.norm(b - a); d = (b - a) / l; nb = birim(n * .55 + yan * .85) if i == 1 else n; nb = birim(nb - d * (nb @ d)); yn = np.cross(nb, d); kucuk = .86 if i == 5 else 1.; mr = a + d * l * ({1: .62, 2: .50}[j] if i > 1 else {1: .60, 2: .52}[j]); al = l * ((.27 if j == 1 else .30) if i > 1 else .27); en_ = (.0068 if j == 1 else .0062) * kucuk * (1.12 if i == 1 else 1.); per = .0052
                P['kaucuk'].append(kabart(f'ped{i}{j}', y, mr, d, yn, nb, al, en_, lambda X, Y, kn, al=al, per=per: .0026 * (1 - .35 * Y ** 2) + kaburga(X * al, per, .0009, .0010) * (np.abs(Y) < .72), kose=.75, nx=34, ny=16))
        m = w + ileri * .047 - yan * .002; al = .0165; P['kaucuk'].append(kabart('sirtp', y, m, ileri, yan, n, al, .0190, lambda X, Y, kn: .0018 + .0007 * np.clip(1 - kn / .003, 0, 1) + kaburga(X * .0165 - np.abs(Y) * .0085, .0066, .0012, .0011) * (kn > .0022), kose=.9, nx=52, ny=52))
    # bilek bandı: dirsek tarafında manşetin hemen önünde; avuç yüzünde çekme dili
    t0, t1 = L_ON + .0045, L_ON - .0175; bk = bant('bilek', K, t0, t1, .0036, .0020, np.pi * .5, n=140, dal=.0004, tohum=7); P['dokuma'].append(bk); ys = Yuzey(bk); tm = (t0 + t1) / 2; pc, dc, Xc, Yc = [q[0] for q in K.cer(np.array([tm]))]; fi = np.radians(200); N_ = birim(Xc * np.cos(fi) + Yc * np.sin(fi)); T_ = np.cross(dc, N_); r = float(K.yari(np.array([tm]), np.array([fi]))[0]); cc = pc + N_ * (r + .0060); nx, ny = 60, 30; a, b = .0300, .0098; X_, Y_ = np.meshgrid(np.sin(np.linspace(-1, 1, nx) * np.pi / 2), np.sin(np.linspace(-1, 1, ny) * np.pi / 2), indexing='ij'); S_ = X_ * np.sqrt(1 - .6 * Y_ ** 2 / 2) * a; TT = Y_ * np.sqrt(1 - .6 * X_ ** 2 / 2) * b; FF = fi + S_ / (r + .006); tt = tm - TT; kn = np.minimum((1 - np.abs(X_)) * a, (1 - np.abs(Y_)) * b); h = (.0021 + kaburga(S_ - .012, .0046, .0010, .0010) * ((S_ > .006) & (S_ < .0265)) + .0007 * np.clip(1 - kn / .0022, 0, 1)) * yum(-.0001, .0010, kn) ** .6; rr = K.yari(tt, FF) + .0036 + .0020 + h; e_ = np.zeros_like(kn, bool); e_[0] = e_[-1] = True; e_[:, 0] = e_[:, -1] = True; rr[e_] -= .0010; P0 = K.yer(tt, FF, rr); i, j = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1), indexing='ij'); F = np.stack([i * ny + j, (i + 1) * ny + j, (i + 1) * ny + j + 1, i * ny + j + 1], -1).reshape(-1, 4); a0 = P0[nx // 2, ny // 2]; q = np.cross(P0[nx // 2 + 1, ny // 2] - a0, P0[nx // 2, ny // 2 + 1] - a0); F = F if q @ N_ > 0 else F[:, ::-1]; o = nesne('dil', P0.reshape(-1, 3), F.tolist()); u = o.data.uv_layers.new(name='metre'); lv = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', lv); u.uv.foreach_set('vector', np.stack([S_.ravel()[lv], TT.ravel()[lv]], 1).astype(np.float32).ravel()); P['kaucuk' if sav else 'deri3'].append(o); return P
def manset(K, kim):
    """kol ağzı: savunanda cırtlı kalın bant, saldıranda örme bilek"""
    t0 = L_ON - MAN['uc']; t1 = t0 - MAN['boy']; P = {'manset': [], 'cirt': []}
    if kim == 'savunan':
        kiv = lambda q, f: -.00045 * np.exp(-((q - .10) / .022) ** 2) - .00045 * np.exp(-((q - .88) / .022) ** 2) + .00045 * np.exp(-((q - .045) / .035) ** 2) + .0007 * np.sin(f * 3 + 6 * q) * np.sin(q * np.pi) * .6; o = bant('manset', K, t0, t1, MAN['ic'], MAN['kal'], np.radians(-60), bind=.55, sarma=.0030, kivrim=kiv, n=190, seg=14, tohum=11, dal=.0008, dar=.0016); P['manset'].append(o)
        # cırtlı dil: manşetin ucundan başlayıp avuç yüzüne sarılır
        tm = (t0 + t1) / 2; fi0, fi1 = np.radians(-28), np.radians(-150); nx, ny = 110, 30; X_, Y_ = np.meshgrid(np.linspace(0, 1, nx), np.sin(np.linspace(-1, 1, ny) * np.pi / 2), indexing='ij'); R0 = .040; Lb = abs(fi1 - fi0) * R0; b = .0125; uc_ = np.sqrt(np.clip(1 - np.clip((X_ * Lb - (Lb - b)) / b, 0, 1) ** 2, 0, 1)) ** .75; X_ = np.where(X_ < 1, X_, X_); TT = Y_ * b * np.maximum(uc_, .02); FF = fi0 + (fi1 - fi0) * X_; kn = np.minimum(np.minimum(X_ * Lb, (1 - X_) * Lb), (1 - np.abs(Y_)) * b * np.maximum(uc_, .1)); h = .0019 * yum(-.0001, .0009, kn) ** .6 - .0004 * np.exp(-((kn - .0028) / .0007) ** 2); tur = ((FF - np.radians(-60)) % (2 * np.pi)) / (2 * np.pi); rr = K.yari(tm - TT, FF) + MAN['ic'] + MAN['kal'] + .0030 * np.where(tur < .09, tur + 1, tur) + .0007 + h; e_ = np.zeros_like(kn, bool); e_[0] = e_[-1] = True; e_[:, 0] = e_[:, -1] = True; rr[e_] -= .0014; P0 = K.yer(tm - TT, FF, rr); i, j = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1), indexing='ij'); F = np.stack([i * ny + j, (i + 1) * ny + j, (i + 1) * ny + j + 1, i * ny + j + 1], -1).reshape(-1, 4); a0 = P0[nx // 2, ny // 2]; q = np.cross(P0[nx // 2 + 1, ny // 2] - a0, P0[nx // 2, ny // 2 + 1] - a0); c = K.cer(np.array([tm]))[0][0]; F = F if q @ (a0 - c) > 0 else F[:, ::-1]; o = nesne('mandil', P0.reshape(-1, 3), F.tolist()); u = o.data.uv_layers.new(name='metre'); lv = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', lv); u.uv.foreach_set('vector', np.stack([(X_ * Lb).ravel()[lv], TT.ravel()[lv]], 1).astype(np.float32).ravel()); P['cirt'].append(o)
    else:
        kiv = lambda q, f: .0011 * np.sin(q * 6.2832 * 2.4 + 1.2 * np.sin(f)) * np.sin(q * np.pi) + .0010 * np.sin(q * np.pi); o = bant('manset', K, t0 + .004, t1, MAN['ic'] - .0014, MAN['kal'] + .0008, np.radians(60), kivrim=kiv, n=170, seg=22, tohum=12, dal=.0009, dar=.0020); P['manset'].append(o)
    return P
