# Döşenebilir gürültü dokusu: R geniş lekeler, G daha geniş, B renk kayması, A ince lekeler
import numpy as np, cv2, sys
sys.path.insert(0, '/home/user/yeni/atolye')
from oyuna import iceAyar, OYUN
def fbm(n, r, us=1.7, f0=1, f1=999, don=(1, 1)):
    fx = np.fft.fftfreq(n) * n * don[0]; fy = np.fft.fftfreq(n)[:, None] * n * don[1]; f = np.hypot(fx, fy); g = np.where((f >= f0) & (f <= f1), 1 / np.maximum(f, 1e-9) ** us, 0); x = np.fft.ifft2(np.fft.fft2(r.normal(size=(n, n))) * g).real; x = (x - x.mean()) / x.std(); return .5 + x * .19
if __name__ == '__main__':
    r = np.random.default_rng(5); n = 1024; a = np.stack([fbm(n, r, 1.55, 2), fbm(n, r, 1.8, 1), fbm(n, r, 1.7, 1), fbm(n, r, 1.05, 6)], -1); b = np.abs(fbm(n, r, 1.4, 3) - .5) * 2; a[..., 3] = a[..., 3] * .8 + (1 - b) * .2; cv2.imwrite(OYUN + 'doku/benek.png', (np.clip(a[..., [2, 1, 0, 3]], 0, 1) * 255).round().astype('u1')); iceAyar(OYUN + 'doku/benek.png', False, True, 0); print(a.min((0, 1)), a.max((0, 1)))
