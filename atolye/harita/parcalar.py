# Han ve sokak için büyük parçalar: kemerli sıra (revak), çapraz tonoz, sütun, korkuluk, havuz, döşeme, merdiven, fener, kilim
from mimari import *
def revakDuvari(S, p0, p1, y0, ayaklar, w, d, hs, K, H, mal='kesme', t=.36, arka=True, engel=True, baslik=True, yuk=.36, tab=True, atla=(), delik=()):
    """ayaklar: eksen boyunca ayak merkezleri (m). Ayaklar + kemer halkaları + kemer üstü duvar (H'ye kadar). Ön yüz p0-p1 çizgisinde"""
    c, L = cephe(p0, p1, y0); P = box(0, hs, L, H); D = []; HA = []
    for a, b in zip(ayaklar[:-1], ayaklar[1:]):
        m = (a + b) / 2; k = Kemer(b - a - w, K); D.append(k.dilim(m, hs, 10)); HA.append(k.dilim(m, hs, 6, t - .03)); kemerTasi(S, c, k, m, hs, t, .025, -d, arka=-d if arka else None, gen=.28)
    for i, x in enumerate(ayaklar):
        if i in atla: continue
        q = c.nok([x, 0, -d / 2]); ayak(S, q[0], q[2], w, d, y0, y0 + hs, c.a, engel=engel, baslik=baslik, yuk=yuk, taban=tab)
    P = P.difference(unary_union(D + list(delik) + HA)); tasOrgu(S, mal, c, P, 0, .33, (.42, .92)); derz(S, c, P.buffer(.02, join_style=2)); q = affinity.scale(P, -1, 1, origin=(L / 2, 0))
    if arka: tasOrgu(S, mal, c.ters(L, -d), q, 0, .33, (.42, .92)); derz(S, c.ters(L, -d), q.buffer(.02, join_style=2))
    if engel:
        q = box(0, hs, L, H).difference(unary_union([shapely.simplify(e, .05) for e in D]))
        for w_ in getattr(q, 'geoms', [q]): [S.kati.append(('tas', np.concatenate([c.nok(np.c_[v, np.full(len(v), -z)]) for z in (0, d)]))) for v in disbukey(w_)]
    return c, L
def caprazTonoz(S, mal, x0, x1, z0, z1, y, K, n=8, kaburga=None, **q):
    """dört ayak üstünde çapraz tonoz; altı görünür. K: kemer yüksekliği"""
    wx, wz = x1 - x0, z1 - z0; kx, kz = Kemer(wx, K), Kemer(wz, K); o = np.array([(x0 + x1) / 2, y, (z0 + z1) / 2]); u = np.linspace(0, 1, n + 1)
    ko = Kemer((wx + wz) / 2, K)
    def yuk(k, a): # merkeze uzaklık oranı a (0 tepe, 1 üzengi) -> yükseklik
        x = a * ko.w / 2; return -ko.e + np.sqrt(np.maximum(0, ko.R ** 2 - (x + ko.c) ** 2))
    for ax, k, W, V in ((0, kz, wx, wz), (1, kz if False else kx, wz, wx)):
        kk = Kemer(V, K)
        for s in (-1, 1): # tonozun x (ya da z) yönündeki dilimi: üçgen biçimli
            a = u[:, None]; b = np.linspace(-1, 1, 2 * n + 1)[None]; l = a * W / 2 * s; m = a * b * V / 2; h = np.broadcast_to(yuk(kk, np.abs(a * b)), m.shape); L_ = np.broadcast_to(l, m.shape); P = np.stack([o[0] + (L_ if ax == 0 else m), y + h, o[2] + (m if ax == 0 else L_)], -1); du, dv = np.gradient(P, axis=1), np.gradient(P, axis=0); N = np.cross(du, dv); N = birim(N + 1e-12); N = np.where(N[..., 1:2] > 0, -N, N)
            # tonoz yüzeyinin gerçek normali (silindir)
            dx = np.abs(a * b) * ko.w / 2 + 1e-6; e = (dx + ko.c) / np.maximum(1e-3, np.sqrt(np.maximum(1e-6, ko.R ** 2 - (dx + ko.c) ** 2))) * ko.w / V; nm = -np.sign(a * b) * e; q3 = np.stack([np.zeros_like(nm) if ax == 0 else nm, -np.ones_like(nm), nm if ax == 0 else np.zeros_like(nm)], -1); N = birim(q3); A, B = P.shape[:2]; i, j = np.meshgrid(np.arange(A - 1), np.arange(B - 1), indexing='ij'); f = (i * B + j).ravel(); T = np.concatenate([np.c_[f, f + 1, f + B + 1], np.c_[f, f + B + 1, f + B]]); p3 = P.reshape(-1, 3); ar = np.linalg.norm(np.cross(p3[T[:, 1]] - p3[T[:, 0]], p3[T[:, 2]] - p3[T[:, 0]]), axis=1); T = T[ar > 1e-9]; y3 = np.cross(p3[T[:, 1]] - p3[T[:, 0]], p3[T[:, 2]] - p3[T[:, 0]]); ters = (y3 * N.reshape(-1, 3)[T].mean(1)).sum(1) < 0; T[ters] = T[ters][:, ::-1]
            s_ = np.concatenate([[0], np.cumsum(np.hypot(np.diff(b[0]) * V / 2, np.diff(yuk(kk, np.abs(b[0])))))]); s_ = s_ - s_[-1] / 2; U = np.stack([np.broadcast_to(s_[None] * a, m.shape), np.broadcast_to(np.abs(l), m.shape)], -1).reshape(-1, 2); S.ekle(mal, p3, N.reshape(-1, 3), U + S.r.random(2) * 3, T, U, **q)
    if kaburga: # köşegen kaburgalar
        for sx, sz in ((1, 1), (1, -1)):
            b = np.linspace(-1, 1, 2 * n + 1); P = np.stack([o[0] + b * wx / 2 * sx, y + yuk(kx, np.abs(b)) - .01, o[2] + b * wz / 2 * sz], -1); boru(S, kaburga, P, .055, 8, uc=False)
