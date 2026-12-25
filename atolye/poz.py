# Poz kurucu ve yürüyüş döngüleri: ayak izi hıza göre hesaplanır (kayma yok), eller silaha IK ile oturur
from hareket import *
D2 = np.pi / 180
Rx = lambda a: eks((1, 0, 0), np.asarray(a, float) * D2); Ry = lambda a: eks((0, 1, 0), np.asarray(a, float) * D2); Rz = lambda a: eks((0, 0, 1), np.asarray(a, float) * D2)
def don(yaw=0, egim=0, yat=0): return Rz(yaw) @ Rx(egim) @ Ry(yat)
V = lambda *a: np.array(a, float)
def uygula(M, v): return np.einsum('...ij,...j->...i', M, v)
class Poz:
    """dinlenme pozuna göre dünya dönmeleri (Q) ve pelvis yeri; F kare birden"""
    def __init__(s, I, F): s.I, s.F = I, F; s.Q = np.zeros((F, I.n, 3, 3)); s.Q[:] = np.eye(3); s.kok = np.tile(I.M[I.no['pelvis']][:3, 3] + V(0, 0, ZEMIN), (F, 1)); s.y0 = {k: I.M[i][:3, 3] for k, i in I.no.items()}
    def koy(s, k, Q): s.Q[:, s.I.no[k]] = Q
    def al(s, k): return s.Q[:, s.I.no[k]]
    def govde(s, pel, gog, bas, boy=.45, kav=(.22, .55, 1.)):
        """pelvis, göğüs ve baş dönmesi; omurga ve boyun arada yayılır"""
        pel, gog, bas = [np.broadcast_to(a, (s.F, 3, 3)) for a in (pel, gog, bas)]; a, b, c = matq(pel), matq(gog), matq(bas); s.koy('pelvis', pel); [s.koy(k, qmat(slerp(a, b, np.full(s.F, w)))) for k, w in zip(('spine_01', 'spine_02', 'spine_03'), kav)]; s.koy('neck_01', qmat(slerp(b, c, np.full(s.F, boy)))); s.koy('head', bas)
        for q in 'lr': s.koy('clavicle_' + q, gog)
    def yer(s, k):
        """kemiğin dünya yeri (üst kemikler ayarlıysa)"""
        zin = []; i = s.I.no[k]
        while s.I.ad[i] != 'pelvis': zin.append(i); i = s.I.eb[i]
        p = s.kok.copy(); e = s.I.no['pelvis']
        for j in zin[::-1]: p = p + uygula(s.Q[:, e], s.I.M[j][:3, 3] - s.I.M[e][:3, 3]); e = j
        return p
    def uzuv(s, a, b, c, hedef, kutup, h0):
        """iki kemikli uzuv: a kök, b eklem, c uç; h0 dinlenmedeki menteşe ekseni"""
        y0 = s.y0; A = s.yer(a); hedef = np.broadcast_to(hedef, A.shape); l1, l2 = np.linalg.norm(y0[b] - y0[a]), np.linalg.norm(y0[c] - y0[b]); d = hedef - A; u = np.linalg.norm(d, axis=1); uu = np.minimum(u, (l1 + l2) * .998); e = d / u[:, None]; k = np.broadcast_to(kutup, A.shape); k = birim(k - (k * e).sum(1, keepdims=True) * e); ca = np.clip((l1 ** 2 + uu ** 2 - l2 ** 2) / (2 * l1 * uu), -1, 1); B = A + e * (l1 * ca)[:, None] + k * (l1 * np.sqrt(1 - ca ** 2))[:, None]; C = A + e * uu[:, None]; n = np.cross(k, e); isa = np.sign(np.dot(np.cross(y0[b] - y0[a] + 1e-3 * h0 * 0, h0), V(0, 0, 0) + h0 * 0 + 1) * 0 + 1)
        s.koy(a, ikiEksen(B - A, n * isa) @ ikiEksen(y0[b] - y0[a], h0).T); s.koy(b, ikiEksen(C - B, n * isa) @ ikiEksen(y0[c] - y0[b], h0).T); return u - uu
    def bacak(s, q, top, alfa, yaw, topuk=None, parmak=None, kutup=None):
        """top: tabanın basış noktası (kare,3), alfa: topuk kalkması (derece), yaw: ayak yönü"""
        y0 = s.y0; f, t = 'foot_' + q, 'ball_' + q; Qf = Rz(np.broadcast_to(yaw, s.F)) @ Rx(np.broadcast_to(alfa, s.F)); bil = top - uygula(Qf, y0[t] - y0[f]); m = 1 if q == 'l' else -1; k = uygula(Rz(np.broadcast_to(yaw, s.F)), V(.12 * m, -1, 0)) if kutup is None else kutup; r = s.uzuv('thigh_' + q, 'calf_' + q, f, bil, k, V(1, 0, 0)); s.koy(f, Qf); s.koy(t, Rz(np.broadcast_to(yaw, s.F)) @ Rx(np.broadcast_to(parmak if parmak is not None else np.minimum(alfa, 0) , s.F))); return r
    def elEksen(s, q):
        y0 = s.y0; u = birim(y0['middle_01_' + q] - y0['hand_' + q]); v = y0['index_01_' + q] - y0['pinky_01_' + q]; n = birim(np.cross(u, v)) * (1 if q == 'l' else -1); return u, n
    def kol(s, q, avuc, u, n, kutup, ileri_=12., kaldir=0., avucUz=(.082, .030)):
        """avuç merkezini avuc noktasına, parmak yönünü u'ya, avuç içi yönünü n'ye getirir"""
        m = 1 if q == 'l' else -1; y0 = s.y0; u0, n0 = s.elEksen(q); H = ikiEksen(np.broadcast_to(u, (s.F, 3)), n) @ ikiEksen(u0, n0).T; bilek = avuc - uygula(H, u0 * avucUz[0] + n0 * avucUz[1]); g = s.al('spine_03'); s.koy('clavicle_' + q, g @ Rz(np.broadcast_to(-m * ileri_, s.F)) @ Ry(np.broadcast_to(-m * kaldir, s.F))); h0 = np.cross(y0['lowerarm_' + q] - y0['upperarm_' + q], y0['hand_' + q] - y0['lowerarm_' + q]); r = s.uzuv('upperarm_' + q, 'lowerarm_' + q, 'hand_' + q, bilek, kutup, -h0 if False else h0 * 1.); s.koy('hand_' + q, H); return r
    def parmaklar(s, q, kivrim, basp=(20, 15, 25), basAc=20.):
        """kivrim: {parmak: (kök, orta, uç)} derece; basp: baş parmak"""
        u0, n0 = s.elEksen(q); e = birim(np.cross(u0, n0)); H = s.al('hand_' + q)
        for p, k in kivrim.items():
            t = 0
            for j, a in enumerate(np.atleast_1d(k)): t += a; s.koy(f'{p}_0{j + 1}_{q}', H @ eks(e, t * D2))
        t = 0; m = 1 if q == 'l' else -1; a0 = eks(u0, basAc * D2 * m)
        for j, a in enumerate(basp): t += a; s.koy(f'thumb_0{j + 1}_{q}', H @ a0 @ eks(birim(e * .35 - n0 * m * .94 * 1.), t * D2 * 1.))
    def bitir(s):
        R = s.Q @ s.I.M[:, :3, :3]; G = ileri(s.I, R, s.kok); return burulmaYaz(s.I, G)
