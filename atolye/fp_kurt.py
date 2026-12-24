# Kurt: birinci şahıs tutuşları ve hareketleri
from fp_tufek import *
AD = 'kurt'
SARJOR_EL = dict(thumb=(18, 18, 20, 0, 0), index=(8, 62, 42, 0), middle=(10, 64, 42, 0), ring=(12, 64, 42, 0), pinky=(14, 64, 40, 0)); KOL_EL = dict(thumb=(14, 10, 10, 20, 0), index=(30, 62, 38, 0), middle=(34, 62, 38, 0), ring=(40, 60, 36, 0), pinky=(46, 60, 36, 0))
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    S = SilahOrgu(AD); p, y = S.birles(); T = {}; E = elNesne(I, 'r'); H, A, b, _ = kabza(E, Alan(p, y, (-.09, -.16, -.16), (.09, .10, .06)), (0, .32, -.947), (0, -.0575, -.003), (0, .010, -.008), 32, 22, orta=(0, -.003, -.043)); T['kabza'] = Tutus(H, E.yerel(A)[0]); print('kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(4, 14, 8, 3)))[0])
    E = elNesne(I, 'l'); H, A, b, _ = kundak(E, Alan(p, y, (-.11, -.40, -.05), (.11, -.13, .13)), (0, -.255, .050), .026, 48, 20); T['kundak'] = Tutus(H, E.yerel(A)[0]); print('kundak', b)
    ps, ys = S.birles(['sarjor']); H, A, b, _ = kabza(E, Alan(ps, ys, (-.09, -.26, -.24), (.09, -.03, .06)), (0, -.27, -.963), None, None, 4, 28, orta=(0, -.112, -.088), yari=.0145, A0=SARJOR_EL); T['sarjor'] = Tutus(H, E.yerel(A)[0]); print('şarjör', b)
    u = birim(V(-.70, -.60, -.38)); n = V(-.45, .15, -.88); n = birim(n - u * (n @ u)); J = lambda k, o: (k, E.p[(lambda j: j[np.argmin(np.linalg.norm(E.p[j] - (E.p0[E.no[k]] * (1 - o) + E.uc[E.no[k]] * o), axis=1) + .02 * (1 - E.N[j] @ E.n))])(np.nonzero(E.ana == E.no[k])[0])]); H, A, b = coz(E, Alan(p, y, (-.13, -.24, -.03), (.11, .10, .20)), elYeri(E, V(.030, -.095, .112), u, n, (.070, .022)), KOL_EL, hedef=[J('index_02_l', .75) + (V(-.036, -.112, .062), 1.6), J('middle_02_l', .75) + (V(-.030, -.108, .052), .6)], degsin=dict(avuc=.3, index_02_l=.8, index_03_l=.8, middle_02_l=.8, middle_03_l=.8, ring_03_l=.3), sert=2.5); T['kol'] = Tutus(H, E.yerel(A)[0]); print('kol', b)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
AYAR = dict(ad=AD, yer=V(-.146, -.315, -.166), aci=V(2.6, 1.0, -3), omuz=dict(r=V(-.215, .10, -.30), l=V(.150, -.02, -.335)), kutup=dict(r=V(-.55, .25, -1), l=V(.75, .15, -1)), kurmaYolu=.060, tetikEksen=(0, -.050, .012), sarjorMil=(0, -.149, .014), cekSure=.85, doldurSure=2.4)
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); H = Hareket(I, T, AYAR); P = dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), doldur=H.doldur(), doldurbos=H.doldur(True)); B = Bak(AD, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[1:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{k}.jpg', 20, 4)
