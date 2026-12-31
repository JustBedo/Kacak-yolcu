# Taşhan'ın kendi sesleri: hava, şadırvan, yapraklar, klima, kuşlar, uzaktaki bakırcılar, damlalar, tente, kahvedeki radyo.
# Hepsi hesapla üretilir. Dönen sesler başından sonuna eksiz bağlanır. python ses_ortam.py [ad ...]
import numpy as np, sys
from scipy.signal import fftconvolve
from ses_silah import S, R, yaz, zaman, beyaz, bant, alt, ust, sonum, tini, yanki, kumas
def yavas(n, f, r=None):
    """yavaş değişen rastgele eğri, ortalaması 0, sapması 1. f: en hızlı değişim (Hz)"""
    r = r or R; k = max(4, int(n / S * f * 2) + 4); p = r.standard_normal(k); x = np.linspace(0, k - 1, n); i = np.clip(x.astype(int), 1, k - 3); u = x - i
    a, b, c, d = p[i - 1], p[i], p[i + 1], p[np.minimum(i + 2, k - 1)]; y = b + .5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - d + u * (3 * (b - c) + d - a))); return (y - y.mean()) / max(y.std(), 1e-9)
def don(x, ek):
    """sonu başına eşit güçle geçirilir: dönen ses dikiş yeri olmadan bağlanır. ek: geçiş (sn)"""
    x = np.atleast_2d(x); m = int(ek * S); u = np.linspace(0, np.pi / 2, m); y = x[:, :-m].copy(); y[:, :m] = y[:, :m] * np.sin(u) + x[:, -m:] * np.cos(u); return y
def donyaz(ad, x, tepe): yaz(ad, x, tepe, .0005)
def yer(x, son, oran, f0=3800):
    """taş avluda yankılanmış, uzaktan gelen ses"""
    K = yanki(int(son * 4 * S), son, f0, .006, 1)[0]; K /= np.sqrt((K ** 2).sum()); n = len(x) + len(K) - 1; y = np.zeros(n); y[:len(x)] = x; return y + oran * fftconvolve(x, K) * 1.0
# ---- hava: hafif rüzgar, uzaktaki şehir ve çarşının uğultusu (iki kanallı) ----
def hava():
    n = int(46 * S); o = beyaz(n); C = []
    for _ in range(2):
        w = .5 * o + .86 * beyaz(n); r = np.clip(1 + .42 * yavas(n, .16), .25, 2.4)
        x = .55 * alt(ust(w, 70, 1), 260, 1) * r + .13 * bant(w, 300, 900, 1) * r ** 1.6 + .016 * bant(w, 1200, 4200, 1) * r ** 2
        x += .50 * bant(beyaz(n), 55, 160, 1) * (1 + .25 * yavas(n, .1)) # şehrin uğultusu
        for f in (320, 460, 610, 820): x += .030 * bant(beyaz(n), f * .86, f * 1.16, 2) * np.maximum(0, .45 + .7 * yavas(n, 3.6)) * np.maximum(0, .7 + .6 * yavas(n, .25)) * 3 # çok uzaktan insan sesleri
        C.append(x)
    donyaz('o_hava', don(np.array(C), 5), .42)
# ---- şadırvan: suyun içinde kopan binlerce kabarcık ve ince su örtüsü ----
def su():
    sure = 15; n = int(sure * S); x = np.zeros(n + S); N = int(sure * 520); T = R.uniform(0, sure, N); r = .00075 * (1 + R.pareto(2.1, N)); r = np.minimum(r, .0085); yuk = R.random(N) ** 2.2
    for a, q, g in zip(T, r, yuk):
        f = 3.26 / q; d = .13 / q + .0072 * q ** -1.5; m = int(min(.12, 7 / d) * S); t = np.arange(m) / S; k = R.uniform(.02, .12) * d if R.random() < .55 else 0; i = int(a * S)
        x[i:i + m] += g * (q / .002) ** .75 * np.sin(2 * np.pi * f * t * (1 + k * t / 2) + R.uniform(0, 6.28)) * np.exp(-d * t) * np.minimum(1, t / .0004)
    x = x[:n]; x /= x.std(); w = beyaz(n); o = bant(w, 1100, 9500, 1); o /= o.std(); g = bant(beyaz(n), 260, 900, 1); g /= g.std(); y = .72 * x + .36 * o * (1 + .13 * yavas(n, 3)) + .20 * g * (1 + .3 * yavas(n, 2)); donyaz('o_su', don(y, 1.5), .55)
