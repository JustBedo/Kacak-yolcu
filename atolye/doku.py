# Doku boyama: parçaların UV alanında yer, normal, eğrilik, kapanma haritaları çıkarılır; malzemeler bunların üstüne hesapla boyanır
from arac import *
from scipy import ndimage as ndi
import cv2, trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
@nb.njit(cache=True, fastmath=True)
def _raster(uv, at, W, H, D, M):
    K = at.shape[2]
    for t in range(len(uv)):
        x0, y0, x1, y1, x2, y2 = uv[t, 0, 0] * W, uv[t, 0, 1] * H, uv[t, 1, 0] * W, uv[t, 1, 1] * H, uv[t, 2, 0] * W, uv[t, 2, 1] * H; a = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(a) < 1e-12: continue
        X0, X1, Y0, Y1 = max(0, int(min(x0, x1, x2) - 1)), min(W - 1, int(max(x0, x1, x2) + 1)), max(0, int(min(y0, y1, y2) - 1)), min(H - 1, int(max(y0, y1, y2) + 1)); L = max(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5, ((x2 - x0) ** 2 + (y2 - y0) ** 2) ** .5, ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5); tol = -.71 * L / abs(a)
        for j in range(Y0, Y1 + 1):
            for i in range(X0, X1 + 1):
                px, py = i + .5, j + .5; b = ((px - x0) * (y2 - y0) - (x2 - x0) * (py - y0)) / a; c = ((x1 - x0) * (py - y0) - (px - x0) * (y1 - y0)) / a; d = 1 - b - c; m = min(b, c, d)
                if m < tol: continue
                w = 1. if m >= -1e-6 else .5 + .4 * (m / -tol) * -1
                if w <= M[j, i]: continue
                M[j, i] = w; b2, c2, d2 = max(b, 0.), max(c, 0.), max(d, 0.); s = b2 + c2 + d2
                for k in range(K): D[j, i, k] = (at[t, 0, k] * d2 + at[t, 1, k] * b2 + at[t, 2, k] * c2) / s
def raster(uv, at, W, H=None): H = H or W; D = np.zeros((H, W, at.shape[2]), np.float32); M = np.zeros((H, W), np.float32); _raster(uv.astype(np.float64), at.astype(np.float32), W, H, D, M); return D, M > 0
@nb.njit(cache=True, fastmath=True)
def _gur(p, f, okt, tohum, kal):
    """eğimli gürültü; her katman uzayda döndürülür ki ızgara çizgisi görünmesin"""
    n = len(p); o = np.zeros(n, np.float32)
    for i in range(n):
        u, s = 1., 0.; px, py, pz = p[i, 0] * f, p[i, 1] * f, p[i, 2] * f
        for q in range(okt):
            px, py, pz = .80 * py + .60 * pz, -.80 * px + .36 * py - .48 * pz, -.60 * px - .48 * py + .64 * pz
            x, y, z = px + tohum * 7.31 + q * 13.17, py + tohum * 3.73 + q * 5.39, pz + tohum * 1.97 + q * 9.71; X, Y, Z = np.floor(x), np.floor(y), np.floor(z); a, b, c = x - X, y - Y, z - Z; a2, b2, c2 = a * a * a * (a * (a * 6 - 15) + 10), b * b * b * (b * (b * 6 - 15) + 10), c * c * c * (c * (c * 6 - 15) + 10); r = 0.
            for dx in range(2):
                for dy in range(2):
                    for dz in range(2):
                        h = np.uint32(np.uint32(int(X) + dx) * np.uint32(73856093)) ^ np.uint32(np.uint32(int(Y) + dy) * np.uint32(19349663)) ^ np.uint32(np.uint32(int(Z) + dz) * np.uint32(83492791)); h = np.uint32((h ^ (h >> np.uint32(16))) * np.uint32(2246822507)); h = np.uint32((h ^ (h >> np.uint32(13))) * np.uint32(3266489909)); h = h ^ (h >> np.uint32(16)); k = h & np.uint32(15); u1 = a - dx; v1 = b - dy; w1 = c - dz
                        G = u1 if k < 8 else v1; Q = v1 if k < 4 else (u1 if (k == 12 or k == 14) else w1); val = (G if k & np.uint32(1) == 0 else -G) + (Q if k & np.uint32(2) == 0 else -Q); r += val * (a2 if dx else 1 - a2) * (b2 if dy else 1 - b2) * (c2 if dz else 1 - c2)
            s += r * u; u *= kal; px *= 2.03; py *= 2.03; pz *= 2.03
        o[i] = s
    return o
