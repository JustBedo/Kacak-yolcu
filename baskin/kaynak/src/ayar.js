// Oyunun bütün sayıları: silahlar, para, süreler.
import { U } from './world.js';
export const SURUM = 8;
// desen: atış numarasına göre birikimli sekme (derece): [atış, sağ, yukarı]
const desen = (n, k) => { const o = []; for (let i = 0; i < n; i++) { let j = 0; while (j < k.length - 2 && k[j + 1][0] < i) j++; const a = k[j], b = k[j + 1], t = Math.min(1, Math.max(0, (i - a[0]) / (b[0] - a[0]))), s = t * t * (3 - 2 * t); o.push([a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s]); } return o; };
const T = (ad, tur, fiyat, hasar, zirh, rpm, sar, yed, dol, hiz, o) => ({ ad, yuva: tur === 'tabanca' ? 2 : 1, tur, fiyat, hasar, zirh, rpm, sar, yed, dol, hiz, odul: 300, ...o });
// sap: ayakta, çömelik, hareketli(ek), havada(ek), atış başına(ek) sapma [binde bir radyan]; top: toparlanma sn
// yed: yedek şarjör sayısı (tekTek silahlarda fişek). Yarım şarjör değişince içindeki mermi gider.
export const SILAH = {
  bicak:    { ad: 'Bıçak', yuva: 3, tur: 'bicak', hasar: 40, zirh: .85, rpm: 120, hiz: 250, odul: 1500, cek: .45 },
  /* tabancalar */
  serce:    T('Serçe', 'tabanca', 200, 30, .47, 400, 20, 3, 2.3, 240, { tk: 'A', mz: .85, sap: [5.6, 4.2, 10, 90, 22], top: .28, itme: .55, cek: .6, del: .6, seri: [3, 1200], acik: 'Sağ tık: üçlü atış', ses: 'tab1' }),
  kumru:    T('Kumru', 'tabanca', 200, 35, .505, 353, 12, 2, 2.2, 240, { tk: 'S', mz: .91, sap: [4.4, 3.4, 11, 95, 26], top: .32, itme: .7, cek: .65, del: .6, sessiz: 1, acik: 'Susturuculu, isabetli', ses: 'sus' }),
  ikiz:     T('İkizler', 'tabanca', 300, 38, .575, 500, 30, 2, 3.77, 240, { mz: .79, sap: [8.4, 6.6, 9, 90, 20], top: .3, itme: .6, cek: .7, del: .6, cift: 1, acik: 'İki tabanca, 30 mermi', ses: 'tab3' }),
  dogan:    T('Doğan', 'tabanca', 300, 38, .64, 400, 13, 3, 2.2, 240, { mz: .85, sap: [6.2, 4.8, 13, 95, 28], top: .33, itme: .85, cek: .6, del: .7, acik: 'Zırha karşı ucuz', ses: 'tab2' }),
  saksagan: T('Saksağan', 'tabanca', 500, 32, .9115, 400, 20, 2, 2.2, 240, { tk: 'S', mz: .81, sap: [6.0, 4.6, 12, 92, 25], top: .3, itme: .75, cek: .6, del: 1, acik: 'Zırhı deler, 20 mermi', ses: 'tab4' }),
  engerek:  T('Engerek', 'tabanca', 500, 33, .906, 500, 18, 3, 2.5, 240, { tk: 'A', mz: .79, sap: [6.6, 5.2, 7, 85, 24], top: .32, itme: .8, cek: .65, del: 1, acik: 'Koşarken de isabetli', ses: 'tab5' }),
  tazi:     T('Tazı', 'tabanca', 500, 31, .7765, 600, 12, 2, 2.7, 240, { mz: .85, odul: 100, oto: 1, sap: [7.4, 5.8, 14, 95, 9], top: .34, itme: .9, cek: 1.1, del: .8, desen: desen(12, [[0, 0, 0], [3, .2, 2.2], [7, .8, 5.0], [11, -.6, 6.4]]), acik: 'Tam otomatik tabanca', ses: 'tab4' }),
  sahin:    T('Şahin', 'tabanca', 700, 53, .932, 267, 7, 3, 2.2, 230, { mz: .85, sap: [4.2, 3.2, 48, 130, 58], top: .62, itme: 2.6, cek: .75, del: 1.2, acik: 'Kafaya tek mermi', ses: 'agir' }),
  boga:     T('Boğa', 'tabanca', 600, 86, .932, 120, 8, 2, 2.3, 180, { mz: .94, sap: [2.6, 2.0, 60, 140, 46], top: .7, itme: 3, cek: .9, del: 1.2, gecik: .2, yelpaze: 1, acik: 'Tetiği ağır altıpatlar', ses: 'agir2' }),
  sok:      { ad: 'Şok', yuva: 3, tur: 'sok', fiyat: 200, hasar: 500, zirh: 1, rpm: 60, sar: 1, yed: 0, hiz: 220, odul: 100, sap: [2, 2, 0, 0, 0], top: .3, itme: .4, cek: .7, del: 0, menzil: 4.6, sarj: 30, sessiz: 1, acik: 'Dibindeki rakibe, 30 saniyede dolar', ses: 'zap' },
  /* orta sınıf */
  ari:      T('Arı', 'smg', 1050, 29, .575, 800, 30, 3, 2.6, 240, { tk: 'A', mz: .80, odul: 600, oto: 1, sap: [9, 7, 15, 60, 2.6], top: .3, cek: .7, del: .6, desen: desen(30, [[0, 0, 0], [6, .3, 2.3], [12, 1.1, 4.0], [18, -.7, 4.7], [24, .6, 5.1], [29, .1, 5.3]]), acik: 'Koşarken de vurur', ses: 'smg' }),
  esek:     T('Eşekarısı', 'smg', 1250, 26, .60, 857, 30, 2, 2.1, 240, { tk: 'S', mz: .87, odul: 600, oto: 1, sap: [8.2, 6.4, 14, 58, 2.4], top: .29, cek: .7, del: .6, desen: desen(30, [[0, 0, 0], [6, -.2, 2.2], [12, -.9, 3.8], [18, .7, 4.5], [24, -.4, 4.8], [29, .2, 5.0]]), acik: 'Hafif, çok hızlı atar', ses: 'smg3' }),
  kostebek: T('Köstebek', 'smg', 1200, 35, .65, 667, 25, 3, 3.5, 230, { mz: .75, odul: 600, oto: 1, sap: [8.4, 6.6, 19, 66, 2.8], top: .32, cek: .75, del: .8, desen: desen(25, [[0, 0, 0], [6, .2, 2.6], [12, -.6, 4.4], [18, .8, 5.1], [24, -.3, 5.4]]), acik: 'Yakında güçlü', ses: 'smg4' }),
  akrep:    T('Akrep', 'smg', 1400, 30, .625, 750, 30, 3, 3.1, 220, { mz: .85, odul: 600, oto: 1, sap: [8.0, 6.2, 18, 62, 2.4], top: .3, cek: .75, del: .7, desen: desen(30, [[0, 0, 0], [7, .4, 2.4], [14, -.7, 4.1], [21, .5, 4.7], [29, -.2, 5.0]]), acik: 'Dengeli', ses: 'smg3' }),
  baykus:   T('Baykuş', 'smg', 1400, 28, .625, 750, 30, 3, 3.0, 235, { mz: .85, odul: 600, oto: 1, sessiz: 1, sap: [7.8, 6.0, 15, 60, 2.4], top: .3, cek: .75, del: .6, desen: desen(30, [[0, 0, 0], [7, -.3, 2.2], [14, .6, 3.8], [21, -.5, 4.4], [29, .2, 4.7]]), acik: 'Susturuculu', ses: 'sus2' }),
  kunduz:   T('Kunduz', 'smg', 1300, 27, .63, 750, 64, 2, 2.4, 240, { mz: .8, odul: 600, oto: 1, sap: [9.2, 7.2, 14, 60, 2.2], top: .31, cek: .75, del: .6, desen: desen(64, [[0, 0, 0], [8, .3, 2.3], [18, -.9, 4.0], [30, .9, 4.6], [44, -.7, 4.9], [63, .3, 5.1]]), acik: '64 mermilik şarjör', ses: 'smg4' }),
  kirkayak: T('Kırkayak', 'smg', 2350, 26, .69, 857, 50, 2, 3.3, 230, { mz: .86, oto: 1, sap: [9, 7, 20, 70, 2.1], top: .32, cek: .8, del: .7, desen: desen(50, [[0, 0, 0], [7, -.3, 2.4], [15, .9, 3.9], [24, -.9, 4.5], [33, .8, 4.8], [42, -.5, 5.0], [49, .2, 5.1]]), acik: '50 mermi, hızlı', ses: 'smg2' }),
  kirpi:    T('Kirpi', 'pompali', 1050, 26, .5, 68, 8, 32, .5, 220, { tekTek: 1, sacma: 9, mz: .7, odul: 900, sap: [40, 38, 8, 30, 0], top: .5, itme: 3.4, cek: .8, del: .4, acik: 'Pompalı', ses: 'pomp' }),
  porsuk:   T('Porsuk', 'pompali', 2000, 20, .8, 171, 7, 32, .55, 215, { tekTek: 1, sacma: 6, mz: .7, odul: 600, yari: 1, sap: [42, 40, 8, 30, 0], top: .4, itme: 2.4, cek: .8, del: .4, acik: 'Yarı otomatik', ses: 'pomp2' }),
  koc:      T('Koç', 'pompali', 1300, 30, .75, 71, 5, 3, 2.4, 225, { tk: 'S', sacma: 8, mz: .45, odul: 900, sap: [44, 42, 8, 30, 0], top: .5, itme: 3.4, cek: .8, del: .4, acik: 'Şarjörlü pompalı', ses: 'pomp' }),
  yaban:    T('Yaban', 'pompali', 1100, 32, .75, 71, 7, 32, .5, 210, { tk: 'A', tekTek: 1, sacma: 8, mz: .45, odul: 900, sap: [66, 62, 6, 26, 0], top: .5, itme: 3.8, cek: .75, del: .4, acik: 'Dibinde ölümcül', ses: 'pomp' }),
  ayi:      T('Ayı', 'agir', 1700, 35, .71, 800, 150, 1, 5.7, 150, { mz: .97, oto: 1, sap: [26, 20, 120, 190, -.75], isiA: -20, top: 1.1, cek: 1.1, del: 2, desen: desen(150, [[0, 0, 0], [8, .4, 4.2], [18, -.6, 5.6], [40, .5, 6.0], [70, -.5, 6.1], [110, .4, 6.1], [149, 0, 6.2]]), acik: 'Uzun taradıkça isabet artar', ses: 'mak' }),
  fil:      T('Fil', 'agir', 5200, 32, .8, 750, 100, 2, 5.7, 195, { mz: .97, oto: 1, sap: [6.4, 4.8, 120, 180, 2.6], top: .45, cek: 1.1, del: 2, desen: desen(100, [[0, 0, 0], [6, -.2, 3.4], [14, 1.1, 6.6], [26, -1.2, 7.8], [44, 1.3, 8.2], [70, -1.1, 8.4], [99, .4, 8.5]]), acik: '100 mermilik makineli', ses: 'mak' }),
  /* tüfekler */
  cakal:    T('Çakal', 'tufek', 1800, 30, .775, 667, 35, 4, 3.0, 215, { tk: 'A', mz: .98, oto: 1, sap: [6.2, 4.6, 120, 170, 3.4], top: .4, cek: .85, del: 1.4, desen: desen(35, [[0, 0, 0], [4, .1, 2.5], [9, -.6, 5.8], [14, .9, 7.0], [20, 1.7, 7.4], [25, -.8, 7.7], [34, -1.3, 7.9]]), acik: 'Uygun fiyatlı', ses: 'tuf1' }),
  tilki:    T('Tilki', 'tufek', 1950, 30, .70, 667, 25, 4, 3.3, 220, { tk: 'S', mz: .96, oto: 1, seri: [3, 800], sap: [5.4, 4.0, 125, 170, 3.3], top: .4, cek: .85, del: 1.4, desen: desen(25, [[0, 0, 0], [4, -.1, 2.2], [9, .5, 5.0], [14, -.8, 6.2], [19, .9, 6.6], [24, -.4, 6.8]]), acik: 'Sağ tık: üçlü atış', ses: 'tuf4' }),
  kurt:     T('Kurt', 'tufek', 2700, 36, .775, 600, 30, 3, 2.4, 215, { tk: 'A', mz: .98, oto: 1, sap: [5.6, 4.1, 165, 190, 3.9], top: .42, cek: .85, del: 2, desen: desen(30, [[0, 0, 0], [3, -.1, 2.3], [8, .8, 7.0], [11, -.6, 8.4], [15, -2.5, 8.9], [20, 1.4, 9.1], [23, 2.6, 9.2], [29, -.9, 9.5]]), acik: 'Kaskı bile tek kafa vuruşu', ses: 'tuf2' }),
  pars:     T('Pars', 'tufek', 2900, 33, .70, 667, 30, 4, 3.1, 225, { tk: 'S', mz: .97, oto: 1, sap: [4.5, 3.3, 135, 170, 3.2], top: .4, cek: .85, del: 1.8, desen: desen(30, [[0, 0, 0], [4, .1, 2.3], [9, -.5, 5.6], [13, .5, 6.7], [18, 1.6, 7.1], [23, -1.1, 7.3], [29, -.4, 7.5]]), acik: '30 mermi, sekmesi kolay', ses: 'tuf3' }),
  vasak:    T('Vaşak', 'tufek', 2900, 38, .70, 600, 20, 3, 3.1, 225, { tk: 'S', mz: .99, oto: 1, sessiz: 1, sap: [4.2, 3.1, 130, 168, 2.9], top: .38, cek: .85, del: 1.8, desen: desen(20, [[0, 0, 0], [4, .1, 2.0], [9, -.4, 4.7], [13, .6, 5.7], [19, -.7, 6.1]]), acik: 'Susturuculu, 20 mermi', ses: 'sus3' }),
  sirtlan:  T('Sırtlan', 'tufek', 3000, 30, 1, 545, 30, 3, 2.8, 210, { tk: 'A', mz: .98, oto: 1, sap: [5.2, 3.9, 135, 175, 3.5], sapD: [2.6, 2.0], durbun: [45], tufD: 1, hizD: 150, top: .42, cek: .9, del: 2, desen: desen(30, [[0, 0, 0], [4, -.4, 2.5], [9, -1.4, 5.8], [14, -.6, 7.0], [20, 1.2, 7.4], [29, 1.9, 7.8]]), acik: 'Dürbünlü, zırhı tam deler', ses: 'tuf5' }),
  aslan:    T('Aslan', 'tufek', 3300, 28, .90, 600, 30, 3, 3.8, 220, { tk: 'S', mz: .98, oto: 1, sap: [4.6, 3.4, 130, 172, 3.2], sapD: [2.4, 1.8], durbun: [45], tufD: 1, hizD: 150, top: .4, cek: .9, del: 2, desen: desen(30, [[0, 0, 0], [4, .3, 2.3], [9, 1.1, 5.2], [14, .4, 6.3], [20, -1.0, 6.7], [29, -1.5, 7.1]]), acik: 'Dürbünlü tüfek', ses: 'tuf4' }),
  atmaca:   T('Atmaca', 'nisanci', 1700, 88, .85, 48, 10, 2, 3.7, 230, { mz: .98, sap: [24, 20, 60, 40, 10], sapD: [2.6, 2.1], durbun: [40, 15], top: .7, itme: 1.9, cek: .95, del: 1.6, acik: 'Hafif keskin nişancı', ses: 'nis1' }),
  kartal:   T('Kartal', 'nisanci', 4750, 115, .975, 41, 5, 2, 3.7, 200, { hizD: 100, mz: .99, odul: 100, sap: [62, 52, 90, 200, 20], sapD: [1.6, 1.3], durbun: [40, 10], top: .9, itme: 3.2, cek: 1.15, del: 2.5, acik: 'Gövdeye tek mermi', ses: 'nis2' }),
  akbaba:   T('Akbaba', 'nisanci', 5000, 80, .825, 240, 20, 2, 3.9, 215, { hizD: 120, mz: .98, yari: 1, sap: [46, 40, 90, 200, 14], sapD: [2.2, 1.7], durbun: [40, 15], top: .55, itme: 1.5, cek: 1.1, del: 2.2, acik: 'Otomatik keskin nişancı', ses: 'nis3' }),
  /* el bombaları */
  flas:     { ad: 'Flaş', yuva: 4, tur: 'el', fiyat: 200, hiz: 245, odul: 300, cek: .5, azami: 2, acik: 'Bakanın gözünü alır' },
  sis:      { ad: 'Sis', yuva: 4, tur: 'el', fiyat: 300, hiz: 245, odul: 300, cek: .5, azami: 1, acik: '18 saniye görüşü keser' },
  he:       { ad: 'El bombası', yuva: 4, tur: 'el', fiyat: 300, hiz: 245, odul: 300, cek: .5, azami: 1, acik: 'Patlar, sisi de dağıtır' },
  molotof:  { ad: 'Molotof', yuva: 4, tur: 'el', fiyat: 400, tk: 'A', hiz: 245, odul: 300, cek: .5, azami: 1, acik: '7 saniye yeri yakar' },
  yangin:   { ad: 'Yangın bombası', yuva: 4, tur: 'el', fiyat: 500, tk: 'S', hiz: 245, odul: 300, cek: .5, azami: 1, acik: '7 saniye yeri yakar' },
  yem:      { ad: 'Yem', yuva: 4, tur: 'el', fiyat: 50, hiz: 245, odul: 300, cek: .5, azami: 1, acik: 'Sahte silah sesi çıkarır' },
  c4:       { ad: 'Bomba', yuva: 5, tur: 'c4', hiz: 250, odul: 0, cek: .6 },
};
// Dışarıdan gelen adlarla bakıldığı için (ör. '__proto__') bu listelerin üst nesnesi yok
export const SIL = Object.keys(SILAH); SIL.forEach((k, i) => { SILAH[k].id = k; SILAH[k].no = i; });
export const ELLER = ['he', 'flas', 'sis', 'molotof', 'yangin', 'yem'], EL_AZAMI = 4;
// Yakıcı bombaların ikisi de aynı davranır
export const elTur = t => t === 'yangin' ? 'molotof' : t;
export const EKIP = {
  yelek: { ad: 'Yelek', fiyat: 650, acik: 'Gövde zırhı' }, kask: { ad: 'Yelek ve kask', fiyat: 1000, acik: 'Kafayı da korur' }, kit: { ad: 'Çözme kiti', fiyat: 400, tk: 'S', acik: '10 yerine 5 saniyede çöz' },
};
// Satın alma menüsü: her sütunda en çok 5 satır. Tabanca, orta sınıf ve tüfekleri oyuncu kendi seçer (teçhizat).
export const TUR_AD = { ekip: 'Teçhizat', tab: 'Tabanca', orta: 'Orta sınıf', tuf: 'Tüfek', el: 'El bombası' };
export const HAVUZ = {
  tab: ['serce', 'kumru', 'ikiz', 'dogan', 'saksagan', 'engerek', 'tazi', 'sahin', 'boga'],
  orta: ['ari', 'esek', 'kostebek', 'akrep', 'baykus', 'kunduz', 'kirkayak', 'kirpi', 'porsuk', 'koc', 'yaban', 'ayi', 'fil'],
  tuf: ['cakal', 'tilki', 'kurt', 'pars', 'vasak', 'sirtlan', 'aslan', 'atmaca', 'kartal', 'akbaba'],
};
export const havuz = (tur, tk) => HAVUZ[tur].filter(s => !SILAH[s].tk || SILAH[s].tk === tk);
export const TEC0 = {
  A: { tab: ['serce', 'ikiz', 'dogan', 'engerek', 'sahin'], orta: ['ari', 'kostebek', 'kirkayak', 'kirpi', 'ayi'], tuf: ['cakal', 'kurt', 'sirtlan', 'atmaca', 'kartal'] },
  S: { tab: ['kumru', 'ikiz', 'dogan', 'saksagan', 'sahin'], orta: ['esek', 'baykus', 'kirkayak', 'porsuk', 'ayi'], tuf: ['tilki', 'pars', 'vasak', 'atmaca', 'kartal'] },
};
// Bozuk ya da eksik teçhizatı düzeltir
export function tecDuz(t) { const o = {}; for (const tk of ['A', 'S']) { o[tk] = {}; for (const u of ['tab', 'orta', 'tuf']) { const h = havuz(u, tk), l = [...new Set((t?.[tk]?.[u] || []).filter(s => h.includes(s)))].slice(0, 5); for (const s of [...TEC0[tk][u], ...h]) if (l.length < 5 && !l.includes(s)) l.push(s); const b = tk === 'A' ? 'serce' : 'kumru'; if (u === 'tab') { const i = l.indexOf(b); if (i > 0) l.splice(i, 1); if (i) l.unshift(b); } o[tk][u] = l.slice(0, 5); } } return o; }
export const magaza = (t, tk, mod) => [['ekip', ['yelek', 'kask', 'sok', 'kit'].filter(s => s !== 'kit' || tk === 'S')], ['tab', t[tk].tab], ['orta', t[tk].orta], ['tuf', t[tk].tuf], ['el', ['flas', 'sis', 'he', tk === 'A' ? 'molotof' : 'yangin', 'yem']]];
// Kaplamalar ve bıçaklar: hepsi herkese açık, yalnızca görünüş
export const KAP = ['Fabrika', 'Çini', 'Kilim', 'Ebru', 'Çöl', 'Orman', 'Derin deniz', 'Nar', 'Altın', 'Buz', 'Neon', 'Gece', 'Bakır'];
export const BICAK = { '': 'Kamp bıçağı', sungu: 'Süngü', kerambit: 'Kerambit', kelebek: 'Kelebek', yatagan: 'Yatağan', hancer: 'Hançer' };
for (const o of [SILAH, EKIP, BICAK]) Object.setPrototypeOf(o, null);
export const KAPLI = SIL.filter(s => ![4, 5].includes(SILAH[s].yuva));
// Dışarıdan gelen görünüş bilgisini temizler: {b: bıçak, k: {silah: kaplama}}
export function kozDuz(z) { const o = { b: typeof z?.b === 'string' && BICAK[z.b] ? z.b : '', k: {} }; for (const s of KAPLI) { const v = z?.k?.[s]; if (Number.isInteger(v) && v > 0 && v < KAP.length) o.k[s] = v; } return o; }
export const PARA = { bas: 800, azami: 16000, kazan: 3250, bomba: 3500, kayip: [1400, 1900, 2400, 2900, 3400], kurdu: 600, kuran: 300, cozen: 300 };
// Hücum'un parası: kaybeden daha çok alır, üst sınır düşük
export const PARA_H = { ...PARA, azami: 10000, kazan: 3500, kayip: [2100, 2850, 3600, 4350, 5100], kule: 300 };
/* Oyun türleri. ffa: herkes rakip, dogar: ölen geri doğar (tur yok), para: para ve mağaza var, hedefli: kazanmak için tur sayısı seçilir,
   don ve sure: dondurma ve tur süresi (sn), bomba: el bombası sınırı, tk: takım adları, yarim: devrede takımlar yer değiştirir, c4: bombayı bir saldırgan taşır */
