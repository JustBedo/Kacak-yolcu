# Akrep: birinci şahıs tutuşları ve hareketleri
from fp_tufek import *
AD = 'akrep'
SARJOR_EL = dict(thumb=(18, 18, 20, 0, 0), index=(10, 66, 44, 0), middle=(12, 68, 44, 0), ring=(14, 68, 44, 0), pinky=(16, 68, 42, 0)); KUNDAK_EL = dict(thumb=(22, 10, 20, 4, 0), index=(34, 38, 22, 0), middle=(38, 42, 24, 0), ring=(40, 44, 25, 0), pinky=(42, 46, 26, 0)); KOL_EL = dict(thumb=(8, 10, 12, 6, 0), index=(36, 72, 34, 0), middle=(36, 72, 34, 0), ring=(46, 74, 38, 0), pinky=(54, 74, 38, 0))
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    S = SilahOrgu(AD); p, y = S.birles(); T = {}; E = elNesne(I, 'r'); H, A, b, _ = kabza(E, Alan(p, y, (-.09, -.16, -.16), (.09, .10, .06)), (0, .30, -.954), (0, -.0565, -.003), (0, .010, -.008), 20, 22, orta=(0, -.003, -.043)); T['kabza'] = Tutus(H, E.yerel(A)[0]); print('kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(4, 14, 8, 3)))[0])
    E = elNesne(I, 'l'); H, A, b, _ = kundak(E, Alan(p, y, (-.11, -.36, -.08), (.11, -.09, .13)), (0, -.190, .036), .026, 56, 8, A0=dict(KUNDAK_EL)); T['kundak'] = Tutus(H, E.yerel(A)[0]); print('kundak', b)
    ps, ys = S.birles(['sarjor']); H, A, b, _ = kabza(E, Alan(ps, ys, (-.09, -.24, -.24), (.09, -.03, .06)), (0, -.20, -.98), None, None, 4, 28, orta=(0, -.128, -.100), yari=.0125, A0=SARJOR_EL); T['sarjor'] = Tutus(H, E.yerel(A)[0]); print('şarjör', b)
    # kurma kolu: el alttan arkadan gelir, avuç ileri bakar, işaret ve orta parmak kolun üstünden önüne kanca olur
    u = birim(V(-.12, -.42, .90)); n = V(-.05, -.90, -.40); n = birim(n - u * (n @ u)); J = lambda k, o: (k, E.p[(lambda j: j[np.argmin(np.linalg.norm(E.p[j] - (E.p0[E.no[k]] * (1 - o) + E.uc[E.no[k]] * o), axis=1) + .02 * (1 - E.N[j] @ E.n))])(np.nonzero(E.ana == E.no[k])[0])])
    H, A, b = coz(E, Alan(p, y, (-.06, -.26, -.12), (.15, .02, .15)), elYeri(E, V(.056, -.106, .012), u, n, (.070, .022)), KOL_EL, hedef=[J('index_02_l', .60) + (V(.0290, -.1486, .0620), 1.6), J('middle_02_l', .60) + (V(.0430, -.1480, .0600), .8)], degsin=dict(index_02_l=.8, middle_02_l=.5), sert=2.5, tut_=1.4); T['kolSol'] = Tutus(H, E.yerel(A)[0]); print('kolSol', b)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
AYAR = dict(ad=AD, yer=V(-.140, -.345, -.144), aci=V(3.0, .8, -4), omuz=dict(r=V(-.2555, .171, -.173), l=V(.2355, -.156, -.336)), kutup=dict(r=V(-.251, -.010, -.968), l=V(.442, -.722, -.532)), tepme=.014, kalkis=1.25, tepmeSure=.078, kurmaYolu=.052, tetikEksen=(0, -.050, .012), sarjorMil=(0, -.122, .0), sarjorAci=-4., acikKalir=False, cekSure=.75, doldurSure=2.6,
    inceleSol=((.090, -.035, .035), (30, 16, 24), dict(l=(.06, .03, .02), r=(.02, 0, .02))), inceleSag=((.066, -.045, .064), (-5, 19, 56), dict(l=(.03, .02, -.03), r=(-.05, .02, .05))))
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); H = Hareket(I, T, AYAR); P = dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), incele=H.incele(), doldur=H.doldur(), doldurbos=H.doldur(True)); B = Bak(AD, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[1:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{k}.jpg', 20, 4)
