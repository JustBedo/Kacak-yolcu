# Saldıran karakter: kapüşonlu mont, atkı, göğüs askısı, gözleri görünen maske
from savunan import *
def sikC(x, k, s):
    z = x[:, 2]; r = np.full(len(x), 9.); g = (k < .3); r = np.where(g & (np.abs(z - 1.095) < .016), .016, r); r = np.where(g & (z > 1.05) & (z < 1.24) & (np.abs(x[:, 0]) < .15) & (x[:, 1] < 0), .020, r); r = np.where(g & (z > 1.12) & (np.abs(np.abs(x[:, 0]) - .098) < .022), .014, r); return np.where((k < .5) & (z < .915), .024, r)
def mont(v, alan):
    return gomlek(v, alan, 'mont', alt=.875, yuz=6500, tohum=14, sikma=sikC, bol=1.75, kolBol=1.35, boyun=1.492, yakaEgim=-.28, kolSon=.008, govdeBoy=(1.10, 1.12, 1.10, 1.07, 1.05, 1.0), tutG=.0009, etekSerbest=True, kare=70)
def kapuson(v, alan, ad='kapuson', tohum=21):
    """sırta düşmüş kapüşon: boyundan çıkıp dışa devrilen, sırta yaslanan kalın kıvrım"""
    n = 90; a = np.linspace(-128, 128, n) * D2; w = np.clip(np.cos(a * .70), 0, 1) ** 1.1; H = []; ark = np.array([(0, -.012), (.004, .020), (.016, .046), (.036, .056), (.058, .046), (.074, .020), (.082, -.018), (.084, -.060), (.080, -.100), (.068, -.136), (.046, -.156), (.024, -.150), (.014, -.120), (.012, -.080)]); on = np.array([(0, -.010), (.003, .010), (.010, .024), (.020, .028), (.030, .022), (.036, .008), (.038, -.008), (.036, -.020), (.032, -.028), (.026, -.032), (.020, -.032), (.014, -.028), (.010, -.020), (.008, -.012)]); ark, on = egri(ark, 30), egri(on, 30)
    for i in range(30): r = on[i] * (1 - w[:, None]) + ark[i] * w[:, None]; rx, ry = .092 + r[:, 0], .082 + r[:, 0] * 1.05; H.append(np.stack([rx * np.sin(a), -.030 + ry * np.cos(a), 1.488 + r[:, 1] + .010 * np.cos(a)], 1))
    o = loft(ad, np.array(H), False); kucult(o, 1); x = noktalar(o).astype(float); G = Rast(tohum); t = alan.agac.query(x[:1])[0]; bas = H[0]; pim = cKDTree(bas).query(x)[0] < .004
    benzet(o, alan, pim=pim, buyu=lambda m_, d: 1.07 + .07 * G(m_, .07), kare=70, egil=2.5e-4, yercekim=.7, surt=.7, sonum=.975, kendi=.0065, kendiAra=3, dmin=.006, titre=.0015, hedef=x, hedefW=np.full(len(x), .0008)); degis(o, 'SOLIDIFY', thickness=.0032, offset=0); uygula(o); yumusat(o, 2, .4); return o
def atki(v, alan, ad='atki', tohum=31):
    """boyna dolanmış kalın atkı: iki kat halka, bollukla kendi üstüne yığılır"""
    n, m = 110, 30; f = np.linspace(0, 2 * np.pi, n, endpoint=False); H = []
    for i in range(m): t = i / (m - 1); s = np.sin(np.pi * t); H.append(np.stack([(.090 + .030 * s) * np.sin(f), -.045 - (.105 + .030 * s) * np.cos(f) + .010 * (1 - t), 1.462 + .150 * t + .012 * np.cos(f) * -1 + .012 * np.sin(2 * f + 1)], 1))
    o = loft(ad, np.array(H), True, (False, False)); kucult(o, 1); x = noktalar(o).astype(float); G = Rast(tohum); t = np.clip((x[:, 2] - 1.462) / .15, 0, 1)
    def buyu(m_, d): q = d[:, 2] ** 2; return 1.42 * q + 1.13 * (1 - q) + .07 * G(m_, .06)
    benzet(o, alan, pim=None, buyu=buyu, kare=110, egil=1.2e-4, yercekim=.8, surt=.6, sonum=.975, kendi=.006, kendiAra=3, dmin=.007, dmax=np.full(len(x), .058), titre=.0015, hedef=x, hedefW=np.full(len(x), .0006)); degis(o, 'SOLIDIFY', thickness=.0034, offset=0); uygula(o); yumusat(o, 2, .4); return o