# ---- yapraklar: esintiyle kabaran hışırtı ----
def yaprak():
    n = int(22 * S); es = np.clip(.55 + .42 * yavas(n, .22), .10, 1.9); c = np.clip(1 + .38 * yavas(n, 9), .15, 2.4); x = bant(beyaz(n), 2400, 10500, 1); x /= x.std(); x = x * es ** 1.5 * c * .5
    N = 5200; T = R.uniform(0, n - 900, N).astype(int); L = R.integers(90, 520, N) # tek tek değen yapraklar
    for i, m in zip(T, L): x[i:i + m] += R.uniform(.2, 1.) ** 2 * 1.5 * es[i] * (np.diff(R.standard_normal(m + 1)) * .7) * np.hanning(m)
    x = alt(ust(x, 1200, 1), 11000, 1); donyaz('o_yaprak', don(x, 3), .50)
# ---- klima dış ünitesi ----
def klima():
    n = int(9 * S); t = np.arange(n) / S; x = sum(g * np.sin(2 * np.pi * f * t + R.random() * 6.28) for f, g in ((50, .5), (100, 1.), (150, .34), (200, .42), (300, .16), (400, .10))) * .22; f = bant(beyaz(n), 220, 1500, 1); f /= f.std()
    x += .30 * f * (1 + .16 * np.sin(2 * np.pi * 23.5 * t) + .08 * yavas(n, 2)); donyaz('o_klima', don(x, 1.2), .40)
# ---- serçe: kısa, hızla yükselip düşen cıvıltılar ----
def cik(sure, L, kir=.12, k2=.20):
    """L: [(oran, Hz)] ses yüksekliğinin çizgisi"""
    t = zaman(sure); u = t / sure; f = np.interp(u, [q[0] for q in L], [q[1] for q in L]); m = max(3, int(.006 * S)); f = np.convolve(np.pad(f, m, 'edge'), np.ones(m) / m, 'same')[m:-m] * (1 + .010 * yavas(len(t), 90)); w = 2 * np.pi * np.cumsum(f) / S
    z = np.sin(np.pi * np.clip(u, 0, 1)) ** .7 * (1 - .45 * u) * (1 + kir * yavas(len(t), 160)); return z * (np.sin(w) + k2 * np.sin(2 * w + 1) + .06 * np.sin(3 * w))
def dizi(sure, V):
    x = np.zeros(int(sure * S))
    for a, y in V: i = int(a * S); m = min(len(y), len(x) - i); x[i:i + m] += y[:m]
    return x
def serce():
    for no in range(6):
        k = R.uniform(.88, 1.12); V = []; a = .02; adet = (4, 2, 6, 3, 1, 5)[no]; iki = no in (2, 5)
        for i in range(adet):
            s = R.uniform(.055, .095); f = 3500 * k * R.uniform(.96, 1.05); V.append((a, R.uniform(.6, 1.) * cik(s, [(0, f * .82), (.22, f * 1.42), (.45, f * 1.24), (1, f * .74)] if not (iki and i % 2) else [(0, f * 1.35), (.3, f * 1.02), (.6, f * 1.28), (1, f * .95)])))
            a += s + R.uniform(.09, .34)
        yaz(f'o_serce{no}', ust(yer(dizi(a + .1, V), .10, .55, 6500), 900), .50, .10)
# ---- ebabil: çatıların üstünden çığlık atarak geçen sürü ----
def ebabil():
    for no in range(3):
        sure = (1.5, 1.9, 1.25)[no]; x = np.zeros(int((sure + .5) * S))
        for b in range(3 + no % 2):
            s = sure * R.uniform(.62, .95); t = zaman(s); u = t / s; f0 = 5000 * R.uniform(.90, 1.12); h = R.uniform(34, 47); f = f0 * (1.03 - .10 * u) * (1 + .055 * np.sin(np.pi * u)) * (1 + .115 * np.sin(2 * np.pi * h * t + R.random() * 6)); w = 2 * np.pi * np.cumsum(f) / S
            z = np.minimum(1, u / .18) * np.minimum(1, (1 - u) / .35) * (.55 + .45 * np.sin(2 * np.pi * h * t + 1.2 + b)); i = int(R.uniform(0, sure + .4 - s) * S); x[i:i + len(t)] += R.uniform(.5, 1) * z * (np.sin(w) + .25 * np.sin(2 * w))
        yaz(f'o_ebabil{no}', alt(ust(yer(x, .22, .8, 5200), 1500), 8200, 1), .42, .2)
