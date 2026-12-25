# Bomba çözme: sol el aşağıdan bir kablo çekip gerer, sağ eldeki yan keski keser. Çantası olmayan kabloyu eliyle söker ("elle")
from fp_tufek import *
from fp_tufek import _acik
import math, cozme as cz
AD = 'pense'
KAVRA = dict(thumb=(26, 14, 18, 2, 0), index=(50, 62, 30, 0), middle=(58, 72, 40, 0), ring=(60, 74, 42, 0), pinky=(62, 74, 42, 0))
KISTIR = dict(thumb=(22, 16, 26, 6, 0), index=(44, 46, 22, 0), middle=(56, 60, 32, 0), ring=(62, 66, 36, 0), pinky=(66, 68, 38, 0)) # başparmak ve işaret ucu kabloyu tutar
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if not os.path.exists(f) or yeniden:
        S = SilahOrgu(AD); T = {}; E = elNesne(I, 'r'); p, y = S.birles(['govde', 'cene']); psi = 30 * D2; u = V(0, -np.sin(psi), -np.cos(psi)); n = V(.96, 0, .10); n = birim(n - u * (n @ u))
        d = dict(avuc=1.2, **{k: .8 for k in E.kem[4:]}); d.update({'thumb_02_r': .4, 'thumb_03_r': .8}); I_ = isaret(E)
        H, A, b = coz(E, Alan(p, y, (-.030, -.030, -.040), (.030, .135, .040), .0018), elYeri(E, V(-.0070, .078, .010), u, n, (.078, .022)), KAVRA, hedef=[I_['basp'] + (V(.0085, .034, .013), .8)], degsin=d, sert=2.6); T['tut_r'] = Tutus(H, E.yerel(A)[0]); print('keski', b, flush=True)
        q_ = S.g['cene']; S.g['cene'] = (uygula(Rx(-ACIK)[None], q_[0]), *q_[1:]); p, y = S.birles(['govde', 'cene']); S.g['cene'] = q_; H2, A2, b = coz(E, Alan(p, y, (-.030, -.030, -.060), (.030, .135, .040), .0018), H, A, degsin={k: .8 for k in E.kem[4:]}, sert=2.6, tut_=60.); T['ac_r'] = Tutus(H2, E.yerel(A2)[0]); print('açık', b, np.abs(H2 - H).max().round(4), flush=True)
        # kablo: iki parmağın yastığı arasında
        for q, m in (('l', 1), ('r', -1)):
            E = elNesne(I, q); p, y = S.birles(['tela0', 'telb0']); u = birim(V(-.55 * m, -.72, .42)); n = V(-.80 * m, .45, -.25); n = birim(n - u * (n @ u)); c = cz.TEL; I_ = isaret(E); H0 = elYeri(E, c - u * .040 - n * .030, u, n, (.082, .024))
            H, A, b = coz(E, Alan(p, y, c - .05, c + .05, .0012), H0, KISTIR, hedef=[I_['isaret'] + (c - n * .0017 + V(0, 0, 0), 2.), I_['basp'] + (c + n * .0017, 2.)], degsin={'index_03_' + q: .5, 'thumb_03_' + q: .5}, sert=1.5, kas=.6, tut_=.3); T['tel_' + q] = Tutus(H, E.yerel(A)[0]); print('kablo', q, b, {k: np.round(v).tolist() for k, v in A.items()}, flush=True)
        np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}, kabza_H=T['tut_r'].H, kabza_Q=T['tut_r'].Q, kundak_H=T['tel_l'].H, kundak_Q=T['tel_l'].Q)
    q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H') and k[:-2] in ('tut_r', 'ac_r', 'tel_l', 'tel_r')}
A_ = birim(V(.93, -.34, .17)); U_ = V(.30, -.85, .42); U_ = birim(U_ - A_ * (U_ @ A_))
def keski(yer, a=A_, u=U_):
    """keskinin yeri: yer = ağzın kestiği nokta (göz ekseninde), a = ağzın baktığı yön, u = kolların alt tarafı (parmakların olduğu yan)"""
    a = birim(np.asarray(a, float)); u = np.asarray(u, float); u = birim(u - a * (u @ a)); R = np.stack([np.cross(a, u), -a, -u], 1); return mat(R, np.asarray(yer, float) - R @ V(0, -.036, 0))
RT = np.stack([V(1, 0, 0), np.cross(cz.R0, V(1, 0, 0)), cz.R0], 1); RT[:, 1] = birim(RT[:, 1]); RT[:, 0] = np.cross(RT[:, 1], RT[:, 2]) # kablonun kendi ekseni: z kablo boyunca
def kablo(yer, aci=(0, 0, 0)):
    """kablonun yeri: tutulan nokta yer'e gider; aci: (sola dönüş, öne yatış, yana yatış) derece"""
    return mat(Rz(aci[0]) @ Rx(aci[1]) @ Ry(aci[2]), yer) @ mat(None, -cz.TEL)
