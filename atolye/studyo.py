# Silahlarım sayfasının ışık odası: metalde görünen yumuşak kutular -> oyun/doku/studyo.hdr (enlem-boylam, 512x256)
import numpy as np, cv2
W, H = 512, 256; y, x = np.mgrid[0:H, 0:W]; az = (x + .5) / W * 360 - 180; el = 90 - (y + .5) / H * 180
def yum(a, b, t): t = np.clip((t - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def kutu(a, e, ga, ge, k=6.): d = np.abs((az - a + 180) % 360 - 180); return yum(ga + k, ga, d) * yum(ge + k, ge, np.abs(el - e))
I = np.zeros((H, W, 3), np.float32); I += (.05 + .16 * yum(-20, 70, el))[..., None] * np.float32([.95, 1.0, 1.10]); I += (.05 * yum(10, -60, el))[..., None] * np.float32([1.2, 1.0, .8])
for a, e, ga, ge, g, r in ((0, 74, 180, 9, 2.6, (1, .98, .95)), (-78, 24, 11, 30, 6.0, (.92, .97, 1.06)), (64, 18, 20, 24, 2.6, (1.10, .96, .82)), (168, 30, 16, 20, 3.4, (1, 1, 1)), (-150, 8, 6, 26, 2.4, (.8, .92, 1.15)), (20, -30, 34, 6, .5, (1.1, .95, .8))): I += (kutu(a, e, ga, ge) * g)[..., None] * np.float32(r)
cv2.imwrite('/home/user/yeni/oyun/doku/studyo.hdr', I[..., ::-1]); print(I.mean(), I.max())