def goz(v):
    """göz küreleri: önü -y'ye bakan, UV'si iris boyaması için düz izdüşüm"""
    l = []
    for s, k in ((1, 'l'), (-1, 'r')):
        c = v[np.unique(np.concatenate([np.array(f) for f in yuzler({f'helper-{k}-eye'})]))]; m = c.mean(0); r = (np.ptp(c[:, 0]) + np.ptp(c[:, 2])) / 4; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=r * .985); o = bm_nesne('goz' + k, bm); a = noktalar(o).astype(float) @ np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]]).T; a[:, 1] -= .0011 * np.exp(-((a[:, 0] ** 2 + a[:, 2] ** 2) / (.0062 ** 2)) ** 2) * (a[:, 1] < 0); noktaYaz(o, a + m); lv = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', lv); q = a[lv]; o.data.uv_layers.new(name='metre').uv.foreach_set('vector', np.stack([q[:, 0] + np.where(q[:, 1] > 0, .04, 0), q[:, 2]], 1).astype(np.float32).ravel()); o.data.uv_layers.new(name='yer').uv.foreach_set('vector', np.stack([q[:, 0] / r, q[:, 2] / r + np.where(q[:, 1] > 0, 9, 0)], 1).astype(np.float32).ravel()); l.append(o)
    return l
def yuzParca(v):
    """maskenin göz açıklığından görünen ten. Göz kapağının iç astarı atılır, UV gerçek açılımla çıkarılır"""
    F = [f for f in yuzler({'body'}) if v[f][:, 2].mean() > 1.585 and v[f][:, 2].mean() < 1.70 and v[f][:, 1].mean() < -.085 and abs(v[f][:, 0].mean()) < .078]; o = parca('yuz', v, F); kucult(o, 2); m = o.data; K = []
    for k in 'lr': c = v[np.unique(np.concatenate([np.array(f) for f in yuzler({f'helper-{k}-eye'})]))]; K.append((c.mean(0), (np.ptp(c[:, 0]) + np.ptp(c[:, 2])) / 4))
    bm = bmesh.new(); bm.from_mesh(m); sil = []
    for f in bm.faces:
        p, n = np.array(f.calc_center_median()), np.array(f.normal); c, r = min(K, key=lambda q: np.linalg.norm(q[0] - p)); d = c - p; u = np.linalg.norm(d)
        if u < r * 1.25 and (n @ d / u > .35 or p[1] > c[1] - r * .35): sil.append(f)
    bmesh.ops.delete(bm, geom=sil, context='FACES'); l = max(_adalar(bm), key=len); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f not in l], context='FACES'); bm.to_mesh(m); bm.free(); uvAc(o, 180); return o
def _adalar(bm):
    kal = set(bm.faces); R = []
    while kal:
        s = [kal.pop()]; g = set(s)
        while s:
            f = s.pop()
            for e in f.edges:
                for q in e.link_faces:
                    if q in kal: kal.discard(q); g.add(q); s.append(q)
        R.append(g)
    return R
def gizliSil(P, y, uz_=.03):
    """pantolonun altında kalan bot ayrıntılarını atar (dışarıdan görünmez, kumaşı da delmez)"""
    for k in list(P):
        for o in list(P[k]):
            a = noktalar(o).astype(float); n = normaller(o); i = np.linspace(0, len(a) - 1, 24).astype(int); c = a.mean(0); ort = 0
            for j in i: q, _ = y.isin(a[j] - n[j] * .0005, n[j], uz_); ort += q is not None
            if ort >= 13: P[k].remove(o); bpy.data.objects.remove(o)
