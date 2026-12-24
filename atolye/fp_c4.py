# Bomba: birinci şahısta iki yandan tutma, tuşlara basarak kurma ve yere bırakma
from fp_tufek import *
from fp_tufek import _acik
import math, c4 as cm
AD = 'c4'
TUTAMAK = dict(thumb=(26, 20, 24, 0, 0), index=(46, 66, 36, 0), middle=(50, 72, 40, 0), ring=(54, 74, 42, 0), pinky=(56, 74, 42, 0))
YAZ = dict(thumb=(16, 26, 22, 6, 0), index=(4, 16, 10, 4), middle=(46, 74, 42, 0), ring=(56, 80, 44, 0), pinky=(60, 80, 44, 0)) # işaret parmağı uzun, ötekiler toplu
SIRA = '2580174' # ekranda görünen yıldızlardır; parmak tuşların üstünde gezinir
VUR = [.46, .64, .84, 1.00, 1.20, 1.38, 1.55]; ONAY, ANAHTAR, BIRAK = 1.80, 2.20, 3.20
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if not os.path.exists(f) or yeniden:
        S = SilahOrgu(AD); p, y = S.birles(['govde']); T = {}
        for q, s in (('l', 1), ('r', -1)):
            E = elNesne(I, q); kutu = ((.085, -.075, -.045), (.195, .075, .105)) if s > 0 else ((-.195, -.075, -.045), (-.085, .075, .105)); m = np.abs(p[:, 0] - s * .1365) < .060; H, A, b, _ = kabza(E, Alan(p, y, *kutu, .0018), (0, 1, 0), None, None, 22, -38 * s, orta=(s * .1365, 0, .030), yari=.0115, A0=TUTAMAK, uz=.072); T['tut_' + q] = Tutus(H, E.yerel(A)[0]); print('tutamak', q, b)
        np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}, kabza_H=T['tut_r'].H)
    q = np.load(f); T = {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.startswith('tut_') and k.endswith('_H')}; T['nokta'] = SilahOrgu(AD).nokta; return I, T
def yazan(I, hedef, h=0., yan=0.):
    """işaret parmağının ucu hedefte (bomba ekseninde), el tuş takımının üstünde"""
    E = elNesne(I, 'r'); Q, T = E.yerel(YAZ); c, s = math.cos(cm.EG), math.sin(cm.EG); n0 = V(0, s, c) # panelin dışa yönü (geriye yatık)
    u = birim(V(.46 + yan, -.74, -.34)); n = birim(V(-.26, .24, -.93)); n = birim(n - u * (n @ u)); R = ikiEksen(u, n) @ ikiEksen(E.u, E.n).T; k = E.no['index_03_r']; uc = E.p0[k] * .12 + E.uc[k] * .88 + E.n * .0065; r = Q[k] @ (uc - E.p0[k]) + T[k]; H = np.eye(4); H[:3, :3] = R; H[:3, 3] = np.asarray(hedef) + n0 * h - R @ r; return H, Q
