# Atölye çıktılarını oyun projesine aktarır: örgü, iskelet, hareket (.bin) ve dokular
# Eksenler: atölye z yukarı, -y ileri, +x sol  ->  oyun y yukarı, -z ileri, +x sağ
import numpy as np, json, os, sys, shutil, cv2
CIKTI = '/home/user/yeni/cikti/'; OYUN = '/home/user/yeni/oyun/'
C = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float); C4 = np.eye(4); C4[:3, :3] = C
def yaz(ad, bilgi, diziler):
    """kutu: BSK1, başlık uzunluğu, başlık (json), 4 bayta hizalı ham diziler"""
    B, k = [], 0; T = {}
    for a, x in diziler.items():
        x = np.ascontiguousarray(x); x = x.astype('<f4') if x.dtype.kind == 'f' else x.astype('<i4'); T[a] = dict(tur='f' if x.dtype.kind == 'f' else 'i', bas=k, say=int(x.size)); b = x.tobytes(); B.append(b); k += len(b)
    h = json.dumps(dict(bilgi, dizi=T), ensure_ascii=False).encode(); h += b' ' * (-len(h) % 4)
    with open(OYUN + f'ham/{ad}.bin', 'wb') as f: f.write(b'BSK1' + np.uint32(len(h)).tobytes() + h); [f.write(b) for b in B]
    return k
_I = {}
def iskelet():
    if not _I:
        q = np.load(CIKTI + 'iskelet.npz'); eb = q['ebeveyn']; n = len(eb); s = []; g = [i for i in range(n) if eb[i] < 0]
        while g: i = g.pop(0); s.append(i); g += [j for j in range(n) if eb[j] == i]
        y = np.empty(n, int); y[s] = np.arange(n); _I.update(sira=np.array(s), yeni=y, ad=[str(q['ad'][i]) for i in s], eb=[int(y[eb[i]]) if eb[i] >= 0 else -1 for i in s], M=q['M'][s])
    return _I
def iskeletYaz():
    I = iskelet(); M = C4 @ I['M']; eb = I['eb']; L = np.array([M[i] if eb[i] < 0 else np.linalg.inv(M[eb[i]]) @ M[i] for i in range(len(eb))]); yaz('iskelet', dict(tur='iskelet', ad=I['ad'], ebeveyn=eb), dict(yerel=L[:, :3].reshape(-1), dunya=M[:, :3].reshape(-1))); print('iskelet', len(eb))
def parca(q, on, uv):
    d = dict(p=q[on + 'p'] @ C.T, n=q[on + 'n'] @ C.T, t=np.c_[q[on + 't'][:, :3] @ C.T, q[on + 't'][:, 3]]); u = q[on + uv]; d['u'] = np.c_[u[:, 0], 1 - u[:, 1]]; d['f'] = q[on + 'f'][:, ::-1] # oyunda ön yüz saat yönünde
    if on + 'c' in q: d['c'] = q[on + 'c'] # kaplama bölgeleri
    if on + 'k' in q: d['k'] = iskelet()['yeni'][q[on + 'k'].astype(int)]; w = q[on + 'w'].astype(np.float64); d['w'] = w / w.sum(1, keepdims=True)
    return d
def iceAyar(yol, normal=False, sikistir=True, kip=None):
    """dokunun içe alma ayarı: ekran kartı sıkıştırması (BC7 / BC5), küçük kopyalar"""
    y = yol + '.import'; ist = {'compress/mode': kip if kip is not None else 2 if sikistir else 0, 'compress/high_quality': str(not normal).lower(), 'compress/normal_map': 1 if normal else 2, 'mipmaps/generate': 'true', 'detect_3d/compress_to': 0, 'roughness/mode': 1 if normal else 0}
    if os.path.exists(y):
        s = open(y).read(); import re
        for a, b in ist.items(): s = re.sub(rf'^{a}=.*$', f'{a}={b}', s, flags=re.M)
    else: s = '[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\n' + ''.join(f'{a}={b}\n' for a, b in ist.items())
    open(y, 'w').write(s)
def doku(kay, hed):
    for t in ('renk', 'orm', 'nor'): y = OYUN + f'doku/{hed}_{t}.png'; shutil.copyfile(CIKTI + f'{kay}_{t}.png', y); iceAyar(y, t == 'nor')
