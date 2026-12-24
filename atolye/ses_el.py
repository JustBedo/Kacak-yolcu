# El bombalarının sesleri: pim, çakmak, atış, sekme, patlama, flaş, sis, cam şişe, yangın, sönme, kulak çınlaması. python ses_el.py [ad ...]
import numpy as np, sys
from ses_silah import S, R, yaz, zaman, beyaz, bant, alt, ust, sonum, dalga, inen, tini, tik, surt, yanki, yansima, denge, kumas, pat, basit
def sac(t, bas, sure, ses, us=1.0): # rastgele aralıklı küçük olaylar: çıtırtı, cam kırığı
    x = np.zeros_like(t); b = bas
    while b < min(sure, t[-1]):
        i = int(b * S); u = t[:len(t) - i][:int(.12 * S)]; x[i:i + len(u)] += ses(u, (b - bas) / (sure - bas)); b += R.exponential(us)
    return x
def yumusak(t, a, b, c): return np.clip((t - a) / max(1e-4, b - a), 0, 1) ** 1.5 * np.exp(-np.maximum(t - b, 0) / c) # a'da başlar, b'de tepe, c ile söner
def dalgali(n, hiz, k): a = np.interp(np.arange(n) / S, np.arange(0, n / S + 1, 1 / hiz), 1 + k * R.standard_normal(int((n / S + 1) * hiz) + 1)[:len(np.arange(0, n / S + 1, 1 / hiz))]); return np.clip(a, .15, 2.2)
def halka(t, b, g=1.): return tini(t, [(4150 * R.uniform(.98, 1.02), .5 * g, .075), (6730, .34 * g, .055), (9120, .22 * g, .035), (2560, .20 * g, .045)], b) # ince çelik halka çınlaması
citir = lambda u, k: R.uniform(.1, 1) ** 2.2 * (bant(beyaz(len(u)), 900, 9000) * sonum(u, R.uniform(.0012, .005)) + .5 * inen(u, R.uniform(500, 1400), 300, .004, .004)) # odun, bez çıtırtısı
def sekme(no):
    t = zaman(.34); f = (1180, 1040, 1290, 960)[no]; k = R.uniform(.9, 1.1)
    x = tini(t, [(f, .55, .030 * k), (f * 1.52, .50, .024 * k), (f * 2.33, .40, .017 * k), (f * 3.21, .26, .011), (f * 4.70, .15, .007)], .002) + .55 * bant(beyaz(len(t)), 900, 9000) * sonum(t - .002, .0035) + .8 * inen(t - .002, 330, 170, .010, .016) + .25 * halka(t, .004, .5) + .35 * tik(t, .045 + .02 * R.random(), f * 1.25, .5)
    yaz(f'e_sek{no}', x, .62, .05)
def patla(ad, sure, tepe=.98):
    t = zaman(sure); n = len(t); u = t - .001; x = 1.9 * dalga(u, .0019) + 1.15 * alt(dalga(u - .0035, .0092), 950, 1) + 1.15 * bant(beyaz(n), 1400, 15000) * sonum(u, .0085) + 2.4 * bant(beyaz(n), 90, 950) * sonum(u, .070, .0015) + 1.5 * inen(u, 120, 34, .045, .17)
    x = denge(np.tanh(denge(x / np.abs(x).max(), (-5, -4, -6, -8.5, -11), .12) * 2.7), (-4, -4.5, -6.5, -9.5, -12.5), .12); x /= np.abs(x).max(); D = yansima(x, .62); K = yanki(n, .58, 3800, .028) * 1.25 * (1 - np.exp(-np.maximum(u, 0) / .02)); m = sac(t, .22, 1.7, lambda q, k: (1 - k) ** 2 * R.uniform(.02, .10) * (tini(q, [(R.uniform(700, 4200), 1, .007)]) + .8 * bant(beyaz(len(q)), 900, 7000) * sonum(q, .004)), .022)
    yaz(ad, np.tanh((x[None] + D + K + m[None]) * 1.15).mean(0), tepe, .4)
