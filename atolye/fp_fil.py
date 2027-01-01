# Fil: birinci şahıs tutuşları ve hareketleri. Doldurma: kapak açılır, kutu şeridiyle sola çıkar, yenisi takılır, kapak vurulup kapanır, sağ el kurma kolunu çeker
from fp_tufek import *
import fp_kurt as K_, fp_pars as P_, fp_tabanca as T_
AD = 'fil'; MEN = V(0, -.194, .069); ACIK = 58.
KUTU_EL = dict(thumb=(20, 12, 16, 10, 0), index=(20, 24, 14, 0), middle=(22, 26, 16, 0), ring=(24, 28, 16, 0), pinky=(26, 30, 18, 0))
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    S = SilahOrgu(AD); p, y = S.birles(); T = {}; E = elNesne(I, 'r'); H, A, b, _ = kabza(E, Alan(p, y, (-.09, -.16, -.16), (.09, .10, .06)), (0, .30, -.954), (0, -.0565, -.003), (0, .010, -.008), 20, 22, orta=(0, -.003, -.043)); T['kabza'] = Tutus(H, E.yerel(A)[0]); print('kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(4, 14, 8, 3)))[0])
    E = elNesne(I, 'l'); H, A, b, _ = kundak(E, Alan(p, y, (-.11, -.46, -.08), (.12, -.20, .13)), (0, -.306, .038), .030, 52, 6, A0=dict(P_.KUNDAK_EL)); T['kundak'] = Tutus(H, E.yerel(A)[0]); print('kundak', b)
    ps, ys = S.birles(['sarjor']); H, A, b, _ = kundak(E, Alan(ps, ys, (-.09, -.28, -.24), (.14, .02, .02)), (.018, -.132, -.096), .032, 66, 10, A0=dict(KUTU_EL)); T['sarjor'] = Tutus(H, E.yerel(A)[0]); print('kutu', b)
    pk, yk = S.birles(['kapak']); L = E; u = birim(V(-.88, -.44, -.06)); n = birim(V(-.06, .04, -1)); n = birim(n - u * (n @ u)); M = isaret(L); H, A, b = coz(L, Alan(p, y, (-.10, -.22, .0), (.12, .06, .18)), elYeri(L, V(.006, -.086, .096), u, n, (.082, .020)), T_.CEK_EL, hedef=[M['basp'] + (V(.0205, -.070, .074), 1.2), M['isaret'] + (V(-.0205, -.100, .074), 1.2), M['orta'] + (V(-.0205, -.084, .074), .9)], degsin=dict(avuc=.4, index_03_l=.8, middle_03_l=.8, thumb_03_l=.8), sert=2.6); T['kapak'] = Tutus(H, L.yerel(A)[0]); print('kapak', b)
    K_.AD = AD; T['kolSag'] = K_.kolSag(I)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
AYAR = dict(ad=AD, yer=V(-.158, -.395, -.178), aci=V(3.2, .8, -4), omuz=dict(r=V(-.262, .126, -.190), l=V(.229, -.271, -.350)), kutup=dict(r=V(-.251, -.010, -.968), l=V(.442, -.722, -.532)), tepme=.019, kalkis=1.25, tepmeSure=.078, kurmaYolu=.058, tetikEksen=(0, -.050, .012), cekSure=1.1, doldurSure=5.7,
    inceleSol=((.110, -.030, .045), (30, 13, 22), dict(l=(.06, .03, .02), r=(.02, 0, .02))), inceleSag=((.082, -.035, .085), (-4, 15, 52), dict(l=(.03, .02, -.03), r=(-.05, .02, .05))))
class Seritli(Hareket):
    kap = None
    def bitir(s, ad, *a, **k):
        import oyuna as o; e = o.klip; M = np.tile(np.eye(4), (s.F, 1, 1)) if s.kap is None else np.array([etrafinda(MEN, Rx(q)) for q in s.kap]); s.kap = None
        def kl(ad_, G, fps, dongu, ek, olay=None): return e(ad_, G, fps, dongu, dict(ek, **{'silah/kapak': M}), olay=olay)
        o.klip = kl
        try: P = super().bitir(ad, *a, **k)
        finally: o.klip = e
        P.ek['silah/kapak'] = M; return P
    def ates(s):
        """şerit her atışta bir tık içeri çekilir, kapak hafifçe titrer"""
        t = s.kur(.25); s.kap = np.maximum(0, darbe(t, .012, .9, .03, 9)); return super().ates()
    def doldur(s, bos=False):
        S, T = s.S, s.T; d = S['doldurSure']; t = s.kur(d); F = s.F; ku, sj, kp, ks, kb = T['kundak'], T['sarjor'], T['kapak'], T['kolSag'], T['kabza']; ge = S['kurmaYolu']
        a0, a1, a2, b0, b1, c, e, f, g, h, i0, i1, i2, j0, k0, k1, k2, k3 = .05, .46, .86, .94, 1.30, 1.56, 2.02, 2.30, 2.86, 3.10, 3.20, 3.62, 3.86, 4.36, 4.14, 4.52, 4.72, 5.16
        ka = yol(t, [(0, 0), (a1 + .03, 0), (a2, ACIK), (a2 + .10, ACIK + 4), (a2 + .22, ACIK), (i1, ACIK), (i2 - .03, 5), (i2, 0), (d, 0)])[:, 0]; ka = np.maximum(ka, 0) + np.maximum(0, darbe(t, i2, 2.2, .04, 9)); Mk = np.array([etrafinda(MEN, Rx(q)) for q in ka]); s.kap = ka
        # kutu: sola açılır, aşağı iner; yenisi aynı yoldan gelir
        M = yol(t, [(0, 0, 0, 0, 0), (b1, 0, 0, 0, 0), (b1 + .10, 2, .020, 0, .006), (c, 8, .085, 0, -.012), (c + .14, 14, .130, .02, -.13), (e, 18, .17, .12, -.50), (f, 18, .17, .10, -.50), (g - .28, 12, .125, .0, -.11), (g, 6, .075, 0, -.004), (h - .05, 1, .014, 0, .004), (h, 0, 0, 0, 0), (d, 0, 0, 0, 0)]); sar = np.array([etrafinda(V(.02, -.13, -.05), Ry(m[0]), m[1:]) for m in M])
        Hl = np.zeros((F, 4, 4)); Ql = np.zeros((F, 16, 3, 3)); el_ = sar @ sj.H; kl = Mk @ kp.H
        def dilim(x, y, H, Q): m = (t >= x) & (t <= y); Hl[m] = np.broadcast_to(H, (F, 4, 4))[m]; Ql[m] = np.broadcast_to(Q, (F, 16, 3, 3))[m]
        dilim(-1, a0, ku.H, ku.Q); dilim(a0, a1, *tasi(t, a0, a1, ku.H, ku.Q, kl, kp.Q, (.075, .005, .030), s.acik['l'], .8)); dilim(a1, a2 + .06, kl, kp.Q); dilim(a2 + .06, b1, *tasi(t, a2 + .06, b1 - .02, kl, kp.Q, el_, sj.Q, (.11, .01, -.01), s.acik['l'], .8)); dilim(b1, h + .03, el_, sj.Q)
        dilim(h + .03, i1, *tasi(t, h + .03, i1 - .02, el_, sj.Q, kl, kp.Q, (.12, .01, .0), s.acik['l'], .8)); dilim(i1, i2 + .05, kl, kp.Q); dilim(i2 + .05, d + 1, *tasi(t, i2 + .05, j0, kl, kp.Q, ku.H, ku.Q, (.080, .0, -.010), s.acik['l'], .7))
        fi = sar.copy(); 
        if bos: fi[t < (e + f) / 2, :3, 3] += (0, 0, -9)
        Qr = np.array(kb.Q); kq, kd = matq(Qr), matq(T['parmakDuz'].Q); w = (YUM(.02, .22, t) * (1 - YUM(d * .90, d * .99, t)))[:, None].repeat(16, 1); Qr = qmat(slerp(np.broadcast_to(kq, (F, 16, 4)), np.broadcast_to(kd, (F, 16, 4)), w)); Hr = None; kr = 0 * t
        if bos:
            kr = yol(t, [(0, 0), (k1 + .02, 0), (k2, ge), (k2 + .04, ge), (k2 + .09, 0), (d, 0)])[:, 0]; Hk = np.tile(ks.H, (F, 1, 1)); Hk[:, 1, 3] += yol(t, [(0, 0), (k1 + .02, 0), (k2, ge), (k2 + .06, ge + .006), (d, ge + .006)])[:, 0]; Hr = np.tile(kb.H, (F, 1, 1)); g1, q1 = tasi(t, k0, k1, kb.H, Qr, Hk, ks.Q, (-.035, .010, .015), s.acik['r'], .30, 'r'); g2, q2 = tasi(t, k2 + .07, k3, Hk, ks.Q, kb.H, Qr, (-.040, .010, 0), s.acik['r'], .35, 'r'); q0 = Qr.copy()
            for m, h_, q_ in (((t > k0) & (t <= k1), g1, q1), ((t > k1) & (t <= k2 + .07), Hk, np.broadcast_to(ks.Q, q0.shape)), (t > k2 + .07, g2, q2)): Hr[m] = h_[m]; Qr[m] = q_[m]
        W = [(0, (0, 0, 0), (0, 0, 0)), (a1, (.022, -.010, .020), (4, 3, -4)), (a2, (.030, -.006, .012), (5, -2, -6)), (b1, (.034, -.022, .060), (6, 9, -20)), (c, (.040, -.022, .070), (7, 11, -27)), (e, (.034, -.016, .060), (5, 9, -27)), (f, (.034, -.016, .060), (5, 9, -27)), (g, (.040, -.022, .070), (7, 11, -26)), (h, (.036, -.020, .062), (6, 10, -21)), (i1, (.030, -.008, .020), (5, 1, -7)), (i2, (.026, -.006, .006), (4, -2, -5))]
        W += [(k1, (.010, -.010, .040), (-.5, 6, 15)), (k2, (.006, .012, .037), (.5, 5, 19)), (k2 + .14, (.008, -.008, .034), (-.5, 6.5, 15))] if bos else [(j0 + .2, (.008, -.008, .018), (1, 3, -3))]
        W += [(d * .955, (0, .001, -.001), (0, -.2, -.3)), (d, (0, 0, 0), (0, 0, 0))]
        ya = np.zeros((F, 3)); aa = np.zeros((F, 3)); ya[:, 2] += darbe(t, b1, -.005, .07, 6) + darbe(t, h - .02, .010, .08, 6.5) + darbe(t, i2, -.012, .07, 7); aa[:, 1] += darbe(t, a2, 1.2, .08, 6) + darbe(t, h - .02, 2.0, .09, 6) + darbe(t, i2, -2.6, .08, 7); aa[:, 2] += darbe(t, h - .02, -1.6, .09, 5.5)
        if bos: ya[:, 1] += darbe(t, k2 + .09, -.006, .06, 7); aa[:, 1] += darbe(t, k2 + .09, 1.0, .07, 7)
        s.silah(W, (ya, aa)); olay = [(a0, 'el'), (a1 + .02, 'kapakac'), (b1 - .03, 'cikar'), (c - .1, 'serit'), (g - .02, 'tak'), (h - .10, 'serit'), (h - .015, 'otur'), (i2 - .02, 'kapakvur')] + ([(k2 - .03, 'cekme'), (k2 + .08, 'birak')] if bos else []) + [(d * .94, 'el')]
        return s.bitir(f"fp_{AD}_doldur" + ('bos' if bos else ''), Hl, Ql, Qr, sarjor=sar, kurma=kr, tetik=0 * t, olay=olay, Hr=Hr, fisek=fi)
def kurH(I, T): return Seritli(I, T, AYAR)
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); H = kurH(I, T); P = dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), incele=H.incele(), doldur=H.doldur(), doldurbos=H.doldur(True)); B = Bak(AD, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[1:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{AD}_{k}.jpg', int(os.environ.get('N', '12')), 3, 640, 360, float(os.environ.get('BAS', '0')), float(os.environ.get('SON', '1')))
