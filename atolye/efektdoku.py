# Efekt dokuları: duman topu (renk + normal), kırıntı, namlu alevi, iz, kan, mermi delikleri (renk/normal/orm)
import numpy as np, cv2, os, sys
from oyuna import iceAyar, OYUN
R = np.random.default_rng(7); D = OYUN + 'doku/'
def gurultu(n, k, tohum=0, kat=6, kay=.5, sarmal=True):
    """sarmal (tekrar eden) fraktal gürültü, 0..1"""
    r = np.random.default_rng(tohum); t = np.zeros((n, n), np.float32); a = 1.; top = 0
    for i in range(kat):
        m = min(n, k * 2 ** i); g = r.random((m, m)).astype(np.float32); g = np.pad(g, 2, mode='wrap'); s = n / m; b = cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); o = int(2 * s); t += a * b[o:o + n, o:o + n]; top += a; a *= kay
        if m == n: break
    t /= top; return (t - t.min()) / (t.max() - t.min())
def normal(h, g):
    h = h.astype(np.float32)
    dx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8 * g; dy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8 * g; n = np.dstack([-dx, dy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True); return n * .5 + .5
def yaz(ad, rgb, a=None, nor=False, sik=True):
    im = np.clip(np.dstack([rgb[..., ::-1]] + ([a] if a is not None else [])), 0, 1); cv2.imwrite(D + ad + '.png', (im * 255 + .5).astype(np.uint8)); iceAyar(D + ad + '.png', nor, sik)
def duman():
    """8x4 kare: her karede başka bir duman topu; hacim içinden ışın birikimiyle yoğunluk, eğimden normal"""
    n, K = 256, (8, 4); renk = np.zeros((n * K[1], n * K[0], 4), np.float32); nor = np.zeros((n * K[1], n * K[0], 3), np.float32); y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) * 2 - 1
    for f in range(K[0] * K[1]):
        r = np.random.default_rng(100 + f); h = np.zeros((n, n), np.float32); al = np.zeros((n, n), np.float32)
        for i in range(34): # iç içe toplar
            a, d = r.random() * 6.283, np.sqrt(r.random()) * .44; q = r.uniform(.15, .36) * (1 - d * .55); X, Y = x - np.cos(a) * d, y - np.sin(a) * d; kk = np.clip(1 - (X * X + Y * Y) / q ** 2, 0, 1); z = np.sqrt(kk) * q + r.uniform(-.1, .16) * (kk > 0); h = np.maximum(h, np.where(kk > 0, z, 0)); al = 1 - (1 - al) * (1 - np.clip(kk * 1.35, 0, 1) * .75)
        g = gurultu(n, 6, 300 + f, 6, .58, False); g2 = gurultu(n, 14, 900 + f, 5, .6, False); u = np.sqrt(x * x + y * y); al = cv2.GaussianBlur(al, (0, 0), 3); al = np.clip(al * (.35 + 1.05 * g) - .16 - np.clip(u - .55, 0, 1) * 1.1, 0, 1); al = al * al * (3 - 2 * al); hh = cv2.GaussianBlur(h, (0, 0), 5) * 1.6 + g * .34 + g2 * .10; N = normal(hh, 46); i, j = f % K[0], f // K[0]; s = np.s_[j * n:(j + 1) * n, i * n:(i + 1) * n]
        v = np.clip(.80 + (g - .5) * .25 + (hh - .5) * .12, 0, 1); renk[s] = np.dstack([v, v, v, al]); nor[s] = N
    yaz('e_duman', renk[..., :3], renk[..., 3]); yaz('e_duman_nor', nor, None, True)