KOL = ((-.4, 1.), (0., .97), (.25, .865), (.6, .84), (1., .82), (1.25, .875), (1.6, .92), (1.88, 1.), (3., 1.)) # omuz 0, dirsek 1, bilek 2: giysi kolunun kalan kalınlığı
def incelt(q, g):
    """benzetimden şişkin çıkan giysi kollarını kemiğe doğru toplar; gövdeye ve eldivene doğru söner"""
    I = iskelet(); no = I['ad'].index; p, n = q[g + 'p'].astype(float), q[g + 'n'].astype(float); k = I['yeni'][q[g + 'k'].astype(int)]; w = q[g + 'w'] / q[g + 'w'].sum(1, keepdims=True)
    for y in 'lr':
        S, E, B = [I['M'][no(a + y)][:3, 3] for a in ('upperarm_', 'lowerarm_', 'hand_')]; pay = (w * np.isin(k, [i for i, a in enumerate(I['ad']) if 'arm' in a and a.endswith('_' + y)])).sum(1); en = np.full(len(p), 9.); c = p.copy(); s = np.zeros(len(p))
        for j, (A, D) in enumerate(((S, E), (E, B))):
            v = D - A; t = (p - A) @ v / (v @ v); t = np.clip(t, -.6 if j == 0 else 0, 1 if j == 0 else 1.6); x = A + t[:, None] * v; u = np.linalg.norm(p - x, axis=1); m = u < en; en[m] = u[m]; c[m] = x[m]; s[m] = j + t[m]
        f = 1 - (1 - np.interp(s, *np.array(KOL).T)) * np.clip(pay, 0, 1); r = p - c; e = np.where(s[:, None] < 1, E - S, B - E); e = e / np.linalg.norm(e, axis=1, keepdims=True); p = c + r * f[:, None]; nx = (n * e).sum(1, keepdims=True) * e; n = nx + (n - nx) / f[:, None]; n /= np.maximum(1e-9, np.linalg.norm(n, axis=1, keepdims=True))
    q[g + 'p'], q[g + 'n'] = p.astype('f4'), n.astype('f4')