def maske(v, bl):
    """balaklavaya göz açıklığı ve kıvrık kenar"""
    o = kopya(bl, 'maske'); a = noktalar(o).astype(float); x, y, z = a.T; f = ((np.abs(x) / .0585) ** 2.6 + (np.abs(z - 1.6415 + .10 * np.abs(x) ** 1.0 * .35) / np.where(z > 1.6415, .0235, .0195)) ** 2.4) - 1; f = np.where(y < -.075, f, 1.); kesAlan(o, f); R = [r for r in halkalar(o) if noktalar(o)[r][:, 2].mean() > 1.55]; q = yum1(esit(noktalar(o)[R[0]], 90, True), 5, True); k = boru('maskek', q, .0021, 8, True); return o, k
def eyerYol(gy, X, A, m=(-.012, 1.27), pay=.002, r=.5):
    """omuz üstünden geçen yol: A açıları (0 ön yatay, 90 tepe, 180 arka), X yan konumlar"""
    P, N = [], []
    for x, a in zip(X, A): d = np.array([0, -math.cos(a * D2), math.sin(a * D2)]); c = np.array([x, m[0], m[1]]); q, n = gy.isin(c + d * r, -d); P.append(q if q is not None else (P[-1] if P else c + d * .15)); N.append(n if n is not None else d)
    P = yum1(np.array(P), 4); N = birim(yum1(np.array(N), 8)); return P + N * pay, N
