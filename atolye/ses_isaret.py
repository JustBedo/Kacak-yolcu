# Takım işaretinin sesleri: yer için iki yumuşak ses, rakip için üç kısa uyarı; telsiz: mandal, cızırtı, kapanış. python ses_isaret.py
import numpy as np
from ses_silah import yaz, zaman
def ton(t, a, f, sure, k2=.25, k3=.08):
    u = t - a; z = np.minimum(1, np.maximum(u, 0) / .004) * np.exp(-np.maximum(u, 0) / sure) * (u > 0); w = 2 * np.pi * f * u
    return z * (np.sin(w) + k2 * np.sin(2.0 * w) + k3 * np.sin(3.01 * w))
def yer():
    t = zaman(.42); yaz('isaret', ton(t, .0, 1046, .060) * .8 + ton(t, .075, 1568, .095), .42, .08)
def rakip():
    t = zaman(.46); x = sum(ton(t, a, f, .038, .55, .30) for a, f in ((.0, 988), (.085, 988), (.17, 1318))); yaz('isaret2', x, .48, .08)
def telsiz():
    t = zaman(.34); r = np.random.default_rng(5); n = r.standard_normal(len(t)); F = np.fft.rfft(n); f = np.fft.rfftfreq(len(t), t[1]); F *= np.exp(-((np.log(np.maximum(f, 1) / 1900)) / .42) ** 2); c = np.fft.irfft(F, len(t)); c /= np.abs(c).max()
    mandal = lambda a, g: g * np.exp(-np.maximum(t - a, 0) / .0022) * (t > a) * np.sin(2 * np.pi * 2300 * (t - a)); z = np.clip((t - .012) / .006, 0, 1) * np.clip((.20 - t) / .012, 0, 1); x = mandal(.004, .8) + c * z * (.30 + .16 * np.sin(2 * np.pi * 27 * t)) + ton(t, .045, 1240, .035, .1, .3) * .35 + ton(t, .105, 1660, .045, .1, .3) * .35 + mandal(.215, .55) + c * np.exp(-np.maximum(t - .215, 0) / .018) * (t > .215) * .25
    yaz('telsiz', np.tanh(x * 1.6) / 1.6, .42, .06)
if __name__ == '__main__': yer(); rakip(); telsiz()
