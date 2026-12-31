"""Radar resmi: botların yol ağından yürünebilen alan, yüksekliğe göre tonlu. python radar.py <yol.bin>  ->  oyun/doku/radar.png, oyun/veri/radar.json"""
import sys, json, numpy as np, cv2
from PIL import Image
OL, KAT, X0, Z0, EN, BOY, A = 12, 2, -2., -2., 80., 72., .4  # px/m, üst örnekleme, köşe (m), boy (m), ağ aralığı
HEDEF = {'A': (55.2, 4.8, 12.6, 8.64), 'B': (8.16, 9.6, 10.32, 11.28)}
EK = ''; UST = 3.6
if 'kampus' in sys.argv: EK = '_kampus'; UST = 3.4; X0, Z0, EN, BOY = 0., 0., 84., 77.; HEDEF = {'A': (61.6, 7.6, 11.8, 11.3), 'B': (8, 7.8, 12, 11.4)}
if 'halic' in sys.argv: EK = '_halic'; UST = 3.6; X0, Z0, EN, BOY = 0., -4., 78., 76.; HEDEF = {'A': (54, 8, 9, 10), 'B': (8.5, 10, 11, 10.5)}
p = np.fromfile(sys.argv[1], np.float32).reshape(-1, 4); s = OL * KAT; W, H = int(EN * s), int(BOY * s); M = np.zeros((H, W), np.uint8); Y = np.zeros((H, W), np.float32)
for x, y, z, u in p[np.argsort(p[:, 1])]:
    a, b = int((x - X0 - A * .5) * s), int((z - Z0 - A * .5) * s); k = int(round(A * s)) + 1; M[b:b + k, a:a + k] = 255; Y[b:b + k, a:a + k] = y
y = p[:, 1]; M = cv2.morphologyEx(M, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); M = cv2.dilate(M, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(.5 * s) | 1,) * 2))
Ag = cv2.GaussianBlur((Y > -9).astype(np.float32) * (cv2.dilate((Y != 0).astype(np.uint8), np.ones((3, 3))) > -1), (0, 0), 1)
dolu = np.zeros((H, W), np.float32)
for x, _, z, _ in p: a, b = int((x - X0 - A * .5) * s), int((z - Z0 - A * .5) * s); k = int(round(A * s)) + 1; dolu[b:b + k, a:a + k] = 1
sg = .5 * s; Yy = cv2.GaussianBlur(Y * dolu, (0, 0), sg) / np.maximum(1e-3, cv2.GaussianBlur(dolu, (0, 0), sg))  # kenarlara taşan yükseklik
m = cv2.GaussianBlur(M, (0, 0), 3.2); M = (m > 127); n, L, st, _ = cv2.connectedComponentsWithStats((~M).astype(np.uint8)); 
for i in range(1, n):
    if st[i, 4] < (.45 * s) ** 2: M[L == i] = True  # küçük delikler (direk, saksı) gürültü yapmasın
ic = cv2.distanceTransform(M.astype(np.uint8), cv2.DIST_L2, 5); dis = cv2.distanceTransform((~M).astype(np.uint8), cv2.DIST_L2, 5); t = np.clip(Yy / UST, 0, 1)[..., None]
R = (np.array([.235, .245, .26]) * (1 - t) + np.array([.52, .53, .54]) * t); gx, gy = cv2.Sobel(Yy, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(Yy, cv2.CV_32F, 0, 1, ksize=5)
for a, (hx, hz, hw, hh) in HEDEF.items():
    k = np.zeros((H, W), np.float32); cv2.rectangle(k, (int((hx - X0) * s), int((hz - Z0) * s)), (int((hx + hw - X0) * s), int((hz + hh - Z0) * s)), 1, -1); R = R * (1 - .30 * k[..., None]) + np.array([.95, .55, .16]) * .30 * k[..., None]
ken = np.clip(1.6 * KAT - ic, 0, 1) * M; R = R * (1 - ken[..., None]) + np.array([.80, .80, .78]) * ken[..., None]; al = np.where(M, .92, np.clip(1 - dis / 2, 0, 1) * .5)
I = np.dstack([R, al]); I = cv2.resize((np.clip(I, 0, 1) * 255).astype(np.uint8), (W // KAT, H // KAT), interpolation=cv2.INTER_AREA); Image.fromarray(I, 'RGBA').save(f'../oyun/doku/radar{EK}.png'); json.dump({'x': X0, 'z': Z0, 'olcek': OL}, open(f'../oyun/veri/radar{EK}.json', 'w')); print(I.shape)
bg = Image.new('RGBA', (W // KAT, H // KAT), (18, 20, 24, 255)); bg.alpha_composite(Image.fromarray(I, 'RGBA')); q = Image.open('../oyun/doku/i_kurt.png'); bg.alpha_composite(q, (10, 10)); bg.alpha_composite(Image.open('../oyun/doku/i_karambit.png'), (300, 10)); bg.convert('RGB').save('/tmp/radar.png')
