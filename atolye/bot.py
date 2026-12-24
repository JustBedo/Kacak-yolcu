# Taktik bot: ayaktan kalıp çıkarılır, üstüne taban, dil, bağcık
from arac import *
from scipy import ndimage as ndi
def kalip(v, ad='bot', ust=.235):
    o = parca(ad, v, [f for f in yuzler({'body'}) if v[f][:, 2].mean() < .30 and v[f][:, 0].mean() > 0]); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); kucult(o, 1)
    a = noktalar(o); n = normaller(o); z = a[:, 2]; y = a[:, 1]; pay = np.interp(z, [0, .05, .10, .16, .26], [.006, .009, .010, .008, .010]); noktaYaz(o, a + n * pay[:, None]); m = degis(o, 'REMESH', ad='vx', mode='VOXEL', voxel_size=.005); uygula(o, 'vx'); yumusat(o, 60, .7)
    a = noktalar(o); n = normaller(o); noktaYaz(o, a + n * .0045); a = noktalar(o); z, y = a[:, 2], a[:, 1]
    # burun: yüksek, yuvarlak kutu; ucu dik iner, hafif yukarı kalkık
    y0 = y.min(); xm = np.interp(y, *(lambda q: (q, [(lambda w: (w.min() + w.max()) / 2)(a[np.abs(y - k) < .006, 0]) for k in q]))(np.linspace(y0 + .004, -.05, 14))); t = np.clip((-.105 - y) / .06, 0, 1); t = t * t * (3 - 2 * t); u = np.clip((y - y0) / .055, 0, 1); kub = np.sqrt(np.clip(1 - (1 - u) ** 2.4, 0, 1)); hed = .010 + .052 * kub * np.sqrt(np.clip(1 - ((a[:, 0] - xm) / .056) ** 2, .05, 1)); ust_ = np.clip((z - .020) / .014, 0, 1); a[:, 2] += t * ust_ * (np.maximum(hed, z) - z) * .85; g = t * (1 - .55 * np.abs(a[:, 0] - xm) / .05).clip(0, 1); a[:, 1] -= g * .006 * np.clip(1 - u, 0, 1) * np.clip((z - .008) / .02, 0, 1); q = np.clip((-.155 - y) / .06, 0, 1); a[:, 2] = np.maximum(a[:, 2] + q * .003, .001 + q ** 2 * .008); noktaYaz(o, a); yumusat(o, 26, .55)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, .02, ust), plane_no=(0, .12, 1), clear_outer=True); bm.to_mesh(o.data); bm.free(); return o
