# Baş: balaklava, miğfer, kulaklık, gözlük, çene kayışı; eldiven
from yelek import *
def basKabuk(v, ad, zalt, ic=.006, geri=.0045, vox=.004, yum=8, kosul=None):
    """deriden yumuşak kabuk: önce şişir (göz, burun, ağız boşlukları kapansın), sonra geri çek"""
    F = [f for f in yuzler({'body'}) if v[f][:, 2].mean() > zalt - .03 and abs(v[f][:, 0].mean()) < .16]; o = parca(ad, v, F); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); a = noktalar(o); noktaYaz(o, a + normaller(o) * ic); m = degis(o, 'REMESH', ad='vx', mode='VOXEL', voxel_size=vox); uygula(o, 'vx')
    # iç boşlukları at: en büyük parça
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); gor, en = set(), []
    for s in bm.verts:
        if s in gor: continue
        y, l = [s], []; gor.add(s)
        while y:
            q = y.pop(); l.append(q)
            for e in q.link_edges:
                t = e.other_vert(q)
                if t not in gor: gor.add(t); y.append(t)
        if len(l) > len(en): en = l
    en = set(en); bmesh.ops.delete(bm, geom=[q for q in bm.verts if q not in en], context='VERTS'); bm.to_mesh(o.data); bm.free(); yumusat(o, yum, .5); a = noktalar(o); noktaYaz(o, a - normaller(o) * geri); return o
def balaklava(v, ad='balaklava', zalt=1.475, tohum=7):
    o = basKabuk(v, ad, zalt - .02, .0065, .0030, .0045, 10); a = noktalar(o); k = np.abs(a[:, 0]) > .066; k &= (a[:, 2] > 1.585) & (a[:, 2] < 1.675) & (a[:, 1] > -.08) & (a[:, 1] < -.01); a[k, 0] = np.sign(a[k, 0]) * (.066 + (np.abs(a[k, 0]) - .066) * .45); noktaYaz(o, a); yumusat(o, 6, .5)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, zalt), plane_no=(0, 0, -1), clear_outer=True); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=6e-4); bmesh.ops.dissolve_degenerate(bm, dist=3e-4, edges=bm.edges); bm.to_mesh(o.data); bm.free(); sec(o); r = bpy.ops.object.quadriflow_remesh(mode='FACES', target_faces=3200, use_preserve_boundary=True, seed=1); assert 'FINISHED' in r; o.data.shade_smooth()
    d = dikisKenar(o, lambda c: (c[:, 0] > 0).astype(int) * (c[:, 1] > -.06) + 2 * (c[:, 1] < -.06) * 0); uvAc(o, dikis=d); kucult(o, 2); bas = basKabuk(v, 'basg', zalt - .03, .006, .0055, .004, 4); A = Alan([bas], (-.13, -.21, 1.44), (.13, .08, 1.79), .003, .05, .002); bpy.data.objects.remove(bas)
    x = noktalar(o).astype(float); G = Rast(tohum); kn = kenarlik(o)
    def buyu(m, d): z = m[:, 2]; boy = np.interp(z, [1.47, 1.50, 1.54, 1.57, 1.62], [1.10, 1.22, 1.16, 1.03, .985]); en = np.interp(z, [1.47, 1.54, 1.58, 1.64], [1.02, 1.05, 1.0, .985]); q = d[:, 2] ** 2; return boy * q + en * (1 - q) + .03 * G(m, .05) * (z < 1.58)
    pim = kn | (x[:, 2] > 1.70); tut = np.where(x[:, 2] < 1.57, .0012, .004) * np.clip(.5 + .8 * G(x, .06), .05, 1.5); benzet(o, A, pim=pim, buyu=buyu, kare=45, egil=6e-5, yercekim=.3, surt=.7, hedef=x, hedefW=tut, kendi=.003, dmin=.0018, titre=.0004); yumusat(o, 1, .4); return o
