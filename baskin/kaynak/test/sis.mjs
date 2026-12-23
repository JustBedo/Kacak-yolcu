// node test/sis.mjs [harita]  -> sis hesabının hızı, hacmi, sızıntısı ve delik davranışı
import fs from 'fs'; import { Dunya } from '../src/world.js'; import { Nav } from '../src/nav.js'; import { Sis, SG, SX, SY, SZ } from '../src/sis.js';
const hs = process.argv[2] ? [process.argv[2]] : ['tashan', 'liman', 'metro', 'cati', 'kapadokya', 'gokdelen', 'yayla', 'santral', 'hamam', 'kale'];
for (const ad of hs) {
  const m = JSON.parse(fs.readFileSync(`varlik/${ad}.json`)), w = new Dunya(m.carp), nav = new Nav(Uint8Array.from(fs.readFileSync(`varlik/${ad}.nav`)).buffer); let t = 5; const r = () => { t = (t * 16807) % 2147483647; return t / 2147483647; };
  let sn = 0, enS = 0, hac = 0, en = 1e9, siz = 0, yar = [], bos = 0, adS = 0, enA = 0; const ON = 60;
  for (let q = 0; q < ON; q++) {
    const i = Math.floor(r() * nav.n), x = +nav.x[i].toFixed(2), y = +(nav.y[i] + .05).toFixed(2), z = +nav.z[i].toFixed(2); const t0 = performance.now(), s = new Sis(w, x, y, z), t1 = performance.now(); sn += t1 - t0; enS = Math.max(enS, t1 - t0); if (s.bos) { bos++; continue; }
    hac += s.k.l.length * SG ** 3; en = Math.min(en, s.k.l.length); yar.push(Math.max(s.k.b[0] - s.k.a[0], s.k.b[2] - s.k.a[2]) / 2);
    for (let k = 0; k < 70; k++) s.ilerle(1 / 60); const t2 = performance.now(); for (let k = 0; k < 12; k++) { const a = r() * 6.28; s.del(x - Math.cos(a) * 9, y + 1.4, z - Math.sin(a) * 9, x + Math.cos(a) * 9, y + 1.2, z + Math.sin(a) * 9, .36); } s.patlat(x + 1, y, z); s.ilerle(1 / 60); const t3 = performance.now(); adS += t3 - t2; enA = Math.max(enA, t3 - t2);
    // merkezden görünmeyen (duvar arkası) ama yakın hücre dolduysa: geodezik yol var mı bak (yol uzunluğu / kuş uçuşu)
    for (const a of s.k.l) { const X = s.k.ox + (a % SX + .5) * SG, Y = s.k.oy + ((a / SX | 0) % SY + .5) * SG, Z = s.k.oz + ((a / (SX * SY) | 0) + .5) * SG; if (w.dolu(X, Y, Z, .001, .001, .001, false)) siz++; }
  }
  console.log(ad.padEnd(10), 'hesap ort', (sn / ON).toFixed(1), 'en', enS.toFixed(1), 'ms, delik+patlama ort', (adS / ON).toFixed(1), 'en', enA.toFixed(1), 'ms, hacim', (hac / ON).toFixed(0), 'm3, en az hücre', en, 'yarıçap', (yar.reduce((a, b) => a + b, 0) / yar.length).toFixed(1), Math.max(...yar).toFixed(1), 'boş', bos, 'katı içinde', siz);
}
// Görüş: açık alanda ortadan geçen ışın kapalı mı, delinince açılıyor mu, ne kadar sonra kapanıyor
const w = new Dunya([{ a: [-50, -1, -50], b: [50, 0, 50], m: 0 }]), s = new Sis(w, 0, .05, 0); for (let k = 0; k < 80; k++) s.ilerle(1 / 60); const G = () => s.arada(-8, 1.5, .1, 8, 1.5, .1).toFixed(2);
console.log('açık alan: hacim', (s.k.l.length * SG ** 3).toFixed(0), 'kutu', s.k.a, s.k.b, 'aradaki duman', G()); s.del(-8, 1.5, .1, 8, 1.5, .1, .36); let o = []; for (let k = 0; k < 70; k++) { s.ilerle(1 / 60); if (k % 6 === 0) o.push(((k + 1) / 60).toFixed(2) + ':' + G()); } console.log('tüfek deliği', o.join(' '));
s.patlat(0, .1, 0); o = []; for (let k = 0; k < 190; k++) { s.ilerle(1 / 60); if (k % 15 === 0) o.push(((k + 1) / 60).toFixed(2) + ':' + G()); } console.log('el bombası', o.join(' '));
