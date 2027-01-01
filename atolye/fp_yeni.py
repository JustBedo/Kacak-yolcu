# Arı, Eşekarısı, Sırtlan, Vaşak: birinci şahıs tutuşları ve hareketleri (şablonlar: fp_akrep, fp_kurt, fp_pars)
# python fp_yeni.py <silah> [yeni] [cek|doldur|doldurbos|incele|ates ...]
from fp_tufek import *
import fp_akrep as A_, fp_kurt as K_, fp_pars as P_
_OS = dict(r=V(-.2555, .171, -.173)); _KU = dict(r=V(-.251, -.010, -.968), l=V(.442, -.722, -.532)); _IN = dict(inceleSol=((.105, -.035, .035), (30, 16, 24), dict(l=(.06, .03, .02), r=(.02, 0, .02))), inceleSag=((.072, -.045, .070), (-5, 19, 58), dict(l=(.03, .02, -.03), r=(-.05, .02, .05))))
# tut: sol elin kundaktaki yeri (merkez, yarıçap, açı, yatıklık) ve şarjördeki yeri (eksen, orta, yarıçap)
TUT = dict(
    ari=dict(kol='sol', kund=((0, -.236, .040), .025, 56, 8), eks=(0, .035, -.999), sj=((0, -.126, -.100), .0125)),
    esek=dict(kol='sol', kund=((0, -.214, .040), .026, 56, 8), eks=(0, -.20, -.98), sj=((0, -.130, -.094), .0125)),
    sirtlan=dict(kol='sag', kund=((0, -.282, .048), .027, 52, 6), eks=(0, -.27, -.963), sj=((0, -.112, -.088), .0145)),
    vasak=dict(kol='mandal', kund=((0, -.272, .0505), .0235, 52, 6), eks=(0, .10, -.995), sj=((0, -.139, -.070), .0135)))
AYAR = dict(
    ari=dict(yer=V(-.140, -.345, -.144), aci=V(3.0, .8, -4), omuz=dict(_OS, l=V(.2355, -.196, -.336)), tepme=.013, kalkis=1.15, tepmeSure=.075, kurmaYolu=.052, sarjorMil=(0, -.122, .0), sarjorAci=-2., cekSure=.70, doldurSure=2.6),
    esek=dict(yer=V(-.136, -.335, -.148), aci=V(3.0, .8, -4), omuz=dict(_OS, l=V(.2355, -.172, -.336)), tepme=.012, kalkis=1.05, tepmeSure=.070, kurmaYolu=.052, sarjorMil=(0, -.122, .0), sarjorAci=-4., cekSure=.70, doldurSure=2.1),
    sirtlan=dict(yer=V(-.155, -.400, -.160), aci=V(3.4, .6, -4), omuz=dict(r=V(-.262, .116, -.170), l=V(.229, -.271, -.333)), tepme=.022, kalkis=1.7, kurmaYolu=.060, sarjorMil=(0, -.149, .014), cekSure=.90, doldurSure=2.8),
    vasak=dict(yer=V(-.146, -.345, -.150), aci=V(3.0, .8, -4), omuz=dict(_OS, l=V(.2355, -.216, -.336)), tepme=.018, kalkis=1.5, kurmaYolu=.064, sarjorMil=(0, -.131, .0), sarjorAci=-4., acikKalir=True, cekSure=.85, doldurSure=3.1))
def tutuslar(ad, yeniden=False):
    f = CIKTI + f'tutus_{ad}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    t = TUT[ad]; S = SilahOrgu(ad); p, y = S.birles(); T = {}; E = elNesne(I, 'r'); H, A, b, _ = kabza(E, Alan(p, y, (-.09, -.16, -.16), (.09, .10, .06)), (0, .30, -.954), (0, -.0565, -.003), (0, .010, -.008), 20, 22, orta=(0, -.003, -.043)); T['kabza'] = Tutus(H, E.yerel(A)[0]); print(ad, 'kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(4, 14, 8, 3)))[0])
    E = elNesne(I, 'l'); m, yr, psi, yv = t['kund']; H, A, b, _ = kundak(E, Alan(p, y, (-.11, m[1] - .15, -.08), (.11, m[1] + .11, .13)), m, yr, psi, yv, A0=dict(P_.KUNDAK_EL)); T['kundak'] = Tutus(H, E.yerel(A)[0]); print(ad, 'kundak', b)
    ps, ys = S.birles(['sarjor']); o, yr = t['sj']; H, A, b, _ = kabza(E, Alan(ps, ys, (-.09, -.26, -.24), (.09, -.03, .06)), t['eks'], None, None, 4, 28, orta=o, yari=yr, A0=A_.SARJOR_EL if t['kol'] == 'sol' else P_.SARJOR_EL); T['sarjor'] = Tutus(H, E.yerel(A)[0]); print(ad, 'şarjör', b)
    if t['kol'] == 'sol': # kurma kolu solda: fp_akrep'teki kanca
        u = birim(V(-.12, -.42, .90)); n = V(-.05, -.90, -.40); n = birim(n - u * (n @ u)); J = lambda k, o: (k, E.p[(lambda j: j[np.argmin(np.linalg.norm(E.p[j] - (E.p0[E.no[k]] * (1 - o) + E.uc[E.no[k]] * o), axis=1) + .02 * (1 - E.N[j] @ E.n))])(np.nonzero(E.ana == E.no[k])[0])])
        H, A, b = coz(E, Alan(p, y, (-.06, -.26, -.12), (.15, .02, .15)), elYeri(E, V(.056, -.106, .012), u, n, (.070, .022)), A_.KOL_EL, hedef=[J('index_02_l', .60) + (V(.0300, -.1486, .0620), 1.6), J('middle_02_l', .60) + (V(.0430, -.1480, .0600), .8)], degsin=dict(index_02_l=.8, middle_02_l=.5), sert=2.5, tut_=1.4); T['kolSol'] = Tutus(H, E.yerel(A)[0]); print(ad, 'kolSol', b)
    elif t['kol'] == 'sag': K_.AD = ad; T['kolSag'] = K_.kolSag(I)
    else: u = birim(V(-.12, -.62, .78)); n = V(-1., .02, -.05); n = birim(n - u * (n @ u)); H, A, b = coz(E, Alan(p, y, (-.10, -.24, -.10), (.12, .06, .16)), elYeri(E, V(.030, -.088, .030), u, n, (.050, .020)), P_.MANDAL_EL, degsin=dict(avuc=.6), sert=2.5); T['mandal'] = Tutus(H, E.yerel(A)[0]); print(ad, 'mandal', b)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
def ayar(ad): return dict(dict(ad=ad, kutup=_KU, tetikEksen=(0, -.050, .012), **_IN), **AYAR[ad])
if __name__ == '__main__':
    ad = sys.argv[1]; I, T = tutuslar(ad, 'yeni' in sys.argv); H = Hareket(I, T, ayar(ad)); P = dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), incele=H.incele(), doldur=H.doldur(), doldurbos=H.doldur(True)); B = Bak(ad, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[2:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{ad}_{k}.jpg', int(os.environ.get('N', '12')), 4)
