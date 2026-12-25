# Silah kaplamalarının desenleri: hepsi hesapla çizilir, dört yanından dikişsiz döşenir. rgb renk, a: 1 parlak metal / 0 mat boya (köz: ışıma)
# python kaplama.py [ad ...] -> oyun/doku/k_<ad>.png ; bak: hepsinin yan yana resmi /tmp/kaplama.jpg
import numpy as np, cv2, sys
W = 1024; YER = '/home/user/yeni/oyun/doku/'
def hx(s): return np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
def yum(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def gur(n, tohum, f0, f1, beta=1.): # dikişsiz gürültü, ortalama 0, sapma 1
    r = np.random.default_rng(tohum); F = np.fft.rfft2(r.standard_normal((n, n))); fy = np.fft.fftfreq(n, 1 / n)[:, None]; fx = np.fft.rfftfreq(n, 1 / n)[None]; f = np.hypot(fx, fy); g = np.where((f >= f0) & (f <= f1), 1 / np.maximum(f, 1) ** beta, 0); x = np.fft.irfft2(F * g, (n, n)); return ((x - x.mean()) / x.std()).astype(np.float32)
def kay(im, dx, dy): # dikişsiz kaydırma
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); p = 8; b = cv2.copyMakeBorder(im, p, p, p, p, cv2.BORDER_WRAP); return cv2.remap(b, (x + dx) % w + p, (y + dy) % h + p, cv2.INTER_LINEAR)
def yaz(ad, rgb, a): im = np.dstack([np.clip(rgb, 0, 1), np.clip(a, 0, 1)]); cv2.imwrite(YER + f'k_{ad}.png', (im[..., [2, 1, 0, 3]] * 255 + .5).astype(np.uint8)); print(ad, flush=True)
def kar(A, B, t): return A * (1 - t[..., None]) + B * t[..., None]
def yoron(n, adet, tohum): # dikişsiz hücreler: [en yakın, ikinci yakın, hücre no]
    r = np.random.default_rng(tohum); P = r.random((adet, 2)) * n; Q = np.concatenate([P + [i * n, j * n] for i in (-1, 0, 1) for j in (-1, 0, 1)]); no = np.tile(np.arange(adet), 9); from scipy.spatial import cKDTree; y, x = np.mgrid[0:n, 0:n]; d, i = cKDTree(Q).query(np.stack([x.ravel(), y.ravel()], 1).astype(np.float32), k=2, workers=-1); return d[:, 0].reshape(n, n), d[:, 1].reshape(n, n), no[i[:, 0]].reshape(n, n)
