# Güvercin: yürüyen ve uçan hali tek örgüde. Her parça (s, t) ızgarasıdır, dokusu da aynı ızgarada boyanır.
# UV2.x = parça no + ağırlık, UV2.y ikinci ağırlık: pozu gölgelendirici verir (golge/guvercin.gdshader)
# parça: 0 gövde ve baş (ağırlık baş), 1 kapalı kanat, 2 açık kanat (ağırlık kanat boyu), 3 kuyruk, 4 bacak (ağırlık kalçadan ayağa)
import bpy, sys
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator, CubicSpline
from doku import yum, srgb, srgbYaz
import oyuna
W = 1024; R = np.zeros((W, W, 4), np.float32); O = np.zeros((W, W, 3), np.float32); H = np.zeros((W, W), np.float32); NM = np.zeros((W, W, 3), np.float32); NM[:] = (.5, .5, 1); S = []; Z0 = -.022
rs = np.random.default_rng(5)
def Y(f, z, l=0.): f, z, l = np.broadcast_arrays(np.float64(f), z, l); return np.stack([l, -f, z + Z0], -1)
def renk(h): return srgb(h)
def kar(a, b, t): return a * (1 - t[..., None]) + b * t[..., None]
def gur(h, w, boy, tohum, kat=3):
    r = np.random.default_rng(tohum); a = np.zeros((h, w), np.float32); g = 1.
    for i in range(kat): n = max(2, int(max(h, w) / boy * 2 ** i)); a += g * cv2.resize(r.standard_normal((max(2, n * h // max(h, w)) + 2, max(2, n * w // max(h, w)) + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); g *= .5
    return a / 1.6
def pul(x, y, en, boy):
    """kiremit gibi dizilen tüyler: x boyunca (uca doğru), y enine, metre. Dönen: kenara uzaklık 0..1, sap çizgisi 0..1, tüy no"""
    kd = np.full(x.shape, -1, np.float32); sp = np.zeros(x.shape, np.float32); no = np.zeros(x.shape, np.float32); r0 = np.floor(x / boy)
    for k in (1, 0, -1): # alttaki sıradan üste: baştaki sıra arkadakinin üstüne biner
        r = r0 + k; q = np.floor(y / en + .5 * (r % 2)); cx = r * boy - boy * .55; cy = (q + .5 - .5 * (r % 2)) * en; u = (x - cx) / (boy * 1.75); v = (y - cy) / (en * .56); d = 1 - np.sqrt(np.clip(u, 0, None) ** 2 + v ** 2); ic = (d > 0) & (u > -.2)
        kd[ic] = d[ic]; sp[ic] = np.exp(-(v[ic] / .07) ** 2); no[ic] = (r * 7.3 + q * 3.1)[ic]
    return np.clip(kd, 0, 1), sp, no
def izgara(ad, P, px, kose, par, w1, w2=None, dis=None, boya=None, olcu=None):
    """P: (n, m, 3) noktalar; px: dokuda (x, y, en, boy); s yatay, t dikey. kose: normal hesabı için kapalı mı (t yönünde)"""
    n, m = P.shape[:2]; ds = np.gradient(P, axis=0); dt = np.gradient(P, axis=1)
    if kose: dt[:, 0] = dt[:, -1] = (P[:, 1] - P[:, -2]) / 2
    N = np.cross(ds, dt); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-12
    if dis is not None and (N * (P - dis)).sum() < 0: N = -N; ters = True
    else: ters = False
    T = ds / (np.linalg.norm(ds, axis=2, keepdims=True) + 1e-12); T -= N * (T * N).sum(2, keepdims=True); T /= np.linalg.norm(T, axis=2, keepdims=True) + 1e-12
    s, t = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing='ij'); x, y, en, by = px; uv = np.stack([(x + 1.5 + s * (en - 3)) / W, (y + 1.5 + t * (by - 3)) / W], -1)
    # t yönü dokuda aşağı: teğet işareti = (N x T) . dP/dt
    im = np.sign((np.cross(N, T) * dt).sum(2)); im[im == 0] = 1; i = np.arange(n * m).reshape(n, m); a, b, c, d = i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]; F = np.concatenate([np.stack([a, b, c], -1).reshape(-1, 3), np.stack([a, c, d], -1).reshape(-1, 3)])
    if ters: F = F[:, ::-1]
    p = P.reshape(-1, 3); e1, e2 = p[F[:, 1]] - p[F[:, 0]], p[F[:, 2]] - p[F[:, 0]]; F = F[np.linalg.norm(np.cross(e1, e2), axis=1) > 1e-11]
    w1 = np.broadcast_to(np.float64(w1), (n, m)); w2 = np.broadcast_to(np.float64(0 if w2 is None else w2), (n, m)); S.append(dict(p=p, n=N.reshape(-1, 3), t=np.c_[T.reshape(-1, 3), -im.reshape(-1)], uv=uv.reshape(-1, 2), u2=np.c_[par + np.clip(w1, 0, .98).reshape(-1), w2.reshape(-1)], f=F))
    if boya:
        g, h = int(en), int(by); ss, tt = np.meshgrid(np.linspace(0, 1, g), np.linspace(0, 1, h)); Lx, Ly = olcu; r, o, yk = boya(ss, tt, ss * Lx, tt * Ly); R[y:y + h, x:x + g] = r; O[y:y + h, x:x + g] = o; gx = cv2.Sobel(yk.astype(np.float32), cv2.CV_32F, 1, 0) / 8 * g / Lx; gy = cv2.Sobel(yk.astype(np.float32), cv2.CV_32F, 0, 1) / 8 * h / Ly; q = np.dstack([-gx, gy, np.ones_like(gx)]); NM[y:y + h, x:x + g] = q / np.linalg.norm(q, axis=2, keepdims=True) * .5 + .5
def ver(c, p, ao=1., m=0., irid=0.): h = c.shape[:2]; return np.dstack([c, np.broadcast_to(np.float32(irid), h)]), np.dstack([np.broadcast_to(np.float32(ao), h), np.broadcast_to(np.float32(p), h), np.broadcast_to(np.float32(m), h)])

# --- gövde, boyun, baş ---
G = np.array([[-.085, .105, .012, .016], [-.062, .113, .027, .030], [-.032, .1225, .0395, .0405], [0, .1305, .0475, .0470], [.028, .1415, .0460, .0450], [.049, .158, .0375, .0370], [.060, .1755, .0275, .0275], [.0645, .191, .0205, .0205], [.0675, .2035, .0172, .0170], [.0730, .2135, .0166, .0160], [.0815, .2185, .0157, .0148], [.0900, .2178, .0126, .0114], [.0965, .2150, .0072, .0066], [.0990, .2137, .0015, .0015]])
uz = np.r_[0, np.cumsum(np.hypot(*np.diff(G[:, :2], axis=0).T))]; L = uz[-1]; fz = CubicSpline(uz, G[:, :2]); rr = PchipInterpolator(uz, G[:, 2:]); s = np.unique(np.r_[np.linspace(0, .62, 17), np.linspace(.62, 1, 19)]) * L; t = np.linspace(-np.pi, np.pi, 25)
c = fz(s); d = fz(s, 1); d /= np.linalg.norm(d, axis=1, keepdims=True); nv = np.c_[-d[:, 1], d[:, 0]]; r = rr(s); r[0] = r[-1] = 1e-4
cs, sn = np.cos(t), np.sin(t); alt = np.where(cs < 0, 1.03, .97); f = c[:, :1] + nv[:, :1] * r[:, :1] * cs * alt; z = c[:, 1:] + nv[:, 1:] * r[:, :1] * cs * alt; P = Y(f, z, r[:, 1:] * sn * (1 - .10 * np.clip(cs, 0, 1) ** 2)); orta = Y(c[:, 0], c[:, 1])[:, None]
s0 = float(np.interp(.049, G[:, 0], uz)); s1 = float(np.interp(.0730, G[:, 0], uz)); BOYUN = fz(s0 + .004)
def govde(ss, tt, x, y):
    a = np.abs(tt - .5) * 2; q = ss * L; g = gur(*ss.shape, 60, 1); sirt = yum(.62, .25, a); c = kar(renk('8b949f'), renk('9ca5b0'), sirt); c = kar(c, renk('d6dadd'), yum(.24, .15, ss) * yum(.7, .3, a) * yum(.02, .06, ss)); go = yum(s0 - .050, s0 - .012, q); c = kar(c, renk('5f6976'), go * yum(.25, .7, a)); c = kar(c, renk('707985'), go * yum(.7, .25, a) * .7)
    by = yum(s0 - .016, s0 + .010, q); c = kar(c, renk('3e4a50'), by); bs = yum(s1 - .012, s1 + .002, q); c = kar(c, renk('56616e'), bs); ir = by * (1 - bs); e = np.exp(-(((q - np.interp(.0838, G[:, 0], uz)) / .0052) ** 2 + ((a - .47) / .16) ** 2) ** 2); c = kar(c, renk('8d9299'), e * .75) # göz çevresi
    en = .0060 + .012 * (1 - bs) * (1 - by * .5); kd, sp, no = pul(-q + 1., (tt - .5) * .22, .0125, .0095); tuy = (1 - by * .7) * (1 - bs); c = c * (1 + .055 * g + .10 * tuy * (yum(.02, .32, kd) - .8) + .05 * tuy * sp)[..., None]; ince = gur(*ss.shape, 9, 2, 2); c = c * (1 + .05 * ince)[..., None]
    yk = tuy * .0006 * yum(0, .5, kd) + .00012 * ince; return *ver(c, .78 - .30 * ir, 1 - .25 * yum(.55, 1, a) * (1 - go), 0, ir), yk
izgara('govde', P, (0, 0, 1024, 420), True, 0, np.clip((s - s0) / (s1 - s0), 0, 1)[:, None], None, orta, govde, (L, .27))
# --- gaga ve burun ---
g = np.array([[.0945, .2150, .0060, .0052], [.0985, .2140, .0052, .0045], [.1035, .2125, .0038, .0031], [.1090, .2108, .0028, .0021], [.1130, .2088, .0017, .0012], [.1146, .2070, .0002, .0002]]); q = np.linspace(0, 1, 6); t9 = np.linspace(-np.pi, np.pi, 11)
P = Y(g[:, :1] + .15 * g[:, 2:3] * np.cos(t9), g[:, 1:2] + g[:, 2:3] * np.cos(t9), g[:, 3:4] * np.sin(t9))
def gaga(ss, tt, x, y): a = np.abs(tt - .5) * 2; c = kar(renk('34373d'), renk('55585c'), yum(.5, 1., ss)); c = kar(c, renk('16171a'), np.exp(-((a - .52) / .04) ** 2) * yum(1., .9, ss)); return *ver(c * (1 + .06 * gur(*ss.shape, 20, 3))[..., None], .38), np.zeros_like(ss)
izgara('gaga', P, (0, 424, 128, 64), True, 0, .98, None, Y(g[:, 0], g[:, 1])[:, None], gaga, (.02, .02))
def yumru(ad, m, yari, px, par, w, boya, n=9, k=11): a = np.linspace(0, np.pi, n)[:, None]; b = np.linspace(-np.pi, np.pi, k)[None]; f, z, l = m; P = Y(f + yari[0] * np.sin(a) * np.cos(b), z + yari[1] * np.sin(a) * np.sin(b), l + yari[2] * np.cos(a) * np.ones_like(b)); izgara(ad, P, px, True, par, w, None, Y(f, z, l), boya, (.01, .01))
def cere(ss, tt, x, y): return *ver(np.broadcast_to(renk('dcd6cd'), ss.shape + (3,)) * (1 + .08 * gur(*ss.shape, 16, 4))[..., None], .8), np.zeros_like(ss)
def goz(ss, tt, x, y): c = np.broadcast_to(renk('0a0808'), ss.shape + (3,)); return *ver(kar(kar(c, renk('d8661c'), yum(.17, .20, ss)), renk('2a2220'), yum(.40, .46, ss)), .08), np.zeros_like(ss)
for sg in (1, -1): yumru('cere', (.0988, .2175, .0019 * sg), (.0040, .0021, .0024), (132, 424, 32, 32), 0, .98, cere if sg > 0 else None, 7, 9); yumru('goz', (.0838, .2207, .0128 * sg), (.0041, .0041, .0027 * sg), (168, 424, 64, 64), 0, .98, goz if sg > 0 else None)
# --- kapalı kanatlar ---
K = np.array([[0, .052, .161, .0340, .008, .0030, 20], [.10, .040, .156, .0425, .0205, .0056, 24], [.25, .018, .1475, .0490, .0300, .0070, 27], [.42, -.012, .1350, .0490, .0318, .0070, 30], [.60, -.045, .1210, .0410, .0260, .0058, 34], [.76, -.077, .1080, .0275, .0165, .0044, 40], [.90, -.106, .0975, .0160, .0085, .0030, 46], [1, -.127, .0895, .0085, .0012, .0008, 50]]); ki = PchipInterpolator(K[:, 0], K[:, 1:]); s = np.linspace(0, 1, 23); k = ki(s); t = np.linspace(-np.pi, np.pi, 17); d = np.gradient(k[:, :2], axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); nv = np.c_[d[:, 1], -d[:, 0]]; aa = np.radians(k[:, 5:6])
def kanat(ss, tt, x, y): # t: 0 ve 1 iç yüz, .5 dış yüzün ortası; üst kenar .25 .. alt kenar .75
    u = np.clip((tt - .25) * 2, 0, 1); dis = (tt > .24) & (tt < .76); hh = np.interp(ss, K[:, 0], K[:, 4]); m = (u - .5) * 2 * hh; q = ss * .205; g = gur(*ss.shape, 50, 6); c = np.broadcast_to(renk('a7afb9'), ss.shape + (3,)).copy(); kd, sp, no = pul(q, m, .0135, .0105); uc = yum(.50, .60, ss + .10 * (u - .5)); boyuna = np.abs(((u + .15 * ss) * 9.0) % 1 - .5) * 2
    c = c * (1 + (1 - uc) * (.16 * (yum(.0, .30, kd) - .85) + .05 * sp + .05 * np.sin(no * 5.1)))[..., None]
    c = kar(c, renk('8f98a3'), uc * .7)
    for yer, kal in ((.45, .021), (.585, .026)): c = kar(c, renk('23262c'), np.exp(-((ss - yer - .10 * (u - .5) - .004 * np.sin(m * 700)) / kal) ** 4) * yum(.03, .12, u))
    uz = yum(.66, .78, ss + .12 * (u - .5)); c = kar(c, renk('3a3f47'), uz); c = c * (1 - uc * .55 * yum(.72, 1., boyuna) + .08 * g)[..., None]; c = np.where(dis[..., None], c, renk('7b838d'))
    return *ver(c, .74 - .10 * uz, .75 + .25 * yum(.0, .2, u) * yum(1, .8, u)), np.where(dis, (1 - uc) * .0007 * yum(0, .5, kd) + uc * .0007 * yum(1., .5, boyuna), 0)
for sg in (1, -1):
    a = k[:, 3:4] * np.cos(t); b = k[:, 4:5] * np.sin(t); kiv = -9.5 * a ** 2; yuk = a * np.cos(aa) + (b + kiv) * np.sin(aa); yan = -a * np.sin(aa) + (b + kiv) * np.cos(aa); tt_ = np.roll(np.arange(16), 0)
    # t = -pi alt kenar .. : dokuda .25 üst kenar olacak biçimde çevrilir
    P = Y(k[:, :1] + nv[:, :1] * yuk, k[:, 1:2] + nv[:, 1:] * yuk, (k[:, 2:3] + yan) * sg); P = np.concatenate([P[:, 4:-1], P[:, :5]], 1) if False else P; ort = Y(k[:, 0], k[:, 1], k[:, 2] * sg)[:, None]; j = np.r_[np.arange(4, 17), np.arange(1, 5)][::-1]; izgara('kanat', P[:, j], (0, 492, 512, 256), True, 1, 0, None, ort, kanat if sg > 0 else None, (.205, .13))
# --- kuyruk ---
K2 = np.array([[0, -.066, .1095, .014, .0120], [.2, -.088, .1025, .0180, .0070], [.5, -.118, .0935, .0205, .0030], [.85, -.152, .0835, .0225, .0016], [.96, -.163, .0800, .0215, .0012], [1, -.1665, .0790, .0150, .0006]]); ki = PchipInterpolator(K2[:, 0], K2[:, 1:]); s = np.linspace(0, 1, 11); k = ki(s); t = np.linspace(-np.pi, np.pi, 17)
def kuyruk(ss, tt, x, y): # .25 .. .75 üst yüz
    u = np.clip((tt - .25) * 2, 0, 1); us = (tt > .24) & (tt < .76); c = kar(renk('99a1ab'), renk('7e8791'), yum(.1, .6, ss)); c = kar(c, renk('2a2e34'), yum(.70, .75, ss)); c = kar(c, renk('5b626b'), yum(.95, .98, ss)); tuy = np.abs((u * 8) % 1 - .5) * 2; c = kar(c, renk('dfe2e4'), yum(.06, .0, np.minimum(u, 1 - u)) * yum(.72, .68, ss)); c = c * (1 - .45 * yum(.75, 1, tuy) * yum(.1, .3, ss) + .06 * gur(*ss.shape, 40, 7))[..., None]; c = np.where(us[..., None], c, c * .8); return *ver(c, .72), .0005 * yum(1, .5, tuy)
x = -np.sign(np.cos(t + np.pi / 2)) * 0 + np.sin(t); P = Y(k[:, :1] * np.ones_like(t), k[:, 1:2] + k[:, 3:4] * np.cos(t) - 7. * (k[:, 2:3] * x) ** 2, k[:, 2:3] * x); izgara('kuyruk', P, (516, 492, 256, 200), True, 3, (s * .98)[:, None], None, Y(k[:, 0], k[:, 1])[:, None], kuyruk, (.105, .09))
# --- bacaklar ---
def boru(ad, N, r, px, par, w, boya, n=9):
    N = np.array(N); T = np.gradient(N, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); yan = np.where(np.abs(T[:, 2:]) < .8, [[0, 0, 1.]], [[0, 1., 0]]); A = np.cross(T, yan); A /= np.linalg.norm(A, axis=1, keepdims=True); B = np.cross(T, A); t = np.linspace(-np.pi, np.pi, n); r = np.array(r)[:, None, None]; P = N[:, None] + r * (A[:, None] * np.cos(t)[None, :, None] + B[:, None] * np.sin(t)[None, :, None]); izgara(ad, P, px, True, par, w, None, N[:, None], boya, (.05, .02))
def but(ss, tt, x, y): c = kar(renk('8b949f'), renk('c04a40'), yum(.52, .60, ss)); return *ver(c * (1 + .10 * gur(*ss.shape, 14, 8) - .18 * yum(.6, 1., np.sin(ss * 190) * yum(.6, .65, ss)))[..., None], .6), np.zeros_like(ss)
def parmak(ss, tt, x, y): c = kar(renk('b8443b'), renk('26201f'), yum(.80, .86, ss)); return *ver(c * (1 + .10 * gur(*ss.shape, 14, 9) - .22 * yum(.5, 1, np.sin(ss * 120)) * yum(.8, .75, ss))[..., None], .55), np.zeros_like(ss)
for sg in (1, -1):
    N = [Y(-.004, .108, .017 * sg), Y(-.001, .092, .0195 * sg), Y(.000, .078, .0200 * sg), Y(-.004, .066, .0198 * sg), Y(-.0045, .060, .0197 * sg), Y(-.001, .043, .0195 * sg), Y(.002, .0285, .0195 * sg), Y(.004, .0245, .0195 * sg)]; z = [p[2] for p in N]; w = np.clip((.108 + Z0 - np.array(z)) / (.108 + Z0 - .0025), 0, .98)[:, None]; boru('bacak', N, [.004, .0145, .0125, .0075, .0036, .0027, .0029, .0014], (776, 492, 128, 48), 4, w, but if sg > 0 else None)
    for (f, l), b in (((.0285, .001), 1), ((.0215, .0150), 1), ((.0215, -.0125), 1), ((-.0150, -.004), .8)): u = np.linspace(0, 1, 6)[:, None]; N = np.array([Y(.003 + f * q, .0255 - .0010 * q + .0022 * np.sin(q * np.pi) - .0008 * q, (.0195 + l * q) * sg) for q in u[:, 0]]); boru('parmak', N, np.array([.0026, .0026, .0023, .0020, .0013, .0002]) * b, (776, 544, 96, 32), 4, .98, parmak if sg > 0 and f > .028 else None, 7)
# --- açık kanatlar: düz konumda (yukarı-aşağı çırpmayı gölgelendirici verir) ---
KL = .262; OM = np.array([.036, .1545, .020]) # omuz: ileri, yukarı, yan
le = PchipInterpolator([0, .18, .40, .62, .85, 1], [.018, .032, .046, .030, .002, -.030]); vt = PchipInterpolator([0, .2, .42, .65, .88, 1], [.070, .066, .060, .046, .026, .010])
def ust(ss, tt, x, y): # örtü tüyleri; t: 0 ön kenar .5 arka (üst yüz), .5 .. 1 alt yüz
    al = tt > .5; v = np.where(al, 1 - tt, tt) * 2; kd, sp, no = pul(v * .066, x, .0150, .0100); c = np.broadcast_to(renk('a7afb9'), ss.shape + (3,)).copy(); c = c * (1 + .16 * (yum(0, .3, kd) - .85) + .05 * np.sin(no * 4.7))[..., None]; c = kar(c, renk('5a626c'), yum(.62, .95, ss) * .8); c = kar(c, renk('23262c'), np.exp(-((v - .86) / .09) ** 4) * yum(.62, .45, ss) * ~al); c = np.where(al[..., None], renk('c9ced3') * (1 + .10 * (yum(0, .3, kd)[..., None] - .8)), c); return *ver(c, .74), .0006 * yum(0, .5, kd)
def tuyboya(koyu): # 0 ikincil (orta gri, koyu uç), 1 birincil (koyu)
    def b(ss, tt, x, y): a = np.abs(tt - .5) * 2; c = kar(renk('8f98a3') if not koyu else renk('6d757f'), renk('30343b'), yum(.55, .95, ss) if not koyu else yum(.15, .75, ss)); c = c * (1 + .05 * np.sin((x * 2600 + a * 9) * 1.) * yum(.1, .2, a) + .06 * gur(*ss.shape, 24, 11 + koyu))[..., None]; c = kar(c, renk('b9bec4'), np.exp(-(a / .05) ** 2) * .5); return *ver(c, .66), .0003 * np.exp(-(a / .10) ** 2)
    return b
ilk = [True, True]
for sg in (1, -1):
    s = np.linspace(0, 1, 15); v = np.linspace(0, 1, 6); v2 = np.r_[v, v[-2::-1]]; kal = np.r_[0, .0040, .0045, .0036, .0020, .0006, -.0004, -.0010, -.0014, -.0012, 0]; S_, V_ = s[:, None], v2[None]; incel = 1 - .75 * S_; f = OM[0] + le(s)[:, None] - vt(s)[:, None] * V_; z = OM[1] + kal[None] * incel * 1.5 - .010 * V_ ** 2 * incel + .006 * np.sin(S_ * np.pi) * (1 - V_); P = Y(f, z, (OM[2] + KL * .86 * S_) * sg); izgara('ortu', P, (516, 696, 400, 160), True, 2, (s * .86)[:, None], None, None, ust if sg > 0 else None, (.27, .13))
    if (S[-1]['n'][5 * 11 + 2][2] < 0): S[-1]['n'] *= -1; S[-1]['f'] = S[-1]['f'][:, ::-1]; S[-1]['t'][:, 3] *= -1
    for i in range(19):
        ik = i < 9; q = i / 8 if ik else (i - 9) / 9; sp = .05 + .37 * q if ik else .44 + .50 * q ** .9; ac = np.radians(-4 + 10 * q if ik else 8 + 74 * q ** 1.25); by = (.090 - .006 * q) if ik else .086 + .046 * np.sin(np.pi * min(q * .62 + .12, 1)); en = .0125 if ik else .0118 - .0030 * q; sv = float(le(sp)) - float(vt(sp)) * (.50 if ik else .45); u = np.linspace(0, 1, 6); gen = en * np.array([.75, 1., 1.05, 1., .78, .16]); T = np.array([-np.cos(ac), np.sin(ac)]); Nn = np.array([np.sin(ac), np.cos(ac)]); e = np.linspace(-1, 1, 3)
        f = OM[0] + sv + T[0] * by * u[:, None] + Nn[0] * gen[:, None] * e; l = OM[2] + KL * .86 * sp + T[1] * by * u[:, None] + Nn[1] * gen[:, None] * e; z = OM[1] - .001 - .0007 * (i % 3) - .010 * u[:, None] ** 2 * (1 - .5 * q) + .0016 * (1 - np.abs(e)) + .0014 * e; P = Y(f, z, l * sg); wy = np.clip((l - OM[2]) / KL, 0, 1) * .98; yol = (516 if ik else 720, 860, 200, 40); izgara('tuy', P, yol, False, 2, wy, None, None, tuyboya(0 if ik else 1) if ilk[0 if ik else 1] else None, (.09, .024)); ilk[0 if ik else 1] = False
        if S[-1]['n'][1][2] < 0: S[-1]['n'] *= -1; S[-1]['f'] = S[-1]['f'][:, ::-1]; S[-1]['t'][:, 3] *= -1
# --- birleştir, yaz ---
k = 0; D = {a: [] for a in ('p', 'n', 't', 'uv', 'u2', 'f')}
for q in S:
    for a in D: D[a].append(q[a] + (k if a == 'f' else 0))
    k += len(q['p'])
D = {a: np.concatenate(x) for a, x in D.items()}; C = oyuna.C; print('köşe', k, 'üçgen', len(D['f']))
al = D['p'][:, 2].min(); print('en alçak', al.round(4)); D['p'][:, 2] -= al
def cev(p): return C @ np.array([0, -p[0], p[1] + Z0 - al])
print('boyun', cev(BOYUN).round(4), 'omuz', cev(OM[:2]).round(4), OM[2], 'kalça', cev((-.004, .108)).round(4), 'boy', D['p'].min(0).round(3), D['p'].max(0).round(3))
oyuna.yaz('guvercin', dict(tur='orgu', yuzey=[dict(ad='g', doku='guvercin')]), dict(g_p=D['p'] @ C.T, g_n=D['n'] @ C.T, g_t=np.c_[D['t'][:, :3] @ C.T, D['t'][:, 3]], g_u=D['uv'], g_u2=D['u2'], g_f=D['f'][:, ::-1]))
bos = R[..., :3].sum(2) == 0; Rr = R.copy(); Rr[..., :3] = srgbYaz(R[..., :3] * .70)
def yazD(ad, a, nr=False): y = oyuna.OYUN + f'doku/{ad}.png'; a = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8); cv2.imwrite(y, cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA if a.shape[2] == 4 else cv2.COLOR_RGB2BGR)); oyuna.iceAyar(y, nr)
O[bos] = (1, .7, 0); yazD('guvercin_renk', Rr); yazD('guvercin_orm', O); yazD('guvercin_nor', NM, True); cv2.imwrite('/tmp/gv/doku.jpg', cv2.cvtColor((np.clip(Rr[..., :3], 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
