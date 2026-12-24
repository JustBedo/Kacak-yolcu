# Kartal: birinci şahıs tutuşları ve hareketleri. Her atıştan sonra sağ el kabzadan ayrılır, sürgüyü açıp kapar
from fp_tufek import *
AD = 'kartal'; EKS = V(0, 0, .062); TOPUZ = V(-.0472, .0366, .0325); ACI = 62.; CEKIS = .088
KUNDAK_EL = dict(thumb=(22, 10, 20, 4, 0), index=(34, 38, 22, 0), middle=(38, 42, 24, 0), ring=(40, 44, 25, 0), pinky=(42, 46, 26, 0)); SARJOR_EL = dict(thumb=(20, 12, 16, 4, 0), index=(36, 44, 26, 0), middle=(38, 46, 28, 0), ring=(40, 46, 28, 0), pinky=(42, 48, 28, 0)); TOPUZ_EL = dict(thumb=(18, 20, 26, 4, 0), index=(34, 62, 34, 1), middle=(42, 66, 36, 0), ring=(54, 70, 38, 0), pinky=(60, 70, 40, 0))
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    S = SilahOrgu(AD); p, y = S.birles(); T = {}; E = elNesne(I, 'r'); H, A, b, _ = kabza(E, Alan(p, y, (-.09, -.16, -.16), (.09, .12, .08)), (0, .30, -.954), (0, -.0565, -.003), (0, .010, -.008), 20, 22, orta=(0, -.003, -.043)); T['kabza'] = Tutus(H, E.yerel(A)[0]); print('kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(4, 14, 8, 3)))[0])
    # sürgü topuzu: el sağdan gelir, başparmak üstte arkada, işaret ve orta parmak önden alttan sarar
    u = birim(V(.20, -.95, .16)); n = V(.92, .20, .06); n = birim(n - u * (n @ u)); i = isaret(E); H, A, b = coz(E, Alan(p, y, (-.17, -.14, -.10), (.06, .16, .16)), elYeri(E, TOPUZ + V(-.030, .012, -.006), u, n, (.082, .020)), TOPUZ_EL, hedef=[i['isaret'] + (TOPUZ + V(.004, -.012, .001), 1.2), i['basp'] + (TOPUZ + V(-.002, .009, .010), 1.2), i['orta'] + (TOPUZ + V(-.002, -.007, -.011), .8)], degsin=dict(index_03_r=.6, thumb_03_r=.8, middle_03_r=.5), sert=2.5, tut_=1.2); T['topuz'] = Tutus(H, E.yerel(A)[0]); print('topuz', b)
    E = elNesne(I, 'l'); H, A, b, _ = kundak(E, Alan(p, y, (-.11, -.44, -.08), (.11, -.15, .13)), (0, -.286, .024), .027, 52, 6, A0=dict(KUNDAK_EL)); T['kundak'] = Tutus(H, E.yerel(A)[0]); print('kundak', b)
    ps, ys = S.birles(['sarjor']); H, A, b, _ = kundak(E, Alan(ps, ys, (-.09, -.26, -.14), (.09, -.02, .06)), (0, -.133, -.024), .021, 62, 4, A0=dict(SARJOR_EL)); T['sarjor'] = Tutus(H, E.yerel(A)[0]); print('şarjör', b)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
AYAR = dict(ad=AD, yer=V(-.150, -.365, -.180), aci=V(3.0, .9, -4), omuz=dict(r=V(-.262, .150, -.190), l=V(.229, -.236, -.350)), kutup=dict(r=V(-.251, -.010, -.968), l=V(.442, -.722, -.532)), tepme=.046, kalkis=4.6, tepmeSure=.17, kurmaYolu=0., tetikEksen=(0, -.050, .012), sarjorMil=(0, -.133, -.02), sarjorAci=0., cekSure=1.15, doldurSure=3.4,
    inceleSol=((.105, -.025, .045), (30, 13, 22), dict(l=(.06, .03, .02), r=(.02, 0, .02))), inceleSag=((.082, -.030, .085), (-4, 15, 52), dict(l=(.03, .02, -.03), r=(-.05, .02, .05))))
class Surgulu(Hareket):
    """elle kurulan silah: sürgünün dönmesi ve kayması, sağ elin onu izlemesi"""
    SURE = .84 # el kabzadan ayrılıp dönene kadar
    def surgu(s, t, t0, dv=True):
        """-> sürgünün matrisi, sağ elin yeri ve parmakları, olaylar"""
        T = s.T; F = len(t); a = lambda x: t0 + x; fi = yol(t, [(0, 0), (a(.18), 0), (a(.27), ACI), (a(.55), ACI), (a(.64), 0), (max(a(.65), t[-1]), 0)])[:, 0]; k = yol(t, [(0, 0), (a(.26), 0), (a(.37), CEKIS), (a(.42), CEKIS), (a(.55), 0), (max(a(.56), t[-1]), 0)])[:, 0]
        M = np.array([etrafinda(EKS, Ry(q), (0, z, 0)) for q, z in zip(fi, k)]); top = np.array([m[:3, :3] @ TOPUZ + m[:3, 3] for m in M]); He = np.zeros((F, 4, 4)); g = T['topuz']; kb = T['kabza']
        for i in range(F): He[i] = etrafinda(TOPUZ, Rz(5 * k[i] / CEKIS) @ Ry(fi[i] * .42), top[i] - TOPUZ) @ g.H
        Q = np.tile(kb.Q, (F, 1, 1, 1)); H = np.tile(kb.H, (F, 1, 1)); g1, q1 = tasi(t, a(0), a(.18), kb.H, kb.Q, He, g.Q, (-.030, .006, .010), s.acik['r'], .35, 'r'); g2, q2 = tasi(t, a(.62), a(.84), He, g.Q, kb.H, kb.Q, (-.028, .004, .006), s.acik['r'], .35, 'r')
        for m, h, q in (((t >= a(0)) & (t < a(.18)), g1, q1), ((t >= a(.18)) & (t <= a(.62)), He, np.broadcast_to(g.Q, Q.shape)), ((t > a(.62)) & (t <= a(.84)), g2, q2)): H[m] = h[m]; Q[m] = q[m]
        return M, H, Q, [(a(.20), 'surgu1'), (a(.31), 'kovan'), (a(.45), 'surgu2')]
    def sur(s, t0): # sürgü çekilirken silahın hareketi
        a = lambda x: t0 + x; return [(a(.12), (.012, -.008, .006), (2.4, 3.0, 9)), (a(.27), (.022, -.014, .010), (5.2, 5.0, 17)), (a(.38), (.020, .004, .006), (4.6, 6.6, 18.5)), (a(.56), (.021, -.016, .008), (4.4, 4.4, 16)), (a(.67), (.012, -.008, .003), (2.4, 2.0, 8)), (a(.90), (0, 0, 0), (0, 0, 0))]
    def bitirK(s, ad, Hl, Ql, Hr, Qr, M, **k):
        P = s.P; e = s.bitir(ad, Hl, Ql, Qr, Hr=Hr, **k); P.ek['mekanizma'] = M; oyuna.klip(ad, P.G, s.fps, k.get('dongu', False), {('silah/' + a.split('/')[-1] if a != 'silah' else a): x for a, x in dict(silah=P.W, **P.ek).items()}, olay=k.get('olay')); return P
    def ates(s):
        S, T = s.S, s.T; t0 = .27; t = s.kur(1.30); T0 = S['tepmeSure']; vur = lambda g, gec=0.: darbe(t, gec, g / .432, T0 * .479, .5 / T0); ge, ka = S['tepme'], S['kalkis']; y, a = seri([(0, (0, 0, 0), (0, 0, 0)), (t0, (0, 0, 0), (0, 0, 0))] + s.sur(t0) + [(1.30, (0, 0, 0), (0, 0, 0))], t); q = yol(t, [(0, 12), (.06, 12), (.14, 0), (1.3, 0)])[:, 0]
        M, H, Q, ol = s.surgu(t, t0); s.silah(None, (y + np.stack([vur(-.002), vur(ge), vur(ge * .16, .004)], 1), a + np.stack([vur(-.5, .004), vur(ka, .004), vur(-2.2, .002)], 1))); return s.bitirK(f"fp_{S['ad']}_ates", T['kundak'].H, T['kundak'].Q, H, Q, M, sarjor=np.tile(np.eye(4), (s.F, 1, 1)), tetik=q, olay=ol)
    def doldur(s, bos=False):
        S, T = s.S, s.T; d = S['doldurSure']; t = s.kur(d); F = s.F; a, b, c, e, f, g, h, j = .06, .42, .60, .98, 1.18, 1.62, 1.84, 2.28; t0 = 2.12
        Mm = yol(t, [(0, 0, 0, 0), (b, 0, 0, 0), (c, 0, -.001, -.012), (c + .12, .006, -.004, -.075), (e, .12, .10, -.42), (f, .12, .08, -.42), (g - .12, .010, -.006, -.080), (g, 0, -.001, -.014), (g + .10, 0, 0, -.010), (h, 0, 0, 0), (d, 0, 0, 0)]); sar = np.array([mat(None, m) for m in Mm]); sj, ku_ = T['sarjor'], T['kundak']; el_ = sar @ sj.H; Hl = np.zeros((F, 4, 4)); Ql = np.zeros((F, 16, 3, 3))
        def dilim(x, y, H, Q): m = (t >= x) & (t <= y); Hl[m] = np.broadcast_to(H, (F, 4, 4))[m]; Ql[m] = np.broadcast_to(Q, (F, 16, 3, 3))[m]
        dilim(-1, a, ku_.H, ku_.Q); dilim(a, b, *tasi(t, a, b, ku_.H, ku_.Q, sj.H, sj.Q, (.03, .0, -.055), s.acik['l'], .7)); dilim(b, h + .02, el_, sj.Q); dilim(h + .02, d + 1, *tasi(t, h + .05, j, sj.H, sj.Q, ku_.H, ku_.Q, (.03, 0, -.05), s.acik['l'], .45))
        fi = sar.copy(); fi[t < (e + f) / 2, :3, 3] += (0, 0, -9); M, H, Q, ol = s.surgu(t, t0)
        W = [(0, (0, 0, 0), (0, 0, 0)), (b * .85, (.020, -.034, .060), (4, 12, -14)), (c, (.024, -.034, .074), (4.5, 15, -20)), (e, (.020, -.026, .068), (3.5, 13.5, -23)), (f, (.020, -.026, .066), (3.5, 13, -23)), (g, (.025, -.034, .076), (4.5, 15.5, -20)), (h, (.022, -.030, .066), (4, 13.5, -15)), (t0 + .02, (.010, -.012, .024), (1.5, 5, 0))] + [(z, tuple(np.add(p, (.004, -.004, .010))), tuple(np.add(q, (.5, 2, 1)))) if z < t0 + .8 else (z, p, q) for z, p, q in s.sur(t0)] + [(d, (0, 0, 0), (0, 0, 0))]
        ya = np.zeros((F, 3)); aa = np.zeros((F, 3)); ya[:, 2] += darbe(t, c - .02, -.005, .07, 6) + darbe(t, h - .02, .010, .08, 6.5); aa[:, 1] += darbe(t, c - .03, -1.0, .08, 6) + darbe(t, h - .02, 2.0, .09, 6); s.silah(W, (ya, aa)); return s.bitirK(f"fp_{S['ad']}_doldur", Hl, Ql, H, Q, M, sarjor=sar, fisek=fi, tetik=0 * t, olay=[(a, 'el'), (c - .04, 'cikar'), (g - .02, 'tak'), (h - .015, 'otur')] + [o for o in ol if o[1] != 'kovan'])
def kurH(I, T): return Surgulu(I, T, AYAR)
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); H = kurH(I, T); P = dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), incele=H.incele(), doldur=H.doldur()); B = Bak(AD, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[1:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{k}.jpg', 20, 4)