def uzak(ad):
    t = zaman(3.4); n = len(t); x = 1.4 * inen(t - .002, 78, 33, .08, .34, .006) + 1.1 * alt(beyaz(n), 210) * 6 * sonum(t - .002, .30, .012) + .5 * bant(beyaz(n), 200, 900) * sonum(t - .004, .12, .008); x /= np.abs(x).max(); yaz(ad, np.tanh((x[None] + yansima(x, .7) + yanki(n, 1.0, 1300, .07) * .9 * (1 - np.exp(-t / .05))) * 1.2).mean(0), .9, .7)
def flas():
    for no in range(2):
        t = zaman(1.9); n = len(t); u = t - .001; x = 2.1 * dalga(u, .00115) + 1.5 * bant(beyaz(n), 2400, 16000) * sonum(u, .0095) + 1.35 * bant(beyaz(n), 350, 2400) * sonum(u, .026) + .75 * inen(u, 210, 62, .02, .055); x = denge(np.tanh(denge(x / np.abs(x).max(), (-12, -7, -5.5, -5, -6)) * 2.9), (-12, -7, -5.5, -5, -6)); x /= np.abs(x).max()
        yaz(f'e_flas{no}', np.tanh((x[None] + yansima(x, .7) + yanki(n, .44, 6500, .016) * .75 * (1 - np.exp(-np.maximum(u, 0) / .010))) * 1.1).mean(0), .97, .3)
def sis():
    t = zaman(3.6); n = len(t); h = bant(beyaz(n), 1500, 9500, 1) * .55 + bant(beyaz(n), 350, 1500, 1) * .75; e = yumusak(t, .012, .10, 1.05) * dalgali(n, 22, .13); x = 1.1 * pat(t, .002, 150, 1.6, .030) + .8 * tik(t, .003, 1450, .8) + .9 * dalga(t - .002, .0035) + .72 * h * e / .35 * .5
    yaz('e_sis', x, .74, .8)
def cam():
    t = zaman(1.15); n = len(t); kir = lambda q, k: (1 - .75 * k) * R.uniform(.12, 1) ** 1.5 * (tini(q, [(R.uniform(2300, 5200), .6, R.uniform(.010, .045)), (R.uniform(5200, 11000), .45, R.uniform(.006, .026))]) + .4 * bant(beyaz(len(q)), 3000, 15000) * sonum(q, .003))
    x = 1.2 * bant(beyaz(n), 1800, 15000) * sonum(t - .002, .016) + .8 * pat(t, .002, 260, 1.2, .014) + 1.1 * sac(t, .003, .16, kir, .0045) + .55 * sac(t, .12, .85, kir, .030); yaz('e_cam', x, .82, .1)
def alevlen(ad, sure, guc, vur, pes=25, cit=.16):
    t = zaman(sure); n = len(t); a = alt(beyaz(n), 420, 1) * 3 * yumusak(t, .0, .11, .30 * guc) * dalgali(n, 28, .16) + bant(beyaz(n), 400, 2600, 1) * yumusak(t, .02, .16, .24 * guc) * dalgali(n, 40, .22) * .9; x = a / np.abs(a).max() + .55 * inen(t - .01, 96, 44, .10, .22 * guc, .03) + cit * sac(t, .12, sure, citir, .018)
    yaz(ad, ust(x + vur(t), pes), .86, .25)
