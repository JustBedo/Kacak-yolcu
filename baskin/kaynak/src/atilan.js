// El bombalarının uçuşu: sunucu ve bütün oyuncular aynı adımla hesaplar.
export const EL_G = 8.13, EL_DT = 1 / 64, EL_HIZ = 17.2;
export function yeniEl(id, tip, o, v) { return { id, tip, x: o[0], y: o[1], z: o[2], vx: v[0], vy: v[1], vz: v[2], t: 0, dur: false, sek: 0, bir: 0 }; }
export function elAdim(w, e) {
  e.t += EL_DT; if (e.dur) return 0; e.vy -= EL_G * EL_DT; let k = EL_DT, sek = 0;
  for (let i = 0; i < 3 && k > 1e-5; i++) {
    const o = w.tara(e.x, e.y, e.z, e.x + e.vx * k, e.y + e.vy * k, e.z + e.vz * k, .05, .05, .05, false);
    if (o.tam) { e.dur = true; break; }
    e.x += e.vx * k * o.t; e.y += e.vy * k * o.t; e.z += e.vz * k * o.t; if (o.t >= 1) break; k *= 1 - o.t;
    const d = e.vx * o.nx + e.vy * o.ny + e.vz * o.nz, sn = Math.abs(d); e.vx -= 2 * d * o.nx; e.vy -= 2 * d * o.ny; e.vz -= 2 * d * o.nz; e.vx *= .45; e.vy *= .45; e.vz *= .45; if (sn > 1.2) sek = sn; e.yerde = o.ny > .7;
    if (o.ny > .7 && e.vx * e.vx + e.vy * e.vy + e.vz * e.vz < .5) { e.dur = true; e.vx = e.vy = e.vz = 0; break; }
  }
  if (sek) e.sek++; return sek;
}
// Patlama zamanı geldi mi?
export function elBitti(e) { return e.tip === 'molotof' ? (e.sek > 0 && e.yerde) || e.t > 2.2 : e.tip === 'sis' || e.tip === 'yem' ? (e.t > 1.5 && e.dur) || e.t > 4 : e.t >= 1.6; }
// Atış başlangıcı: tam güç / alttan
export function elAt(goz, yaw, pitch, hv, hafif) { const p = pitch + (Math.PI / 2 - Math.abs(pitch)) * .11, c = Math.cos(p), g = hafif ? EL_HIZ * .38 : EL_HIZ, d = [-Math.sin(yaw) * c, Math.sin(p), -Math.cos(yaw) * c]; return { o: [goz[0] + d[0] * .3, goz[1] + d[1] * .3 - .05, goz[2] + d[2] * .3], v: [d[0] * g + hv[0] * 1.1, d[1] * g + hv[1] * .8, d[2] * g + hv[2] * 1.1] }; }