# ---- kumru: gu-guuk-guk ----
def kumru():
    for no in range(3):
        k = (1., .94, 1.05)[no]; V = []; a = .03; p = (1.34, 1.42, 1.28)[no]
        for i in range((4, 3, 5)[no]):
            for d, s, F, g in ((.0, .24, [(0, 505), (.35, 552), (1, 540)], .62), (.33, .56, [(0, 560), (.2, 618), (.7, 606), (1, 572)], 1.), (1.0, .21, [(0, 545), (.4, 552), (1, 508)], .55)):
                t = zaman(s); u = t / s; f = np.interp(u, [q[0] for q in F], [q[1] for q in F]) * k * (1 + .003 * yavas(len(t), 12)); w = 2 * np.pi * np.cumsum(f) / S; z = np.minimum(1, t / .050) * np.minimum(1, (s - t) / .070); z = z * z * (3 - 2 * z); h = bant(beyaz(len(t)), 420 * k, 760 * k, 2); h /= h.std()
                V.append((a + d * p / 1.34, g * z * (np.sin(w) + .075 * np.sin(2 * w) + .030 * np.sin(3 * w) + .028 * h)))
            a += p * R.uniform(.98, 1.03)
        yaz(f'o_kumru{no}', yer(dizi(a + .1, V), .13, .42, 2600), .50, .15)
# ---- uzaktaki bakırcı: çekiç bakırı dövüyor ----
def cekic():
    for no in range(3):
        V = []; a = .02; f0 = (905, 1010, 830)[no]; hiz = (.29, .24, .33)[no]; T = ([1, 1, .5, .5, 1, 1, 1, .5, .5, 1], [1, .5, .5, 1, .5, .5, 1, 1, 1], [1, 1, 1, .5, .5, 1, 1, .5, .5, 1, 1])[no]; G = [(1., 1.), (1.52, .8), (2.13, .62), (2.78, .55), (3.61, .40), (4.9, .26)]
        for i, q in enumerate(T):
            t = zaman(.5); y = tini(t, [(f0 * r * R.uniform(.998, 1.002), g * R.uniform(.35, 1.), .085 / r ** .7) for r, g in G]) + .7 * bant(beyaz(len(t)), 1500, 6000) * sonum(t, .003) + .5 * np.sin(2 * np.pi * 210 * t) * sonum(t, .02); V.append((a, y * R.uniform(.62, 1.) * (1.15 if i % 4 == 0 else 1))); a += hiz * q * R.uniform(.95, 1.05)
        yaz(f'o_cekic{no}', ust(alt(yer(dizi(a + .5, V), .16, .55, 2600), 3800, 1), 420), .46, .2)
# ---- damla: kemerli geçitlerde ----
def damla():
    for no in range(4):
        t = zaman(.16); f = (980, 1310, 1120, 1560)[no]; w = 2 * np.pi * f * (t + 5.5 * t * t); x = np.sin(w) * sonum(t - .004, .022, .0012) + .16 * bant(beyaz(len(t)), 2500, 9000) * sonum(t, .0016); V = [(0, x)]
        if no % 2: V.append((.085, .45 * np.sin(2 * np.pi * f * 1.42 * (t + 6 * t * t)) * sonum(t, .012, .001)))
        yaz(f'o_damla{no}', yer(dizi(.35, V), .42, 1.1, 3000), .50, .3)
# ---- tente: esintide dalgalanan bez ----
def tente():
    for no in range(3):
        sure = .9; t = zaman(sure); n = len(t); x = np.zeros(n)
        for i in range((3, 2, 4)[no]): b = .05 + i * R.uniform(.13, .21); s = R.uniform(.030, .055); u = t - b; z = np.where(u < 0, np.exp(u / .012), np.exp(-u / s)); x += R.uniform(.5, 1.) * z * (alt(beyaz(n), 420, 2) * 2.6 + .42 * bant(beyaz(n), 700, 3600, 1))
        yaz(f'o_tente{no}', x, .55, .15)