def kirinti():
    """4x4 taş/toprak kırıntısı"""
    n = 128; T = np.zeros((n * 4, n * 4, 4), np.float32); y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) * 2 - 1
    for f in range(16):
        r = np.random.default_rng(500 + f); a = np.arctan2(y, x); u = np.hypot(x, y); K = np.sort(r.random(7) * 6.283); q = r.uniform(.45, .85, 7); s = np.interp(a % 6.283, np.r_[K[-1] - 6.283, K, K[0] + 6.283], np.r_[q[-1], q, q[0]]); m = np.clip((s - u) * 24, 0, 1); isik = np.clip(.55 + (-x * .3 - y * .5) + (gurultu(n, 6, 600 + f, 4) - .5) * .7, .12, 1.2); i, j = f % 4, f // 4; T[j * n:(j + 1) * n, i * n:(i + 1) * n] = np.dstack([isik] * 3 + [m])
    yaz('e_kirinti', T[..., :3], T[..., 3])
def alev():
    """4x2 namlu alevi (üst: yandan dil, alt: önden yıldız) ve ışık noktası"""
    n = 256; T = np.zeros((n * 2, n * 4, 3), np.float32); y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1)
    for f in range(4):
        g = gurultu(n, 5, 40 + f, 5, .6, False); g2 = gurultu(n, 12, 60 + f, 4, .6, False); u = x; v = (y - .5) * 2; gen = (.10 + .30 * np.sqrt(np.clip(u, 0, 1)) * (1 - u)) * (.7 + .8 * g); d = np.abs(v + (g2 - .5) * .35 * u) / np.maximum(gen, .01); k = np.clip(1 - d, 0, 1) ** 1.4 * np.clip(u * 30, 0, 1) * np.clip((1 - u) * 2.2 + (g - .6) * 1.6, 0, 1); T[:n, f * n:(f + 1) * n] = np.dstack([np.clip(k * 1.5, 0, 1), np.clip(k * 1.15, 0, 1) ** 1.6, np.clip(k, 0, 1) ** 3.0])
        X, Y = x * 2 - 1, y * 2 - 1; r = np.random.default_rng(80 + f); a = np.arctan2(Y, X); u = np.hypot(X, Y); dil = np.zeros_like(a)
        for i in range(r.integers(4, 6)): b = r.random() * 6.283; w = r.uniform(.10, .26); L = r.uniform(.5, .98); da = np.abs((a - b + np.pi) % (2 * np.pi) - np.pi); dil = np.maximum(dil, L * np.exp(-(da / w) ** 2))
        k = np.clip(1 - u / np.maximum(dil * (.75 + .5 * g), .16), 0, 1) ** 1.2 + np.exp(-(u / .16) ** 2); T[n:, f * n:(f + 1) * n] = np.dstack([np.clip(k * 1.4, 0, 1), np.clip(k, 0, 1) ** 1.5, np.clip(k, 0, 1) ** 2.8])
    kenar = np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y)); kk = np.clip(kenar * 14, 0, 1); T *= np.tile(kk, (2, 4))[..., None]; yaz('e_alev', T); n = 128; y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) * 2 - 1; u = np.hypot(x, y); k = np.clip(np.exp(-(u / .16) ** 2) + .32 * np.exp(-(u / .42) ** 2) - .02 * (u > .8), 0, 1) * np.clip((1 - u) * 5, 0, 1); yaz('e_isik', np.dstack([k] * 3))
