# Hareketler: CC0 kliplerden (Mesh2Motion) okuma, kendi iskeletimize aktarma, IK
import json, struct, meshoptimizer as mo
from oynat import *
AN = '/home/user/kaynak4/anim/'; TIP = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; BOY = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
def qmat(q):
    x, y, z, w = np.moveaxis(np.asarray(q, float), -1, 0); return np.stack([np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], -1), np.stack([2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], -1), np.stack([2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1)], -2)
def matq(M):
    """dönme matrisi -> dördey (x,y,z,w), toplu"""
    M = np.asarray(M, float); s = M.shape[:-2]; M = M.reshape(-1, 3, 3); K = np.empty((len(M), 4, 4)); a, b, c = M[:, 0, 0], M[:, 1, 1], M[:, 2, 2]; K[:, 0, 0] = a - b - c; K[:, 1, 1] = b - a - c; K[:, 2, 2] = c - a - b; K[:, 3, 3] = a + b + c; K[:, 0, 1] = K[:, 1, 0] = M[:, 1, 0] + M[:, 0, 1]; K[:, 0, 2] = K[:, 2, 0] = M[:, 2, 0] + M[:, 0, 2]; K[:, 1, 2] = K[:, 2, 1] = M[:, 2, 1] + M[:, 1, 2]; K[:, 3, 0] = K[:, 0, 3] = M[:, 2, 1] - M[:, 1, 2]; K[:, 3, 1] = K[:, 1, 3] = M[:, 0, 2] - M[:, 2, 0]; K[:, 3, 2] = K[:, 2, 3] = M[:, 1, 0] - M[:, 0, 1]; w, V = np.linalg.eigh(K / 3); q = V[:, :, -1]; q *= np.where(q[:, 3:] < 0, -1, 1); return q.reshape(*s, 4)
def slerp(a, b, t):
    a, b = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float)); t = np.asarray(t, float); d = (a * b).sum(-1, keepdims=True); b = np.where(d < 0, -b, b); d = np.abs(d).clip(0, 1); o = np.arccos(d); so = np.sin(o); t = t[..., None] if t.ndim else t; k = so < 1e-5; so = np.where(k, 1, so); r = np.where(k, a + (b - a) * t, (np.sin((1 - t) * o) * a + np.sin(t * o) * b) / so); return r / np.linalg.norm(r, axis=-1, keepdims=True)
def eks(e, a):
    e = birim(np.asarray(e, float)); a = np.asarray(a, float); c, s = np.cos(a), np.sin(a); x, y, z = np.moveaxis(np.broadcast_to(e, a.shape + (3,)), -1, 0); return np.stack([np.stack([c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s], -1), np.stack([y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s], -1), np.stack([z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)], -1)], -2)
def enaz(a, b):
    """a yönünü b yönüne götüren en kısa dönme"""
    a, b = birim(np.asarray(a, float)), birim(np.asarray(b, float)); v = np.cross(a, b); c = (a * b).sum(-1); s = np.linalg.norm(v, axis=-1); e = np.where((s > 1e-8)[..., None], v / np.maximum(s, 1e-12)[..., None], np.array([1., 0, 0])); return eks(e, np.arctan2(s, c))
def ikiEksen(u, v):
    """birinci sütun u, ikinci v'ye en yakın dik"""
    u = birim(np.asarray(u, float)); w = birim(np.cross(u, v)); return np.stack([u, np.cross(w, u), w], -1)
