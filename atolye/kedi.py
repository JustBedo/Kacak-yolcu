# Sokak kedisi: gövde uzaklık alanından örülür, iskeletin duruşları ve yürüyüşleri burada çözülür.
# Eksen oyundaki gibi: x sağ, y yukarı, ileri -z. Çıktı /tmp/kedi/kedi.bin (araclar/kedi_al.gd örgüye çevirir) ve oyun/veri/kedi.json
import numpy as np, json, os, sys, bpy
from skimage.measure import marching_cubes
from scipy.spatial.transform import Rotation as Rot
os.makedirs('/tmp/kedi', exist_ok=True); A = np.array; R = np.random.default_rng(5); BURA = os.path.dirname(os.path.abspath(__file__))
# ---- iskelet (dik duruş). Bütün kemikler dinlenirken dönmesiz ----
KEM = [('kok', None, (0, .222, .120)), ('bel', 'kok', (0, .228, .035)), ('gogus', 'bel', (0, .225, -.045)), ('boyun', 'gogus', (0, .238, -.118)), ('bas', 'boyun', (0, .290, -.168))]
KY = np.linspace(0, 1, 8); KZ = .165 + .255 * KY; KYY = .236 - .030 * KY
for i in range(7): KEM.append((f'k{i}', 'kok' if i == 0 else f'k{i-1}', (0, KYY[i], KZ[i])))
for a, s in (('R', 1), ('L', -1)):
    KEM += [(f'omuz{a}', 'gogus', (s * .036, .212, -.098)), (f'dirsek{a}', f'omuz{a}', (s * .040, .138, -.070)), (f'bilek{a}', f'dirsek{a}', (s * .035, .040, -.086)),
            (f'kalca{a}', 'kok', (s * .034, .212, .122)), (f'diz{a}', f'kalca{a}', (s * .044, .138, .088)), (f'topuk{a}', f'diz{a}', (s * .040, .078, .158)), (f'pati{a}', f'topuk{a}', (s * .040, .019, .138)), (f'kulak{a}', 'bas', (s * .024, .322, -.174))]
AD = [k[0] for k in KEM]; NO = {a: i for i, a in enumerate(AD)}; ANA = [-1 if k[1] is None else NO[k[1]] for k in KEM]; KON = A([k[2] for k in KEM], float); J = {a: KON[NO[a]] for a in AD}
# ---- uzaklık alanı ----
def koni(p, a, b, ra, rb, sx=1.):
    a = A(a, float); b = A(b, float); q = p - a; d = b - a; t = np.clip((q @ d) / (d @ d), 0, 1); e = q - t[..., None] * d
    if sx != 1: e = e * A([sx, 1, 1])
    return np.linalg.norm(e, axis=-1) - (ra + (rb - ra) * t)