class Kask:
    C = np.array([0, -.054, 1.646]); R = np.array([.1035, .1255, .1290]); us = .93
    def rim(s, f):
        """açıya göre alt kenar yüksekliği (derece, 0 ön)"""
        f = np.abs((np.asarray(f, float) + 180) % 360 - 180); return np.interp(f, [0, 38, 56, 70, 104, 122, 140, 180], [1.690, 1.688, 1.692, 1.702, 1.702, 1.668, 1.624, 1.614])
    def nok(s, f, t, d=0.):
        """f: açı (derece), t: enlem (derece), d: dışa pay"""
        f, t = np.radians(f), np.radians(t); u = lambda q: np.sign(q) * np.abs(q) ** s.us; P = np.stack([s.R[0] * u(np.sin(f)) * u(np.cos(t)), -s.R[1] * u(np.cos(f)) * u(np.cos(t)), s.R[2] * u(np.sin(t))], -1); n = P / s.R ** 2; n = birim(n); return s.C + P + n * np.asarray(d)[..., None], n
    def enlem(s, z): q = np.clip((np.asarray(z) - s.C[2]) / s.R[2], -1, 1); return np.degrees(np.arcsin(np.sign(q) * np.abs(q) ** (1 / s.us)))
    def bük(s, o, f, z, d=0., don=0.):
        """düz parça (x sağa, z yukarı, -y dışa) kask yüzeyine"""
        a = noktalar(o).astype(float); c, sn = math.cos(don * D2), math.sin(don * D2); x, w = a[:, 0] * c - a[:, 2] * sn, a[:, 0] * sn + a[:, 2] * c; t0 = float(s.enlem(z)); r = .5 * (s.R[0] + s.R[1]); T = t0 + np.degrees(w / s.R[2]); F = f + np.degrees(x / (r * np.maximum(np.cos(np.radians(t0)), .2))); noktaYaz(o, s.nok(F, T, d - a[:, 1])[0]); return o
    def bükTepe(s, o, x0, y0, d=0., don=0.):
        """tepedeki parçalar: yukarıdan izdüşüm"""
        a = noktalar(o).astype(float); c, sn = math.cos(don * D2), math.sin(don * D2); x, y = x0 + a[:, 0] * c - a[:, 2] * sn, y0 + a[:, 0] * sn + a[:, 2] * c; q = np.sqrt(np.clip(1 - (x / s.R[0]) ** 2 - ((y - s.C[1]) / s.R[1]) ** 2, .01, 1)); P = np.stack([x, y, s.C[2] + s.R[2] * q], 1); n = birim((P - s.C) / s.R ** 2); noktaYaz(o, P + n * (d - a[:, 1])[:, None]); return o
def kaskKur(yb):
    """yb: balaklava yüzeyi"""
    K = Kask(); P = {'kask': [], 'plastik': [], 'cirt': [], 'dokuma': [], 'lastik': [], 'metal': [], 'sunger': [], 'cam': [], 'arma': [], 'lamba': []}; nf, nt = 120, 22; F = np.linspace(0, 360, nf, endpoint=False); H = []
    zr = K.rim(F); zr = ndi.gaussian_filter1d(zr, 2.2, mode='wrap'); t0 = K.enlem(zr); q = np.linspace(0, 1, nt) ** .92
    for i in range(nt): H.append(K.nok(F, t0 + (88.5 - t0) * q[i])[0])
    dis = np.array(H); ic = []
    for i in range(nt): ic.append(K.nok(F, t0 + (88.5 - t0) * q[i], -.0095)[0])
    o = loft('kask', dis, True, (False, True)); uv = o.data.uv_layers[0]; lv = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', lv); a = noktalar(o); r = np.degrees(np.arccos(np.clip((a[:, 2] - K.C[2]) / K.R[2], -1, 1))) * .0021; f = np.arctan2(a[:, 0] / K.R[0], -(a[:, 1] - K.C[1]) / K.R[1]); U = np.stack([np.sin(f) * r, -np.cos(f) * r], 1)[lv]; uv.uv.foreach_set('vector', U.astype(np.float32).ravel()); P['kask'].append(o)
    i_ = loft('kaskic', np.array(ic)[:, ::-1][::-1], True, (True, False)); P['sunger'].append(i_); rm, n = K.nok(F, t0, -.0045); P['lastik'].append(boru('kasktrim', yum1(rm, 2, True), .0062, 8, True))
    # yan raylar
    for s in (-1, 1):
        f = np.linspace(66, 116, 26); z = np.interp(f, [66, 74, 104, 116], [1.7125, 1.722, 1.722, 1.706]); p, n = K.nok(s * f, K.enlem(z), .0005); kes = np.interp(f, [66, 70, 112, 116], [.55, 1, 1, .6]); P['plastik'].append(kayis('ray%d' % s, p, n, .027, .0085, seg=4, kes=kes)); k = kayis('rayk%d' % s, p[3:-3] + n[3:-3] * .0082, n[3:-3], .013, .0032, seg=2); P['plastik'].append(k)
        for q in (4, 13, 21): d = kutu('rv%d%d' % (s, q), .008, .005, .008, .0022, 3); tasi(d, p[q] + n[q] * .0095 + [0, 0, .010 if 0 else 0], yereDik(p[q], n[q])); P['metal'].append(d)
        # lamba (sol ön) 
        if s < 0:
            q = 3; L = kutu('lamba', .062, .024, .022, .006, 3); g = boru('lambab', np.stack([np.linspace(.030, .044, 6), np.zeros(6), np.zeros(6)], 1), [.011, .012, .0125, .0125, .0125, .011], 16); R = yereDik(p[q], n[q]); [tasi(w, p[q] + n[q] * .024 + [0, 0, .002], R @ np.diag([-1., 1, 1]) if 0 else R) for w in (L, g)]; P['plastik'] += [L]; P['lamba'].append(g)
    # ön yuva, cırtlar, arka kutu, tepe ışığı
    o = yastik('yuva', yuvarlakDikdortgen(.046, .046, .010), .0065, .002, 2, .012); K.bük(o, 0, 1.732, .0003); P['plastik'].append(o); o = yastik('yuvaic', yuvarlakDikdortgen(.022, .026, .005), .003, .001, 2, .01); K.bük(o, 0, 1.731, .0062); P['metal'].append(o)
    for x in (-.0165, .0165): d = kutu('yv%d' % (x > 0), .006, .003, .006, .0014, 2); a = noktalar(d); a[:, 0] += x; a[:, 2] += .014; noktaYaz(d, a); K.bük(d, 0, 1.732, .0070); P['metal'].append(d)
    for i, (x, y, w, h, dn) in enumerate(((-.040, -.075, .036, .070, 8), (.040, -.075, .036, .070, -8), (0, .0, .060, .040, 0))): o = yastik('ct%d' % i, yuvarlakDikdortgen(w, h, .006), .0018, .0006, 1, .012); K.bükTepe(o, x, y, .0002, dn); P['cirt'].append(o)
    for s in (-1, 1): o = yastik('cy%d' % s, yuvarlakDikdortgen(.050, .026, .005), .0018, .0006, 1, .012); K.bük(o, s * 146, 1.690, .0002); P['cirt'].append(o)
    o = yastik('ck', yuvarlakDikdortgen(.074, .034, .005), .0018, .0006, 1, .012); K.bük(o, 180, 1.640, .0002); P['cirt'].append(o); o = kutu('pil', .064, .022, .046, .006, 3, (1, 1, 1), (0, -.011, 0)); incelt(o, .012); K.bük(o, 180, 1.688, .0004); P['plastik'].append(o); o = kutu('isikt', .026, .010, .036, .005, 3, (1, 1, 1), (0, -.005, 0)); incelt(o, .01); K.bükTepe(o, 0, .040, .0004); P['plastik'].append(o)
    for f, z in ((34, 1.708), (-34, 1.708), (128, 1.684), (-128, 1.684)): d = kutu('cv%d' % f, .009, .003, .009, .0014, 3); K.bük(d, f, z, .001); P['metal'].append(d)
    # lastik ipler
    for s in (-1, 1): t = np.linspace(0, 1, 16); p, n = K.nok(s * (10 + 57 * t), K.enlem(1.728 - .008 * t + .006 * np.sin(np.pi * t)), .0025); P['lastik'].append(boru('ip%d' % s, p, .0014, 6))
    return P, K
