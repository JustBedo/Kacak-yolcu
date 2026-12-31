# Kendi dokularımız: kilim desenleri, dükkan tabelaları, duvar yazıları. Tabelalar Chromium ile çizilir (OFL yazı tipleri: /home/user/yazi)
import numpy as np, cv2, subprocess, json, os, sys
OYUN = '/home/user/yeni/oyun/doku/'
def hexr(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
PAL = [['#7e1f1a', '#1c2744', '#e4d6b8', '#c08a35', '#2a1512', '#4d5a34'], ['#1f3550', '#8f2a1e', '#e6dabd', '#b97a2c', '#17140f', '#6d7f6a'], ['#6b2a20', '#d9c69c', '#24382f', '#c4702a', '#1b1210', '#8c9aa0'], ['#a3452a', '#23304a', '#eadfc4', '#d3a24a', '#2b1a14', '#5e6d45']]
def kilim(no, w=88, h=140):
    r = np.random.default_rng(40 + no); P = [hexr(q) for q in PAL[no]]; K = np.zeros((h, w), int); x = np.arange(w) - (w - 1) / 2; y = np.arange(h) - (h - 1) / 2; X, Y = np.meshgrid(x, y); D = np.minimum(np.minimum(np.arange(w)[None], np.arange(w)[::-1][None]).repeat(h, 0), np.minimum(np.arange(h)[:, None], np.arange(h)[::-1][:, None]).repeat(w, 1))
    U = np.where((np.arange(w)[None] == D) | (np.arange(w)[::-1][None] == D), np.arange(h)[:, None] - h / 2 + .5, np.arange(w)[None] - w / 2 + .5) # kenar boyunca yer
    K[:] = 0
    # göbek: kademeli eşkenar dörtgenler
    a, b = w / 2 - 15, [30, 23, 34, 19][no]; yy = (np.abs(Y) + b * (no % 2)) % (2 * b); yy = np.minimum(yy, 2 * b - yy); d = np.floor(np.abs(X) / 2) * 2 / a + np.floor(yy / 2) * 2 / b; H = np.floor(d * 7).astype(int); T = [2, 1, 3, 1, 2, 4, 0, 0][: 8] if no != 2 else [3, 4, 1, 0, 1, 2, 0, 0]; K = np.choose(np.clip(H, 0, 7), T)
    # köşe çengelleri ve küçük yıldızlar
    for sx in (-1, 1):
        for cy in np.arange(-h, h, 2 * b):
            cx = sx * (a - 5); q = np.abs(X - cx) + np.abs(Y - cy - b * (1 - no % 2)); K = np.where((d > 1.) & (q <= 5), np.where(q <= 1, 2, np.where(q % 2 < 1, 3, 1)), K)
    k = (d > .86) & (d < 1.0) & ((np.floor(np.abs(X)) + np.floor(np.abs(Y))) % 4 < 2); K = np.where(k, 5, K)
    # bordürler
    f = D < 15; K = np.where(f, 0, K); z = np.abs((U + 400) % 8 - 4); K = np.where((D >= 4) & (D < 12), np.where(D - 4 < z * 2 - .1, 2 if no != 1 else 3, 1 if no != 2 else 2), K); q = np.abs((U + 400) % 12 - 6) + np.abs(D - 8); K = np.where((D >= 4) & (D < 12) & (q < 3.2), np.where(q < 1.3, 4, 3), K)
    for t, c in ((0, 4), (1, 4), (2, 3), (3, 4), (12, 4), (13, 2), (14, 4)): K = np.where(D == t, c, K)
    C = np.array(P)[K]; C = C * (1 + r.normal(0, .035, (h, 1, 1)) + r.normal(0, .045, (h, w, 1)) + np.repeat(np.repeat(r.normal(0, .05, (h // 10 + 1, 1, 1)), 10, 0)[:h], w, 1)) # iplik ve boya farkı
    S = 6; I = np.repeat(np.repeat(C, S, 0), S, 1); u = (np.arange(w * S) % S + .5) / S; v = (np.arange(h * S) % S + .5) / S; I *= (.80 + .28 * np.sin(np.pi * v) ** .6)[:, None, None] * (.90 + .12 * np.sin(np.pi * u) ** .5)[None, :, None]; g = cv2.resize(r.normal(0, 1, (9, 6)), (w * S, h * S), interpolation=cv2.INTER_CUBIC); I = I * (1 + .05 * g[..., None]); I = I * .90 + 128 * .05
    H_ = 34; A = np.full(I.shape[:2], 255.); fr = np.tile(hexr('#d8c9a6'), (H_, w * S, 1)); t = np.arange(w * S); ip = (.5 + .5 * np.sin(t * 2 * np.pi / 9)) > .35; boy = np.repeat(r.integers(22, H_, w * S // 9 + 1), 9)[: w * S]; m = np.arange(H_)[:, None] < boy[None]; fa = np.where(m & ip[None], 255., 0.); fr = fr * (.75 + .25 * np.sin(t * 2 * np.pi / 9))[None, :, None]
    I = np.concatenate([fr[::-1], I, fr]); A = np.concatenate([fa[::-1], A, fa]); I = np.dstack([I, A]).clip(0, 255).astype(np.uint8); cv2.imwrite(OYUN + f'h_kilim{no + 1}.png', cv2.resize(cv2.cvtColor(I, cv2.COLOR_RGBA2BGRA), (512, 1024), interpolation=cv2.INTER_AREA))
SEMA = [ # ad, alt yazı, yazı tipi, zemin, yazı rengi, çerçeve
    ('Bakırcı Şahan', 'el dövmesi bakır • 1956', 'Lobster', '#7a2a1c', '#f0d9a0', 'cift'), ('KİLİM EVİ', 'halı • kilim • heybe', 'Playfair Display', '#1f3a4a', '#efe3c4', 'cift'), ('Aktar Nuri', 'baharat, şifalı otlar', 'Lobster', '#2f4a2c', '#f2dfa6', 'ince'), ('ÇAY OCAĞI', '', 'Bebas Neue', '#c9b98f', '#6e1f16', 'ince'),
    ('TAŞHAN', '1783', 'Cormorant SC', '#cdb58a', '#2a2018', 'cift'), ('FIRIN', 'taş fırın ekmeği', 'Rye', '#e2d3ae', '#5a2414', 'ince'), ('Berber Kemal', 'saç • sakal', 'Lobster', '#e8e2d2', '#1d3f66', 'serit'), ('BAKKAL', 'Hüseyin Amca', 'Oswald', '#234a63', '#f3ead2', 'ince'),
    ('KUYUMCU', 'gümüş işleri', 'Playfair Display', '#20201f', '#d9b25a', 'cift'), ('Terzi Musa', 'provasız teslim edilmez', 'Lobster', '#dccda6', '#33261c', 'ince'), ('HAN KAHVESİ', '', 'Rye', '#4a2c1a', '#ecd6a2', 'cift'), ('Semerci Harun', 'eyer • koşum • kemer', 'Playfair Display', '#8a5a2c', '#f6e8c6', 'ince'),
    ('ANTİKA', 'alınır satılır', 'Cormorant SC', '#3a4436', '#e6d3a0', 'cift'), ('SAHAF', 'eski kitap, plak', 'Playfair Display', '#e0d2ac', '#3f1d18', 'ince'), ('DEMİRCİ', 'Usta Batuhan', 'Oswald', '#38393b', '#d6d0c2', 'ince'), ('Lokanta', 'günlük tencere yemekleri', 'Lobster', '#a83a22', '#f7ecd0', 'serit'),
    ('ECZANE', 'ilaç • merhem • şurup', 'Oswald', '#efe9db', '#a8231c', 'cift'), ('Kasap Furkan', 'günlük kesim', 'Lobster', '#efe4d2', '#8c1f1a', 'serit'), ('SAATÇİ', 'tamir • kordon • pil', 'Playfair Display', '#1d2b26', '#d8b767', 'cift'), ('KUNDURACI', 'el dikişi ayakkabı', 'Oswald', '#5b3a21', '#f0dfba', 'ince'),
    ('Çömlekçi Hacer', 'küp • testi • güveç', 'Lobster', '#b9724a', '#2f150b', 'ince'), ('NALBUR', 'çivi • boya • kilit', 'Bebas Neue', '#cf9d33', '#1f1d19', 'ince'),
    ('KAPALIÇARŞI', '1461', 'Cormorant SC', '#1d4a33', '#e0b95c', 'cift'), ('SARNIÇ', 'yer altı su sarayı', 'Cormorant SC', '#4a2417', '#ecd0a0', 'cift'), ('KARAKÖY İSKELESİ', 'Eminönü • Üsküdar • Kadıköy', 'Oswald', '#f0ebdd', '#1d3f66', 'cift'), ('BALIK EKMEK', 'tarihi Haliç lezzeti', 'Lobster', '#a3231c', '#f7e6b8', 'cift'), ('SİMİT', 'taze, çıtır', 'Lobster', '#c33a22', '#fbe9b4', 'ince'), ('NOSTALJİ', 'meydan hattı', 'Bebas Neue', '#e6d8ae', '#7c1512', 'ince'), ('KULE - MEYDAN', '', 'Bebas Neue', '#17181a', '#f1e6c4', 'ince')]
SATIR = 16 # tabela dokusundaki satır sayısı (iki sütun)
def html(ic, w, h, zemin='transparent'):
    f = ''; Y = '/home/user/yazi/'
    for d, ad, ag in (('lobster', 'Lobster', (400,)), ('playfair-display', 'Playfair Display', (900,)), ('bebas-neue', 'Bebas Neue', (400,)), ('rye', 'Rye', (400,)), ('oswald', 'Oswald', (700,)), ('cormorant-sc', 'Cormorant SC', (700,))):
        for a in ag:
            for alt, ar in (('latin', 'U+0000-00FF,U+2022'), ('latin-ext', 'U+0100-024F')): f += f"@font-face{{font-family:'{ad}';src:url('file://{Y}{d}/{d}-{alt}-{a}-normal.woff2');unicode-range:{ar};}}\n"
    return f"<!doctype html><html lang=tr><meta charset=utf-8><style>{f}*{{box-sizing:border-box;margin:0}}body{{width:{w}px;height:{h}px;background:{zemin};overflow:hidden}}</style>{ic}"
def cek(ic, yol, w, h, seffaf=False):
    open('/tmp/_d.html', 'w').write(html(ic, w, h)); js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}},deviceScaleFactor:1}});await p.goto('file:///tmp/_d.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({{path:'{yol}',omitBackground:{'true' if seffaf else 'false'}}});await b.close()}})()"
    subprocess.run(['node', '-e', js], check=True, env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))
def yipranma(I, r, guc=1.):
    """boya dökülmesi, solma, akıntı: renk ve pürüz"""
    h, w = I.shape[:2]; n = lambda k: cv2.resize(r.random((k, k)).astype('f4'), (w, h), interpolation=cv2.INTER_CUBIC); a = n(9) * .5 + n(40) * .3 + n(170) * .2; b = n(500); s = cv2.GaussianBlur(cv2.resize(r.random((8, w // 3)).astype('f4'), (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 1.5); dok = np.clip((a + b * .28 - .845) * 9, 0, 1) * guc; J = I.astype('f4'); alt = np.array([58, 70, 84], 'f4') * (.8 + .4 * b[..., None]); J = J * (1 - .10 * n(14)[..., None]) * (1 - .22 * np.clip(s - .55, 0, 1)[..., None] * 2) + 6; J = J * (1 - dok[..., None]) + alt * dok[..., None]; return J.clip(0, 255).astype(np.uint8), dok
def tabelalar():
    ic = "<div style='display:grid;grid-template-columns:1024px 1024px;grid-auto-rows:256px'>"
    for ad, alt, yt, ze, re, ce in SEMA:
        bz = {'Lobster': 132, 'Playfair Display': 118, 'Bebas Neue': 158, 'Rye': 116, 'Oswald': 122, 'Cormorant SC': 142}[yt]; ls = {'Bebas Neue': 14, 'Cormorant SC': 22, 'Oswald': 14, 'Playfair Display': 6}.get(yt, 2); bz = bz if len(ad) < 12 else bz * .86; kn = f'border:5px solid {re};outline:3px solid {re};outline-offset:-20px;' if ce == 'cift' else f'border:4px solid {re};' if ce == 'ince' else f'border-top:22px solid {re};border-bottom:22px solid {re};'
        ic += f"<div style='background:{ze};padding:14px'><div style='width:100%;height:100%;{kn}display:flex;flex-direction:column;align-items:center;justify-content:center;color:{re}'><div style=\"font:{'900' if yt == 'Playfair Display' else '700' if yt in ('Oswald', 'Cormorant SC') else '400'} {bz if not alt else bz * .86}px/1 '{yt}';letter-spacing:{ls}px;white-space:nowrap\">{ad}</div>" + (f"<div style=\"font:700 29px/1.3 'Cormorant SC';text-transform:uppercase;letter-spacing:5px;margin-top:6px;white-space:nowrap\">{alt}</div>" if alt else '') + '</div></div>'
    cek(ic + '</div>', '/tmp/_tab.png', 2048, 256 * SATIR); I = cv2.imread('/tmp/_tab.png')[..., :3]; r = np.random.default_rng(4); J, d = yipranma(I, r, .82); cv2.imwrite(OYUN + 'h_tabela_renk.png', J); O = np.dstack([np.zeros_like(d), .42 + .4 * d, np.ones_like(d)]); cv2.imwrite(OYUN + 'h_tabela_orm.png', cv2.resize((O * 255).astype(np.uint8), (1024, 128 * SATIR), interpolation=cv2.INTER_AREA))
if __name__ == '__main__':
    if 'tabela' not in sys.argv: [kilim(i) for i in range(4)]
    tabelalar()