def tonozKemeri(S, c, K, w, s, h, t=.24, gen=.5, d=0.): """tonoz arası takviye kemeri: içeriden çıkıntı yapan dar kemer (d ekseninde gen kalınlık)"""; kemerTasi(S, c, Kemer(w, K), s, h, t, d + gen / 2, d - gen / 2, d - gen / 2, arka=d - gen / 2, gen=.28)
def sutun(S, x, z, y0, y1, r=.17, n=20, mal='mermer', baslik='tas', engel=True, bas=.34, tab=.22, ust=.27):
    """yuvarlak gövdeli ince sütun, kademeli kaide, baklavalı başlık"""
    H = y1 - y0; o = [x, y0, z]; b = r * 1.45; c = Cerceve(o, [1, 0, 0]); kutu(S, baslik, c, -b, b, 0, tab * .5, -b, b, .012, ('alt',)); torna(S, baslik, [(r * 1.42, tab * .5), (r * 1.46, tab * .62), (r * 1.36, tab * .76), (r * 1.12, tab * .82), (r * 1.18, tab * .92), (r * 1.02, tab)], o, n); h = H - bas
    torna(S, mal, [(r, tab), (r * 1.01, tab + (h - tab) * .3), (r * .96, tab + (h - tab) * .7), (r * .88, h - .04), (r * 1.02, h - .03), (r * 1.02, h - .005), (r * .92, h)], o, n)
    # baklavalı başlık: 16'gen daireden kareye üçgen yüzler
    m = 16; f0 = (np.arange(m) + .5) * 2 * np.pi / m; A = np.c_[np.cos(f0) * r * .92, np.full(m, h), np.sin(f0) * r * .92]; hb = bas * .72
    def kare(a, e): q = np.stack([np.cos(a), np.sin(a)], -1); return q / np.abs(q).max(-1, keepdims=True) * e
    f1 = np.arange(m) * 2 * np.pi / m; B = np.c_[np.cos(f1) * r * 1.22, np.full(m, h + hb * .5), np.sin(f1) * r * 1.22]; k = kare(f0, ust); C = np.c_[k[:, 0], np.full(m, h + hb), k[:, 1]]; P, N, T, U = [], [], [], []
    def uc(a, b_, c_):
        n_ = np.cross(b_ - a, c_ - a); m_ = (a + b_ + c_) / 3
        if n_ @ [m_[0], 0, m_[2]] < 0: b_, c_ = c_, b_; n_ = -n_
        l = np.linalg.norm(n_)
        if l < 1e-9: return
        k_ = len(P); P.extend([a, b_, c_]); N.extend([n_ / l] * 3); T.append([k_, k_ + 1, k_ + 2]); e1 = birim(b_ - a); e2 = np.cross(n_ / l, e1); U.extend([[0, 0], [(b_ - a) @ e1, 0], [(c_ - a) @ e1, (c_ - a) @ e2]])
    for i in range(m): j = (i + 1) % m; uc(A[i], B[j], A[j]) ; uc(A[i], B[i], B[j]); uc(B[i], C[i], B[j]) if False else uc(B[j], C[i], C[j]); uc(B[i], C[i], B[j])
    P = np.array(P) + o; U = np.array(U); S.ekle(baslik, P, np.array(N), U + S.r.random(2) * 2, np.array(T), U + np.repeat(np.arange(len(T)) % 8, 3)[:, None] * [.2, 0] + np.repeat(np.arange(len(T)) // 8, 3)[:, None] * [0, .2]); e = ust + .02; kutu(S, baslik, c, -e, e, h + hb, H, -e, e, .012, ())
    if engel: S.engel(c, (-r, 0, -r), (r, H, r))
def korkulukTas(S, c, a, b, h, yuk=.92, d=0., kal=.16, bolme=.95):
    """oyma panolu taş korkuluk"""
    n = max(1, int(round((b - a) / bolme))); X = np.linspace(a, b, n + 1); kutu(S, 'tas', c, a, b, h, h + .10, d - kal, d, .01, ('alt',)); kutu(S, 'tas', c, a, b, h + yuk - .11, h + yuk, d - kal - .035, d + .035, .014, ()); kutular(S, 'tas', c, [[x - .07, h + .10, d - kal] for x in X], [[x + .07, h + yuk - .11, d - .004] for x in X], .008, (), gizli=('ust', 'alt'))
    for x0, x1 in zip(X[:-1], X[1:]):
        s = (x0 + x1) / 2; H = h + (yuk) / 2 - .005; w, g = (x1 - x0) / 2 - .07, (yuk - .21) / 2; r = min(w, g) * .9; dis = box(s - w - .01, H - g - .01, s + w + .01, H + g + .01); D = [Polygon(yildiz(8, r * .62, r * .42, (s, H), np.pi / 8))]
        for sx in (-1, 1):
            for sy in (-1, 1): D.append(Polygon(cember(6, r * .22, (s + sx * w * .74, H + sy * g * .70), np.pi / 6)))
        p = dis.difference(unary_union(D)); k = c.ters(0, d - kal + .03); duzlem(S, 'tas', c, p, d - .035, .5, uv=S.r.random(2) * 3); duzlem(S, 'tas', k, affinity.scale(p, -1, 1, origin=(0, 0)), 0, .5, uv=S.r.random(2) * 3)
        for q in D: e = np.asarray(shapely.geometry.polygon.orient(q).exterior.coords); pervaz(S, 'tas', c, e, d - .035, d - kal + .03, 10)
    S.engel(c, (a, h, d - kal - .02), (b, h + yuk, d + .02))
def doseme(S, x0, x1, z0, z1, y, boy=(.55, .95), en=.42, mal='mermer', ust=.0, pah=.007, oyna=.0035, bos=.006, ton=.12, egik=None, dolgu='harc', yon='x', don=False, delik=None):
    """tek tek döşenmiş zemin taşları; altta harç"""
    c = yatay([0, y, 0]); W = (z1 - z0) if yon == 'x' else (x1 - x0); L = (x1 - x0) if yon == 'x' else (z1 - z0); n = max(1, int(round(W / en))); lo, hi = [], []
    e = S.r.uniform(.78, 1.22, n); e = np.r_[0, np.cumsum(e)] / e.sum() * W
    for i in range(n):
        a, b = e[i], e[i + 1]; x = -S.r.random() * boy[0]
        while x < L - 1e-6:
            y2 = x + S.r.uniform(*boy)
            if L - y2 < boy[0] * .5: y2 = L
            p, q = max(0, x), min(L, y2); x = y2
            if q - p < .04: continue
            j = S.r.uniform(-oyna, oyna); lo.append([p + bos / 2, a + bos / 2, -.06]); hi.append([q - bos / 2, b - bos / 2, ust + j])
    lo, hi = np.array(lo), np.array(hi)
    if yon == 'x': A = np.c_[x0 + lo[:, 0], -(z0 + hi[:, 1]), lo[:, 2]]; B = np.c_[x0 + hi[:, 0], -(z0 + lo[:, 1]), hi[:, 2]]
    else: A = np.c_[x0 + lo[:, 1], -(z0 + hi[:, 0]), lo[:, 2]]; B = np.c_[x0 + hi[:, 1], -(z0 + lo[:, 0]), hi[:, 2]]
    if delik is not None: m = (A + B) / 2; k = ~shapely.contains_xy(delik, m[:, 0], -m[:, 1]); A, B = A[k], B[k]
    kutular(S, mal, c, A, B, pah, ('arka',), ton=np.clip(.5 + S.r.normal(0, ton, len(A)), .05, .95), don=don, gizli=('ust', 'alt', 'sag', 'sol')); p = box(x0 - .05, -z1 - .05, x1 + .05, -z0 + .05)
    if delik is not None: p = p.difference(affinity.scale(delik, 1, -1, origin=(0, 0)))
    duzlem(S, dolgu, c, p, -.012, .8)
def halkaDoseme(S, x, z, y, r0, r1, n=8, adet=5, f0=np.pi / 8, mal=('tas', 'bazalt'), sira_=1):
    """çokgen havuzun çevresinde ışınsal, iki renkli taş kuşak"""
    c = yatay([x, y, z]); k = lambda r, f: np.array([np.cos(f), np.sin(f)]) * r / np.cos(np.pi / n); duzlem(S, 'harc', c, Polygon(cember(n, (r1 + .06) / np.cos(np.pi / n), (0, 0), f0)), -.012, .8, yog=.2)
    for i in range(n):
        a, b = f0 + i * 2 * np.pi / n, f0 + (i + 1) * 2 * np.pi / n
        for j in range(adet):
            u, v = j / adet, (j + 1) / adet; q = np.array([k(r0, a) * (1 - u) + k(r0, b) * u, k(r1, a) * (1 - u) + k(r1, b) * u, k(r1, a) * (1 - v) + k(r1, b) * v, k(r0, a) * (1 - v) + k(r0, b) * v]); m = q.mean(0); q = m + (q - m) * (1 - .006 / np.linalg.norm(q - m, axis=1, keepdims=True)); prizma(S, mal[(j + i * adet) % len(mal)] if j not in (0, adet - 1) or True else mal[0], c, q, S.r.uniform(-.003, .003), -.05, .007, [0] * 4, ton=float(np.clip(.5 + S.r.normal(0, .12), .1, .9)))
def merdiven(S, p0, p1, y0, n, yuk=.18, gen=.32, mal='tas', engel=True):
    """p0-p1 en alt basamağın ön kenarı; basamaklar içeri (-n yönü) doğru yükselir"""
    c, L = cephe(p0, p1, y0)
    for i in range(n): sira(S, mal, c, 0, L, i * yuk - .05, (i + 1) * yuk, -i * gen + .02, -(i + 1) * gen - .06, (.7, 1.3), yuk + .05, .014, .003, .10, ('arka',), ('alt',), uclar=True); S.engel(c, (0, 0, -(i + 1) * gen - (0 if i < n - 1 else 0)), (L, (i + 1) * yuk, -i * gen)) if engel else None
    return c, L
def fener(S, x, y, z, mal='demir', ask=.5, isik=True):
    """altıgen cam fener, zincirle asılı; y: alt ucu"""
    o = np.array([x, y, z], float); torna(S, mal, [(0, -.05), (.018, -.035), (.012, -.015), (.075, 0), (.082, .018), (.082, .03)], o, 6, True); torna(S, 'fenercam', [(.074, .03), (.098, .26)], o, 6, True); torna(S, mal, [(.108, .255), (.112, .275), (.07, .33), (.03, .385), (.03, .41), (.012, .43), (0, .435)], o, 6, True)
    for i in range(6): f = i * np.pi / 3; e = np.array([np.sin(f) if False else np.cos(f), 0, np.sin(f)]); f2 = Cerceve(o, [1, 0, 0]); boru(S, mal, [o + e * .078 + [0, .03, 0], o + e * .103 + [0, .262, 0]], .006, 5, uc=False, yog=.3)
    boru(S, mal, [o + [0, .43, 0], o + [0, .43 + ask, 0]], .006, 6, uc=False, yog=.3)
    if isik: S.isik.append(dict(tip='fener', yer=[float(x), float(y + .15), float(z)], renk=[1., .66, .34], guc=1., menzil=6.))
def kilim(S, c, s, h, w, b, d=.03, doku='kilim1', sarkma=0., kivrim=None):
    """duvara ya da korkuluğa asılmış kilim; hafif dalgalı"""
    nx, ny = 10, 14; u, v = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, ny + 1)); f = S.r.random(3) * 6; q = d + .012 * np.sin(u * 9 + f[0]) * v + .010 * np.sin(u * 17 + f[1]) * v + .008 * np.sin(v * 7 + f[2]); P = c.nok(np.stack([s - w / 2 + u * w, h - v * b, q], -1).reshape(-1, 3)).reshape(ny + 1, nx + 1, 3); kafes(S, doku, P[::-1], U=np.stack([u, v], -1)[::-1].reshape(-1, 2) * [1, 1], ters=False, cift=True)