export const MOD = {
  bomba: { ad: 'Bomba', acik: 'Saldırı bombayı kurar, savunma engeller', para: 1, c4: 1, hedefli: 1, yarim: 1 },
  hucum: { ad: 'Hücum', acik: 'Kuleyi alan bir arena ilerler, rakip kaleyi alan kazanır', para: 1, don: 12, sure: 40, bomba: 1, tk: { A: 'Batı', S: 'Doğu' } },
  geri: { ad: 'Geri alma', acik: 'Bomba kurulu başlar. Saldırı korur, savunma çözer', hedefli: 1, yarim: 1, don: 8 },
  yaris: { ad: 'Silah yarışı', acik: 'Her iki öldürmede yeni silah gelir, sonuncusu altın bıçak', dogar: 1, tk: { A: 'Turuncu', S: 'Mavi' } },
  dm: { ad: 'Ölüm maçı', acik: 'Herkes tek başına, 30 öldürme yapan kazanır', dogar: 1, ffa: 1 },
};
export const tkAd = (tk, mod) => MOD[mod]?.tk?.[tk] || TKAD[tk];
// Uzatma: yarı kaç tur sürer, yarı başında kaç para verilir
export const uzYari = hedef => hedef > 4 ? 3 : 2, UZ_PARA = 10000;
// Hücum: maçı alan tur sayısı, kuleyi alma süresi, rakip bitince kuleye kalan süre (arena, kale), kale turunun süresi
export const HUC = { tur: 8, al: 2.5, say: 8, sayK: 14, sureK: 60 };
// Satın alma bölgesi: Hücum'da oynanan arenanın iki ucu, ötekilerde haritanın kendi bölgesi
export const alimYeri = (m, tk, ar) => { const k = ar === undefined ? null : m.arena?.[ar]?.k; return k ? tk === 'A' ? [k[0], k[1], k[0] + 5, k[3]] : [k[2] - 5, k[1], k[2], k[3]] : m.alim[tk]; };
// Silah yarışının sırası: her gruptan bu kadar silah seçilir, en son bıçak
export const YARIS = [[['kartal', 'akbaba', 'atmaca'], 2], [['kurt', 'pars', 'vasak', 'sirtlan', 'aslan', 'cakal', 'tilki'], 3], [['fil', 'ayi'], 1], [['ari', 'esek', 'kostebek', 'akrep', 'baykus', 'kunduz', 'kirkayak'], 3], [['serce', 'kumru', 'ikiz', 'dogan', 'saksagan', 'engerek', 'tazi', 'sahin', 'boga'], 4], [['kirpi', 'porsuk', 'koc', 'yaban'], 2]], YARIS_SURE = 720;
// Geri alma kartları: [ad, eşyalar, takımda en çok kaç kişi]. tab: yarının ilk turu, tam: ötekiler. Savunmanın çözme kiti hep vardır.
export const KART = {
  tab: {
    A: [['Engerekçi', ['engerek', 'yelek', 'flas']], ['Şahinci', ['sahin', 'yelek', 'he']], ['Çift tabanca', ['ikiz', 'yelek', 'molotof']], ['Gözcü', ['dogan', 'kask', 'sis']], ['Tazıcı', ['tazi', 'yelek', 'flas']], ['Ağır el', ['boga', 'yelek', 'he']]],
    S: [['Saksağancı', ['saksagan', 'yelek', 'flas']], ['Şahinci', ['sahin', 'yelek', 'he']], ['Sessiz', ['kumru', 'kask', 'sis', 'flas']], ['Çift tabanca', ['ikiz', 'yelek', 'yangin']], ['Gözcü', ['dogan', 'kask', 'sis']], ['Tazıcı', ['tazi', 'yelek', 'flas']]],
  },
  tam: {
    A: [['Tüfekçi', ['kurt', 'dogan', 'kask', 'flas', 'he']], ['Dürbünlü', ['sirtlan', 'kask', 'molotof']], ['Keskin nişancı', ['kartal', 'engerek', 'kask', 'flas'], 1], ['Baskıncı', ['kirkayak', 'kask', 'molotof', 'flas', 'flas']], ['Makineci', ['fil', 'kask'], 1], ['Pusucu', ['porsuk', 'engerek', 'kask', 'he', 'flas']], ['Tetikçi', ['cakal', 'sahin', 'kask', 'he', 'sis', 'molotof']], ['Çevik nişancı', ['atmaca', 'sahin', 'kask', 'flas', 'flas']]],
    S: [['Tüfekçi', ['pars', 'dogan', 'kask', 'flas', 'he']], ['Sessiz tüfek', ['vasak', 'kask', 'sis', 'flas']], ['Dürbünlü', ['aslan', 'kask', 'yangin']], ['Keskin nişancı', ['kartal', 'saksagan', 'kask', 'flas'], 1], ['Baskıncı', ['kirkayak', 'kask', 'sis', 'flas', 'flas']], ['Kapı kıran', ['koc', 'saksagan', 'kask', 'sis', 'flas', 'he']], ['Tetikçi', ['tilki', 'sahin', 'kask', 'he', 'sis', 'yangin']], ['Çevik nişancı', ['atmaca', 'sahin', 'kask', 'flas', 'flas']]],
  },
};
export const SUR = { don: 8, satin: 20, tur: 100, c4: 40, kur: 3.2, coz: 10, kit: 5, son: 5.5, ara: 7, sis: 18, ates: 7, el: 1.6, dogum: 2.5, koruma: 1.5, yem: 15 };
export const BOLGE = ['kafa', 'gövde', 'karın', 'bacak', 'kol'], CARPAN = [4, 1, 1.25, .75, 1];
export const TKAD = { A: 'Saldırı', S: 'Savunma', I: 'İzleyici' };
// Takım arkadaşlarının radarda ve işaretlerdeki rengi
export const TKM = ['#f5d547', '#c792f2', '#72d66a', '#62b7f7', '#f59a4a', '#e6e0cc'];
export const TKR = { A: '#e8742c', S: '#4a9fd8', I: '#b9b6a8' };
// Önce ilk 10 ad dağıtılır, onlar bitince yaygın adlar gelir
export const BOTAD = ['Hüseyin abi', 'Musa', 'Razıkou', 'Abdülmecid', 'Abdırahman', 'Harun', 'Batuhan', 'Bedirhan', 'Furkan', 'Awil Mawel', 'Mehmet', 'Mustafa', 'Ahmet', 'Ali', 'Hasan', 'İbrahim', 'İsmail', 'Osman', 'Yusuf', 'Murat', 'Ömer', 'Ramazan'], BOTAD_ILK = 10;
export const DM_SURE = 480, DM_HEDEF = 30;
export function menzilHasar(s, m) { return s.hasar * Math.pow(s.mz ?? 1, m / (500 * U)); }
// Zırh hesabı: {can, zirh}
export function zirhla(h, oran, zirh, korunur) { if (!korunur || zirh <= 0) return [Math.round(h), 0]; let c = h * oran, z = (h - c) * .5; if (z > zirh) { z = zirh; c = h - z * 2; } return [Math.round(c), Math.ceil(z)]; }
// Atış sapması (radyan)
export function sapma(s, g, hizO, durb, isi) {
  if (!s.sap) return 0; const [a, c, h, hv] = s.sap; let q = durb && s.sapD ? (g.cuk > .5 ? s.sapD[1] : s.sapD[0]) : (g.cuk > .5 ? c : a);
  if (!g.yer) q += hv; else { const k = Math.min(1, Math.max(0, (hizO - .34) / .61)); if (k > 0) q += h * Math.pow(k, .25) * (g.cuk > .5 ? .5 : 1); } return Math.max(1, q + isi) / 1000;
}