def elips(p, c, r): q = (p - A(c)) / A(r); k = np.linalg.norm(q, axis=-1); return (k - 1) * min(r) * (.5 + .5 * np.minimum(k, 1.5))
def bir(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def fark(a, b, k): return -bir(-a, b, k)
GOZ = {s: A([s * .0188, .3015, -.2070]) for s in (1, -1)}; GR = .0112
def govde_d(p):
    d = koni(p, (0, .212, .125), (0, .212, .030), .060, .054, 1.14); d = bir(d, koni(p, (0, .212, .030), (0, .204, -.060), .054, .063, 1.16), .03); return bir(d, koni(p, (0, .204, -.060), (0, .212, -.112), .063, .050, 1.12), .03)
def boyun_d(p): return koni(p, (0, .222, -.100), J['bas'] + A([0, .002, .006]), .047, .035, 1.05)
def bas_d(p):
    d = elips(p, (0, .303, -.180), (.0405, .0355, .0420)); ax = p.copy(); ax[..., 0] = np.abs(ax[..., 0])
    d = bir(d, elips(ax, (.0215, .2905, -.193), (.0210, .0185, .0230)), .012) # yanak
    d = bir(d, koni(p, (0, .306, -.205), (0, .2925, -.2275), .0150, .0078), .010) # burun sırtı
    d = bir(d, elips(ax, (.0078, .2835, -.2225), (.0115, .0090, .0115)), .006) # bıyık yastığı
    d = bir(d, elips(p, (0, .2745, -.2130), (.0115, .0075, .0120)), .006) # çene
    d = fark(d, .0012 - np.abs(np.linalg.norm((ax - A([.008, .2865, -.224])) * A([1, 1, .2]), axis=-1) - .0112) + 1e9 * 0 if False else np.full(d.shape, 1e3), .001) if False else d
    return fark(d, np.linalg.norm(ax - GOZ[1], axis=-1) - (GR + .0004), .0035)
def on_d(p, s):
    a = 'R' if s > 0 else 'L'; o, e, w = J['omuz' + a], J['dirsek' + a], J['bilek' + a]; q = [koni(p, o + A([0, .008, .004]), e, .036, .0215), koni(p, e, w, .0205, .0125), None]
    pt = koni(p, w, (s * .035, .0165, -.100), .0125, .0150)
    for i in range(4): x = s * .035 + (i - 1.5) * .0078; pt = bir(pt, elips(p, (x, .0105, -.1165 + .0022 * abs(i - 1.5)), (.0062, .0100, .0110)), .005)
    q[2] = pt; return q
def arka_d(p, s):
    a = 'R' if s > 0 else 'L'; h, k, t, b = (J[x + a] for x in ('kalca', 'diz', 'topuk', 'pati')); q = [bir(koni(p, h, k, .046, .030, 1.25), koni(p, h + A([0, -.02, .012]), k + A([0, -.012, .02]), .036, .024, 1.25), .02), koni(p, k, t, .0255, .0120), koni(p, t, b + A([0, .004, 0]), .0118, .0125), None]
    pt = koni(p, b, b + A([0, -.002, -.018]), .0135, .0145)
    for i in range(4): x = s * .040 + (i - 1.5) * .0074; pt = bir(pt, elips(p, (x, .0105, .1050 + .0022 * abs(i - 1.5)), (.0059, .0098, .0110)), .005)
    q[3] = pt; return q
def kuyruk_d(p): return [koni(p, (0, KYY[i], KZ[i]), (0, KYY[i + 1], KZ[i + 1]), .0150 - .0008 * i, .0142 - .0008 * i) for i in range(7)]
def alan(p, ayri=False):
    g, n, b = govde_d(p), boyun_d(p), bas_d(p); P = {'govde': g, 'boyun': n, 'bas': b}; d = bir(bir(g, n, .028), b, .014)
    k = kuyruk_d(p); t = k[0]
    for i, x in enumerate(k): P[f'k{i}'] = x; t = np.minimum(t, x) if i == 0 else bir(t, x, .004)
    d = bir(d, t, .018)
    for s, a in ((1, 'R'), (-1, 'L')):
        q = on_d(p, s); P['omuz' + a], P['dirsek' + a], P['bilek' + a] = q; o = bir(bir(q[0], q[1], .012), q[2], .006); d = bir(d, o, .016)
        q = arka_d(p, s); P['kalca' + a], P['diz' + a], P['topuk' + a], P['pati' + a] = q; o = bir(bir(bir(q[0], q[1], .016), q[2], .007), q[3], .006); d = bir(d, o, .020)
    return (d, P) if ayri else d
def dik(p, e=6e-4): g = np.stack([alan(p + A(v) * e) - alan(p - A(v) * e) for v in np.eye(3)], 1); return g / np.linalg.norm(g, axis=1, keepdims=True).clip(1e-9)
def orgu(hedef, yuz=True):
    lo, hi, h = A([-.075, -.004, -.245]), A([.075, .350, .440]), (.0022 if yuz else .0027); n = np.ceil((hi - lo) / h).astype(int); ek = [lo[i] + h * np.arange(n[i]) for i in range(3)]; V = np.empty(n, np.float32)
    for i in range(n[0]): Y, Z = np.meshgrid(ek[1], ek[2], indexing='ij'); V[i] = alan(np.stack([np.full(Y.shape, ek[0][i]), Y, Z], -1))
    v, f, _, _ = marching_cubes(V, 0, spacing=(h,) * 3); v = v + lo; f = f[:, ::-1]
    m = bpy.data.meshes.new('k'); m.from_pydata(v.tolist(), [], f.tolist()); o = bpy.data.objects.new('k', m); bpy.context.collection.objects.link(o); g = o.vertex_groups.new(name='bas')
    w = np.where(v[:, 2] < -.150, 1., np.where(v[:, 1] < .03, .6, .15))
    for x in np.unique(w): g.add(np.nonzero(w == x)[0].tolist(), float(x), 'REPLACE')
    md = o.modifiers.new('d', 'DECIMATE'); md.ratio = hedef / len(f); setattr(md, 'vertex_group', 'bas' if yuz else ''); md.vertex_group_factor = 1.; md.invert_vertex_group = yuz; md.use_symmetry = True; md.symmetry_axis = 'X'
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); p = A([x.co[:] for x in e.vertices]); t = A([x.vertices[:] for x in e.loop_triangles])
    for _ in range(3): p = p - dik(p) * alan(p)[:, None] * .9
    nn = dik(p); fn = np.cross(p[t[:, 1]] - p[t[:, 0]], p[t[:, 2]] - p[t[:, 0]])
    if (fn * nn[t[:, 0]]).sum() < 0: t = t[:, ::-1]
    return p, nn, t
