// İki takımın doğma noktaları birbirini görüyor mu?  node araclar/dogus.mjs [harita...]
// Göz (çömelme, ayakta, zıplama) ve hedef gövde ±0,5 m kaydırılarak bakılır; ayrıca duvarı delen mermi denenir.
import fs from 'fs'; import { Dunya } from '../src/world.js'; import { tetik } from '../src/isabet.js'; import { SILAH } from '../src/ayar.js'; import { Nav } from '../src/nav.js';
const hep = fs.readdirSync('araclar/haritalar').map(f => f.replace('.mjs', '')), ist = process.argv.slice(2); let kotu = 0;
for (const ad of ist.length ? ist : hep) {
  const m = JSON.parse(fs.readFileSync(`varlik/${ad}.json`)), w = new Dunya(m.carp), nav = new Nav(Uint8Array.from(fs.readFileSync(`varlik/${ad}.nav`)).buffer), KAY = [[0, 0], [.5, 0], [-.5, 0], [0, .5], [0, -.5]];
  for (const b of m.arena || [{ ad: '', A: m.dogA, S: m.dogS }]) {
    const say = { ayakta: 0, zip: 0, del: 0 }, ornek = [], hata = [], hepsi = [...b.A.map(p => ['A', p]), ...b.S.map(p => ['S', p])];
    const bak = (a, h, goz) => { for (const [kx, kz] of KAY) for (const [hx, hz] of KAY) for (const y of [.15, .95, 1.6, 1.8]) if (w.gorur(a[0] + kx, a[1] + goz, a[2] + kz, h[0] + hx, h[1] + y, h[2] + hz)) return true; return false; };
    for (const a of b.A) for (const s of b.S) { const y = [[a, s], [s, a]], g = y.some(([p, q]) => bak(p, q, 1.63) || bak(p, q, 1.17)), z = g || y.some(([p, q]) => bak(p, q, 3.05)); if (g) say.ayakta++; if (z) say.zip++; if (g && ornek.length < 4) ornek.push(`${a[0]},${a[2]} ~ ${s[0]},${s[2]}`);
      if (!g) for (const [p, q] of y) for (const h of [1.12, 1.6]) { const dx = q[0] - p[0], dy = h - 1.63 + q[1] - p[1], dz = q[2] - p[2], r = tetik(w, [{ id: 1, x: q[0], y: q[1], z: q[2], yaw: 0, egik: false, canli: true }], [p[0], p[1] + 1.63, p[2]], Math.atan2(-dx, -dz), Math.atan2(dy, Math.hypot(dx, dz)), SILAH.kartal, 0, () => .5); if (r.h?.length) { say.del++; break; } } }
    hepsi.forEach(([t, p], i) => { if (w.dolu(p[0], p[1] + .95, p[2], .38, .9, .38, true)) hata.push(`${t} ${p.slice(0, 3)} duvarın içinde`); if (w.tara(p[0], p[1] + .3, p[2], p[0], p[1] - .3, p[2], .1, .05, .1, true).t >= 1) hata.push(`${t} ${p.slice(0, 3)} boşlukta`); const j = nav.yakin(p[0], p[1], p[2], 1); if (j < 0) hata.push(`${t} ${p.slice(0, 3)} yola bağlı değil`); const al = b.k || m.alim[t]; if (p[0] < al[0] || p[0] > al[2] || p[2] < al[1] || p[2] > al[3]) hata.push(`${t} ${p.slice(0, 3)} alım yerinin dışında`); hepsi.forEach(([u, q], j) => { if (j > i && Math.hypot(p[0] - q[0], p[2] - q[2]) < 1.2) hata.push(`${t} ${p.slice(0, 3)} ile ${u} ${q.slice(0, 3)} çok yakın`); }); });
    if (say.ayakta || say.del || hata.length) kotu++; console.log(`${ad} ${b.ad || ''}: ${b.A.length}x${b.S.length} çiftten gören ${say.ayakta}, zıplayınca gören ${say.zip}, duvardan vuran ${say.del}${ornek.length ? '  örnek ' + ornek.join(' | ') : ''}${hata.length ? '\n   ' + hata.join('\n   ') : ''}`);
  }
}
process.exitCode = kotu ? 1 : 0;
