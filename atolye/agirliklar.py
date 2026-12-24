# Kemik ağırlıkları: hangi parça hangi kemikle hareket eder
from giysi import *
import re
YUMUSAK = {'kumas', 'mont', 'pantolon', 'atki', 'orgu', 'eldiven', 'deri', 'deri2', 'bagcik', 'taban'}
TWIST = ['upperarm_twist_l', 'upperarm_twist_r', 'lowerarm_twist_l', 'lowerarm_twist_r', 'lowerarm_orta_l', 'lowerarm_orta_r'] # orta: bilek dönmesinin yarısı
def kemikler(): R = iskeletVeri()[0]; R = R.get('bones', R); return list(R) + TWIST
def _tek(n, **w):
    K = kemikler(); W = np.zeros((n, len(K)), np.float32)
    for k, q in w.items(): W[:, K.index(k)] = q
    return W
def govdeZ(z):
    """gövde yüksekliğine göre omurga karışımı"""
    K = kemikler(); W = np.zeros((len(z), len(K)), np.float32); a = np.interp(z, [.97, 1.04], [0, 1]); b = np.interp(z, [1.06, 1.13], [0, 1]); c = np.interp(z, [1.12, 1.22], [0, 1]); W[:, K.index('pelvis')] = 1 - a; W[:, K.index('spine_01')] = a * (1 - b); W[:, K.index('spine_02')] = b * (1 - c); W[:, K.index('spine_03')] = b * c; return W
def burulma(v, p, W):
    """dirsek-bilek ve omuz-dirsek boyunca dönmeyi yayar: kol bilekte burulup incelmez"""
    K = kemikler(); W = W.copy()
    for s, m in (('l', 1), ('r', -1)):
        J = KOL * np.array([m, 1, 1]); a, b, c = J
        t = np.clip(((p - b) @ (c - b)) / ((c - b) @ (c - b)), 0, 1); f = np.clip((t - .12) / .80, 0, 1); i, j, h = K.index('lowerarm_' + s), K.index('lowerarm_twist_' + s), K.index('lowerarm_orta_' + s); w = W[:, i].copy(); W[:, i], W[:, h], W[:, j] = w * np.clip(1 - 2 * f, 0, 1), w * (1 - np.abs(2 * f - 1)), w * np.clip(2 * f - 1, 0, 1)
        t = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); f = 1 - np.clip((t - .05) / .75, 0, 1); i, j = K.index('upperarm_' + s), K.index('upperarm_twist_' + s); W[:, j] = W[:, i] * f; W[:, i] *= 1 - f
    return W
def parcaAgirlik(o, v, kim):
    p = noktalar(o).astype(float); n = len(p); ad, mal, grup = o.name, o['mal'], o['grup']; c = p.mean(0); K = kemikler(); yan = 'l' if c[0] > 0 else 'r'
    def yum_(yay=.02, k=8): return np.c_[agirlik(v, p, k, yay), np.zeros((n, len(TWIST)), np.float32)]
    def kati(W): m = W.mean(0, keepdims=True); m[m < .08 * m.max()] = 0; return np.repeat(m / m.sum(), n, 0)
    if mal in ('ten', 'goz'): return _tek(n, head=1)
    if grup == 'alt':
        if re.match(r'(kilif|bkay)', ad):
            if ad.startswith('kilifkol'): f = np.interp(p[:, 2], [.90, 1.0], [0, 1]); return _tek(n, pelvis=f, thigh_r=1 - f)
            return _tek(n, thigh_r=1)
        if re.match(r'(kemer|toka|bmg|bmm|tsg|tsm|atik|arkagoz|arkakapak)', ad) or (kim == 'savunan' and c[2] > .90 and mal not in YUMUSAK): return _tek(n, pelvis=1)
        if re.match(r'(diz[kp]|dkay)', ad): return _tek(n, **{'thigh_' + yan: .5, 'calf_' + yan: .5})
        if re.match(r'cep', ad): return _tek(n, **{'thigh_' + yan: 1})
        if mal in YUMUSAK or ad.startswith('halka'): return yum_()
        return kati(yum_())
    if grup == 'yelek':
        if re.match(r'(ao|omuz|aski)', ad) and np.ptp(p, 0).max() > .16 and c[2] > 1.2 and not ad.startswith('askip'): return yum_(.045, 24)
        if kim == 'savunan': return _tek(n, spine_03=.82, spine_02=.18) if c[2] > 1.08 or np.ptp(p[:, 2]) > .2 else kati(govdeZ(p[:, 2]))
        if ad.startswith('abel'): return govdeZ(p[:, 2] * 0 + 1.13)
        if c[2] > 1.25: return kati(yum_(.045, 24))
        return kati(govdeZ(p[:, 2] * 0 + (1.17 if c[1] < 0 else 1.11)))
    # üst takım
    if kim == 'savunan' and c[2] > 1.53 and mal not in YUMUSAK: return _tek(n, head=1)
    if ad.startswith('kapuson'): return yum_(.05, 40)
    if ad.startswith('atki'): return yum_(.05, 40)
    if ad.startswith(('kol', 'mcep')): return kati(yum_(.04, 24))
    if ad.startswith('eklem'): return yum_(.012, 8) # boğum koruyucusu parmaklarla birlikte esner
    if ad.startswith(('fermuar', 'mkap', 'yakabant')): return yum_(.02, 8)
    if mal in YUMUSAK: return yum_()
    return kati(yum_())
def agirlikVer(L, v, kim, kalan=4):
    K = kemikler()
    for o in L:
        p = noktalar(o).astype(float); W = burulma(v, p, parcaAgirlik(o, v, kim)); i = np.argsort(-W, 1)[:, kalan:]; np.put_along_axis(W, i, 0, 1); W /= np.maximum(W.sum(1, keepdims=True), 1e-9); o.vertex_groups.clear()
        for j in np.nonzero(W.max(0) > .004)[0]:
            g = o.vertex_groups.new(name=K[j]); w = W[:, j]; q = np.nonzero(w > .004)[0]; d = {}
            for t, u in zip(q.tolist(), np.round(w[q], 3).tolist()): d.setdefault(u, []).append(t)
            for u, t in d.items(): g.add(t, u, 'REPLACE')