def askiKur(gm, gov):
    """göğüs askısı: şarjör gözleri, omuz ve bel kayışları, telsiz, bıçak, arkada bel çantası"""
    P = {'aski': [], 'dokuma2': [], 'plastik': [], 'akmag': [], 'lastik': [], 'metal': [], 'tahta': []}
    F = Panel(gov, -1, 1.150, .26, .13, .003); o = yastik('askip', yuvarlakDikdortgen(.335, .150, .016), .008, .003, 2, .016, .001); burus(F.bük(o, 0, 0), .0012, .05, 3); P['aski'].append(o)
    kabart = lambda t: np.sin(np.pi * np.clip(t, 0, 1))
    for i, x in enumerate((-.114, -.038, .038, .114)):
        acik = i in (1, 2); g = kutu('ag%d' % i, .071, .040, .140, .008, 3, (6, 2, 8), (0, -.021, 0)); a = noktalar(g); t = a[:, 2] / .14 + .5; a[:, 1] -= .005 * kabart(t) * (a[:, 1] < -.02) * (1 - (a[:, 0] / .036) ** 2); noktaYaz(g, a); burus(incelt(g, .013), .0016, .04, 5 + i); F.bük(g, x, 0, .008); P['aski'].append(g)
        P['dokuma2'].append(F.bük(kayis('adik%d' % i, np.stack([np.zeros(9), np.full(9, -.0455) - .005 * kabart(np.linspace(0, 1, 9)), np.linspace(-.066, .02, 9)], 1), np.tile([0, -1., 0], (9, 1)), .020, .0014), x, 0, .008))
        if acik:
            s = sarjor('am%d' % i, .062, .026, .11, .24); a = noktalar(s); a[:, 0] -= .010; a[:, 1] -= .021; a[:, 2] += .012; noktaYaz(s, a); F.bük(s, x, 0, .008); P['akmag'].append(s)
            tb = kutu('amt%d' % i, .067, .031, .012, .003, 2, (1, 1, 1), (-.0065, -.021, .1245)); F.bük(tb, x, 0, .008); P['akmag'].append(tb); u = np.linspace(-1, 1, 13); l = np.stack([u * .034, -(.026 + .022 * (1 - np.abs(u) ** 4)), np.full(13, .088)], 1); P['lastik'].append(F.bük(boru('al%d' % i, l, .0022, 6), x, 0, .008))
        else:
            k = yastik('ak%d' % i, yuvarlakDikdortgen(.076, .062, .008), .0045, .0018, 2, .012); a = noktalar(k); a[:, 1] -= .0505; a[:, 2] += .046; noktaYaz(k, a); burus(k, .0008, .03, 50 + i); F.bük(k, x, 0, .008); P['aski'].append(k)
            b = kutu('acit%d' % i, .016, .005, .013, .0024, 3); a = noktalar(b); a[:, 1] -= .057; a[:, 2] += .024; noktaYaz(b, a); F.bük(b, x, 0, .008); P['metal'].append(b); ust = kutu('aku%d' % i, .076, .054, .0045, .0018, 2, (6, 5, 1), (0, -.027, .0765)); F.bük(ust, x, 0, .008); P['aski'].append(ust)
    # omuz kayışları: arkada çapraz iner, bel kayışına bağlanır
    for s in (-1, 1):
        A = np.linspace(-14, 246, 78); X = s * np.interp(A, [-14, 25, 70, 100, 130, 165, 196, 246], [.110, .102, .098, .092, .060, -.012, -.070, -.128]); p, n = eyerYol(gov, X, A, (-.012, 1.27), .0035 + (.0018 if s > 0 else 0)); f0, _ = F.nok(np.array([s * .112]), np.array([.066]), .010); k = (p[:, 2] > 1.215) | (p[:, 1] > 0); p, n = p[k], n[k]
        p = egri(np.concatenate([f0, p[2::3]]), 84); q, n2 = oturt(gov, p, .0); n = birim(yum1(n2, 10)); p = yum1(np.where(((p - q) * n).sum(1)[:, None] < .003, q + n * .003, p), 3); P['dokuma2'].append(kayis('ao%d' % s, p, n, .042, .0034, seg=4)); T = tegetler(p); dik = lambda i: yereDik(p[i], n[i], T[i] * (1 if T[i][2] > 0 else -1))
        tk = toka('at%d' % s, .046, .036, .009); tasi(tk, p[6] + n[6] * .008, dik(6)); P['plastik'].append(tk); P['aski'].append(kayis('aop%d' % s, p[15:36] - n[15:36] * .0006, n[15:36], np.interp(np.linspace(0, 1, 21), [0, .08, .92, 1], [.046, .058, .058, .046]), .0085, seg=6)); tk = toka('ata%d' % s, .046, .036, .009); i = 72; tasi(tk, p[i] + n[i] * .006, dik(i)); P['plastik'].append(tk)
        if s > 0:
            i = 11; R = dik(i); g = kutu('atg', .058, .030, .092, .007, 3, (3, 2, 4), (0, -.015, 0)); incelt(g, .013); burus(g, .001, .04, 33); t = kutu('atl', .050, .026, .112, .005, 3, (1, 1, 1), (0, -.016, .026)); an = boru('ata', np.stack([np.full(10, -.014), np.full(10, -.016), np.linspace(.080, .215, 10)], 1), np.linspace(.0058, .0042, 10), 8); dg = boru('atd', np.stack([np.full(4, .013), np.full(4, -.016), np.linspace(.080, .094, 4)], 1), .0062, 10); bd = kayis('atb', np.stack([np.linspace(-.030, .030, 9), np.full(9, -.0315), np.full(9, .024)], 1), np.tile([0, -1., 0], (9, 1)), .018, .0014)
            for q in (g, t, an, dg, bd): tasi(q, p[i] + n[i] * .004, R)
            P['aski'].append(g); P['plastik'] += [t, dg]; P['lastik'].append(an); P['dokuma2'].append(bd)
        else:
            i = 11; R = dik(i); kn = kutu('bk', .036, .013, .15, .004, 3, (3, 1, 6), (0, -.008, -.03)); incelt(kn, .013); h = boru('bs', np.stack([np.zeros(12), np.full(12, -.009), np.linspace(.050, .158, 12)], 1), [.0105, .0125, .0128, .0116, .0124, .0116, .0124, .0116, .0126, .0132, .0128, .0095], 12); g = kutu('bg', .048, .016, .008, .002, 2, (1, 1, 1), (0, -.009, .049)); ky = kayis('bky', np.stack([np.linspace(-.019, .019, 7), np.full(7, -.0152), np.full(7, .012)], 1), np.tile([0, -1., 0], (7, 1)), .016, .0014)
            for q in (kn, h, g, ky): tasi(q, p[i] + n[i] * .004, R)
            P['aski'].append(kn); P['tahta'].append(h); P['metal'].append(g); P['dokuma2'].append(ky)
    # bel kayışı ve arkada bel çantası
    p, n, _ = cevre(gov, 1.108, (0, .01), 90, 0, 360, .003, .45); i0 = np.nonzero([(q[1] > F.y(np.array(q[0]), 1.108) + .03) for q in p])[0]; P['dokuma2'].append(kayis('abel', p[i0], n[i0], .038, .003, seg=3))
    B = Panel(gov, 1, 1.085, .24, .13, .006); c = kutu('bc', .235, .075, .130, .022, 4, (12, 4, 7), (0, -.038, 0)); a = noktalar(c); a[:, 1] -= .012 * (a[:, 1] < -.04) * (1 - (a[:, 0] / .118) ** 2) * kabart(a[:, 2] / .13 + .5); noktaYaz(c, a); burus(c, .0028, .055, 71); B.bük(c, 0, 0, 0); P['aski'].append(c)
    kp = kutu('bcc', .17, .020, .080, .009, 3, (8, 1, 4), (0, -.092, -.014)); burus(kp, .0016, .05, 73); B.bük(kp, 0, 0, 0); P['aski'].append(kp); u = np.linspace(-.100, .100, 21); P['lastik'].append(B.bük(kayis('bcf', np.stack([u, -.076 - .010 * (1 - (u / .118) ** 2), np.full(21, .044)], 1), np.tile([0, -1., .35], (21, 1)), .010, .0022), 0, 0, 0))
    for x in (-.062, .062): z = np.linspace(-.066, .066, 13); P['dokuma2'].append(B.bük(kayis('bcs%d' % (x > 0), np.stack([np.full(13, x), -.0785 - .0275 * kabart(np.linspace(.04, .96, 13)) ** .5, z], 1), np.tile([0, -1., 0], (13, 1)), .025, .002), 0, 0, 0)); tk = toka('bct%d' % (x > 0), .032, .030, .008); a = noktalar(tk); a += [x, -.104, .040]; noktaYaz(tk, a); B.bük(tk, 0, 0, 0); P['plastik'].append(tk)
    return P
