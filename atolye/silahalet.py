# Silah yapım aletleri. Ölçüler mm: f = namlu yönü (ileri), z = yukarı, x = sol taraf artı. Köken: kabzanın üst arkası (elin çatalı)
from doku import *
def yer(f, x, z): return np.array([x, -f, z], float) * .001
def yuvarla(p, r=0., n=5):
    """köşeleri yuvarlatılmış kapalı çokgen. p: (f, z) ya da (f, z, yarıçap)"""
    p = [(q[0], q[1], q[2] if len(q) > 2 else r) for q in p]; R = []; N = len(p)
    for i in range(N):
        a, b, c = np.array(p[i - 1][:2], float), np.array(p[i][:2], float), np.array(p[(i + 1) % N][:2], float); k = p[i][2]; u, v = a - b, c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); u, v = u / max(lu, 1e-9), v / max(lv, 1e-9); t = math.acos(max(-1, min(1, float(u @ v))))
        if k <= 0 or t > 3.10: R.append(b); continue
        d = min(k / math.tan(t / 2), lu * .48, lv * .48); k2 = d * math.tan(t / 2); m = b + (u + v) / np.linalg.norm(u + v) * (k2 / math.sin(t / 2)); s, e = b + u * d, b + v * d; a0, a1 = math.atan2(*(s - m)[::-1]), math.atan2(*(e - m)[::-1]); dA = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi; R += [m + k2 * np.array([math.cos(a0 + dA * j / n), math.sin(a0 + dA * j / n)]) for j in range(n + 1)]
    return np.array(R)
def yanProfil(ad, dis, kal, delik=(), x=0., r=0., n=5):
    """yan görünüş çizgisinden x yönünde kalın katı (keskin kenarlı; pahı pahla() verir)"""
    c = bpy.data.curves.new(ad, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = kal * .0005
    for p in [yuvarla(dis, r, n)] + [yuvarla(q, 0, n) if not isinstance(q, np.ndarray) else q for q in delik]:
        s = c.splines.new('POLY'); s.points.add(len(p) - 1); s.use_cyclic_u = True
        for i, q in enumerate(p): s.points[i].co = (q[0] * .001, q[1] * .001, 0, 1)
    return _egriden(ad, c, lambda a: np.stack([-a[:, 2] + x * .001, -a[:, 0], a[:, 1]], 1))
def _egriden(ad, c, fn):
    o = bpy.data.objects.new(ad + '_e', c); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); m = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); k = bpy.data.objects.new(ad, m); bpy.context.scene.collection.objects.link(k); noktaYaz(k, fn(noktalar(k).astype(float))); return temizle(k)
def temizle(o, uz_=1e-5):
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=uz_); bmesh.ops.dissolve_limit(bm, angle_limit=.0035, verts=bm.verts, edges=bm.edges); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def daire(f, z, r, n=20, f0=0): a = np.linspace(0, 2 * np.pi, n, endpoint=False) + f0; return np.stack([f + r * np.cos(a), z + r * np.sin(a)], 1)
def yuva(f0, f1, z0, z1, r=2., n=5): return yuvarla([(f0, z0), (f1, z0), (f1, z1), (f0, z1)], r, n)
def torna(ad, k, n=40, x=0., z=0., don_=None, delik=0., derin=20.):
    """k: (f, yarıçap) listesi, f ekseni etrafında döner. delik: uçtaki namlu deliği yarıçapı"""
    k = [(float(a), float(b)) for a, b in k]
    if delik: k = k + [(k[-1][0] - .4, delik + .5), (k[-1][0] - .9, delik), (k[-1][0] - derin, delik)] if k[-1][1] > delik else k
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); H = np.array([np.stack([x + r * np.cos(a), np.full(n, -f), z + r * np.sin(a)], 1) for f, r in k]) * .001; o = loft(ad, H, True, (True, True)); return temizle(o, 1e-6)
def torna2(ad, k, a, b, n=32):
    """iki nokta arasında döner gövde: k = (0..uzunluk, yarıçap)"""
    a, b = np.array(a, float) * .001, np.array(b, float) * .001; e = birim(b - a); t = birim(np.cross(e, [0, 0, 1.] if abs(e[2]) < .9 else [1., 0, 0])); s = np.cross(e, t); g = np.linspace(0, 2 * np.pi, n, endpoint=False); H = np.array([a + e * (u * .001) + (t * np.cos(g)[:, None] + s * np.sin(g)[:, None]) * (r * .001) for u, r in k]); return temizle(loft(ad, H, True, (True, True)), 1e-6)
def blok(ad, f, x, z):
    """dikdörtgen katı: (f0,f1) (x0,x1) (z0,z1)"""
    v = [(a * .001, -b * .001, c * .001) for a in x for b in f for c in z]; o = nesne(ad, v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def super(w, h, us=2.5, n=36, alt=None):
    """süper elips kesit (x, y); alt: alt yarının üssü"""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); c, s = np.cos(a), np.sin(a); u = np.where(s < 0, alt or us, us); return np.stack([np.sign(c) * np.abs(c) ** (2 / u) * w / 2, np.sign(s) * np.abs(s) ** (2 / u) * h / 2], 1)