def cini(): # İznik çinisi: sekiz köşeli yıldız ve haç, içinde rozet ve lale
    n = 2 * W; P = n // 2; y, x = np.mgrid[0:n, 0:n].astype(np.float32); u, v = (x % P) - P / 2, (y % P) - P / 2; a = P / 2 / 2 ** .5; k1 = np.maximum(np.abs(u), np.abs(v)); k2 = (np.abs(u) + np.abs(v)) / 2 ** .5; yil = np.minimum(k1, k2) - a # yıldızın içi < 0
    C = dict(beyaz=hx('eee8d8'), kob=hx('14357e'), tur=hx('1e8f9c'), mer=hx('b9361f'), lac=hx('0c1838'), altin=hx('d8a53a'), acik=hx('5fc0c4')); I = np.ones((n, n, 3), np.float32) * C['tur']; r, th = np.hypot(u, v), np.arctan2(v, u)
    # haç: turkuaz zemin, ortada dört yapraklı kobalt çiçek ve beyaz noktalar
    U, V = ((x + P / 2) % P) - P / 2, ((y + P / 2) % P) - P / 2; R, T = np.hypot(U, V), np.arctan2(V, U); c4 = np.abs(np.cos(2 * T)) ; I = kar(I, C['kob'], yum(3, -3, R - a * .52 * (.30 + .70 * c4 ** 1.6))); I = kar(I, C['beyaz'], yum(3, -3, R - a * .34 * (.18 + .82 * c4 ** 2.2))); I = kar(I, C['mer'], yum(3, -3, R - a * .11)); c8 = np.abs(np.cos(2 * (T + np.pi / 4)))
    I = kar(I, C['acik'], yum(3, -3, np.abs(R - a * .30 * (.4 + .6 * c8 ** 3)) - 5) * (c8 > .5))
    for q in range(4): cx, cy = np.cos(q * np.pi / 2 + np.pi / 4) * a * .30, np.sin(q * np.pi / 2 + np.pi / 4) * a * .30; I = kar(I, C['beyaz'], yum(3, -3, np.hypot(U - cx, V - cy) - 13))
    # yıldız: beyaz zemin, kobalt ve mercan yapraklı rozet
    S = np.ones((n, n, 3), np.float32) * C['beyaz']; p8 = np.abs(np.cos(4 * th)); S = kar(S, C['tur'], yum(3, -3, np.abs(yil + a * .13) - 6)); y1 = .80 * a * (.42 + .58 * np.abs(np.cos(2 * th)) ** .9 * (np.abs(np.cos(2 * th)) > 0)); y2 = .74 * a * (.42 + .58 * np.abs(np.sin(2 * th)) ** .9)
    S = kar(S, C['kob'], yum(3, -3, r - y1)); S = kar(S, C['beyaz'], yum(3, -3, r - y1 * .80)); S = kar(S, C['tur'], yum(3, -3, r - y1 * .62)); S = kar(S, C['kob'], yum(3, -3, r - y2 * .92)); S = kar(S, C['mer'], yum(3, -3, r - y2 * .78)); S = kar(S, C['beyaz'], yum(3, -3, r - .36 * a * (.75 + .25 * p8))); S = kar(S, C['kob'], yum(3, -3, r - .29 * a * (.75 + .25 * p8))); S = kar(S, C['altin'], yum(3, -3, r - .12 * a))
    I = kar(I, S, yum(2, -2, yil)); kon = np.abs(yil); I = kar(I, C['altin'], yum(3, -3, kon - 11)); I = kar(I, C['lac'], yum(3, -3, np.abs(kon - 14) - 3.5)); g = gur(n, 1, 2, 60, 1.); I *= (1 + .05 * g)[..., None]; d1, d2, _ = yoron(W, 700, 3); cat = cv2.resize(yum(1.6, .2, d2 - d1).astype(np.float32), (n, n)); I *= (1 - .16 * cat)[..., None]
    I = cv2.resize(I, (W, W), interpolation=cv2.INTER_AREA); al = cv2.resize(yum(3, -3, kon - 11).astype(np.float32), (W, W), interpolation=cv2.INTER_AREA); yaz('cini', I, al)
KM = ['...............k', '..............kk', '.............kkr', '............kkrr', '...........kkrrr', '..........kkrrro', '.....kkk.kkrrroo', '....kkrkkkrrroon', '....krrrkrrroonn', '....kkkrrrroonnn', '......krrroonncc', '.kkkkkkrroonnccn', 'kkccccrroonnccnn', 'kccrrrroonnccnno', 'kcrrrroonnccnnoo', 'kcrkroonnccnnoor']
def kilim(): # dokuma: basamaklı baklavalar, kancalar
    R = {'.': '7e1a17', 'k': '1b1512', 'r': 'a9331f', 'o': 'c98c2e', 'n': '1c2b52', 'c': 'e4d5b2', 'y': '2f5548'}; q = np.array([[c for c in s] for s in KM]); t = np.concatenate([q, q[:, ::-1]], 1); t = np.concatenate([t, t[::-1]], 0); T = np.zeros((64, 64), '<U1'); T[:32, :32] = t; T[32:, 32:] = t; d = {'r': 'n', 'n': 'r', 'o': 'y', 'c': 'c', 'k': 'k', '.': '.'}; t2 = np.vectorize(d.get)(t); T[:32, 32:] = t2; T[32:, :32] = t2
    for i in range(4): # kırmızı alanların ortasında göz motifi
        for j in range(4):
            if (i + j) % 2: continue
            for y in range(-9, 10):
                for x in range(-9, 10):
                    h = abs(x) + abs(y); u, v = abs(x), abs(y); c = 'cnncook'[h] if h < 7 else 'o' if (h in (8, 9) and min(u, v) < 2 and max(u, v) == 8) or (u, v) == (5, 5) else 'k' if (u, v) in ((6, 5), (5, 6), (6, 6), (4, 5), (5, 4)) else None; Y, X = (i * 16 + y) % 64, (j * 16 + x) % 64
                    if c and T[Y, X] in '.r' and not ((i % 2) or (j % 2)): T[Y, X] = c
    I = np.zeros((64, 64, 3), np.float32)
    for k, v in R.items(): I[T == k] = hx(v)
    r = np.random.default_rng(4); I *= (1 + .10 * r.standard_normal((64, 64)))[..., None].clip(.7, 1.3); b = W // 64; I = np.repeat(np.repeat(I, b, 0), b, 1); y, x = np.mgrid[0:W, 0:W].astype(np.float32); I = kay(I, 1.4 * gur(W, 5, 8, 90, .5), 1.0 * gur(W, 6, 8, 90, .5)); at = np.sin(np.pi * ((y / (b / 2)) % 1)) ** .5; ip = np.sin(2 * np.pi * (x / b + .25 * ((y // (b / 2)) % 2) * 2)); I *= (.56 + .44 * at + .10 * ip * at)[..., None]; I *= (1 + .07 * gur(W, 7, 60, 400, 0) + .06 * gur(W, 8, 2, 12, 1))[..., None]; yaz('kilim', I, np.zeros((W, W)))
