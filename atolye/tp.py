# Üçüncü şahıs hareketleri: silah sınıfına göre duruş, 8 yönde koşma / yürüme / çömelerek yürüme, havada, düşme
from poz import *
from tutus import *
import oyuna
HIZ = dict(kos=5.46, yuru=2.84, cok=1.86)
_e = {}
def elN(I, q):
    if q not in _e: _e[q] = El(I, q)
    return _e[q]
def elTut(P, W, q, H, Q, kutup, ileri_=12., kaldir=0.):
    """çözülmüş tutuşu (silah ekseninde el dönüşümü + parmaklar) gövdeye uygular"""
    E = elN(P.I, q); m = E.m; y0 = P.y0; R = W[:, :3, :3] @ H[:3, :3]; p = uygula(W[:, :3, :3], H[:3, 3]) + W[:, :3, 3]; bil = uygula(R, E.p0[0]) + p; g = P.al('spine_03'); P.koy('clavicle_' + q, g @ Rz(np.broadcast_to(-m * ileri_, P.F)) @ Ry(np.broadcast_to(-m * kaldir, P.F))); h0 = np.cross(y0['lowerarm_' + q] - y0['upperarm_' + q], y0['hand_' + q] - y0['lowerarm_' + q]); r = P.uzuv('upperarm_' + q, 'lowerarm_' + q, 'hand_' + q, bil, kutup, h0); P.koy('hand_' + q, R)
    for i, k in enumerate(E.kem[1:], 1): P.koy(k, R @ Q[i])
    return r
def govdeDur(P, yaw, egil, bas=(0., 2., 0.)):
    """silahsız sınıflar için gövde ve baş; dönen: sallanma gücü, sağ omzun ortalama yeri, düşey sarsıntı"""
    ev = P.ev; cok = P.kip in ('cok', 'cokdur'); g = {'kos': 1., 'yuru': .55, 'cok': .5}.get(P.kip, 0.); s1, s2 = np.sin(2 * np.pi * ev), np.sin(4 * np.pi * ev); egil += (16. if cok else 0.) + (3. if P.kip == 'kos' else 0.); P.govde(P.pel, P.QL @ don(yaw + 2.5 * g * np.cos(2 * np.pi * ev), egil + 1.2 * g * s2, 1.2 * g * s1), don(*bas)); return g, P.yer('upperarm_r').mean(0), V(0, 0, 1) * (P.pb * .35 + .004 * g * np.sin(4 * np.pi * ev + 1.))[:, None]
def yerles(P, g, R, p, kat=1.):
    """silahın dünyadaki yeri: yürürken hafifçe sallanır"""
    ev = P.ev; W = np.zeros((P.F, 4, 4)); W[:, 3, 3] = 1; W[:, :3, :3] = don(.9 * g * kat * np.sin(2 * np.pi * ev), 1. * g * kat * np.sin(4 * np.pi * ev + .6), 1.6 * g * kat * np.sin(2 * np.pi * ev + .5)) @ R; W[:, :3, 3] = p + V(1, 0, 0) * (.006 * g * kat * np.sin(2 * np.pi * ev))[:, None]; P.W = W; return W
def elH(E, bilek, u, n): u = birim(np.array(u, float)); n = np.array(n, float); n = birim(n - u * (n @ u)); R = ikiEksen(u, n) @ ikiEksen(E.u, E.n).T; H = np.eye(4); H[:3, :3] = R; H[:3, 3] = np.array(bilek, float) - R @ E.p0[0]; return H
def ust(T, tur='tufek'):
    def f(P):
        I = P.I
        if tur == 'tufek': W = silahTut(P, tur); a = elTut(P, W, 'r', T['kabza'].H, T['kabza'].Q, V(-.75, .35, -1.), 8.); b = elTut(P, W, 'l', T['kundak'].H, T['kundak'].Q, V(.55, .05, -1.), 18.)
        elif tur == 'tabanca': g, m, o = govdeDur(P, -5., 7.); W = yerles(P, g, np.eye(3), m + V(.150, -.445, .055) + o, 1.2); a = elTut(P, W, 'r', T['kabza'].H, T['kabza'].Q, V(-.70, .20, -1.), 14.); b = elTut(P, W, 'l', T['kundak'].H, T['kundak'].Q, V(.70, .15, -1.), 18.)
        elif tur == 'c4': g, m, o = govdeDur(P, 0., 9., (0., 10., 0.)); W = yerles(P, g, don(0, -14., 0), V(0, m[1] - .345, m[2] - .315) + o, 1.4); a = elTut(P, W, 'r', T['tut_r'].H, T['tut_r'].Q, V(-.8, .7, -.8), 6.); b = elTut(P, W, 'l', T['tut_l'].H, T['tut_l'].Q, V(.8, .7, -.8), 6.)
        elif tur == 'bicak':
            import fp_bicak as fb; g, m, o = govdeDur(P, -14., 10., (-2., 3., 0.)); y, u, n = fb.DUR_; L = elN(I, 'l'); C_ = fb.cer(V(0, 0, 0), u, n); W = yerles(P, g, C_[:3, :3], V(m[0] + .050, m[1] - .370, m[2] - .115) + o, 2.2); a = elTut(P, W, 'r', T['tut'].H, T['tut'].Q, V(-.9, .5, -.8), 10.); Z = np.tile(np.eye(4), (P.F, 1, 1)); Z[:, :3, 3] = V(-m[0] * .55, m[1] - .330, m[2] - .125) + o; b = elTut(P, Z, 'l', elH(L, (0, 0, 0), (-.30, -.62, .72), (-.70, -.10, -.55)), T['gard'], V(.9, .4, -.8), 10.)
        elif tur == 'el':
            g, m, o = govdeDur(P, -10., 7.); L = elN(I, 'l'); W = yerles(P, g, T['durR'], V(m[0] + .020, m[1] - .330, m[2] - .060) + o, 2.); a = elTut(P, W, 'r', T['tut'].H, T['tut'].Q, V(-.9, .4, -.9), 8.); Z = np.tile(np.eye(4), (P.F, 1, 1)); Z[:, :3, 3] = V(-m[0] * .45, m[1] - .310, m[2] - .150) + o; b = elTut(P, Z, 'l', elH(L, (0, 0, 0), (-.42, -.72, .50), (-.62, .05, -.60)), T['gard'], V(.9, .4, -.8), 10.)
        P.erisim = (np.abs(a).max(), np.abs(b).max())
    return f
