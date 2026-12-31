# Haliç dokuları: Kapalıçarşı tonoz kalem işi, İznik çinisi, sancak bezi, çarşı tabelaları. python halic_desen.py
import sys, cv2, numpy as np
from desenler import cek, OYUN
LAC, KIR, OK, KRM, TUR, YES = '#23306b', '#8e2c22', '#d9a443', '#f1e3bd', '#2b8f9c', '#3f6b45'
LALE = "M0,46 C-15,30 -20,6 -25,-34 C-15,-27 -9,-16 -7,-6 C-6,-22 -4,-36 0,-50 C4,-36 6,-22 7,-6 C9,-16 15,-27 25,-34 C20,6 15,30 0,46Z"
RUMI = "M0,0 C10,-22 38,-30 60,-16 C46,-16 38,-8 40,2 C30,-6 14,-4 0,0Z"
def cicek(r, a, b, n=8): return ''.join(f"<ellipse cx=0 cy={-r * .62:.1f} rx={r * .23:.1f} ry={r * .36:.1f} fill='{a}' transform='rotate({i * 360 / n:.1f})'/>" for i in range(n)) + f"<circle r={r * .27:.1f} fill='{b}'/>"
def g(ic, x=0, y=0, don=0, o=1.): return f"<g transform='translate({x:.1f},{y:.1f}) rotate({don}) scale({o})'>{ic}</g>"
def yol(d, f, k='none', w=0): return f"<path d='{d}' fill='{f}' stroke='{k}' stroke-width='{w}'/>"
def madalyon(r, a=LAC, b=KIR, c=KRM):
    s = ''.join(g(yol(LALE, a), 0, 0, i * 45, 1.) .replace("rotate(%d)" % (i * 45), "rotate(%d) translate(0,%.1f)" % (i * 45, -r * .66)) for i in range(8)) + ''.join(f"<g transform='rotate({i * 45 + 22.5}) translate(0,{-r * .80:.1f})'><circle r={r * .05:.1f} fill='{b}'/><path d='M0,8 L0,{r * .34:.1f}' stroke='{b}' stroke-width=5 /></g>" for i in range(8))
    return f"<circle r={r * .44:.1f} fill='{b}'/><circle r={r * .40:.1f} fill='none' stroke='{c}' stroke-width=5 />" + g(cicek(r * .36, c, OK)) + s
def dallar(x, y, a, b, o=1.): return g(''.join(g(yol(RUMI, c), 0, 0, 0, 1).replace('scale(1)', f'scale({sx},{sy})') for sx, sy, c in ((1, 1, a), (-1, 1, a), (1, -1, b), (-1, -1, b))), x, y, 0, o)
def tonoz(n=2048):
    """3,5 m'lik göz: iki kenarda takviye kemeri kuşağı, ortada madalyon; dikeyde tekrarlanır"""
    k = 1024; s = f"<rect width={k} height={k} fill='{OK}'/>"
    for x in (0, k): # kuşak: komşu gözle birleşir
        s += f"<rect x={x - 104} y=0 width=208 height={k} fill='{KRM}'/><rect x={x - 92} y=0 width=184 height={k} fill='{KIR}'/><rect x={x - 70} y=0 width=140 height={k} fill='{LAC}'/>"
        for i in range(8): y = (i + .5) * k / 8; s += g(yol(LALE, KRM), x, y - 6, 0, .92) + g(yol(LALE, KIR), x, y - 4, 0, .5) + f"<circle cx={x} cy={i * k / 8} r=13 fill='{OK}'/><circle cx={x} cy={(i + 1) * k / 8} r=13 fill='{OK}'/>" + ''.join(g(yol(RUMI, TUR), x + e * 6, y + 50, 0, .9).replace('scale(0.9)', f'scale({e * .8},.8)') for e in (-1, 1))
    for x in (128, k - 128): s += f"<path d='M{x},0 L{x},{k}' stroke='{KIR}' stroke-width=6 />" + ''.join(f"<path d='M{x},{i * 64} q{22 if x < 500 else -22},32 0,64' stroke='{LAC}' stroke-width=4 fill='none'/><circle cx={x + (26 if x < 500 else -26)} cy={i * 64 + 32} r=6 fill='{KIR}'/>" for i in range(16))
    s += g(madalyon(230), k / 2, k / 2) + dallar(k / 2, k / 2 - 330, LAC, KIR, 1.5) + dallar(k / 2, k / 2 + 330, KIR, LAC, 1.5)
    for y in (0, k): s += g(madalyon(120, KIR, LAC), k / 2, y)
    for x in (225, k - 225):
        for y in (256, 768): s += g(cicek(44, LAC, KIR), x, y) + dallar(x, y - 88, KIR, LAC, .8) + dallar(x, y + 88, KIR, LAC, .8)
    return f"<svg width={n} height={n} viewBox='0 0 {k} {k}'>{s}</svg>"