class Glb:
    def __init__(s, yol):
        b = open(yol, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; s.j = json.loads(b[20:20 + n]); s.b = b[28 + n:]; s._v = {}
    def gorunum(s, i):
        if i in s._v: return s._v[i]
        v = s.j['bufferViews'][i]; e = v.get('extensions', {}).get('EXT_meshopt_compression')
        if not e: r = s.b[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
        else:
            d = np.frombuffer(s.b, np.uint8, e['byteLength'], e.get('byteOffset', 0)); r = np.zeros(e['count'] * e['byteStride'], np.uint8); L = mo.decoder.lib if hasattr(mo.decoder, 'lib') else None; import ctypes
            from meshoptimizer._loader import lib; assert lib.meshopt_decodeVertexBuffer(r.ctypes.data_as(ctypes.c_void_p), ctypes.c_size_t(e['count']), ctypes.c_size_t(e['byteStride']), d.copy().ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)), ctypes.c_size_t(len(d))) == 0
            f = {'QUATERNION': 'meshopt_decodeFilterQuat', 'EXPONENTIAL': 'meshopt_decodeFilterExp', 'OCTAHEDRAL': 'meshopt_decodeFilterOct'}.get(e.get('filter', 'NONE'))
            if f: g = getattr(lib, f); g.restype = None; g(r.ctypes.data_as(ctypes.c_void_p), ctypes.c_size_t(e['count']), ctypes.c_size_t(e['byteStride']))
            r = r.tobytes()
        s._v[i] = r; return r
    def oku(s, i):
        a = s.j['accessors'][i]; d = np.dtype(TIP[a['componentType']]); k = BOY[a['type']]; v = s.j['bufferViews'][a['bufferView']]; st = v.get('byteStride') or v.get('extensions', {}).get('EXT_meshopt_compression', {}).get('byteStride') or d.itemsize * k; r = np.frombuffer(s.gorunum(a['bufferView']), np.uint8); o = a.get('byteOffset', 0); st = st if v.get('byteStride') or a['count'] > 1 and st >= d.itemsize * k else d.itemsize * k; q = np.stack([r[o + n * st:o + n * st + d.itemsize * k] for n in range(a['count'])]); q = np.frombuffer(q.tobytes(), d).reshape(a['count'], k).astype(np.float64)
        if a.get('normalized') and d.kind != 'f': q = np.maximum(q / np.iinfo(d).max, -1)
        return q