def delikler():
    """mermi izleri: taş, sıva, ahşap, metal, toprak, cam; 256 px, renk+saydamlık, normal, orm"""
    n = 256; y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) * 2 - 1; u0 = np.hypot(x, y); a = np.arctan2(y, x)
    for t, (rk, ic, kir, pay) in enumerate([((.70, .65, .56), .13, 1., 'tas'), ((.80, .76, .68), .15, 1.25, 'siva'), ((.58, .44, .29), .10, .5, 'ahsap'), ((.55, .54, .52), .12, .35, 'metal'), ((.30, .23, .16), .22, .9, 'toprak'), ((.86, .92, .95), .07, 1.5, 'cam')]):
        for c in range(2):
            g = gurultu(n, 5, 700 + t * 10 + c, 6, .55, False); g2 = gurultu(n, 20, 760 + t * 10 + c, 4, .6, False); ac = np.interp(np.linspace(0, 1, 512), np.linspace(0, 1, 13), np.r_[(q := np.random.default_rng(800 + t * 7 + c).uniform(.6, 1.35, 12)), q[0]]); br = np.interp((a + np.pi) / (2 * np.pi), np.linspace(0, 1, 512), ac)
            u = u0 + (g - .5) * .16; kr = {'tas': .46, 'siva': .56, 'ahsap': .30, 'metal': .30, 'toprak': .60, 'cam': .30}[pay] * br; delik = np.clip((ic - u) * 22, 0, 1); parca_ = np.clip((kr - u) * 16, 0, 1); h = -parca_ * (.30 * np.clip(1 - u / np.maximum(kr, .01), 0, 1) + .10) - delik * .9 + g2 * .10 * parca_
            if pay == 'metal': hal = np.exp(-((u - .20) / .05) ** 2); h = -delik + hal * .55; renk = np.dstack([.42 + .5 * hal] * 3); al = np.clip(np.maximum(delik, hal * 1.2) + .35 * np.exp(-(u / .30) ** 2), 0, 1); met = np.clip(hal * 1.4, 0, 1); pz = .42 + .4 * delik
            elif pay == 'ahsap': lif = gurultu(n, 4, 820 + c, 5, .6, False); lx = np.clip(1 - np.abs(x + (lif - .5) * .10) / (.13 * br), 0, 1) * np.clip(1 - np.abs(y) / (.62 * br), 0, 1); par = np.clip(np.maximum(lx * 3, parca_), 0, 1); h = -par * .22 - delik * .9 + g2 * .2 * par; renk = np.dstack([rk[i] * (.75 + .5 * g2) for i in range(3)]); al = par; met = np.zeros_like(u); pz = np.full_like(u, .85)
            elif pay == 'cam': k = np.zeros_like(u); r = np.random.default_rng(840 + c); [k := np.maximum(k, np.clip(1 - np.abs(((a - b + np.pi) % (2 * np.pi) - np.pi) * u * 34 + (g - .5) * 1.5), 0, 1) * np.clip((L - u) * 6, 0, 1)) for b, L in zip(r.random(13) * 6.283, r.uniform(.4, .98, 13))]; [k := np.maximum(k, np.clip(1 - np.abs(u - q * br) * 60, 0, 1) * .7) for q in (.22, .40)]; renk = np.ones((n, n, 3)) * [.9, .94, .96]; al = np.clip(np.maximum(k * .75, np.clip((.16 - u) * 14, 0, 1)), 0, 1); h = k * .4 - delik; met = np.zeros_like(u); pz = np.full_like(u, .3)
            else: renk = np.dstack([rk[i] * (.62 + .62 * g2) for i in range(3)]); al = np.clip(parca_ * 1.3, 0, 1) * (1 if pay != 'toprak' else .8); toz = np.exp(-(u / (.75 if pay != 'toprak' else .6)) ** 2) * .22 * g; al = np.maximum(al, toz); met = np.zeros_like(u); pz = np.full_like(u, .92)
            kar = np.clip(1 - delik * .93, 0, 1); renk = renk * kar[..., None] * (1 - .35 * np.clip((ic * 1.9 - u) * 7, 0, 1))[..., None]; al = al * np.clip((1 - u0) * 8, 0, 1); ao = np.clip(1 - .75 * np.clip((ic * 1.7 - u) * 8, 0, 1), 0, 1); yaz(f'd_{pay}{c}', renk, al); yaz(f'd_{pay}{c}_nor', normal(cv2.GaussianBlur(h.astype(np.float32), (0, 0), 1.2), 60), None, True); yaz(f'd_{pay}{c}_orm', np.dstack([ao, pz, met]))
    # yanık izi ve kan lekesi
    n = 512; y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) * 2 - 1; u = np.hypot(x, y); g = gurultu(n, 5, 900, 7, .6, False); a = np.arctan2(y, x); isn = gurultu(n, 6, 901, 5, .6, False); k = np.clip(1.15 - u * 1.25 + (g - .5) * .8, 0, 1); yaz('d_yanik', np.dstack([.03 + .05 * g] * 3), np.clip(k * k * 1.15, 0, .96) * np.clip((1 - u) * 6, 0, 1))
    for c in range(3):
        r = np.random.default_rng(950 + c); g = gurultu(n, 6, 960 + c, 6, .6, False); m = np.clip((.26 + (g - .5) * .5 - u) * 9, 0, 1)
        for i in range(90): b, d = r.random() * 6.283, r.random() ** .7 * .86; q = r.uniform(.006, .045) * (1.15 - d); X, Y = x - np.cos(b) * d, y - np.sin(b) * d; X, Y = X * np.cos(b) + Y * np.sin(b), -X * np.sin(b) + Y * np.cos(b); m = np.maximum(m, np.clip((1 - np.hypot(X / (q * r.uniform(1, 2.6)), Y / q)) * 5, 0, 1))
        ka = m * (.82 + .3 * g); yaz(f'd_kan{c}', np.dstack([.20 - .10 * g, .012 + .012 * g, .012 + .010 * g]), np.clip(ka, 0, .97) * np.clip((1 - u) * 6, 0, 1)); yaz(f'd_kan{c}_nor', normal(cv2.GaussianBlur(m * (.7 + .6 * g), (0, 0), 2), 10), None, True); yaz(f'd_kan{c}_orm', np.dstack([np.ones_like(m), .28 + .25 * g, np.zeros_like(m)]))
