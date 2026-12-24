# Eldiven: elin kendi örgüsünden, dikiş payı kadar kalın; eklem koruyucu, bilek bandı
from bas import *
def eklemYer(v, ad): return v[grup(ad)].mean(0)
def elCerceve(v):
    J = {k: eklemYer(v, 'joint-l-' + k) for k in ['hand'] + [f'finger-{i}-{j}' for i in range(1, 6) for j in range(1, 5)]}; w = J['hand']; m = J['finger-3-1']; n = np.cross(m - w, J['finger-2-1'] - J['finger-5-1']); n = birim(n); b = J['finger-1-4'] - (w + m) / 2; n = -n if n @ b > 0 else n; return J, n
def eldiven(v, ad='eldiven', pay=.0013, sev=2, bilek=.052):
    K = agirlikKur(v); e = [j for j, a in enumerate(K['ad']) if a.split('_')[0] in ('hand', 'thumb', 'index', 'middle', 'ring', 'pinky')]; F = yuzler({'body'}); c = np.array([v[f].mean(0) for f in F]); k = np.nonzero((c[:, 0] > .40))[0]; W = agirlik(v, c[k])[:, e].sum(1); s = kolBoy(c[k])[0]; uz_ = np.linalg.norm(KOL[2] - KOL[1]); al = [F[i] for i, w, q in zip(k, W, s) if w > .5 or q > 2 - bilek / uz_]; o = parca(ad, v, al); kucult(o, sev); a = noktalar(o).astype(float); s = kolBoy(a)[0]; n = normaller(o); p = pay + .0022 * yum(2.0, 1.86, s); noktaYaz(o, a + n * p[:, None]); yumusat(o, 3, .5); return o
def eldivenParca(v, g):
    P = {'kaucuk': [], 'dokuma': [], 'cirt': []}; J, n = elCerceve(v); y = Yuzey(g); w = J['hand']
    M = [J[f'finger-{i}-1'] for i in range(2, 6)]; ileri = birim(J['finger-3-1'] - w)
    # eklem köprüsü
    q = np.array([M[0] + (M[0] - M[1]) * .30] + M + [M[3] + (M[3] - M[2]) * .30]); q = egri(q, 33); pp, nn = [], []
    for u in q:
        a, b = y.isin(u + n * .06, -n, .12); a, b = (a, b) if a is not None else y.yakin(u); pp.append(a); nn.append(b)
    pp = yum1(np.array(pp), 3); nn = birim(yum1(np.array(nn), 6)); t = np.linspace(0, 1, 33); kab = np.interp(t, np.linspace(0, 1, 34), np.abs(np.sin(np.linspace(0, 1, 34) * np.pi * 4.0))) ; H = []
    T = tegetler(pp); yan = birim(np.cross(nn, T)); yan *= np.sign((yan @ ileri))[:, None]
    for x, h in ((-.017, 0), (-.0155, .0028), (-.009, .0062), (.0, .0082), (.009, .0070), (.0135, .0034), (.015, 0)): H.append(pp + yan * x + nn * (h * (.62 + .38 * kab) * np.clip(np.minimum(t, 1 - t) / .06, .25, 1))[:, None] - nn * .0006)
    H = np.stack(H, 1); o = loft('eklem', H[:, ::-1], False); degis(o, 'SOLIDIFY', thickness=.0012, offset=-1); uygula(o); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); P['kaucuk'].append(o)
    # parmak sırtı pedleri
    for i in range(1, 6):
        for j in ((1, 2) if i > 1 else (2,)):
            a, b = J[f'finger-{i}-{j}'], J[f'finger-{i}-{j + 1}']; l = np.linalg.norm(b - a); d = (b - a) / l
            if i == 1: nb = birim(np.cross(d, np.cross(n + .9 * birim(np.cross(ileri, n)) * np.sign((J['finger-1-1'] - M[0]) @ np.cross(ileri, n)), d)))
            else: nb = birim(n - d * (n @ d))
            m = a + d * l * (.60 if j == 1 else .5); u, b2 = y.isin(m + nb * .04, -nb, .08)
            if u is None: continue
            k = kutu('ped%d%d' % (i, j), .0105 - .0008 * (i == 5), .0030, l * (.46 if j == 1 else .42), .0014, 3); R = np.stack([np.cross(d, -nb) * -1, -nb, d], 1); R[:, 0] = np.cross(R[:, 1], R[:, 2]); tasi(k, u + nb * .0006, R); P['kaucuk'].append(k)
    # bilek bandı
    b = birim(KOL[2] - KOL[1]); m = KOL[2] - b * .006; e1 = birim(np.cross(b, [0, 0, 1.])); e2 = np.cross(b, e1); f = np.linspace(0, 2 * np.pi, 40, endpoint=False); pp, nn = [], []
    for t in f: d = e1 * np.cos(t) + e2 * np.sin(t); a, c = y.isin(m + d * .08, -d, .1); a = a if a is not None else m + d * .03; pp.append(a + d * .0004); nn.append(d)
    pp = yum1(np.array(pp), 3, True); o = kayis('bilek', pp, np.array(nn), .026, .0022, True, seg=3); P['dokuma'].append(o); i = int(np.argmax(np.array(nn) @ n)); R = np.stack([np.cross(-np.array(nn)[i], b), -np.array(nn)[i], b], 1); c = yastik('bilekc', yuvarlakDikdortgen(.030, .021, .003), .0024, .0008, 2, .006); tasi(c, pp[i] + np.array(nn)[i] * .0022, R); P['cirt'].append(c); return P
def elSirt(q, e, n, J):
    y = getattr(elSirt, 'y', None)
    if y is None: y = cKDTree(noktalar(e)); elSirt.y = y; elSirt.n = normaller(e)
    i = y.query(q, k=6)[1]; m = elSirt.n[i].mean(1); return (m @ n > -.12).astype(int)
if __name__ == '__main__':
    temiz(); v = govdeKur(); g = eldiven(v); ver(g, mal('e', (.02, .021, .023), .75)); P = eldivenParca(v, g); [ver(o, bpy.data.materials.get(k) or mal(k, (.015, .015, .016), .5)) for k, l in P.items() for o in l]; J, n = elCerceve(v); c = tuple(J['finger-3-1']); print(n, len(noktalar(g))); isikKur(3); s = bpy.context.scene
    from PIL import Image
    im = Image.new('RGB', (2000, 560))
    for i, d in enumerate((n, -n, n + .8 * np.cross(n, birim(J['finger-3-1'] - J['hand'])), n * .3 - np.cross(n, birim(J['finger-3-1'] - J['hand'])))): k = kamera(np.array(c) + birim(d) * .55, c, 70); cek('/tmp/_e.png', 500, 560, 24); im.paste(Image.open('/tmp/_e.png').convert('RGB'), (i * 500, 0)); bpy.data.objects.remove(k)
    im.save(CIK + 'el.jpg', quality=92)
