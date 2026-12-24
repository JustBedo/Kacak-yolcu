# Hızlı önizleme: kemik pozunu örgüye uygular, yazılımla çizer (Blender'sız, kare başına milisaniyeler)
import numpy as np, numba as nb, cv2, os
CIKTI = '/home/user/yeni/cikti/'
def birim(a): return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)
class Iskelet:
    def __init__(s, f=CIKTI + 'iskelet.npz'):
        q = np.load(f); s.ad = [str(k) for k in q['ad']]; s.no = {k: i for i, k in enumerate(s.ad)}; s.eb = q['ebeveyn']; s.M = q['M'].astype(np.float64); s.uc = q['uc'].astype(np.float64); s.T = np.linalg.inv(s.M); s.n = len(s.ad); s.sira = []
        g = [i for i in range(s.n) if s.eb[i] < 0]
        while g: i = g.pop(0); s.sira.append(i); g += [j for j in range(s.n) if s.eb[j] == i]
        s.L = np.array([s.M[i] if s.eb[i] < 0 else s.T[s.eb[i]] @ s.M[i] for i in range(s.n)])
class Karakter:
    def __init__(s, kim, onek=''):
        q = np.load(CIKTI + f'oyun_{kim}.npz'); P = []; k = 0
        for g in ('ust', 'alt', 'yelek'):
            uv = q[g + '_uv']; im = cv2.imread(CIKTI + onek + g + '_renk.png')[::-1, :, ::-1]; im = cv2.GaussianBlur(cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA), (0, 0), .7); r = im[np.clip((uv[:, 1] * 1024).astype(int), 0, 1023), np.clip((uv[:, 0] * 1024).astype(int), 0, 1023)].astype(np.float32) / 255
            P.append((q[g + '_p'], q[g + '_n'], r ** 2.2, q[g + '_k'], q[g + '_w'], q[g + '_f'] + k)); k += len(uv)
        s.p, s.n, s.r, s.k, s.w, s.f = [np.concatenate([a[i] for a in P]) for i in range(6)]; s.k = s.k.astype(np.int64)
    def poz(s, I, G):
        """G: (kemik,4,4) dünya matrisleri"""
        return _lbs(s.p.astype(np.float64), s.n.astype(np.float64), s.k, s.w.astype(np.float64), G @ I.T)
@nb.njit(fastmath=True, cache=True, parallel=True)
def _lbs(p, n, k, w, B):
    P = np.empty((len(p), 3), np.float32); N = np.empty((len(p), 3), np.float32)
    for i in nb.prange(len(p)):
        x = y = z = a = b = c = 0.
        for j in range(4):
            u = w[i, j]
            if u <= 0: continue
            M = B[k[i, j]]; px, py, pz = p[i]; nx, ny, nz = n[i]; x += u * (M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz + M[0, 3]); y += u * (M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz + M[1, 3]); z += u * (M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz + M[2, 3]); a += u * (M[0, 0] * nx + M[0, 1] * ny + M[0, 2] * nz); b += u * (M[1, 0] * nx + M[1, 1] * ny + M[1, 2] * nz); c += u * (M[2, 0] * nx + M[2, 1] * ny + M[2, 2] * nz)
        l = 1 / (np.sqrt(a * a + b * b + c * c) + 1e-9); P[i, 0], P[i, 1], P[i, 2], N[i, 0], N[i, 1], N[i, 2] = x, y, z, a * l, b * l, c * l
    return P, N
