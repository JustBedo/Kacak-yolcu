# Bitkiler: çınar ağacı (dallar ışığa doğru büyür), sarmaşık, begonvil, duvar dibi otları, saksı bitkileri
from esya import *
from scipy.spatial import cKDTree
HUCRE = dict(cinar=(0, 0), sarmasik=(1, 0), begonvil=(0, 1), ot=(1, 1)) # yaprak dokusundaki yeri (sütun, satır)
def kartlar(S, tur, K, Y, D, w, h, n=None, kapali=1., ton=None, ruz=1., buk=.12, bol=2):
    """yaprak kartları: K kök yerleri, Y sap yönü, D yüzün baktığı yön, w x h boy (m). n: aydınlatma normali (yoksa D). kapali: 1 açık gök, 0 kuytu"""
    K = np.atleast_2d(np.asarray(K, float)); m = len(K)
    if not m: return
    Y = birim(np.broadcast_to(np.asarray(Y, float), (m, 3))); D = np.broadcast_to(np.asarray(D, float), (m, 3)); D = birim(D - (D * Y).sum(1, keepdims=True) * Y); X = np.cross(Y, D); w = np.broadcast_to(np.asarray(w, float), (m,)); h = np.broadcast_to(np.asarray(h, float), (m,)); g = np.linspace(0, 1, bol + 1); s, t = [q.ravel() for q in np.meshgrid(g, g)]; v = len(s); by = np.broadcast_to(np.asarray(buk, float), (m,))
    P = K[:, None] + X[:, None] * ((s - .5)[None] * w[:, None])[..., None] + Y[:, None] * (t[None] * h[:, None])[..., None] + D[:, None] * ((-(s * 2 - 1) ** 2 * .55 - (t - .35) ** 2)[None] * (by * h)[:, None])[..., None]; nn = D if n is None else birim(np.asarray(n, float)); N = np.repeat(np.broadcast_to(nn, (m, 3)), v, 0); cx, cy = HUCRE[tur]; e = .004; ay = S.r.random(m) < .5; ss = np.where(ay[:, None], 1 - s[None], s[None]); U = np.stack([(cx + e + ss * (1 - 2 * e)) / 2, np.broadcast_to(-(cy + 1 - e - t * (1 - 2 * e)) / 2, ss.shape)], -1)
    q = np.arange(bol * (bol + 1)).reshape(bol, bol + 1)[:, :bol].ravel(); T = np.concatenate([np.c_[q, q + 1, q + bol + 2], np.c_[q, q + bol + 2, q + bol + 1]]); T = (T[None] + np.arange(m)[:, None, None] * v).reshape(-1, 3); ton = np.clip(S.r.normal(.5, .16, m), .05, .95) if ton is None else np.broadcast_to(np.asarray(ton, float), (m,)); b0 = S.bolge; S.bolge = b0 + '_yaprak'; S.ekle('yaprak', P.reshape(-1, 3), N, U.reshape(-1, 2), T, np.tile(np.c_[s, t], (m, 1)), kir=np.repeat(np.broadcast_to(np.asarray(kapali, float), (m,)), v), iki=(np.broadcast_to(np.asarray(ruz, float), (m,))[:, None] * t[None]).ravel(), ton=np.repeat(ton, v), hid=np.repeat(np.arange(m), v), yog=.01); S.bolge = b0