def kesitLoft(ad, S, n=36, ara=0, kapak=True, fn=None):
    """f boyunca kesitler: (f, z merkezi, yükseklik, genişlik, üs[, x])"""
    S = np.array([(*s, 0)[:6] if len(s) < 6 else s for s in S], float)
    if ara: t = np.r_[0, np.cumsum(np.abs(np.diff(S[:, 0])))]; S = np.stack([np.interp(np.linspace(0, t[-1], ara), t, S[:, i]) if i == 0 else _pch(t, S[:, i], np.linspace(0, t[-1], ara)) for i in range(6)], 1)
    H = []
    for f, zc, h, w, us, x in S:
        q = super(w, h, us, n)
        if fn: q = fn(q, f)
        H.append(np.stack([q[:, 0] + x, np.full(n, -f), q[:, 1] + zc], 1) * .001)
    return temizle(loft(ad, np.array(H), True, (kapak, kapak)), 1e-6)
def _pch(t, y, x): from scipy.interpolate import PchipInterpolator; return PchipInterpolator(t, y)(x)
def dikLoft(ad, S, n=36, ara=0, fn=None):
    """z boyunca yatay kesitler (kabza): (z, f merkezi, derinlik, genişlik, üs)"""
    S = np.array(S, float)
    if ara: t = np.r_[0, np.cumsum(np.abs(np.diff(S[:, 0])))]; S = np.stack([np.interp(np.linspace(0, t[-1], ara), t, S[:, 0])] + [_pch(t, S[:, i], np.linspace(0, t[-1], ara)) for i in range(1, 5)], 1)
    H = []
    for z, fc, d, w, us in S:
        q = super(w, d, us, n)
        if fn: q = fn(q, z)
        H.append(np.stack([q[:, 0], -(q[:, 1] + fc), np.full(n, z)], 1) * .001)
    return temizle(loft(ad, np.array(H), True, (True, True)), 1e-6)
def serit(ad, yol, en, kal, x=0., seg=2, kapali=False, sik=0):
    """yan düzlemde bükülmüş sac: yol (f, z) listesi"""
    p = np.array(yol, float); p = egri(np.c_[p, 0 * p[:, 0]], sik)[:, :2] if sik else p; P = np.stack([np.full(len(p), x), -p[:, 0], p[:, 1]], 1) * .001; t = tegetler(P, kapali); n = np.stack([0 * t[:, 0], -t[:, 2], t[:, 1]], 1); H = []
    y = np.array([1., 0, 0]); e, k = en * .0005, kal * .0005; Q = [(-e, -k), (e, -k), (e, k), (-e, k)]; H = np.stack([P + y * a + n * b for a, b in Q], 1); return temizle(loft(ad, H, True, (not kapali,) * 2, kapali), 1e-6)
def isle(o, *kesiciler, tur='DIFFERENCE'):
    """boole: keser ya da birleştirir; kesiciler silinir"""
    for k in kesiciler:
        for q in (k if isinstance(k, (list, tuple)) else [k]): m = degis(o, 'BOOLEAN', ad='b', operation=tur, object=q, solver='EXACT'); uygula(o, 'b'); bpy.data.objects.remove(q)
    return temizle(o)
def pahla(o, en=.6, seg=2, aci=32, agirlikli=True):
    m = degis(o, 'BEVEL', ad='p', width=en * .001, segments=seg, limit_method='ANGLE', angle_limit=aci * D2, profile=.6, use_clamp_overlap=True, miter_outer='MITER_ARC', harden_normals=False); uygula(o, 'p'); o.data.shade_smooth()
    if agirlikli: o.data.set_sharp_from_angle(angle=50 * D2); degis(o, 'WEIGHTED_NORMAL', ad='w', keep_sharp=True, weight=70); uygula(o, 'w')
    return o
def ray(ad, f0, f1, z, w=21.2, yuk=9.4, alttan=False, adim_=10., bosluk=5.3):
    """dişli ray (Picatinny benzeri): taban + dişler, yanları kırlangıç"""
    d = [(f0, 0), (f1, 0), (f1, yuk)]; f = f1 - (adim_ - bosluk)
    while f > f0 + adim_ * .4: d += [(f, yuk), (f, yuk - 3.), (f - bosluk, yuk - 3.), (f - bosluk, yuk)]; f -= adim_
    d += [(f0, yuk)]; o = yanProfil(ad, d, w); bm = bmesh.new(); bm.from_mesh(o.data)
    for h in (yuk * .46, yuk * .74): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, h * .001), plane_no=(0, 0, 1))
    bm.to_mesh(o.data); bm.free(); a = noktalar(o).astype(float); h = a[:, 2] * 1000; k = np.interp(h, [0, yuk * .20, yuk * .46, yuk * .74, yuk], [15.6, 15.6, 15.7, 21.2, 17.4]) / 21.2; a[:, 0] *= k; a[:, 2] = (-a[:, 2] if alttan else a[:, 2]) + z * .001
    noktaYaz(o, a); return pahla(temizle(o), .35, 1)
