# Birinci şahıs: göz kökenli kol pozu, tutuşlar arası geçiş, silah parçaları. Çıktı: iskelet matrisleri + parça matrisleri
from tutus import *
GOZ = V(0, -.135, 1.665)
def mat(R=None, p=(0, 0, 0)): M = np.eye(4); M[:3, :3] = np.eye(3) if R is None else R; M[:3, 3] = p; return M
class Tutus:
    """el dönüşümü (silah ya da parça ekseninde) + parmak dönmeleri"""
    def __init__(s, H, Q, A=None): s.H, s.Q, s.A = np.asarray(H, float), np.asarray(Q, float), A
class FP:
    def __init__(s, I, F, kim='savunan'):
        s.I, s.F = I, F; s.E = {q: elNesne(I, q) for q in 'lr'}; s.G = np.zeros((F, I.n, 4, 4)); s.G[:] = I.M; s.G[:, :, :3, 3] -= GOZ; s.W = np.tile(np.eye(4), (F, 1, 1)); s.ek = {}
    def kol(s, q, H, Q, omuz, kutup, esneme=.965, sinir=1.4):
        """H: (F,4,4) elin göz eksenindeki dönüşümü, Q: (F,16,3,3) parmaklar, omuz: (3,) göz ekseninde; erişemezse omuz öne gelir"""
        I, E, F = s.I, s.E[q], s.F; H = np.broadcast_to(H, (F, 4, 4)); Q = np.broadcast_to(Q, (F, 16, 3, 3)); y = E.y; a, b, c = y['upperarm_' + q], y['lowerarm_' + q], y['hand_' + q]; bil = uygula(H[:, :3, :3], E.p0[0]) + H[:, :3, 3]; A = np.broadcast_to(np.asarray(omuz, float), (F, 3)).copy(); l1, l2 = np.linalg.norm(b - a), np.linalg.norm(c - b); d = bil - A; u = np.linalg.norm(d, axis=1); m = (l1 + l2) * esneme; g = np.maximum(u - m, 0); A += d / u[:, None] * g[:, None]; d = bil - A; u = np.linalg.norm(d, axis=1); e = d / u[:, None]; k0 = np.broadcast_to(np.asarray(kutup, float), (F, 3)); k0 = birim(k0 - (k0 * e).sum(1, keepdims=True) * e); ca = np.clip((l1 ** 2 + u ** 2 - l2 ** 2) / (2 * l1 * u), -1, 1); h0 = np.cross(b - a, c - b); e2 = birim(c - b)
        def kur(fi):
            k = uygula(eks(e, fi), k0); B = A + e * (l1 * ca)[:, None] + k * (l1 * np.sqrt(1 - ca ** 2))[:, None]; n = np.cross(B - A, bil - B); n = np.where(np.linalg.norm(n, axis=1, keepdims=True) < 1e-7, np.cross(k, e), n); R1 = ikiEksen(B - A, n) @ ikiEksen(b - a, h0).T; R2 = ikiEksen(bil - B, n) @ ikiEksen(c - b, h0).T; q4 = matq(np.swapaxes(R2, -1, -2) @ H[:, :3, :3]); t = 2 * np.arctan2((q4[..., :3] * e2).sum(-1), q4[..., 3]); return B, R1, R2, np.unwrap((t + np.pi) % (2 * np.pi) - np.pi)
        # insan bileği ~90 derece döner: fazlasını dirseğin yer değiştirmesi karşılar
        fi = np.zeros(F); B, R1, R2, t0 = kur(fi); s_, g_ = 55 * D2, 35 * D2; he = np.where(np.abs(t0) > s_, np.sign(t0) * (s_ + g_ * np.tanh((np.abs(t0) - s_) / g_)), t0); t = t0
        for _ in range(6): d_ = .05; t1 = kur(fi + d_)[3]; eg = np.clip((t1 - t) / d_, -3, 3); eg = np.where(np.abs(eg) < .25, np.where(eg < 0, -.25, .25), eg); fi = np.clip(fi - np.clip((t - he) / eg, -.6, .6), -sinir, sinir); B, R1, R2, t = kur(fi)
        def koy(k_, R, p): i = I.no[k_]; s.G[:, i, :3, :3] = R @ I.M[i][:3, :3]; s.G[:, i, :3, 3] = p
        koy('clavicle_' + q, np.tile(np.eye(3), (F, 1, 1)), A - (a - y['clavicle_' + q])); koy('upperarm_' + q, R1, A); koy('lowerarm_' + q, R2, B); koy('hand_' + q, H[:, :3, :3], bil)
        T = np.zeros((F, 16, 3)); T[:, 0] = E.p0[0]
        for p in PARMAK:
            j = E.no[f'{p}_01_{q}']; T[:, j] = E.p0[j]
            for z in (1, 2): T[:, j + z] = T[:, j + z - 1] + uygula(Q[:, j + z - 1], E.p0[j + z] - E.p0[j + z - 1])
        for i, k_ in enumerate(E.kem[1:], 1): koy(k_, H[:, :3, :3] @ Q[:, i], uygula(H[:, :3, :3], T[:, i]) + H[:, :3, 3])
        # burulma kemikleri
        koy('lowerarm_twist_' + q, R2 @ eks(e2, t), B + (bil - B) * .5); koy('lowerarm_orta_' + q, R2 @ eks(e2, t / 2), B + (bil - B) * .5); koy('upperarm_twist_' + q, R1, A); s.bur = t; s.fi = fi; return u / (l1 + l2)
    def kolDirsek(s, q, H, Q, ev, omuz, lim=36., tlim=48.):
        """dirsek görünmez, ön kol görünür: ön kol evden (ev noktası) gelir ama bilek en çok lim kadar bükülür; fazla burulmayı üst kolun dönmesi karşılar"""
        I, E, F = s.I, s.E[q], s.F; H = np.broadcast_to(H, (F, 4, 4)); y = E.y; a, b, c = y['upperarm_' + q], y['lowerarm_' + q], y['hand_' + q]; l1, l2 = np.linalg.norm(b - a), np.linalg.norm(c - b); bil = uygula(H[:, :3, :3], E.p0[0]) + H[:, :3, 3]; j = E.no['middle_01_' + q]; el = birim(uygula(H[:, :3, :3], E.p0[j] - E.p0[0])); f0 = -el; f1 = birim(np.broadcast_to(np.asarray(ev, float), (F, 3)) - bil); ac_ = np.arccos(np.clip((f0 * f1).sum(1), -1, 1)); ya = lim * D2 * np.tanh(ac_ / (lim * D2)); ek_ = np.cross(f0, f1); ek_ = ek_ / np.maximum(np.linalg.norm(ek_, axis=1, keepdims=True), 1e-9); f = np.stack([eks(ek_[i], ya[i]) @ f0[i] for i in range(F)]); d = bil + f * l2; g = birim(np.broadcast_to(np.asarray(omuz, float), (F, 3)) - d)
        def coz(g): o = d + g * l1 * .999; e = birim(bil - o); k = d - o; k = birim(k - e * (k * e).sum(1, keepdims=True)); u = s.kol(q, H, Q, o, k, esneme=1.0, sinir=0.); return u
        coz(g); t = s.bur.copy(); he = tlim * D2 * np.tanh(t / (tlim * D2)); don = lambda i_: np.stack([eks(f[i], i_[i]) @ g[i] for i in range(F)]); coz(don(t - he)); t2 = s.bur.copy()
        if np.abs(t2 - he).max() > .15: coz(don(he - t))
        s.bilek = np.degrees(ya); return s.bur
