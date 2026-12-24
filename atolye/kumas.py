# Kumaş: gövdeyi saran tayttan kesilen parçalar bol kesilir, sonra kendi yazdığımız çözücüyle gerçek kumaş gibi benzetilir. Kıvrımlar buradan gelir.
from insan import *
import numba as nb, scipy.sparse as sp
from scipy.spatial import cKDTree
def komsu(o):
    m = o.data; e = kenarlar(o); n = len(m.vertices); return sp.coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), (n, n)).tocsr()
def kenarlar(o): m = o.data; e = np.empty(len(m.edges) * 2, np.int32); m.edges.foreach_get('vertices', e); return e.reshape(-1, 2)
def yumusat(o, tur=10, lam=.5, maske=None):
    A = komsu(o); d = np.asarray(A.sum(1)).ravel(); P = sp.diags(1 / np.maximum(d, 1)) @ A; v = noktalar(o).astype(float); w = lam if maske is None else (lam * np.asarray(maske, float))[:, None]
    for _ in range(tur): v = v + w * (P @ v - v)
    noktaYaz(o, v)
def normaller(o): o.data.update(); n = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('normal', n); return n.reshape(-1, 3)
def kucult(o, seviye=1, duz=False): m = degis(o, 'SUBSURF', levels=seviye, render_levels=seviye, ad='ks'); m.subdivision_type = 'SIMPLE' if duz else 'CATMULL_CLARK'; uygula(o, 'ks')
def ucgenler(o): m = o.data; m.calc_loop_triangles(); t = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('vertices', t); return t.reshape(-1, 3)
# ---- işaretli uzaklık alanı: gövde ve teçhizat bu alanla çarpıştırılır
class Alan:
    def __init__(s, nesneler, alt, ust, h=.005, bant=.09, sik=.003):
        P, N = [], []; rs = np.random.default_rng(3)
        for o in nesneler:
            v = noktalar(o, True).astype(float); t = ucgenler(o); a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; k = np.all((np.maximum(np.maximum(a, b), c) > np.array(alt) - bant) & (np.minimum(np.minimum(a, b), c) < np.array(ust) + bant), 1); a, b, c, t = a[k], b[k], c[k], t[k]
            n = np.cross(b - a, c - a); al = np.linalg.norm(n, axis=1) / 2; adet = np.maximum(1, np.ceil(al / sik ** 2).astype(int)); i = np.repeat(np.arange(len(a)), adet); r = rs.random((len(i), 2)); q = r.sum(1) > 1; r[q] = 1 - r[q]; vn = normaller(o)[t]
            P.append(a[i] + (b - a)[i] * r[:, :1] + (c - a)[i] * r[:, 1:]); m = vn[i, 0] * (1 - r.sum(1))[:, None] + vn[i, 1] * r[:, :1] + vn[i, 2] * r[:, 1:]; N.append(m / np.maximum(np.linalg.norm(m, axis=1), 1e-9)[:, None])
        P, N = np.concatenate(P), np.concatenate(N); s.agac = cKDTree(P); s.P, s.N = P, N; s.o = np.array(alt, float); s.h = h; s.n = np.ceil((np.array(ust) - alt) / h).astype(int) + 1
        g = np.stack(np.meshgrid(*[np.arange(k) for k in s.n], indexing='ij'), -1).reshape(-1, 3) * h + s.o; s.d = s.uzak(g, bant).astype(np.float32).reshape(s.n)
    def uzak(s, x, bant=.2):
        d, i = s.agac.query(x, workers=4, distance_upper_bound=bant); k = np.isfinite(d); r = np.full(len(x), bant); q = x[k] - s.P[i[k]]; r[k] = np.where((q * s.N[i[k]]).sum(1) < 0, -d[k], d[k]); return r
