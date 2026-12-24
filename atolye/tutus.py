# Tutuş çözücü: elin silah yüzeyine gerçekten değerek kapanması. Eldivenin kendi köşeleri + silahın uzaklık alanı
from poz import *
import json, sys, time
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
PARMAK = ('thumb', 'index', 'middle', 'ring', 'pinky')
class SilahOrgu:
    def __init__(s, ad):
        q = np.load(CIKTI + f'silah_{ad}.npz'); s.ad = ad; s.g = {a[:-2]: (q[a[:-2] + '_p'].astype(float), q[a[:-2] + '_n'].astype(float), q[a], q[a[:-2] + '_u']) for a in q.files if a.endswith('_f')}; s.nokta = {a[6:]: q[a] for a in q.files if a.startswith('nokta_')}
        im = cv2.imread(CIKTI + f'w_{ad}_renk.png')[::-1, :, ::-1]; im = cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA); s.renk = {g: (im[np.clip((u[:, 1] * 1024).astype(int), 0, 1023), np.clip((u[:, 0] * 1024).astype(int), 0, 1023)].astype(np.float32) / 255) ** 2.2 for g, (_, _, _, u) in s.g.items()}
    def birles(s, gruplar=None):
        P, F, k = [], [], 0
        for g, (p, n, f, _) in s.g.items():
            if gruplar and g not in gruplar: continue
            P.append(p); F.append(f + k); k += len(p)
        return np.concatenate(P), np.concatenate(F)
    def ciz(s, W, ek={}): return [((p @ (ek.get(g, np.eye(4))[:3, :3]).T + ek.get(g, np.eye(4))[:3, 3]) @ W[:3, :3].T + W[:3, 3], (n @ ek.get(g, np.eye(4))[:3, :3].T) @ W[:3, :3].T, s.renk[g], f) for g, (p, n, f, _) in s.g.items()]