KABZA = dict(index=(28, 38, 20), middle=(62, 78, 40), ring=(66, 80, 42), pinky=(68, 78, 40)); KUNDAK = dict(index=(34, 48, 28), middle=(38, 50, 30), ring=(40, 50, 30), pinky=(40, 46, 28)); GEVSEK = dict(index=(14, 22, 12), middle=(20, 28, 16), ring=(26, 32, 18), pinky=(30, 34, 18)); YUMRUK = dict(index=(66, 84, 44), middle=(68, 86, 46), ring=(70, 86, 46), pinky=(70, 82, 44))
def anahtar(s, K, kol):
    """periyodik olmayan kübik ara değer: K satırları (s, ...değerler)"""
    from scipy.interpolate import PchipInterpolator; K = np.array(K, float); return PchipInterpolator(K[:, 0], K[:, kol])(s)
KIP = { # süre (s), basış oranı, öne basış payı, kalça alçalması, salınım kaldırma çarpanı, eğilme, sekme
    'kos': dict(T=.62, b=.37, on=.37, al=.055, eg=9., sek=.030, sal=.016, pyaw=9., gen=.085), 'yuru': dict(T=.84, b=.57, on=.44, al=.035, eg=4., sek=.016, sal=.020, pyaw=7., gen=.095), 'cok': dict(T=.86, b=.58, on=.46, al=.34, eg=6., sek=.012, sal=.022, pyaw=7., gen=.13)}