@nb.njit(fastmath=True, cache=True)
def _ornek(D, o, h, x, y, z):
    a, b, c = (x - o[0]) / h, (y - o[1]) / h, (z - o[2]) / h; i, j, k = int(a), int(b), int(c)
    if i < 0 or j < 0 or k < 0 or i >= D.shape[0] - 1 or j >= D.shape[1] - 1 or k >= D.shape[2] - 1 or a < 0 or b < 0 or c < 0: return 9., 0., 0., 1.
    f, g, e = a - i, b - j, c - k; p000, p100, p010, p110, p001, p101, p011, p111 = D[i, j, k], D[i + 1, j, k], D[i, j + 1, k], D[i + 1, j + 1, k], D[i, j, k + 1], D[i + 1, j, k + 1], D[i, j + 1, k + 1], D[i + 1, j + 1, k + 1]
    x00, x10, x01, x11 = p000 + (p100 - p000) * f, p010 + (p110 - p010) * f, p001 + (p101 - p001) * f, p011 + (p111 - p011) * f; y0, y1 = x00 + (x10 - x00) * g, x01 + (x11 - x01) * g
    gx = ((p100 - p000) * (1 - g) + (p110 - p010) * g) * (1 - e) + ((p101 - p001) * (1 - g) + (p111 - p011) * g) * e; gy = (x10 - x00) * (1 - e) + (x11 - x01) * e; gz = y1 - y0; u = (gx * gx + gy * gy + gz * gz) ** .5 + 1e-9
    return y0 + (y1 - y0) * e, gx / u, gy / u, gz / u
@nb.njit(fastmath=True, cache=True)
def _coz(x, v, w, ei, ej, el, ec, D, o, h, dmin, dmax, kare, alt, dt, gz, surt, sonum, kal, x0, kendiAra, hedefX, hedefW):
    n = len(x); m = len(ei); hh = dt / alt; xp = x.copy(); ta = ec / (hh * hh); boy = n * 2 + 1; bas = np.zeros(boy + 1, np.int32); dizi = np.zeros(n, np.int32); hc = np.zeros(n, np.int32); say = 0
    for f in range(kare):
        for s in range(alt):
            for i in range(n):
                for k in range(3): xp[i, k] = x[i, k]
                if w[i] > 0:
                    v[i, 2] += gz * hh
                    for k in range(3): x[i, k] += v[i, k] * hh
            for q in range(m):
                i, j = ei[q], ej[q]; a = w[i] + w[j]
                if a == 0: continue
                dx, dy, dz = x[i, 0] - x[j, 0], x[i, 1] - x[j, 1], x[i, 2] - x[j, 2]; l = (dx * dx + dy * dy + dz * dz) ** .5 + 1e-12; c = -(l - el[q]) / (a + ta[q]) / l; wi, wj = w[i] * c, w[j] * c
                x[i, 0] += dx * wi; x[i, 1] += dy * wi; x[i, 2] += dz * wi; x[j, 0] -= dx * wj; x[j, 1] -= dy * wj; x[j, 2] -= dz * wj
            for i in range(n):
                if w[i] == 0:
                    if hedefW[i] > 0:
                        for k in range(3): x[i, k] += (hedefX[i, k] - x[i, k]) * hedefW[i]
                    continue
                d, a, b, c = _ornek(D, o, h, x[i, 0], x[i, 1], x[i, 2])
                if d > 8: continue
                if hedefW[i] > 0: # tutunma: kumaş tene sürtünerek yerinde durur, yalnızca yüzey boyunca çeker
                    tx, ty, tz = hedefX[i, 0] - x[i, 0], hedefX[i, 1] - x[i, 1], hedefX[i, 2] - x[i, 2]; nn = tx * a + ty * b + tz * c; g = hedefW[i]; x[i, 0] += (tx - nn * a) * g; x[i, 1] += (ty - nn * b) * g; x[i, 2] += (tz - nn * c) * g
                if d < dmin[i]:
                    u = dmin[i] - d; x[i, 0] += a * u; x[i, 1] += b * u; x[i, 2] += c * u; tx, ty, tz = x[i, 0] - xp[i, 0], x[i, 1] - xp[i, 1], x[i, 2] - xp[i, 2]; nn = tx * a + ty * b + tz * c; tx -= nn * a; ty -= nn * b; tz -= nn * c; tl = (tx * tx + ty * ty + tz * tz) ** .5 + 1e-12; g = min(1., surt * u / tl); x[i, 0] -= tx * g; x[i, 1] -= ty * g; x[i, 2] -= tz * g
                elif d > dmax[i]: u = d - dmax[i]; u *= .5; x[i, 0] -= a * u; x[i, 1] -= b * u; x[i, 2] -= c * u
            say += 1
            if kendiAra and say % kendiAra == 0:
                bas[:] = 0
                for i in range(n): hc[i] = abs((int(np.floor(x[i, 0] / kal)) * 92837111) ^ (int(np.floor(x[i, 1] / kal)) * 689287499) ^ (int(np.floor(x[i, 2] / kal)) * 283923481)) % boy; bas[hc[i]] += 1
                t = 0
                for i in range(boy): t += bas[i]; bas[i] = t
                bas[boy] = t
                for i in range(n): bas[hc[i]] -= 1; dizi[bas[hc[i]]] = i
                for i in range(n):
                    cx, cy, cz = int(np.floor(x[i, 0] / kal)), int(np.floor(x[i, 1] / kal)), int(np.floor(x[i, 2] / kal))
                    for ax in range(cx - 1, cx + 2):
                        for ay in range(cy - 1, cy + 2):
                            for az in range(cz - 1, cz + 2):
                                c = abs((ax * 92837111) ^ (ay * 689287499) ^ (az * 283923481)) % boy
                                for q in range(bas[c], bas[c + 1]):
                                    j = dizi[q]
                                    if j <= i or w[i] + w[j] == 0: continue
                                    dx, dy, dz = x[i, 0] - x[j, 0], x[i, 1] - x[j, 1], x[i, 2] - x[j, 2]; l2 = dx * dx + dy * dy + dz * dz
                                    if l2 >= kal * kal or l2 < 1e-14: continue
                                    rx, ry, rz = x0[i, 0] - x0[j, 0], x0[i, 1] - x0[j, 1], x0[i, 2] - x0[j, 2]; r2 = rx * rx + ry * ry + rz * rz; mn = kal
                                    if r2 < kal * kal * 2.2: continue
                                    l = l2 ** .5; c2 = (mn - l) / l * .5 * .8
                                    if w[i] > 0: x[i, 0] += dx * c2; x[i, 1] += dy * c2; x[i, 2] += dz * c2
                                    if w[j] > 0: x[j, 0] -= dx * c2; x[j, 1] -= dy * c2; x[j, 2] -= dz * c2
            for i in range(n):
                if w[i] > 0:
                    sp2 = 0.
                    for k in range(3): v[i, k] = (x[i, k] - xp[i, k]) / hh * sonum; sp2 += v[i, k] ** 2
                    if sp2 > 9.:
                        g = 3. / sp2 ** .5
                        for k in range(3): v[i, k] *= g
    return x