# ---- kahvedeki radyo: bizim yazdığımız kısa bir bağlama havası, küçük hoparlörden ----
KM = {'A': 0, 'B': 150, 'C': 294, 'D': 498, 'E': 702, 'F': 853, 'G': 996} # la üstünde uşşak dizisi (sent)
EZGI = ['E3 F1 E2 D2', 'C2 D1 C1 B2 A2', 'A1 B1 C1 D1 E2 E2', 'D1 C1 B1 C1 D4', 'E2 G2 F1 E1 D2', 'C1 D1 E1 D1 C2 B2', 'A1 C1 B1 A1 g2 A2', 'A6 -2',
        'a2 a1 G1 F2 E2', 'G2 F1 E1 D2 E2', 'C1 D1 E1 F1 E2 D2', 'C1 B1 C1 D1 E4', 'E1 D1 C1 B1 C2 D2', 'B1 C1 D1 C1 B2 A2', 'A1 B1 C1 B1 A1 g1 A2', 'A8']
def tel(f, sure, g=1., parlak=.5, son=.9):
    """çekilen tel: gecikmeli halka, tizler önce söner"""
    n = int(sure * S); P = S / f; N = int(P - .5); fr = P - .5 - N; b = R.uniform(-1, 1, N); b = alt(np.tile(b, 3), 2500 + 6500 * parlak, 1)[N:2 * N]; h = int(N * .13); b = b - np.roll(b, h); y = np.zeros(n + N + 2); y[:N] = b; k = np.exp(-P / S / son * 1.0)
    # halka parça parça yürütülür: her tur bir öncekinin iki komşusunun ortalamasıdır
    i = N
    while i < n:
        m = min(N - 1, n - i); a = y[i - N:i - N + m]; c = y[i - N - 1:i - N - 1 + m] if i - N - 1 >= 0 else np.r_[0, y[:m - 1]]; w = .5 + .5 * fr; y[i:i + m] = k * ((1 - .5 * w) * a + .5 * w * c); i += m
    y = y[:n]; t = np.arange(n) / S; return g * y / max(1e-9, np.abs(y).max()) * np.minimum(1, (sure - t) / .02)
def radyo():
    sek = 60 / 96 / 2; top = 16 * 8 * sek; x = np.zeros(int((top + 2) * S)); a = 0.; son = 0
    def cal(an, sent, g, s, parlak=.6):
        i = int((an + R.normal(0, .004)) * S); i = max(0, i)
        for d, q in ((0, 1.), (R.uniform(3, 7), .8)): y = tel(220 * 2 ** ((sent + d) / 1200), s, g * q, parlak); m = min(len(y), len(x) - i); x[i:i + m] += y[:m]
    for no, olcu in enumerate(EZGI):
        for q in olcu.split():
            u = int(q[1:]); h = q[0]
            if h != '-':
                c = KM[h.upper()] + (1200 if h == 'a' else -1200 if h == 'g' else 0)
                if u in (1, 2) and R.random() < .22 and h not in 'g': cal(a - .055, c + 170, .35, .10) # çarpma
                for i in range(u): cal(a + i * sek, c, (.95 if i == 0 else .50) * R.uniform(.85, 1.), min(1.3, (u - i) * sek + .25), .62 if i % 2 == 0 else .45) # tezene gidip gelir
            a += u * sek
        for i in range(8): # alt teller: karar sesi ve beşlisi
            if i in (0, 3, 4, 6): cal((no * 8 + i) * sek, -1200 if i in (0, 4) else -498, .46 if i in (0, 4) else .30, .9, .30)
    m = int(top * S); y = x[:m].copy(); y[:len(x) - m] += x[m:]; f = bant(y, 330, 3300, 2); f = f / np.abs(f).max(); f = np.tanh(f * 2.1) / np.tanh(2.1); r = f + .010 * bant(beyaz(m), 900, 4200, 1); r = bant(r, 300, 4000, 1); donyaz('o_radyo', r, .62)
# ---- güvercin: havalanırken kanat şaklaması ve ıslığı, yerde guruldama ----
def kanat():
    for no in range(3):
        n = int(1.35 * S); x = np.zeros(n); t0 = .015; i = 0; f = (9.4, 8.7, 10.1)[no]
        while t0 < 1.0:
            g = np.exp(-t0 * 1.9) * R.uniform(.82, 1.05); b = int(t0 * S); m = int(.075 * S); t = np.arange(m) / S; w = bant(beyaz(m), 380, 3600, 1) * np.minimum(1, t / .012) * np.exp(-np.maximum(0, t - .012) / .017); x[b:b + m] += (.62 * w * g)[:n - b]
            if i < 5: q = int(.022 * S); u = np.arange(q) / S; x[b:b + q] += (bant(beyaz(q), 1100, 7500, 1) * np.exp(-u / .0032) * g * R.uniform(.8, 1.3))[:n - b] # kanat uçları üstte çarpar
            fi = R.uniform(1750, 2350); x[b:b + m] += (.055 * np.sin(2 * np.pi * fi * (1 + .10 * t / .075) * t) * np.sin(np.pi * t / t[-1]) ** 2 * g)[:n - b]; t0 += R.uniform(.94, 1.06) / f * (1 + .25 * t0); i += 1
        yaz(f'o_kanat{no}', ust(yer(x, .16, .30, 5200), 180), .62, .10)