SAL_ILERI = {'kos': [(0, -1, 0, 52), (.14, -1.10, .13, 78), (.34, -.72, .32, 88), (.55, -.05, .29, 52), (.76, .62, .17, 6), (.91, .73, .06, -9), (1, .60, 0, -4)], 'yuru': [(0, -1, 0, 48), (.18, -.98, .09, 62), (.42, -.30, .13, 40), (.68, .45, .10, 6), (.86, .86, .07, -14), (1, .82, .035, -14)], 'cok': [(0, -1, 0, 44), (.18, -.98, .08, 56), (.42, -.30, .13, 36), (.68, .45, .11, 6), (.88, .88, .05, -8), (1, .82, .015, -7)]}
SAL_GERI = [(0, .72, .015, -8), (.20, .80, .09, 2), (.45, .10, .14, 26), (.70, -.65, .12, 40), (.88, -1.0, .06, 40), (1, -1.0, 0, 34)]
def ayakYolu(kip, fz, v, yon, F):
    """fz: evre dizisi (0 = bu ayak yere basar). Dönen: hareket yönünde yol, yükseklik, topuk açısı"""
    K = KIP[kip]; b = K['b']; Lt = v * b * K['T']; on = K['on'] * Lt; ar = Lt - on; f = np.mod(fz, 1.); bas = f < b; s = np.where(bas, f / b, (f - b) / (1 - b)); x = np.where(bas, on - Lt * s, 0.); S = SAL_ILERI[kip]; a0, z0 = S[-1][3], S[-1][2]
    alB = np.interp(s, [0, .14, .52, .78, 1], [a0, 0, 0, 14 if kip == 'kos' else 16, S[0][3]]); zB = np.interp(s, [0, .14, 1], [z0, 0, 0]); q = anahtar(s, S, 1); xs = np.where(q < 0, q * ar, q / .60 * on if kip == 'kos' else q / .82 * on); xi, zi, ai = np.where(bas, x, xs), np.where(bas, zB, anahtar(s, S, 2)), np.where(bas, alB, anahtar(s, S, 3))
    # geri: önce parmak ucu basar, ayak vücudun önünden kalkar
    xg = np.where(bas, on - Lt * s, 0.); G = SAL_GERI; alG = np.interp(s, [0, .22, .75, 1], [G[-1][3], 4, 0, G[0][3]]); Ts = v * (1 - b) * K['T']; xsg = (2 * s ** 3 - 3 * s ** 2 + 1) * -ar + (s ** 3 - 2 * s ** 2 + s) * -.30 * Ts + (3 * s ** 2 - 2 * s ** 3) * on + (s ** 3 - s ** 2) * -.25 * Ts; zg = np.where(bas, np.interp(s, [0, .85, 1], [0, 0, G[0][2]]), anahtar(s, G, 2) * (1.25 if kip == 'kos' else 1)); ag = np.where(bas, alG, anahtar(s, G, 3)); return (xi, zi, ai), (np.where(bas, xg, xsg), zg, ag)
def adim(I, kip, v, aci, F=24, ust=None, T=None):
    """aci: hareket yönü (0 ileri, 90 sağ, 180 geri). ust(P, ev, kip): üst gövde ve kollar"""
    K = dict(KIP[kip]); P = Poz(I, F); ev = np.arange(F) / F; a = (aci + 180) % 360 - 180; geri = np.cos(a * D2) < -.05; alt = a if abs(a) <= 90 else a - 180 * np.sign(a) # alt gövdenin dönüşü (sağ +)
    kal = np.clip(alt, -90, 90) * (.62 if abs(abs(a) - 90) < 1 else .80); yaw = -kal; dw = np.array([-np.sin(a * D2), -np.cos(a * D2), 0]); c = np.cos((a - kal) * D2) # dw: dünyada hareket yönü
    w = np.clip((c + .35) / .7, 0, 1); pb = -K['sek'] * np.cos(4 * np.pi * (ev - K['b'] / 2)); P.kok[:, 2] += pb - K['al']; s_ = np.cos(2 * np.pi * (ev - K['b'] / 2)); yan = uygula(Rz(yaw), V(1, 0, 0)); P.kok += yan * (K['sal'] * s_)[:, None]; pyaw = yaw - K['pyaw'] * np.cos(2 * np.pi * ev) * np.sign(c if abs(c) > .2 else 1); eg = K['eg'] * (1 if not geri else -.35); egE = np.array([-dw[1], dw[0], 0]) * (1 if True else 1); QL = eks(np.cross(V(0, 0, 1), dw), np.full(F, eg * D2)); P.pel = QL @ Rz(pyaw) @ Rx(np.full(F, 4. if kip != 'cok' else 14.)) @ Ry(-3.2 * s_); P.ev, P.kip, P.eg, P.QL, P.pb, P.yaw = ev, kip, eg, QL, pb, yaw
    P.koy('pelvis', P.pel); tas = 0
    for q, m, o in (('l', 1, 0.), ('r', -1, .5)):
        (xi, zi, ai), (xg, zg, ag) = ayakYolu(kip, ev + o, v, a, F); x, z, al = [w * i + (1 - w) * g for i, g in zip((xi, zi, ai), (xg, zg, ag))]; x = np.where(np.mod(ev + o, 1) < K['b'], xi, x); merkez = uygula(Rz(yaw), V(m * K['gen'], -.115, 0)); top = V(0, -.007, 0) + merkez + dw * x[:, None]; top[:, 2] = z + I.M[I.no['ball_l']][2, 3] + ZEMIN; ayak = yaw - m * 7.; tas = max(tas, np.abs(P.bacak(q, top, al, ayak)).max())
    P.tas = tas
    if ust: ust(P)
    return P.bitir(), P