P1 = V(.036, -.415, -.078) # kablonun gerildiği yer
class Coz:
    OMUZ = dict(r=V(-.215, .03, -.25), l=V(.215, .03, -.25)); EV = dict(r=V(-.340, -.110, -.450), l=V(.345, -.080, -.470))
    def __init__(s, I, T): s.I, s.T = I, T
    def klip(s, ad, sure, sag, tel, agiz, kesim, elle=False, dongu=False, olay=None, yaz=True):
        """sag: [(zaman, keski ya da sağ elin tuttuğu yer 4x4)]; tel: [(zaman, 4x4)]; agiz: [(zaman, açıklık derece)]; kesim: kablonun koptuğu an"""
        fps = 60; F = int(round(sure * fps)) + (0 if dongu else 1); t = np.arange(F) / fps; I, T = s.I, s.T; P = FP(I, F); bos = np.zeros((16, 3, 3)); g = lambda K: gecis(t, [(k[0], k[1], T['tut_r'].Q) for k in K])[0]; S = g(sag); M = g(tel); o = yol(t, agiz)[:, 0]
        titre = np.stack([.0006 * np.sin(2 * np.pi * t / sure * 7), .0005 * np.sin(2 * np.pi * t / sure * 9 + 1), .0006 * np.sin(2 * np.pi * t / sure * 11 + 2)], 1); M[:, :3, 3] += titre; vur = lambda t0, a, f=9., d=.05: darbe(t, t0, a, d, f)
        if kesim: M[:, :3, 3] += vur(kesim, .005)[:, None] * V(.4, .5, .8)
        if elle: Hr = S @ T['tel_r'].H; Qr = np.broadcast_to(T['tel_r'].Q, (F, 16, 3, 3)); ac_ = np.clip(o / 12, 0, 1); Qr = qmat(slerp(matq(Qr), np.broadcast_to(matq(_acik(I)['r']), (F, 16, 4)), np.repeat(ac_[:, None] * .75, 16, 1))); W = np.tile(mat(None, (0, .5, -3.)), (F, 1, 1))
        else:
            if kesim: S[:, :3, 3] += vur(kesim, -.004)[:, None] * V(.3, -.2, .8)
            Hr = S @ T['tut_r'].H; Qr = qmat(slerp(np.broadcast_to(matq(T['tut_r'].Q), (F, 16, 4)), np.broadcast_to(matq(T['ac_r'].Q), (F, 16, 4)), np.repeat(np.clip(o / ACIK, 0, 1.15)[:, None], 16, 1))); W = S
        Hl = M @ T['tel_l'].H; Ql = np.broadcast_to(T['tel_l'].Q, (F, 16, 3, 3)); a = np.degrees(P.kolDirsek('r', Hr, Qr, s.EV['r'], s.OMUZ['r'])); ba = P.bilek.max(); b = np.degrees(P.kolDirsek('l', Hl, Ql, s.EV['l'], s.OMUZ['l'])); bb = P.bilek.max()
        P.W = W; ters = np.linalg.inv(W); ek = {'silah': W}; ek['silah/cene'] = np.array([etrafinda(V(0, 0, 0), Rx(-x)) for x in o]); alt = M.copy()
        if kesim: # kesilen alt parça önce geri teper, sonra düşer; elle sökülürken sağ elle gider
            if elle: i = int(kesim * fps); alt[i:] = (S @ np.linalg.inv(S[i]) @ M[i])[i:]
            else: z = np.maximum(t - kesim, 0); alt[:, :3, 3] += np.stack([-.10 * z, -.16 * z, -4.0 * z * z - .10 * z], 1); d = np.array([Ry(x) for x in -140 * z]); c = uygula(M[:, :3, :3], cz.TEL - cz.R0 * cz.KES) + alt[:, :3, 3]; alt[:, :3, 3] += c - alt[:, :3, 3] - uygula(d, c - alt[:, :3, 3]); alt[:, :3, :3] = d @ alt[:, :3, :3]
        for i in range(3): ek['silah/tela%d' % i] = ters @ M; ek['silah/telb%d' % i] = ters @ alt
        P.ek = {k: v for k, v in ek.items() if k != 'silah'}; P.t = t
        if yaz: oyuna.klip(f'fp_{AD}_{ad}', P.G, fps, dongu, ek, olay=olay)
        print(f'{ad}: {F} kare, bilek sağ {ba:.0f} sol {bb:.0f}, burulma {a.min():.0f}..{a.max():.0f} / {b.min():.0f}..{b.max():.0f}', flush=True); return P