def cini(n=2048):
    """1 m'de 4x4 karo; iki karoda bir dönen lale ve hatayi"""
    s = "<rect width=1024 height=1024 fill='#e9ecea'/>"; L, T, K_ = '#1f3f8f', '#2a97a8', '#b93a24'
    for i in range(2):
        for j in range(2):
            o = ''
            for d in range(4): o += f"<g transform='rotate({d * 90})'>" + g(yol(LALE, K_), 0, -150, 0, 1.25) + g(yol("M0,60 C-30,20 -34,-6 -10,-34 M0,60 C30,20 34,-6 10,-34", 'none', L, 9), 0, -120) + f"<g transform='rotate(45) translate(0,-176)'>" + yol(LALE, L).replace("fill", "transform='scale(1.35)' fill", 1) + g(cicek(26, '#e9ecea', T), 0, 14) + "</g>" + ''.join(f"<g transform='rotate({e * 22}) translate(0,-96) scale({e},1)'>" + yol(RUMI, T) + "</g>" for e in (-1, 1)) + '</g>'
            o += f"<circle r=66 fill='{L}'/>" + g(cicek(56, '#e9ecea', K_)); s += g(o, 256 + i * 512, 256 + j * 512)
    for x in (0, 512, 1024):
        for y in (0, 512, 1024): s += g(f"<circle r=84 fill='{T}'/><circle r=74 fill='#e9ecea'/>" + cicek(68, L, K_), x, y)
    for i in range(5): s += f"<path d='M{i * 256},0 V1024 M0,{i * 256} H1024' stroke='#9a978c' stroke-width=4 />"
    return f"<svg width={n} height={n} viewBox='0 0 1024 1024'>{s}</svg>"