def benzet(o, alan, pim=None, buyu=None, dmin=.003, dmax=None, kare=60, alt=16, egil=2e-3, kayma=2e-5, gerilme=1e-7, yercekim=1., surt=.6, sonum=.985, kendi=.006, kendiAra=6, tohum=1, titre=.0008, hedef=None, hedefW=None, x0=None, enaz=None):
    """o: kumaş örgüsü (bol kesilmiş hali). pim: sabit köşeler (True). buyu: fn(orta nokta, yön) -> kumaş uzama çarpanı. egil: eğilme yumuşaklığı (büyük = ince kumaş)"""
    t0 = time.time(); x = (noktalar(o) if x0 is None else x0).astype(np.float64).copy(); n = len(x); rs = np.random.default_rng(tohum); R = noktalar(o).astype(np.float64); e = kenarlar(o); m = o.data
    ls = np.empty(len(m.polygons), np.int32); m.polygons.foreach_get('loop_total', ls); d4 = []
    lv = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', lv); st = np.empty(len(m.polygons), np.int32); m.polygons.foreach_get('loop_start', st); q = st[ls == 4]; Q = np.stack([lv[q + i] for i in range(4)], 1); cap = np.concatenate([Q[:, [0, 2]], Q[:, [1, 3]]]) if len(Q) else np.zeros((0, 2), int)
    # eğilme: iki kenar öteye bağ (en düz giden komşu çifti)
    A = komsu(o); ip, ix = A.indptr, A.indices; B = _egilme(ip, ix, R)
    E = np.concatenate([e, cap, B]); C = np.concatenate([np.full(len(e), gerilme), np.full(len(cap), kayma), np.full(len(B), egil)]); d = R[E[:, 0]] - R[E[:, 1]]; L = np.linalg.norm(d, axis=1); d /= np.maximum(L, 1e-9)[:, None]
    if buyu is not None: L = L * buyu((R[E[:, 0]] + R[E[:, 1]]) / 2, d)
    if enaz is not None: L = np.maximum(L, np.linalg.norm(enaz[E[:, 0]] - enaz[E[:, 1]], axis=1)) # enaz: bu pozda da gerilmesin (önceden kıvrık kesim)
    ort = L[:len(e)].mean(); C = C * 1.0; r = rs.permutation(len(e)); sir = np.concatenate([r, len(e) + rs.permutation(len(cap)), len(e) + len(cap) + rs.permutation(len(B))]); E, L, C = E[sir], L[sir], C[sir]
    w = np.ones(n); 
    if pim is not None: w[np.asarray(pim, bool)] = 0
    dmin = np.broadcast_to(np.asarray(dmin, float), n).copy(); dmax = np.full(n, 9.) if dmax is None else np.asarray(dmax, float).copy(); x += rs.normal(0, titre, x.shape) * (w > 0)[:, None]; hw = np.zeros(n) if hedefW is None else np.asarray(hedefW, float); hx = x.copy() if hedef is None else np.asarray(hedef, float)
    x = _coz(x, np.zeros_like(x), w, E[:, 0].astype(np.int64), E[:, 1].astype(np.int64), L, C, alan.d, alan.o, alan.h, dmin, dmax, kare, alt, 1 / 60, -9.81 * yercekim, surt, sonum, kendi, R, kendiAra if kendi else 0, hx, hw)
    noktaYaz(o, x); print(f'kumaş {o.name}: {n} köşe, {len(E)} bağ, kenar {ort * 1000:.1f} mm, {time.time() - t0:.1f} sn', flush=True)