def atkiUc(v, alan, ad='atkiuc'):
    """atkının göğse sarkan ucu"""
    n, m = 14, 40; u, t = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m)); x = .035 + u * (.030 + .030 * t) + .02 * t; y = -.150 - .035 * np.sin(np.pi * np.clip(t * 1.2, 0, 1)) + .008 * np.sin(u * 4 + 2 * t); z = 1.475 - .215 * t + 0 * u; o = loft(ad, np.stack([x, y, z], -1), False); kucult(o, 2); q = noktalar(o).astype(float); G = Rast(41); pim = q[:, 2] > 1.462; benzet(o, alan, pim=pim, buyu=lambda m_, d: 1.05 + .04 * G(m_, .06), kare=70, egil=2e-4, surt=.5, kendi=.006, kendiAra=3, dmin=.006, titre=.002); degis(o, 'SOLIDIFY', thickness=.0034, offset=0); uygula(o); return o
def fermuarYol(m, z0=.885, z1=1.47):
    """montun önünde, kıvrımların üstünden geçen düz fermuar"""
    y = Yuzey(m); Z = np.linspace(z0, z1, 60); Y = []
    for z in Z: q = [y.isin((x, -.6, z), (0, 1, 0))[0] for x in np.linspace(-.013, .013, 7)]; q = [a[1] for a in q if a is not None]; Y.append(min(q) if q else np.nan)
    Y = np.array(Y); Y = np.interp(Z, Z[~np.isnan(Y)], Y[~np.isnan(Y)]); Y = ndi.gaussian_filter1d(ndi.minimum_filter1d(Y, 5), 1.6); p = np.stack([0 * Z, Y - .0008, Z], 1); n = np.tile([0, -1., 0], (60, 1))
    return [kayis('mkap', p, n, .040, .0022, seg=8)], [kayis('fermuar', p - [0, .0021, 0], n, .013, .0012, seg=6)]