def gur(n, k, r): return cv2.resize(np.pad(r.random((k, k)).astype('f4'), ((0, 1), (0, 1)), 'wrap'), (n, n), interpolation=cv2.INTER_CUBIC)
def yaz(ad, html, puruz, parlak, asinma, karo=0):
    n = 2048; r = np.random.default_rng(5); cek(html, f'/tmp/_{ad}.png', n, n); I = cv2.imread(f'/tmp/_{ad}.png')[..., :3].astype('f4'); b = gur(n, 5, r) * .5 + gur(n, 19, r) * .3 + gur(n, 80, r) * .2; ince = r.random((n, n)).astype('f4'); m = np.clip((b - (1 - asinma)) * 9, 0, 1)[..., None] # sıvası dökülen, solan yerler
    I = I * (1 - m * .55) + np.array([168, 196, 210.]) * m * .55; I *= (.90 + .20 * (gur(n, 9, r) * .6 + gur(n, 40, r) * .4))[..., None] + (ince[..., None] - .5) * .05; h = (gur(n, 64, r) - .5) * puruz + (ince - .5) * .3 - m[..., 0] * .8 * (karo == 0); d = np.zeros((n, n), 'f4')
    if karo: x = np.arange(n) + .5; q = n / karo; e = np.minimum(x % q, q - x % q); d = np.clip((6 - np.minimum(e[None], e[:, None])) / 4, 0, 1); h -= d * 3.5
    cv2.imwrite(OYUN + f'{ad}_renk.jpg', np.clip(I, 0, 255).astype(np.uint8), [1, 94]); h = cv2.GaussianBlur(np.pad(h, 8, 'wrap'), (0, 0), 1.3)[8:-8, 8:-8]; N = np.dstack([-(np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2, (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(OYUN + f'{ad}_nor.jpg', ((N[..., ::-1] * .5 + .5) * 255).astype(np.uint8), [1, 94])
    cv2.imwrite(OYUN + f'{ad}_orm.jpg', (np.dstack([np.zeros((n, n)), np.clip(parlak + (b - .5) * .2 + m[..., 0] * .2 + d * .5, 0, 1), 1 - .5 * d]) * 255).astype(np.uint8), [1, 94]); print(ad)
def boyaliSiva(ad='oz_eskiboya', n=2048):
    """kat kat boyanmış eski kireç sıva: hafif dalga, solma, ince çatlak, tek tük dökülmüş yer (3 m)"""
    r = np.random.default_rng(12); a = gur(n, 4, r) * .5 + gur(n, 13, r) * .3 + gur(n, 41, r) * .2; b = gur(n, 7, r) * .45 + gur(n, 29, r) * .30 + gur(n, 110, r) * .25; ince = r.random((n, n)).astype('f4'); akis = cv2.resize(np.pad(r.random((6, 180)).astype('f4'), ((0, 1), (0, 1)), 'wrap'), (n, n), interpolation=cv2.INTER_CUBIC); dok = np.clip((b - .665) * 26, 0, 1); kat2 = np.clip((b - .60) * 22, 0, 1) * (1 - dok)
    u = gur(n, 24, r); cat = np.clip(1 - np.abs(u - .5) / .0045, 0, 1) * np.clip((gur(n, 5, r) - .55) * 6, 0, 1); v = 205 + (a - .5) * 46 + (ince - .5) * 5 - np.clip(akis - .62, 0, 1) * 34 + kat2 * 16; I = np.dstack([v] * 3); I = I * (1 - dok[..., None]) + np.array([150, 163, 172.]) * (.82 + .36 * gur(n, 90, r))[..., None] * dok[..., None]; I *= (1 - .42 * cat)[..., None]
    cv2.imwrite(OYUN + f'{ad}_renk.jpg', np.clip(I, 0, 255).astype(np.uint8), [1, 94]); h = (a - .5) * 5 + (gur(n, 60, r) - .5) * 1.0 + (ince - .5) * .35 - dok * 1.5 - kat2 * .35 - cat * 1.2; h = cv2.GaussianBlur(np.pad(h, 8, 'wrap').astype('f4'), (0, 0), 1.4)[8:-8, 8:-8]; N = np.dstack([-(np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2, (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(OYUN + f'{ad}_nor.jpg', ((N[..., ::-1] * .5 + .5) * 255).astype(np.uint8), [1, 94]); cv2.imwrite(OYUN + f'{ad}_orm.jpg', (np.dstack([np.zeros((n, n)), np.clip(.74 + dok * .18 + (a - .5) * .1, 0, 1), 1 - .3 * cat]) * 255).astype(np.uint8), [1, 94]); print(ad)
if __name__ == '__main__':
    boyaliSiva()
    if 'boya' in sys.argv: sys.exit()
    yaz('oz_tonoz', tonoz(), 3.0, .78, .36); yaz('oz_cini', cini(), .5, .22, .12, 4)
    ay = "<svg width=768 height=512 viewBox='0 0 1536 1024' style='position:absolute'><rect width=1536 height=1024 fill='#c3151f'/><circle cx=560 cy=512 r=256 fill='#fff'/><circle cx=624 cy=512 r=205 fill='#c3151f'/><g transform='translate(882,512) rotate(-90)'><path d='M0,-128 L28.7,-39.5 L121.7,-39.5 L46.5,15.1 L75.2,103.5 L0,48.9 L-75.2,103.5 L-46.5,15.1 L-121.7,-39.5 L-28.7,-39.5Z' fill='#fff'/></g></svg>"
    cek(ay, '/tmp/_b.png', 768, 512); B = cv2.imread('/tmp/_b.png')[..., :3]; cv2.imwrite(OYUN + 'h_bayrak.png', cv2.cvtColor(B, cv2.COLOR_BGR2BGRA))
