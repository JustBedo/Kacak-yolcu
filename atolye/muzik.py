# Oyunun müzikleri: hepsi nota nota hesaplanır (bağlama, ney, yaylılar, bendir, davul). Makam: re hicaz.
# m_menu (ana menü, döner), m_tanit (takım tanıtımı), m_kazan0..2 / m_kayip0..1 (tur sonu), m_son / m_sonk (maç sonu), m_on (bombanın son 10 saniyesi)
# python muzik.py [ad ...]
import numpy as np, subprocess, sys, os, tempfile, wave
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
S = 48000; YER = '/home/user/yeni/oyun/ses/'
R = np.random.default_rng(11)
AD = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'Ab': 8, 'A': 9, 'Bb': 10, 'B': 11}
def hz(n): # hicazın perdeleri: 2. derece biraz dik, 3. derece biraz pes
    a, o = n[:-1], int(n[-1]); c = {'Eb': .16, 'F#': -.12}.get(a, 0); return 440 * 2 ** ((AD[a] + 12 * (o + 1) - 69 + c) / 12)
def bant(x, a, b, d=2): return sosfilt(butter(d, [a, min(b, S * .49)], 'band', fs=S, output='sos'), x)
def alt(x, f, d=2): return sosfilt(butter(d, f, 'low', fs=S, output='sos'), x)
def ust(x, f, d=2): return sosfilt(butter(d, f, 'high', fs=S, output='sos'), x)
class Kayit: # iki kanallı kayıt: kuru ses ve yankıya giden
    def __init__(s, sure, don=False): s.n = int(sure * S); s.don = don; m = s.n + int(9 * S); s.x = np.zeros((2, m)); s.y = np.zeros((2, m))
    def ekle(s, t, x, g=1., yer=0., yan=.25): # yer: -1 sol, 1 sağ; yan: yankıya giden pay
        i = max(0, int(t * S)); x = np.atleast_2d(x); a = (yer + 1) * np.pi / 4; L = np.array([np.cos(a), np.sin(a)]) * 1.414 * g; n = min(x.shape[1], s.x.shape[1] - i)
        if n <= 0: return
        k = (x if len(x) == 2 else np.repeat(x, 2, 0))[:, :n] * L[:, None]; s.x[:, i:i + n] += k; s.y[:, i:i + n] += k * yan
    def bitir(s, oda=2.6, kuyruk=0.):
        n = int(oda * 1.5 * S); t = np.arange(n) / S; r = np.random.default_rng(3); I = []
        for c in range(2):
            z = np.zeros(n)
            for a, b, k in ((60, 250, 1.05), (250, 900, 1.0), (900, 2800, .72), (2800, 8000, .42)): z += bant(r.standard_normal(n), a, b) * np.exp(-6.9 * t / (oda * k))
            z *= 1 - np.exp(-t / .02); z[:int(.022 * S)] = 0; I.append(z / np.sqrt((z ** 2).sum()))
        Y = np.array([fftconvolve(s.y[c], I[c])[:s.x.shape[1]] for c in range(2)]); x = s.x + Y * 1.0; x = np.array([ust(q, 28) for q in x])
        if s.don: # sonu başına biner: dikişsiz döner
            k = x[:, s.n:]; x = x[:, :s.n].copy(); m = min(k.shape[1], s.n); x[:, :m] += k[:, :m]; return x
        return x[:, :s.n + int(kuyruk * S)]
def egri(x, L): # L: [(Hz, dB)]
    f = np.fft.rfftfreq(x.shape[1], 1 / S); g = np.interp(np.log(np.maximum(f, 8)), np.log([q[0] for q in L]), [q[1] for q in L]); return np.fft.irfft(np.fft.rfft(x) * 10 ** (g / 20), x.shape[1])