def gozlukKur(K, yb):
    P = {'cam': [], 'plastik': [], 'sunger': [], 'dokuma': []}; m = np.array([0, -.078, 1.640]); fm = 56.; rr = .0985
    ust = lambda s: .0375 * (1 - .30 * np.abs(s) ** 4); alt_ = lambda s: -.0325 * (1 - .36 * np.abs(s) ** 3.2) + .0175 * np.exp(-(s / .17) ** 2)
    def yer(s, z, d): f = s * fm * D2; r = rr + d - .012 * np.abs(s) ** 3; return np.stack([r * np.sin(f), m[1] - r * np.cos(f), m[2] + z], -1)
    S = np.linspace(-1, 1, 37); T = np.linspace(0, 1, 11); G = np.array([yer(S, alt_(S) + (ust(S) - alt_(S)) * t, .0035 * np.sin(np.pi * t)) for t in T]); o = loft('cam', G, False); P['cam'].append(o)
    # çerçeve: dış hat
    e = np.concatenate([np.stack([S, ust(S)], 1), np.stack([np.full(5, 1.), np.linspace(ust(1.), alt_(1.), 7)[1:-1]], 1), np.stack([S[::-1], alt_(S[::-1])], 1), np.stack([np.full(5, -1.), np.linspace(alt_(-1.), ust(-1.), 7)[1:-1]], 1)]); q = yer(e[:, 0], e[:, 1], .001); q = yum1(esit(q, 110, True), 4, True, .5); n = birim(np.c_[q[:, 0], q[:, 1] - m[1], np.zeros(len(q))]); P['plastik'].append(kayis('cerceve', q, n, .010, .0065, True, seg=2)); q2 = q - n * .0075; P['plastik'].append(kayis('cerceve2', q2, n, .013, .0078, True, seg=2))
    y = []
    for i in range(110):
        a, b = yb.isin(q2[i] + n[i] * .02, -n[i], .08); y.append(np.linalg.norm(a - q2[i]) if a is not None else np.nan)
    y = np.array(y); y = np.clip(np.where(np.isnan(y), .02, y), .004, .034); y = ndi.gaussian_filter1d(y, 4, mode='wrap'); H = np.stack([q2, q2 - n * (y * .55)[:, None] * 1.0, q2 - n * (y * 1.02)[:, None]]); c = H.mean((0, 1)); H2 = H + birim(H - c) * [0, 0, 0]; o = loft('sunger', H2, True, (False, False)); degis(o, 'SOLIDIFY', thickness=.011, offset=0); uygula(o); P['sunger'].append(o)
    # kafa bandı: kaskın çevresinden
    f = np.r_[np.linspace(62, 180, 40)]
    for s in (-1, 1):
        z = np.interp(f, [62, 80, 110, 145, 180], [1.664, 1.690, 1.707, 1.694, 1.680]); pay = np.interp(f, [62, 72, 86, 108, 122, 180], [.006, .012, .0165, .0165, .010, .004]); p, n = K.nok(s * f, K.enlem(z), pay); b = yer(np.array([s * .97]), np.array([.002]), .003); p = np.concatenate([b, p]); n = np.concatenate([n[:1], n]); p = egri(p[::3], 44); n = birim(np.c_[p[:, 0], p[:, 1] - K.C[1], (p[:, 2] - K.C[2]) * .35]); P['dokuma'].append(kayis('bant%d' % s, p, n, .036, .0022, seg=4))
    return P