def silahTut(P, tur='tufek', yuk=0.):
    """üst gövde: silahı omuza dayalı, ileri doğrultulmuş tutar; yürüyüş sarsıntısının bir kısmını emer"""
    ev, F = P.ev, P.F; cok = P.kip in ('cok', 'cokdur'); s1, s2 = np.sin(2 * np.pi * ev), np.sin(4 * np.pi * ev); g = {'kos': 1., 'yuru': .55, 'cok': .5}.get(P.kip, 0.); topla = dict(tufek=(-24., 9., 0.), tabanca=(-6., 8., 0.), atma=(-14., 5., 0.), bicak=(-12., 9., 0.), c4=(0., 10., 0.))[tur]; egil = topla[1] + (16. if cok else 0.) + (3. if P.kip == 'kos' else 0.); gog = P.QL @ don(topla[0] + 2.5 * g * np.cos(2 * np.pi * ev), egil + 1.2 * g * s2, 1.2 * g * s1); bas = don(-3. if tur == 'tufek' else 0., 6. if tur == 'tufek' else 2., -7. if tur == 'tufek' else 0.) if tur in ('tufek', 'tabanca') else don(0, 2, 0); P.govde(P.pel, gog, bas)
    om = P.yer('upperarm_r'); mer = om.mean(0); W = np.zeros((F, 4, 4)); W[..., 3, 3] = 1; oyn = V(0, 0, 1) * (P.pb * .35 + .004 * g * np.sin(4 * np.pi * ev + 1.))[:, None]
    if tur == 'tufek':
        W[:, :3, :3] = don(.9 * g * s1, 1.0 * g * np.sin(4 * np.pi * ev + .6), 1.6 * g * np.sin(2 * np.pi * ev + .5)); W[:, :3, 3] = V(mer[0] + .062, mer[1] - .315, mer[2] + .050) + oyn + V(1, 0, 0) * (.006 * g * s1)[:, None]
        el(P, W, 'r', KAB, 'kabza', V(-.75, .35, -1.)); el(P, W, 'l', DES, 'kundak', V(.45, .1, -1.))
    P.W = W; return W
KAB = (V(0, .012, -.052), birim(V(-.36, -.90, -.30)), birim(V(.92, -.38, .0))) # avuç merkezi, parmak yönü, avuç içi yönü (silah ekseninde)
DES = (V(0, -.315, .018), birim(V(-.62, -.76, .12)), birim(V(.05, .06, 1.)))
def el(P, W, q, tut, tip, kutup):
    p, u, n = tut; R = W[:, :3, :3]; c = W[:, :3, 3] + uygula(R, p); P.kol(q, c, uygula(R, u), uygula(R, n), kutup, 16. if q == 'l' else 8.); P.parmaklar(q, dict(kabza=KABZA, kundak=KUNDAK, gevsek=GEVSEK, yumruk=YUMRUK)[tip], (12, 18, 20) if tip == 'kabza' else (6, 10, 12))