class Alan:
    """kutu içinde işaretli uzaklık (m), aralık d"""
    def __init__(s, p, f, a, b, d=.003):
        import trimesh; s.a, s.d = np.array(a, float), d; n = np.ceil((np.array(b) - s.a) / d).astype(int) + 1; X = np.stack(np.meshgrid(*[s.a[i] + np.arange(n[i]) * d for i in range(3)], indexing='ij'), -1).reshape(-1, 3); T = trimesh.Trimesh(p, f, process=False); m = ((p[f].min(1) < np.array(b) + .02) & (p[f].max(1) > s.a - .02)).all(1); t = p[f[m]]; al = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2; r = np.random.default_rng(1); k = np.minimum(np.ceil(al / (.0013 ** 2)).astype(int), 4000); i = np.repeat(np.arange(len(t)), k); u = r.random((len(i), 2)); q = u.sum(1) > 1; u[q] = 1 - u[q]; S = t[i, 0] + u[:, :1] * (t[i, 1] - t[i, 0]) + u[:, 1:] * (t[i, 2] - t[i, 0]); S = np.concatenate([S, t.reshape(-1, 3)]); D = cKDTree(S[r.permutation(len(S))[:len(S) // 40]]).query(X, workers=-1)[0]; q = D < .03; D[q] = cKDTree(S).query(X[q], workers=-1, distance_upper_bound=.036)[0]
        y = np.nonzero(D < .014)[0]; oy = np.zeros(len(y), int); T = trimesh.Trimesh(p, f[m], process=False); fn = T.face_normals
        for v in birim(np.array([[1, .013, .027], [-1, .021, .017], [.017, 1, .023], [.011, -1, .019], [.023, .014, 1], [.012, .026, -1.]])):
            hi, hr = T.ray.intersects_id(X[y], np.tile(v, (len(y), 1)), multiple_hits=False); oy[hr] += (fn[hi] @ v > 0)
        D[y[oy >= 4]] *= -1; s.D = D.reshape(n)
    def __call__(s, p): return map_coordinates(s.D, ((p - s.a) / s.d).T, order=1, mode='nearest')
class El:
    """tek elin eldiven köşeleri ve parmak kinematiği (el kemiği ekseninde)"""
    def __init__(s, I, q, kim='savunan', seyrek=6):
        s.I, s.q = I, q; m = 1 if q == 'l' else -1; s.m = m; y = {k: I.M[i][:3, 3] for k, i in I.no.items()}; s.y = y; u = birim(y['middle_01_' + q] - y['hand_' + q]); v = y['index_01_' + q] - y['pinky_01_' + q]; n = birim(np.cross(u, v)) * m; s.u, s.n = u, n; s.yan = np.cross(n, u) * 1.; s.yan *= np.sign(s.yan @ v) # yan: işaret parmağı tarafı
        s.kem = ['hand_' + q] + [f'{p}_0{j}_{q}' for p in PARMAK for j in (1, 2, 3)]; s.no = {k: i for i, k in enumerate(s.kem)}; s.R0 = np.array([I.M[I.no[k]][:3, :3] for k in s.kem]); s.p0 = np.array([y[k] for k in s.kem]); s.uc = np.array([I.uc[I.no[k]] for k in s.kem])
        f = np.load(CIKTI + f'fp_{kim}.npz'); p, N, k, w = f[q + '_p'].astype(float), f[q + '_n'].astype(float), f[q + '_k'].astype(int), f[q + '_w'].astype(float); har = np.full(I.n, -1); har[[I.no[a] for a in s.kem]] = np.arange(len(s.kem)); W = np.zeros((len(p), len(s.kem)))
        for j in range(4): a = har[k[:, j]]; g = a >= 0; np.add.at(W, (np.nonzero(g)[0], a[g]), w[g, j])
        t = W.sum(1) > .55; _, i = np.unique(np.round(p[t], 5), axis=0, return_index=True); t = np.nonzero(t)[0][i]; s.p, s.N, s.W = p[t], N[t], W[t] / W[t].sum(1, keepdims=True); r = np.random.default_rng(2).permutation(len(t))[::seyrek]; s.p, s.N, s.W = s.p[r], s.N[r], s.W[r]; s.ana = s.W.argmax(1); s.K = np.argsort(-s.W, 1)[:, :3]; s.w = np.take_along_axis(s.W, s.K, 1); s.w /= s.w.sum(1, keepdims=True)
        # parmak eksenleri: bükülme ve açılma
        s.eg = {}
        for p_ in PARMAK[1:]: d = birim(s.y[f'{p_}_02_{q}'] - s.y[f'{p_}_01_{q}']); s.eg[p_] = (birim(np.cross(d, n)), birim(n))
        d = birim(s.y['thumb_02_' + q] - s.y['thumb_01_' + q]); e1 = birim(np.cross(d, birim(n * .45 - s.yan * .90))); s.eg['thumb'] = (e1, birim(np.cross(e1, d)), d) # baş parmak: avucun önüne kapanma, yana açılma, kendi çevresinde
        s.pal = np.nonzero((s.ana == 0) & (s.N @ n > .55))[0]; s.ic = {}
        for i, a in enumerate(s.kem[1:], 1):
            q_ = np.nonzero(s.ana == i)[0]; c = s.p[q_]; ek = birim(s.uc[i] - s.p0[i]); nn = n if not a.startswith('thumb') else birim(n * .45 - s.yan * .90); nn = birim(nn - ek * (nn @ ek)); s.ic[a] = q_[(s.N[q_] @ nn) > .35]
    def yerel(s, A):
        """A: {parmak: (kök, orta, uç, yan[, burul])} derece -> her kemik için dinlenmeden dönme (el ekseninde) ve yer"""
        Q = np.zeros((16, 3, 3)); Q[0] = np.eye(3); T = np.zeros((16, 3)); T[0] = s.p0[0]
        for p in PARMAK:
            e = s.eg[p]; a = A[p]; t = 0; b = s.no[f'{p}_01_{s.q}']; T[b] = s.p0[b]; y = eks(e[1], a[3] * D2 * s.m); y = y @ eks(e[2], a[4] * D2 * s.m) if p == 'thumb' else y
            for j in range(3): t += a[j]; Q[b + j] = y @ eks(e[0], t * D2); 
            for j in (1, 2): T[b + j] = T[b + j - 1] + Q[b + j - 1] @ (s.p0[b + j] - s.p0[b + j - 1])
        return Q, T
    def nokta(s, H, Q, T):
        """H: el kemiğinin dinlenmeden dünyaya dönüşümü (4x4; dünya=silah ekseni)"""
        r = np.zeros_like(s.p)
        for j in range(3): k = s.K[:, j]; r += s.w[:, j, None] * (np.einsum('nij,nj->ni', Q[k], s.p - s.p0[k]) + T[k])
        return r @ H[:3, :3].T + H[:3, 3]
def isaret(E):
    """hedef vermek için el üzerindeki noktalar: başparmak-işaret arası, işaret ucu, başparmak ucu"""
    q = E.q; o = E.y['thumb_02_' + q] * .5 + E.y['index_01_' + q] * .5; ag = E.p[np.argmin(np.linalg.norm(E.p - o, axis=1) + .02 * (1 - E.N @ E.yan))]; r = dict(ara=('hand_' + q, ag))
    for ad, p, o_, nn in (('isaret', 'index_03_', .55, E.n), ('basp', 'thumb_03_', .5, birim(E.n * .45 - E.yan * .9)), ('orta', 'middle_03_', .5, E.n)): k = E.no[p + q]; c = E.p0[k] * (1 - o_) + E.uc[k] * o_; j = np.nonzero(E.ana == k)[0]; r[ad] = (p + q, E.p[j[np.argmin(np.linalg.norm(E.p[j] - c, axis=1) + .02 * (1 - E.N[j] @ nn))]])
    return r
def kabza(E, alan, eksen, tetik, arka, psi=25, yat=18, orta=None, yari=.019, sert=2.5, A0=None, uz=.070, d=None, hed=None, tur=2):
    """tabanca kabzası: eksen aşağı yön, tetik ve kabzanın üst arka noktası (silah ekseninde)"""
    m = E.m; ek = birim(np.array(eksen, float)); il = birim(np.cross(np.array([1., 0, 0]), ek)); il = il if il[1] < 0 else -il; X = np.array([-m, 0, 0.]); c, s = np.cos(psi * D2), np.sin(psi * D2); u = c * il - s * X; n = c * X + s * il; R = eks(n, 0.); t = birim(np.cross(n, u)); t = t if t[2] > 0 else -t; ty = np.radians(yat); u2 = np.cos(ty) * u + np.sin(ty) * t
    M = np.array(orta, float) - n * yari; H0 = elYeri(E, M, u2, n, (uz, .022)); A0 = A0 or dict(thumb=(30, 12, 20, 0, 0), index=(16, 36, 20, 0), middle=(52, 72, 43, 0), ring=(54, 74, 44, 0), pinky=(56, 74, 44, 0)); q = E.q; I_ = isaret(E)
    if tetik is not None: d = dict(avuc=1.2, **{k: .8 for k in E.kem[4:]}); d.update({'thumb_02_' + q: .4, 'thumb_03_' + q: .8, 'index_01_' + q: .15, 'index_02_' + q: .15, 'index_03_' + q: .3}); hed = [I_['isaret'] + (np.array(tetik, float), 1.6), I_['ara'] + (np.array(arka, float), .9)]
    else: d = d or dict(avuc=1.2, **{k: .8 for k in E.kem[2:]}); hed = hed or []
    return coz(E, alan, H0, A0, hedef=hed, degsin=d, sert=sert, tur=tur) + ((H0, A0),)
def kundak(E, alan, merkez, yari=.025, psi=50, yuv=22, uz=.074, A0=None, basp=None, sert=2.5):
    """el kundağını alttan tutma: psi parmakların namluya açısı, yuv avucun yana yatıklığı"""
    m = E.m; r = np.radians(yuv); n = np.array([-m * np.sin(r), 0, np.cos(r)]); yan = np.array([-m * np.cos(r), 0, -np.sin(r)]) * 1.; c, s = np.cos(psi * D2), np.sin(psi * D2); u = c * np.array([0, -1., 0]) + s * yan; M = np.array(merkez, float) - n * yari; H0 = elYeri(E, M, u, n, (uz, .022)); A0 = A0 or dict(thumb=(16, 6, 8, 12, 0), index=(34, 38, 22, 0), middle=(38, 42, 24, 0), ring=(40, 44, 25, 0), pinky=(42, 46, 26, 0)); q = E.q; d = dict(avuc=1.6, **{k: .8 for k in E.kem[4:]}); d.update({'thumb_02_' + q: .4, 'thumb_03_' + q: .8}); I_ = isaret(E); hed = [I_['basp'] + (np.array(basp, float), .5)] if basp is not None else []
    return coz(E, alan, H0, A0, hedef=hed, degsin=d, sert=sert) + ((H0, A0),)
SERBEST = dict(thumb=(4, 8, 6, 0, 0), index=(10, 16, 8, 0), middle=(14, 20, 12, 0), ring=(18, 24, 14, 0), pinky=(22, 26, 14, 0))
SINIR = dict(thumb=((-30, 50), (-10, 70), (-15, 75), (-35, 45), (-40, 40)), index=((-15, 85), (0, 100), (0, 65), (-9, 9)), middle=((-10, 90), (0, 100), (0, 65), (-6, 6)), ring=((-10, 90), (0, 100), (0, 65), (-7, 7)), pinky=((-10, 92), (0, 100), (0, 65), (-10, 10)))
def paketle(H, A): from scipy.spatial.transform import Rotation as R_; return np.concatenate([H[:3, 3] * 100, R_.from_matrix(H[:3, :3]).as_rotvec() * 5, np.concatenate([np.array(A[p], float) / 15 for p in PARMAK])])
def ac(x):
    from scipy.spatial.transform import Rotation as R_; H = np.eye(4); H[:3, 3] = x[:3] / 100; H[:3, :3] = R_.from_rotvec(x[3:6] / 5).as_matrix(); A = {}; k = 6
    for p in PARMAK: n = 5 if p == 'thumb' else 4; A[p] = tuple(x[k:k + n] * 15); k += n
    return H, A
def elYeri(E, avuc, u, n, uz=(.082, .024)):
    """avuç merkezi + parmak yönü + avuç yönü -> H (dinlenmeden silah eksenine)"""
    R = ikiEksen(np.array(u, float), np.array(n, float)) @ ikiEksen(E.u, E.n).T; H = np.eye(4); H[:3, :3] = R; H[:3, 3] = np.array(avuc, float) - R @ (E.p0[0] + E.u * uz[0] + E.n * uz[1]); return H
def coz(E, alan, H0, A0, hedef=(), degsin=None, kas=1., pay=.0002, tut_=1., sert=1., bas=.0012, ayri=True, tur=2):
    """hedef: [(kemik, dinlenme noktası, silah noktası, ağırlık)]; degsin: değmesi istenen kemikler {kemik: ağırlık} ('avuc' = avuç içi)"""
    degsin = degsin if degsin is not None else dict(avuc=1., **{k: .6 for k in E.kem[1:]}); x0 = paketle(H0, A0); L, U = [], []
    for p in PARMAK: [(L.append(a / 15), U.append(b / 15)) for a, b in SINIR[p]]
    lo = np.concatenate([x0[:3] - 6, x0[3:6] - 5, L]); hi = np.concatenate([x0[:3] + 6, x0[3:6] + 5, U]); kom = np.concatenate([np.full(3, .02 * tut_), np.full(3, .10 * tut_), np.concatenate([np.array([.45, .45, .45, .45, .45]) if p == 'thumb' else np.array([.10, .10, .06, .40]) for p in PARMAK]) * kas]); D = [(E.pal if k == 'avuc' else E.ic.get(k), w) for k, w in degsin.items()]; D = [(i, w) for i, w in D if i is not None and len(i) > 3]
    def art(x):
        H, A = ac(x); Q, T = E.yerel(A); P = E.nokta(H, Q, T); d = alan(P); g = np.minimum(d + bas * (E.N @ E.n > .3) - pay, 0) * 1000 * .16 * sert; r = [g]
        for i, w in D: q = np.sort(d[i]); k = max(3, len(i) // 5); r.append(np.clip(q[:k] - pay, 0, .05) * 1000 * .10 * w)
        for ke, p, y, w in hedef: k = E.no[ke]; r.append(((Q[k] @ (p - E.p0[k]) + T[k]) @ H[:3, :3].T + H[:3, 3] - y) * 1000 * .25 * w)
        a = [A[p] for p in PARMAK]; r.append([.05 * (A[p][2] - .62 * A[p][1]) for p in PARMAK[1:]]); r.append([.03 * (A[b][j] - A[a_][j]) for a_, b in (('middle', 'ring'), ('ring', 'pinky')) for j in (0, 1)]); r.append([.06 * (A[b][3] - A[a_][3]) for a_, b in (('index', 'middle'), ('middle', 'ring'), ('ring', 'pinky'))]); return np.concatenate([np.ravel(q) for q in r] + [(x - x0) * kom])
    x = np.clip(x0, lo + 1e-6, hi - 1e-6)
    for _ in range(tur): s = least_squares(art, x, bounds=(lo, hi), diff_step=2e-3, max_nfev=40, loss='soft_l1', f_scale=2.); x = np.clip(s.x, lo + 1e-6, hi - 1e-6)
    H, A = ac(x); Q, T = E.yerel(A); d = alan(E.nokta(H, Q, T)); return H, A, dict(batma=float(-d.min() * 1000), batan=float((d < -.0015).mean()), hata=float(s.cost))
def goreli(E, A):
    """parmak kemiklerinin ele göre (4x4) matrisleri: oyun iskeletine yazmak için"""
    Q, T = E.yerel(A); M0 = np.eye(4); M0[:3, :3] = E.R0[0]; M0[:3, 3] = E.p0[0]; r = np.zeros((16, 4, 4)); r[:, 3, 3] = 1; r[:, :3, :3] = Q @ E.R0; r[:, :3, 3] = T; return np.linalg.inv(M0) @ r
class ElGoster:
    """eli (kol dahil) verilen parmak açılarıyla çizer"""
    def __init__(s, I, kim='savunan'):
        s.I = I; s.f = np.load(CIKTI + f'fp_{kim}.npz'); im = cv2.imread(CIKTI + f'fp_{kim}_renk.png')[::-1, :, ::-1]; im = cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA); s.r = {}
        for q in 'lr': uv = s.f[q + '_uv']; s.r[q] = (im[np.clip((uv[:, 1] * 1024).astype(int), 0, 1023), np.clip((uv[:, 0] * 1024).astype(int), 0, 1023)].astype(np.float32) / 255) ** 2.2 * 2.2
    def ciz(s, E, H, A):
        from oynat import _lbs; q = E.q; I = s.I; G = np.tile(np.eye(4), (I.n, 1, 1)); M = I.M; Q, T = E.yerel(A)
        for i, k in enumerate(E.kem): X = np.eye(4); X[:3, :3] = H[:3, :3] @ Q[i] @ M[I.no[k]][:3, :3]; X[:3, 3] = H[:3, :3] @ T[i] + H[:3, 3]; G[I.no[k]] = X
        for k in ('lowerarm_', 'lowerarm_twist_', 'lowerarm_orta_', 'upperarm_', 'upperarm_twist_'): G[I.no[k + q]] = H @ M[I.no[k + q]]
        f = s.f; P, N = _lbs(f[q + '_p'].astype(float), f[q + '_n'].astype(float), f[q + '_k'].astype(np.int64), f[q + '_w'].astype(float), G @ I.T); return P, N, s.r[q], f[q + '_f']
