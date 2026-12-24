# Gökyüzü: CC0 HDRI'nin güneşini ayırır (güneşi oyunun kendi ışığı verir), yönünü ve rengini yazar
import numpy as np, cv2, json, sys, os
from oyuna import OYUN, iceAyar
def yap(kay, ad='gok', don=0., tavan=None, kisilt=1.):
    """don: gökyüzünü yatayda döndürme (derece)"""
    im = cv2.imread(kay, cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float32); h, w = im.shape[:2]; L = im @ np.array([.0722, .7152, .2126], np.float32); j, i = np.unravel_index(np.argmax(cv2.GaussianBlur(L, (0, 0), 3)), L.shape); im = np.roll(im, int(round(don / 360 * w)), 1); i = (i + int(round(don / 360 * w))) % w
    th, ph = (j + .5) / h * np.pi, (i + .5) / w * 2 * np.pi; yon = np.array([np.sin(th) * np.sin(ph), np.cos(th), -np.sin(th) * np.cos(ph)]) # oyun ekseninde güneşe doğru
    d = np.sin((np.arange(h) + .5) / h * np.pi)[:, None] * (np.pi / h) * (2 * np.pi / w); T = tavan or float(np.percentile(L, 99.6)); fazla = np.maximum(L / T, 1); im2 = im / fazla[..., None]; gun = ((im - im2) * d[..., None]).sum((0, 1))[::-1]; gok_ = (im2[:h // 2] * d[:h // 2, :, None] * np.cos((np.arange(h // 2) + .5) / h * np.pi)[:, None, None]).sum((0, 1))[::-1]
    im2 = im2 * kisilt; cv2.imwrite(OYUN + f'doku/{ad}.hdr', im2.astype(np.float32)); iceAyar(OYUN + f'doku/{ad}.hdr', kip=3); r = dict(yon=yon.round(4).tolist(), gunes=gun.round(3).tolist(), gok=gok_.round(3).tolist(), yukseklik=round(90 - np.degrees(th), 1), tavan=round(T, 2)); json.dump(r, open(OYUN + f'veri/{ad}.json', 'w')); print(ad, im.shape, r)
if __name__ == '__main__': yap(sys.argv[1], *(sys.argv[2:3] or ['gok']), don=float(sys.argv[3]) if len(sys.argv) > 3 else 0)
