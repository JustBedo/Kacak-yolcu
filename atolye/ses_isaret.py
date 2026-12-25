# Takım işaretinin sesleri: yer için iki yumuşak ses, rakip için üç kısa uyarı. python ses_isaret.py
import numpy as np
from ses_silah import yaz, zaman
def ton(t, a, f, sure, k2=.25, k3=.08):
    u = t - a; z = np.minimum(1, np.maximum(u, 0) / .004) * np.exp(-np.maximum(u, 0) / sure) * (u > 0); w = 2 * np.pi * f * u
    return z * (np.sin(w) + k2 * np.sin(2.0 * w) + k3 * np.sin(3.01 * w))
def yer():
    t = zaman(.42); yaz('isaret', ton(t, .0, 1046, .060) * .8 + ton(t, .075, 1568, .095), .42, .08)
def rakip():
    t = zaman(.46); x = sum(ton(t, a, f, .038, .55, .30) for a, f in ((.0, 988), (.085, 988), (.17, 1318))); yaz('isaret2', x, .48, .08)
if __name__ == '__main__': yer(); rakip()