YZ = np.array([[1., 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]) # glTF (y yukarı) -> bizim eksen (z yukarı)
def klipOku(ad, fps=30):
    """{ad: kemikler, G: (kare, kemik, 4,4) dünya, G0: bağlama pozu}"""
    g = Glb(AN + ad + '.glb'); N = g.j['nodes']; eb = np.full(len(N), -1)
    for i, n in enumerate(N):
        for c in n.get('children', []): eb[c] = i
    A = g.j['animations'][0]; son = max(g.oku(q['input'])[-1, 0] for q in A['samplers']); F = int(round(son * fps)) + 1; t = np.arange(F) / fps; T = np.array([n.get('translation', [0, 0, 0]) for n in N], float); R = np.array([n.get('rotation', [0, 0, 0, 1]) for n in N], float); S = np.array([n.get('scale', [1, 1, 1]) for n in N], float); Tt, Rt, St = [np.repeat(a[None], F, 0) for a in (T, R, S)]
    for c in A['channels']:
        q = A['samplers'][c['sampler']]; k = g.oku(q['input'])[:, 0]; v = g.oku(q['output']); i = c['target']['node']; p = c['target']['path']; j = np.clip(np.searchsorted(k, t, 'right') - 1, 0, max(len(k) - 2, 0)); u = np.clip((t - k[j]) / np.maximum(k[np.minimum(j + 1, len(k) - 1)] - k[j], 1e-6), 0, 1); a, b = v[j], v[np.minimum(j + 1, len(k) - 1)]
        if p == 'rotation': Rt[:, i] = slerp(a, b, u)
        elif p == 'translation': Tt[:, i] = a + (b - a) * u[:, None]
        elif p == 'scale': St[:, i] = a + (b - a) * u[:, None]
    def dunya(T, R, S):
        L = np.zeros(T.shape[:-1] + (4, 4)); L[..., :3, :3] = qmat(R) * S[..., None, :]; L[..., :3, 3] = T; L[..., 3, 3] = 1; G = np.empty_like(L); sira = []; k = [i for i in range(len(N)) if eb[i] < 0]
        while k: i = k.pop(0); sira.append(i); k += [j for j in range(len(N)) if eb[j] == i]
        for i in sira: G[..., i, :, :] = L[..., i, :, :] if eb[i] < 0 else G[..., eb[i], :, :] @ L[..., i, :, :]
        return YZ @ G
    sk = g.j['skins'][0]; ib = g.oku(sk['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); G0 = np.zeros((len(N), 4, 4)); G0[:] = np.eye(4); G0[sk['joints']] = np.linalg.inv(ib); return dict(ad=[n.get('name', '') for n in N], G=dunya(Tt, Rt, St), G0=YZ @ G0, eb=eb, fps=fps)
PARMAK = ('thumb', 'index', 'middle', 'ring', 'pinky')
COCUK = {'pelvis': 'spine_01', 'spine_01': 'spine_02', 'spine_02': 'spine_03', 'spine_03': 'neck_01', 'neck_01': 'head'}
for _s in 'lr':
    COCUK.update({f'{a}_{_s}': f'{b}_{_s}' for a, b in (('clavicle', 'upperarm'), ('upperarm', 'lowerarm'), ('lowerarm', 'hand'), ('hand', 'middle_01'), ('thigh', 'calf'), ('calf', 'foot'), ('foot', 'ball'))})
    for _p in PARMAK: COCUK.update({f'{_p}_0{k}_{_s}': f'{_p}_0{k + 1}_{_s}' for k in (1, 2)})
ZEMIN = .030 # bot tabanı: model sıfırının altında kalan pay
def hizala(I, G0, no):
    """bizim dinlenme pozumuzu kaynağın T pozuna getiren dönmeler (kemik başına)"""
    A = np.tile(np.eye(3), (I.n, 1, 1)); pt = I.M[:, :3, 3]; ps = lambda k: G0[no[k]][:3, 3]; t = lambda k: pt[I.no[k]]
    for s, m in (('l', 1), ('r', -1)):
        f = lambda a, b, yt, ys: ikiEksen(ps(b) - ps(a), ys) @ ikiEksen(t(b) - t(a), yt).T
        ht = np.cross(t(f'lowerarm_{s}') - t(f'upperarm_{s}'), t(f'hand_{s}') - t(f'lowerarm_{s}')); hs = np.array([0, 0, -1.]) * m
        A[I.no[f'upperarm_{s}']] = f(f'upperarm_{s}', f'lowerarm_{s}', ht, hs); A[I.no[f'lowerarm_{s}']] = f(f'lowerarm_{s}', f'hand_{s}', ht, hs)
        vt, vs = t(f'index_01_{s}') - t(f'pinky_01_{s}'), ps(f'index_01_{s}') - ps(f'pinky_01_{s}'); H = f(f'hand_{s}', f'middle_01_{s}', vt, vs); A[I.no[f'hand_{s}']] = H
        for p in PARMAK:
            for k in (1, 2, 3):
                a = f'{p}_0{k}_{s}'; dt = I.uc[I.no[a]] - t(a) if k == 3 else t(f'{p}_0{k + 1}_{s}') - t(a); b = f'{p}_04_leaf_{s}' if k == 3 else f'{p}_0{k + 1}_{s}'; A[I.no[a]] = enaz(H @ dt, ps(b) - ps(a)) @ H
        x = np.array([1., 0, 0]); A[I.no[f'thigh_{s}']] = f(f'thigh_{s}', f'calf_{s}', x, x); A[I.no[f'calf_{s}']] = f(f'calf_{s}', f'foot_{s}', x, x); z = np.array([0, 0, 1.]); d = lambda v: np.array([v[0], v[1], 0]); F = ikiEksen(d(ps(f'ball_{s}') - ps(f'foot_{s}')), z) @ ikiEksen(d(t(f'ball_{s}') - t(f'foot_{s}')), z).T; A[I.no[f'foot_{s}']] = A[I.no[f'ball_{s}']] = F
    return A
def ileri(I, R, kok):
    """R: (kare, kemik, 3,3) dünya dönmeleri, kok: (kare,3) pelvis yeri -> dünya matrisleri"""
    F = len(R); G = np.zeros((F, I.n, 4, 4)); G[..., 3, 3] = 1; G[:, :, :3, :3] = R; pl = I.no['pelvis']
    for i in I.sira:
        e = I.eb[i]
        if i == pl: G[:, i, :3, 3] = kok
        elif e < 0: G[:, i, :3, 3] = 0
        else: G[:, i, :3, 3] = G[:, e, :3, 3] + np.einsum('fij,j->fi', R[:, e], I.L[i][:3, 3])
    return G
def ikiKemik(a, b, c, hedef, kutup=None):
    """kalça/omuz a, diz/dirsek b, uç c. Hedefe ulaşan yeni (b, c) yerleri; bükülme düzlemi korunur"""
    l1, l2 = np.linalg.norm(b - a, axis=-1), np.linalg.norm(c - b, axis=-1); d = hedef - a; u = np.linalg.norm(d, axis=-1); u2 = np.clip(u, np.abs(l1 - l2) + 1e-4, (l1 + l2) * .9995); e = d / np.maximum(u, 1e-9)[..., None]; k = (b - a) if kutup is None else kutup; k = k - (k * e).sum(-1, keepdims=True) * e; k = birim(k); ca = np.clip((l1 ** 2 + u2 ** 2 - l2 ** 2) / (2 * l1 * u2), -1, 1); return a + e * (l1 * ca)[..., None] + k * (l1 * np.sqrt(1 - ca ** 2))[..., None], a + e * u2[..., None]
def ikUygula(I, G, ust, alt, uc, hedef, kutup=None, ucDon=None):
    """G üzerinde iki kemikli IK: (kare, ...). ucDon: uç kemiğin istenen dünya dönmesi"""
    a, b, c = [G[:, I.no[k], :3, 3].copy() for k in (ust, alt, uc)]; b2, c2 = ikiKemik(a, b, c, hedef, kutup); n0 = np.cross(b - a, c - b); n1 = np.cross(b2 - a, c2 - b2); n0 = np.where(np.linalg.norm(n0, axis=-1, keepdims=True) < 1e-7, np.array([1., 0, 0]), n0); n1 = np.where(np.linalg.norm(n1, axis=-1, keepdims=True) < 1e-7, n0, n1); Q1 = ikiEksen(b2 - a, n1) @ np.swapaxes(ikiEksen(b - a, n0), -1, -2); Q2 = ikiEksen(c2 - b2, n1) @ np.swapaxes(ikiEksen(c - b, n0), -1, -2); R = G[:, :, :3, :3].copy(); eski = R[:, I.no[uc]].copy(); R[:, I.no[ust]] = Q1 @ R[:, I.no[ust]]; R[:, I.no[alt]] = Q2 @ R[:, I.no[alt]]; yeni = eski if ucDon is None else ucDon
    D = yeni @ np.swapaxes(eski, -1, -2); alt_ = torunlar(I, I.no[uc])
    for j in alt_: R[:, j] = D @ R[:, j]
    R[:, I.no[uc]] = yeni; return ileri(I, R, G[:, I.no['pelvis'], :3, 3])
def torunlar(I, i):
    r, g = [], [i]
    while g: k = g.pop(); c = [j for j in range(I.n) if I.eb[j] == k]; r += c; g += c
    return r
def burulmaYaz(I, G):
    """burulma kemikleri: ön kol eli, üst kol omzu izler"""
    R = G[:, :, :3, :3]
    for s in 'lr':
        i, j, h = I.no['lowerarm_' + s], I.no['lowerarm_twist_' + s], I.no['hand_' + s]; g0 = I.M[i][:3, :3]; D = np.swapaxes(R[:, i] @ g0.T, -1, -2) @ (R[:, h] @ I.M[h][:3, :3].T); e = birim(I.M[h][:3, 3] - I.M[i][:3, 3]); q = matq(D); t = 2 * np.arctan2((q[..., :3] * e).sum(-1), q[..., 3]); t = (t + np.pi) % (2 * np.pi) - np.pi; R[:, j] = R[:, i] @ g0.T @ eks(e, t) @ I.M[j][:3, :3]; h2 = I.no['lowerarm_orta_' + s]; R[:, h2] = R[:, i] @ g0.T @ eks(e, t / 2) @ I.M[h2][:3, :3]
        i, j, c = I.no['upperarm_' + s], I.no['upperarm_twist_' + s], I.no['clavicle_' + s]; g0 = I.M[i][:3, :3]; D = np.swapaxes(R[:, c] @ I.M[c][:3, :3].T, -1, -2) @ (R[:, i] @ g0.T); e = birim(I.M[I.no['lowerarm_' + s]][:3, 3] - I.M[i][:3, 3]); S = enaz(np.broadcast_to(e, (len(D), 3)), D @ e); R[:, j] = R[:, c] @ I.M[c][:3, :3].T @ S @ g0
    return ileri(I, R, G[:, I.no['pelvis'], :3, 3])
def aktar(I, k, ayakIK=True):
    no = {a: i for i, a in enumerate(k['ad'])}; A = hizala(I, k['G0'], no); F = len(k['G']); R = np.zeros((F, I.n, 3, 3)); R[:] = I.M[:, :3, :3]
    for b in I.ad:
        if b not in no or b == 'Root': continue
        i = I.no[b]; s = k['G'][:, no[b], :3, :3]; s = s / np.linalg.norm(s, axis=-2, keepdims=True); R[:, i] = s @ k['G0'][no[b]][:3, :3].T @ A[i] @ I.M[i][:3, :3]
    p0 = k['G0'][no['pelvis']][:3, 3]; h = lambda z, a: z[a][:3, 3]; olc = (I.M[I.no['thigh_l']][2, 3] - I.M[I.no['foot_l']][2, 3]) / (h(k['G0'], no['thigh_l'])[2] - h(k['G0'], no['foot_l'])[2]); kok = (k['G'][:, no['pelvis'], :3, 3] - p0) * olc + I.M[I.no['pelvis']][:3, 3]; kok[:, 2] += ZEMIN; G = ileri(I, R, kok)
    if ayakIK:
        for s in 'lr':
            f = 'foot_' + s; a = k['G'][:, no[f], :3, 3]; q = kok + (a - k['G'][:, no['pelvis'], :3, 3]) * olc; q[:, 2] = I.M[I.no[f]][2, 3] + ZEMIN + (a[:, 2] - h(k['G0'], no[f])[2]) * olc; G = ikUygula(I, G, 'thigh_' + s, 'calf_' + s, f, q)
    return burulmaYaz(I, G)
if __name__ == '__main__':
    import sys, time; I = Iskelet(); K = Karakter(sys.argv[1], 's_' if sys.argv[1] == 'saldiran' else ''); L = []; t0 = time.time()
    for ad in sys.argv[2].split(','):
        G = aktar(I, klipOku(ad)); n = 8; o = ZEMIN
        for f in np.linspace(0, len(G) - 1, n).astype(int): P, N = K.poz(I, G[f]); c = G[f, I.no['pelvis'], :3, 3]; L.append(kare([(P, N, K.r, K.f)], float(sys.argv[3]) if len(sys.argv) > 3 else 35, hedef=(c[0], c[1], .85), w=250, h=430))
    tablo(L, '/tmp/h.jpg', 8); print('süre', time.time() - t0)
