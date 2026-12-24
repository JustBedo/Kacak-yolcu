# Karambitin ölçüleri: orta çizgi, balçak ve halka (mm). Model ve hareket dosyaları ortak kullanır
import numpy as np
def _birim(a): return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)
def _egri(p, n):
    p = np.asarray(p, float); q = np.concatenate([2 * p[:1] - p[1:2], p, 2 * p[-1:] - p[-2:-1]]); o = []
    for i in range(1, len(q) - 2): t = np.linspace(0, 1, 24, endpoint=False)[:, None]; a, b, c, d = q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    o = np.concatenate(o + [q[-2:-1]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))]; t = np.linspace(0, s[-1], n); return np.stack([np.interp(t, s, o[:, k]) for k in range(o.shape[1])], 1)
ORTA = np.array([(0, 0), (20, -5.0), (42, -9.6), (66, -12.2), (90, -11.4), (107, -7.0), (125, 1.8), (142, 15.5), (156, 33.5), (164, 53.5), (166, 73.5)], float)
_c = _egri(ORTA, 600); _s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_c, axis=0), axis=1))]; UZUN = float(_s[-1]); _t = _birim(np.gradient(_c, axis=0)); _n = np.stack([-_t[:, 1], _t[:, 0]], 1)
def C_(s): return np.stack([np.interp(s, _s, _c[:, i]) for i in (0, 1)], -1)
def T_(s): return _birim(np.stack([np.interp(s, _s, _t[:, i]) for i in (0, 1)], -1))
def N_(s): return _birim(np.stack([np.interp(s, _s, _n[:, i]) for i in (0, 1)], -1))
S_BAL, HALKA_IC, HALKA_DIS = 105., 13.9, 20.2 # balçağın yeri (mm), halka yarıçapları