def yan():
    sure = 5.0; k = .6; t = zaman(sure + k); n = len(t); x = alt(beyaz(n), 330, 1) * 2.4 * dalgali(n, 9, .24) + bant(beyaz(n), 300, 1700, 1) * .75 * dalgali(n, 15, .30) + bant(beyaz(n), 1700, 6500, 1) * .16 * dalgali(n, 20, .3); x = x / np.abs(x).max() + 1.15 * sac(t, 0, sure + k, citir, .036); m = int(k * S); g = np.linspace(0, 1, m); y = x[:-m].copy(); y[:m] = x[:m] * np.sqrt(g) + x[-m:] * np.sqrt(1 - g) # sonu başına karışır: döngü dikişsiz
    import wave; from ses_silah import YER; y *= .80 / np.abs(y).max(); w = wave.open(YER + 'e_yan.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((y * 32767).round().astype('<i2').tobytes()); w.close()
def cinla():
    t = zaman(5.2); e = np.minimum(1, t / .05) * np.exp(-t / 1.55); x = (np.sin(2 * np.pi * 4310 * t) + .55 * np.sin(2 * np.pi * 5720 * t + 1) + .35 * np.sin(2 * np.pi * 3190 * t + 2)) * (1 + .08 * np.sin(2 * np.pi * 5.1 * t)) * e; yaz('e_cinla', np.array([x, x * (1 + .1 * np.sin(2 * np.pi * .9 * t))]), .30, 1.0)
SES = {
    'e_cek': lambda: basit('e_cek', .40, lambda t: kumas(t, 0, .20, .55) + tik(t, .055, 1900, .20, .7) + pat(t, .17, 170, .55, .014) + tik(t, .175, 1250, .30, .5, 1.3) + .10 * halka(t, .19, .6), .40),
    'e_pim': lambda: basit('e_pim', .52, lambda t: tik(t, .006, 2900, .45, .8, .8) + surt(t, .012, .070, 2600, 5200, .42) + tik(t, .074, 2350, .70, 1.0, 1.0) + .85 * halka(t, .076) + .30 * halka(t, .150, .8) + kumas(t, .05, .20, .12), .56),
    'e_cakmak': lambda: basit('e_cakmak', .30, lambda t: tik(t, .004, 2750, .75, .9, 1.5) + .35 * halka(t, .005, .7) + surt(t, .070, .108, 3000, 5600, .85) + .5 * bant(beyaz(len(t)), 2500, 12000) * sonum(t - .072, .012) + tik(t, .108, 3300, .25, .5, .6), .46),
    'e_yak': lambda: alevlen('e_yak', .95, .55, lambda t: 0, 170, .45),
    'e_el': lambda: basit('e_el', .18, lambda t: kumas(t, 0, .12, .40) + pat(t, .035, 185, .60, .013) + tik(t, .037, 1250, .16, .4, 1.4), .32),
    'e_savur': lambda: basit('e_savur', .42, lambda t: (bant(beyaz(len(t)), 260, 900) * .9 + bant(beyaz(len(t)), 900, 3200) * .55) * np.exp(-((t - .13) / .055) ** 2) + kumas(t, .0, .24, .40), .46),
    'e_sek': lambda: [sekme(i) for i in range(4)],
    'e_he': lambda: [patla('e_he%d' % i, 2.8) for i in range(2)], 'e_heu': lambda: uzak('e_heu'), 'e_flas': flas, 'e_sis': sis, 'e_cam': cam,
    'e_yanpat': lambda: alevlen('e_yanpat', 1.3, .8, lambda t: 1.1 * dalga(t - .002, .0028) + .9 * pat(t, .002, 130, 1.4, .03) + .5 * tik(t, .003, 1300, 1.)),
    'e_ates': lambda: alevlen('e_ates', 1.9, 1.25, lambda t: 0), 'e_yan': yan,
    'e_son': lambda: basit('e_son', 1.5, lambda t: (bant(beyaz(len(t)), 2200, 9500, 1) * .8 + bant(beyaz(len(t)), 500, 2200, 1) * .5) * yumusak(t, 0, .05, .34) * dalgali(len(t), 30, .2) + .4 * pat(t, .0, 120, .8, .03), .52), 'e_cinla': cinla}
if __name__ == '__main__':
    for a in (sys.argv[1:] or SES): SES[a]()