def silindir(ad, a, b, r, n=24, pah=.4): L = float(np.linalg.norm(np.array(b, float) - np.array(a, float))); return torna2(ad, [(0, r - pah), (pah, r), (L - pah, r), (L, r - pah)], a, b, n)
def nk(f, x, z): return (x, -f, z)
def vida(ad, f, z, x, yan, r=3.2, yuk=1.0, tip='alyan'):
    """yan yüzeyde vida başı; yan: +1 sol, -1 sağ"""
    o = torna2(ad, [(0, r), (yuk * .7, r), (yuk, r - .45)], nk(f, x - yan * 1.5, z), nk(f, x + yan * 50, z), 24); a = noktalar(o); k = np.abs(a[:, 0] * 1000 - (x - yan * 1.5)); a[:, 0] = (x - yan * 1.5 + yan * np.where(k > .01, k + 1.5, 0)) * .001; noktaYaz(o, a)
    if tip == 'alyan': isle(o, torna2(ad + 'd', [(0, r * .5), (3, r * .5)], nk(f, x + yan * (yuk - 1.2), z), nk(f, x + yan * 20, z), 6))
    elif tip == 'duz': isle(o, blok(ad + 'd', (f - r * 1.2, f + r * 1.2), sorted((x + yan * (yuk - .8), x + yan * 9)), (z - .5, z + .5)))
    return o
def percin(ad, f, z, x, yan, r=3.0, yuk=1.1): return torna2(ad, [(0, r), (.3 + 1, r), (yuk * .7 + 1, r * .80), (yuk + 1, r * .40)], nk(f, x - yan, z), nk(f, x + yan * 9, z), 18)
class Silah:
    """parçalar: grup (govde, sarjor, mekanizma, tetik...) ve malzemeyle birlikte"""
    def __init__(s, ad): s.ad, s.l, s.nokta, s.yazi, s.kok = ad, [], {}, [], {}
    def ekle(s, o, mal, grup='govde', pah=.5, seg=2, aci=32, ay=False):
        if pah: pahla(o, pah, seg, aci)
        else: o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=45 * D2)
        o['mal'], o['grup'] = mal, grup; s.l.append(o)
        if ay: k = kopya(o); a = noktalar(k); a[:, 0] *= -1; noktaYaz(k, a); k.data.flip_normals(); k['mal'], k['grup'] = mal, grup; s.l.append(k)
        return o
RENK = dict(celik=((.030, .031, .034), .38, 1.), parlak=((.32, .32, .33), .28, 1.), aluminyum=((.022, .023, .025), .5, .9), polimer=((.016, .016, .017), .55, 0), ahsap=((.20, .075, .022), .4, 0), lastik=((.012, .012, .012), .8, 0), pirinc=((.62, .42, .14), .25, 1.), bakir=((.55, .23, .10), .3, 1.), cam=((.01, .01, .02), .05, .6), boyak=((.35, .02, .015), .5, 0), boyab=((.6, .6, .6), .5, 0), kumbej=((.17, .13, .085), .6, 0))
def onizle(S, yol, acilar_=((-68, 18), (68, 14)), uz=1.5, hedef=None, w=1100, h=620, orn=24, mm=85, isik=2.2):
    """silahı yandan çekimler"""
    from PIL import Image
    for o in S.l: k = o['mal']; c = RENK.get(k, ((.5, .1, .5), .5, 0)); ver(o, bpy.data.materials.get(k) or mal(k, *c))
    s = bpy.context.scene; w_ = bpy.data.worlds.new('d'); s.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = (.33, .35, .38, 1); w_.node_tree.nodes['Background'].inputs[1].default_value = .8
    a = np.concatenate([noktalar(o) for o in S.l]); m = (a.min(0) + a.max(0)) / 2 if hedef is None else yer(*hedef)
    for y, b, g in (((-1.1, -.5, 1.3), .7, 26), ((1.2, -.2, .9), .9, 16), ((0, .9, 1.0), .5, 22), ((0, -.2, -1.0), 1.0, 5)): l = bpy.data.lights.new('l', 'AREA'); l.energy = g * isik; l.size = b; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = m + np.array(y); o.rotation_euler = (Vector(m) - Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()
    im = Image.new('RGB', (w, h * len(acilar_)))
    for i, q in enumerate(acilar_):
        t, y = q[0] * D2, q[1] * D2; u = q[2] if len(q) > 2 else uz; hd = yer(*q[3]) if len(q) > 3 else m; k = kamera(hd + u * np.array([math.sin(t) * math.cos(y), -math.cos(t) * math.cos(y), math.sin(y)]), hd, mm); g = f'/tmp/_a{os.getpid()}.png'; cek(g, w, h, orn); im.paste(Image.open(g).convert('RGB'), (0, i * h)); bpy.data.objects.remove(k)
    im.save(yol, quality=93)