def guguk():
    for no in range(3):
        n = int(2.9 * S); x = np.zeros(n); a = .02
        for sure, f0, f1, gur, g in ((.34, 268, 300, 1, .55), (.62, 300, 362, 1, .95), (.40, 352, 288, 0, .85), (.22, 286, 262, 0, .5))[:4 if no != 1 else 3]:
            sure *= R.uniform(.92, 1.10); t = zaman(sure); u = t / sure; f = (f0 + (f1 - f0) * u ** .8) * (1, .93, 1.07)[no] * (1 + .008 * np.sin(2 * np.pi * 6 * t)); w = 2 * np.pi * np.cumsum(f) / S; z = np.sin(w) + .20 * np.sin(2 * w + .4) + .07 * np.sin(3 * w); z *= np.sin(np.pi * np.clip(u, 0, 1) ** .7) ** .7
            if gur: z *= .55 + .45 * np.sin(2 * np.pi * np.cumsum(27 - 5 * u) / S) # boğazda gurul gurul
            z += .05 * bant(beyaz(len(t)), 250, 700, 1) * np.sin(np.pi * u); b = int(a * S); x[b:b + len(z)] += z * g; a += sure + R.uniform(.03, .07)
        yaz(f'o_guguk{no}', yer(alt(x, 1500), .14, .45, 2600), .50, .12)
# ---- Haliç: martı, vapur düdüğü, rıhtıma çarpan küçük dalgalar ----
def marti():
    for no in range(5):
        hece = ((.62, 1, .9),) * 1 + ((.34, .97, 1.), (.30, .95, .9), (.27, .92, .8), (.25, .90, .66), (.24, .87, .5))[:(5, 2, 4, 0, 3)[no]]; n = int(3.4 * S); x = np.zeros(n); a = .03; tz = (1, .92, 1.08, .97, 1.13)[no]
        for sure, ton, g in hece:
            sure *= R.uniform(.92, 1.1); t = zaman(sure); u = t / sure; f = tz * ton * (900 + 520 * np.sin(np.pi * np.minimum(1, u * 1.15) ** .7) - 180 * u) * (1 + .012 * np.sin(2 * np.pi * 31 * t)); w = 2 * np.pi * np.cumsum(f) / S
            z = sum(q * np.sin(w * (i + 1) + i) for i, q in enumerate((.55, .9, .7, .34, .20, .10))); z = np.tanh(z * 1.3) * (.80 + .20 * np.sin(2 * np.pi * 74 * t)) + .12 * bant(beyaz(len(t)), 1800, 5200, 1); z *= np.minimum(1, t / .03) * np.minimum(1, (sure - t) / .07); b = int(a * S); x[b:b + len(z)] += (z * g)[:n - b]; a += sure + R.uniform(.05, .10)
        yaz(f'o_marti{no}', yer(bant(x, 600, 6500, 1), .30, .30, 4200), .52, .15)
def vapur():
    for no, sr in enumerate((2.6, 1.3)):
        t = zaman(sr); z = np.zeros(len(t)); zr = np.minimum(1, t / .16) * np.minimum(1, (sr - t) / .28)
        for f, g in ((146, 1.), (184.5, .8), (219, .55)): w = 2 * np.pi * f * np.cumsum(1 - .05 * np.exp(-t / .09)) / S; z += g * sum(np.sin(w * k + k * k) / k ** 1.25 for k in range(1, 9))
        x = z * zr * (1 + .05 * np.sin(2 * np.pi * 5.3 * t)) + .25 * bant(beyaz(len(t)), 300, 1600, 1) * zr; yaz(f'o_vapur{no}', yer(alt(x, 1300, 1), 1.5, 1.3, 1500), .60, .4)