def dal(S, mal, P, R, n, kok=0.):
    """incelen dal borusu; kok: dipte kök genişlemesi"""
    P = np.asarray(P, float); R = np.asarray(R, float); m = len(P); t = np.empty_like(P); t[1:-1] = birim(P[2:] - P[:-2]); t[0] = birim(P[1] - P[0]); t[-1] = birim(P[-1] - P[-2]); x = birim(np.cross(t[0], [0, 0, 1.] if abs(t[0][2]) < .9 else [1., 0, 0])); F = np.linspace(0, 2 * np.pi, n + 1); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; V, N = [], []; f0 = S.r.random() * 6
    for i in range(m): x = birim(x - (x @ t[i]) * t[i]); y = np.cross(t[i], x); d = np.cos(F)[:, None] * x + np.sin(F)[:, None] * y; a = kok * np.exp(-u[i] / .55); r = R[i] * (1 + a * (.55 + .75 * np.maximum(0, np.cos(F * 5 + f0)) ** 1.5) + .035 * np.sin(F * 3 + u[i] * 1.7 + f0) * (R[i] > .1)); V.append(P[i] + d * r[:, None]); N.append(d)
    V = np.array(V); k = max(1, round(2 * np.pi * R[0] / 1.5)) if R[0] > .16 else 0; W = (F / (2 * np.pi) * k * 1.5 if k else np.abs(F - np.pi) * R.max()); U = np.stack([np.tile(W, (m, 1)), np.tile(u[:, None], (1, n + 1))], -1) + S.r.random(2); kafes(S, mal, V, U=U, ters=bool(np.cross(V[0, 1] - V[0, 0], V[1, 0] - V[0, 0]) @ N[0][0] < 0), yog=.35 if R[0] > .08 else .12)
