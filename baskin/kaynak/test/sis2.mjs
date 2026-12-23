// Sisin maç kuralları: ateşi söndürme, el bombasından sonra dolma, mermi deliğinden görme, süre bitimi. node test/sis2.mjs [harita]
import fs from 'fs'; import { Dunya } from '../src/world.js'; import { Nav } from '../src/nav.js'; import { Mac } from '../src/kural.js'; import { SUR } from '../src/ayar.js';
const ad = process.argv[2] || 'tashan', m = JSON.parse(fs.readFileSync(`varlik/${ad}.json`)), w = new Dunya(m.carp), nav = new Nav(Uint8Array.from(fs.readFileSync(`varlik/${ad}.nav`)).buffer); let T = 1000, son = [];
const ok = (a, v, ek = '') => { son.push(!!v); console.log(v ? 'OK  ' : 'HATA', a, ek); };
// Düz ve açık bir yer bul: 6 m boyunca iki yana görüş
let yer = null; for (let i = 0; i < nav.n && !yer; i += 7) { const x = nav.x[i], y = nav.y[i], z = nav.z[i]; let u = true; for (const [a, b] of [[6, 0], [-6, 0]]) { const j = nav.yakin(x + a, y, z + b, 1.5); if (j < 0 || Math.abs(nav.y[j] - y) > .3 || !w.gorur(x, y + 1.4, z, x + a, y + 1.4, z + b)) u = false; } if (u) yer = [x, y, z]; }
const [X, Y, Z] = yer; console.log(ad, 'yer', yer.map(v => v.toFixed(1)).join(' '));
const yeni = () => { const g = [], c = new Mac({ harita: m, dunya: w, nav, ayar: { mod: 'bomba', hedef: 7 }, simdi: () => T, rast: Math.random, gonder: (id, q) => g.push(q) }); const p = c.ekle(1, 'A', 'A'), q = c.ekle(2, 'B', 'S'); c.basla(); T = c.son + 10; c.tik(1 / 30); for (const [k, a] of [[p, -6], [q, 6]]) { k.x = X + a; k.y = Y; k.z = Z; k.yaw = a < 0 ? -Math.PI / 2 : Math.PI / 2; } return { c, g, p, q }; };
const yuru = (c, sn) => { for (let i = 0; i < sn * 30; i++) { T += 1000 / 30; c.tik(1 / 30); } }, bom = (tip, id, x = 0, z = 0, y = .05) => ({ tip, id, kim: 1, x: X + x, y: Y + y, z: Z + z });
{ const { c, g } = yeni(); c.patlat(bom('sis', 10)); yuru(c, 1); c.patlat(bom('molotof', 11, 0, 0, .5)); ok('sisin içine atılan molotof yanmıyor', c.ates.length === 0 && g.some(q => q.t === 'pat' && q.tip === 'bos')); }
{ const { c, g } = yeni(); c.patlat(bom('molotof', 11, 0, 0, .5)); yuru(c, 1); const v = c.ates.length; c.patlat(bom('sis', 10)); ok('yanan ateşi sis söndürüyor', v === 1 && c.ates.length === 0 && g.some(q => q.t === 'sondu' && q.id === 11)); }
{ const { c } = yeni(); c.patlat(bom('molotof', 11, 5.5, 0, .5)); yuru(c, .3); const v = c.ates.length; c.patlat(bom('sis', 10, -3)); ok('uzaktaki ateşe dokunmuyor', v === 1 && c.ates.length === 1); }
{ const { c, p, q } = yeni(); const gor = () => !c.sisten(p, q); ok('sis yokken görüyor', gor()); c.patlat(bom('sis', 10)); yuru(c, 1.5); ok('sis görüşü kesiyor', !gor());
  const o = [p.x, p.y + 1.63, p.z], u = [q.x + 3, q.y + 1.3, q.z]; p.bir = c.yeniS('kurt', p); p.jeton = 4; p.el = {}; c.mesaj(1, { t: 'at', s: 'kurt', u, o }); const l = []; for (let i = 0; i < 12; i++) { l.push(gor() ? 1 : 0); yuru(c, .1); } ok('tüfek mermisi görüş deliği açıyor, sonra kapanıyor', l.slice(0, 4).includes(1) && !l.at(-1), l.join(''));
  c.patHasar = () => { }; c.patlat(bom('he', 12, .3)); const h = []; for (let i = 0; i < 16; i++) { yuru(c, .2); h.push(gor() ? 1 : 0); } ok('el bombası sisi açıyor, sonra doluyor', h.slice(0, 4).includes(1) && !h.at(-1), h.join(''));
  yuru(c, SUR.sis); ok('süre bitince sis kalkıyor', c.duman.length === 0 && gor()); }
console.log(`${son.filter(Boolean).length}/${son.length}`); process.exit(son.every(Boolean) ? 0 : 1);
