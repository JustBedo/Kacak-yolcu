# Kirpi: birinci şahıs tutuşları ve hareketleri. Sol el kaymalı kundakta; fişekler alttan tek tek yüklenir (dolbas, dolbir..., dolson)
from fp_tufek import *
AD = 'kirpi'; POMPA = .084; YOK = (0, 0, -9)
KUNDAK_EL = dict(thumb=(22, 10, 20, 4, 0), index=(34, 38, 22, 0), middle=(38, 42, 24, 0), ring=(40, 44, 25, 0), pinky=(42, 46, 26, 0)); FISEK_EL = dict(thumb=(20, 14, 14, 6, 0), index=(30, 38, 20, 0), middle=(34, 42, 22, 0), ring=(46, 54, 28, 0), pinky=(54, 58, 30, 0))
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    S = SilahOrgu(AD); g = [k for k in S.P if k != 'fisek'] if hasattr(S, 'P') else ['govde', 'mekanizma', 'tetik']; p, y = S.birles(['govde', 'mekanizma', 'tetik']); T = {}; E = elNesne(I, 'r'); H, A, b, _ = kabza(E, Alan(p, y, (-.09, -.16, -.16), (.09, .10, .06)), (0, .30, -.954), (0, -.0565, -.003), (0, .010, -.008), 20, 22, orta=(0, -.003, -.043)); T['kabza'] = Tutus(H, E.yerel(A)[0]); print('kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(4, 14, 8, 3)))[0])
    E = elNesne(I, 'l'); H, A, b, _ = kundak(E, Alan(p, y, (-.11, -.42, -.07), (.11, -.15, .13)), (0, -.284, .032), .025, 56, 8, A0=dict(KUNDAK_EL)); T['kundak'] = Tutus(H, E.yerel(A)[0]); print('kundak', b)
    # fişek: avuç yukarı, fişek işaret ve orta parmağın üstünde, başparmak arkasından iter
    ps, ys = S.birles(['fisek']); u = birim(V(-.42, -.88, .18)); n = V(.06, .16, .98); n = birim(n - u * (n @ u)); J = lambda k, o: (k, E.p[(lambda j: j[np.argmin(np.linalg.norm(E.p[j] - (E.p0[E.no[k]] * (1 - o) + E.uc[E.no[k]] * o), axis=1) + .02 * (1 - E.N[j] @ E.n))])(np.nonzero(E.ana == E.no[k])[0])])
    H, A, b = coz(E, Alan(ps, ys, (-.09, -.20, -.08), (.11, .02, .09)), elYeri(E, V(.026, -.046, -.018), u, n, (.076, .022)), FISEK_EL, hedef=[J('thumb_03_l', .6) + (V(.010, -.064, .017), 1.2), J('index_02_l', .5) + (V(-.004, -.098, .0), 1.0), J('middle_02_l', .5) + (V(-.006, -.078, .0), .8)], degsin=dict(index_02_l=.6, index_03_l=.6, middle_02_l=.6, middle_03_l=.6, thumb_03_l=.6), sert=2.5, tut_=1.2); T['fisek'] = Tutus(H, E.yerel(A)[0]); print('fişek', b)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
AYAR = dict(ad=AD, yer=V(-.146, -.350, -.156), aci=V(3.0, .8, -4), omuz=dict(r=V(-.2555, .166, -.178), l=V(.2355, -.226, -.341)), kutup=dict(r=V(-.251, -.010, -.968), l=V(.442, -.722, -.532)), tepme=.052, kalkis=6.4, tepmeSure=.17, kurmaYolu=0., tetikEksen=(0, -.050, .012), sarjorMil=(0, -.13, .0), cekSure=.80, doldurSure=.5,
    inceleSol=((.105, -.030, .035), (30, 15, 24), dict(l=(.06, .03, .02), r=(.02, 0, .02))), inceleSag=((.076, -.040, .068), (-5, 18, 56), dict(l=(.03, .02, -.03), r=(-.05, .02, .05))))
YUK = ((.016, -.030, .066), (3.5, 15, -36)) # yükleme duruşu
DIS = (.115, .140, -.40) # elin aşağıda, ekran dışında olduğu yer (yükleme ağzına göre)
class Pompali(Hareket):
    def _don(s, ad, Hl, Ql, k=None, fis=None, **o):
        F = s.F; yok = np.tile(mat(None, YOK), (F, 1, 1)); P = s.bitir(ad, Hl, Ql, kurma=np.zeros(F) if k is None else k, sarjor=np.tile(np.eye(4), (F, 1, 1)), fisek=yok if fis is None else fis, **o); return P
    def dur(s):
        t = s.kur(4., 30, True); w = 2 * np.pi * t / 4; s.silah(None, (np.stack([.0009 * np.sin(w + .8), 0 * t, .0018 * np.sin(w)], 1), np.stack([.12 * np.sin(w + 1.), .18 * np.sin(w), .14 * np.cos(w)], 1))); return s._don(f'fp_{AD}_dur', s.T['kundak'].H, s.T['kundak'].Q, dongu=True, tetik=0 * t)
    def _pompa(s, t, t0):
        """t0: çekme başlangıcı -> pompanın yolu, silahın sarsılması, olaylar"""
        k = yol(t, [(0, 0), (t0, 0), (t0 + .13, POMPA), (t0 + .17, POMPA), (t0 + .30, 0), (max(t0 + .31, t[-1]), 0)])[:, 0]; H = np.tile(s.T['kundak'].H, (len(t), 1, 1)); H[:, 1, 3] += k; W = [(t0 - .03, (0, 0, 0), (0, 0, 0)), (t0 + .10, (.004, .014, .004), (1.0, 2.2, -3)), (t0 + .17, (.003, .018, .003), (.8, 1.6, -3)), (t0 + .28, (.001, -.010, .003), (-.2, -1.2, -1)), (t0 + .42, (0, 0, 0), (0, 0, 0))]
        return k, H, W, [(t0 + .01, 'pompa1'), (t0 + .10, 'kovan'), (t0 + .19, 'pompa2')]
    def ates(s):
        S = s.S; t = s.kur(.86); T0 = S['tepmeSure']; vur = lambda g, gec=0.: darbe(t, gec, g / .432, T0 * .479, .5 / T0); ge, ka = S['tepme'], S['kalkis']; k, H, W, ol = s._pompa(t, .24); y, a = seri([(0, (0, 0, 0), (0, 0, 0))] + W + [(.86, (0, 0, 0), (0, 0, 0))], t); q = yol(t, [(0, 12), (.06, 12), (.14, 0), (.86, 0)])[:, 0]
        s.silah(None, (y + np.stack([vur(-.002), vur(ge), vur(ge * .16, .004)], 1), a + np.stack([vur(-.6, .004), vur(ka, .004), vur(-2.6, .002)], 1))); return s._don(f'fp_{AD}_ates', H, s.T['kundak'].Q, k, tetik=q, olay=ol)
    def cek(s):
        P = Hareket.cek(s); return s._yok(P, f'fp_{AD}_cek', [(.04, 'cek'), (.40, 'el')])
    def incele(s):
        P = Hareket.incele(s); return s._yok(P, f'fp_{AD}_incele', [(.12, 'el'), (1.80, 'el'), (3.85, 'el')])
    def _yok(s, P, ad, olay): P.ek['silah/fisek'] = np.tile(mat(None, YOK), (s.F, 1, 1)); oyuna.klip(ad, P.G, s.fps, False, dict(silah=P.W, **P.ek), olay=olay); return P
    def _disari(s, F): return np.tile(mat(Rz(14) @ Rx(-30), DIS) @ s.T['fisek'].H, (F, 1, 1))
    def _govde(s, t, dv): return
    def dolbas(s):
        d = .46; t = s.kur(d); ku = s.T['kundak']; Hl, Ql = tasi(t, .05, d, ku.H, ku.Q, s._disari(s.F), s.T['fisek'].Q, (.03, .02, -.03), s.acik['l'], .4); s.silah([(0, (0, 0, 0), (0, 0, 0)), (.10, (.002, -.004, .010), (.3, 2.0, -4)), (d,) + YUK]); return s._don(f'fp_{AD}_dolbas', Hl, Ql, olay=[(.04, 'el')], tetik=0 * t)
    def dolbir(s):
        """bir fişek: el aşağıdan gelir, fişeği ağza dayar, başparmakla iter, geri iner"""
        d = .50; t = s.kur(d); F = s.F; fg = s.T['fisek']; dn = lambda z, a, p: mat(Rz(a[0]) @ Rx(-a[1]), p); K = yol(t, [(0, 14, 30) + DIS, (.17, 3, 17, .010, .030, -.050), (.225, 0, 9, 0, .010, -.014), (.27, 0, 3, 0, .0, .004), (.33, 0, 0, 0, -.040, .010), (.365, 0, -2, .006, -.030, -.012), (.5, 14, 30) + DIS]); M = np.array([mat(Rz(k[0]) @ Rx(-k[1]), k[2:]) for k in K]); Hl = M @ fg.H; fis = M.copy(); fis[t > .325] = mat(None, YOK)
        y, a = YUK; it = lambda k, g: tuple(np.add(k, g)); s.silah([(0, y, a), (.20, it(y, (0, 0, -.001)), it(a, (0, -.4, .6))), (.31, it(y, (-.001, -.007, .006)), it(a, (-.3, 1.4, 1.8))), (.40, it(y, (0, -.002, .001)), it(a, (0, .3, .4))), (d, y, a)]); return s._don(f'fp_{AD}_dolbir', Hl, fg.Q, fis=fis, olay=[(.20, 'fisek1'), (.29, 'fisek')], tetik=0 * t)
    def _son(s, bos):
        d = .96 if bos else .50; t = s.kur(d); F = s.F; ku = s.T['kundak']; a = .36; k = np.zeros(F); H = np.tile(ku.H, (F, 1, 1)); W2 = []; ol = [(a - .04, 'el')]
        if bos: k, H, W2, o2 = s._pompa(t, a + .04); ol += [o for o in o2 if o[1] != 'kovan']
        Hl, Ql = tasi(t, 0, a, s._disari(F), s.T['fisek'].Q, H, ku.Q, (.03, .0, -.02), s.acik['l'], .4); m = t > a; Hl[m] = H[m]; Ql[m] = ku.Q
        W = [(0,) + YUK, (a * .85, (.006, -.012, .026), (1.2, 6, -10))] + ([(z, tuple(np.add(p, (.003, -.004, .010))), tuple(np.add(q, (.4, 2, -3)))) if z < a + .3 else (z, p, q) for z, p, q in W2[1:]] if bos else []) + [(d, (0, 0, 0), (0, 0, 0))]; s.silah(W); return s._don(f'fp_{AD}_dolson' + ('bos' if bos else ''), Hl, Ql, k, olay=ol, tetik=0 * t)
    def dolson(s): return s._son(False)
    def dolsonbos(s): return s._son(True)
def kurH(I, T): return Pompali(I, T, AYAR)
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); H = kurH(I, T); P = {k: getattr(H, k)() for k in ('dur', 'ates', 'cek', 'incele', 'dolbas', 'dolbir', 'dolson', 'dolsonbos')}; B = Bak(AD, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[1:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{k}.jpg', 20, 4)