ACIK = 13. # keskinin çalışırken açıklığı (derece)
def kesYeri(M, z=0.): return uygula(M[None, :3, :3], (cz.TEL - cz.R0 * (cz.KES + z))[None])[0] + M[:3, 3]
ALT = kablo((.115, -.370, -.400), (20, 10, 0)); GER = kablo(P1); GER2 = kablo(P1 + V(.004, .004, .008), (2, -2, 1)); C1 = kesYeri(GER)
BEK = keski(C1 + V(-.070, .030, -.040), birim(A_ + V(-.10, .02, -.22)), U_)
def dur(c):
    """keskiyle: kabloyu çek, ger, kes, parçayı at"""
    n = 2.3; k = 1.04; sag = [(0, BEK), (.30, BEK), (.78, keski(C1 + V(-.004, .001, 0))), (k, keski(C1)), (k + .22, keski(C1 + V(-.006, .002, -.004))), (1.70, BEK), (n, BEK)]
    tel = [(0, ALT), (.45, GER), (k + .02, GER2), (k + .24, kablo(P1 + V(.022, .010, .012), (-6, -10, 6))), (1.82, ALT), (n, ALT)]; ag = [(0, 2), (.25, 3), (.60, ACIK), (k - .05, ACIK * .9), (k + .02, 0), (k + .20, 0), (1.45, 7), (1.75, 2), (n, 2)]
    return c.klip('dur', n, sag, tel, ag, k, dongu=True, olay=[(.02, 'tel'), (.16, 'coz_el'), (k - .01, 'coz_kes')])
def cek(c):
    d = .34; A = ((.02, .10, -.24)); B0 = mat(Rx(-26) @ Ry(18), (-.05, .06, -.26)) @ BEK
    return c.klip('cek', d, [(0, B0), (d * .80, mat(None, (0, 0, .004)) @ BEK), (d, BEK)], [(0, ALT), (d, ALT)], [(0, 0), (d, 2)], 0, olay=[(.0, 'coz_el')])
ELB = (-.070, .050, -.200) # çantasız sağ elin beklediği yer: görüşün altında
def _tut(M, z): return M @ mat(None, -cz.R0 * z) # sağ el kabloyu bu kadar aşağıdan tutar
def elle(c):
    """çantası olmayan: iki eliyle tutup çeke çeke koparır"""
    n = 2.2; k = 1.26; z = cz.KES + .016; G = lambda dy, a=(0, 0, 0): kablo(P1 + V(*dy), a); BE = mat(None, ELB) @ _tut(GER, z)
    tel = [(0, ALT), (.42, GER), (.80, GER), (.95, G((.004, .006, .010), (2, -3, 2))), (1.07, G((.001, .001, .002))), (k, G((.006, .010, .016), (3, -5, 3))), (k + .20, G((.036, .020, .026), (-8, -14, 9))), (1.88, ALT), (n, ALT)]
    sag = [(0, BE), (.18, BE), (.66, _tut(GER, z)), (.80, _tut(GER, z)), (.95, _tut(G((-.004, -.002, -.008), (1, 2, -2)), z)), (1.07, _tut(G((0, 0, 0)), z)), (k, _tut(G((-.003, -.004, -.010), (0, 3, -2)), z)), (k + .17, _tut(G((-.060, .030, -.050), (8, 14, -12)), z)), (1.78, BE), (n, BE)]
    return c.klip('elle', n, sag, tel, [(0, 7), (.35, 10), (.66, 9), (.76, 0), (k + .40, 0), (1.85, 7), (n, 7)], k, elle=True, dongu=True, olay=[(.02, 'tel'), (.16, 'coz_el'), (.74, 'coz_el'), (k - .01, 'coz_kopar')])
def cekelle(c):
    d = .34; z = cz.KES + .016; BE = mat(None, ELB) @ _tut(GER, z); return c.klip('cekelle', d, [(0, mat(Rx(-20), (-.05, .05, -.24)) @ BE), (d * .8, mat(None, (0, 0, .004)) @ BE), (d, BE)], [(0, ALT), (d, ALT)], [(0, 9), (d, 7)], 0, elle=True, olay=[(.0, 'coz_el')])
KLIP = dict(dur=dur, cek=cek, elle=elle, cekelle=cekelle)
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); c = Coz(I, T); L = [k for k in KLIP if k in sys.argv or 'hepsi' in sys.argv]; B = Bak(AD, os.environ.get('KIM', 'savunan')) if 'bak' in sys.argv else None
    from fp_bicak import serit
    for k in L:
        P = KLIP[k](c)
        if B and 'buyuk' in sys.argv: from oynat import tablo; P.ek = {a: x for a, x in P.ek.items() if a[-1] in '0e'}; tablo([B.ciz(P, int(z * 60), w=800, h=450, **({} if i < 4 else dict(aci=150, yuk=20, hedef=(0, -.42, -.15), uz=.5))) for i, z in enumerate((.9, 1.2, 1.32, 1.75))], f'/tmp/fp_czb_{k}.jpg', 2); continue
        if B: P.ek = {a: x for a, x in P.ek.items() if a[-1] in '0e'}; serit(B, P, f'/tmp/fp_cz_{k}.jpg', np.linspace(0, P.F - 1, {'cek': 4, 'cekelle': 4}.get(k, 16)).round())
