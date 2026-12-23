// Mermi isabeti: oyuncu vuruş bölgeleri, duvar delme.
import { MAL, MALADI } from './malzeme.js';
import { sapma } from './ayar.js';
// Ayakta/çömelik bölgeler: [bölge, y0, y1, yarıçap, öne kayma]
const AY = [[0, 1.655, 1.665, .125, .05], [1, 1.17, 1.40, .23, 0], [2, .95, 1.14, .205, 0], [3, .20, .86, .19, 0]], CO = [[0, 1.185, 1.195, .125, .14], [1, .76, .98, .24, .05], [2, .56, .73, .23, 0], [3, .20, .46, .27, 0]];
export function bolgeler(p) { const c = p.cuk ?? (p.egik ? 1 : 0), s = -Math.sin(p.yaw), k = -Math.cos(p.yaw), o = []; for (let i = 0; i < 4; i++) { const a = AY[i], b = CO[i], m = j => a[j] + (b[j] - a[j]) * c; o.push([a[0], p.x + s * m(4), p.z + k * m(4), p.y + m(1), p.y + m(2), m(3)]); } return o; }
function kapsul(ox, oy, oz, dx, dy, dz, cx, cz, y0, y1, r, mx) {
  const X = ox - cx, Z = oz - cz, a = dx * dx + dz * dz; if (a > 1e-9) { const b = X * dx + Z * dz, c = X * X + Z * Z - r * r, q = b * b - a * c; if (q < 0) return -1; const t = (-b - Math.sqrt(q)) / a, y = oy + dy * t; if (t > 0 && t < mx && y >= y0 && y <= y1) return t; }
  let en = -1; for (const cy of [y0, y1]) { const Y = oy - cy, b = X * dx + Y * dy + Z * dz, c = X * X + Y * Y + Z * Z - r * r, q = b * b - c; if (q < 0) continue; const t = -b - Math.sqrt(q); if (t > 0 && t < mx && (en < 0 || t < en)) en = t; } return en;
}
export function isinOyuncu(ox, oy, oz, dx, dy, dz, p, mx) {
  // kaba eleme
  const X = p.x - ox, Y = p.y + .9 - oy, Z = p.z - oz, t = X * dx + Y * dy + Z * dz; if (t < -1 || t > mx + 1.2) return null; if ((X - dx * t) ** 2 + (Y - dy * t) ** 2 + (Z - dz * t) ** 2 > 1.4) return null;
  let en = null; for (const [b, cx, cz, y0, y1, r] of bolgeler(p)) { const q = kapsul(ox, oy, oz, dx, dy, dz, cx, cz, y0, y1, r, mx); if (q >= 0 && (!en || q < en.t - (b === 0 ? -.12 : 0))) en = { t: q, b }; } return en;
}
export function mermi(w, hedef, o, d, s) {
  let [x, y, z] = o, carp = 1, yol = 0, atla = -1, guc = s.del || .5; const mx = s.menzil || 160; const [dx, dy, dz] = d, iz = [], vur = [];
  for (let k = 0; k < 4; k++) {
    const q = w.isin(x, y, z, dx, dy, dz, mx, atla), var_ = q.i >= 0, u = var_ ? q.t * mx : mx, i = q.i, nx = q.nx, ny = q.ny, nz = q.nz; let en = null, kim = null; for (const p of hedef) { const r = isinOyuncu(x, y, z, dx, dy, dz, p, u); if (r && (!en || r.t < en.t)) { en = r; kim = p; } }
    if (en) { vur.push([kim.id, en.b, +(yol + en.t).toFixed(1), +carp.toFixed(2), 1]); iz.push({ x: x + dx * en.t, y: y + dy * en.t, z: z + dz * en.t, k: 1, b: en.b }); break; }
    const hx = x + dx * u, hy = y + dy * u, hz = z + dz * u; iz.push({ x: hx, y: hy, z: hz, nx, ny, nz, m: var_ ? w.f[i].m : -1, k: 0 }); if (!var_) break;
    const M = MAL[MALADI[w.f[i].m]], mt = guc * M.del * .7, th = w.kalinlik(i, hx + dx * .004, hy + dy * .004, hz + dz * .004, dx, dy, dz); if (th > mt) break; carp *= .72 - .5 * th / mt; guc *= .55; if (carp < .15) break; yol += u + th; x = hx + dx * (th + .012); y = hy + dy * (th + .012); z = hz + dz * (th + .012); atla = i; if (w.dolu(x, y, z, .001, .001, .001, false) && w.iz.i !== i) break;
    iz.push({ x, y, z, nx: -nx, ny: -ny, nz: -nz, m: w.f[i].m, k: 2 });
  }
  return { iz, vur };
}
// Koni içinde rastgele yön (yaw/pitch radyan, sap radyan)
export function yon(yaw, pitch, sap, rast = Math.random) { const a = rast() * 6.2831853, r = sap * Math.sqrt(rast()), y = yaw + Math.cos(a) * r / Math.max(.2, Math.cos(pitch)), p = pitch + Math.sin(a) * r, c = Math.cos(p); return [-Math.sin(y) * c, Math.sin(p), -Math.cos(y) * c]; }
// Bir tetik çekişi: saçmaları birleştirir. Dönüş: {u:[x,y,z...], n:[...], h:[[id,bölge,uzaklık,delme,adet]]}
export function tetik(w, hedef, o, yaw, pitch, s, sap, rast) {
  const u = [], n = [], h = []; for (let i = 0; i < (s.sacma || 1); i++) { const r = mermi(w, hedef, o, yon(yaw, pitch, sap, rast), s); for (const q of r.iz) { u.push(+q.x.toFixed(2), +q.y.toFixed(2), +q.z.toFixed(2)); n.push(q.k ? (q.k === 1 ? 99 : 0) : q.m, Math.round((q.nx || 0) * 9), Math.round((q.ny || 0) * 9), Math.round((q.nz || 0) * 9)); if (q.k === 2) { n[n.length - 4] = 50 + q.m; } } for (const v of r.vur) { const e = h.find(q => q[0] === v[0] && q[1] === v[1] && q[3] === v[3]); if (e) e[4]++; else h.push(v); } }
  return { u, n, h };
}