def karakter(kim):
    """DOKU=1: dokuları da taşır (oyundakiler kirisik.py ile sadeleştirildi, üstüne yazılmasın)"""
    q = dict(np.load(CIKTI + f'oyun_{kim}.npz')); D = {}; S = []; o = '' if kim == 'savunan' else 's_'
    for g in ('ust', 'alt', 'yelek'):
        incelt(q, g + '_'); [D.__setitem__(f'{g}_{a}', x) for a, x in parca(q, g + '_', 'uv').items()]; S.append(dict(ad=g, doku=f'{kim}_{g}'))
        if os.environ.get('DOKU'): doku(o + g, f'{kim}_{g}')
    print(kim, yaz(kim, dict(tur='orgu', yuzey=S, kemikli=True, kol=False), D) // 1024, 'KB')
def kollar(kim):
    q = np.load(CIKTI + f'fp_{kim}.npz'); D = {}; S = []
    for g in 'lr': [D.__setitem__(f'{g}_{a}', x) for a, x in parca(q, g + '_', 'uv').items()]; S.append(dict(ad=g, doku=f'fp_{kim}'))
    doku(f'fp_{kim}', f'fp_{kim}'); print('fp', kim, yaz(f'fp_{kim}', dict(tur='orgu', yuzey=S, kemikli=True, kol=True), D) // 1024, 'KB')
def fisekAyir(q):
    """şarjörün ağzındaki fişekler ayrı parça olur: boş şarjörde gizlenir"""
    if 'sarjor_f' not in q: return q
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    p, f = q['sarjor_p'], q['sarjor_f']; _, k = np.unique(np.round(p, 5), axis=0, return_inverse=True); k = k.reshape(-1); g = k[f]; n = k.max() + 1; _, b = connected_components(coo_matrix((np.ones(len(g) * 2), (np.r_[g[:, 0], g[:, 1]], np.r_[g[:, 1], g[:, 2]])), shape=(n, n)), directed=False); bf = b[g[:, 0]]; sec = np.zeros(len(f), bool)
    for c in np.unique(bf): m = bf == c; o = np.sort(np.ptp(p[np.unique(f[m])], axis=0)) * 1000; sec |= m & (8 < o[0] < 14 and 8 < o[1] < 16 and 30 < o[2] < 46)
    if not sec.any(): return q
    r = dict(q); v, y = np.unique(f[sec], return_inverse=True)
    for a in list(q):
        if a.startswith('sarjor_') and a != 'sarjor_f': r['fisek_' + a[7:]] = q[a][v]
    r['fisek_f'] = y.reshape(-1, 3); r['sarjor_f'] = f[~sec]; print('fişek ayrıldı', sec.sum(), 'üçgen'); return r
def parmakYerel(I, q, Q):
    """el ekseninde verilen parmak dönmeleri -> her kemiğin üst kemiğine göre dördeyi (başparmak..serçe, üçer boğum)"""
    from hareket import matq
    R = [I['M'][I['ad'].index('hand_' + q)][:3, :3]] + [Q[1 + i * 3 + j] @ I['M'][I['ad'].index(f'{p}_0{j + 1}_{q}')][:3, :3] for i, p in enumerate(('thumb', 'index', 'middle', 'ring', 'pinky')) for j in range(3)]; L = [R[0 if k % 3 == 0 else k].T @ R[k + 1] for k in range(15)]; return matq(np.array(L)).round(5).tolist()
def silah(ad):
    q = np.load(CIKTI + f'silah_{ad}.npz'); q = fisekAyir({a: q[a] for a in q.files}); G = [a[:-2] for a in q if a.endswith('_f')]
    for g in G: yaz(f's_{ad}_{g}', dict(tur='orgu', yuzey=[dict(ad=g, doku=f'saydam_{g}' if g in ('cam', 'sivi') else f'w_{ad}')], kemikli=False), {f'{g}_{a}': x for a, x in parca(q, g + '_', 'u').items()})
    doku(f'w_{ad}', f'w_{ad}'); N = {a[6:]: (C @ q[a]).round(5).tolist() for a in q if a.startswith('nokta_')}; B = dict(gruplar=G, nokta=N); t = CIKTI + f'tutus_{ad}.npz'
    if 'govde_c' in q: # kaplama: boyalı gruplar ve boyalı yerlerin namlu boyunca aralığı
        z = {g: q[g + '_p'][:, 1] for g in G}; ar = lambda f: [round(float(h(np.concatenate([z[g][f(q[g + '_c'])] for g in G]))), 4) for h in (np.min, np.max)]; B['kap'] = dict(g={g: 1 for g in G if (q[g + '_c'][:, :2] > .5).any()}, m=ar(lambda c: c[:, 0] > .5), t=ar(lambda c: (c[:, :2] > .5).any(1)))
    if os.path.exists(t):
        I = iskelet(); q = np.load(t); no = I['ad'].index; B['elde'] = (np.linalg.inv(q['kabza_H'] @ I['M'][no('hand_r')]) @ C4.T)[:3].reshape(-1).round(6).tolist() # silahın sağ el kemiğindeki yeri
        # sol el kemiğinin silahtaki yeri ve parmakların kendi üst kemiğine göre dönmesi (başkalarının gördüğü tutuş)
        for y, k in (('sol', 'kundak' if 'kundak_H' in q else 'tut_l'), ('sag', 'kabza' if 'kabza_Q' in q else 'tut_r')):
            if k + '_Q' not in q: continue
            if y == 'sol': B['sol'] = (C4 @ q[k + '_H'] @ I['M'][no('hand_l')])[:3].reshape(-1).round(6).tolist()
            B[y + 'p'] = parmakYerel(I, 'l' if y == 'sol' else 'r', q[k + '_Q'])
    json.dump(B, open(OYUN + f'veri/s_{ad}.json', 'w')); print('silah', ad, G)
def baslik(tk):
    """takımın baş ekleri: her biri ayrı örgü, dokuları ortak"""
    q = np.load(CIKTI + f'silah_baslik_{tk}.npz'); G = [a[:-2] for a in q.files if a.endswith('_f')]
    for g in G: yaz(f'b_{g}', dict(tur='orgu', yuzey=[dict(ad=g, doku=f'baslik_{tk}')], kemikli=False), {f'{g}_{a}': x for a, x in parca(q, g + '_', 'u').items()})
    doku(f'baslik_{tk}', f'baslik_{tk}'); print('başlık', tk, G)
def klip(ad, G, fps, dongu, ek=None, olay=None):
    """G: (kare, kemik, 4,4) atölye dünyasında; ek: {silah parçası: (kare,4,4)}; yerel yer + dördey yazılır"""
    from hareket import matq
    I = iskelet(); G = G[:, I['sira']]; eb = np.array(I['eb']); W = C4 @ G; L = W.copy(); m = eb >= 0; L[:, m] = np.linalg.inv(W[:, eb[m]]) @ W[:, m]; q = matq(L[..., :3, :3]); q = surekli(q); D = dict(yer=L[..., :3, 3], don=q); E = []
    for a, x in (ek or {}).items(): y = C4 @ x @ C4.T; D['e_' + a + '_yer'] = y[:, :3, 3]; D['e_' + a + '_don'] = surekli(matq(y[:, :3, :3])[:, None])[:, 0]; E.append(a)
    return yaz('k_' + ad, dict(tur='klip', fps=fps, kare=len(G), dongu=bool(dongu), ek=E, olay=olay or []), D)
def surekli(q):
    q = q.copy()
    for i in range(1, len(q)): t = (q[i] * q[i - 1]).sum(-1) < 0; q[i][t] *= -1
    return q
if __name__ == '__main__':
    os.makedirs(OYUN + 'ham', exist_ok=True)
    for a in sys.argv[1:]:
        t, _, k = a.partition(':'); {'iskelet': lambda k: iskeletYaz(), 'karakter': karakter, 'kollar': kollar, 'silah': silah, 'baslik': baslik}[t](k)
