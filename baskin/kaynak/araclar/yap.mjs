// Kullanım: node araclar/yap.mjs [harita...]  -> cikti/<ad>.pis (pişirici girdisi), varlik/<ad>.bin/.json
import fs from 'fs'; import { carpisma, orgu, cakisma, pisirVerisi, orguVerisi, dekalVerisi } from './yapi.mjs'; import { Dunya } from '../src/world.js'; import './bina.mjs';
const ist = process.argv.slice(2).filter(a => !a.startsWith('-')), hep = fs.readdirSync('araclar/haritalar').map(f => f.replace('.mjs', ''));
for (const ad of ist.length ? ist : hep) {
  const y = (await import(`./haritalar/${ad}.mjs`)).default(), t0 = Date.now(), o = orgu(y, y.yogunluk || 10), k = cakisma(o);
  const c = carpisma(y), al = o.yl.reduce((s, f) => s + f.nw * f.nh, 0);
  console.log(`${ad}: fırça ${y.b.length} (katı ${c.length}), yüz ${o.yl.length}, atılan ${o.atilan}, atlas ${o.atlasW}x${o.atlasH} doluluk %${(al / o.atlasW / o.atlasH * 100).toFixed(0)}, ${Date.now() - t0} ms, çakışma ${k.length}`);
  for (const q of k.slice(0, 40)) console.log('   çakışma', JSON.stringify(q));
  // ışık sondaları: 1.25 m ızgara, 3 kat
  const bb = c.reduce((s, f) => [Math.min(s[0], f.a[0]), Math.min(s[1], f.a[2]), Math.max(s[2], f.b[0]), Math.max(s[3], f.b[2])], [1e9, 1e9, -1e9, -1e9]);
  if (y.sondaAlan) bb.splice(0, 4, ...y.sondaAlan);
  const G = 1.25, nx = Math.ceil((bb[2] - bb[0]) / G), nz = Math.ceil((bb[3] - bb[1]) / G), ys = y.sondaY || [1, 2.6, 4.4], s = []; for (const h of ys) for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) s.push(bb[0] + (i + .5) * G, h, bb[1] + (j + .5) * G);
  fs.writeFileSync(`cikti/${ad}.pis`, pisirVerisi(y, o, s)); const m = orguVerisi(o); fs.writeFileSync(`varlik/${ad}.bin`, m.veri);
  fs.writeFileSync(`varlik/${ad}.json`, JSON.stringify({ ad, baslik: y.baslik, aciklama: y.aciklama, kisi: y.kisi, orgu: m.bas, sonda: { x: bb[0], z: bb[1], g: G, nx, nz, ys }, gun: y.gun, gok: y.gok, sis: y.sis, pozlama: y.pozlama, gokdoku: y.gokdoku, carp: c, dek: dekalVerisi(y, o), dogA: y.dogA, dogS: y.dogS, hedef: y.hedef, yerler: y.yerler, alim: y.alim, rota: y.rota, tut: y.tut, tutOto: y.tutOto, ortam: y.ortam || 'dis', isin: y.isin, isinG: y.isinG, radarKat: y.radarKat, olum: y.olum, arena: y.arena, mod: y.mod, isiklar: y.isiklar || [] }));
}