def gurultu(p, boy, okt=4, tohum=0, kal=.5):
    """boy: metre cinsinden desen büyüklüğü. Sonuç yaklaşık -1..1"""
    s = p.shape[:-1]; return _gur(p.reshape(-1, 3).astype(np.float64), 1 / boy, okt, tohum, kal).reshape(s) * 1.5
def yum(a, b, x): t = np.clip((x - a) / (b - a if b != a else 1e-9), 0, 1); return t * t * (3 - 2 * t)
def kar(a, b, t): t = np.asarray(t)[..., None] if np.ndim(a) and np.ndim(t) and np.shape(a) != np.shape(t) else t; return a * (1 - t) + b * t
def srgb(h):
    if isinstance(h, str): h = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    h = np.array(h, np.float32); return np.where(h <= .04045, h / 12.92, ((h + .055) / 1.055) ** 2.4).astype(np.float32)
def srgbYaz(a): a = np.clip(a, 0, 1); return np.where(a <= .0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055)
def egrilik(o):
    """köşe başına dışbükeylik (1/m), kenar aşınması için"""
    v = noktalar(o).astype(float); n = normaller(o); e = kenarlar(o); d = v[e[:, 1]] - v[e[:, 0]]; l = np.linalg.norm(d, axis=1) + 1e-9; k = ((n[e[:, 1]] - n[e[:, 0]]) * d).sum(1) / l ** 2; a = np.zeros(len(v)); w = np.zeros(len(v)); np.add.at(a, e[:, 0], k); np.add.at(a, e[:, 1], k); np.add.at(w, e[:, 0], 1); np.add.at(w, e[:, 1], 1); return a / np.maximum(w, 1)
def _oku3(t, n): a = np.empty(n * 3, np.float32); t.data.foreach_get('vector', a); return a.reshape(-1, 3)
def veri(o, uvad='UVMap'):
    """üçgen köşeleri: yer, normal, uv, metre, eğrilik, malzeme no"""
    m = o.data; m.calc_loop_triangles(); n = len(m.loop_triangles); L = np.empty(n * 3, np.int32); m.loop_triangles.foreach_get('loops', L); V = np.empty(n * 3, np.int32); m.loop_triangles.foreach_get('vertices', V); mi = np.empty(n, np.int32); m.loop_triangles.foreach_get('material_index', mi)
    cn = np.empty(len(m.loops) * 3, np.float32); m.corner_normals.foreach_get('vector', cn); cn = cn.reshape(-1, 3); v = noktalar(o, True)
    def uvs(a): u = np.empty(len(m.loops) * 2, np.float32); m.uv_layers[a].uv.foreach_get('vector', u); return u.reshape(-1, 2)
    U = uvs(uvad); Q = uvs('metre') if 'metre' in m.uv_layers else U; Y = uvs('yer') if 'yer' in m.uv_layers else Q; 
    def oz(ad, bos): t = m.attributes.get(ad); a = np.full((len(v), 3), bos, np.float32); (t.data.foreach_get('vector', a.ravel()) if 0 else None); return (_oku3(t, len(v)) if t else a)[V].reshape(-1, 3, 3)
    return dict(df=np.concatenate([oz('df0', 9.), oz('df1', 9.)], 2), ds=np.concatenate([oz('ds0', 0.), oz('ds1', 0.)], 2), yr=Y[L].reshape(-1, 3, 2), p=v[V].reshape(-1, 3, 3), n=cn[L].reshape(-1, 3, 3), uv=U[L].reshape(-1, 3, 2), mt=Q[L].reshape(-1, 3, 2), k=egrilik(o)[V].reshape(-1, 3), m=mi, F=V.reshape(-1, 3), V=v)
def _aoIs(a):
    P, N, V, F, isin, uz_, tohum = a; m = trimesh.Trimesh(V, F, process=False); R = RayMeshIntersector(m); rs = np.random.default_rng(tohum); n = len(P); s = np.zeros(n, np.float32); t = np.where(np.abs(N[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]]); x = birim(np.cross(N, t)); y = np.cross(N, x)
    for i in range(isin):
        u1, u2 = (i + rs.random(n)) / isin, rs.random(n); r = np.sqrt(u1); f = u2 * 6.2832; d = x * (r * np.cos(f))[:, None] + y * (r * np.sin(f))[:, None] + N * np.sqrt(1 - u1)[:, None]; idx = R.intersects_first(P + N * .0012, d); k = idx >= 0
        if uz_ and k.any(): c = V[F[idx[k]]].mean(1); q = np.linalg.norm(c - P[k], axis=1); s[k] += np.clip(1 - q / uz_, 0, 1) ** .5
        else: s[k] += 1
    return 1 - s / isin
