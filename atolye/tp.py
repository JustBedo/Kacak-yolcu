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
def ust(T, tur='tufek'):
    def f(P):
        W = silahTut(P, tur) if tur == 'tufek' else tabancaTut(P); T0 = T; a = elTut(P, W, 'r', T0['kabza'].H, T0['kabza'].Q, V(-.75, .35, -1.), 8.); b = elTut(P, W, 'l', T0['kundak'].H, T0['kundak'].Q, V(.55, .05, -1.), 18.); P.erisim = (np.abs(a).max(), np.abs(b).max())
    return f
def tempo(kip, a):
    """yöne göre adım süresi ve basış oranı: geri ve yana daha kısa, sık adım"""
    y = abs((a + 180) % 360 - 180) / 180; tab = dict(kos=((0, .60, .30), (.5, .50, .33), (.75, .47, .34), (1, .48, .34)), yuru=((0, .70, .44), (.5, .60, .46), (.75, .56, .46), (1, .57, .46)), cok=((0, .82, .55), (.5, .74, .56), (1, .74, .56)))[kip]; t = np.array(tab); KIP[kip]['T'] = float(np.interp(y, t[:, 0], t[:, 1])); KIP[kip]['b'] = float(np.interp(y, t[:, 0], t[:, 2])); KIP[kip]['al'] = dict(kos=.075, yuru=.055, cok=.34)[kip]; return KIP[kip]['T']
def klipler(I, T, sinif='tufek', cik=True):
    u = ust(T, sinif); L = {}
    for k, kip in (('dur', 'dur'), ('cokdur', 'cokdur')): G, P = dur(I, kip, 72, u); L[k] = (G, P, 24, True)
    for kip in ('kos', 'yuru', 'cok'):
        for a in range(0, 360, 45): F = 20; te = tempo(kip, a); G, P = adim(I, kip, HIZ[kip], a, F, u); L[f'{kip}_{a}'] = (G, P, F / te, True)
    if cik:
        for k, (G, P, fps, d) in L.items(): oyuna.klip(f'tp_{sinif}_{k}', G, fps, d)
    return L
if __name__ == '__main__':
    import sys; from fp_kurt import tutuslar; t = time.time(); I, T = tutuslar(); L = klipler(I, T); print({k: (round(float(getattr(p, 'tas', 0)), 3), [round(float(x), 3) for x in p.erisim]) for k, (g, p, _, _) in L.items() if k.split('_')[-1] in ('0', '90', '135', '180', 'dur', 'cokdur')}); print(round(time.time() - t, 1), 'sn')
    S = SilahOrgu('kurt'); K = Karakter('savunan', ''); K2 = Karakter('saldiran', 's_'); r = []
    for k in ('dur', 'cokdur', 'kos_0', 'kos_90', 'kos_180', 'yuru_45', 'cok_0', 'kos_315'):
        G, P, _, _ = L[k]; c = K if k != 'kos_90' else K2
        for f in (0, len(G) // 3): p, n = c.poz(I, G[f]); r.append(kare([(p, n, c.r, c.f)] + S.ciz(P.W[f]), 40 if f == 0 else 100, hedef=(0, 0, .95), uz=3.6, w=240, h=400))
    tablo(r, '/tmp/tp.jpg', 8)