@nb.njit(fastmath=True, cache=True)
def _ciz(X, C, F, W, H, Z, I):
    for t in range(len(F)):
        a, b, c = F[t]; x0, y0, z0 = X[a]; x1, y1, z1 = X[b]; x2, y2, z2 = X[c]; al = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(al) < 1e-9 or z0 < .05 or z1 < .05 or z2 < .05: continue
        i0, i1 = max(0, int(np.floor(min(x0, x1, x2)))), min(W - 1, int(np.ceil(max(x0, x1, x2)))); j0, j1 = max(0, int(np.floor(min(y0, y1, y2)))), min(H - 1, int(np.ceil(max(y0, y1, y2))))
        for j in range(j0, j1 + 1):
            for i in range(i0, i1 + 1):
                u = ((x1 - i) * (y2 - j) - (x2 - i) * (y1 - j)) / al; v = ((x2 - i) * (y0 - j) - (x0 - i) * (y2 - j)) / al; w = 1 - u - v
                if u < -1e-4 or v < -1e-4 or w < -1e-4: continue
                z = u * z0 + v * z1 + w * z2
                if z < Z[j, i]:
                    Z[j, i] = z
                    for k in range(3): I[j, i, k] = u * C[a, k] + v * C[b, k] + w * C[c, k]
def bak(goz_, hedef):
    f = birim(np.asarray(hedef, float) - goz_); r = birim(np.cross(f, [0, 0, 1.])); u = np.cross(r, f); return np.stack([r, u, f]), np.asarray(goz_, float)
def kare(parcalar, aci=25, hedef=(0, 0, .9), uz=4.2, w=420, h=720, mm=70, yuk=.12, zemin=True, tekrar=2):
    """parcalar: [(P, N, renk, F)]. aci: 0 önden, 90 karakterin solundan"""
    W, H = w * tekrar, h * tekrar; t = np.radians(aci); R, g = bak(np.array(hedef, float) + uz * np.array([np.sin(t) * np.cos(yuk), -np.cos(t) * np.cos(yuk), np.sin(yuk)]), hedef); f = mm / 36 * H; Z = np.full((H, W), 1e9, np.float32); I = np.empty((H, W, 3), np.float32); I[:] = np.linspace(.36, .24, H)[:, None, None]
    if zemin:
        q = np.arange(-3, 3.01, .5); gp, gc, gf = [], [], []
        for i in range(12):
            for j in range(12): k = len(gp); gp += [(q[i], q[j], 0), (q[i + 1], q[j], 0), (q[i + 1], q[j + 1], 0), (q[i], q[j + 1], 0)]; gc += [[.20 + .05 * ((i + j) % 2)] * 3] * 4; gf += [(k, k + 1, k + 2), (k, k + 2, k + 3)]
        parcalar = [(np.array(gp, float), None, np.array(gc, float), np.array(gf))] + list(parcalar)
    L1, L2, L3 = birim(np.array([-.5, -.7, .8])), birim(np.array([.9, -.2, .35])), birim(np.array([.2, 1., .5]))
    for P, N, C, F in parcalar:
        q = (P - g) @ R.T; X = np.stack([W / 2 + q[:, 0] / q[:, 2] * f, H / 2 - q[:, 1] / q[:, 2] * f, q[:, 2]], 1); s = np.ones(len(P)) * .9 if N is None else .28 + .10 * N[:, 2] + .95 * np.clip(N @ L1, 0, 1) + .35 * np.clip(N @ L2, 0, 1) + .40 * np.clip(N @ L3, 0, 1); _ciz(X.astype(np.float64), (C * s[:, None]).astype(np.float64), np.asarray(F).astype(np.int64), W, H, Z, I)
    I = cv2.resize(I, (w, h), interpolation=cv2.INTER_AREA) if tekrar > 1 else I; return (np.clip(I * 1.25, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)
def tablo(kareler, yol, sutun=8, yazi=None):
    r = []
    for i in range(0, len(kareler), sutun): l = kareler[i:i + sutun]; l += [np.zeros_like(l[0])] * (sutun - len(l) if len(kareler) > sutun else 0); r.append(np.hstack(l))
    im = np.vstack(r)[..., ::-1].copy(); cv2.imwrite(yol, im, [cv2.IMWRITE_JPEG_QUALITY, 90]); return im.shape