TAC = ((.2, 9.4, -.2, 2.6, 1.7), (3.0, 8.3, 1.2, 2.3, 1.5), (-2.7, 8.6, 1.5, 2.3, 1.5), (1.0, 8.2, -3.1, 2.3, 1.5), (-1.0, 7.7, 3.5, 2.1, 1.3), (-3.3, 7.3, -1.7, 2.1, 1.3), (4.6, 6.7, -1.3, 1.8, 1.1), (3.0, 6.5, 4.0, 1.7, 1.0), (-4.7, 6.2, 1.5, 1.7, 1.0), (-1.6, 6.5, -4.3, 1.7, 1.0), (.4, 11.0, .6, 1.8, 1.1))
def agac(S, x, z, y, tac=TAC, govde=3.0, r0=.46, adim=.28, tohum=5, kart=.95, adet=2600):
    """yaşlı çınar: taç, birbirinden ayrı yuvarlaklardan (x,y,z,yarıçap,yarı yükseklik); dallar taçtaki noktalara doğru büyür"""
    r = np.random.default_rng(tohum); o = np.array([x, y, z], float); L = np.array(tac, float); Q = []
    for a in L: q = birim(r.normal(size=(int(34 * a[3] ** 2 * a[4]), 3))); Q.append(a[:3] + q * r.random((len(q), 1)) ** .36 * [a[3], a[4], a[3]])
    A = np.concatenate(Q); t = np.arange(0, govde, adim); G = [[.10 * np.sin(h * 1.1), h, .13 * np.sin(h * .9 + 1) - .11] for h in t]; B = list(range(-1, len(t) - 1)); eski = {}
    for _ in range(90): # büyüme: her nokta en yakın dalı kendine çeker
        if not len(A): break
        N = np.array(G); d, i = cKDTree(N).query(A); ok = d < 5.2; yon = np.zeros_like(N); np.add.at(yon, i[ok], birim(A[ok] - N[i[ok]])); s = np.flatnonzero(np.abs(yon).sum(1) > 0); yeni = 0
        for j in s:
            v = birim(birim(yon[j]) + r.normal(0, .20, 3) + [0, .10, 0]); p = N[j] + v * adim; k = tuple(np.round(p / .1).astype(int))
            if k in eski: continue
            eski[k] = 1; G.append(p.tolist()); B.append(int(j)); yeni += 1
        A = A[cKDTree(np.array(G)).query(A)[0] > .55]
        if not yeni: break
    G = np.array(G) + o; B = np.array(B); n = len(G); C = [[] for _ in range(n)]; [C[b].append(i) for i, b in enumerate(B) if b >= 0]; R = np.zeros(n)
    for i in range(n - 1, -1, -1): R[i] = max(.010, sum(R[c] ** 2.35 for c in C[i]) ** (1 / 2.35)) if C[i] else .010
    k = len(t) - 1; R = .010 * (R / .010) ** (np.log(r0 * .80 / .010) / np.log(R[k] / .010)); R[:k + 1] = np.linspace(r0, r0 * .80, k + 1); yigin = [(0, None)]; say = 0
    while yigin: # zincirler: her dal en kalın çocuğunu izler
        i, ust = yigin.pop(); z_ = [] if ust is None else [ust]; z_.append(i)
        while C[i]: c = sorted(C[i], key=lambda q: -R[q]); yigin += [(q, i) for q in c[1:]]; i = c[0]; z_.append(i)
        P = G[z_]; q = R[z_].copy()
        if ust is not None: q[0] = min(R[ust] * .9, q[1] * 1.25)
        for _ in range(2):
            if len(P) > 3: P[1:-1] = P[1:-1] * .5 + (P[:-2] + P[2:]) * .25
        kalin = q.max(); ad = 1 if kalin > .07 else 2 if kalin > .025 else 3; j = np.unique(np.r_[np.arange(0, len(P), ad), len(P) - 1]); dal(S, 'kabuk', P[j], q[j], 18 if kalin > .3 else 10 if kalin > .12 else 7 if kalin > .05 else 4 if kalin > .02 else 3, .60 if ust is None else 0); say += 1
    u = np.flatnonzero((R < .030) & (G[:, 1] > y + govde + 1.2)); dz = G[u] - G[np.maximum(B[u], 0)]; m = adet // max(1, len(u)) + 1; K = np.repeat(G[u], m, 0) + r.normal(0, .10, (len(u) * m, 3)); Y = np.repeat(birim(dz), m, 0); sec = r.permutation(len(K))[:adet]; K, Y = K[sec], Y[sec]; e = (K[:, None] - o - L[None, :, :3]) / np.stack([L[:, 3], L[:, 4], L[:, 3]], 1)[None]; j = np.argmin((e ** 2).sum(-1), 1); me = o + L[j, :3] - [0, .5, 0]; dis = birim(K - me); Y = birim(Y * .5 + dis * .55 + r.normal(0, .55, K.shape) - [0, .22, 0]); D = birim(dis * .75 + [0, .45, 0] + r.normal(0, .42, K.shape)); b = kart * r.uniform(.70, 1.20, len(K))
    M = K + Y * b[:, None] * .5; T = cKDTree(M); yy = birim(np.array([[np.cos(f) * np.cos(e), np.sin(e), np.sin(f) * np.cos(e)] for e in (.35, .9) for f in np.arange(5) * 1.2566 + e] + [[0, 1, 0]])); top = np.zeros(len(M)) # taç içi loşluk: yukarı yönlerde yaprak yoğunluğu
    for v in yy:
        g = np.zeros(len(M))
        for a in (.7, 1.4, 2.1, 2.9, 3.7): g += T.query_ball_point(M + v * a, .55, return_length=True)
        top += np.exp(-g * .030)
    kartlar(S, 'cinar', K, Y, D, b, b, n=birim(dis * .7 + D * .6 + [0, .15, 0]), kapali=np.clip(.12 + .95 * top / len(yy), 0, 1), ruz=r.uniform(.6, 1.1, len(K)), buk=.22, bol=2); return dict(dugum=n, dal=say, kart=len(K), uc=len(u))
def serp(p, ara, r, dene=14):
    """çokgene aralıklı noktalar serper (yaklaşık Poisson)"""
    x0, y0, x1, y1 = p.bounds; n = int(p.area / ara ** 2 * dene) + 8; Q = np.c_[r.uniform(x0, x1, n), r.uniform(y0, y1, n)]; Q = Q[shapely.contains_xy(p, Q[:, 0], Q[:, 1])]; T = cKDTree(Q); k = np.ones(len(Q), bool)
    for i in range(len(Q)):
        if k[i]: j = np.array(T.query_ball_point(Q[i], ara)); k[j[j > i]] = False
    return Q[k]