def agirlik(p):
    _, P = alan(p, True); W = np.zeros((len(p), len(AD))); yum = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); g = np.exp(-P['govde'].clip(0) / .007); z = p[:, 2]; k1 = yum(.095, .020, z); k2 = yum(.020, -.060, z)
    W[:, NO['kok']] = g * (1 - k1); W[:, NO['bel']] = g * k1 * (1 - k2); W[:, NO['gogus']] = g * k1 * k2
    for a, d in P.items():
        if a != 'govde': W[:, NO[a]] += np.exp(-d.clip(0) / (.0045 if a[:-1] in ('bilek', 'pati', 'topuk', 'dirsek') or a == 'bas' else .007)) * (1.0 if a not in ('omuzR', 'omuzL', 'kalcaR', 'kalcaL') else 1.1)
    # yumuşak eklem: uzuv boyunca komşu kemiğe pay
    s = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, s, 1); w /= w.sum(1, keepdims=True).clip(1e-9); return s, w
# ---- parçalar ----
S = {}
def ekle(ad, **k): S.setdefault(ad, []).append(k)
def tek(p, ad): return np.tile([NO[ad], 0, 0, 0], (len(p), 1)), np.tile([1., 0, 0, 0], (len(p), 1))
def kulak(s, n=9, m=13): # içbükey üçgen yaprak; dönen: dış ve iç yüz
    u = np.linspace(0, 1, n)[:, None]; v = np.linspace(-1, 1, m)[None]; en = .0200 * (1 - u ** 1.55) * (1 + .10 * np.sin(np.pi * u)) + .0006; aci = v * 1.18 * (1 - .35 * u)
    X = en * np.sin(aci) / np.sin(1.18); D = en * (np.cos(aci) - .30) * .95; Y = .0440 * u + 0 * v - .006 * (1 - u) * (np.abs(v) ** 2); P = np.stack([X, Y, D], -1) # D: sırt geriye
    y = Rot.from_euler('yzx', [-s * 34, -s * 15, -10], degrees=True).as_matrix(); return P.reshape(-1, 3) @ y.T + J['kulakR' if s > 0 else 'kulakL'] + A([0, .0035, 0]), n, m
def dokum(n, m): i = np.arange((n - 1) * m).reshape(n - 1, m)[:, :-1].ravel(); return np.r_[np.c_[i, i + 1, i + m], np.c_[i + 1, i + m + 1, i + m]]
def normal(p, f): n = np.zeros_like(p); c = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]]); [np.add.at(n, f[:, k], c) for k in range(3)]; return n / np.linalg.norm(n, axis=1, keepdims=True).clip(1e-12)
def tara(p, n): # tüyün yattığı yön: gövdede geriye, bacakta aşağıya, yüzde burundan geriye
    d = np.tile([0, -.35, 1.], (len(p), 1)); b = p[:, 1] < .14; d[b & (p[:, 2] < .17)] = [0, -1, .15]; bs = p[:, 2] < -.160; d[bs] = p[bs] - A([0, .290, -.250]); d /= np.linalg.norm(d, axis=1, keepdims=True); d -= n * (d * n).sum(1, keepdims=True); return d / np.linalg.norm(d, axis=1, keepdims=True).clip(1e-6)
def boy(p): # tüy boyu
    yum = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); L = .0085 * np.ones(len(p)); L = np.where(p[:, 2] > .17, .0115, L); L = L * (1 - .72 * yum(.12, .05, p[:, 1])); yuz = yum(-.172, -.205, p[:, 2]); L = L * (1 - .72 * yuz); L += .003 * np.exp(-((p[:, 2] + .13) / .03) ** 2) * (p[:, 1] < .25); e = np.min([np.linalg.norm(p - GOZ[s], axis=1) for s in GOZ], 0); return L * np.clip((e - GR) / .008, .05, 1)