def kapanma(P, N, V, F, isin=48, uz_=.35):
    """yarım küre ışınlarıyla kapanma (AO), 4 çekirdek"""
    from multiprocessing import get_context
    k = np.array_split(np.arange(len(P)), 4)
    with get_context('fork').Pool(4) as h: r = h.map(_aoIs, [(P[i], N[i], V, F, isin, uz_, j) for j, i in enumerate(k)])
    return np.concatenate(r)
def dolgu(a, M, pay=24):
    """boş dokuları en yakın dolu komşuyla doldurur (kenar sızması olmasın)"""
    d, i = ndi.distance_transform_edt(~M, return_indices=True); return a[i[0], i[1]]
def yuksekNormal(h, M, pxm):
    """yükseklik haritasından (metre) UV alanında eğim: (dh/du, dh/dv), birimsiz"""
    g = dolgu(h, M); return ndi.sobel(g, 1) / 8 * pxm, ndi.sobel(g, 0) / 8 * pxm
def paketle(l, pay=.004, yon='CARDINAL', sekil='CONCAVE'):
    """nesnelerin 'metre' UV'lerini tek kareye yerleştirir; 'UVMap' = 0..1, dönen: 1 metre kaç birim"""
    for o in l:
        m = o.data
        if 'UVMap' in m.uv_layers: m.uv_layers.remove(m.uv_layers['UVMap'])
        u = m.uv_layers.new(name='UVMap'); a = np.empty(len(m.loops) * 2, np.float32); m.uv_layers['metre'].uv.foreach_get('vector', a); u.uv.foreach_set('vector', a); m.uv_layers.active = u
    sec(*l); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(udim_source='CLOSEST_UDIM', rotate=True, rotate_method=yon, scale=True, merge_overlap=False, margin_method='FRACTION', margin=pay, shape_method=os.environ.get('PAKET', sekil)); bpy.ops.object.mode_set(mode='OBJECT'); r = []
    for o in l:
        m = o.data; a = np.empty(len(m.loops) * 2, np.float32); m.uv_layers['metre'].uv.foreach_get('vector', a); b = np.empty_like(a); m.uv_layers['UVMap'].uv.foreach_get('vector', b); a, b = a.reshape(-1, 2), b.reshape(-1, 2); da, db = np.linalg.norm(np.diff(a, axis=0), axis=1), np.linalg.norm(np.diff(b, axis=0), axis=1); k = da > 1e-5
        if k.any(): r.append(np.median(db[k] / da[k]))
    return float(np.median(r))
def uvAc(o, aci=66, dikis=None, yontem='ANGLE_BASED', olcekle=True):
    """dikişlerden açar, sonra UV'yi gerçek metreye getirir"""
    m = o.data
    if 'metre' in m.uv_layers: m.uv_layers.remove(m.uv_layers['metre'])
    m.uv_layers.new(name='metre'); m.uv_layers.active = m.uv_layers['metre']; sec(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    if dikis is None: bpy.ops.uv.smart_project(angle_limit=aci * D2, island_margin=.01)
    else:
        bpy.ops.object.mode_set(mode='OBJECT'); e = np.zeros(len(m.edges), bool); e[np.asarray(dikis)] = True; a = m.attributes.get('uv_seam') or m.attributes.new('uv_seam', 'BOOLEAN', 'EDGE'); a.data.foreach_set('value', e); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.unwrap(method=yontem, margin=.01)
    bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
    if olcekle:
        d = veri(o, 'metre'); A = np.linalg.norm(np.cross(d['p'][:, 1] - d['p'][:, 0], d['p'][:, 2] - d['p'][:, 0]), axis=1).sum(); u = d['uv']; B = np.abs((u[:, 1, 0] - u[:, 0, 0]) * (u[:, 2, 1] - u[:, 0, 1]) - (u[:, 2, 0] - u[:, 0, 0]) * (u[:, 1, 1] - u[:, 0, 1])).sum(); s = math.sqrt(A / max(B, 1e-12)); a = np.empty(len(m.loops) * 2, np.float32); m.uv_layers['metre'].uv.foreach_get('vector', a); m.uv_layers['metre'].uv.foreach_set('vector', a * s)
    return o
