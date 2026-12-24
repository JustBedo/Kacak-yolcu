# Pars: birinci şahıs tutuşları ve hareketleri
from fp_tufek import *
AD = 'pars'
SARJOR_EL = dict(thumb=(18, 18, 20, 0, 0), index=(8, 62, 42, 0), middle=(10, 64, 42, 0), ring=(12, 64, 42, 0), pinky=(14, 64, 40, 0)); KUNDAK_EL = dict(thumb=(22, 10, 20, 4, 0), index=(34, 38, 22, 0), middle=(38, 42, 24, 0), ring=(40, 44, 25, 0), pinky=(42, 46, 26, 0)); MANDAL_EL = dict(thumb=(16, 6, 6, 4, 0), index=(10, 12, 8, 1), middle=(12, 14, 9, 0), ring=(16, 18, 11, -1), pinky=(22, 22, 13, -3))
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    S = SilahOrgu(AD); p, y = S.birles(); T = {}; E = elNesne(I, 'r'); H, A, b, _ = kabza(E, Alan(p, y, (-.09, -.16, -.16), (.09, .10, .06)), (0, .30, -.954), (0, -.0565, -.003), (0, .010, -.008), 20, 22, orta=(0, -.003, -.043)); T['kabza'] = Tutus(H, E.yerel(A)[0]); print('kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(4, 14, 8, 3)))[0])
    E = elNesne(I, 'l'); H, A, b, _ = kundak(E, Alan(p, y, (-.11, -.40, -.05), (.11, -.13, .13)), (0, -.262, .050), .026, 52, 6, A0=dict(KUNDAK_EL)); T['kundak'] = Tutus(H, E.yerel(A)[0]); print('kundak', b)
    ps, ys = S.birles(['sarjor']); H, A, b, _ = kabza(E, Alan(ps, ys, (-.09, -.26, -.24), (.09, -.03, .06)), (0, -.27, -.963), None, None, 4, 28, orta=(0, -.142, -.098), yari=.0135, A0=SARJOR_EL); T['sarjor'] = Tutus(H, E.yerel(A)[0]); print('şarjör', b)
    # sürgü mandalı: açık el gövdenin soluna vurur, avuç içi mandala gelir
    u = birim(V(-.12, -.62, .78)); n = V(-1., .02, -.05); n = birim(n - u * (n @ u)); H, A, b = coz(E, Alan(p, y, (-.10, -.24, -.10), (.12, .06, .16)), elYeri(E, V(.030, -.088, .030), u, n, (.050, .020)), MANDAL_EL, degsin=dict(avuc=.6), sert=2.5); T['mandal'] = Tutus(H, E.yerel(A)[0]); print('mandal', b)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
AYAR = dict(ad=AD, yer=V(-.142, -.345, -.148), aci=V(3.0, .8, -4), omuz=dict(r=V(-.2555, .171, -.173), l=V(.2355, -.206, -.336)), kutup=dict(r=V(-.251, -.010, -.968), l=V(.442, -.722, -.532)), tepme=.021, kalkis=1.7, kurmaYolu=.064, tetikEksen=(0, -.050, .012), sarjorMil=(0, -.131, .0), sarjorAci=-5., acikKalir=True, cekSure=.85, doldurSure=2.8,
    inceleSol=((.105, -.035, .035), (30, 16, 24), dict(l=(.06, .03, .02), r=(.02, 0, .02))), inceleSag=((.072, -.045, .070), (-5, 19, 58), dict(l=(.03, .02, -.03), r=(-.05, .02, .05))))
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); H = Hareket(I, T, AYAR); P = dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), incele=H.incele(), doldur=H.doldur(), doldurbos=H.doldur(True)); B = Bak(AD, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[1:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{k}.jpg', 20, 4)
