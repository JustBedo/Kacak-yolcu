// Çarpışma dünyası ve oyuncu hareketi. DOM'a bağlı değildir; Node'da da çalışır.
export const U = 0.0254;                 // 1 birim = 1 inç
export const R = 0.38;                   // oyuncu yarı genişliği
export const H_AYAK = 1.83, H_CUK = 1.37, GOZ_AYAK = 1.63, GOZ_CUK = 1.17;
export const ADIM = 0.46;
const EPS = 0.002;
const YERCEKIMI = 800 * U, ZIPLA = 301.99 * U, SURT = 5.2, DUR = 80 * U, IVME = 5.5, HAVA_IVME = 12, HAVA_MAX = 30 * U;
export const HIZ = 250 * U;

export class Dunya {
  // firca: {p:[nx,ny,nz,d,...], a:[minx,miny,minz], b:[max...], m:malzeme, f:bayrak}  f: 1=sadece oyuncu engeli (mermi geçer)
  constructor(fircalar) {
    this.n = fircalar.length;
    this.f = fircalar;
    this.bb = new Float64Array(this.n * 6);
    this.kutu = new Uint8Array(this.n);
    this.bay = new Uint8Array(this.n);
    fircalar.forEach((f, i) => {
      this.bb.set([f.a[0], f.a[1], f.a[2], f.b[0], f.b[1], f.b[2]], i * 6);
      this.kutu[i] = f.p ? 0 : 1; this.bay[i] = f.f || 0;
    });
    this.iz = { t: 1, nx: 0, ny: 0, nz: 0, ic: false, tam: false, i: -1 };
  }
  // Kutu taraması: merkez (x0,y0,z0)->(x1,y1,z1), yarı ölçüler hx,hy,hz. oyuncu=true ise görünmez engeller de sayılır
  tara(x0, y0, z0, x1, y1, z1, hx, hy, hz, oyuncu, atla) {
    const o = this.iz, bb = this.bb;
    o.t = 1; o.nx = o.ny = o.nz = 0; o.ic = o.tam = false; o.i = -1;
    const ax = Math.min(x0, x1) - hx - 0.01, ay = Math.min(y0, y1) - hy - 0.01, az = Math.min(z0, z1) - hz - 0.01;
    const bx = Math.max(x0, x1) + hx + 0.01, by = Math.max(y0, y1) + hy + 0.01, bz = Math.max(z0, z1) + hz + 0.01;
    for (let i = 0, k = 0; i < this.n; i++, k += 6) {
      if (bb[k] > bx || bb[k + 3] < ax || bb[k + 2] > bz || bb[k + 5] < az || bb[k + 1] > by || bb[k + 4] < ay) continue;
      if (!oyuncu && (this.bay[i] & 1)) continue;
      if (i === atla) continue;
      let en = -1, le = 1, disari = false, cik = false, cx = 0, cy = 0, cz = 0, bos = false;
      if (this.kutu[i]) {
        for (let e = 0; e < 3; e++) {
          const s = e === 0 ? x0 : e === 1 ? y0 : z0, t = e === 0 ? x1 : e === 1 ? y1 : z1, h = e === 0 ? hx : e === 1 ? hy : hz;
          // + yüz
          let d1 = s - (bb[k + 3 + e] + h), d2 = t - (bb[k + 3 + e] + h);
          for (let y = 0; y < 2; y++) {
            if (d2 > 0) cik = true;
            if (d1 > 0) disari = true;
            if (d1 > 0 && (d2 >= EPS || d2 >= d1)) { bos = true; break; }
            if (!(d1 <= 0 && d2 <= 0)) {
              if (d1 > d2) { let f = (d1 - EPS) / (d1 - d2); if (f < 0) f = 0; if (f > en) { en = f; const g = y ? -1 : 1; cx = e === 0 ? g : 0; cy = e === 1 ? g : 0; cz = e === 2 ? g : 0; } }
              else { let f = (d1 + EPS) / (d1 - d2); if (f > 1) f = 1; if (f < le) le = f; }
            }
            d1 = (bb[k + e] - h) - s; d2 = (bb[k + e] - h) - t;
          }
          if (bos) break;
        }
      } else {
        const p = this.f[i].p;
        for (let j = 0; j < p.length; j += 4) {
          const nx = p[j], ny = p[j + 1], nz = p[j + 2];
          const d = p[j + 3] + Math.abs(nx) * hx + Math.abs(ny) * hy + Math.abs(nz) * hz;
          const d1 = x0 * nx + y0 * ny + z0 * nz - d, d2 = x1 * nx + y1 * ny + z1 * nz - d;
          if (d2 > 0) cik = true;
          if (d1 > 0) disari = true;
          if (d1 > 0 && (d2 >= EPS || d2 >= d1)) { bos = true; break; }
          if (d1 <= 0 && d2 <= 0) continue;
          if (d1 > d2) { let f = (d1 - EPS) / (d1 - d2); if (f < 0) f = 0; if (f > en) { en = f; cx = nx; cy = ny; cz = nz; } }
          else { let f = (d1 + EPS) / (d1 - d2); if (f > 1) f = 1; if (f < le) le = f; }
        }
      }
      if (bos) continue;
      if (!disari) { o.ic = true; if (!cik) { o.tam = true; o.t = 0; o.i = i; } continue; }
      if (en < le && en > -1 && en < o.t) { o.t = en < 0 ? 0 : en; o.nx = cx; o.ny = cy; o.nz = cz; o.i = i; }
    }
    return o;
  }
  isin(x, y, z, dx, dy, dz, uz, atla) { return this.tara(x, y, z, x + dx * uz, y + dy * uz, z + dz * uz, 0, 0, 0, false, atla); }
  gorur(x0, y0, z0, x1, y1, z1) { return this.tara(x0, y0, z0, x1, y1, z1, 0, 0, 0, false).t >= 0.999 && !this.iz.ic; }
  dolu(x, y, z, hx, hy, hz, oyuncu) { return this.tara(x, y, z, x, y, z, hx, hy, hz, oyuncu).ic; }
  // Bir fırçanın içinden geçen ışının çıkış uzaklığı (delme için)
  kalinlik(i, x, y, z, dx, dy, dz) {
    let cik = 1e9; const f = this.f[i];
    const pl = f.p || [1, 0, 0, f.b[0], -1, 0, 0, -f.a[0], 0, 1, 0, f.b[1], 0, -1, 0, -f.a[1], 0, 0, 1, f.b[2], 0, 0, -1, -f.a[2]];
    for (let j = 0; j < pl.length; j += 4) {
      const v = pl[j] * dx + pl[j + 1] * dy + pl[j + 2] * dz; if (v <= 1e-6) continue;
      const t = (pl[j + 3] - (pl[j] * x + pl[j + 1] * y + pl[j + 2] * z)) / v; if (t < cik) cik = t;
    }
    return cik;
  }
}