def dur(I, kip='dur', F=48, ust=None):
    """yerinde duruş: nefes; kip 'cokdur' = çömelmiş, sağ diz yere yakın"""
    P = Poz(I, F); ev = np.arange(F) / F; nef = np.sin(2 * np.pi * ev); P.ev, P.kip, P.pb = ev, kip, .0035 * nef; cok = kip == 'cokdur'; P.kok[:, 2] += P.pb - (.455 if cok else .035); P.kok[:, 1] += .02 if cok else 0; P.kok[:, 0] += .004 * np.sin(2 * np.pi * ev + 1); P.QL = don(0, 0, 0)[None].repeat(F, 0); P.yaw = -22.; P.pel = don(-24., 8. if cok else 3., 0) @ np.eye(3)[None].repeat(F, 0); P.koy('pelvis', P.pel); zt = I.M[I.no['ball_l']][2, 3] + ZEMIN
    if cok: P.bacak('l', np.tile(V(.15, -.40, zt), (F, 1)), 0., 6., kutup=V(.30, -1, .35)); P.bacak('r', np.tile(V(-.17, .24, zt), (F, 1)), 58., -20., kutup=V(-.42, -1, -.25), parmak=0.)
    else: P.bacak('l', np.tile(V(.145, -.275, zt), (F, 1)), 0., 4.); P.bacak('r', np.tile(V(-.165, .045, zt), (F, 1)), 0., -34.)
    if ust: ust(P)
    return P.bitir(), P
def havada(I, F=48, ust=None):
    """zıplarken ve düşerken: ön diz yukarı çekilmiş, arka ayak geride, uçları aşağı bakar"""
    P = Poz(I, F); ev = np.arange(F) / F; s1, s2 = np.sin(2 * np.pi * ev), np.cos(2 * np.pi * ev); P.ev, P.kip, P.pb = ev, 'dur', 0 * ev; P.kok[:, 2] -= .02; P.kok[:, 1] -= .01; P.QL = don(0, 0, 0)[None].repeat(F, 0); P.yaw = -18.; P.pel = don(-20., 7., 0) @ np.eye(3)[None].repeat(F, 0); P.koy('pelvis', P.pel); zt = I.M[I.no['ball_l']][2, 3] + ZEMIN
    P.bacak('l', V(.135, -.27, zt + .235) + np.stack([0 * ev, .012 * s1, .010 * s2], 1), 26., 4., kutup=V(.16, -1, .30)); P.bacak('r', V(-.150, .300, zt + .165) + np.stack([0 * ev, .010 * s2, .012 * s1], 1), 62., -16., kutup=V(-.18, -1, .05), parmak=8.)
    if ust: ust(P)
    return P.bitir(), P
def silahKaba():
    """önizleme için kaba tüfek (kabza kökenli, -y ileri)"""
    def k(x0, x1, y0, y1, z0, z1): p = np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float); f = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]]); return p, f
    B = [k(-.022, .022, -.16, .08, .0, .075), k(-.024, .024, -.42, -.16, .02, .070), k(-.009, .009, -.62, -.42, .042, .060), k(-.018, .018, .08, .30, .0, .062), k(-.014, .014, -.02, .035, -.10, 0), k(-.012, .012, -.13, -.07, -.17, 0), k(-.010, .010, -.05, .05, .085, .12)]; P, F, n = [], [], 0
    for p, f in B: P.append(p); F.append(f + n); n += 8
    return np.concatenate(P), np.concatenate(F)
def goster(L, yol, kim='savunan', aci=35, n=8, w=250, h=430, silah=True, uz=4.2, hedef=None):
    I_, K = Iskelet(), Karakter(kim, 's_' if kim == 'saldiran' else ''); S, SF = silahKaba(); r = []
    for G, P in L:
        for f in np.linspace(0, len(G), n, endpoint=False).astype(int):
            p, N = K.poz(I_, G[f]); l = [(p, N, K.r, K.f)]
            if silah and hasattr(P, 'W'): sp = uygula(P.W[f, :3, :3], S) + P.W[f, :3, 3]; t = sp[SF]; fn = birim(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])); l.append((t.reshape(-1, 3), np.repeat(fn, 3, 0), np.full((len(t) * 3, 3), .06), np.arange(len(t) * 3).reshape(-1, 3)))
            c = G[f, I_.no['pelvis'], :3, 3]; r.append(kare(l, aci, hedef=(0, 0, .85) if hedef is None else hedef, w=w, h=h, uz=uz))
    return tablo(r, yol, n)
if __name__ == '__main__':
    import sys; I = Iskelet(); L = [dur(I, ust=silahTut), adim(I, 'kos', 4.3, 0, ust=silahTut), adim(I, 'kos', 4.3, 90, ust=silahTut), adim(I, 'yuru', 2.2, 0, ust=silahTut)]; print([round(float(p.tas), 3) if hasattr(p, 'tas') else 0 for _, p in L]); goster(L, '/tmp/h.jpg', aci=float(sys.argv[1]) if len(sys.argv) > 1 else 35)
