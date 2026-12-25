# Alan işaretleri: badana üstüne şablonla basılmış A ve B harfleri, sekiz köşeli yıldız çerçeve ve yön oku. Oyunda duvara izdüşüm (Decal) olarak basılır.
# python isaretler.py  ->  oyun/doku/h_isr_{a,b,ok}.png
import numpy as np, cv2, sys
from desenler import cek, hexr, OYUN
def gur(r, w, h, a, n=4):
    """yumuşak gürültü, yaklaşık -1..1. a: en iri leke (piksel)"""
    t = np.zeros((h, w), np.float32); g = 1.
    for _ in range(n): t += g * cv2.resize(r.normal(0, 1, (h // a + 2, w // a + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); g *= .55; a = max(2, a // 2)
    return t / 1.6
def adim(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def pano(r, w, h, pay=52):
    """fırçayla sürülmüş badana: kenarları fırça izli dikdörtgen örtüsü (0-1)"""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); k = gur(r, w, h, 90) * 9; fy = cv2.resize(r.normal(0, 1, (h // 21 + 2, 3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * 9 + cv2.resize(r.normal(0, 1, (h // 5 + 2, 3)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR) * 3; d = np.minimum(np.minimum(x - pay + fy, w - pay - x + fy), np.minimum(y - pay, h - pay - y) + k); return adim(-3, 9, d)
def maske(ic, w, h):
    cek('<div style="width:%dpx;height:%dpx;position:relative;background:#000;overflow:hidden">%s</div>' % (w, h, ic), '/tmp/_isr.png', w, h); return cv2.imread('/tmp/_isr.png', 0).astype(np.float32) / 255
def yipran(r, m, w, h, cok=.30):
    """boyanın döküldüğü yerler: iri pul, ince çatlak, toz"""
    p = adim(cok + .22, cok, gur(r, w, h, 120) * .55 + gur(r, w, h, 26) * .38) ; c = 1 - .75 * adim(.030, .0, np.abs(gur(r, w, h, 150))) * adim(-.2, .5, gur(r, w, h, 200)); return m * (.12 + .88 * p) * c * (.90 + .10 * gur(r, w, h, 5, 1))
def bas(ad, w, h, tohum, harf, cerceve):
    r = np.random.default_rng(tohum); Z = yipran(r, pano(r, w, h), w, h, .62) * .93; H = yipran(r, harf, w, h, .44) * Z ** .3; C = yipran(r, cerceve, w, h, .42) * Z ** .3 * .92; B = hexr('#e6ddc6') * (1 + .035 * gur(r, w, h, 60))[..., None]; fir = cv2.resize(r.normal(0, 1, (h // 3, 6)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR); B = B * (1 + .010 * fir)[..., None]; B = B * (1 - C)[..., None] + hexr('#8a3520') * C[..., None]; B = B * (1 - H)[..., None] + hexr('#22242a') * H[..., None]; kir = adim(.1, 1.3, gur(r, w, h, 180)) * .22; B = B * (1 - kir)[..., None] + hexr('#7a6448') * kir[..., None]
    A = np.clip(np.maximum(Z, H * .97), 0, 1); A[:3] = A[-3:] = 0; A[:, :3] = A[:, -3:] = 0; I = np.dstack([B[..., ::-1], A * 255]).clip(0, 255).astype(np.uint8); cv2.imwrite(OYUN + ad + '.png', I); return I
def yildiz(R, kal): # sekiz köşeli yıldız: iki kare
    s = ''.join('<rect x="%g" y="%g" width="%g" height="%g" transform="rotate(%d 512 512)" fill="none" stroke="#fff" stroke-width="%g"/>' % (512 - R, 512 - R, 2 * R, 2 * R, a, kal) for a in (0, 45)); return '<svg width="1024" height="1024" style="position:absolute;left:0;top:0">%s</svg>' % s
YAZI = '<style>@font-face{font-family:S;src:url(file:///home/user/calis/varlik/font/saira-stencil-one-400.woff2)}</style>'
if __name__ == '__main__':
    L = []
    for i, h in enumerate('AB'): L.append(bas('h_isr_' + h.lower(), 1024, 1024, 60 + i, maske(YAZI + '<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font:640px S;line-height:1;padding-top:26px">%s</div>' % h, 1024, 1024), maske(yildiz(318, 26), 1024, 1024) * (1 - adim(0, 1, cv2.GaussianBlur(maske(YAZI + '<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font:640px S;line-height:1;padding-top:26px;-webkit-text-stroke:44px #fff">%s</div>' % h, 1024, 1024), (0, 0), 1)))))
    ok = '<svg width="1024" height="512" style="position:absolute;left:0;top:0"><polygon fill="#fff" points="130,206 470,206 470,306 130,306"/><polygon fill="#fff" points="510,206 640,206 640,306 510,306"/><polygon fill="#fff" points="670,110 896,256 670,402"/></svg>'; cz = '<svg width="1024" height="512" style="position:absolute;left:0;top:0"><rect x="86" y="80" width="852" height="352" fill="none" stroke="#fff" stroke-width="16"/></svg>'; L.append(bas('h_isr_ok', 1024, 512, 63, maske(ok, 1024, 512), maske(cz, 1024, 512)))
    z = np.tile(np.float32([88, 128, 168]), (1024, 1024 * 2 + 1024, 1)); x = 0
    for I in L: a = I[..., 3:] / 255.; q = z[:I.shape[0], x:x + I.shape[1]]; q[:] = q * (1 - a) + I[..., :3] * a; x += I.shape[1]
    cv2.imwrite('/tmp/isr.jpg', cv2.resize(z, None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA))
