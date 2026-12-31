# Kedilerin dinlenme yerleri (Haliç): sandık, bank, tezgah üstleri ve zemindeki köşeler. Düzlük ve baş üstü boşluğu görünen örgüye ışın atılarak bulunur.
# /tmp/nokta.bin: yol ağının noktaları (h_yol_halic.res). Çalıştırma: HARITA=halic python kediyer.py
import json, numpy as np
from tunek import ilk, YK
N = np.fromfile('/tmp/nokta.bin', np.float32).reshape(-1, 3).astype(float); rs = np.random.default_rng(4)
UST = [(19.6, 63.6), (20.9, 64.7), (43.2, 63.0), (44.6, 62.4), (55.6, 65.9), (56.9, 66.5), (68.6, 63.0), (52.2, 11.4), (63.6, 7.2), (62.4, 6.3), (71.6, 18.6), (63.4, 21.2), (33.0, 9.6), (41.6, 9.6), (66.2, 53.4), (71.9, 58.9), (71.9, 30.8), (66.1, 27.6), (39.9, 37.6), (13.0, 16.8), (14.4, 17.3), (6.4, 20.8), (20.9, 14.6), (14.6, 8.8), (45.6, 10.9), (35.4, 57.6), (40.9, 49.4), (44.4, 21.9), (9.9, 58.6), (24.6, 48.3)]
YERDE = [(51.8, 66.2), (47.2, 63.2), (30, 63.2), (12, 63.2), (60, 63.2), (38, 63.6), (36.2, 56.2), (39.8, 55), (38.2, 11.4), (34.6, 6.2), (40.0, 6.2), (30, 3), (45.5, 3), (55, 20.6), (60, 21.8), (70.6, 9), (66.5, 19), (70.6, 38), (66.4, 44), (71.4, 47), (46, 19.2), (49, 22.0), (35.4, 20), (40.6, 30), (35.6, 35), (11, 23.6), (22.4, 9.4), (8, 12), (15.8, 24.6), (24, 38), (6, 56), (28.5, 22.0), (9.6, 53)]
D_YER = [.0, .55, 1.1, 1.6, 2.1, 2.6]
def yuk(X, Z, t): X, Z = np.atleast_1d(X), np.atleast_1d(Z); u, n = ilk(np.c_[X, np.full(X.size, t), Z], -YK); return t - u, n[:, 1]
def ayak(a, b=.11, on=.20, ar=.22): # kedinin yere değen dikdörtgeni; a: bakış açısı
    s, l = np.meshgrid(np.linspace(-b, b, 5), np.linspace(-ar, on, 9)); f = np.array([-np.sin(a), -np.cos(a)]); r = np.array([-f[1], f[0]]); return s.ravel()[:, None] * r + l.ravel()[:, None] * f
def bul(x, z, ust):
    k = N[np.argsort(np.hypot(N[:, 0] - x, N[:, 2] - z))[:1]][0]; zem = k[1]; en = None; tav = zem + (1.75 if ust else .7) # yalnız o yüksekliğin altı: çatı ve tente araya girmez
    for r in np.arange(0, .62 if ust else 1.3, .08):
        for t in rs.uniform(0, 2 * np.pi, 1 if r == 0 else 10):
            px, pz = x + r * np.cos(t), z + r * np.sin(t); h, _ = yuk(px, pz, tav); h = h[0]; yk = h - zem
            if not np.isfinite(h) or (ust and not .22 < yk < 1.45) or (not ust and abs(yk) > .06): continue
            u, _ = ilk([px, h + .03, pz], YK)
            if u[0] < .50: continue
            for a in (np.r_[rs.uniform(-np.pi, np.pi, 4), np.arange(4) * np.pi / 2] if ust else rs.uniform(-np.pi, np.pi, 6)):
                q = ayak(a, .09 if ust else .13); H, n = yuk(px + q[:, 0], pz + q[:, 1], tav); pay = np.abs(H - h).max()
                if pay > (.03 if ust else .035): continue
                yan, _ = ilk(np.tile([px, h + .18, pz], (12, 1)), np.c_[np.cos(np.arange(12) * np.pi / 6), np.zeros(12), np.sin(np.arange(12) * np.pi / 6)])
                if yan.min() < .24: continue
                f = np.array([-np.sin(a), 0, -np.cos(a)]); on, _ = ilk([px, h + .2, pz], f); g = min(on[0], 6) * .35 + (yk * .8 if ust else -min(yan.min(), 1.5) * 1.2) - r * .8 # açığa baksın, yerdeyse duvar dibinde
                if en is None or g > en[0]:
                    m = N[np.abs(N[:, 1] - zem) < .35]; d = np.hypot(m[:, 0] - px, m[:, 2] - pz); s = np.argsort(d)[:30]; ay = None
                    for i in s: # ayağından atlayacağı yer: arası açık
                        if d[i] < (.35 if ust else 0) or d[i] > 1.7: continue
                        o = np.array([m[i, 0], h + .30, m[i, 2]]); v = np.array([px, h + .22, pz]) - o; l = np.linalg.norm(v); w, _ = ilk(o, v / max(l, 1e-6))
                        if w[0] > l - .02 or l < .1: ay = m[i]; break
                    if ay is not None: en = (g, px, h, pz, a, ay)
    return en
yer = []; 
for L, ust in ((UST, 1), (YERDE, 0)):
    for x, z in L:
        e = bul(x, z, ust)
        if e is None: print('yer yok', ust, x, z); continue
        _, px, h, pz, a, ay = e; tur = '' if not ust else 'otur,yala,somun,yat,uyu'; yer.append([round(px, 3), round(h, 3), round(pz, 3), round(float(np.degrees(a)), 1), ust, tur] + (np.round(ay, 3).tolist() if ust else []))
print('üst', sum(q[4] for q in yer), 'yer', sum(1 - q[4] for q in yer), 'yükseklikler', sorted(round(q[1] - q[7], 2) for q in yer if q[4]))
KEDI = [('tekir', 'tekir', 51.8, 66.2, 1.0), ('sarman', 'sarman', 44.6, 62.4, 1.06), ('smokin', 'smokin', 20.9, 64.7, .97), ('uclu', 'uclu', 36.2, 56.2, .94), ('boz', 'boz', 63.4, 21.2, 1.0), ('kara', 'kara', 62.4, 6.3, 1.02), ('beyaz', 'beyaz', 38.2, 11.4, .96), ('tekir2', 'tekir', 33.0, 9.6, .93), ('sarman2', 'sarman', 39.9, 37.6, .92), ('boz2', 'boz', 70.6, 38, 1.05), ('uclu2', 'uclu', 66.2, 53.4, .98), ('smokin2', 'smokin', 14.4, 17.3, 1.03), ('tekir3', 'tekir', 49, 22.0, 1.04), ('sarman3', 'sarman', 9.9, 58.6, .98)]
ked = []; dolu = set()
for i, (ad, post, x, z, boy) in enumerate(KEDI):
    s = [j for j in np.argsort([np.hypot(q[0] - x, q[2] - z) for q in yer]) if j not in dolu]; j = int(s[0]); dolu.add(j); ked.append(dict(ad=ad, post=post, ev=j, boy=boy, tohum=round(1.3 + i * 2.17, 2), gez=15)); print(ad, yer[j][:5])
json.dump(dict(yer=yer, kedi=ked), open('/home/user/yeni/oyun/veri/kediler_halic.json', 'w'), separators=(',', ':'))
