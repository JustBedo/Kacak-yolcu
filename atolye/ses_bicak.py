# Karambitin sesleri: hepsi hesapla üretilir (süzülmüş gürültü + sönen metal tınıları). Dönüş sesi, hareketteki dönüş hızından çıkar
import numpy as np, wave, sys
from scipy.signal import stft, istft, butter, sosfilt
from scipy.interpolate import PchipInterpolator
S = 44100; YER = '/home/user/yeni/oyun/ses/'; R = np.random.default_rng(11)
def yaz(ad, x, tepe=.8):
    x = np.asarray(x, float); n = min(len(x) // 3, 90); x[:n] *= np.linspace(0, 1, n); m = min(len(x) // 3, 700); x[-m:] *= np.linspace(1, 0, m) ** 2; x = x / max(1e-9, np.abs(x).max()) * tepe
    with wave.open(YER + ad + '.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((x * 32767).astype('<i2').tobytes())
    print(ad, round(len(x) / S, 2), 'sn', 'rms', round(float(np.sqrt((x ** 2).mean())), 3))
def ruzgar(sure, f, a, gen=.55, ust=.12):
    """f(t): orta frekans, a(t): şiddet; gen: oktav cinsinden genişlik; ust: tiz hava sesi"""
    n = int(sure * S); F, T, Z = stft(R.standard_normal(n + 2048), S, nperseg=1024, noverlap=768); t = np.clip(T, 0, sure); lf = np.log2(np.maximum(F, 20))[:, None]; g = np.exp(-((lf - np.log2(f(t))[None]) / gen) ** 2) + ust * np.exp(-((lf - np.log2(f(t) * 4.2)[None]) / .8) ** 2); _, x = istft(Z * g * a(t)[None], S, nperseg=1024, noverlap=768); return x[:n]
def tini(sure, L, bas=0.):
    """L: [(frekans, güç, sönme sn)]"""
    t = np.arange(int(sure * S)) / S - bas; x = np.zeros_like(t); m = t >= 0
    for f, g, s in L: x[m] += g * np.sin(2 * np.pi * f * t[m] * (1 + .0006 * np.sin(2 * np.pi * 7 * t[m])) + R.random() * 6.28) * np.exp(-t[m] / s)
    return x
def patla(sure, a, b, son, bas=0.):
    n = int(sure * S); x = sosfilt(butter(2, [a, b], 'band', fs=S, output='sos'), R.standard_normal(n)); t = np.arange(n) / S - bas; return x * np.where(t < 0, 0, np.exp(-np.maximum(t, 0) / son))
def topla(*L): n = max(map(len, L)); return sum(np.pad(x, (0, n - len(x))) for x in L)
def birimle(x): return x / max(1e-9, np.abs(x).max())
can = lambda c, w: (lambda t: np.exp(-((t - c) / w) ** 2))
def savur():
    for i, (s, c, f1) in enumerate([(.27, .105, 1500), (.25, .095, 1750), (.29, .115, 1350)]): yaz(f'k_savur{i}', ruzgar(s, lambda t: 420 + f1 * np.exp(-((t - c) / .06) ** 2), can(c, .048)), .62)
    yaz('k_savuragir', topla(ruzgar(.46, lambda t: 240 + 1050 * np.exp(-((t - .15) / .085) ** 2), can(.15, .075), .6), .35 * ruzgar(.46, lambda t: 150 + 0 * t, can(.17, .10), .5, 0)), .75)
def donusSesi(ad, donus, el, sure, tepe=.5, cinlama=True):
    """donus: hareketteki (zaman, tur) anahtarları; bıçak her turda kulağın yanından bir kez geçer"""
    D = np.array(donus, float); p = PchipInterpolator(D[:, 0], D[:, 1]); q = lambda t: p(np.clip(t, D[0, 0], D[-1, 0])); hiz = lambda t: np.abs(q(t + .004) - q(t - .004)) / .008
    x = ruzgar(sure, lambda t: 330 + 120 * hiz(t) + 170 * hiz(t) * (.5 + .5 * np.cos(2 * np.pi * (q(t) - .30))), lambda t: np.clip(hiz(t) / 4.5, 0, 1.2) ** 1.5 * (.22 + .78 * (.5 + .5 * np.cos(2 * np.pi * (q(t) - .30))) ** 2), .5, .10); x = birimle(x)
    if cinlama: # halka parmakta: hafif metal tıkırtısı
        t = np.arange(len(x)) / S; h = hiz(t); r = np.random.default_rng(3)
        for z in np.arange(D[0, 0], D[-1, 0], .052):
            if h[min(len(h) - 1, int(z * S))] > 1.0: k = r.uniform(.03, .085); f = r.uniform(.96, 1.05); y = tini(.12, [(3350 * f, k, .018), (5480 * f, k * .8, .013), (8120 * f, k * .5, .008)]); i = int((z + r.uniform(0, .02)) * S); m = min(len(y), len(x) - i); x[i:i + m] += y[:m]
    for z in el: y = kavra(); i = int(z * S); m = min(len(y), len(x) - i); x[i:i + m] += .85 * y[:m] if m > 0 else 0
    yaz(ad, x, tepe)
def kavra(): return birimle(topla(.9 * tini(.12, [(128, 1, .022), (210, .5, .015)]), .55 * patla(.12, 700, 2600, .016), .20 * tini(.16, [(2980, 1, .035), (5210, .7, .026), (7900, .4, .015)], .004)))
def carpma():
    for i, k in enumerate((1., 1.07, .94)):
        yaz(f'k_tas{i}', topla(.8 * patla(.30, 1500, 9000, .022), .5 * patla(.30, 2600, 7600, .07, .01), .55 * tini(.34, [(2630 * k, 1, .07), (4170 * k, .8, .055), (6790 * k, .6, .04), (9300 * k, .3, .025)]), .5 * tini(.2, [(190, 1, .018)])), .7)
        yaz(f'k_metal{i}', topla(.5 * patla(.5, 2000, 9000, .02), tini(.55, [(1870 * k, .8, .16), (3290 * k, 1, .13), (5130 * k, .8, .10), (7740 * k, .5, .06)]), .4 * tini(.2, [(260, 1, .02)])), .62)
        yaz(f'k_ahsap{i}', topla(tini(.22, [(178 * k, 1, .035), (322 * k, .8, .028), (545 * k, .5, .02)]), .7 * patla(.22, 300, 2200, .02), .18 * tini(.2, [(3100 * k, 1, .03), (5200 * k, .6, .02)])), .75)
        r = np.random.default_rng(20 + i); n = int(.26 * S); mod = np.interp(np.arange(n), np.linspace(0, n, 26), r.random(26)); yaz(f'k_et{i}', topla(1. * patla(.26, 140 * k, 700 * k, .045), .55 * patla(.26, 900, 3000, .06, .012) * mod, .35 * patla(.26, 4500, 9500, .018), .5 * tini(.2, [(96 * k, 1, .03)])), .8)
if __name__ == '__main__':
    savur(); carpma()
    # hareketlerdeki dönüş anahtarları (fp_bicak.py ile aynı)
    donusSesi('k_cek', [(0, -2.45), (.10, -2.08), (.46, -.28), (.57, -.04), (.64, 0)], [.615], .85, .62)
    donusSesi('k_don1', [(0, 0), (.20, .35), (.50, 1.50), (.80, 2.58), (1.04, 2.94), (1.18, 3.)], [1.245], 1.45, .5)
    donusSesi('k_don2', [(0, 0), (.16, .30), (.64, 1.74), (.80, 1.97), (.89, 2.)], [.855], 1.05, .5)
