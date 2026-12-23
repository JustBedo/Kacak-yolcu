// node araclar/navyap.mjs ad...   -> varlik/<ad>.nav + denetim raporu + kuşbakışı png (cikti/<ad>_nav.ppm)
import fs from 'fs'; import { Dunya, hareket, yeniGovde, H_AYAK, R } from '../src/world.js'; import { Nav } from '../src/nav.js';
const YON = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]];
for (const ad of process.argv.slice(2)) {
  const m = JSON.parse(fs.readFileSync(`varlik/${ad}.json`)), w = new Dunya(m.carp), t0 = Date.now(), G = 0.6, s = m.sonda, x0 = Math.floor(s.x), z0 = Math.floor(s.z), nx = Math.ceil(s.nx * s.g / G) + 1, nz = Math.ceil(s.nz * s.g / G) + 1;
  const d = [], ix = new Map(), anahtar = (a, b) => a * 1000 + b;
  for (let a = 0; a < nx; a++) for (let b = 0; b < nz; b++) {
    const x = x0 + (a + .5) * G, z = z0 + (b + .5) * G; let y = 10.5; const l = [];
    for (let q = 0; q < 90 && y > -4; q++) { const o = w.tara(x, y, z, x, -4, z, 0.05, 0.01, 0.05, true); if (o.ic) { y -= 0.2; continue; } if (o.t >= 1) break; const yy = y + (-4 - y) * o.t - 0.01; if (o.ny > 0.7) { // gövde sığıyor mu
          for (const u of [0.5, 0.22, 0.03]) { const g = w.tara(x, yy + u + H_AYAK / 2, z, x, yy + H_AYAK / 2 - 0.3, z, R, H_AYAK / 2, R, true); if (g.ic) continue; const ye = yy + u - (u + 0.3) * g.t; if (ye - yy < 0.5 && ye > -3 && g.t < 1) l.push(ye); break; } } y = yy - 0.25; }
    const e = []; for (const v of l) if (!e.some(q => Math.abs(q - v) < 0.3)) e.push(v); for (const v of e) { const i = d.length; d.push([a, b, v, x, z]); (ix.get(anahtar(a, b)) || ix.set(anahtar(a, b), []).get(anahtar(a, b))).push(i); }
  }
  // geçişler: gerçek hareket koduyla dene
  const n = d.length, k = new Int16Array(n * 8).fill(-1), tr = new Uint8Array(n * 8), dt = 1 / 64;
  const dene = (i, j, zip) => { const A = d[i], B = d[j], g = yeniGovde(A[3], A[2] + 0.01, A[4]); g.yer = true; const D = Math.hypot(B[3] - A[3], B[4] - A[4]), yaw = Math.atan2(-(B[3] - A[3]), -(B[4] - A[4])); let ey = A[2], hav = 0;
    for (let q = 0; q < (B[2] < A[2] - 0.6 ? 90 : 60); q++) { const r = Math.hypot(B[3] - g.x, B[4] - g.z), ya = Math.atan2(-(B[3] - g.x), -(B[4] - g.z)); hareket(w, g, { ileri: r < 0.06 ? 0 : 1, yan: 0, zipla: zip && q === 0, comel: zip && q > 8 && !g.yer, yuru: r < 0.4, yaw: ya, azami: 4.5 }, dt); if (!g.yer) hav++; if (r < 0.16 && Math.abs(g.y - B[2]) < 0.2 && g.yer) return zip ? 1 : hav > 14 ? 2 : 0; if (r > D + 0.7) return -1; } return -1; };
  for (let i = 0; i < n; i++) for (let c = 0; c < 8; c++) {
    const [a, b, y] = d[i], h = ix.get(anahtar(a + YON[c][0], b + YON[c][1])); if (!h) continue; let en = -1, et = 0;
    for (const j of h.slice().sort((p, q) => Math.abs(d[p][2] - y) - Math.abs(d[q][2] - y))) { const dy = d[j][2] - y; if (dy > 1.38 || dy < -5.4) continue; let t = -1; if (dy < 0.56) t = dene(i, j, false); if (t < 0 && dy > 0.3 && !(c & 1)) t = dene(i, j, true); if (t >= 0) { en = j; et = t; break; } }
    if (en >= 0) { k[i * 8 + c] = en; tr[i * 8 + c] = et; }
  }
  // Saldırı doğuşundan erişilebilenleri tut (geri dönüş de olmalı)
  const buf = (dd, kk, tt) => { const N = dd.length, B = Buffer.alloc(8 + N * 6 + N * 16 + N * 8); B.writeInt16LE(N, 0); B.writeInt16LE(Math.round(G * 100), 2); B.writeInt16LE(x0 * 10, 4); B.writeInt16LE(z0 * 10, 6); dd.forEach((q, i) => { B.writeInt16LE(q[0], 8 + i * 6); B.writeInt16LE(q[1], 10 + i * 6); B.writeInt16LE(Math.round(q[2] * 100), 12 + i * 6); }); for (let i = 0; i < N * 8; i++) B.writeInt16LE(kk[i], 8 + N * 6 + i * 2); for (let i = 0; i < N * 8; i++) B[8 + N * 22 + i] = tt[i]; return B; };
  const nv0 = new Nav(Uint8Array.from(buf(d, k, tr)).buffer), bas = nv0.yakin(...m.dogA[0].slice(0, 3)), ile = new Uint8Array(n), geri = new Uint8Array(n); { const q = [bas]; ile[bas] = 1; while (q.length) { const i = q.pop(); for (let c = 0; c < 8; c++) { const j = k[i * 8 + c]; if (j >= 0 && !ile[j]) { ile[j] = 1; q.push(j); } } } const ters = Array.from({ length: n }, () => []); for (let i = 0; i < n; i++) for (let c = 0; c < 8; c++) if (k[i * 8 + c] >= 0) ters[k[i * 8 + c]].push(i); const r = [bas]; geri[bas] = 1; while (r.length) { const i = r.pop(); for (const j of ters[i]) if (!geri[j]) { geri[j] = 1; r.push(j); } } }
  const yeni = new Int32Array(n).fill(-1), dd = []; let tuzak = []; for (let i = 0; i < n; i++) if (ile[i] && geri[i]) { yeni[i] = dd.length; dd.push(d[i]); } else if (ile[i]) tuzak.push(d[i]);
  const kk = new Int16Array(dd.length * 8).fill(-1), tt = new Uint8Array(dd.length * 8); for (let i = 0; i < n; i++) if (yeni[i] >= 0) for (let c = 0; c < 8; c++) { const j = k[i * 8 + c]; if (j >= 0 && yeni[j] >= 0) { kk[yeni[i] * 8 + c] = yeni[j]; tt[yeni[i] * 8 + c] = tr[i * 8 + c]; } }
  const B = buf(dd, kk, tt); fs.writeFileSync(`varlik/${ad}.nav`, B); const nv = new Nav(Uint8Array.from(B).buffer);
  console.log(`${ad}: düğüm ${n} -> ${dd.length} (${((Date.now() - t0) / 1000).toFixed(1)} sn), zıplama ${tt.filter(v => v === 1).length}, atlama ${tt.filter(v => v === 2).length}, tuzak ${tuzak.length}`, tuzak.length ? JSON.stringify(tuzak.slice(0, 4).map(q => [q[3].toFixed(1), q[2].toFixed(1), q[4].toFixed(1)])) : '');
  const yer = (x, y, z) => { const i = nv.yakin(x, y, z); return i >= 0 && Math.hypot(nv.x[i] - x, nv.z[i] - z) < 1.2 && Math.abs(nv.y[i] - y) < 0.7 ? i : -1; };
  for (const [t, l] of [['A', m.dogA], ['S', m.dogS]]) l.forEach((p, i) => { if (yer(p[0], p[1], p[2]) < 0) console.log('  !! doğuş ağ dışında', t, i, p); if (w.dolu(p[0], p[1] + H_AYAK / 2 + 0.01, p[2], R, H_AYAK / 2, R, true)) console.log('  !! doğuş dolu', t, i, p); });
  for (const h of m.hedef) { const c = [(h.k[0] + h.k[2]) / 2, h.k[4] + 0.2, (h.k[1] + h.k[3]) / 2], j = nv.yakin(...c, 6); const u = q => { const y = nv.yol(nv.yakin(q[0], q[1], q[2]), j); return y ? (nv.uzunluk(y) / 5.5).toFixed(1) + ' sn' : 'YOL YOK'; }; console.log(`  hedef ${h.ad}: saldırı ${u(m.dogA[0])}, savunma ${u(m.dogS[0])}`); }
  for (const h in m.rota) m.rota[h].forEach((r, i) => r.forEach(p => { if (yer(...p) < 0) console.log('  !! rota noktası ağ dışında', h, i, p); })); for (const h in m.tut) m.tut[h].forEach(p => { if (yer(p[0], p[1], p[2]) < 0) console.log('  !! tutma noktası ağ dışında', h, p); });
  // kuşbakışı
  const O = 10, W = Math.round(nx * G * O), H = Math.round(nz * G * O), px = Buffer.alloc(W * H * 3, 24); for (let i = 0; i < dd.length; i++) { const v = Math.max(0, Math.min(1, (dd[i][2] + 1.2) / 7)); for (let a = 0; a < 5; a++) for (let b = 0; b < 5; b++) { const X = Math.round((dd[i][3] - x0) * O) + a - 2, Z = Math.round((dd[i][4] - z0) * O) + b - 2; if (X < 0 || Z < 0 || X >= W || Z >= H) continue; const q = (Z * W + X) * 3; px[q] = 60 + 190 * v; px[q + 1] = 150 - 60 * v; px[q + 2] = 200 - 150 * v; } }
  fs.writeFileSync(`cikti/${ad}_nav.ppm`, Buffer.concat([Buffer.from(`P6 ${W} ${H} 255\n`), px]));
}