def cevreYol(o, zust=.045, n=160, yum_=5.):
    """üst kalıbın yukarıdan görünen dış çizgisi (kapalı yol)"""
    import cv2
    a = noktalar(o).astype(float); t = ucgenler(o); t = t[a[t][:, :, 2].min(1) < zust]; b = a[:, :2].min(0) - .02; I = np.zeros((int((np.ptp(a[:, 1]) + .04) / .0005), int((np.ptp(a[:, 0]) + .04) / .0005)), np.uint8); q = np.round((a[t][:, :, :2] - b) / .0005 * 16).astype(np.int32)
    for k in q: cv2.fillConvexPoly(I, k, 255, shift=4)
    c = max(cv2.findContours(I, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float) * .0005 + b; c = esit(c, n, True); s = yum_ / 1000 / (np.linalg.norm(np.diff(c, axis=0), axis=1).mean()); from scipy import ndimage as ndi; d = ndi.gaussian_filter1d(c, s, axis=0, mode='wrap'); return d + (d - ndi.gaussian_filter1d(d, s, axis=0, mode='wrap')) * 1.0
def tabanAlt(y):
    """tabanın alt yüzünün yüksekliği: topuk bloğu, kemer, ayak tarağı, kalkık burun"""
    return np.interp(y, [-.215, -.19, -.15, -.11, -.055, -.022, -.014, .05], [-.0085, -.0135, -.0185, -.0195, -.0180, -.0170, -.0255, -.0255])
def taban(o, ad='taban'):
    dis = cevreYol(o); n = len(dis); c = dis.mean(0); e1, e2 = dis[1] - dis[0], c - dis[0]; dis = dis[::-1] if e1[0] * e2[1] - e1[1] * e2[0] < 0 else dis; t = tegetler(np.c_[dis, np.zeros(n)], True)[:, :2]; nd = np.stack([t[:, 1], -t[:, 0]], 1); nd *= np.sign(((dis - c) * nd).sum(1).mean()); y = dis[:, 1]; burun = np.clip((-.150 - y) / .055, 0, 1) ** 1.5; topuk = np.clip((y - .005) / .045, 0, 1) ** 1.5; kemer = np.exp(-((y + .045) / .030) ** 2); al = tabanAlt(y)
    ust = .0045 + .0125 * burun + .0085 * topuk; H = [] # (dışa pay, alt-üst oranı)
    for p, k in ((-.016, 0), (-.0030, 0), (-.0008, .035), (.0004, .10), (.0010, .30), (.0002, .42), (.0002, .47), (.0016, .56), (.0024, .70), (.0024, .88), (.0016, .96), (.0002, 1.0), (-.0042, 1.0)): H.append(np.c_[dis + nd * (p - .0022 * kemer * (k < .5))[:, None], al * (1 - k) + ust * k])
    s = loft(ad, np.array(H), True, (True, True)); bm = bmesh.new(); bm.from_mesh(s.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(s.data); bm.free(); return s, dis
def disler(o):
    """taban dişleri: kenarda dışa taşan bloklar, ortada V dişler"""
    dis = cevreYol(o); n = len(dis); c = dis.mean(0); t = birim(np.roll(dis, -1, 0) - np.roll(dis, 1, 0)); nd = np.stack([t[:, 1], -t[:, 0]], 1); nd *= np.sign(((dis - c) * nd).sum(1).mean()); L = []; yol = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[dis, dis[:1]], axis=0), axis=1))]; adet = 40
    for j in range(adet):
        i = int(np.searchsorted(yol, yol[-1] * (j + .5) / adet)) % n; p, m = dis[i], nd[i]
        if -.030 < p[1] < -.008: continue
        z = tabanAlt(p[1]); g = kutu('dis%d' % j, .0105, .016 + .004 * (j % 2), .0085, .0013, 2); R = np.stack([np.r_[t[i], 0], np.r_[m, 0], [0, 0, 1.]], 1); R[:, 0] *= np.sign(np.linalg.det(R)); q = p + m * (.0012 - (.016 + .004 * (j % 2)) / 2); tasi(g, (q[0], q[1], z - .0008), R); L.append(g)
    for w in list(np.arange(-.178, -.050, .0165)) + [.002, .0185, .035]:
        k = dis[np.abs(dis[:, 1] - w) < .006]
        if len(k) < 2: continue
        x0, x1 = k[:, 0].min() + .021, k[:, 0].max() - .021; z = tabanAlt(w)
        if x1 - x0 < .012: continue
        for r in (0, 1): g = kutu('ort%d%d' % (int(w * 1000), r), (x1 - x0) * .47, .0078, .0065, .0012, 2); tasi(g, (x0 * (.75 - .5 * r) + x1 * (.25 + .5 * r), w, z - .0004), (0, 0, 20 if r else -20)); L.append(g)
    return L