def havuz(S, x, z, y, r=2.1, h=.62):
    """sekizgen taş havuz: panolu dış duvar, silmeli ağız, su, ortada iki kademeli fıskiye"""
    o = np.array([x, y, z], float); f0 = np.pi / 8; ref = [np.cos(f0), 0, np.sin(f0)]; R = r / np.cos(np.pi / 8); k = lambda q: q / np.cos(np.pi / 8)
    torna(S, 'tas', [(k(r + .34), -.05), (k(r + .34), .12), (k(r + .325), .135), (k(r + .06), .14)], o, 8, True, ref=ref); torna(S, 'tas', [(k(r + .06), .13), (k(r + .05), .17), (k(r), .19), (k(r), h - .13), (k(r + .03), h - .11), (k(r + .05), h - .09), (k(r + .09), h - .08), (k(r + .10), h - .06), (k(r + .10), h - .02), (k(r + .08), h), (k(r - .30), h), (k(r - .32), h - .02), (k(r - .32), 0)], o, 8, True, ref=ref); K = 2 * R * np.sin(np.pi / 8)
    for i in range(8):
        f = i * np.pi / 4; n = np.array([np.cos(f), 0, np.sin(f)]); c = Cerceve(o + n * r, np.cross(YUK, n)); w = K / 2 - .13; a, b = .235, h - .175; kutular(S, 'tas', c, [[-K / 2 + .012, .19, -.02], [K / 2 - .10, .19, -.02]], [[-K / 2 + .10, h - .13, .022], [K / 2 - .012, h - .13, .022]], .006, ('arka',)); supur(S, 'tas', [(0, 0), (0, .018), (.018, .026), (.036, .012), (.036, 0)], c.nok([(-w, a, 0), (w, a, 0), (w, b, 0), (-w, b, 0)]), [c.b, -c.a, -c.b, c.a], c.n, True)
        for s in ((-w * .58, 0, w * .58) if i % 2 else (0,)): prizma(S, 'tas', c, yildiz(8, .10, .062, (s, (a + b) / 2)), .022, 0, .007); torna(S, 'tas', [(.028, .02), (.024, .032), (0, .036)], c.nok([s, (a + b) / 2, 0]), 10, eksen=c.n)
        S.engel(c, (-K / 2, 0, -.34), (K / 2, h, .10))
    duzlem(S, 'su', yatay(o + [0, h - .13, 0]), Polygon(cember(8, k(r - .30), (0, 0), f0)), 0, .4); duzlem(S, 'harc', yatay(o + [0, .06, 0]), Polygon(cember(8, k(r - .30), (0, 0), f0)), 0, .6)
    torna(S, 'tas', [(.36, 0), (.36, .30), (.30, .36), (.20, .42), (.16, .55), (.15, .80), (.19, .92), (.22, .95)], o, 8, True, ref=ref); torna(S, 'tas', [(.20, .94), (.34, .98), (.62, 1.10), (.74, 1.20), (.76, 1.24), (.74, 1.26), (.70, 1.245), (.52, 1.17), (.18, 1.12)], o, 32); torna(S, 'tas', [(.10, 1.10), (.085, 1.22), (.07, 1.40), (.10, 1.50), (.12, 1.53)], o, 16); torna(S, 'tas', [(.10, 1.52), (.26, 1.58), (.36, 1.66), (.37, 1.69), (.35, 1.70), (.24, 1.655), (.06, 1.62)], o, 24); torna(S, 'pas', [(.03, 1.60), (.03, 1.74), (.045, 1.76), (.02, 1.80), (0, 1.81)], o, 10); duzlem(S, 'su', yatay(o + [0, 1.215, 0]), Polygon(cember(24, .67)), 0, 0); duzlem(S, 'su', yatay(o + [0, 1.675, 0]), Polygon(cember(20, .31)), 0, 0); [S.donel(o, p, 'tas', 12) for p in ([(.37, 0), (.37, .30), (.17, .55)], [(.17, .55), (.17, .8), (.23, .95)], [(.22, .94), (.62, 1.10), (.76, 1.21), (.76, 1.26)], [(.10, 1.2), (.08, 1.4), (.12, 1.53)], [(.10, 1.52), (.27, 1.58), (.37, 1.66), (.37, 1.70)])]; S.govde(cember(8, k(r + .34), (x, z), f0), y - .05, y + .14)
