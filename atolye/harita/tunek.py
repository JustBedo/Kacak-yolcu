# Güvercinlerin yerleri: yürüyebildikleri boş zemin noktaları ve uçup kondukları kenarlar. Görünen örgüye ışın atılarak bulunur, uçuş yolu da sınanır
import pickle, json, os, numpy as np, trimesh, sys
HALIC = os.environ.get('HARITA') == 'halic'
from trimesh.ray.ray_pyembree import RayMeshIntersector
P = [q['p'][q['t']] for a in (('hyapi', 'hic', 'hdis', 'hesya') if HALIC else ('han', 'sokak', 'esya')) for q in pickle.load(open(f'/tmp/D_{a}.pkl', 'rb')).values()]
P = np.concatenate(P).astype(np.float64); print('üçgen', len(P)); M = trimesh.Trimesh(P.reshape(-1, 3), np.arange(len(P) * 3).reshape(-1, 3), process=False); R = RayMeshIntersector(M); YK = np.array([0, 1., 0])
def ilk(o, d, azami=1e9):
    """ilk çarpma uzaklığı (yoksa sonsuz) ve yüzey normali"""
    o, d = np.atleast_2d(o).astype(float), np.atleast_2d(d).astype(float); d = np.broadcast_to(d, o.shape); t = R.intersects_first(o, d); u = np.full(len(o), np.inf); n = np.zeros((len(o), 3)); k = t >= 0; T = P[t[k]]; q = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); q /= np.linalg.norm(q, axis=1, keepdims=True) + 1e-12; b = (q * d[k]).sum(1); b[np.abs(b) < 1e-9] = 1e-9; u[k] = ((T[:, 0] - o[k]) * q).sum(1) / b; n[k] = q * -np.sign(b)[:, None]; return u, n
def boyseritle(x0, x1, z0, z1, ust, adim=.10):
    x, z = np.arange(x0, x1, adim), np.arange(z0, z1, adim); X, Z = np.meshgrid(x, z, indexing='ij'); o = np.c_[X.ravel(), np.full(X.size, ust), Z.ravel()]; u, n = ilk(o, -YK); return x, z, (ust - u).reshape(X.shape), n[:, 1].reshape(X.shape)
def zemin(x0, x1, z0, z1, y, ust, adim=.60, pay=.42):
    """y yüksekliğinde, çevresi boş zemin noktaları"""
    x, z, h, n = boyseritle(x0, x1, z0, z1, ust); iyi = (np.abs(h - y) < .03); import cv2; k = int(pay / .10); ic = cv2.erode(iyi.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)), borderValue=0) > 0; L = []; s = int(adim / .10)
    for i in range(0, len(x), s):
        for j in range(0, len(z), s):
            if ic[i, j]: L.append([x[i], float(h[i, j]), z[j]])
    return np.array(L)
def yol(a, b):
    """havalanış eğrisi: oyundakiyle aynı (kod/guvercin.gd _egri)"""
    d = b - a; d[1] = 0; g = np.linalg.norm(d); d = d / max(g, 1e-6); p1 = a + YK * (1.4 + .35 * max(0, b[1] - a[1])) + d * .18 * g; p2 = b + YK * 1.1 - d * .22 * g; t = np.linspace(0, 1, 15)[:, None]; return (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * b
def acik(a, b, r=.24):
    c = yol(a + YK * .15, b + YK * .15); s = c[:-1]; e = c[1:]; d = e - s; l = np.linalg.norm(d, axis=1); d /= l[:, None]
    for q in ([0, 0, 0], [r, 0, 0], [-r, 0, 0], [0, 0, r], [0, 0, -r], [0, .22, 0]):
        q = np.array(q, float); m = slice(1, -1) if any(q) else slice(None); u, _ = ilk(s[m] + q, d[m]); 
        if (u < l[m]).any(): return False
    return True
def tunekler(x0, x1, z0, z1, ust, orta, alt, azy, zem, en=26, ara=.75):
    """kenar: düz yüzey, meydana bakan yanında en az 1 m boşluk; baş üstü açık; zeminden uçuş yolu açık"""
    x, z, h, n = boyseritle(x0, x1, z0, z1, ust); A = []; rs = np.random.default_rng(3)
    for i in range(3, len(x) - 3):
        for j in range(3, len(z) - 3):
            y = h[i, j]
            if not (alt < y < azy) or n[i, j] < .93: continue
            d = np.array([orta[0] - x[i], orta[1] - z[j]]); g = np.linalg.norm(d); d /= g; a, b = i + int(round(d[0] * 2.4)), j + int(round(d[1] * 2.4)); a2, b2 = i - int(round(d[0] * 1.2)), j - int(round(d[1] * 1.2))
            if y - h[a, b] < 1. or abs(h[a2, b2] - y) > .06: continue
            A.append([x[i], y, z[j], np.arctan2(-d[0], -d[1])])
    A = np.array(A); print('kenar adayı', len(A)); rs.shuffle(A); S = []; zs = zem[rs.permutation(len(zem))[:4]]
    for q in A:
        if len(S) >= en: break
        if S and min(np.hypot(*(q[[0, 2]] - s[[0, 2]])) + abs(q[1] - s[1]) for s in S) < ara: continue
        u, _ = ilk(q[:3] + YK * .05, YK)
        if u[0] < .6: continue
        if all(acik(a, q[:3]) for a in zs): S.append(q)
    return np.array(S)
if __name__ == '__main__':
    V = []; T = [('kule', 10, (52.4, 60.6, 6, 14), 2.4, 14., (48, 77, 1, 27), (58, 11), 3.4, 17.), ('rihtim', 9, (34.6, 41.4, 57, 66), 0., 12., (24, 45, 40, 69), (38, 61), 2.4, 15.), ('avlu', 7, (31, 43.6, 3, 10.6), 2.4, 14., (24, 50, -4, 14), (37.2, 7), 4., 13.)]
    for ad, say, kutu, y, ust, tk, orta, alt, azy in T if HALIC else [('avlu', 10, (9, 25.4, 10, 25.6), 1.8, 14., (4, 29, 5, 29), (17, 17.5), 2.2, 12.5), ('carsi', 6, (40.5, 46.8, 19.5, 27.6), 1.8, 4.2, (27, 52, 11, 34), (42.5, 23), 4.0, 12.5)]:
        zem = zemin(*kutu, y, ust); print(ad, 'zemin', len(zem)); t = tunekler(*tk[:4], 16., orta, alt, azy, zem); print(ad, 'tünek', len(t)); print(t[:, :3].round(2).tolist()[:30]); V.append(dict(ad=ad, say=say, yer=zem.round(3).tolist(), tunek=t.round(3).tolist()))
    json.dump(V, open('/home/user/yeni/oyun/veri/kuslar%s.json' % ('_halic' if HALIC else ''), 'w'), separators=(',', ':'))