_E = {}
def elNesne(I, q):
    if q not in _E: _E[q] = El(I, q)
    return _E[q]
def gecis(t, T):
    """T: [(zaman, H, Q, [eğri])]: tutuşlar arası yumuşak geçiş; H yer + dördey, Q parmaklar"""
    from scipy.interpolate import PchipInterpolator, CubicSpline
    z = np.array([a[0] for a in T], float); H = np.array([a[1] for a in T]); Q = np.array([a[2] for a in T]); t = np.clip(t, z[0], z[-1]); P = PchipInterpolator(z, H[:, :3, 3])(t); i = np.clip(np.searchsorted(z, t, 'right') - 1, 0, len(z) - 2); w = (t - z[i]) / (z[i + 1] - z[i]); w = w * w * (3 - 2 * w); q = matq(H[:, :3, :3]); O = np.zeros((len(t), 4, 4)); O[:, 3, 3] = 1; O[:, :3, 3] = P; O[:, :3, :3] = qmat(slerp(q[i], q[i + 1], w)); qp = matq(Q); return O, qmat(slerp(qp[i], qp[i + 1], np.repeat(w[:, None], 16, 1)))
def yol(t, K):
    """K: [(zaman, değer...)] -> yumuşak ara değer (düz tutulan aralıklarda taşma yok)"""
    from scipy.interpolate import PchipInterpolator; K = np.array(K, float); return PchipInterpolator(K[:, 0], K[:, 1:])(np.clip(t, K[0, 0], K[-1, 0]))
def cerceve(yer, aci):
    """yer (F,3), aci (F,3) derece: (sola dönüş, burun yukarı, sola yatış) -> silah matrisleri"""
    yer, aci = np.broadcast_arrays(np.asarray(yer, float), np.asarray(aci, float)); yer, aci = np.atleast_2d(yer), np.atleast_2d(aci); M = np.zeros((len(yer), 4, 4)); M[:, 3, 3] = 1; M[:, :3, 3] = yer; M[:, :3, :3] = Rz(aci[:, 0]) @ Rx(-aci[:, 1]) @ Ry(aci[:, 2]); return M
class Bak:
    """yazılımla hızlı önizleme: göz kamerası ya da dışarıdan"""
    def __init__(s, ad, kim='savunan'): s.S = SilahOrgu(ad); s.g = ElGoster(Iskelet(), kim); s.I = s.g.I
    def ciz(s, P, f, **k):
        from oynat import _lbs; L = []
        for q in 'lr': d = s.g.f; p, n = _lbs(d[q + '_p'].astype(float), d[q + '_n'].astype(float), d[q + '_k'].astype(np.int64), d[q + '_w'].astype(float), P.G[f] @ s.I.T); L.append((p, n, s.g.r[q], d[q + '_f']))
        L += s.S.ciz(P.W[f], {a.split('/')[-1]: x[f] for a, x in P.ek.items()}); a = dict(aci=180, hedef=(0, -1, 0), uz=1., w=800, h=450, mm=35.3, yuk=0, zemin=False); a.update(k); return kare(L, **a)