def tempo(kip, a):
    """yöne göre adım süresi, basış oranı ve öne basış payı: geri ve yana daha kısa, sık adım"""
    y = abs((a + 180) % 360 - 180) / 180; tab = dict(kos=((0, .60, .30, .35), (.5, .50, .33, .37), (.75, .45, .34, .47), (1, .45, .34, .48)), yuru=((0, .70, .44, .44), (.5, .60, .46, .44), (.75, .54, .46, .50), (1, .54, .46, .51)), cok=((0, .82, .55, .46), (.5, .74, .56, .46), (.75, .70, .56, .50), (1, .70, .56, .50)))[kip]; t = np.array(tab); KIP[kip]['T'] = float(np.interp(y, t[:, 0], t[:, 1])); KIP[kip]['b'] = float(np.interp(y, t[:, 0], t[:, 2])); KIP[kip]['on'] = float(np.interp(y, t[:, 0], t[:, 3])); KIP[kip]['al'] = dict(kos=.082, yuru=.055, cok=.34)[kip]; return KIP[kip]['T']
def klipler(I, T, sinif='tufek', cik=True):
    u = ust(T, sinif); L = {}
    for k, kip in (('dur', 'dur'), ('cokdur', 'cokdur')): G, P = dur(I, kip, 72, u); L[k] = (G, P, 24, True)
    G, P = havada(I, 48, u); L['hava'] = (G, P, 24, True)
    if os.environ.get('YALNIZ') == 'hava': L = dict(hava=L['hava'])
    for kip in ('kos', 'yuru', 'cok') if len(L) > 1 else ():
        for a in range(0, 360, 45): F = 20; te = tempo(kip, a); G, P = adim(I, kip, HIZ[kip], a, F, u); L[f'{kip}_{a}'] = (G, P, F / te, True)
    if cik:
        for k, (G, P, fps, d) in L.items(): oyuna.klip(f'tp_{sinif}_{k}', G, fps, d)
    return L
def tutusu(sinif, I=None):
    if sinif == 'tufek': from fp_kurt import tutuslar; return tutuslar()[1], 'kurt'
    if sinif == 'tabanca': from fp_tabanca import tutuslar; return tutuslar('kumru')[1], 'kumru'
    if sinif == 'c4': from fp_c4 import tutuslar; return tutuslar()[1], 'c4'
    if sinif == 'bicak': from fp_bicak import tutuslar; return tutuslar()[1], 'karambit'
    if sinif == 'el': from fp_el import tutuslar; T = tutuslar('he')[1]; return T, 'he'
if __name__ == '__main__':
    import sys; t = time.time(); I = Iskelet(); K = Karakter('savunan', ''); K2 = Karakter('saldiran', 's_')
    for sinif in sys.argv[1:]:
        T, ad = tutusu(sinif); L = klipler(I, T, sinif); print(sinif, {k: (round(float(getattr(p, 'tas', 0)), 3), [round(float(x), 3) for x in p.erisim]) for k, (g, p, _, _) in L.items() if k.split('_')[-1] in ('0', '90', '180', 'dur', 'cokdur')}, round(time.time() - t, 1), 'sn', flush=True); S = SilahOrgu(ad); r = []
        for k in ('dur', 'cokdur', 'kos_0', 'kos_90', 'kos_180', 'yuru_45', 'cok_0', 'kos_315'):
            G, P, _, _ = L[k]; c = K if k != 'kos_90' else K2
            for f, a in ((0, 40), (len(G) // 3, 100)): p, n = c.poz(I, G[f]); r.append(kare([(p, n, c.r, c.f)] + S.ciz(P.W[f]), a, hedef=(0, 0, .95), uz=3.6, w=240, h=400))
        tablo(r, f'/tmp/tp_{sinif}.jpg', 8)