def kur(hedef, katman, ad):
    p, n, f = orgu(hedef, ad == 'govde'); bi, bw = agirlik(p); c = tara(p, n); L = boy(p); print(ad, len(p), 'köşe', len(f), 'üçgen', 'en alçak', p[:, 1].min().round(4))
    for h in katman: ekle(ad, p=p + n * (h * L)[:, None] + c * (h * h * L * .75)[:, None], n=n if h == 0 else (lambda q: q / np.linalg.norm(q, axis=1, keepdims=True))(n + c * h * .35), r=p, h=np.full(len(p), h), m=np.zeros(len(p)), b=bi, w=bw, f=f, t=c, L=L)
    for s in (1, -1):
        k, a, b = kulak(s); f = dokum(a, b); nn = normal(k, f)
        if (nn[:, 2] * 1).sum() < 0: f = f[:, ::-1]; nn = -nn # dış yüz geriye bakar
        bi, bw = tek(k, 'kulakR' if s > 0 else 'kulakL'); bi[:, 1] = NO['bas']; u = np.repeat(np.linspace(0, 1, a), b); bw[:, 0] = np.clip(u * 3, .0, 1); bw[:, 1] = 1 - bw[:, 0]; t = np.tile([0, 1., 0], (len(k), 1)); ken = np.clip((1 - np.abs(np.tile(np.linspace(-1, 1, b), a))) * 5, 0, 1) * np.clip((1 - u) * 6, 0, 1)
        for h in katman:
            ekle(ad, p=k + nn * (h * .0032 + .0007 * ken)[:, None] + t * h * h * .003, n=nn, r=k, h=np.full(len(k), h), m=np.full(len(k), .25), b=bi, w=bw, f=f, t=t)
            if h < .5: ekle(ad, p=k - nn * (h * .0040 + .0007 * ken)[:, None] + t * h * .004, n=-nn, r=k, h=np.full(len(k), h), m=.5 + .4 * ken, b=bi, w=bw, f=f[:, ::-1], t=t) # iç yüz, m: pembelik
YER = .0045
if 'durus' in sys.argv: KON[:, 1] -= YER; J = {a: KON[NO[a]] for a in AD}; exec(open(BURA + '/kedi_durus.py').read()); os._exit(0)
kur(15000, [0], 'govde'); KAT = 16; kur(7000, [(i + 1) / KAT for i in range(KAT)], 'tuy')
for s in (1, -1): # göz küresi
    a, b = 15, 24; u = np.linspace(0, 1.75, a)[:, None]; v = np.linspace(0, 2 * np.pi, b)[None]; yon = A([s * .40, .02, -1.]); yon /= np.linalg.norm(yon); ys = np.cross([0, 1., 0], yon); ys /= np.linalg.norm(ys); yu = np.cross(yon, ys); d = np.cos(u)[..., None] * yon + (np.sin(u) * np.cos(v))[..., None] * ys + (np.sin(u) * np.sin(v))[..., None] * yu; d = d.reshape(-1, 3); f = dokum(a, b); p = GOZ[s] + d * GR
    if (normal(p, f) * d).sum() < 0: f = f[:, ::-1]
    bi, bw = tek(p, 'bas'); ekle('goz', p=p, n=d, r=np.c_[d @ ys * -s, d @ yu, d @ yon], h=np.zeros(len(p)), m=np.zeros(len(p)), b=bi, w=bw, f=f, t=np.tile(ys, (len(p), 1)))
    for i in range(9): # bıyık
        o = A([s * (.0125 + .002 * (i % 3)), .2805 + .0030 * (i // 3), -.2265 + .0035 * (i % 3)]); y = A([s * 1., -.16 + .16 * (i // 3) + R.uniform(-.05, .05), .10 + .22 * (i % 3)]); y /= np.linalg.norm(y); bo = R.uniform(.045, .062); q = np.linspace(0, 1, 7); c = o + y * (bo * q)[:, None] + A([0, -.012, .010]) * (q ** 2)[:, None]; k = .00028 * (1 - q * .85); p = np.r_[c + A([0, 1, 0]) * k[:, None], c - A([0, 1, 0]) * k[:, None]]; f = A([[j, j + 1, j + 7] for j in range(6)] + [[j + 1, j + 8, j + 7] for j in range(6)]); bi, bw = tek(p, 'bas'); ekle('biyik', p=p, n=np.tile([0, .8, -.6], (len(p), 1)), r=p, h=np.tile(q, 2), m=np.ones(len(p)), b=bi, w=bw, f=f, t=np.tile(y, (len(p), 1)))
KON[:, 1] -= YER; J = {a: KON[NO[a]] for a in AD}; bil = {}; ham = open('/tmp/kedi/kedi.bin', 'wb')
for ad, L in S.items():
    k = 0; D = {a: [] for a in 'pnrhmbwftL'}
    for q in L:
        for a in D: D[a].append(q.get(a, np.zeros(len(q['p']))) + (k if a == 'f' else 0))
        k += len(q['p'])
    D = {a: np.concatenate(x) for a, x in D.items()}; bil[ad] = [k, len(D['f'])]
    for x, t in ((D['p'] - A([0, YER, 0]), 'f4'), (D['n'], 'f4'), (np.c_[D['t'], np.ones(k)], 'f4'), (np.c_[D['r'], D['h']], 'f4'), (np.c_[D['m'], D['L'] * 50], 'f4'), (D['b'], 'i4'), (D['w'], 'f4'), (D['f'][:, ::-1], 'i4')): ham.write(np.ascontiguousarray(x, dtype=t).tobytes()) # Godot saat yönü
json.dump(bil, open('/tmp/kedi/kedi.json', 'w')); print(bil)
exec(open(BURA + '/kedi_durus.py').read())
