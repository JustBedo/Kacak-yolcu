# kedi.py'nin devamı: duruşlar ve döngüler. Ayaklar yere iki kemikli çözümle basar
def E(p=0, y=0, r=0): return Rot.from_euler('YXZ', [y, p, r], degrees=True).as_matrix() # p>0: burun yukarı
def hiza(a, b): # a yönünü b'ye getiren en kısa dönüş
    a = a / np.linalg.norm(a); b = b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b
    if c < -.9999: return Rot.from_rotvec([np.pi, 0, 0]).as_matrix()
    K = A([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
def iki(o, h, l1, l2, buk): # o'dan h'ye iki kemik; buk: eklemin çıktığı yön
    d = h - o; u = np.linalg.norm(d); u2 = np.clip(u, abs(l1 - l2) + 1e-4, (l1 + l2) * .999); d = d / max(u, 1e-9); a = (l1 * l1 - l2 * l2 + u2 * u2) / (2 * u2); k = np.sqrt(max(l1 * l1 - a * a, 0)); b = A(buk, float); b = b - d * (b @ d); b /= np.linalg.norm(b); return o + d * a + b * k, o + d * u2
def cizgi(a, b): # kemiğin yönü ve yanı: burkulmasın
    return b - a
BOYU = lambda a, b: np.linalg.norm(J[b] - J[a])
def poz(kok=(0, 0, 0), kd=(0, 0, 0), bel=(0, 0, 0), gog=(0, 0, 0), boy=(0, 0, 0), bas=(0, 0, 0), kuy=None, on=None, arka=None, onp=(0, 0), arkap=(0, 0), topuk=None, dirsek=((0, .1, 1), (0, .1, 1)), diz=((0, .3, -1), (0, .3, -1)), kulak=(0, 0), govdeye=False, goz=0.):
    # on/arka: (R, L) patinin varacağı yer (dinlenme yerine göre kayma); onp/arkap: patinin eğimi; topuk: ayak kemiğinin eğimi (0 dinlenme, eksi: yere yatık)
    G = [None] * len(AD); P = np.zeros((len(AD), 3)); kuy = kuy or [(0, 0)] * 7
    def kon(a, M): i = NO[a]; q = ANA[i]; G[i] = M; P[i] = P[q] + G[q] @ (KON[i] - KON[q]) if q >= 0 else KON[0] + A(kok)
    kon('kok', E(*kd))
    for a, d in (('bel', bel), ('gogus', gog), ('boyun', boy), ('bas', bas)): kon(a, G[ANA[NO[a]]] @ E(*d))
    for i in range(7): kon(f'k{i}', G[ANA[NO[f'k{i}']]] @ E(kuy[i][0], kuy[i][1]))
    kd_ = G[0] if govdeye else np.eye(3)
    for t, a in enumerate('RL'):
        s = 1 if t == 0 else -1; o, e, w = f'omuz{a}', f'dirsek{a}', f'bilek{a}'; kon(o, np.eye(3)); ta = A((on or ((0, 0, 0),) * 2)[t], float); hd = KON[0] + A(kok) + kd_ @ (J[w] + ta - KON[0]) if govdeye else J[w] + ta
        ek, ew = iki(P[NO[o]], hd, BOYU(o, e), BOYU(e, w), kd_ @ A(dirsek[t], float) * A([1, 1, 1])); kon(o, hiza(J[e] - J[o], ek - P[NO[o]])); kon(e, hiza(J[w] - J[e], ew - ek)); kon(w, kd_ @ E(onp[t]))
        h, k, n, b = f'kalca{a}', f'diz{a}', f'topuk{a}', f'pati{a}'; kon(h, np.eye(3)); ta = A((arka or ((0, 0, 0),) * 2)[t], float); hb = KON[0] + A(kok) + kd_ @ (J[b] + ta - KON[0]) if govdeye else J[b] + ta; Mt = kd_ @ E((topuk or (0, 0))[t]); hn = hb - Mt @ (J[b] - J[n])
        kk, kn = iki(P[NO[h]], hn, BOYU(h, k), BOYU(k, n), kd_ @ A(diz[t], float)); kon(h, hiza(J[k] - J[h], kk - P[NO[h]])); kon(k, hiza(J[n] - J[k], kn - kk)); kon(n, Mt); kon(b, kd_ @ E(arkap[t])); kon(f'kulak{a}', G[NO['bas']] @ E(kulak[0], -s * kulak[1]))
    Y = [G[i] if ANA[i] < 0 else G[ANA[i]].T @ G[i] for i in range(len(AD))]; q = Rot.from_matrix(np.stack(Y)).as_quat(); return dict(q=q, k=P[0] - KON[0], P=P, goz=goz, acik=max([np.linalg.norm(P[NO[f'bilek{a}']] - (J[f'bilek{a}'] + A((on or ((0, 0, 0),) * 2)[t]))) for t, a in enumerate('RL')] + [np.linalg.norm(P[NO[f'pati{a}']] - (J[f'pati{a}'] + A((arka or ((0, 0, 0),) * 2)[t]))) for t, a in enumerate('RL')]))
sn = lambda x: np.sin(2 * np.pi * x); cs = lambda x: np.cos(2 * np.pi * x)
KUY = [(-28, 0), (-18, 0), (-5, 0), (10, 0), (18, 0), (22, 0), (20, 0)] # aşağı sarkıp ucu kalkık (p<0: arkaya giden kuyruk yükselir)
def kuyruk(ilk, *k): return [(ilk, 0)] + [(x, 0) for x in k]
def adim(f, duty, boy_, kal): # ayak döngüsü: (z kayması, yükseklik)
    f = f % 1
    if f < duty: return -boy_ / 2 + boy_ * f / duty, 0.
    t = (f - duty) / (1 - duty); e = t * t * (3 - 2 * t); return boy_ / 2 - boy_ * e, kal * np.sin(np.pi * t) ** .8
KLIP = {}
dik_kuy = [(-46, 0), (-18, 0), (-6, 0), (0, 0), (8, 0), (18, 0), (26, 0)]; sark = [(44, 0), (14, 0), (0, 0), (-12, 0), (-18, 0), (-18, 0), (-18, 0)]
def dur(f): return poz(kok=(0, -.004 + .0012 * sn(f), 0), boy=(6, 0), bas=(-4 + 1 * sn(f), 0), kuy=[(a, 5 * sn(f - i * .09)) for i, (a, _) in enumerate(sark)])
def yuru(f):
    B, D, K = .150, .64, .026; z = [adim(f + o, D, B, K) for o in (.75, .25, .5, .0)] # ön sağ, ön sol, arka sağ, arka sol
    return poz(kok=(.004 * sn(f), -.010 + .004 * cs(2 * f), 0), kd=(1.2 * cs(2 * f), 4 * sn(f + .1), 3 * sn(f)), bel=(0, -4 * sn(f + .1), -1.5 * sn(f)), gog=(-1, -3 * sn(f + .1), -3 * sn(f)), boy=(-6 + 2 * cs(2 * f), 2 * sn(f), 0), bas=(5 - 2 * cs(2 * f), 2 * sn(f), 0),
        on=[(-(1 - 2 * i) * .008, z[i][1], z[i][0] - .012) for i in (0, 1)], arka=[(-(1 - 2 * i) * .008, z[i + 2][1], z[i + 2][0]) for i in (0, 1)], onp=[-z[i][1] * 1700 for i in (0, 1)], arkap=[-z[i + 2][1] * 1300 for i in (0, 1)], topuk=[-max(z[i + 2][0], 0) * 330 - z[i + 2][1] * 500 for i in (0, 1)], kuy=[(a, 7 * sn(f - i * .10)) for i, (a, _) in enumerate(dik_kuy)])
def kos(f):
    q = cs(f); z = [adim(f + o, .34, .23, .055) for o in (.52, .44, .06, .0)]
    return poz(kok=(0, -.018 + .024 * sn(f + .02), 0), kd=(-13 * q - 3, 0), bel=(17 * q, 0), gog=(12 * q, 0), boy=(-26 - 9 * q, 0), bas=(24 - 6 * q, 0), on=[(0, z[i][1] + .0, z[i][0] - .035) for i in (0, 1)], arka=[(0, z[i + 2][1], z[i + 2][0] - .020) for i in (0, 1)], onp=[-z[i][1] * 1100 for i in (0, 1)], arkap=[-z[i + 2][1] * 900 for i in (0, 1)], topuk=[-max(z[i + 2][0] + .02, 0) * 260 - z[i + 2][1] * 500 for i in (0, 1)], kuy=[(8 + 14 * q, 0), (6 * q, 0), (4, 0), (0, 0), (-6 * q, 0), (-8 * q, 0), (-8, 0)], kulak=(-32, 0))
OTK = [(-26, 14), (-12, 26), (2, 30), (4, 32), (4, 32), (2, 32), (0, 30)] # kuyruk yere iner, patilere dolanır
OT = dict(kok=(0, -.150, -.010), kd=(43, 0), bel=(4, 0), gog=(-6, 0), boy=(-6, 0), bas=(-34, 0), on=[(-.012, 0, .000), (.012, 0, .000)], arka=[(.012, -.004, -.055), (-.012, -.004, -.055)], topuk=(62, 62), diz=((.45, .55, -1), (-.45, .55, -1)), kuy=OTK)
def otur(f): return poz(**{**OT, 'kok': (0, -.150 + .0008 * sn(f), -.010), 'gog': (-6 + .8 * sn(f), 0), 'bas': (-34 - .8 * sn(f), 0)})
def yala(f): # sağ patisini yalar, başını patiye götürür
    c = .5 + .5 * sn(2 * f); return poz(**{**OT, 'boy': (-20 - 5 * c, -10, 0), 'bas': (-38 - 13 * c, -10, 9), 'on': [(-.010, .140 + .010 * c, -.058 + .006 * c), (.012, 0, 0)], 'onp': (-62 - 16 * c, 0), 'dirsek': ((.7, -.4, 1), (0, .1, 1)), 'goz': .72})
def yat(f): # ön patiler ileride, arkası toplu
    return poz(kok=(0, -.156, 0), kd=(3, 0, 0), bel=(0, 0), gog=(5 + .7 * sn(f), 0), boy=(6, 0), bas=(-10 - .7 * sn(f), 0), on=[(.004, -.030, -.098), (-.004, -.030, -.088)], onp=(0, 0), dirsek=((.25, .1, 1), (-.25, .1, 1)), arka=[(.024, -.004, -.075), (-.024, -.004, -.075)], topuk=(62, 62), diz=((.35, .12, -1), (-.35, .12, -1)), kuy=[(34, 10), (6, 18), (-22, 24), (-16, 26), (-4, 28), (0, 28), (0, 26)], goz=.12)
def somun(f): # patileri altında, gözleri kısık
    return poz(kok=(0, -.153, 0), kd=(-2, 0, 0), gog=(5 + .8 * sn(f), 0), boy=(-6, 0), bas=(-4 - .8 * sn(f), 0), on=[(-.010, -.026, .012), (.010, -.026, .012)], onp=(-70, -70), dirsek=((.2, .3, 1), (-.2, .3, 1)), arka=[(.018, -.004, -.070), (-.018, -.004, -.070)], topuk=(62, 62), diz=((.35, .12, -1), (-.35, .12, -1)), kuy=[(36, 16), (6, 24), (-20, 30), (-16, 32), (-4, 34), (0, 34), (0, 32)], goz=.86)
def uyu(f): # yan yatmış, güneşleniyor
    return poz(kok=(0, -.164, 0), kd=(0, 0, 82), bel=(4, 0, 2 + .8 * sn(f)), gog=(6, 0, 2), boy=(-10, 6, -4), bas=(-6, 10, -12), on=[(-.012, .012, -.075), (.010, .030, -.055)], onp=(-28, -40), arka=[(-.010, .020, -.040), (.012, .010, .015)], topuk=(-20, -6), arkap=(-20, -20), govdeye=True, kuy=[(-24, -26), (-4, -8), (8, 14), (12, 14), (14, 5), (16, 2 * sn(f)), (16, 4 * sn(f))], goz=1.)
def cok(f): # sıçramaya hazırlık, ürkme
    return poz(kok=(0, -.075, .004), kd=(-6, 0), gog=(-2, 0), boy=(-8, 0), bas=(16, 0), arka=[(.006, 0, -.020), (-.006, 0, -.020)], topuk=(28, 28), on=[(0, 0, -.012), (0, 0, -.012)], kuy=[(24, 0), (4, 0), (-6, 0), (-8, 0), (-8, 0), (-6, 0), (-4, 0)], kulak=(-38, 0))
def sicra(f): # havada
    return poz(kok=(0, 0, 0), kd=(6, 0), bel=(4, 0), gog=(4, 0), boy=(-14, 0), bas=(6, 0), on=[(0, .070, -.105), (0, .062, -.092)], onp=(-10, -10), arka=[(0, .010, .115), (0, .014, .105)], topuk=(-52, -52), arkap=(-60, -60), kuy=[(6, 0), (4, 0), (-2, 0), (-4, 0), (-6, 0), (-4, 0), (0, 0)])
def gerin(f): # ön patiler ileride, arkası havada
    return poz(kok=(0, .004, .012), kd=(-24, 0), bel=(-10, 0), gog=(10, 0), boy=(24, 0), bas=(6, 0), on=[(0, 0, -.092), (0, 0, -.086)], kuy=[(-34, 0), (-14, 0), (-4, 0), (6, 0), (14, 0), (18, 0), (20, 0)], goz=1.)
for ad, f, n, sure in ((dur, dur, 12, 3.6), (yuru, yuru, 24, .62), (kos, kos, 16, .30), (otur, otur, 12, 3.2), (yala, yala, 24, 1.5), (yat, yat, 12, 3.2), (somun, somun, 12, 3.6), (uyu, uyu, 12, 4.0), (cok, cok, 1, 1.), (sicra, sicra, 1, 1.), (gerin, gerin, 1, 1.)):
    L = [f(i / n) for i in range(n)]; print(ad.__name__, 'yetişmeyen ayak mm', round(max(x['acik'] for x in L) * 1000, 1), 'omuz y', L[0]['P'][NO['omuzR']][1].round(3), 'kalça y', L[0]['P'][NO['kalcaR']][1].round(3), 'kuyruk en alçak', L[0]['P'][NO['k0']:NO['k6'] + 1, 1].min().round(3)); KLIP[f.__name__] = dict(sure=sure, goz=L[0]['goz'], kok=[np.round(x['k'], 5).tolist() for x in L], q=[np.round(x['q'], 5).ravel().tolist() for x in L])
json.dump(dict(kemik=AD, ana=ANA, yer=np.round(KON, 5).tolist(), klip=KLIP), open(BURA + '/../oyun/veri/kedi.json', 'w'), separators=(',', ':')); print('duruş', list(KLIP))