def sarmasik(S, c, alan, kok, tur='sarmasik', ara=.24, boy=.62, d=.05, kat=1, egik=.32, sap=7, kalin=.018, ruz=.5):
    """duvara tırmanan bitki. alan: çerçevede (s,h) çokgeni, kok: çıktığı yer (s,h). kat: üst üste katman (begonvilde kabarık)"""
    r = S.r; kok = np.array(kok, float); tum = []
    for k in range(kat):
        a = alan.buffer(-k * boy * .28)
        if a.is_empty: break
        for w in getattr(a, 'geoms', [a]):
            Q = serp(w, ara * (1 + .15 * k), r)
            if not len(Q): continue
            m = len(Q); y = birim(Q - kok) * .55 + np.array([0, .55]) + r.normal(0, .38, (m, 2)); y = birim(y); b = boy * r.uniform(.72, 1.22, m); e = egik * r.uniform(.4, 1.5, m); dd = d + k * boy * .30 + r.uniform(0, .05, m); Y3 = c.yon(np.c_[y, e]); K3 = c.nok(np.c_[Q - y * b[:, None] * .42, dd - .02]); D3 = c.yon(np.c_[r.normal(0, .28, (m, 2)) + [0, .22], np.ones(m)]); kartlar(S, tur, K3, Y3, D3, b, b, n=birim(D3 + r.normal(0, .15, (m, 3))), kapali=np.clip(.55 + .22 * k + r.uniform(-.12, .15, m), 0, 1), ruz=ruz * r.uniform(.5, 1.2, m), buk=.16); tum.append(Q)
    if sap and tum:
        Q = np.concatenate(tum)
        for i in range(sap): u = Q[r.integers(len(Q))]; t = np.linspace(0, 1, 9)[:, None]; g = kok + (u - kok) * t + np.c_[np.sin(t * 5 + i) * .10 * np.sin(np.pi * t), np.sin(t * 7 + i * 2) * .05 * np.sin(np.pi * t)]; boru(S, 'dalcik', c.nok(np.c_[g, np.full(9, .02) + (kat - 1) * .05 * np.sin(np.pi * t[:, 0])]), kalin * np.linspace(1, .3, 9), 5, uc=False, yog=.1)
def otlar(S, N, boy=.30, yayil=.03, ton=None):
    """duvar dibi ve taş arası otları; N (n,3)"""
    N = np.atleast_2d(np.asarray(N, float)); n = len(N)
    if not n: return
    r = S.r; b = boy * r.uniform(.55, 1.35, n)
    for k in range(3): f = r.uniform(0, np.pi, n); kartlar(S, 'ot', N + np.c_[r.normal(0, yayil, n), np.full(n, -.01), r.normal(0, yayil, n)], np.c_[r.normal(0, .12, n), np.ones(n), r.normal(0, .12, n)], np.c_[np.cos(f), np.zeros(n), np.sin(f)], b * r.uniform(1., 1.5, n), b, n=np.tile([0, 1., 0], (n, 1)) + r.normal(0, .15, (n, 3)), kapali=.8, ruz=.35, buk=.05, bol=1, ton=ton)
def cali(S, x, z, y, r=.30, h=.45, tur='begonvil', n=22):
    """saksıdan taşan bitki"""
    q = S.r; f = q.uniform(0, 2 * np.pi, n); e = q.uniform(-.15, 1.35, n); Y = np.c_[np.cos(f) * np.cos(e), np.sin(e), np.sin(f) * np.cos(e)]; b = h * q.uniform(.75, 1.15, n); K = np.array([x, y, z]) + Y * [.25 * r, .15 * h, .25 * r]; D = birim(np.cross(Y, np.c_[-np.sin(f), np.zeros(n), np.cos(f)]) * np.where(np.cross(Y, np.c_[-np.sin(f), np.zeros(n), np.cos(f)])[:, 1:2] < 0, -1, 1) + q.normal(0, .3, (n, 3))); kartlar(S, tur, K, Y, D, b * r / .30, b, n=birim(Y + [0, .5, 0]), kapali=.85, ruz=.4, buk=.25)
def saksiBitki(S, x, z, y, r=.24, h=.36, tur='begonvil', boy=.55, mal='comlek'): saksi(S, x, z, y, r, h, mal=mal); cali(S, x, z, y + h * .88, r * 1.25, boy, tur); S.engel(yer(x, y, z), (-r, 0, -r), (r, h, r), 'tas')
