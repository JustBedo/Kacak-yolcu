# Silah, şarjör, bomba ve patlama sesleri: hepsi hesapla üretilir.
# Atış = basınç dalgası + tiz çatlama + gövde + alçak vuruş + silahın içindeki parçalar + avlu ve sokaklardan dönen yankı
# Kendi atışım iki kanallı (<ad>0..2), başkalarınınki tek kanallı ve yankısı bol (<ad>u0..2). python ses_silah.py [ad ...]
import numpy as np, wave, sys
from scipy.signal import butter, sosfilt, stft, istft
S = 48000; YER = '/home/user/yeni/oyun/ses/'
R = np.random.default_rng(5)
def yaz(ad, x, tepe=.92, son=.03):
    x = np.atleast_2d(np.asarray(x, float)); n = x.shape[1]; m = min(n // 3, int(son * S)); x = x.copy(); x[:, -m:] *= np.linspace(1, 0, m) ** 2; x -= x.mean(1, keepdims=True) * 0; x *= tepe / max(1e-9, np.abs(x).max())
    with wave.open(YER + ad + '.wav', 'wb') as w: w.setnchannels(len(x)); w.setsampwidth(2); w.setframerate(S); w.writeframes((x.T * 32767).round().astype('<i2').tobytes())
    return x
def zaman(sure): return np.arange(int(sure * S)) / S
def beyaz(n): return R.standard_normal(n)
def bant(x, a, b, d=2): return sosfilt(butter(d, [a, min(b, S * .49)], 'band', fs=S, output='sos'), x)
def alt(x, f, d=2): return sosfilt(butter(d, f, 'low', fs=S, output='sos'), x)
def ust(x, f, d=2): return sosfilt(butter(d, f, 'high', fs=S, output='sos'), x)
def sonum(t, son, at=.0002): return np.where(t < 0, 0, np.minimum(1, np.maximum(t, 0) / at) * np.exp(-np.maximum(t, 0) / son))
def dalga(t, T, b=1.3): u = t / T; return np.where(t < 0, 0, (1 - u) * np.exp(-b * u)) # namlu basıncı: sert yükselir, emme evresiyle söner
def inen(t, f0, f1, k, son, at=.0015):
    f = f1 + (f0 - f1) * np.exp(-np.maximum(t, 0) / k); return np.sin(2 * np.pi * np.cumsum(np.where(t < 0, 0, f)) / S) * sonum(t, son, at)
def tini(t, L, bas=0.):
    """L: [(frekans, güç, sönme)]: metal parçanın tınıları"""
    u = t - bas; x = np.zeros_like(t)
    for f, g, s in L: x += g * np.sin(2 * np.pi * f * u + R.random() * 6.28) * sonum(u, s)
    return x
def tik(t, bas, f, g=1., sert=1., k=1.):
    """metal parçanın yerine vurması: kısa gürültü + uyumsuz tınılar"""
    f *= R.uniform(.97, 1.03); return g * (tini(t, [(f, .5, .011 * k), (f * 1.63, .42, .009 * k), (f * 2.41, .34, .007 * k), (f * 3.77, .24, .005 * k), (f * 5.2, .16, .0035 * k)], bas) + sert * .55 * bant(beyaz(len(t)), 1800, 12000) * sonum(t - bas, .0022) + .5 * np.sin(2 * np.pi * f * .21 * (t - bas)) * sonum(t - bas, .010))
def surt(t, a, b, f0, f1, g=1.):
    """parçaların birbirinde kayması: a..b arası süpürülen gürültü"""
    u = np.clip((t - a) / (b - a), 0, 1); m = np.sin(np.pi * u) ** .6 * ((t >= a) & (t <= b)); n = beyaz(len(t)); lo, hi = bant(n, f0, f0 * 2.4), bant(n, f1, f1 * 2.4); return g * m * ((1 - u) * lo + u * hi) * (1 + .35 * np.sin(2 * np.pi * 190 * t))
def yanki(n, son, f0=5200, gec=.012, kan=2):
    """havada ve taş duvarlarda dağılan kuyruk: tizler önce söner. son: pes seslerin sönmesi (sn)"""
    C = []
    for _ in range(kan):
        F, T, Z = stft(beyaz(n + 1024), S, nperseg=512, noverlap=384); f = np.maximum(F, 30)[:, None]; tau = son / (1 + (f / 900) ** .85); E = np.exp(-np.maximum(T - gec, 0)[None] / tau) * (1 - np.exp(-np.maximum(T, 0) / gec))[None]; A = (f / 140) ** .35 / (1 + (f / 620) ** 1.15) / (1 + (f / f0) ** 3); C.append(istft(Z * E * A, S, nperseg=512, noverlap=384)[1][:n])
    x = np.array(C); return x / np.abs(x).max()
YANSI = [(.0145, .50, 5200), (.0235, .40, 4300), (.036, .36, 3600), (.053, .30, 2900), (.074, .27, 2300), (.101, .21, 1800), (.139, .16, 1400), (.188, .12, 1100)]
def yansima(x, g, kan=2):
    """yakın duvarlardan tek tek dönen sesler"""
    n = len(x); C = np.zeros((kan, n))
    for i, (d, k, f) in enumerate(YANSI):
        for c in range(kan): j = int((d * R.uniform(.92, 1.10)) * S); y = alt(x, f, 1); C[c, j:] += g * k * R.choice([1, -1]) * R.uniform(.6, 1.) * y[:n - j]
    return C
BANT = [(25, 120), (120, 400), (400, 1200), (1200, 4000), (4000, 15000)]
def denge(x, hedef, sure=.030):
    """ilk anların bant güçlerini (dB) hedefe getirir: pes, dolgun, orta, parlak, tiz"""
    n = int(sure * S); X = np.abs(np.fft.rfft(x[:n])) ** 2; f = np.fft.rfftfreq(n, 1 / S); E = np.array([X[(f >= a) & (f < b)].sum() for a, b in BANT]); d = 10 * np.log10(E / E.sum() + 1e-9); g = np.clip(np.array(hedef) - d, -22, 14); m = [np.sqrt(a * b) for a, b in BANT]
    F = np.fft.rfftfreq(len(x), 1 / S); return np.fft.irfft(np.fft.rfft(x) * 10 ** (np.interp(np.log(np.maximum(F, 10)), np.log(m), g) / 20), len(x))
def atis(ad, sure, T, cat, govde, vurus, parca, kuyruk, renk, doy=1.9, tepe=.94, tekrar=3, uzak=True):
    """T: basınç süresi (ms). cat: (güç, sönme, alt, üst). govde: [(güç, sönme, alt, üst)]. vurus: (güç, f0, f1, sönme).
    parca: [(an, frekans, güç)]. kuyruk: (güç, sönme, tek yansıma gücü)"""
    for no in range(tekrar):
        t = zaman(sure); n = len(t); b = .0006; u = t - b; w = R.uniform(.95, 1.05); q = dalga(u, T * .001 * w)
        x = 1.35 * alt(q, 9000, 1) + .6 * alt(dalga(u - .0011 * w, T * .0016), 2600, 1); g, s, a1, a2 = cat; x += g * bant(beyaz(n), a1, a2) * sonum(u, s * w)
        for g, s, a1, a2 in govde: x += g * R.uniform(.92, 1.08) * bant(beyaz(n), a1, a2) * sonum(u, s * R.uniform(.95, 1.05), .0006)
        g, f0, f1, s = vurus; x += g * inen(u, f0 * w, f1, .018, s); x = denge(x, renk); x /= np.abs(x).max(); k0 = x.copy(); m = np.zeros(n)
        for an, f, g in parca: m += tik(t, b + an * R.uniform(.94, 1.06), f, g)
        g, s, y = kuyruk; x = denge(np.tanh(x * doy) / np.tanh(doy), renk); x /= np.abs(x).max(); D = yansima(k0 / np.abs(k0).max(), y); K = yanki(n, s) * g * (1 - np.exp(-np.maximum(u, 0) / .010)); Z = x[None] + m[None] + D + K; Z = np.tanh(Z * 1.15) / np.tanh(1.15)
        yaz(f'{ad}{no}', Z, tepe, .12)
        if uzak: q = .72 * alt(x, 7000, 1) + .5 * m + 1.25 * D.mean(0) + 1.7 * yanki(n, s * 1.25, 4200, .016, 1)[0] * g; yaz(f'{ad}u{no}', np.tanh(q * 1.2), tepe, .12)
    print(ad, sure, 'sn', flush=True)
def basit(ad, sure, f, tepe=.6, tekrar=1):
    for no in range(tekrar): t = zaman(sure); yaz(ad + (str(no) if tekrar > 1 else ''), f(t), tepe, .02)
    print(ad, end=' ', flush=True)
kumas = lambda t, a, b, g=1.: g * bant(beyaz(len(t)), 700, 5200) * np.where((t > a) & (t < b), np.sin(np.pi * np.clip((t - a) / (b - a), 0, 1)) ** 2, 0) * (.6 + .4 * np.interp(t, np.linspace(0, t[-1], 30), R.random(30)))
pat = lambda t, bas, f, g, s=.018: g * (inen(t - bas, f * 1.6, f, .008, s) + .5 * bant(beyaz(len(t)), 250, 1900) * sonum(t - bas, s * .7)) # etli, tok vuruş
def tus(f):
    return lambda t: (np.sin(2 * np.pi * f * t) + .30 * np.sin(2 * np.pi * f * 2 * t) + .22 * np.sin(2 * np.pi * f * 3 * t)) * np.where(t < .072, np.minimum(1, t / .002), np.exp(-(t - .072) / .006)) * .8 + .25 * tik(t, .0, 2100, 1, 1.2) + .3 * pat(t, 0, 240, 1, .008)
def patlama(ad, sure, guc, tepe=.97):
    """guc 1: el bombası, 2.2: kurulan bomba"""
    t = zaman(sure); n = len(t); u = t - .001; k = guc ** .6; x = 1.6 * dalga(u, .0022 * k) + 1.1 * alt(dalga(u - .004, .010 * k), 900, 1) + 1.0 * bant(beyaz(n), 1200, 14000) * sonum(u, .010 * k) + 2.2 * bant(beyaz(n), 90, 900) * sonum(u, .085 * k, .002) + 1.7 * inen(u, 120 / k, 31 / guc ** .3, .06 * k, .26 * k, .003)
    x = denge(np.tanh(denge(x / np.abs(x).max(), (-5, -4, -7, -10, -12), .12) * 2.6), (-4, -4.5, -7, -11, -14), .12); x /= np.abs(x).max(); D = yansima(x, .55); K = yanki(n, .62 * k, 3600, .03); C = np.array([K[0], K[1]]) * (1.1 + .25 * guc) * (1 - np.exp(-np.maximum(u, 0) / .03)); m = np.zeros(n)
    for _ in range(int(70 * guc)): b = .25 + R.gamma(2., .28 * k); f = R.uniform(500, 3800); g = R.uniform(.01, .075) * np.exp(-b / (1.1 * k)); i = int(b * S); l = min(n - i, 2400); m[i:i + l] += tini(t[:l], [(f, g, .008), (f * 1.7, g * .6, .005)]) + g * .8 * bant(beyaz(2400), 400, 5000)[:l] * sonum(t[:l], .010) if l > 200 else 0 # düşen taş, moloz
    if guc > 1.5: C += .55 * np.array([alt(beyaz(n), 95), alt(beyaz(n), 95)]) / .06 * .12 * np.exp(-np.maximum(t - .1, 0) / 1.5) * np.minimum(1, t / .15)
    Z = np.tanh((x[None] + D + C + m[None]) * 1.1); yaz(ad, Z.mean(0) if ad != 'bomba' else Z, tepe, .5); print(ad, flush=True)
SES = {
    # atışlar: ayar.json'daki "ses" adları
    'kurt': lambda: atis('kurt', 1.2, 1.05, (1.05, .0060, 1900, 13000), [(1.55, .028, 260, 1500), (.85, .046, 120, 620), (.65, .017, 1400, 5200)], (1.35, 175, 52, .050), [(.036, 1450, .11), (.071, 1150, .14)], (.13, .36, .20), (-8, -4.5, -5, -6.5, -9), 2.6),
    'pars': lambda: atis('pars', 1.1, .80, (1.15, .0052, 2300, 14500), [(1.45, .024, 320, 1800), (.70, .040, 150, 700), (.75, .014, 1700, 6200)], (1.05, 195, 62, .042), [(.030, 1750, .12), (.062, 1380, .15)], (.12, .34, .22), (-10, -5.2, -4.6, -5.6, -7.8), 2.5),
    'kartal': lambda: atis('kartal', 1.9, 1.95, (1.30, .0085, 1400, 12500), [(1.90, .046, 160, 1100), (1.25, .078, 80, 430), (.65, .026, 1100, 4200)], (1.95, 138, 36, .085), [(.030, 1050, .10)], (.23, .58, .30), (-5, -3.8, -6, -8, -10), 3.1, .98),
    'akrep': lambda: atis('akrep', .85, .54, (1.0, .0040, 2400, 14000), [(1.30, .017, 450, 2200), (.55, .028, 200, 850)], (.70, 240, 88, .026), [(.024, 1950, .20), (.050, 1550, .22)], (.085, .27, .16), (-15, -6.2, -3.9, -5.4, -7.8), 2.1, .84),
    'kirpi': lambda: atis('kirpi', 1.5, 1.70, (1.15, .0095, 1100, 9500), [(1.95, .042, 170, 1000), (1.15, .066, 80, 420), (.5, .020, 1100, 4000)], (1.80, 145, 40, .070), [(.040, 820, .10)], (.17, .44, .24), (-5.6, -3.6, -5.4, -8.6, -11.5), 2.9, .96),
    'ari': lambda: atis('ari', .85, .52, (.95, .0042, 2100, 13000), [(1.35, .018, 400, 2000), (.60, .030, 180, 800)], (.80, 225, 80, .028), [(.026, 1500, .24), (.056, 1120, .26)], (.085, .27, .16), (-14, -5.6, -3.9, -5.8, -8.4), 2.2, .84),
    'esek': lambda: atis('esek', .80, .48, (1.05, .0036, 2700, 15000), [(1.20, .015, 520, 2500), (.45, .025, 230, 900)], (.60, 255, 96, .024), [(.021, 2250, .17), (.045, 1800, .19)], (.080, .25, .15), (-16, -6.8, -4.0, -5.0, -7.2), 2.0, .82),
    'sirtlan': lambda: atis('sirtlan', 1.15, .86, (1.20, .0055, 2200, 14000), [(1.45, .025, 300, 1700), (.78, .042, 140, 680), (.72, .015, 1600, 5800)], (1.15, 188, 58, .044), [(.033, 1550, .12), (.067, 1220, .15)], (.125, .35, .21), (-9, -4.8, -4.8, -6, -8.2), 2.5),
    'vasak': lambda: atis('vasak', .70, .55, (.22, .0110, 1300, 7000), [(1.05, .0165, 280, 1700), (.48, .034, 130, 560)], (.62, 150, 72, .030), [(.022, 1650, .26), (.050, 1280, .30)], (.045, .22, .07), (-12, -4.4, -3.8, -7.4, -12), 1.5, .66),
    'atmaca': lambda: atis('atmaca', 1.5, 1.35, (1.30, .0068, 1700, 13500), [(1.70, .034, 210, 1300), (.95, .056, 100, 500), (.70, .021, 1300, 4800)], (1.55, 158, 45, .062), [(.030, 1250, .09)], (.19, .48, .27), (-7, -4.2, -5.4, -7.2, -9.2), 2.8, .96),
    'fil': lambda: atis('fil', 1.2, 1.10, (1.10, .0062, 1800, 12500), [(1.70, .030, 230, 1400), (.98, .050, 105, 560), (.62, .018, 1300, 4800)], (1.50, 165, 48, .054), [(.030, 980, .20), (.060, 760, .22), (.078, 2300, .07)], (.14, .38, .21), (-6.8, -4.1, -5.2, -7, -9.6), 2.8, .95),
    'serce': lambda: atis('serce', .9, .62, (1.0, .0042, 2300, 14000), [(1.25, .018, 420, 2100), (.55, .030, 190, 800)], (.75, 230, 82, .030), [(.021, 2150, .15), (.044, 1750, .17)], (.085, .28, .16), (-15, -6, -4, -5.5, -7.5), 2.2, .88),
    'kumru': lambda: atis('kumru', .55, .40, (.16, .0100, 1500, 6500), [(.95, .0125, 330, 1900), (.35, .026, 150, 600)], (.42, 170, 88, .022), [(.017, 1950, .30), (.040, 1600, .38)], (.03, .18, .05), (-15, -5, -3.5, -7, -12), 1.3, .60),
    'sahin': lambda: atis('sahin', 1.5, 1.55, (1.25, .0072, 1500, 12000), [(1.75, .038, 190, 1250), (1.05, .062, 90, 480), (.6, .022, 1200, 4600)], (1.75, 150, 41, .070), [(.034, 1250, .12), (.068, 980, .14)], (.19, .46, .26), (-6, -4, -6, -8, -10), 2.9, .97),
    # tüfek: şarjör, sürgü, el
    's_el': lambda: basit('s_el', .16, lambda t: kumas(t, 0, .11, .35) + pat(t, .035, 190, .55, .012) + tik(t, .037, 1400, .10, .5), .32),
    's_cikar': lambda: basit('s_cikar', .42, lambda t: tik(t, .012, 1250, .8) + surt(t, .035, .19, 900, 2400, .55) + tik(t, .175, 760, .45, .5, 1.4) + kumas(t, .16, .38, .15), .55),
    's_tak': lambda: basit('s_tak', .30, lambda t: surt(t, 0, .085, 1100, 2100, .45) + tik(t, .012, 900, .30, .6) + tik(t, .092, 1050, .9, 1, 1.3) + pat(t, .092, 180, .7, .02), .62),
    's_otur': lambda: basit('s_otur', .26, lambda t: pat(t, .004, 165, 1.1, .022) + tik(t, .012, 1500, .75) + tik(t, .020, 2300, .35), .68),
    's_cekme': lambda: basit('s_cekme', .46, lambda t: tik(t, .004, 1700, .35, .8) + surt(t, .01, .095, 1200, 2900, .55) + tik(t, .100, 980, .85, 1, 1.3) + surt(t, .135, .185, 2600, 1300, .45) + tik(t, .190, 860, 1.15, 1.2, 1.6) + pat(t, .190, 210, .7, .018), .72),
    's_birak': lambda: basit('s_birak', .30, lambda t: pat(t, .003, 240, .55, .012) + tik(t, .005, 1500, .45, .8) + surt(t, .008, .040, 2400, 1300, .40) + tik(t, .043, 880, 1.2, 1.2, 1.5) + pat(t, .043, 205, .75, .018), .72),
    # sürgü kolu, pompa, tek fişek, dürbün
    # şeritli makineli: kapak ve mermi şeridi
    's_kapakac': lambda: basit('s_kapakac', .46, lambda t: tik(t, .004, 1350, .75, .9) + surt(t, .03, .24, 700, 1500, .40) + tik(t, .30, 620, .85, .8, 1.8) + pat(t, .30, 150, .5, .025), .60),
    's_kapakvur': lambda: basit('s_kapakvur', .42, lambda t: pat(t, .006, 135, 1.3, .030) + tik(t, .008, 560, 1.25, 1.2, 1.9) + tik(t, .030, 1450, .55, .8) + tik(t, .052, 2100, .22), .78),
    's_serit': lambda: basit('s_serit', .44, lambda t: sum(tik(t, .012 + i * .034 + .010 * np.sin(i * 2.1), 2300 + 260 * np.sin(i * 1.7), .34 + .12 * np.cos(i), .5, .7) for i in range(10)) + kumas(t, 0, .36, .12), .46),
    's_surgu1': lambda: basit('s_surgu1', .34, lambda t: tik(t, .004, 1500, .55, .9) + surt(t, .015, .060, 1500, 2600, .30) + surt(t, .070, .165, 1100, 2700, .55) + tik(t, .172, 940, .95, 1.1, 1.4) + pat(t, .172, 210, .4, .014), .66),
    's_surgu2': lambda: basit('s_surgu2', .36, lambda t: surt(t, .0, .105, 2500, 1200, .50) + tik(t, .108, 1050, .60, .9, 1.2) + surt(t, .125, .175, 2000, 1400, .28) + tik(t, .185, 1250, 1.05, 1.1, 1.4) + pat(t, .185, 190, .65, .016), .70),
    's_pompa1': lambda: basit('s_pompa1', .26, lambda t: tik(t, .003, 1200, .35, .8) + surt(t, .005, .118, 700, 2100, .80) + tik(t, .120, 740, 1.15, 1.2, 1.6) + pat(t, .120, 180, .8, .020), .74),
    's_pompa2': lambda: basit('s_pompa2', .28, lambda t: surt(t, .0, .112, 2100, 800, .75) + tik(t, .116, 860, 1.25, 1.2, 1.7) + pat(t, .116, 165, .95, .022) + tik(t, .136, 1500, .35), .78),
    's_fisek1': lambda: basit('s_fisek1', .12, lambda t: tik(t, .004, 1700, .5, .6) + kumas(t, 0, .06, .15), .30),
    's_fisek': lambda: basit('s_fisek', .22, lambda t: surt(t, .0, .045, 900, 1700, .55) + tik(t, .050, 1150, .9, .9, 1.2) + pat(t, .050, 230, .7, .013) + tik(t, .078, 1900, .28), .58),
    'durbun': lambda: basit('durbun', .10, lambda t: tik(t, .002, 2300, .5, .5, .7) + surt(t, .004, .045, 2600, 3800, .22) + tik(t, .046, 1900, .3, .3, .6), .30),
    # tabanca
    't_el': lambda: basit('t_el', .15, lambda t: kumas(t, 0, .10, .32) + pat(t, .03, 230, .45, .010) + tik(t, .032, 2100, .10, .4), .28),
    't_cikar': lambda: basit('t_cikar', .32, lambda t: tik(t, .006, 2350, .7, 1, .8) + surt(t, .02, .115, 1900, 3600, .55) + kumas(t, .12, .28, .12), .45),
    't_tak': lambda: basit('t_tak', .24, lambda t: surt(t, 0, .070, 1700, 3000, .45) + tik(t, .074, 1700, .6, .8), .46),
    't_otur': lambda: basit('t_otur', .22, lambda t: pat(t, .003, 215, 1.0, .015) + tik(t, .009, 2050, .85, 1, .9), .60),
    't_birak': lambda: basit('t_birak', .24, lambda t: tik(t, .003, 2600, .35, .6, .7) + surt(t, .006, .034, 2600, 4200, .35) + tik(t, .036, 1650, 1.1, 1.2, 1.2) + pat(t, .036, 260, .45, .010), .62),
    't_cekme': lambda: basit('t_cekme', .40, lambda t: surt(t, .0, .080, 1900, 3600, .55) + tik(t, .084, 1850, .65, .9) + surt(t, .120, .152, 3400, 2300, .4) + tik(t, .156, 1600, 1.1, 1.2, 1.2) + pat(t, .156, 260, .45, .010), .62),
    'cek': lambda: basit('cek', .34, lambda t: kumas(t, 0, .17, .5) + tik(t, .10, 1500, .26, .7) + pat(t, .165, 190, .45, .012) + tik(t, .175, 1150, .22, .6), .38),
    # bomba: tuşlar, onay, anahtar, yere koyma
    'c4_tus': lambda: [basit(f'c4_tus{i + 1}', .13, tus(f), .42) for i, f in enumerate((1318.5, 1568., 1760., 1174.7, 1046.5, 1975.5, 1396.9))],
    'c4_onay': lambda: basit('c4_onay', .42, lambda t: sum(np.where((t >= a) & (t < a + .085), np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t), 0) * np.minimum(1, np.maximum(0, (a + .085 - t)) / .006) * np.minimum(1, np.maximum(0, t - a) / .003) for a, f in ((.0, 1760), (.115, 1760), (.23, 2349))), .46),
    'c4_anahtar': lambda: basit('c4_anahtar', .22, lambda t: tik(t, .004, 1900, .55, 1, .8) + tik(t, .034, 1250, 1., 1.1, 1.1), .58),
    'c4_el': lambda: basit('c4_el', .22, lambda t: kumas(t, 0, .16, .5) + tik(t, .05, 1350, .22, .5, 1.6) + pat(t, .05, 170, .4, .014), .34),
    'c4_al': lambda: basit('c4_al', .46, lambda t: kumas(t, 0, .24, .6) + tik(t, .19, 900, .35, .6, 2.) + pat(t, .19, 130, .6, .025) + tik(t, .29, 1500, .12, .5), .42),
    'c4_koy': lambda: basit('c4_koy', .40, lambda t: pat(t, .004, 96, 1.2, .040) + tik(t, .006, 640, .55, .8, 2.4) + tik(t, .055, 820, .30, .6, 2.) + surt(t, .01, .09, 500, 900, .30), .66),
    # patlamalar
    'patla': lambda: patlama('patla', 2.6, 1.), 'bomba': lambda: patlama('bomba', 6., 2.4)}
if __name__ == '__main__':
    for a in (sys.argv[1:] or SES): SES[a]()
