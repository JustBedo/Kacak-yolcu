# Yaprak dokusu: çınar, sarmaşık, begonvil ve ot kümeleri. Her yaprak ayrı çizilir, dallara dizilir; renk+saydamlık ve normal haritası
import sys, numpy as np, cv2
sys.path.insert(0, '/home/user/yeni/atolye')
from oyuna import iceAyar
OYUN = '/home/user/yeni/oyun/doku/'
LOB = dict(cinar=[(0, .80, .15), (.66, .68, .12), (-.66, .68, .12), (1.36, .44, .09), (-1.36, .44, .09)], sarmasik=[(0, .74, .19), (.75, .52, .16), (-.75, .52, .16), (1.5, .34, .13), (-1.5, .34, .13)], begonvil=[(0, .84, .27)], brakte=[(0, .82, .33)])
RENK = dict(cinar=((.110, .190, .034), (.34, .42, .13)), sarmasik=((.040, .092, .024), (.24, .33, .13)), begonvil=((.070, .140, .032), (.23, .31, .11)), brakte=((.56, .030, .21), (.78, .16, .40))) # (yaprak, damar) doğrusal renk
def lob(aci, uz, en, n=9, dis=1.16):
    """bir yaprak lobu: kökten uca sivrilen dişli kenar"""
    t = np.linspace(0, 1, n); g = en * np.sin(np.pi * np.clip(t * .92 + .08, 0, 1)) ** .8 * (1 - .15 * t); g[1:-1:2] *= dis; c, s = np.cos(aci), np.sin(aci); return np.r_[np.c_[t * uz, g], [[uz * 1.06, 0]], np.c_[t[::-1] * uz, -g[::-1]]] @ np.array([[c, s], [-s, c]])