RENK = [(20, -14), (45, -7), (95, -4.5), (180, -1), (400, 0), (1100, 1.5), (2600, 5), (6500, 5.5), (12000, 3)] # davulla kontrbas geri, tellerin parlaklığı öne
def yaz(ad, x, lufs=-18., son=0., kalite=5): # lufs: kulağın duyduğu yükseklik
    x = egri(x, RENK); r = np.sqrt((egri(x, [(20, -20), (38, -9), (80, -2), (200, 0), (1000, 0), (2200, 4), (16000, 4)]) ** 2).mean()); x = x * 10 ** (lufs / 20) / max(r, 1e-9); p = np.abs(x).max(); x = np.where(np.abs(x) < .6, x, np.sign(x) * (.6 + .36 * np.tanh((np.abs(x) - .6) / .36)))
    if son: m = int(son * S); x[:, -m:] *= np.cos(np.linspace(0, np.pi / 2, m)) ** 2
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f: ad2 = f.name
    with wave.open(ad2, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(S); w.writeframes((x.T * 32767).round().clip(-32768, 32767).astype('<i2').tobytes())
    y = YER + ad + '.ogg'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ad2, '-c:a', 'libvorbis', '-q:a', str(kalite), y], check=True); os.replace(ad2, '/tmp/' + ad + '.wav'); print(ad, '%.2f sn' % (x.shape[1] / S), 'tepe %.2f' % p, '%d KB' % (os.path.getsize(y) // 1024))
# ---- çalgılar ----
def tel(f, sure, son=2.2, sert=.5, yer=.13, r=R): # gerili tel: gecikme halkası, mızrabın değdiği yer ve teldeki kayıp
    n = int(sure * S); P = S / f; b = .5 - .28 * sert; g = 10 ** (-3 * P / S / son); D = P - b; N = int(D); a = D - N; k = int(P) + 1
    m = r.uniform(-1, 1, k); m = alt(np.concatenate([m, np.zeros(200)]), 2600 + 6500 * sert, 1); x = np.zeros(n); x[:min(n, len(m))] = m[:n]; j = int(P * yer) + 1; x[j:] -= .92 * x[:-j].copy()
    A = np.zeros(N + 3); A[0] = 1; A[N] -= g * (1 - a) * (1 - b); A[N + 1] -= g * (a * (1 - b) + (1 - a) * b); A[N + 2] -= g * a * b
    return lfilter([1.], A, x)
def govde(x): # teknenin tınısı
    return x * .55 + bant(x, 190, 330) * .75 + bant(x, 420, 620) * .6 + bant(x, 950, 1500) * .5 + bant(x, 2600, 4200) * .35
def baglama(f, sure, g=1., sert=.5, r=R, bam=False): # çift tel: biri hafif kaçık; bam telin yanında bir sekizli pes
    n = int((sure + .5) * S); x = tel(f, n / S, 5.2, sert, r=r) + .85 * np.roll(tel(f * 2 ** (r.uniform(3, 6) / 1200), n / S, 4.6, sert, r=r), int(.0016 * S))
    if bam: x += .8 * tel(f / 2, n / S, 6.5, sert * .7, r=r)
    t = np.arange(n) / S; x = govde(x); x += .10 * ust(r.standard_normal(n), 2500) * np.exp(-t / .004); z = np.where(t < sure, 1, np.exp(-(t - sure) / .10)); return x * z * g / 1.45
def yayli(f, sure, g=1., gir=.35, cik=.6, parlak=1800, n=7, r=R, kisa=False): # yaylı topluluk: hafif kaçık testere dalgaları, her biri kendi titremesiyle; iki kanal
    m = int((sure + cik) * S); t = np.arange(m) / S; X = np.zeros((2, m)); K = max(3, min(40, int(9000 / f)))
    for i in range(n):
        d = r.normal(0, 5.5) / 1200; vh = r.uniform(4.6, 5.8); v = r.uniform(5, 11) / 1200 * (0 if kisa else 1) * np.clip((t - .25) / .5, 0, 1); w = np.interp(t, np.arange(0, m / S + .3, .25), r.normal(0, 2.2, len(np.arange(0, m / S + .3, .25))) / 1200)
        F = f * 2 ** (d + v * np.sin(2 * np.pi * vh * t + r.uniform(0, 6.28)) + w); p = 2 * np.pi * np.cumsum(F) / S + r.uniform(0, 6.28); y = np.zeros(m)
        for k in range(1, K): y += np.sin(k * p) / k * np.exp(-(k * f / parlak) ** 1.3 * .55)
        a = (i / max(1, n - 1) - .5) * 1.3 + np.pi / 4; X += y * np.array([[np.cos(a)], [np.sin(a)]])
    z = np.clip(t / gir, 0, 1) ** 1.4 * np.where(t < sure, 1, np.clip(1 - (t - sure) / cik, 0, 1) ** 1.8)
    if kisa: z = np.clip(t / .012, 0, 1) * np.exp(-t / (sure * .55))
    b = np.array([bant(q, 200, 480) * .5 + q + bant(q, 1100, 1900) * .35 for q in X]); return b * z * g / n * .9
def ney(L, g=1., r=R): # L: [(hz, sn)]: tek nefes; perdeler kayarak bağlanır, titreme uzun seste açılır
    T = sum(q[1] for q in L); m = int((T + .35) * S); t = np.arange(m) / S; F = np.zeros(m); i = 0; V = np.zeros(m)
    for f, s in L: j = i + int(s * S); F[i:j] = np.log2(f); u = np.arange(j - i) / S; V[i:j] = np.clip((u - .35) / .6, 0, 1); i = j
    F[i:] = F[i - 1]; k = np.hanning(int(.075 * S)); k /= k.sum(); F = np.convolve(np.pad(F, len(k), mode='edge'), k, 'same')[len(k):-len(k)]; V = np.convolve(V, k, 'same')
    F += V * 13 / 1200 * np.sin(2 * np.pi * np.cumsum(4.9 + .3 * np.sin(2 * np.pi * .31 * t)) / S) + np.interp(t, np.arange(0, T + 1, .2), r.normal(0, 3, len(np.arange(0, T + 1, .2)))) / 1200
    f = 2 ** F; p = 2 * np.pi * np.cumsum(f) / S; z = np.clip(t / .11, 0, 1) ** 1.3 * np.where(t < T, 1, np.clip(1 - (t - T) / .3, 0, 1) ** 2); z *= 1 + .10 * V * np.sin(2 * np.pi * 4.9 * t + 1)
    y = np.sin(p) + .42 * np.sin(2 * p + .4) + .26 * np.sin(3 * p + 1.1) + .10 * np.sin(4 * p) + .05 * np.sin(5 * p); n = r.standard_normal(m); e = np.exp(1j * p); n1 = (alt((n * e).real, 260) * np.cos(p) + alt((n * e.imag), 260) * np.sin(p)) * 2.6
    h = bant(n, 1400, 5200) * .018; return (y * .75 + n1 * .34 + h * (1 + 2.5 * np.exp(-t / .05))) * z * g / 1.7
def deri(f, sure, son=.35, k=.16, g=1., tok=.5, r=R): # gerili deri: zarın kendi tınıları, vuruşta kısa perde inişi
    m = int(sure * S); t = np.arange(m) / S; x = np.zeros(m); fr = f * (1 + k * np.exp(-t / .028)); p = 2 * np.pi * np.cumsum(fr) / S
    for o, a, s in ((1, 1, 1), (1.594, .55, .52), (2.136, .36, .40), (2.296, .26, .36), (2.653, .20, .30), (2.918, .15, .26), (3.50, .10, .2)): x += a * np.sin(o * p + r.uniform(0, .6)) * np.exp(-t / (son * s))
    x += tok * alt(r.standard_normal(m), 1800, 1) * np.exp(-t / .008) * 1.6; return x * np.clip(t / .0012, 0, 1) * g / 1.8
def dum(g=1., r=R): return deri(78 * r.uniform(.985, 1.015), 1.1, .30, .22, g, .35, r)
def tek(g=1., r=R): t = np.arange(int(.35 * S)) / S; return deri(305 * r.uniform(.97, 1.03), .35, .055, .05, g * .55, 1.3, r) + .10 * g * bant(r.standard_normal(len(t)), 3800, 9500) * np.exp(-t / .035)
def davul(g=1., f=52, r=R): return deri(f * 1.18, 2.2, .46, .45, g * .72, 1.3, r)
def zil(g=1., r=R): # bendirin halkaları
    m = int(.22 * S); t = np.arange(m) / S; x = sum(np.sin(2 * np.pi * f * t + r.uniform(0, 6.28)) for f in r.uniform(5200, 11500, 14)); return (x / 8 + ust(r.standard_normal(m), 7000) * .5) * np.exp(-t / .045) * np.clip(t / .002, 0, 1) * g * .35
def yukselen(sure, g=1., r=R): # gerilim: süpürülen gürültü
    m = int(sure * S); t = np.arange(m) / S; u = t / sure; n = r.standard_normal((2, m)); x = np.zeros((2, m))
    for i, (a, b) in enumerate(((300, 700), (700, 1500), (1500, 3200), (3200, 7000))): x += np.array([bant(q, a, b) for q in n]) * np.exp(-((u * 3.6 - i) ** 2) * .9)
    return x * u ** 2.2 * g
AKOR = {'D': ['D3', 'A3', 'D4', 'F#4'], 'Eb': ['Eb3', 'Bb3', 'Eb4', 'G4'], 'Gm': ['G3', 'Bb3', 'D4', 'G4'], 'Cm': ['C3', 'G3', 'C4', 'Eb4'], 'Bb': ['Bb2', 'F3', 'Bb3', 'D4'], 'Dy': ['D3', 'A3', 'D4', 'A4']}
def akor(K, t, a, sure, g=.2, **k):
    for i, n in enumerate(AKOR[a]): K.ekle(t, yayli(hz(n), sure, g * (1, .8, .75, .62)[i], **k), 1, yan=.45)
def ezgi(K, t, L, b, g=.5, yer=-.15, sert=.5, sus=True, yan=.28, bam=()): # L: [(nota, sekizlik sayısı[, çarpma])]
    for q in L:
        d = q[1] * b
        if q[0]:
            c = q[2] if len(q) > 2 else None; e = R.uniform(-.006, .006); gg = g * R.uniform(.88, 1.06)
            if c == 'tr': # tremolo: mızrap gidip gelir
                m = max(2, int(round(d / (b / 3)))); [K.ekle(t + i * d / m + e, baglama(hz(q[0]), d / m * 1.02, gg * (.72 + .28 * (i % 2 == 0)), sert), 1, yer, yan) for i in range(m)]
            else:
                if c: K.ekle(t + e - .055, baglama(hz(c), .055, gg * .6, sert * .8), 1, yer, yan)
                K.ekle(t + e, baglama(hz(q[0]), d * .96, gg, sert, bam=q[0] in bam), 1, yer, yan)
        t += d
    return t
def duyek(K, t, b, g=.5, dolu=False): # düm tek - tek düm - tek -
    for i, k in ((0, 'd'), (1, 't'), (3, 't'), (4, 'd'), (6, 't')) + (((5, 'h'), (7, 'h'), (2, 'h')) if dolu else ()):
        e = R.uniform(-.005, .005); K.ekle(t + i * b + e, dum(g) if k == 'd' else tek(g * (.8 if k == 't' else .28)), 1, .12 if k == 'd' else .28, .22)
        if dolu and k != 'd': K.ekle(t + i * b + e, zil(g * .5), 1, .30, .2)
# ---- parçalar ----
def menu():
    b = .375; o = 8 * b; K = Kayit(24 * o, True); DZ = ['D', 'D', 'Eb', 'D', 'Gm', 'Cm', 'Eb', 'D']
    A = [[('D4', 3), ('Eb4', 1), ('F#4', 2, 'Eb4'), ('G4', 2)], [('F#4', 1), ('Eb4', 1), ('D4', 4), (None, 2)], [('F#4', 2), ('G4', 2), ('A4', 3, 'G4'), ('G4', 1)], [('F#4', 1), ('G4', 1), ('F#4', 1), ('Eb4', 1), ('D4', 4)],
         [('Bb4', 3, 'A4'), ('A4', 1), ('G4', 2), ('A4', 2)], [('G4', 1), ('F#4', 1), ('Eb4', 2), ('C4', 2), ('Eb4', 2)], [('F#4', 2, 'Eb4'), ('Eb4', 1), ('F#4', 1), ('G4', 1), ('F#4', 1), ('Eb4', 2)], [('D4', 5), (None, 3)]]
    N = [('A4', 6), ('Bb4', 2), ('A4', 4), ('G4', 2), ('F#4', 2), None, ('G4', 6), ('A4', 2), ('F#4', 7), None, ('D5', 5), ('C5', 1), ('Bb4', 2), ('A4', 4), ('Bb4', 2), ('G4', 2), None, ('F#4', 4), ('Eb4', 4), ('D4', 7)]
    for i in range(24):
        t = i * o; d = i // 8; a = DZ[i % 8]; akor(K, t, a, o * .98, (.125, .15, .20)[d], gir=.9 if d < 2 else .5, cik=1.3, parlak=(900, 1200, 1900)[d])
        if i % 2 == 0: K.ekle(t, yayli(hz('D2'), 2 * o, .30, .8, 1.4, 500, 5), 1, yan=.25); K.ekle(t, yayli(hz('A2'), 2 * o, .12, .9, 1.4, 600, 4), 1, yan=.3)
        if d != 1 or i % 8 in (3, 7): ezgi(K, t, A[i % 8], b, .46 if d == 0 else .52 if d == 2 else .30, -.22, .38 if d == 0 else .55, bam=('D4', 'G4') if d == 2 else ())
        if i % 4 == 0: K.ekle(t, davul(.55 if d else .42), 1, 0, .5)
        if d >= 1: duyek(K, t, b, .30 if d == 1 else .44, d == 2)
        if d == 2 and i < 23: # yaylıların kısa sekizlikleri
            for j, n in enumerate(['D3', 'D3', 'Eb3', 'D3', 'F#3', 'D3', 'Eb3', 'D3']): K.ekle(t + j * b, yayli(hz(n), .26, .20 * (1.15 if j % 4 == 0 else .85), n=5, parlak=2400, kisa=True, cik=.1), 1, yan=.3)
    t = 8 * o; P = []; u = 0; bas = t
    for q in N + [None]:
        if q is None:
            K.ekle(bas, ney(P, .17), 1, .22, .6); bas = t + u * b; P = []
        else: P.append((hz(q[0]), q[1] * b)); u += q[1]
        if q is None: # nefes arası
            u = np.ceil(u / 8) * 8 if u % 8 >= 6.9 else u; bas = t + u * b
    yaz('m_menu', K.bitir(3.0), -20.)
def tanit():
    K = Kayit(5.2); K.ekle(0, davul(1.0), 1, 0, .6); K.ekle(0, yayli(hz('D2'), 4.7, .42, .05, .5, 700, 6), 1, yan=.3); akor(K, 0, 'D', 2.3, .20, gir=.25, cik=.4, parlak=1500); akor(K, 2.4, 'Eb', 1.1, .24, gir=.15, cik=.3, parlak=1900); akor(K, 3.6, 'D', 1.0, .30, gir=.12, cik=.4, parlak=2400); b = .15
    for i in range(31):
        n = ['D3', 'D3', 'D4', 'D3', 'Eb3', 'D3', 'F#3', 'Eb3'][i % 8]; K.ekle(i * b, yayli(hz(n), .13, .16 + .16 * i / 31, n=5, parlak=2600, kisa=True, cik=.08), 1, yan=.25)
    for i, g in ((8, .6), (12, .5), (16, .8), (20, .6), (22, .6), (24, .9), (26, .7), (28, .9), (29, .7), (30, 1.0)): K.ekle(i * b, davul(g * .62, 58), 1, 0, .45)
    ezgi(K, .6, [('D4', 2), ('Eb4', 1), ('F#4', 3, 'Eb4'), ('G4', 1), ('F#4', 1), ('Eb4', 4), (None, 2), ('A4', 2), ('G4', 1), ('F#4', 1), ('Eb4', 1), ('F#4', 1), ('D4', 5, 'tr')], b, .62, -.2, .7); K.ekle(2.2, yukselen(2.45, .16), 1, yan=.3); K.ekle(4.68, davul(1.25, 47), 1, 0, .8); K.ekle(4.68, dum(.8), 1); yaz('m_tanit', K.bitir(2.4, 1.6), -15.5, .8)
def tur_sonu():
    b = .125; H = [[('D4', 1), ('F#4', 1), ('A4', 1), ('Bb4', 1), ('A4', 2, 'Bb4'), ('G4', 1), ('F#4', 1), ('D5', 8, 'tr')], [('A4', 2, 'G4'), ('Bb4', 1), ('A4', 1), ('G4', 1), ('F#4', 1), ('Eb4', 2), ('F#4', 2, 'Eb4'), ('G4', 1), ('A4', 1), ('D4', 4)], [('D5', 1), ('C5', 1), ('Bb4', 1), ('A4', 1), ('G4', 1), ('F#4', 1), ('Eb4', 1), ('F#4', 1), ('G4', 2, 'F#4'), ('A4', 2), ('D5', 4, 'tr')]]
    for no, L in enumerate(H):
        K = Kayit(4.6); ezgi(K, .02, L, b, .66, -.15, .75, bam=('D4', 'A4', 'D5')); akor(K, 0, 'D', .95, .26, gir=.04, cik=.2, parlak=2600); akor(K, 1.0, ('Eb', 'Cm', 'Gm')[no], .95, .27, gir=.05, cik=.2, parlak=2600); akor(K, 2.0, 'D', 1.6, .34, gir=.05, cik=1.0, parlak=2800); K.ekle(0, yayli(hz('D2'), 3.4, .34, .04, .9, 700, 6), 1, yan=.3)
        for i, g in ((0, 1.), (3, .5), (6, .6), (8, .9), (11, .5), (14, .7), (16, 1.2)): K.ekle(i * b, davul(g * .8, 55 if i < 16 else 48), 1, 0, .5)
        for i in range(16): K.ekle(i * b, tek(.34 if i % 4 == 2 else .16), 1, .25, .25); K.ekle(i * b, zil(.22 if i % 2 else .3), 1, .3, .2)
        yaz('m_kazan%d' % no, K.bitir(2.2, 1.0), -15.5, .9)
    for no, L in enumerate([[('Bb3', 3, 'A3'), ('A3', 1), ('G3', 2), ('F#3', 2), ('Eb3', 4), ('D3', 6)], [('F#4', 3, 'G4'), ('Eb4', 1), ('D4', 4), ('C4', 2), ('Bb3', 2), ('A3', 8)]]):
        K = Kayit(4.6); ezgi(K, .05, L, .2, .5, -.15, .35, bam=('D3', 'A3')); akor(K, 0, 'Gm', 1.5, .24, gir=.2, cik=.5, parlak=1100); akor(K, 1.7, ('Eb', 'Cm')[no], 1.2, .24, gir=.2, cik=.5, parlak=1000); akor(K, 3.0, 'Dy', 1.2, .22, gir=.2, cik=1.4, parlak=900); K.ekle(0, yayli(hz('D2'), 3.8, .36, .1, 1.2, 420, 6), 1, yan=.3); K.ekle(0, davul(.8, 46), 1, 0, .6); K.ekle(3.0, davul(.55, 44), 1, 0, .6); yaz('m_kayip%d' % no, K.bitir(2.6, 1.0), -17., .9)
def mac_sonu():
    b = .3; o = 8 * b; K = Kayit(6 * o); D = ['D', 'Eb', 'Cm', 'D', 'Eb', 'D']
    M = [[('D4', 2), ('F#4', 2), ('A4', 3, 'G4'), ('Bb4', 1)], [('A4', 1), ('G4', 1), ('Bb4', 3, 'A4'), ('G4', 1), ('Eb4', 2)], [('G4', 2), ('Eb4', 1), ('G4', 1), ('C5', 3, 'Bb4'), ('Bb4', 1)], [('A4', 4, 'tr'), ('F#4', 2), ('A4', 2)], [('Bb4', 2, 'A4'), ('G4', 1), ('Bb4', 1), ('A4', 1), ('G4', 1), ('F#4', 1), ('Eb4', 1)], [('D5', 8, 'tr')]]
    for i in range(6):
        t = i * o; akor(K, t, D[i], o * .97, .30, gir=.10, cik=.5 if i < 5 else 1.6, parlak=2300); K.ekle(t, yayli(hz('D2'), o, .36, .08, .6, 700, 6), 1, yan=.3); ezgi(K, t, M[i], b, .62, -.2, .65, bam=('D4', 'A4', 'D5')); P = [(hz(q[0]), q[1] * b) for q in M[i]]; K.ekle(t, ney(P, .20), 1, .25, .5)
        if i < 5:
            duyek(K, t, b, .62, True)
            for j in range(16): K.ekle(t + j * b / 2, yayli(hz(['D3', 'D3', 'F#3', 'D3', 'Eb3', 'D3', 'A3', 'F#3'][j % 8] if D[i] == 'D' else ['Eb3', 'Eb3', 'G3', 'Eb3', 'Bb3', 'G3', 'Eb3', 'D3'][j % 8] if D[i] == 'Eb' else ['C3', 'C3', 'Eb3', 'C3', 'G3', 'Eb3', 'C3', 'D3'][j % 8]), .13, .17, n=4, parlak=2400, kisa=True, cik=.08), 1, yan=.25)
        K.ekle(t, davul(1.0 if i in (0, 5) else .7, 52), 1, 0, .5)
    for j, g in ((-3, .5), (-2, .6), (-1, .75)): K.ekle(5 * o + j * b / 2, davul(g, 60), 1, 0, .5)
    K.ekle(5 * o, davul(1.3, 46), 1, 0, .8); yaz('m_son', K.bitir(2.8, 2.6), -15.5, 1.6)
    K = Kayit(6 * o); D = ['Gm', 'Eb', 'Cm', 'Dy', 'Eb', 'Dy']; N = [[('Bb4', 4), ('A4', 2), ('G4', 2)], [('G4', 5), ('F#4', 1), ('Eb4', 2)], [('Eb4', 4), ('G4', 2), ('F#4', 2)], [('A4', 7)], [('Bb4', 2), ('G4', 2), ('F#4', 2), ('Eb4', 2)], [('D4', 8)]]
    for i in range(6): t = i * o; akor(K, t, D[i], o * .97, .24, gir=.5, cik=.9 if i < 5 else 1.8, parlak=1000); K.ekle(t, yayli(hz('D2'), o, .32, .3, .8, 420, 6), 1, yan=.3); K.ekle(t, ney([(hz(q[0]), q[1] * b) for q in N[i]], .24), 1, .15, .6); K.ekle(t, davul(.55, 46), 1, 0, .6)
    ezgi(K, 0, [('D4', 4), (None, 4), ('G4', 2), ('F#4', 2), ('Eb4', 4), ('C4', 4), ('Eb4', 4), ('D4', 6), (None, 2), ('Eb4', 2), ('G4', 2), ('F#4', 2), ('Eb4', 2), ('D4', 8)], b, .34, -.2, .3); yaz('m_sonk', K.bitir(3.0, 2.6), -17., 1.6)
def on(): # tam 10 saniye: kalp gibi vuruş, kısalan aralıklar, yükselen yaylılar
    K = Kayit(10.); t = 0.; i = 0
    while t < 9.9: u = t / 10; K.ekle(t, davul(.42 + .5 * u, 50 + 10 * u), 1, 0, .3); K.ekle(t + .16, davul(.22 + .3 * u, 48 + 10 * u), 1, 0, .3); t += .95 - .52 * u; i += 1
    for j in range(80): u = j / 80; K.ekle(j * .125, yayli(hz(['D3', 'D3', 'Eb3', 'D3', 'D3', 'F#3', 'Eb3', 'D3'][j % 8]), .1, .06 + .20 * u, n=5, parlak=1200 + 2400 * u, kisa=True, cik=.06), 1, yan=.22)
    m = int(10 * S); z = np.linspace(0, 1, m) ** 1.8
    for n, g in (('D5', .16), ('Eb5', .15), ('A5', .08), ('Bb5', .07)): x = yayli(hz(n), 9.9, g, 3., .1, 3200, 7)[:, :m]; tt = np.arange(x.shape[1]) / S; x = x * z[:x.shape[1]] * (.72 + .28 * np.sin(2 * np.pi * np.cumsum(9 + 5 * tt / 10) / S)); K.ekle(0, x, 1, yan=.4)
    K.ekle(5., yukselen(4.95, .19), 1, yan=.2); K.ekle(0, yayli(hz('D2'), 9.8, .32, 1., .15, 600, 6), 1, yan=.2); yaz('m_on', K.bitir(1.8, .5), -17., .4)
if __name__ == '__main__':
    L = {'menu': menu, 'tanit': tanit, 'tur': tur_sonu, 'son': mac_sonu, 'on': on}
    for a in sys.argv[1:] or L: L[a]()
