# Bomba çözme sesleri: başlama (çanta ve kapak), eller, keskinin kesmesi, kablonun kopması. python ses_coz.py [ad ...]
import numpy as np, sys
from ses_silah import S, R, yaz, zaman, beyaz, bant, alt, ust, sonum, inen, tini, tik, surt, kumas, pat
def kes(no):
    """iki ağız birbirine geçer, tel kopar, kollar yaylanır"""
    t = zaman(.26); n = len(t); f = (2350, 2620, 2180)[no]; x = .30 * surt(t, .000, .030, 2500, 5200) + 1.0 * tik(t, .032, f, 1.0, 1.2) + .55 * tik(t, .036, f * 1.9, .8, .7) + .9 * bant(beyaz(n), 1500, 11000) * sonum(t - .032, .0028) + .5 * inen(t - .032, 420, 210, .010, .014) + .22 * tini(t, [(f * 1.27, .5, .05), (f * 2.12, .35, .035)], .034) + .20 * tik(t, .115, f * .8, .5, .5)
    yaz(f'coz_kes{no}', x, .62, .05)
def kopar(no):
    t = zaman(.30); n = len(t); g = surt(t, .0, .055, 900, 2600) * .5; b = .058; x = g + 1.1 * bant(beyaz(n), 900, 9000) * sonum(t - b, .004) + .8 * inen(t - b, (640, 560)[no], 220, .008, .016) + .35 * tini(t, [(1480, .5, .028), (2950, .4, .018)], b) + .30 * bant(beyaz(n), 500, 3000) * sonum(t - b - .012, .030)
    yaz(f'coz_kopar{no}', x, .60, .06)
def el(no):
    t = zaman(.30); n = len(t); z = np.exp(-((t - .10) / .055) ** 2) + .6 * np.exp(-((t - .20) / .035) ** 2); x = bant(beyaz(n), 500, 4200, 1) * z * .8 + .25 * tik(t, (.06, .09, .05)[no], 1500, .4, .6) + .18 * tik(t, .17, 2100, .4, .5); yaz(f'coz_el{no}', x, .30, .06)
def bas():
    """fermuar, kapağın açılması, iki kısa bip"""
    t = zaman(.95); n = len(t); d = np.zeros(n)
    for a in np.arange(.02, .24, .0085): d += tik(t, a, 2600 + 2400 * a, .16, .9, .5)
    x = d + .35 * surt(t, .02, .25, 1500, 4200) + .8 * tik(t, .36, 1250, .9) + .7 * inen(t - .36, 260, 140, .015, .030) + .5 * tik(t, .40, 1900, .5)
    for a in (.52, .66): u = t - a; x += .42 * np.sin(2 * np.pi * 2140 * u) * ((u > 0) & (u < .07)) * np.minimum(1, np.maximum(u, 0) / .003) * np.minimum(1, np.maximum(.07 - u, 0) / .006)
    yaz('coz_bas', x, .72, .10)
HEPSI = dict(kes=lambda: [kes(i) for i in range(3)], kopar=lambda: [kopar(i) for i in range(2)], el=lambda: [el(i) for i in range(3)], bas=bas)
if __name__ == '__main__':
    for k in sys.argv[1:] or HEPSI: HEPSI[k](); print(k)