def dalga_():
    n = int(26 * S); x = .10 * bant(beyaz(n), 180, 1500, 1) * np.clip(1 + .6 * yavas(n, .4), .1, 3); a = .2
    while a < 24.5:
        m = int(R.uniform(.9, 1.8) * S); t = np.arange(m) / S; g = R.uniform(.35, 1); z = bant(beyaz(m), 220, 1900, 1) * np.minimum(1, t / .11) * np.exp(-t / .32) + .22 * bant(beyaz(m), 1800, 7000, 1) * np.minimum(1, t / .2) * np.exp(-t / .45); b = int(a * S); x[b:b + m] += (z * g)[:n - b]; a += R.uniform(.7, 2.1)
        for _ in range(int(R.integers(1, 6))): f = R.uniform(260, 900); q = int(.07 * S); u = np.arange(q) / S; c = b + int(R.uniform(.1, .7) * S); x[c:c + q] += (.35 * g * np.sin(2 * np.pi * f * u * (1 + 3 * u)) * np.exp(-u / .014))[:max(0, n - c)]
    donyaz('o_dalga', don(x, 2), .5)
# ---- kedi: 0-2 sakin miyav, 3-4 ürken tiz ses, mırlama ----
def miyav():
    from scipy.signal import lfilter
    for no, (sr, f0, f1, f2, ac) in enumerate(((.62, 520, 690, 430, 1.), (.46, 600, 740, 540, .8), (.85, 470, 640, 360, 1.), (.26, 820, 1040, 760, .7), (.34, 700, 1150, 620, .8))):
        t = zaman(sr); u = t / sr; f = np.interp(u, [0, .32, .6, 1], [f0, f1, (f1 + f2) / 2, f2]) * (1 + .007 * np.sin(2 * np.pi * 7 * t) + .004 * yavas(len(t), 30)); w = 2 * np.pi * np.cumsum(f) / S
        kay = sum(np.sin(w * k + .7 * k) / k ** .9 for k in range(1, 15)); kay = kay * (1 + .10 * np.sin(w * .5)) + .16 * beyaz(len(t)) * (.4 + .6 * u)
        x = np.zeros(len(t)); ag = np.sin(np.pi * np.clip(u * 1.02, 0, 1) ** .75) # ağız açılıp kapanır: mi-ya-uv
        F = [np.interp(u, [0, .30, .55, 1], v) for v in ([420, 980, 900, 480], [2500, 1900, 1500, 950], [3500, 3300, 3100, 2900])]
        for q, bw, g in zip(F, (150, 210, 330), (1., .75, .35)): # zamanla kayan tınlama: 6 ms'lik parçalar
            b = int(.006 * S); zi = np.zeros(2)
            y = np.empty(len(t))
            for i in range(0, len(t), b):
                r = np.exp(-np.pi * bw / S); th = 2 * np.pi * q[min(i + b // 2, len(q) - 1)] / S; y[i:i + b], zi = lfilter([(1 - r) * 2 * np.sin(th)], [1, -2 * r * np.cos(th), r * r], kay[i:i + b], zi=zi)
            x += g * y * 6
        zr = np.minimum(1, t / .035) * np.minimum(1, (sr - t) / .10) * (.35 + .65 * ag); x = np.r_[np.tanh(x * zr * .9), np.zeros(int(.35 * S))]; yaz(f'o_miyav{no}', yer(alt(x, 7000, 1), .18, .22, 4200), .50, .10)
def mir():
    n = int(6.4 * S); t = np.arange(n) / S; T = 1.6; u = (t % T) / T; ic = u < .47; g = np.where(ic, np.sin(np.pi * u / .47).clip(0) ** .5 * .75, np.sin(np.pi * (u - .47) / .53).clip(0) ** .5); f = np.where(ic, 27.5, 24.5) # nefes alıp verirken
    w = 2 * np.pi * np.cumsum(f) / S; v = np.exp(-((w % (2 * np.pi)) / 1.15) ** 2 * 2.2); x = g * v * (bant(beyaz(n), 60, 420, 1) + .30 * bant(beyaz(n), 420, 1500, 1)); donyaz('o_mir', don(x, 1), .5)
HEPSI = dict(miyav=miyav, mir=mir, marti=marti, vapur=vapur, dalga=dalga_, kanat=kanat, guguk=guguk, hava=hava, su=su, yaprak=yaprak, klima=klima, serce=serce, ebabil=ebabil, kumru=kumru, cekic=cekic, damla=damla, tente=tente, radyo=radyo)
if __name__ == '__main__':
    for k in sys.argv[1:] or HEPSI: HEPSI[k](); print(k, flush=True)