def kesikler():
    """bıçak çizikleri: ortası derin, uçlara doğru incelen, hafif kavisli kesik; taş/sıva/ahşap (t) ve metal (m)"""
    n = 256; y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) * 2 - 1
    for m in 'tm':
        for c in range(2):
            g = gurultu(n, 6, 1200 + c, 6, .6, False); g2 = gurultu(n, 26, 1210 + c, 4, .6, False); T = [(0, .05 - .10 * c, 1.), (.09, -.04, .45)]; k = np.zeros((n, n), np.float32); d_ = np.zeros((n, n), np.float32)
            for kay, egri, gu in T:
                v = y - kay - egri * (x * x) * 1.6 - (g - .5) * (.020 if m == 't' else .006); w = (.040 if m == 't' else .020) * gu * np.clip(1 - (x / (.90 * (.6 + .4 * gu))) ** 2, 0, 1) ** .6 + 1e-4; q = np.clip(1.25 - np.abs(v) / w, 0, 1) * (w > .003); d_ = np.maximum(d_, q * gu); k = np.maximum(k, np.clip(1.6 - np.abs(v) / (w * (2.4 if m == 't' else 1.5)) + (g2 - .5) * 1.4, 0, 1) * gu * (w > .003))
            h = -d_ + .35 * np.clip(k - d_, 0, 1); rk = (.78, .73, .64) if m == 't' else (.80, .80, .79); renk = np.dstack([rk[i] * (.80 + .4 * g2) for i in range(3)]) * (1 - .45 * d_ ** 2)[..., None]; al = np.clip(np.maximum(d_ * 1.3, k * .75), 0, 1); met = (k if m == 'm' else np.zeros_like(k)); yaz(f'd_kes{m}{c}', renk, al); yaz(f'd_kes{m}{c}_nor', normal(cv2.GaussianBlur(h.astype(np.float32), (0, 0), 1.1), 46), None, True); yaz(f'd_kes{m}{c}_orm', np.dstack([1 - .5 * d_, np.full_like(k, .32 if m == 'm' else .92), met]))
if __name__ == '__main__':
    if 'kesik' in sys.argv: kesikler(); sys.exit()
    duman(); kirinti(); alev(); delikler(); kesikler(); print('tamam', len([f for f in os.listdir(D) if f[:2] in ('e_', 'd_') and f.endswith('.png')]))
