// Oyunun bütün sayıları: silahlar, para, süreler.
import { U } from './world.js';
export const SURUM = 4;
// desen: atış numarasına göre birikimli sekme (derece): [atış, sağ, yukarı]
const desen = (n, k) => { const o = []; for (let i = 0; i < n; i++) { let j = 0; while (j < k.length - 2 && k[j + 1][0] < i) j++; const a = k[j], b = k[j + 1], t = Math.min(1, Math.max(0, (i - a[0]) / (b[0] - a[0]))), s = t * t * (3 - 2 * t); o.push([a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s]); } return o; };
// sap: ayakta, çömelik, hareketli(ek), havada(ek), atış başına(ek) sapma [binde bir radyan]; top: toparlanma sn
export const SILAH = {
  bicak:    { ad: 'Bıçak', yuva: 3, tur: 'bicak', hasar: 40, zirh: .85, rpm: 120, hiz: 250, odul: 1500, cek: .45 },
  serce:    { ad: 'Serçe', yuva: 2, tur: 'tabanca', fiyat: 200, tk: 'A', hasar: 30, zirh: .47, rpm: 400, sar: 20, yed: 120, dol: 2.2, hiz: 240, mz: .85, odul: 300, sap: [5.6, 4.2, 10, 90, 22], top: .28, itme: .55, cek: .6, del: .6, acik: 'Hızlı tabanca, büyük şarjör', ses: 'tab1' },
  kumru:    { ad: 'Kumru', yuva: 2, tur: 'tabanca', fiyat: 200, tk: 'S', hasar: 35, zirh: .505, rpm: 352, sar: 12, yed: 24, dol: 2.2, hiz: 240, mz: .91, odul: 300, sap: [4.4, 3.4, 11, 95, 26], top: .32, itme: .7, cek: .65, del: .6, sessiz: 1, acik: 'Susturuculu, isabetli tabanca', ses: 'sus' },
  dogan:    { ad: 'Doğan', yuva: 2, tur: 'tabanca', fiyat: 300, hasar: 38, zirh: .64, rpm: 400, sar: 13, yed: 26, dol: 2.2, hiz: 240, mz: .85, odul: 300, sap: [6.2, 4.8, 13, 95, 28], top: .33, itme: .85, cek: .6, del: .7, acik: 'Zırha karşı ucuz tabanca', ses: 'tab2' },
  sahin:    { ad: 'Şahin', yuva: 2, tur: 'tabanca', fiyat: 700, hasar: 53, zirh: .932, rpm: 267, sar: 7, yed: 35, dol: 2.2, hiz: 230, mz: .85, odul: 300, sap: [4.2, 3.2, 48, 130, 58], top: .62, itme: 2.6, cek: .75, del: 1.2, acik: 'Ağır tabanca, kafaya tek mermi', ses: 'agir' },
  ari:      { ad: 'Arı', yuva: 1, tur: 'smg', fiyat: 1200, hasar: 27, zirh: .59, rpm: 830, sar: 30, yed: 120, dol: 2.3, hiz: 240, mz: .83, odul: 600, oto: 1, sap: [9, 7, 16, 60, 2.6], top: .3, cek: .7, del: .6, desen: desen(30, [[0, 0, 0], [6, .3, 2.3], [12, 1.1, 4.0], [18, -.7, 4.7], [24, .6, 5.1], [29, .1, 5.3]]), acik: 'Koşarken de vurur, öldürme parası çift', ses: 'smg' },
  kirkayak: { ad: 'Kırkayak', yuva: 1, tur: 'smg', fiyat: 2350, hasar: 26, zirh: .69, rpm: 857, sar: 50, yed: 100, dol: 3.2, hiz: 230, mz: .86, odul: 300, oto: 1, sap: [9, 7, 22, 70, 2.1], top: .32, cek: .8, del: .7, desen: desen(50, [[0, 0, 0], [7, -.3, 2.4], [15, .9, 3.9], [24, -.9, 4.5], [33, .8, 4.8], [42, -.5, 5.0], [49, .2, 5.1]]), acik: '50 mermilik şarjör', ses: 'smg2' },
  kirpi:    { ad: 'Kirpi', yuva: 1, tur: 'pompali', fiyat: 1050, hasar: 26, zirh: .5, rpm: 68, sar: 8, yed: 32, dol: .52, tekTek: 1, sacma: 9, hiz: 220, mz: .7, odul: 900, sap: [40, 38, 8, 30, 0], top: .5, itme: 3.4, cek: .8, del: .4, acik: 'Dar yerde ölümcül pompalı', ses: 'pomp' },
  cakal:    { ad: 'Çakal', yuva: 1, tur: 'tufek', fiyat: 1900, hasar: 30, zirh: .74, rpm: 666, sar: 30, yed: 90, dol: 3.0, hiz: 217, mz: .97, odul: 300, oto: 1, sap: [6.2, 4.6, 120, 170, 3.4], top: .4, cek: .85, del: 1.4, desen: desen(30, [[0, 0, 0], [4, .1, 2.5], [9, -.6, 5.8], [14, .9, 7.0], [20, 1.7, 7.4], [25, -.8, 7.7], [29, -1.3, 7.9]]), acik: 'Uygun fiyatlı tüfek', ses: 'tuf1' },
  kurt:     { ad: 'Kurt', yuva: 1, tur: 'tufek', fiyat: 2700, tk: 'A', hasar: 36, zirh: .775, rpm: 600, sar: 30, yed: 90, dol: 2.45, hiz: 215, mz: .98, odul: 300, oto: 1, sap: [5.6, 4.1, 165, 190, 3.9], top: .42, cek: .85, del: 2, desen: desen(30, [[0, 0, 0], [3, -.1, 2.3], [8, .8, 7.0], [11, -.6, 8.4], [15, -2.5, 8.9], [20, 1.4, 9.1], [23, 2.6, 9.2], [29, -.9, 9.5]]), acik: 'Kaskı bile tek kafa vuruşu', ses: 'tuf2' },
  pars:     { ad: 'Pars', yuva: 1, tur: 'tufek', fiyat: 2900, tk: 'S', hasar: 33, zirh: .70, rpm: 666, sar: 30, yed: 90, dol: 3.05, hiz: 225, mz: .97, odul: 300, oto: 1, sap: [4.5, 3.3, 135, 170, 3.2], top: .4, cek: .85, del: 1.8, desen: desen(30, [[0, 0, 0], [4, .1, 2.3], [9, -.5, 5.6], [13, .5, 6.7], [18, 1.6, 7.1], [23, -1.1, 7.3], [29, -.4, 7.5]]), acik: 'İsabetli, sekmesi kolay', ses: 'tuf3' },
  atmaca:   { ad: 'Atmaca', yuva: 1, tur: 'nisanci', fiyat: 1700, hasar: 88, zirh: .85, rpm: 48, sar: 10, yed: 90, dol: 3.4, hiz: 230, mz: .98, odul: 300, sap: [24, 20, 60, 40, 10], sapD: [2.6, 2.1], durbun: [40, 15], top: .7, itme: 1.9, cek: .95, del: 1.6, acik: 'Hafif keskin nişancı', ses: 'nis1' },
  kartal:   { ad: 'Kartal', yuva: 1, tur: 'nisanci', fiyat: 4750, hasar: 115, zirh: .975, rpm: 41, sar: 5, yed: 30, dol: 3.65, hiz: 200, hizD: 100, mz: .99, odul: 100, sap: [62, 52, 90, 200, 20], sapD: [1.6, 1.3], durbun: [40, 10], top: .9, itme: 3.2, cek: 1.15, del: 2.5, acik: 'Gövdeye tek mermi', ses: 'nis2' },
  he:       { ad: 'El bombası', yuva: 4, tur: 'el', fiyat: 300, hiz: 245, odul: 300, cek: .5, azami: 1, acik: 'Patlar, 98 hasara kadar' },
  flas:     { ad: 'Flaş', yuva: 4, tur: 'el', fiyat: 200, hiz: 245, odul: 300, cek: .5, azami: 2, acik: 'Bakanın gözünü alır' },
  sis:      { ad: 'Sis', yuva: 4, tur: 'el', fiyat: 300, hiz: 245, odul: 300, cek: .5, azami: 1, acik: '18 saniye görüşü keser' },
  molotof:  { ad: 'Molotof', yuva: 4, tur: 'el', fiyat: 400, hiz: 245, odul: 300, cek: .5, azami: 1, acik: '7 saniye yeri yakar' },
  c4:       { ad: 'Bomba', yuva: 5, tur: 'c4', hiz: 250, odul: 0, cek: .6 },
};
export const SIL = Object.keys(SILAH); SIL.forEach((k, i) => { SILAH[k].id = k; SILAH[k].no = i; });
export const EKIP = {
  yelek: { ad: 'Yelek', fiyat: 650, acik: 'Gövde zırhı' }, kask: { ad: 'Yelek ve kask', fiyat: 1000, acik: 'Kafa vuruşunu da azaltır' }, kit: { ad: 'Çözme kiti', fiyat: 400, tk: 'S', acik: 'Bombayı 10 yerine 5 saniyede çöz' },
};
export const MAGAZA = [['Teçhizat', ['yelek', 'kask', 'kit']], ['Tabanca', ['serce', 'kumru', 'dogan', 'sahin']], ['Orta sınıf', ['ari', 'kirkayak', 'kirpi']], ['Tüfek', ['cakal', 'kurt', 'pars', 'atmaca', 'kartal']], ['El bombası', ['flas', 'sis', 'he', 'molotof']]];
export const PARA = { bas: 800, azami: 16000, kazan: 3250, bomba: 3500, kayip: [1400, 1900, 2400, 2900, 3400], kurdu: 800, kuran: 300, cozen: 300 };
export const SUR = { don: 8, satin: 20, tur: 100, c4: 40, kur: 3.2, coz: 10, kit: 5, son: 5.5, ara: 7, sis: 18, ates: 7, el: 1.6, dogum: 2.5, koruma: 1.5 };
export const BOLGE = ['kafa', 'gövde', 'karın', 'bacak', 'kol'], CARPAN = [4, 1, 1.25, .75, 1];
export const TKAD = { A: 'Saldırı', S: 'Savunma', I: 'İzleyici' };
export const TKR = { A: '#e8742c', S: '#4a9fd8', I: '#b9b6a8' };
export const BOTAD = ['Rıza', 'Şaban', 'Kemal', 'Osman', 'Dursun', 'Temel', 'Hüsnü', 'Cemil', 'Nuri', 'Bekir', 'Sadık', 'Yaşar', 'İdris', 'Fikret'];
export const DM_SURE = 480, DM_HEDEF = 30;
export function menzilHasar(s, m) { return s.hasar * Math.pow(s.mz ?? 1, m / (500 * U)); }
// Zırh hesabı: {can, zirh}
export function zirhla(h, oran, zirh, korunur) { if (!korunur || zirh <= 0) return [Math.round(h), 0]; let c = h * oran, z = (h - c) * .5; if (z > zirh) { z = zirh; c = h - z * 2; } return [Math.round(c), Math.ceil(z)]; }
// Atış sapması (radyan)
export function sapma(s, g, hizO, durb, isi) {
  if (!s.sap) return 0; const [a, c, h, hv] = s.sap; let q = durb && s.sapD ? (g.cuk > .5 ? s.sapD[1] : s.sapD[0]) : (g.cuk > .5 ? c : a);
  if (!g.yer) q += hv; else { const k = Math.min(1, Math.max(0, (hizO - .34) / .61)); if (k > 0) q += h * Math.pow(k, .25) * (g.cuk > .5 ? .5 : 1); } return (q + isi) / 1000;
}