def kur2():
    v = govdeKur(); T = Parcalar(); b = parca('govde', v, yuzler({'body'}))
    # botlar önce: pantolon bağcıkların da üstüne düşer
    bo = sakla('bot1', lambda: botm.kalip(v)); uvAc(bo, dikis=dikisKenar(bo, lambda c: (c[:, 0] > np.interp(c[:, 1], [-.2, -.05, .05], [.197, .193, .188])).astype(int))); t, _ = botm.taban(bo); B = botm.botAyrinti(bo, t); B['deri'] = [bo]; B['taban'] = [t]
    if not os.path.exists(ONB + 'pantolon6.blend'): l = [bo] + B['deri2'] + B['bagcik'] + B['metal']; l2 = [aynala(o) for o in l]; A4 = alanKur('alt6', [b] + l + l2, (-.42, -.32, .02), (.42, .30, 1.12), .004); [bpy.data.objects.remove(o) for o in l2]
    else: A4 = None
    p = sakla('pantolon6', lambda: pantolon(v, None, A4, 'pantolon6', alt=.050, tohum=17, bol=1.32, paca=True, uzama=1.0, kare=80))
    yp = Yuzey(p); G = {k: B[k] for k in ('deri2', 'bagcik', 'metal', 'dokuma')}; gizliSil(G, yp)
    A = alanKur('ust5', [b, p], (-.62, -.36, .80), (.62, .28, 1.60)); m = sakla('mont5', lambda: mont(v, A)); A2 = alanKur('boyun5', [b, m], (-.30, -.30, 1.10), (.30, .26, 1.72), .004); h = sakla('kapuson5', lambda: kapuson(v, A2)); A3 = alanKur('boyun6', [b, m, h], (-.26, -.28, 1.20), (.26, .24, 1.70), .004); s = sakla('atki5', lambda: atki(v, A3)); bl = sakla('balaklava1', lambda: balaklava(v)); o, k = maske(v, bl); bpy.data.objects.remove(bl); bpy.data.objects.remove(b)
    y, g = yuzParca(v), goz(v); T.ekle({'ten': [y], 'goz': g, 'orgu': [o, k]}, 'ust'); T.ekle({'mont': [m, h], 'atki': [s]}, 'ust'); gov = govdeYuzey(m, v)
    e = eldiven(v); J, n = elCerceve(v); elSirt.y = None; uvAc(e, dikis=dikisKenar(e, lambda q: elSirt(q, e, n, J))); E = eldivenParca(v, e); E['eldiven'] = [e]
    for D, gr in ((B, 'alt'), (E, 'ust')):
        for k in list(D):
            for o in list(D[k]):
                if k not in ('deri', 'eldiven') and 'metre' not in o.data.uv_layers: uvAc(o)
                D[k].append(aynala(o))
    T.ekle(B, 'alt'); T.ekle(E, 'ust'); T.ekle({'pantolon': [p]}, 'alt'); bc = bacaklar(p); C = cepler({'kumas': [], 'dokuma': []}, bc, None); C['kumas'] += [bacakYama('dizy%d' % s_, bc, s_, 0, .150, .505, .200, kal=.0022, kub=.0012, burusuk=.0010, tohum=61 + s_, pay=.0008) for s_ in (-1, 1)]; T.ekle({'pantolon': C['kumas'], 'dokuma2': C['dokuma']}, 'alt'); T.ekle(askiKur(m, gov), 'yelek'); ym = Yuzey(m); fy = fermuarYol(m)
    T.ekle({'mont': [kolYama('mcep', ym, 1, 4, .105, .120, .125, kal=.0035, kub=.006, burusuk=.0016, tohum=81), kolYama('mcepk', ym, 1, 4, .112, .070, .046, kal=.0085, kub=.001, burusuk=.0006, tohum=82)] + fy[0], 'fermuar': fy[1]}, 'ust')
    for o in T.l:
        if 'metre' not in o.data.uv_layers: uvAc(o)
    return v, T
if __name__ == '__main__':
    t = time.time(); temiz(); v, T = kur2(); print('kurulum', round(time.time() - t, 1), len(T.l), flush=True); R = dict(ten=((.55, .36, .27), .5), goz=((.8, .8, .8), .1), orgu=((.012, .012, .012), .95), mont=((.075, .068, .045), .9), atki=((.19, .055, .025), .95), pantolon=((.13, .10, .065), .9), aski=((.15, .105, .06), .9), dokuma2=((.12, .09, .055), .8), deri=((.06, .035, .02), .5), deri2=((.06, .035, .02), .5), akmag=((.03, .02, .015), .4), tahta=((.12, .05, .02), .5))
    for o in T.l: k = o['mal']; ver(o, bpy.data.materials.get(k) or mal(k, *R.get(k, ((.02, .02, .021), .6))))
    isikKur(1.5); kaydet('/tmp/sl.blend'); acilar(CIK + 'sl1.jpg', [-25, 60, 150, 215], hedef=(0, 0, .87), uz=4.0, orn=20, w=520, h=1000)