def kulaklikKur(v, yb):
    P = {'plastik': [], 'sunger': [], 'lastik': [], 'dokuma': []}
    for s in (-1, 1):
        m = np.array([s * .083, -.046, 1.629]); H = []; f = np.linspace(0, 2 * np.pi, 32, endpoint=False); se = lambda q, u: np.sign(q) * np.abs(q) ** u
        for d, w, h in ((-.004, .026, .034), (.012, .028, .036), (.014, .0295, .0375), (.026, .0295, .0375), (.031, .027, .035), (.034, .021, .029), (.035, .008, .012)): H.append(np.stack([np.full(32, m[0] + s * d), m[1] + w * se(np.cos(f), .72), m[2] + h * se(np.sin(f), .72)], 1))
        H = np.array(H); H = H if s > 0 else H[:, ::-1]; P['sunger'].append(loft('kp%d' % s, H[:2], True, (False, False))); P['plastik'].append(loft('ku%d' % s, H[1:], True, (True, True))); d = kutu('kd%d' % s, .010, .020, .034, .003, 3); tasi(d, m + [s * .036, 0, .002]); P['plastik'].append(d); a = np.array([m + [s * .030, .002, .030], m + [s * .034, .004, .052], m + [s * .031, .004, .076], m + [s * .026, .004, .092]]); t = egri(a, 14); P['plastik'].append(kayis('kk%d' % s, t, np.tile([s * 1., 0, .15], (14, 1)), .016, .006))
        if s > 0: a = np.array([m + [.026, -.020, -.020], m + [.026, -.045, -.034], [.082, -.128, 1.588], [.050, -.170, 1.583], [.026, -.183, 1.584]]); P['lastik'].append(boru('mikk', egri(a, 26), .0022, 8)); c = kutu('mik', .024, .013, .014, .0055, 4); tasi(c, (.018, -.184, 1.584), (0, 0, 12)); P['sunger'].append(c)
        a = np.array([m + [s * .020, .018, -.028], [s * .098, -.005, 1.560], [s * .094, .012, 1.520], [s * .088, .030, 1.480], [s * .086, .045, 1.440]]); P['lastik'].append(boru('kablo%d' % s, egri(a, 24), .0022, 7))
    # çene kayışı
    for s in (-1, 1):
        for j, a in enumerate((np.array([[.094, -.110, 1.688], [.088, -.108, 1.640], [.077, -.108, 1.595], [.055, -.122, 1.556], [.020, -.143, 1.530]]), np.array([[.092, .012, 1.672], [.088, -.012, 1.630], [.080, -.060, 1.585], [.068, -.098, 1.566]]))):
            q = egri(a * [s, 1, 1], 26); p, n = oturt(yb, q, .0018); u = np.linspace(0, 1, 26)[:, None]; ust = np.clip(1 - u / .35, 0, 1); p = p * (1 - ust) + q * ust; p = yum1(p, 3); n = birim(yum1(n, 5)); P['dokuma'].append(kayis('cene%d%d' % (s, j), p, n, .018, .0018, seg=2))
    q = egri(np.array([[-.030, -.138, 1.538], [0, -.153, 1.535], [.030, -.138, 1.538]]), 13); p, n = oturt(yb, q, .003); P['plastik'].append(kayis('cenelik', p, n, .026, .0045, seg=3)); return P