export function yeniGovde(x = 0, y = 0, z = 0) {
  return { x, y, z, vx: 0, vy: 0, vz: 0, yer: false, cuk: 0, egik: false, zipBas: false, inis: 0, yorgun: 0, basamak: 0, dusus: 0, yavas: 0 };
}
export const boy = g => g.egik ? H_CUK : H_AYAK;
export const goz = g => GOZ_AYAK + (GOZ_CUK - GOZ_AYAK) * g.cuk;

function govdeTara(w, g, x1, y1, z1) {
  const h = boy(g) / 2;
  return w.tara(g.x, g.y + h, g.z, x1, y1 + h, z1, R, h, R, true);
}
const DUZ = new Float64Array(15);
// Quake usulü kayarak ilerleme
function kay(w, g, dt) {
  let n = 0, kalan = dt, vx0 = g.vx, vy0 = g.vy, vz0 = g.vz, carpti = false;
  for (let tur = 0; tur < 4; tur++) {
    const sp2 = g.vx * g.vx + g.vy * g.vy + g.vz * g.vz; if (sp2 < 1e-10) break;
    const o = govdeTara(w, g, g.x + g.vx * kalan, g.y + g.vy * kalan, g.z + g.vz * kalan);
    if (o.tam) { g.vy = 0; g.sik = true; return true; }
    if (o.t > 0) { g.x += g.vx * kalan * o.t; g.y += g.vy * kalan * o.t; g.z += g.vz * kalan * o.t; }
    if (o.t >= 1) break;
    carpti = true; kalan -= kalan * o.t;
    if (n >= 5) { g.vx = g.vy = g.vz = 0; break; }
    DUZ[n * 3] = o.nx; DUZ[n * 3 + 1] = o.ny; DUZ[n * 3 + 2] = o.nz; n++;
    let i, bx, by, bz;
    for (i = 0; i < n; i++) {
      const ax = DUZ[i * 3], ay = DUZ[i * 3 + 1], az = DUZ[i * 3 + 2];
      const b = (vx0 * ax + vy0 * ay + vz0 * az) * 1.0;
      bx = vx0 - ax * b; by = vy0 - ay * b; bz = vz0 - az * b;
      let j; for (j = 0; j < n; j++) if (j !== i && bx * DUZ[j * 3] + by * DUZ[j * 3 + 1] + bz * DUZ[j * 3 + 2] < -1e-6) break;
      if (j === n) break;
    }
    if (i !== n) { g.vx = bx; g.vy = by; g.vz = bz; }
    else {
      if (n !== 2) { g.vx = g.vy = g.vz = 0; break; }
      let cx = DUZ[1] * DUZ[5] - DUZ[2] * DUZ[4], cy = DUZ[2] * DUZ[3] - DUZ[0] * DUZ[5], cz = DUZ[0] * DUZ[4] - DUZ[1] * DUZ[3];
      const l = Math.sqrt(cx * cx + cy * cy + cz * cz) || 1; cx /= l; cy /= l; cz /= l;
      const d = cx * g.vx + cy * g.vy + cz * g.vz; g.vx = cx * d; g.vy = cy * d; g.vz = cz * d;
    }
    vx0 = g.vx; vy0 = g.vy; vz0 = g.vz;
  }
  return carpti;
}
function yerBak(w, g, asagi) {
  const o = govdeTara(w, g, g.x, g.y - asagi, g.z);
  return o.t < 1 && !o.ic && o.ny > 0.7 ? o : null;
}
// giris: {ileri,yan (-1..1), zipla, comel, yuru, yaw, azami (m/s)}
export function hareket(w, g, gi, dt) {
  // Bir yere sıkıştıysa en yakın boşluğa çık
  if (g.sik) {
    g.sik = false; const h = boy(g) / 2;
    if (w.dolu(g.x, g.y + h, g.z, R, h, R, true)) dis: for (const u of [0.02, 0.08, 0.2, 0.45, 0.9]) for (const [a, b, c] of [[0, 1, 0], [1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1], [1, 1, 0], [-1, 1, 0], [0, 1, 1], [0, 1, -1]]) if (!w.dolu(g.x + a * u, g.y + b * u + h, g.z + c * u, R, h, R, true)) { g.x += a * u; g.y += b * u; g.z += c * u; break dis; }
  }
  // Çömelme
  const ist = gi.comel ? 1 : 0;
  if (ist) {
    g.cuk = Math.min(1, g.cuk + dt / 0.13);
    if (!g.egik && (g.cuk >= 1 || !g.yer)) { g.egik = true; if (!g.yer) g.y += H_AYAK - H_CUK; g.cuk = 1; }
  } else if (g.egik || g.cuk > 0) {
    if (g.egik) {
      let ol = false;
      if (!g.yer) {
        const h = H_AYAK / 2, o = w.tara(g.x, g.y + H_CUK / 2, g.z, g.x, g.y - (H_AYAK - H_CUK) + H_CUK / 2, g.z, R, H_CUK / 2, R, true);
        const ny = g.y - (H_AYAK - H_CUK) * o.t;
        if (!w.dolu(g.x, ny + h, g.z, R, h - 0.001, R, true)) { g.y = ny; ol = true; }
      } else if (!w.dolu(g.x, g.y + H_AYAK / 2 + 0.002, g.z, R, H_AYAK / 2 - 0.001, R, true)) ol = true;
      if (ol) g.egik = false;
    }
    if (!g.egik) g.cuk = Math.max(0, g.cuk - dt / 0.16);
  }
  if (g.yorgun > 0) g.yorgun = Math.max(0, g.yorgun - dt);
  if (g.yavas > 0) g.yavas = Math.max(0, g.yavas - dt);
  g.inis = 0;
  let azami = gi.azami * (g.cuk > 0.5 ? 0.34 : gi.yuru ? 0.52 : 1);
  if (g.yorgun > 0) azami *= 1 - 0.35 * Math.min(1, g.yorgun / 0.3);
  if (g.yavas > 0) azami *= 0.5;
  // Zıplama
  if (gi.zipla && !gi.kilit) { if (g.yer && !g.zipBas) { g.vy = ZIPLA; g.yer = false; g.zipladi = true; } g.zipBas = true; } else g.zipBas = false;
  const s = Math.sin(gi.yaw), c = Math.cos(gi.yaw);
  let wx = -s * gi.ileri + c * gi.yan, wz = -c * gi.ileri - s * gi.yan;
  if (gi.kilit) wx = wz = 0;
  const wl = Math.sqrt(wx * wx + wz * wz); if (wl > 1e-6) { wx /= wl; wz /= wl; }
  const wv = wl > 1e-6 ? azami * Math.min(1, wl) : 0;
  if (g.yer) {
    const v = Math.sqrt(g.vx * g.vx + g.vz * g.vz);
    if (v > 1e-4) { const y = Math.max(0, v - Math.max(v, DUR) * SURT * dt) / v; g.vx *= y; g.vz *= y; }
    const ek = wv - (g.vx * wx + g.vz * wz);
    if (ek > 0) { const a = Math.min(ek, IVME * dt * Math.max(HIZ * (azami / Math.max(0.01, gi.azami)), wv)); g.vx += wx * a; g.vz += wz * a; }
    g.vy = 0;
    const x0 = g.x, y0 = g.y, z0 = g.z, ivx = g.vx, ivz = g.vz;
    const carpti = kay(w, g, dt);
    if (carpti) {
      // Basamak dene
      const ax = g.x, ay = g.y, az = g.z, avx = g.vx, avz = g.vz;
      g.x = x0; g.y = y0; g.z = z0; g.vx = ivx; g.vy = 0; g.vz = ivz;
      let o = govdeTara(w, g, g.x, g.y + ADIM, g.z); const yuk = ADIM * o.t;
      if (!o.tam) {
        g.y += yuk; kay(w, g, dt);
        o = govdeTara(w, g, g.x, g.y - yuk, g.z); g.y -= yuk * o.t;
        const d1 = (ax - x0) ** 2 + (az - z0) ** 2, d2 = (g.x - x0) ** 2 + (g.z - z0) ** 2;
        if (o.tam || (o.t < 1 && o.ny < 0.7) || d2 <= d1 + 1e-9) { g.x = ax; g.y = ay; g.z = az; g.vx = avx; g.vz = avz; }
      } else { g.x = ax; g.y = ay; g.z = az; g.vx = avx; g.vz = avz; }
    }
    g.vy = 0;
    const o = yerBak(w, g, ADIM);
    if (o) { g.y -= ADIM * o.t; }
    else { g.yer = false; }
    if (Math.abs(g.y - y0) > 0.02) g.kay = (g.kay || 0) + (g.y - y0);
  } else {
    if (wv > 0) {
      const hv = Math.min(wv, HAVA_MAX), ek = hv - (g.vx * wx + g.vz * wz);
      if (ek > 0) { const a = Math.min(ek, HAVA_IVME * wv * dt); g.vx += wx * a; g.vz += wz * a; }
    }
    g.vy -= YERCEKIMI * dt * 0.5;
    const vy = g.vy; kay(w, g, dt);
    g.vy -= YERCEKIMI * dt * 0.5;
    if (g.vy <= 0.5) {
      const o = yerBak(w, g, 0.03);
      if (o) { g.y -= 0.03 * o.t; g.yer = true; g.inis = -vy; g.vy = 0; g.yorgun = 0.3; if (g.inis > 14.5) g.dusus = (g.inis - 14.5) * 11; }
    }
  }
}