def ebru(): # tekneye serpilen boyalar, bizle çekilen girdaplar
    n = W; r = np.random.default_rng(12); C = [hx(c) for c in ('0e2a3c', 'e9e0cc', '11616b', 'b5402a', 'e9e0cc', '0e2a3c', 'd19a3c', '11616b', '7d1f1c', 'e9e0cc')]; s = np.repeat(r.permutation(30) % len(C), r.integers(14, 62, 30)); I = np.array(C, np.float32)[s[np.arange(n) * len(s) // n]][:, None].repeat(n, 1) # renk şeritleri
    y, x = np.mgrid[0:n, 0:n].astype(np.float32); X, Y = x.copy(), y.copy(); w = 2 * np.pi / n
    for a, fx, fy in ((70, 1, 2), (46, 3, 1), (30, 2, 5)): p, q = r.uniform(0, 6.28, 2); X, Y = X + a * np.sin(w * (fy * Y + fx * X) + p), Y + a * np.sin(w * (fx * Y - fy * X) + q)
    X += 30 * gur(n, 13, 1, 7, 1.5); Y += 46 * gur(n, 14, 1, 7, 1.5)
    for cx, cy, R, g in [(*r.uniform(0, n, 2), r.uniform(120, 230), r.choice([-1, 1]) * r.uniform(1.6, 3.2)) for _ in range(7)]: dx, dy = (x - cx + n / 2) % n - n / 2, (y - cy + n / 2) % n - n / 2; d = np.hypot(dx, dy); t = g * np.exp(-(d / R) ** 2 * 2.2); X += dx * (np.cos(t) - 1) - dy * np.sin(t); Y += dx * np.sin(t) + dy * (np.cos(t) - 1)
    B = cv2.copyMakeBorder(cv2.GaussianBlur(np.concatenate([I, I, I]), (0, 0), .8)[n:2 * n].astype(np.float32), 4, 4, 4, 4, cv2.BORDER_WRAP); I = cv2.remap(B, (X % n + 4).astype(np.float32), (Y % n + 4).astype(np.float32), cv2.INTER_LINEAR); dam = gur(n, 15, 30, 130, .4); I = kar(I, hx('f3ecdc'), .75 * yum(2.35, 2.6, dam)); I *= (1 + .03 * gur(n, 16, 2, 50, .8))[..., None]; yaz('ebru', I, np.zeros((n, n)))
def sam(): # Şam çeliği: katlanmış çelik, asitle açılmış damarlar
    n = W; y, x = np.mgrid[0:n, 0:n].astype(np.float32); h = 26 * y / n + 1.15 * gur(n, 21, 1, 6, 1.6) + .42 * gur(n, 22, 6, 24, 1.2) + .05 * gur(n, 23, 40, 200, .5); s = np.sin(2 * np.pi * h) * .5 + .5; t = yum(.34, .60, s + .06 * gur(n, 24, 60, 300, .3)); a, b = hx('43484f'), hx('b9bdc2'); I = kar(np.ones((n, n, 3), np.float32) * a, b, t); I *= (1 + .05 * gur(n, 25, 80, 400, 0))[..., None]; yaz('sam', I, .35 + .65 * t)
def altin(): # altın üstüne kabartma rumi: kıvrım dallar, yarım palmetler, oyuk zemin
    n = 2 * W; m = np.zeros((n, n), np.uint8); d = np.zeros((n, n), np.uint8); K = n // 2
    def kop(p): return [np.round((p + [i * n, j * n]) * 16).astype(np.int32) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    def cizgi(h, p, k, r=255): cv2.polylines(h, kop(p), False, r, int(k), cv2.LINE_AA, 4)
    def dolu(h, p, r=255): [cv2.fillPoly(h, [q], r, cv2.LINE_AA, 4) for q in kop(p)]
    def rumi(c, a, b, s): # c: dalın üstündeki yer, a: yön, b: boy, s: kıvrılma yönü
        t = np.linspace(0, 1, 48); e = s * 2.0 * t ** 1.4; x = np.cumsum(np.cos(e)) / 48 * b; y = np.cumsum(np.sin(e)) / 48 * b; q = np.stack([x, y], 1); nr = np.stack([-np.sin(e), np.cos(e)], 1); g = np.sin(np.pi * t ** .72) ** .9 * b * .235 * (1 - .35 * t); R = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]); dolu(m, np.concatenate([q + nr * g[:, None], (q - nr * g[:, None])[::-1]]) @ R + c)
        k = np.linspace(0, 1, 30); e2 = -s * (.55 + 1.5 * k); q2 = np.stack([np.cumsum(np.cos(e2)), np.cumsum(np.sin(e2))], 1) / 30 * b * .46; n2 = np.stack([-np.sin(e2), np.cos(e2)], 1); g2 = np.sin(np.pi * k ** .8) * b * .11; dolu(m, np.concatenate([q2 + n2 * g2[:, None], (q2 - n2 * g2[:, None])[::-1]]) @ R + c); cizgi(d, (q[6:40] + nr[6:40] * (g[6:40, None] * .15 * s)) @ R + c, max(3, b * .035))
    for i in range(2):
        for j in range(2):
            c = np.array([(i + .5) * K, (j + .5) * K]); s = 1 if (i + j) % 2 else -1; f0 = 0 if (i + j) % 2 else np.pi; t = np.linspace(0, 1, 420); th = f0 + s * t * 2 * np.pi * 1.72; r = K * (.50 - .415 * t ** .92); p = c + np.stack([np.cos(th), np.sin(th)], 1) * r[:, None]; cizgi(m, p, 32)
            for q, b, y in ((40, 215, -1), (95, 150, 1), (120, 205, -1), (180, 140, 1), (205, 180, -1), (262, 125, 1), (290, 150, -1), (345, 95, 1)): v = p[q + 2] - p[q - 2]; a = np.arctan2(v[1], v[0]); rumi(p[q], a + y * s * .62 * -1, b * 1.36, y * s * -1)
            v = p[-1] - p[-6]; rumi(p[-1], np.arctan2(v[1], v[0]), 150, s)
            for x0, y0, b, f in ((i * K, j * K, 250, np.pi / 4), ((i + .5) * K, j * K, 0, 0)): # köşelerde dört yapraklı madalyon
                if not b: continue
                o = np.array([x0, y0], float)
                for q in range(4): a = f + q * np.pi / 2; e = np.array([np.cos(a), np.sin(a)]); rumi(o + e * 34, a, b, 1); rumi(o + e * 34, a, b, -1); rumi(o + 26 * np.array([np.cos(a + np.pi / 4), np.sin(a + np.pi / 4)]), a + np.pi / 4, b * .52, 1); rumi(o + 26 * np.array([np.cos(a + np.pi / 4), np.sin(a + np.pi / 4)]), a + np.pi / 4, b * .52, -1)
                [cv2.circle(m, tuple(int(v) for v in w[0]), int(30 * 16), 255, -1, cv2.LINE_AA, 4) for w in kop(o[None])]; [cv2.circle(d, tuple(int(v) for v in w[0]), int(15 * 16), 255, -1, cv2.LINE_AA, 4) for w in kop(o[None])]
    h = np.clip(m.astype(np.float32) / 255 - .55 * d.astype(np.float32) / 255, 0, 1); yk = cv2.GaussianBlur(cv2.copyMakeBorder(h, 24, 24, 24, 24, cv2.BORDER_WRAP), (0, 0), 5)[24:-24, 24:-24]; isik = (np.roll(yk, 3, 0) - np.roll(yk, -3, 0)) * -1.1 + (np.roll(yk, 3, 1) - np.roll(yk, -3, 1)) * -.5; k_ = lambda x: cv2.resize(x, (W, W), interpolation=cv2.INTER_AREA); h, isik = k_(h), k_(isik); nok = yum(.2, 1.1, gur(W, 32, 110, 330, 0)); Z = np.ones((W, W, 3), np.float32) * hx('9a6a1c') * (1 - .50 * nok)[..., None]; I = kar(Z, hx('ffcf68'), h); I *= (1 + .9 * isik + .035 * gur(W, 33, 2, 20, 1))[..., None]; yaz('altin', I, .55 + .45 * h)
def koz(): # köz: kararmış kabuğun çatlaklarından sızan ateş
    n = W; y, x = np.mgrid[0:n, 0:n].astype(np.float32); d1, d2, c = yoron(n, 46, 41); e1, e2, _ = yoron(n, 330, 42); dx, dy = 16 * gur(n, 43, 4, 40, 1), 16 * gur(n, 44, 4, 40, 1); A = kay((d2 - d1).astype(np.float32), dx, dy); B = kay((e2 - e1).astype(np.float32), dx, dy); s = .5 + .5 * np.tanh(gur(n, 45, 1, 5, 1.4)); kl = 7 + 9 * s; q = np.clip(np.clip(1 - A / kl, 0, 1) ** .8 * (.45 + .65 * s) + .34 * yum(3.2, 0, B) * yum(.55, .95, s), 0, 1); I = np.ones((n, n, 3), np.float32) * hx('17120f') * (1 + .28 * gur(n, 46, 6, 200, .7))[..., None]; I = kar(I, hx('c22a06'), yum(.08, .45, q)); I = kar(I, hx('ff8a1c'), yum(.40, .75, q)); I = kar(I, hx('ffdf80'), yum(.78, 1.0, q)); yaz('koz', I, yum(.10, .85, q))
def bozkir(): # bozkır: üst üste dört toprak rengi
    n = W; I = np.ones((n, n, 3), np.float32) * hx('b79a6a')
    for t, r, e, b in ((51, '8d7448', .15, 1.5), (52, '5f5a3a', .75, 1.4), (53, 'd6c49a', 1.05, 1.5), (54, '3f3226', 1.35, 1.35)): g = gur(n, t, 2, 14, b) + .30 * gur(n, t + 40, 14, 60, .6); I = kar(I, hx(r), yum(e - .03, e + .03, g))
    I *= (1 + .05 * gur(n, 55, 100, 500, 0) + .04 * gur(n, 56, 2, 30, 1))[..., None]; yaz('bozkir', I, np.zeros((n, n)))
def ayaz(): # ayaz: buz tabakaları, kırağı
    n = W; r = np.random.default_rng(61); d1, d2, c = yoron(n, 38, 62); f1, f2, f = yoron(n, 190, 63); C = np.array([hx(q) for q in ('f4f8fb', 'dcebf4', 'b5d5e8', '7fb2d2', 'e9f2f7', 'c9e0ee', '4f8fbb')], np.float32); I = C[r.integers(0, len(C), 38)][c]; I = I * .74 + C[r.integers(0, len(C), 190)][f] * .26; q = np.random.default_rng(64).uniform(0, 6.28, 38)[c]; y, x = np.mgrid[0:n, 0:n]; I *= (1 + .07 * np.sin((x * np.cos(q) + y * np.sin(q)) / 9) * .6)[..., None]; I = kar(I, hx('ffffff'), .9 * yum(5, 0, d2 - d1)); I = kar(I, hx('2f6f9e'), .35 * yum(1.8, .3, f2 - f1)); I = kar(I, hx('ffffff'), .8 * yum(2.2, 3.0, gur(n, 65, 60, 260, .2))); yaz('ayaz', I, .30 + .35 * yum(.4, .9, I[..., 2] - I[..., 0] + .5))
def gunbatimi(): # gün batımı: boydan boya geçen anodize renk (u: silahın boyu)
    n = W; u = np.linspace(0, 1, n)[None].repeat(n, 0) + .012 * gur(n, 71, 1, 6, 1.5); D = [(0, 'ffd257'), (.20, 'ffb03a'), (.40, 'f4603a'), (.58, 'd22d78'), (.78, '7a2fb4'), (1., '2b3fc0')]; I = np.stack([np.interp(u, [d[0] for d in D], [hx(d[1])[k] for d in D]) for k in range(3)], -1).astype(np.float32); I *= (1 + .025 * gur(n, 72, 90, 400, 0))[..., None]; yaz('gunbatimi', I, np.ones((n, n)))
if __name__ == '__main__':
    L = [cini, kilim, ebru, sam, altin, koz, bozkir, ayaz, gunbatimi]
    for f in L:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
    o = np.zeros((3 * 420, 3 * 420, 3), np.uint8)
    for i, f in enumerate(L): im = cv2.imread(YER + f'k_{f.__name__}.png')[..., :3]; o[i // 3 * 420:i // 3 * 420 + 410, i % 3 * 420:i % 3 * 420 + 410] = cv2.resize(np.roll(im, (300, 300), (0, 1)), (410, 410), interpolation=cv2.INTER_AREA)
    cv2.imwrite('/tmp/kaplama.jpg', o, [1, 92])