@nb.njit(cache=True)
def _egilme(ip, ix, x):
    c = []
    for i in range(len(ip) - 1):
        a = ix[ip[i]:ip[i + 1]]; k = len(a); kul = np.zeros(k, np.bool_)
        for p in range(k):
            if kul[p]: continue
            en, eq = -.6, -1; u = x[a[p]] - x[i]; u = u / (np.sqrt((u * u).sum()) + 1e-12)
            for q in range(k):
                if q == p or kul[q]: continue
                t = x[a[q]] - x[i]; t = t / (np.sqrt((t * t).sum()) + 1e-12); d = (u * t).sum()
                if d < en: en, eq = d, q
            if eq >= 0: kul[p] = kul[eq] = True; c.append((a[p], a[eq]))
    r = np.zeros((len(c), 2), np.int64)
    for i in range(len(c)): r[i, 0], r[i, 1] = c[i]
    return r
# ---- kesim: kapalı hacimden düzgün dörtgen örgü
def bolKesim(ad, v, sisir, kes, yuz=5000, vox=.009, yum=12):
    """tayttan bol, düzgün örgülü bir giysi yüzeyi çıkarır. sisir(p) -> dışa pay (m), kes: [(nokta, dışa bakan yön)] düzlemleri"""
    o = parca(ad, v, yuzler({'helper-tights'})); bm = bmesh.new(); bm.from_mesh(o.data); k = [e for e in bm.edges if e.is_boundary]; bmesh.ops.holes_fill(bm, edges=k, sides=0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); kucult(o, 1); a = noktalar(o); n = normaller(o); noktaYaz(o, a + n * np.asarray(sisir(a, n))[:, None])
    m = degis(o, 'REMESH', ad='vx', mode='VOXEL', voxel_size=vox, adaptivity=0); uygula(o, 'vx'); yumusat(o, yum, .6)
    bm = bmesh.new(); bm.from_mesh(o.data)
    for p, yon in kes: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=p, plane_no=yon, clear_outer=True)
    # en büyük parça kalır
    bm.verts.ensure_lookup_table(); gor = set(); en = []
    for s in bm.verts:
        if s in gor: continue
        y, l = [s], []; gor.add(s)
        while y:
            q = y.pop(); l.append(q)
            for e in q.link_edges:
                t = e.other_vert(q)
                if t not in gor: gor.add(t); y.append(t)
        if len(l) > len(en): en = l
    en = set(en); bmesh.ops.delete(bm, geom=[q for q in bm.verts if q not in en], context='VERTS'); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=6e-4); bmesh.ops.dissolve_degenerate(bm, dist=3e-4, edges=bm.edges); bm.to_mesh(o.data); bm.free(); sec(o)
    r = bpy.ops.object.quadriflow_remesh(mode='FACES', target_faces=yuz, use_mesh_symmetry=False, use_preserve_sharp=False, use_preserve_boundary=True, seed=1); o.data.shade_smooth()
    if 'FINISHED' not in r: raise RuntimeError('quadriflow olmadı ' + ad)
    print('kesim', ad, r, len(o.data.vertices), 'köşe', flush=True); return o
def kenarlik(o):
    # açık kenardaki köşeler
    bm = bmesh.new(); bm.from_mesh(o.data); r = np.array([v.is_boundary for v in bm.verts]); bm.free(); return r