class Bomba:
    YER, ACI = V(.004, -.400, -.262), V(0, 30., 0) # göz ekseninde tepsinin altı; uzak kenar yukarı
    OMUZ = dict(r=V(-.205, .030, -.235), l=V(.205, .030, -.235)); EV = dict(r=V(-.330, -.020, -.470), l=V(.330, -.020, -.470))
    def __init__(s, I, T): s.I, s.T = I, T; s.tus = {k[3:]: v for k, v in T['nokta'].items() if k.startswith('tus')}
    def kur(s, sure, fps=60, dongu=False): F = int(round(sure * fps)) + (0 if dongu else 1); s.F, s.fps = F, fps; s.t = np.arange(F) / fps; s.P = FP(s.I, F); return s.t
    def govde(s, K=None, ek=None):
        y, a = (np.zeros((s.F, 3)),) * 2 if K is None else seri(K, s.t); y, a = y + s.YER, a + s.ACI
        if ek is not None: y, a = y + ek[0], a + ek[1]
        s.P.W = cerceve(y, a); return s.P.W
    def bitir(s, ad, Hr=None, Qr=None, Hl=None, Ql=None, dongu=False, olay=None, yaz=True):
        P, T = s.P, s.T; Hr = T['tut_r'].H if Hr is None else Hr; Qr = T['tut_r'].Q if Qr is None else Qr; Hl = T['tut_l'].H if Hl is None else Hl; Ql = T['tut_l'].Q if Ql is None else Ql
        a = np.degrees(P.kolDirsek('r', P.W @ Hr, Qr, s.EV['r'], s.OMUZ['r'])); ba = P.bilek.max(); b = np.degrees(P.kolDirsek('l', P.W @ Hl, Ql, s.EV['l'], s.OMUZ['l'])); P.ek = {}
        if yaz: oyuna.klip(f'fp_{AD}_{ad}', P.G, s.fps, dongu, {'silah': P.W}, olay=olay)
        print(f'{ad}: {s.F} kare, bilek sağ {ba:.0f} sol {P.bilek.max():.0f}, burulma {a.min():.0f}..{a.max():.0f} / {b.min():.0f}..{b.max():.0f}', flush=True); return P
    def dur(s): t = s.kur(4., 30, True); w = 2 * np.pi * t / 4; s.govde(None, (np.stack([.0010 * np.sin(w + .8), 0 * t, .0026 * np.sin(w)], 1), np.stack([.15 * np.sin(w + 1.), .45 * np.sin(w), .22 * np.cos(w)], 1))); return s.bitir('dur', dongu=True)
    def cek(s): t = s.kur(.6); s.govde([(0, (.02, .10, -.26), (4, -46, 10)), (.20, (.008, .012, -.035), (1.5, -5, 3)), (.34, (-.001, -.010, .012), (-.4, 3.0, -1.2)), (.48, (0, .002, -.002), (.1, -.5, .3)), (.6, (0, 0, 0), (0, 0, 0))]); return s.bitir('cek', olay=[(.02, 'c4_al')])
    def kurma(s):
        """kaldır, sağ eli tuşlara götür, yedi tuş, onay, anahtar, iki elle yere bırak"""
        t = s.kur(BIRAK); T, tr = s.T, s.T['tut_r']; F = s.F
        K = [(0, (0, 0, 0), (0, 0, 0)), (.34, (0, .018, .070), (0, 13, 0)), (2.30, (0, .016, .066), (0, 12.5, 0)), (2.52, (0, .010, .060), (0, 9, 0)), (2.86, (0, -.050, -.070), (0, -16, 0)), (3.08, (0, -.075, -.200), (0, -28, 0)), (3.2, (0, -.080, -.225), (0, -30, 0))]
        dk = [(a, .10) for a in VUR + [ONAY]]; ya = np.zeros((F, 3)); aa = np.zeros((F, 3))
        for a, g in dk: ya[:, 2] += darbe(t, a, -.0016, .045, 7); aa[:, 1] += darbe(t, a, -.28, .05, 7)
        ya[:, 2] += darbe(t, ANAHTAR, -.0022, .05, 7); aa[:, 2] += darbe(t, ANAHTAR, .9, .06, 6); ya[:, 2] += darbe(t, 3.08, .010, .05, 8); s.govde(K, (ya, aa))
        # sağ elin durakları: her tuşta havada, basılı, havada
        D = [(.0, tr.H, tr.Q), (.07, tr.H, tr.Q)]; tl = [s.tus[k] for k in SIRA]; H, Q = yazan(s.I, tl[0], .030); D.append((.36, H, Q))
        for i, (a, k) in enumerate(zip(VUR + [ONAY], tl + [s.tus['d']])): D += [(a - .055, *yazan(s.I, k, .0105)), (a, *yazan(s.I, k, -.0010)), (a + .030, *yazan(s.I, k, -.0008)), (a + .075, *yazan(s.I, k, .0110))]
        an = T['nokta']['anahtar']; D += [(ANAHTAR - .10, *yazan(s.I, an + V(-.004, -.012, .010), .004, .10)), (ANAHTAR, *yazan(s.I, an + V(0, .002, .001), .001, .10)), (ANAHTAR + .06, *yazan(s.I, an + V(0, .010, -.003), .000, .10)), (ANAHTAR + .16, *yazan(s.I, an + V(-.020, .030, .030), .012, .05))]
        z0 = D[-1][0]; Hx, Qx = D[-1][1], D[-1][2]; Hr, Qr = gecis(t, D); a_, b_ = z0, 2.62; m = t >= a_; G, R = tasi(t, a_, b_, Hx, Qx, tr.H, tr.Q, (-.050, .015, .030), _acik(s.I)['r'], .35, 'r'); Hr[m], Qr[m] = G[m], R[m]
        m = t <= .36; G, R = tasi(t, .05, .36, tr.H, tr.Q, H, Q, (-.050, .020, .040), _acik(s.I)['r'], .30, 'r'); Hr[m], Qr[m] = G[m], R[m]
        ol = [(.10, 'c4_el')] + [(a, 'c4_tus%d' % (i + 1)) for i, a in enumerate(VUR)] + [(ONAY, 'c4_onay'), (ANAHTAR, 'c4_anahtar'), (2.56, 'c4_el'), (3.06, 'c4_koy')]; return s.bitir('kur', Hr, Qr, olay=ol)
KLIP = dict(dur='dur', cek='cek', kur='kurma')
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); b = Bomba(I, T); B = Bak(AD, 'saldiran') if 'bak' in sys.argv else None
    from fp_bicak import serit; from oynat import tablo
    for k, f in KLIP.items():
        if k in sys.argv or 'hepsi' in sys.argv:
            P = getattr(b, f)()
            if B: serit(B, P, f'/tmp/fp_c4_{k}.jpg', np.linspace(0, P.F - 1, {'dur': 2, 'cek': 6, 'kur': 24}[k]).round())
    if B and 'buyuk' in sys.argv: P = b.kurma(); tablo([B.ciz(P, int(z * 60), w=640, h=360) for z in (0, .30, .46, .64, .84, 1.00, 1.38, ONAY, ANAHTAR)], '/tmp/fp_c4_b.jpg', 3)