def botAyrinti(o, t):
    """o: üst kalıp (sağ taraf, +x), t: taban. Dil, bağcık kanadı, kancalar, bağcık, dolgulu yaka, arka çekme halkası, taban dişleri"""
    P = {'deri2': [], 'bagcik': [], 'metal': [], 'lastik': [], 'dokuma': []}; y = Yuzey(o); a = noktalar(o).astype(float); mz = lambda z: (lambda q: (q[:, 0].min() + q[:, 0].max()) / 2)(a[np.abs(a[:, 2] - z) < .004]); my = lambda w: (lambda q: q[np.argsort(q[:, 2])[-8:], 0].mean())(a[(np.abs(a[:, 1] - w) < .004)]); yol, N = [], []
    for z in np.linspace(.232, .125, 12): p, n = y.isin((mz(z), -.6, z), (0, 1, 0)); yol.append(p); N.append(n)
    for w in np.linspace(-.068, -.142, 10): p, n = y.isin((my(w), w, .6), (0, 0, -1)); yol.append(p); N.append(n)
    yol = yum1(egri(yum1(np.array(yol), 3), 60), 6); p, n = oturt(y, yol); n = birim(yum1(n, 10)); T = tegetler(p); yan = birim(np.cross(n, T)); s_ = np.linspace(0, 1, 60)
    en = np.interp(s_, [0, .55, 1], [.030, .026, .021]); P['deri2'].append(kayis('dil', p[:-3] + n[:-3] * .0005, n[:-3], (en * 1.55)[:-3], .0042, seg=6))
    kan = {}
    for q in (-1, 1): k = p + yan * (q * (en + .004))[:, None]; k2, kn = oturt(y, k + n * .01, .0004); k2 = yum1(k2, 4); kn = birim(yum1(kn, 6)); kan[q] = (k2, kn); P['deri2'].append(kayis('kanat%d' % q, k2, kn, .017, .0034, seg=3))
    # kancalar ve bağcık
    sira = np.linspace(4, 53, 9).astype(int); uc = {q: [kan[q][0][i] - q * yan[i] * .001 + kan[q][1][i] * .0045 for i in sira] for q in (-1, 1)}
    for q in (-1, 1):
        for j, i in enumerate(sira): h = kutu('kanca%d%d' % (q, j), .0085, .003, .0075, .0012, 2); R = np.stack([yan[i], -kan[q][1][i], np.cross(yan[i], -kan[q][1][i])], 1); tasi(h, uc[q][j], R); P['metal'].append(h)
    def bag(ad, l, r=.0019): P['bagcik'].append(boru(ad, l, r, 6))
    for j in range(len(sira)):
        i = sira[j]; ort = p[i] + n[i] * .0085; bag('bd%d' % j, egri([uc[-1][j], (uc[-1][j] + ort) / 2 + n[i] * .0012, ort, (uc[1][j] + ort) / 2 + n[i] * .0012, uc[1][j]], 12))
        if j < len(sira) - 1:
            i2 = (sira[j] + sira[j + 1]) // 2; o2 = p[i2] + n[i2] * .0075
            for q in (-1, 1): bag('bc%d%d' % (j, q), egri([uc[q][j], o2 + q * yan[i2] * .006 + n[i2] * (.002 if q > 0 else .0045), o2 - q * yan[i2] * .006 + n[i2] * (.0045 if q < 0 else .002), uc[-q][j + 1]], 14))
    # yaka
    k = kenarlik(o); b = a[k]; c = b.mean(0); f = np.argsort(np.arctan2(b[:, 0] - c[0], b[:, 1] - c[1])); h = yum1(esit(b[f], 64, True), 8, True); P['deri2'].append(boru('yaka', h - [0, 0, .004], .0058, 10, True))
    # arka halka: iki ucu botun arkasına dikili
    zz = np.linspace(.190, .252, 19); ys = np.array([(lambda p: np.nan if p is None else p[1])(y.isin((mz(.2), .6, min(w, .226)), (0, -1, 0))[0]) for w in zz]); ys = ndi.gaussian_filter1d(np.interp(zz, zz[~np.isnan(ys)], ys[~np.isnan(ys)]), 1.5); k = np.linspace(0, 1, 19); q0 = y.isin((mz(.2), .6, .21), (0, -1, 0))[0]; l = np.stack([np.full(19, q0[0]), ys + .0012 + .0095 * np.clip(np.sin(np.pi * np.clip((k - .12) / .88, 0, 1)), 0, 1) ** .8 + .0045 * (k > .9), zz], 1); tn = tegetler(l); P['dokuma'].append(kayis('halka', l, np.stack([np.zeros(19), tn[:, 2], -tn[:, 1]], 1), .017, .0018, seg=3))
    P['lastik'] += disler(o)
    return P
if __name__ == '__main__':
    from giysi import sakla
    temiz(); v = govdeKur(); o = sakla('bot1', lambda: kalip(v)); ver(o, mal('d', (.022, .021, .020), .55)); s, d = taban(o); ver(s, mal('l', (.012, .012, .012), .8)); P = botAyrinti(o, s); R = {'deri2': ((.020, .019, .018), .6), 'bagcik': ((.05, .048, .045), .9), 'metal': ((.3, .3, .3), .35), 'lastik': ((.012, .012, .012), .8), 'dokuma': ((.03, .03, .03), .85)}
    for k, l in P.items(): m = mal(k, *R[k]); [ver(q, m) for q in l]
    isikKur(2.5); acilar(CIK + 'bot.jpg', [-50, 12, 95, 200], hedef=(.19, -.08, .09), uz=.95, orn=20, w=520, h=560)