def cizYaprak(tur, S=256):
    """yukarı bakan tek yaprak: saydamlıkla çarpılmış renk+saydamlık (S,S,4), normal (S,S,3); kökü (S/2, .88 S)"""
    W = S * 4; A = np.zeros((W, W), np.uint8); V = np.zeros((W, W), np.uint8); o = np.array([W / 2, W * .88]); C = lambda p: (np.c_[p[:, 0], -p[:, 1]] * W * .92 + o).astype(np.int32); up = np.pi / 2; dilim = tur in ('cinar', 'sarmasik')
    for a, u, e in LOB[tur]: cv2.fillPoly(A, [C(lob(up + a, u, e, 9, 1.22 if tur == 'cinar' else 1.05) if dilim else lob(up + a, u, e, 21, 1.02))], 255)
    if dilim: cv2.fillPoly(A, [C(np.array([[-.16, .12], [.16, .12], [.22, .34], [0, .44], [-.22, .34]]))], 255); A = cv2.morphologyEx(A, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (W // 12, W // 12)))
    for a, u, e in LOB[tur]:
        d = np.array([np.cos(up + a), np.sin(up + a)]); p = C(np.array([[0, .02], d * u * .96])); cv2.line(V, p[0].tolist(), p[1].tolist(), 255, W // 100, cv2.LINE_AA)
        for t in np.linspace(.22, .82, 5):
            for y in (-1, 1): f = up + a + y * .75; q = C(np.array([d * u * t, d * u * t + np.array([np.cos(f), np.sin(f)]) * e * (1.1 - t * .8)])); cv2.line(V, q[0].tolist(), q[1].tolist(), 130, W // 220, cv2.LINE_AA)
    sap = C(np.array([[0, .05], [.015, -.09]])); cv2.line(A, sap[0].tolist(), sap[1].tolist(), 255, W // 60, cv2.LINE_AA); k = lambda x: cv2.resize(x, (S, S), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; ds = np.clip(cv2.distanceTransform(A, cv2.DIST_L2, 5) / (W * .10), 0, 1); ds = cv2.resize(ds, (S, S), interpolation=cv2.INTER_AREA); a, v = k(A), k(V)
    H = cv2.GaussianBlur(np.sqrt(ds) * .5 - cv2.GaussianBlur(v, (0, 0), 1.2) * .35, (0, 0), 1.); N = np.dstack([-cv2.Sobel(H, cv2.CV_32F, 1, 0) * 1.6, cv2.Sobel(H, cv2.CV_32F, 0, 1) * 1.6, np.ones_like(H)]); N /= np.linalg.norm(N, axis=2, keepdims=True); R = RENK[tur]; v = v[..., None] * .6; return np.dstack([(np.array(R[0]) * (.80 + .32 * ds[..., None]) * (1 - v) + np.array(R[1]) * v) * a[..., None], a]).astype(np.float32), N.astype(np.float32)
def yapistir(T, N, spr, x, y, b, aci, egim=(0, 0), par=1., renk=(1, 1, 1)):
    """yaprağı (x,y) köküyle b boyunda, aci yönünde (0 yukarı) yapıştırır; altına hafif gölge düşürür"""
    s, n = spr; S = s.shape[0]; W = T.shape[0]; R = int(b * 1.25); x0, y0, x1, y1 = max(0, int(x) - R), max(0, int(y) - R), min(W, int(x) + R), min(W, int(y) + R)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    k = b / (S * .92); c, q = np.cos(aci), np.sin(aci); kx = 1 - abs(egim[0]) * .55; M = np.array([[c * kx, -q], [q * kx, c]]) * k; M = np.c_[M, np.array([x - x0, y - y0]) - M @ np.array([S / 2, S * .88])].astype(np.float32); bo = (x1 - x0, y1 - y0); r = cv2.warpAffine(s, M, bo, flags=cv2.INTER_AREA); m = cv2.warpAffine(n, M, bo, flags=cv2.INTER_LINEAR); a = r[..., 3:]; nn = np.dstack([m[..., 0] * c + m[..., 1] * q + egim[0], m[..., 1] * c - m[..., 0] * q + egim[1], np.maximum(m[..., 2], .2)]); nn /= np.linalg.norm(nn, axis=2, keepdims=True)
    t = T[y0:y1, x0:x1]; g = np.roll(cv2.GaussianBlur(a[..., 0], (0, 0), b * .04), int(b * .06), 0)[..., None]; t[..., :3] = t[..., :3] * (1 - g * .45) * (1 - a) + r[..., :3] * par * np.array(renk, np.float32); t[..., 3:] = np.maximum(t[..., 3:], a); N[y0:y1, x0:x1] = N[y0:y1, x0:x1] * (1 - a) + nn * a
KUME = dict(cinar=(6, 9, (112, 178), 4.6), sarmasik=(6, 12, (92, 150), 7.), begonvil=(6, 11, (80, 125), 5.)) # yan dal sayısı, dal başına yaprak, yaprak boyu (px), dal kalınlığı
def kume(tur, W=1024, tohum=1):
    r = np.random.default_rng(tohum); T = np.zeros((W, W, 4), np.float32); N = np.zeros((W, W, 3), np.float32); N[..., 2] = 1
    if tur == 'ot':
        K = 2; Z = W * K; A = np.zeros((Z, Z), np.uint8); I = np.zeros((Z, Z, 3), np.float32); yy = np.arange(Z, dtype=np.float32)[:, None]
        for i in range(150):
            x0 = Z * r.normal(.5, .15); h = Z * r.uniform(.22, .92); b = r.normal(0, .32); t = np.linspace(0, 1, 14); x = x0 + b * h * t ** 1.7 + (x0 - Z / 2) * t * .5; y = Z - h * (t - .12 * abs(b) * t ** 3); g = Z * r.uniform(.004, .009) * (1 - t) ** .7 + 1; p = np.r_[np.c_[x - g, y], np.c_[x + g, y][::-1]].astype(np.int32); a0, a1 = np.clip([p[:, 0].min(), p[:, 0].max() + 2], 0, Z)
            if a1 - a0 < 2: continue
            m = np.zeros((Z, a1 - a0), np.uint8); cv2.fillPoly(m, [p - [a0, 0]], 255); c = np.array([.115, .165, .038], np.float32) * r.uniform(.7, 1.3) + np.array([.20, .13, .03], np.float32) * r.random() ** 2; w = m > 0; u = np.broadcast_to(np.clip((Z - yy) / h, 0, 1), m.shape); I[:, a0:a1][w] = c * (.5 + .75 * u[w])[:, None]; A[:, a0:a1] |= m
        T[..., 3] = cv2.resize(A, (W, W), interpolation=cv2.INTER_AREA) / 255.; T[..., :3] = cv2.resize(I, (W, W), interpolation=cv2.INTER_AREA); return T, N
    spr = [cizYaprak(tur)]; br = cizYaprak('brakte') if tur == 'begonvil' else None; nd, ny, by, kal = KUME[tur]; tw = np.zeros((W, W), np.uint8); D = [] # ana dal alttan yukarı, yan dallar karta yayılır
    t = np.linspace(0, 1, 30); ana = np.c_[W * (.5 + .05 * np.sin(t * 3.4)), W * (1 - .84 * t)]; D.append(ana)
    for i in range(nd):
        for e in (-1, 1): j = int(3 + (i + .5 * (e > 0)) * 23 / nd); u = np.linspace(0, 1, 20); f = e * r.uniform(.85, 1.25) * (1 - .35 * i / nd); L = W * min(.45, .30 + .22 * np.sin(np.pi * (i + 1) / (nd + 1))); D.append(ana[j] + np.c_[np.sin(f) * L * u, -np.cos(f) * L * u - W * .05 * u * u])
    for i, d in enumerate(D): cv2.polylines(tw, [np.clip(d, [W * .06, W * .05], [W * .94, W]).astype(np.int32)], False, 255, int(kal * (2 if i == 0 else 1)), cv2.LINE_AA)
    a = tw.astype(np.float32)[..., None] / 255; T[..., :3] = np.array([.12, .085, .05]) * a; T[..., 3:] = a; J = []
    for d in D:
        for j in np.linspace(3, len(d) - 1, ny * (2 if len(d) == 30 else 1)).astype(int): J.append((d[j], d[j] - d[j - 1], j / (len(d) - 1)))
    J = [J[i] for i in np.argsort([-q[0][1] * .4 + r.uniform(0, W * .5) for q in J])]
    for (x, y), e, j in J:
        aci = np.arctan2(e[0], -e[1]) + (r.normal(0, .25) if j > .97 else r.choice([-1, 1]) * r.uniform(.35, 1.35)); b = r.uniform(*by); ux, uy = x + np.sin(aci) * b, y - np.cos(aci) * b
        if not (b * .42 < ux < W - b * .42 and b * .42 < uy < W - 4): aci = np.arctan2(W / 2 - x, y - W * .45 if y < W * .5 else 200) + r.normal(0, .5)
        w = r.random(); yapistir(T, N, spr[0], x, y, b, aci, tuple(r.uniform(-.45, .45, 2)), r.uniform(.70, 1.22) * (.78 + .30 * min(1, (W - y) / W * 1.4)), (1.45, 1.12, .9) if w > .88 else (.9, 1, .95))
    if br is not None:
        for i in range(78):
            d = D[r.integers(len(D))]; j = r.integers(len(d) // 3, len(d)); x, y = d[j] + r.normal(0, 34, 2); f0 = r.random() * 6.28; b = r.uniform(56, 84); par = r.uniform(.72, 1.2)
            if not (b < x < W - b and b < y < W - b): continue
            for q in range(3): yapistir(T, N, br, x, y, b, f0 + q * 2.09, (np.sin(f0 + q * 2.09) * .4, np.cos(f0 + q * 2.09) * .4), par * r.uniform(.9, 1.1))
            cv2.circle(T, (int(x), int(y)), 5, (.80, .76, .55, 1), -1, cv2.LINE_AA)
    return T, N
def yap():
    W = 1024; I = np.zeros((2 * W, 2 * W, 4), np.uint8); M = np.zeros((2 * W, 2 * W, 3), np.uint8)
    for i, t in enumerate(('cinar', 'sarmasik', 'begonvil', 'ot')):
        T, N = kume(t, W, 11 + i); y, x = i // 2 * W, i % 2 * W; a = T[..., 3]; w = (a > .5).astype(np.float32); c = T[..., :3] / np.maximum(a, .3)[..., None] if t == 'ot' else T[..., :3]; o = c * w[..., None]; dolu = w > 0 # saydam yerlere komşu renk taşar (kenarda koyu çizgi olmasın)
        for s in (2, 6, 18, 54): b = cv2.GaussianBlur(w, (0, 0), s); k = cv2.GaussianBlur(c * w[..., None], (0, 0), s) / np.maximum(b, 1e-4)[..., None]; bos = ~dolu & (b > .004); o[bos] = k[bos]; dolu |= bos
        o[~dolu] = c[a > .5].mean(0); o = np.where(o <= .0031308, o * 12.92, 1.055 * np.maximum(o, 1e-6) ** (1 / 2.4) - .055); I[y:y + W, x:x + W] = (np.clip(np.dstack([o[..., ::-1], a]), 0, 1) * 255).astype(np.uint8); N /= np.maximum(1e-6, np.linalg.norm(N, axis=2, keepdims=True)); M[y:y + W, x:x + W] = ((N[..., ::-1] * .5 + .5) * 255).astype(np.uint8); print(t, 'örtme %.2f' % a.mean())
    cv2.imwrite(OYUN + 'h_yaprak_renk.png', I); cv2.imwrite(OYUN + 'h_yaprak_nor.png', M); iceAyar(OYUN + 'h_yaprak_renk.png'); iceAyar(OYUN + 'h_yaprak_nor.png', True)
if __name__ == '__main__': yap()
