# Kampüsün ufku: arkada kuru sarı tepeler, güneyde aşağıda Konya ovası ve şehir, uzakta düz tepeli yalnız dağ. Oynanmaz
#   python kampus_ufuk.py -> ham/h_kufuk.bin
import pickle
from sokak import *
from aktar import birles, kutula
MX, MZ = 42., 37.; YX, YZ = 47., 38.5 # haritanın ortası ve yarı boyu
def disi(x, z): return np.hypot(np.maximum(np.abs(x - MX) - YX, 0), np.maximum(np.abs(z - MZ) - YZ, 0))
def dalga(x, z): return np.sin(x * .021 + 1.7) * np.sin(z * .019 + .4) * .55 + np.sin(x * .049 - z * .037) * .27 + np.sin(x * .11 + z * .09 + 2.) * .10
def yumusak(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def boy(x, z):
    x = np.asarray(x, float); z = np.asarray(z, float); d = disi(x, z); a = np.arctan2(x - MX, -(z - MZ)); guney = yumusak((-np.cos(a) + .30) / .9); dogu = np.clip(np.sin(a), 0, 1) # a: 0 kuzey, pi/2 doğu
    kenar = np.where(x > MX + 30, 2.4 * yumusak((z - 20) / 8) * (1 - .9 * yumusak((z - 58) / 6)) + 0., -.4) # doğu çitinin dibindeki yamacın devamı
    tepe = (44 + 26 * dogu) * yumusak((d - 12) / 185) * (1 + .42 * dalga(x, z)) + 46 * yumusak((d - 230) / 420) * (1 + .7 * dalga(x * .5, z * .5)); ova = -9 * yumusak((d - 2) / 40) - 46 * yumusak((d - 30) / 260) + 2.2 * dalga(x, z) * yumusak(d / 90) * (1 - yumusak((d - 230) / 120))
    y = kenar * (1 - yumusak(d / 30)) + tepe * (1 - guney) + ova * guney; k = np.hypot(x - DAG[0], z - DAG[1]); return np.maximum(y, -56 + 128 * np.clip(1 - k / 215, 0, .82) ** 1.25 / .82 ** 1.25 * (1 + .05 * dalga(x * 3, z * 3)))
DAG = (MX - 420., MZ + 560.)
def arazi(S):
    f = np.linspace(0, 2 * np.pi, 193); d = np.r_[0, np.geomspace(4, 1150, 44)]
    for i in range(4):
        S.bolge = f'yon{i}'; g = f[i * 48:(i + 1) * 48 + 1] - np.pi / 4; y = np.stack([np.sin(g), -np.cos(g)], 1); k = np.max(np.abs(y) / [YX - 5.5, YZ - .4], 1); b = y / k[:, None] + [MX, MZ]; P = b[None] + y[None] * d[:, None, None]; x, z = P[..., 0], P[..., 1]; kafes(S, 'kuruarazi', np.stack([x, boy(x, z), z], -1), kir=.06, ton=.5)
def sehir(S):
    """ovada küçük evler ve apartmanlar"""
    S.bolge = 'sehir'; r = np.random.default_rng(3); n = 5200; a = r.uniform(-1.05, 1.0, n); u = 235 + 760 * r.random(n) ** .85; x, z = MX + np.sin(a) * u, MZ + np.cos(a) * u; ok = (np.hypot(x - DAG[0], z - DAG[1]) > 215) & (np.sin(x * .035) * np.sin(z * .041) > -.55); x, z = x[ok], z[ok]; n = len(x); y = boy(x, z); w = r.uniform(6, 15, n); d = r.uniform(6, 13, n); buyuk = r.random(n) < .16; h = np.where(buyuk, r.uniform(16, 34, n), r.uniform(5, 13, n)); c = Cerceve([0, 0, 0], [1, 0, 0])
    x = np.round(x / 17) * 17 + r.uniform(-2, 2, n); z = np.round(z / 17) * 17 + r.uniform(-2, 2, n); m = r.random(n)
    for ad, q in (('evduvar', m < .5), ('panel', (m >= .5) & (m < .8)), ('betonkaba', m >= .8)): kutular(S, ad, c, np.c_[x - w / 2, y - 3, z - d / 2][q], np.c_[x + w / 2, y + h, z + d / 2][q], 0, ('alt',), kir=.05)
    q = ~buyuk & (r.random(n) < .65); kutular(S, 'evdam', c, np.c_[x - w / 2 - .3, y + h, z - d / 2 - .3][q], np.c_[x + w / 2 + .3, y + h + 1.1, z + d / 2 + .3][q], .55, ('alt',), kir=.05)
    for i in range(34): a_ = r.uniform(-1, .95); u_ = r.uniform(300, 800); p = np.array([MX + np.sin(a_) * u_, 0, MZ + np.cos(a_) * u_]); p[1] = boy(p[0], p[2]); torna(S, 'beyaz', [(1.1, 0), (.9, 26), (1.3, 27), (.8, 28), (.7, 34), (0, 40)], p, 6) # uzaktaki minareler
def fakulteler(S):
    """yamaçtaki öbür fakülteler: uzun beyaz yapılar"""
    S.bolge = 'yamac'; r = np.random.default_rng(9)
    for x, z, L, don, h in ((172, -20, 66, -52, 13), (176, 96, 54, -104, 13), (120, -62, 66, -35, 22), (-10, -110, 90, 8, 18), (60, -130, 70, -12, 22)):
        f = np.radians(don); y = float(boy(x, z)) - 1.; c = Cerceve([x, y, z], [np.cos(f), 0, -np.sin(f)]); w = 17
        for i in range(4): g = i * np.pi / 2; a, n = c.a * np.cos(g) + c.n * np.sin(g), c.n * np.cos(g) - c.a * np.sin(g); G, e = (L, w) if i % 2 == 0 else (w, L); k = Cerceve(c.o + n * e / 2, a, c.b, n); duzlem(S, 'panel', k, box(-G / 2, -6, G / 2, h), 0, 0); kutu(S, 'camfak', k, -G / 2 + .5, G / 2 - .5, 1., 4.2, -.05, .03, 0, ('arka',)); m = int(G / 2.2); X = (np.arange(m) + .5) / m * G - G / 2; [kutular(S, 'camfak', k, np.c_[X - .5, np.full(m, q), np.full(m, -.05)], np.c_[X + .5, np.full(m, q + 2.2), np.full(m, .03)], 0, ('arka',)) for q in np.arange(5.4, h - 2.4, 3.4)]
        kutu(S, 'beyaz', c, -L / 2 - 1.2, L / 2 + 1.2, h, h + .5, -w / 2 - 1.2, w / 2 + 1.2, .05, ()); kutu(S, 'turuncupano' if L < 70 else 'petrol', c, -L * .18, -L * .05, 0, h - .3, -w / 2 - .3, w / 2 + .3, .02, ())
def agaclik(S):
    """yamaçta seyrek, küçük koyu ağaçlar"""
    S.bolge = 'agaclik'; r = np.random.default_rng(14); n = 520; a = r.uniform(-.6, 2.2, n); u = r.uniform(62, 300, n); x, z = MX + np.sin(a) * u, MZ - np.cos(a) * u; y = boy(x, z)
    for i in range(n): h = r.uniform(2.6, 5.5); torna(S, 'yaprakkoyu', [(.05, 0), (h * .20, h * .22), (h * .17, h * .5), (0, h)], [x[i], y[i] - .2, z[i]], 6, ton=r.uniform(.2, .8))
if __name__ == '__main__':
    S = Sahne(31)
    for f in (arazi, sehir, fakulteler, agaclik): f(S)
    D = birles(S); pickle.dump(D, open('/tmp/D_kufuk.pkl', 'wb')); kutula(S, D, 'kufuk')
