# Denetim: yüzeylerin birleştiği yerlerde gök görünen kıl payı aralıklar. Gidilebilen yerlerden sık ışınla bakar,
# çevresi aynı uzaklıkta yüzeyken tek tük boşa giden ışınları toplar.   python catlak.py [bakış sayısı] [kenar] [tohum]
import sys, numpy as np, os
from multiprocessing import Pool
from scipy import ndimage as ni
import denetle
n = int(sys.argv[1]) if len(sys.argv) > 1 else 240; E = int(sys.argv[2]) if len(sys.argv) > 2 else 900
YON = [((0, 0, -1), (0, 1, 0)), ((0, 0, 1), (0, 1, 0)), ((1, 0, 0), (0, 1, 0)), ((-1, 0, 0), (0, 1, 0)), ((0, 1, 0), (0, 0, 1)), ((0, -1, 0), (0, 0, 1))]
W = None
def kur(): global W; W = denetle.Dunya()
def bak(p):
    K = []
    for f, u in YON:
        f, u = np.array(f, float), np.array(u, float); r = np.cross(f, u); g = (np.arange(E) + .5) / E * 2 - 1; X, Y = np.meshgrid(g, -g); d = f + X[..., None] * r + Y[..., None] * u; d /= np.linalg.norm(d, axis=-1, keepdims=True); d = d.reshape(-1, 3).astype('f4')
        i, t = W.at(np.repeat(p[None].astype('f4'), len(d), 0), d); t = t.reshape(E, E); b = t > 1e8
        if not b.any(): continue
        L, k = ni.label(b, np.ones((3, 3)))
        if k == 0: continue
        al = np.bincount(L.ravel(), minlength=k + 1); kc = np.flatnonzero((al <= 10) & (al > 0)); kc = kc[kc > 0]
        if len(kc) == 0: continue
        for c, s in zip(kc, [ni.find_objects(L)[j - 1] for j in kc]):
            y0, y1, x0, x1 = max(0, s[0].start - 2), min(E, s[0].stop + 2), max(0, s[1].start - 2), min(E, s[1].stop + 2); q = t[y0:y1, x0:x1]; q = q[q < 1e8]
            if len(q) < 10 or q.max() - q.min() > .12 + .06 * q.min() or q.min() > 30: continue
            yy, xx = (s[0].start + s[0].stop - 1) // 2, (s[1].start + s[1].stop - 1) // 2; K.append([*(p + d[yy * E + xx] * float(np.median(q))), *p, al[c]])
    return np.array(K).reshape(-1, 7)
if __name__ == '__main__':
    Z = np.load('/tmp/gezinti.npy'); r = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 3); s = [int(r.integers(len(Z)))]; u = np.linalg.norm(Z - Z[s[0]], axis=1)
    while len(s) < n: j = int(u.argmax()); s.append(j); u = np.minimum(u, np.linalg.norm(Z - Z[j], axis=1))
    with Pool(3, kur) as H: K = np.concatenate(H.map(bak, [Z[j] + [0, 1.62, 0] for j in s], 4))
    np.save('/tmp/catlak.npy', K); print('bakış', n, 'aralık', len(K), 'bakışlar arası en uzak %.1f m' % u.max()); g = np.floor(K[:, :3] / .6).astype(int); a, ix, c = np.unique(g, axis=0, return_inverse=True, return_counts=True); ix = ix.reshape(-1)
    for q in np.argsort(-c)[:60]: e = K[ix == q]; print('%4d yer %s  bakan %s  en çok %d nokta' % (c[q], np.round(np.median(e[:, :3], 0), 2), np.round(e[len(e) // 2, 3:6], 1), e[:, 6].max()))
