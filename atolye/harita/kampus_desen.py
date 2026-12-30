# Kampüs tabelaları: iki sütun, sekiz satır; tek dil: beyaz, petrol, turuncu. Uydurma ad ve kendi yıldız simgemiz
import sys, cv2, numpy as np
from desenler import cek, yipranma, OYUN
P, B, T, G = '#0f4a50', '#f4f2ec', '#e0803f', '#20262b'
SEMA = [('ÖĞRENCİ MERKEZİ', 'kantin • kulüpler • kırtasiye', P, B), ('HAVACILIK VE UZAY', 'fakültesi', G, B), ('MÜHENDİSLİK', 'fakültesi', P, B), ('KÜTÜPHANE', '7 gün 24 saat açık', B, P), ('AMFİ 1', '120 kişilik', G, B), ('LABORATUVARLAR', 'önlük ve gözlük takınız', B, P), ('UÇAK HANGARI', 'eğitim atölyesi', T, B), ('TURİZM', 'fakültesi', P, B),
    ('SİYASAL BİLGİLER', 'fakültesi', G, B), ('YILDIZTEPE', 'üniversitesi', B, P), ('KAMPÜS GİRİŞİ', '', P, B), ('OTOBÜS DURAĞI', 'yerleşke • şehir merkezi', T, B), ('SEYİR TERASI', 'çamlık yolu', P, B), ('KULÜP DUYURULARI', 'satranç • dağcılık • tiyatro', T, B), ('SINAV HAFTASI', 'sessiz olalım', B, T), ('ACİL ÇIKIŞ', '', '#12804a', B)]
YILDIZ = lambda r: "<svg width=150 height=150 viewBox='-50 -50 100 100' style='flex:none'><g fill='none' stroke='%s' stroke-width=5><rect x=-30 y=-30 width=60 height=60 /><rect x=-30 y=-30 width=60 height=60 transform='rotate(45)'/></g><circle r=11 fill='%s'/></svg>" % (r, r)
def ciz():
    ic = "<div style='display:grid;grid-template-columns:1024px 1024px;grid-auto-rows:256px'>"
    for ad, alt, ze, re in SEMA: bz = min(132, 1500 / max(8, len(ad)) * 1.02); ic += f"<div style='background:{ze};color:{re};display:flex;align-items:center;gap:34px;padding:0 44px;border-bottom:14px solid {T if ze != T else P}'>{YILDIZ(re)}<div><div style=\"font:700 {bz}px/1.02 'Oswald';letter-spacing:3px;white-space:nowrap\">{ad}</div>" + (f"<div style=\"font:700 40px/1.3 'Oswald';opacity:.82;letter-spacing:4px;white-space:nowrap\">{alt}</div>" if alt else '') + '</div></div>'
    cek(ic + '</div>', '/tmp/_ktab.png', 2048, 2048); I = cv2.imread('/tmp/_ktab.png')[..., :3]; J, d = yipranma(I, np.random.default_rng(8), .12); cv2.imwrite(OYUN + 'h_ktabela_renk.png', J); O = np.dstack([np.zeros_like(d), .36 + .4 * d, np.ones_like(d)]); cv2.imwrite(OYUN + 'h_ktabela_orm.png', cv2.resize((O * 255).astype(np.uint8), (1024, 1024), interpolation=cv2.INTER_AREA))
if __name__ == '__main__': ciz()
