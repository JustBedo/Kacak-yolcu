// Harita yapım seti: fırçalardan çarpışma, görüntü örgüsü, ışık haritası yerleşimi üretir.
import { MAL, MALADI } from '../src/malzeme.js';
const yv = v => Math.round(v * 1e4) / 1e4;
export const renk = h => typeof h === 'string' ? [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255) : h || [1, 1, 1];
const lin = v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4;
export class Rast { constructor(t) { this.s = t >>> 0; } al() { this.s = (this.s + 0x6D2B79F5) >>> 0; let t = this.s; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; } ara(a, b) { return a + (b - a) * this.al(); } sec(d) { return d[Math.floor(this.al() * d.length)]; } }

export class Yapi {
  constructor(ad, baslik, tohum = 1) {
    this.ad = ad; this.baslik = baslik; this.b = []; this.dek = []; this.r = new Rast(tohum);
    this.dogA = []; this.dogS = []; this.hedef = []; this.yerler = []; this.nokta = []; this.alim = {}; this.ses = [];
    this.gun = { yon: [0.4, 0.8, 0.3], renk: [3, 2.7, 2.2], boy: 0.6 }; this.gok = { ust: [0.25, 0.42, 0.75], ufuk: [0.75, 0.82, 0.9], yer: [0.4, 0.35, 0.28] };
    this.sis = { renk: '#cfd8dc', yakin: 40, uzak: 160 }; this.pozlama = 1; this.gokdoku = 'gunduz';
  }
  // Dışbükey çokgeni eksen boyunca uzat. ax='y': pts=(x,z); ax='x': pts=(z,y); ax='z': pts=(x,y)
  ext(ax, pts, a0, a1, mat, o = {}) {
    if (!MAL[mat]) throw Error('malzeme yok: ' + mat);
    const P = (p, a) => ax === 'y' ? [p[0], a, p[1]] : ax === 'x' ? [a, p[1], p[0]] : [p[0], p[1], a];
    pts = pts.map(p => [yv(p[0]), yv(p[1])]); a0 = yv(a0); a1 = yv(a1); if (a1 < a0) [a0, a1] = [a1, a0];
    const n = pts.length, cx = pts.reduce((s, p) => s + p[0], 0) / n, cy = pts.reduce((s, p) => s + p[1], 0) / n;
    const orta = P([cx, cy], (a0 + a1) / 2), yuz = [];
    for (let i = 0; i < n; i++) { const p = pts[i], q = pts[(i + 1) % n]; yuz.push({ v: [P(p, a0), P(q, a0), P(q, a1), P(p, a1)], tip: 'yan', i }); }
    yuz.push({ v: pts.map(p => P(p, a0)), tip: 'kap' }, { v: pts.map(p => P(p, a1)), tip: 'kap' });
    return this.dis(yuz, orta, mat, o);
  }
  // Dışbükey gövde: yüz listesi [{v:[[x,y,z]...], tip}] ve içerideki bir nokta
  dis(yuz, orta, mat, o = {}) {
    if (!MAL[mat]) throw Error('malzeme yok: ' + mat); let cev = 0;
    for (const y of yuz) {
      const [a, b, c] = y.v, u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
      let nn = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; const l = Math.hypot(...nn); if (l < 1e-9) throw Error('bozuk yüz ' + JSON.stringify(y.v)); nn = nn.map(v => v / l);
      const d = nn[0] * a[0] + nn[1] * a[1] + nn[2] * a[2];
      if (nn[0] * orta[0] + nn[1] * orta[1] + nn[2] * orta[2] > d) { nn = nn.map(v => -v); y.v.reverse(); }
      y.n = nn.map(v => Math.abs(v) < 1e-9 ? 0 : v); y.d = y.n[0] * y.v[0][0] + y.n[1] * y.v[0][1] + y.n[2] * y.v[0][2];
      if (o.uv === 'w' && y.tip === 'yan') { y.kayma = cev; }
      cev += Math.hypot(u[0], u[1], u[2]);
      y.m = y.n[1] > 0.6 ? (o.ust || mat) : y.n[1] < -0.6 ? (o.alt || mat) : (o.yan || mat);
      y.t = renk(y.n[1] > 0.6 && o.tust ? o.tust : o.t);
      y.uv = o.uv || (y.m === 'sandik' ? 'y' : 'd'); y.of = o.of || [0, 0]; y.lm = o.lm || 1; y.e = o.isik || null; y.eg = o.isikG || (o.isik ? (m => o.isik.map(v => v / m * 3.2))(Math.max(...o.isik)) : null); y.olc = o.olc || 1;
    }
    const vs = yuz.flatMap(y => y.v), a = [0, 1, 2].map(k => Math.min(...vs.map(v => v[k]))), b = [0, 1, 2].map(k => Math.max(...vs.map(v => v[k])));
    const br = { a, b, yuz, m: mat, kat: o.kat !== false, gor: o.gor !== false, f: o.f || 0, adi: o.adi, atla: o.atla || '' };
    br.eks = yuz.every(y => y.n.filter(v => Math.abs(v) > 0.9999).length === 1);
    this.b.push(br); return br;
  }
  kutu(x0, y0, z0, x1, y1, z1, mat, o = {}) {
    if (x1 < x0) [x0, x1] = [x1, x0]; if (y1 < y0) [y0, y1] = [y1, y0]; if (z1 < z0) [z0, z1] = [z1, z0];
    if (o.don) {
      const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, r = o.don * Math.PI / 180, s = Math.sin(r), c = Math.cos(r);
      return this.ext('y', [[x0, z0], [x1, z0], [x1, z1], [x0, z1]].map(([x, z]) => [cx + (x - cx) * c - (z - cz) * s, cz + (x - cx) * s + (z - cz) * c]), y0, y1, mat, o);
    }
    return this.ext('y', [[x0, z0], [x1, z0], [x1, z1], [x0, z1]], y0, y1, mat, o);
  }
  sus(x0, y0, z0, x1, y1, z1, mat, o = {}) { return this.kutu(x0, y0, z0, x1, y1, z1, mat, { lm: 0.6, ...o, kat: false }); }
  engel(x0, y0, z0, x1, y1, z1) { return this.kutu(x0, y0, z0, x1, y1, z1, 'duz', { gor: false, f: 1 }); }
  rampa(x0, z0, x1, z1, yalt, ya, yb, yon, mat, o = {}) {
    return yon === 'x' ? this.ext('z', [[x0, yalt], [x1, yalt], [x1, yb], [x0, ya]].filter((p, i, d) => !d.some((q, j) => j < i && q[0] === p[0] && q[1] === p[1])), z0, z1, mat, o)
      : this.ext('x', [[z0, yalt], [z1, yalt], [z1, yb], [z0, ya]].filter((p, i, d) => !d.some((q, j) => j < i && q[0] === p[0] && q[1] === p[1])), x0, x1, mat, o);
  }
  // yon: yükselen taraf 'x+','x-','z+','z-'
  merdiven(x0, z0, x1, z1, yalt, y0, y1, yon, n, mat, o = {}) {
    for (let i = 0; i < n; i++) {
      const y = y0 + (y1 - y0) * (i + 1) / n, k = yon[1] === '+' ? i : n - 1 - i;
      if (yon[0] === 'x') this.kutu(x0 + (x1 - x0) * k / n, yalt, z0, x0 + (x1 - x0) * (k + 1) / n, y, z1, mat, o);
      else this.kutu(x0, yalt, z0 + (z1 - z0) * k / n, x1, y, z0 + (z1 - z0) * (k + 1) / n, mat, o);
    }
  }
  silindir(cx, cz, r, y0, y1, n, mat, o = {}) { const p = []; for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; p.push([cx + Math.cos(a) * r, cz + Math.sin(a) * r]); } return this.ext('y', p, y0, y1, mat, { uv: 'w', ...o }); }
  yatik(ax, c1, cy, r, a0, a1, n, mat, o = {}) { const p = []; for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2; p.push([c1 + Math.cos(a) * r, cy + Math.sin(a) * r]); } return this.ext(ax, p, a0, a1, mat, { uv: 'w', ...o }); }
  // Kemerli üst dolgu: ax boyunca açıklık [a0,a1], diğer eksende kalınlık [b0,b1]; üzengi ys, tepe yc, üst yt
  kemer(ax, a0, a1, b0, b1, ys, yc, yt, n, mat, o = {}) {
    const c = (a0 + a1) / 2, w = (a1 - a0) / 2, h = yc - ys, f = t => ys + h * Math.sqrt(Math.max(0, 1 - ((t - c) / w) ** 2));
    for (let i = 0; i < n; i++) {
      const u0 = c - w * Math.cos(Math.PI * i / n), u1 = c - w * Math.cos(Math.PI * (i + 1) / n);
      this.ext(ax === 'x' ? 'z' : 'x', [[u0, f(u0)], [u1, f(u1)], [u1, yt], [u0, yt]], b0, b1, mat, { lm: 0.7, ...o });
    }
  }
  /* ---- eğri ve doğal biçimler ---- */
  // Kesik piramit/koni: taban çokgeni (x,z); üst yüz k ile küçülür, (dx,dz) kayar
  kesik(pts, y0, y1, k, mat, o = {}) {
    pts = pts.map(p => [yv(p[0]), yv(p[1])]); const n = pts.length, cx = pts.reduce((s, p) => s + p[0], 0) / n, cz = pts.reduce((s, p) => s + p[1], 0) / n, dx = o.dx || 0, dz = o.dz || 0, ust = pts.map(p => [cx + (p[0] - cx) * k + dx, cz + (p[1] - cz) * k + dz]), yuz = [];
    for (let i = 0; i < n; i++) { const j = (i + 1) % n; yuz.push({ v: [[pts[i][0], y0, pts[i][1]], [pts[j][0], y0, pts[j][1]], [ust[j][0], y1, ust[j][1]], [ust[i][0], y1, ust[i][1]]], tip: 'yan' }); }
    yuz.push({ v: pts.map(p => [p[0], y0, p[1]]), tip: 'kap' }, { v: ust.map(p => [p[0], y1, p[1]]), tip: 'kap' }); return this.dis(yuz, [cx + dx / 2, (y0 + y1) / 2, cz + dz / 2], mat, { uv: 'w', ...o });
  }
  cok(cx, cz, r, n, titre = 0, don = 0) { const p = []; for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2 + don, q = r * (1 + (this.r.al() - 0.5) * 2 * titre); p.push([cx + Math.cos(a) * q, cz + Math.sin(a) * q]); } return this.dbk(p); }
  // dışbükey kabuk (düzensiz çokgenler bozuk olmasın)
  dbk(p) { p = p.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]); const c = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), y = l => { const h = []; for (const q of l) { while (h.length > 1 && c(h[h.length - 2], h[h.length - 1], q) <= 1e-4) h.pop(); h.push(q); } h.pop(); return h; }; return y(p).concat(y(p.slice().reverse())); }
  // Döner gövde: [[r,y]...] halkaları
  doner(cx, cz, prof, n, mat, o = {}) { for (let i = 0; i < prof.length - 1; i++) { const [r0, y0] = prof[i], [r1, y1] = prof[i + 1]; if (Math.abs(y1 - y0) < 1e-3) continue; const ters = r0 < 0.02, p = []; for (let q = 0; q < n; q++) { const a = (q + 0.5) / n * Math.PI * 2; p.push([cx + Math.cos(a) * Math.max(0.02, r0), cz + Math.sin(a) * Math.max(0.02, r0)]); } this.kesik(p, y0, y1, Math.max(0.02, r1) / Math.max(0.02, r0), typeof mat === 'function' ? 'duz' : mat, { ...o, ...(o.renk ? { t: o.renk(i) } : {}) }); } }
  // İçi boş kubbe: iç yarıçap r, kalınlık e, taban y0, yükseklik h
  icKubbe(cx, cz, r, e, y0, h, n, m, mat, o = {}) {
    const P = (q, a, k) => { const u = q / m * Math.PI / 2; return [cx + Math.cos(a) * (r + k) * Math.cos(u), y0 + (h + k * 0.8) * Math.sin(u), cz + Math.sin(a) * (r + k) * Math.cos(u)]; };
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) {
      const a = (i + 0.5) / n * Math.PI * 2, b = (i + 1.5) / n * Math.PI * 2, t = j === m - 1 && o.goz ? null : 0; if (j === m - 1 && o.goz) continue; const u0 = j / m * Math.PI / 2, u1 = (j + 1) / m * Math.PI / 2, y1 = y0 + h * Math.sin(u0), y2 = y0 + h * Math.sin(u1), R = (u, k) => (r + k) * Math.cos(u), V = (q, rr, yy) => [cx + Math.cos(q) * rr, yy, cz + Math.sin(q) * rr], r0 = R(u0, 0), r1 = R(u1, 0), s0 = r0 + e, s1 = Math.max(r1 + e, 0.05);
      const yz = [{ v: [V(a, r0, y1), V(b, r0, y1), V(b, r1, y2), V(a, r1, y2)] }, { v: [V(a, s0, y1), V(b, s0, y1), V(b, s1, y2), V(a, s1, y2)] }, { v: [V(a, r0, y1), V(b, r0, y1), V(b, s0, y1), V(a, s0, y1)] }, { v: [V(a, r1, y2), V(b, r1, y2), V(b, s1, y2), V(a, s1, y2)] }, { v: [V(a, r0, y1), V(a, s0, y1), V(a, s1, y2), V(a, r1, y2)] }, { v: [V(b, r0, y1), V(b, s0, y1), V(b, s1, y2), V(b, r1, y2)] }];
      const f = r1 < 0.05 ? null : yz; if (!f) { this.dis([{ v: [V(a, r0, y1), V(b, r0, y1), [cx, y2, cz]] }, { v: [V(a, s0, y1), V(b, s0, y1), [cx, y2 + e, cz]] }, { v: [V(a, r0, y1), V(b, r0, y1), V(b, s0, y1), V(a, s0, y1)] }, { v: [V(a, r0, y1), V(a, s0, y1), [cx, y2 + e, cz], [cx, y2, cz]] }, { v: [V(b, r0, y1), V(b, s0, y1), [cx, y2 + e, cz], [cx, y2, cz]] }], V((a + b) / 2, (r0 + s0) / 4, y1 + (y2 - y1) * 0.35 + e * 0.4), mat, o); continue; }
      const M = V((a + b) / 2, (r0 + s0 + r1 + s1) / 4 * Math.cos((b - a) / 2), (y1 + y2) / 2); this.dis(yz, M, mat, o);
      if (o.yildiz && j >= (o.yildizAlt ?? 0) && (i + j) % (o.yildizAra || 1) === 0) { // tavandaki küçük ışık delikleri (fil gözü)
        const c = (a + b) / 2, rr = (r0 + r1) / 2 * Math.cos((b - a) / 2) - 0.012, yy = (y1 + y2) / 2 - 0.01, q = o.yildizB || 0.13, tx = -Math.sin(c), tz = Math.cos(c), nx = Math.cos(c), dy = y2 - y1, dr = r1 - r0, L = Math.hypot(dy, dr), ux = nx * dr / L, uy = dy / L, uz = Math.sin(c) * dr / L, wx = nx * dy / L, wy = -dr / L, wz = Math.sin(c) * dy / L, Q = (s, t2, k) => [cx + Math.cos(c) * rr + tx * s + ux * t2 + wx * k, yy + uy * t2 + wy * k, cz + Math.sin(c) * rr + tz * s + uz * t2 + wz * k], sk = []; for (let z = 0; z < 8; z++) { const g = z / 8 * 6.2832 + 0.39; sk.push([Math.cos(g) * q, Math.sin(g) * q]); }
        const yf = [{ v: sk.map(s => Q(s[0], s[1], 0)) }, { v: sk.map(s => Q(s[0], s[1], 0.03)) }]; for (let z = 0; z < 8; z++) { const s = sk[z], w = sk[(z + 1) % 8]; yf.push({ v: [Q(s[0], s[1], 0), Q(w[0], w[1], 0), Q(w[0], w[1], 0.03), Q(s[0], s[1], 0.03)] }); } this.dis(yf, Q(0, 0, 0.015), 'isik', { isik: o.yildiz, isikG: o.yildizG, t: o.yildizT || '#eaf4ff', kat: false, lm: 0.6 });
      }
    }
  }
  // Kaya kütlesi: düz çekirdek + kenar boyunca eğimli, düzensiz sütunlar; dipte küçük döküntüler
  kayalik(x0, z0, x1, z1, h, o = {}) {
    const m = o.mat || 'kaya', r = this.r, t = o.t || '#ffffff', alt = o.alt ?? -1; this.kutu(x0, alt, z0, x1, h, z1, m, { t, lm: o.lm });
    const kn = o.yon || 'x-x+z-z+', ad = o.adim || 2.6, ton = () => { const v = r.ara(0.80, 1.05); return renk(t).map((c, i) => Math.min(1, c * v * (i === 2 ? r.ara(0.90, 1.02) : 1))); };
    for (const [y, a0, a1, k, s] of [['x-', z0, z1, x0, -1], ['x+', z0, z1, x1, 1], ['z-', x0, x1, z0, -1], ['z+', x0, x1, z1, 1]]) {
      if (!kn.includes(y)) continue; const n = Math.max(1, Math.round((a1 - a0) / ad)), X = y[0] === 'x', G = (a1 - a0) / n;
      for (let i = 0; i < n; i++) {
        const a = Math.min(a1 - G * 0.45, Math.max(a0 + G * 0.45, a0 + G * (i + 0.5) + r.ara(-0.45, 0.45))), q = G * r.ara(0.52, 0.80), cik = r.ara(0.3, 1) * (o.cik ?? 0.8), ic = Math.min(Math.max(q * r.ara(0.6, 0.85), 0.45), ((X ? x1 - x0 : z1 - z0) + cik) / 2 * 0.95), H = h * r.ara(0.66, 1.14) + (o.tepe || 0) * r.al(), c = k - s * (ic - cik), nk = 7 + (r.al() * 3 | 0), sc = this.cok(0, 0, 1, nk, 0.12, r.al()).map(v => X ? [c + v[0] * ic, a + v[1] * q] : [a + v[0] * q, c + v[1] * ic]);
        const tn = ton(), e = -s * ic, D = u => X ? [e * u, r.ara(-0.08, 0.08) * q] : [r.ara(-0.08, 0.08) * q, e * u]; let p = sc, y0 = alt; const kat = (y1, kk, u) => { const [dx, dz] = D(u); this.kesik(p, y0, y1, kk, m, { t: tn, dx, dz, lm: o.lm }); const cx = p.reduce((g, v) => g + v[0], 0) / p.length, cz = p.reduce((g, v) => g + v[1], 0) / p.length; p = p.map(v => [cx + dx + (v[0] - cx) * kk, cz + dz + (v[1] - cz) * kk]); y0 = y1; };
        const b1 = H * r.ara(0.30, 0.46), b2 = H * r.ara(0.62, 0.78); kat(b1, r.ara(0.93, 0.98), 0.05); kat(b2, r.ara(0.86, 0.94), 0.09); kat(H, r.ara(0.45, 0.72), 0.16);
        if (o.dokuntu !== 0 && r.al() < (o.dokuntu ?? 0.5)) { const w = r.ara(0.28, 0.6), aa = a + r.ara(-0.5, 0.5) * G, cc = k + s * r.ara(0.05, 0.3); this.kesik(X ? this.cok(cc, aa, w, 7, 0.16) : this.cok(aa, cc, w, 7, 0.16), (o.taban ?? 0) - 0.15, (o.taban ?? 0) + w * r.ara(0.5, 0.95), r.ara(0.55, 0.75), m, { t: ton(), kat: false, lm: 0.6 }); }
      }
    }
  }
  // Peri bacası: geniş gövde, ince boyun, koyu başlık
  peri(x, z, y, r, h, o = {}) {
    const k = this.r, n = o.n || 9, t = o.t || '#ffffff', q = { t, lm: o.lm, kat: o.kat }; let p = this.cok(x, z, r, n, 0.1); const hal = (y0, y1, e, dx = 0, dz = 0, b) => { this.kesik(p, y0, y1, e, b ? 'tas' : 'kaya', { ...q, ...(b ? { t: o.baslik || '#a58a78' } : {}), dx, dz }); const c = p.reduce((s, v) => [s[0] + v[0] / p.length, s[1] + v[1] / p.length], [0, 0]); p = p.map(v => [c[0] + (v[0] - c[0]) * e + dx, c[1] + (v[1] - c[1]) * e + dz]); };
    const d = () => k.ara(-0.07, 0.07) * r; hal(y - (o.dip ?? 0.6), y + h * 0.28, 0.86, d(), d()); hal(y + h * 0.28, y + h * 0.56, 0.78, d(), d()); hal(y + h * 0.56, y + h * 0.78, 0.7, d(), d()); if (o.sivri) { hal(y + h * 0.78, y + h, 0.12); return; }
    const c = p.reduce((s, v) => [s[0] + v[0] / p.length, s[1] + v[1] / p.length], [0, 0]); p = p.map(v => [c[0] + (v[0] - c[0]) * 1.32, c[1] + (v[1] - c[1]) * 1.32]); hal(y + h * 0.78, y + h * 0.86, 1.12, 0, 0, 1); hal(y + h * 0.86, y + h, 0.42, d(), d(), 1);
  }
  // Ladin
  ladin(x, z, y, h, o = {}) { const r = this.r, R = o.r || h * 0.24, t = o.t || r.sec(['#6f8a5a', '#7d9662', '#5f7d52', '#86a06c']), n = 7; this.silindir(x, z, 0.16 + h * 0.012, y - 0.4, y + h * 0.5, 6, 'ahsap', { t: '#8a6a50', lm: o.lm || 0.5, kat: o.kat }); const kt = o.kt || 4, y0 = y + h * (o.bos ?? 0.2); for (let i = 0; i < kt; i++) { const a = i / kt, b = (i + 1.35) / kt, q = R * (1 - a * 0.78); this.kesik(this.cok(x + r.ara(-0.05, 0.05), z + r.ara(-0.05, 0.05), q, n, 0.12, r.ara(0, 1)), y0 + (y + h - y0) * a, Math.min(y + h, y0 + (y + h - y0) * b), i === kt - 1 ? 0.03 : 0.3, 'yaprak', { t, kat: false, lm: o.lm || 0.5, alt: 'yaprak' }); } }
  // Yapraklı ağaç / çalı topağı
  topak(x, y, z, r, o = {}) { const n = o.n || 8, m = 4, t = o.t || this.r.sec(['#a8b874', '#9ab068', '#b4c07c']); let q = []; for (let i = 0; i <= m; i++) { const u = -Math.PI / 2 * 0.86 + i / m * Math.PI * 0.93; q.push([Math.max(0.03, Math.cos(u) * r), y + Math.sin(u) * r * (o.yas || 0.82)]); } const d = this.r.ara(0, 1); for (let i = 0; i < m; i++) { const p = []; for (let k = 0; k < n; k++) { const a = (k + 0.5) / n * Math.PI * 2 + d; p.push([x + Math.cos(a) * q[i][0], z + Math.sin(a) * q[i][0]]); } this.kesik(p, q[i][1], q[i + 1][1], q[i + 1][0] / q[i][0], 'yaprak', { t, kat: false, lm: o.lm || 0.5 }); } }
  agac(x, z, y, h, o = {}) { const r = this.r; this.kesik(this.cok(x, z, 0.2 + h * 0.016, 7), y - 0.4, y + h * 0.62, 0.6, 'ahsap', { t: o.govde || '#9a8068', lm: 0.5, kat: o.kat }); const R = o.r || h * 0.3, t = o.t; for (const [a, b, c, s] of [[0, 0.72, 0, 1], [0.62, 0.6, 0.2, 0.72], [-0.5, 0.62, 0.45, 0.7], [-0.1, 0.92, -0.5, 0.66]]) this.topak(x + a * R + r.ara(-0.1, 0.1), y + h * b, z + c * R + r.ara(-0.1, 0.1), R * s, { t: t && typeof t !== 'string' ? r.sec(t) : t, lm: o.lm }); }
  // Beşik çatı: mahya ekseni ax ('x' ya da 'z'); s saçak payı
  besik(x0, z0, x1, z1, y, h, ax, o = {}) { const s = o.s ?? 0.45, e = 0.16, m = o.mat || 'kiremit', q = { t: o.t, lm: o.lm || 0.8, kat: o.kat }; const [a0, a1, b0, b1] = ax === 'x' ? [z0 - s, z1 + s, x0 - s, x1 + s] : [x0 - s, x1 + s, z0 - s, z1 + s], c = (a0 + a1) / 2, dy = -h * s / ((a1 - a0) / 2 - s); const X = ax === 'x' ? 'x' : 'z'; this.ext(X, [[a0, y + dy], [c, y + h], [c, y + h + e], [a0, y + dy + e]], b0, b1, m, q); this.ext(X, [[c, y + h], [a1, y + dy], [a1, y + dy + e], [c, y + h + e]], b0, b1, m, q); if (o.kalkan !== false) this.ext(X, [[a0 + s, y], [a1 - s, y], [c, y + h]], b0 + s + 0.02, b1 - s - 0.02, o.kalkan || 'ahsap', { t: o.tk, lm: o.lm, kat: o.kat }); }
  // Sıcak hava balonu
  balon(x, y, z, r, ren, o = {}) { const n = 14, L = [[0.12, -1.32], [0.42, -1.0], [0.78, -0.55], [0.98, -0.05], [0.96, 0.32], [0.76, 0.68], [0.42, 0.93], [0.03, 1.02]], q = { kat: false, lm: o.lm || 0.08 }; for (let i = 0; i < L.length - 1; i++) { const p = []; for (let k = 0; k < n; k++) { const a = (k + 0.5) / n * Math.PI * 2; p.push([x + Math.cos(a) * L[i][0] * r, z + Math.sin(a) * L[i][0] * r]); } this.kesik(p, y + L[i][1] * r, y + L[i + 1][1] * r, L[i + 1][0] / L[i][0], 'kumas', { ...q, t: ren[i % ren.length] }); } this.kutu(x - r * 0.13, y - r * 1.72, z - r * 0.13, x + r * 0.13, y - r * 1.52, z + r * 0.13, 'ahsap', { ...q, t: '#8a5a34' }); for (const a of [-1, 1]) for (const b of [-1, 1]) this.kutu(x + a * r * 0.12 - 0.03, y - r * 1.52, z + b * r * 0.12 - 0.03, x + a * r * 0.12 + 0.03, y - r * 1.28, z + b * r * 0.12 + 0.03, 'ahsap', { ...q, t: '#4a3a2a' }); }
  // Çömlek, saman balyası, taş/ahşap çit
  testi(x, z, y, h, t = '#b5673e', o = {}) { this.doner(x, z, [[0.2, 0], [0.36, 0.28], [0.38, 0.5], [0.24, 0.78], [0.13, 0.86], [0.18, 1]].map(p => [p[0] * h, y + p[1] * h]), 9, 'duz', { t, lm: 0.5, ...o }); }
  balya(x, z, y, r, w, ax, o = {}) { ax === 'x' ? this.yatik('x', z, y + r, r, x - w / 2, x + w / 2, 12, 'kumas', { t: '#d9b25c', ...o }) : this.yatik('z', x, y + r, r, z - w / 2, z + w / 2, 12, 'kumas', { t: '#d9b25c', ...o }); }
  cit(x0, z0, x1, z1, y, h = 1.05, o = {}) { const L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(L / 1.6)), kx = Math.abs(x1 - x0) > Math.abs(z1 - z0), t = o.t || '#a08064'; for (let i = 0; i <= n; i++) { const x = x0 + (x1 - x0) * i / n, z = z0 + (z1 - z0) * i / n; this.kutu(x - 0.06, y - 0.2, z - 0.06, x + 0.06, y + h, z + 0.06, 'ahsap', { t, lm: 0.5, kat: false }); } for (const k of [0.38, 0.78]) this.sus(Math.min(x0, x1) - (kx ? 0 : 0.03), y + h * k, Math.min(z0, z1) - (kx ? 0.03 : 0), Math.max(x0, x1) + (kx ? 0 : 0.03), y + h * k + 0.11, Math.max(z0, z1) + (kx ? 0.03 : 0), 'ahsap', { t, lm: 0.5 }); this.kutu(Math.min(x0, x1) - (kx ? 0 : 0.05), y, Math.min(z0, z1) - (kx ? 0.05 : 0), Math.max(x0, x1) + (kx ? 0 : 0.05), y + h, Math.max(z0, z1) + (kx ? 0.05 : 0), 'ahsap', { gor: false, f: 1 }); }
  sandik(x, z, y, s, o = {}) { return this.kutu(x - s / 2, y, z - s / 2, x + s / 2, y + (o.h || s), z + s / 2, 'sandik', o); }
  varil(x, z, y, t = '#8a4a34', o = {}) {
    this.silindir(x, z, 0.3, y, y + 0.9, 10, 'metal', { t, ...o });
    for (const h of [0.01, 0.3, 0.6, 0.865]) this.silindir(x, z, 0.315, y + h, y + h + 0.04, 10, 'metal', { t, kat: false, lm: 0.5 });
  }
  // Nakliye konteyneri: 6.1 x 2.44 x 2.6. yon 'x' veya 'z'
  konteyner(x, z, y, yon, t, o = {}) {
    const L = o.L || 6.1, W = 2.44, H = 2.6, k = yon === 'x', X = k ? L / 2 : W / 2, Z = k ? W / 2 : L / 2, koyu = renk(t).map(v => v * 0.72);
    const c = (a, b, d, e, f, g, m, q) => this.kutu(x + a, y + b, z + d, x + e, y + f, z + g, m, q);
    if (!o.acik) { c(-X + 0.06, 0.05, -Z + 0.06, X - 0.06, H - 0.03, Z - 0.06, 'oluklu', { t, kat: false }); c(-X, 0, -Z, X, H, Z, 'oluklu', { t, gor: false }); }
    else { // iki ucu açık, içinden geçilir
      if (k) { c(-X + 0.01, 0, -Z + 0.03, X - 0.01, H - 0.1, -Z + 0.11, 'oluklu', { t }); c(-X + 0.01, 0, Z - 0.11, X - 0.01, H - 0.1, Z - 0.03, 'oluklu', { t }); }
      else { c(-X + 0.03, 0, -Z + 0.01, -X + 0.11, H - 0.1, Z - 0.01, 'oluklu', { t }); c(X - 0.11, 0, -Z + 0.01, X - 0.03, H - 0.1, Z - 0.01, 'oluklu', { t }); }
      c(-X + 0.02, H - 0.1, -Z + 0.02, X - 0.02, H - 0.02, Z - 0.02, 'oluklu', { t }); c(-X + 0.05, 0, -Z + 0.11, X - 0.05, 0.05, Z - 0.11, 'ahsap', { t: '#b8a890' });
    }
    const S = { t: koyu, kat: false, lm: 0.5 };
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) c(sx * X, 0, sz * Z, sx * (X - 0.14), H, sz * (Z - 0.14), 'metal', S);
    for (const sy of [0.01, H - 0.15]) for (const s of [-1, 1]) {
      if (!(o.acik && sy < 1 && !k)) c(-X + 0.14, sy, s * (Z - 0.005), X - 0.14, sy + 0.14, s * (Z - 0.1), 'metal', S);
      if (!(o.acik && sy < 1 && k)) c(s * (X - 0.005), sy, -Z + 0.14, s * (X - 0.1), sy + 0.14, Z - 0.14, 'metal', S);
    }
    if (!o.acik) for (const s of o.kapi === 0 ? [] : [o.kapi || 1]) for (const q of [-0.8, -0.35, 0.35, 0.8]) k ? c(s * (X - 0.06), 0.16, q - 0.025, s * (X + 0.02), H - 0.16, q + 0.025, 'metal', S) : c(q - 0.025, 0.16, s * (Z - 0.06), q + 0.025, H - 0.16, s * (Z + 0.02), 'metal', S);
  }
  // Duvara dekal: yon = yüzün normali; (x,y,z) merkez
  dekal(ad, x, y, z, yon, w, h, o = {}) { this.dek.push({ ad, p: [x, y, z], yon, w, h, don: o.don || 0, al: o.al ?? 1, t: renk(o.t) }); }
  yer(ad, x0, z0, x1, z1, y0 = -5, y1 = 50) { this.yerler.push({ ad, k: [x0, z0, x1, z1, y0, y1] }); }
  dogus(tk, liste, yaw) { const d = tk === 'A' ? this.dogA : this.dogS; for (const [x, y, z, w] of liste) d.push([x, y, z, w ?? yaw]); }
  bolge(ad, x0, z0, x1, z1, y0, y1) { this.hedef.push({ ad, k: [x0, z0, x1, z1, y0, y1] }); }
}

/* ---------- Çarpışma verisi ---------- */
export function carpisma(y) {
  const l = [];
  for (const b of y.b) if (b.kat) {
    const f = { a: b.a, b: b.b, m: MALADI.indexOf(b.m) }; if (b.f) f.f = b.f;
    if (!b.eks) {
      const p = []; for (const q of b.yuz) p.push(...q.n, q.d);
      const var_ = (n) => b.yuz.some(q => q.n[0] * n[0] + q.n[1] * n[1] + q.n[2] * n[2] > 0.99999);
      for (let e = 0; e < 3; e++) for (const s of [1, -1]) { const n = [0, 0, 0]; n[e] = s; if (!var_(n)) p.push(...n, s > 0 ? b.b[e] : -b.a[e]); }
      f.p = p.map(v => Math.round(v * 1e6) / 1e6);
    }
    l.push(f);
  }
  return l;
}
const icinde = (b, p, e) => { if (p[0] < b.a[0] - e || p[0] > b.b[0] + e || p[1] < b.a[1] - e || p[1] > b.b[1] + e || p[2] < b.a[2] - e || p[2] > b.b[2] + e) return false; if (b.eks) return true; for (const q of b.yuz) if (q.n[0] * p[0] + q.n[1] * p[1] + q.n[2] * p[2] > q.d + e) return false; return true; };

/* ---------- Görünen yüzler, UV, ışık haritası yerleşimi ---------- */
export function orgu(y, yogunluk = 10, atlasW = 2048) {
  const gb = y.b.filter(b => b.gor), H = 4, izg = new Map();
  gb.forEach(b => { for (let i = Math.floor(b.a[0] / H); i <= Math.floor(b.b[0] / H); i++) for (let j = Math.floor(b.a[2] / H); j <= Math.floor(b.b[2] / H); j++) { const k = i * 1000 + j; (izg.get(k) || izg.set(k, []).get(k)).push(b); } });
  const kapali = (p, haric) => { for (const b of izg.get(Math.floor(p[0] / H) * 1000 + Math.floor(p[2] / H)) || []) if (b !== haric && icinde(b, p, -1e-5)) return true; return false; };
  const yl = []; let atilan = 0;
  for (const b of gb) for (const q of b.yuz) {
    const n = q.n; let T, B;
    // Oyuncunun asla göremeyeceği dış ve alt yüzler
    if (n[1] < -0.99 && b.a[1] <= -0.5) { atilan++; continue; }
    if (y.sinir && ((n[0] < -0.99 && b.a[0] <= y.sinir[0] + 0.01) || (n[0] > 0.99 && b.b[0] >= y.sinir[2] - 0.01) || (n[2] < -0.99 && b.a[2] <= y.sinir[1] + 0.01) || (n[2] > 0.99 && b.b[2] >= y.sinir[3] - 0.01))) { atilan++; continue; }
    if (Math.abs(n[1]) > 0.999) { T = [1, 0, 0]; B = [0, 0, 1]; }
    else { const l = Math.hypot(n[0], n[2]); T = [n[2] / l, 0, -n[0] / l]; B = [n[1] * T[2] - n[2] * T[1], n[2] * T[0] - n[0] * T[2], n[0] * T[1] - n[1] * T[0]]; if (B[1] < 0) B = B.map(v => -v); }
    // dönük kutuların üst yüzü: ilk kenara hizala
    if (Math.abs(n[1]) > 0.999 && q.uv === 'y' && !b.eks) { const e = [q.v[1][0] - q.v[0][0], 0, q.v[1][2] - q.v[0][2]], l = Math.hypot(...e); T = e.map(v => v / l); B = [-T[2], 0, T[0]]; }
    const dt = (a, c) => a[0] * c[0] + a[1] * c[1] + a[2] * c[2];
    const s = q.v.map(v => dt(v, T)), t = q.v.map(v => dt(v, B)), s0 = Math.min(...s), s1 = Math.max(...s), t0 = Math.min(...t), t1 = Math.max(...t), w = s1 - s0, h = t1 - t0;
    if (w < 1e-4 || h < 1e-4) continue;
    // Tamamen gizli mi?
    const cok = q.v.map((v, i) => [s[i], t[i]]), ic = (a, c) => { let k = false; for (let i = 0, j = cok.length - 1; i < cok.length; j = i++) if ((cok[i][1] > c) !== (cok[j][1] > c) && a < (cok[j][0] - cok[i][0]) * (c - cok[i][1]) / (cok[j][1] - cok[i][1]) + cok[i][0]) k = !k; return k; };
    const enaz = b.eks ? 2 : 7, nx = Math.max(enaz, Math.min(60, Math.ceil(w / 0.3) + 1)), ny = Math.max(enaz, Math.min(60, Math.ceil(h / 0.3) + 1)); let acik = false, say = 0;
    const P0 = [0, 1, 2].map(k => q.v[0][k] + (s0 - s[0]) * T[k] + (t0 - t[0]) * B[k]);
    for (let i = 0; i < nx && !acik; i++) for (let j = 0; j < ny; j++) {
      const a = w * (0.004 + 0.992 * i / (nx - 1)), c = h * (0.004 + 0.992 * j / (ny - 1)); if (!ic(s0 + a, t0 + c)) continue; say++;
      if (!kapali([0, 1, 2].map(k => P0[k] + a * T[k] + c * B[k] + n[k] * 0.004), b)) { acik = true; break; }
    }
    if (!acik && say) { atilan++; continue; }
    const M = MAL[q.m], uv = q.v.map((v, i) => q.uv === 'y' ? [(s[i] - s0) / w, (t[i] - t0) / h] : q.uv === 'w' && q.kayma !== undefined && Math.abs(n[1]) < 0.5 ? [(q.kayma + (s[i] - s0)) / (M.s * q.olc), t[i] / (M.s * q.olc)] : [(s[i] + q.of[0]) / (M.s * q.olc), (t[i] + q.of[1]) / (M.s * q.olc)]);
    const D = yogunluk * q.lm * (n[1] > 0.9 && b.b[1] > (y.catiY ?? 6.5) ? 0.2 : 1);
    yl.push({ q, b, n, T, B, P0, w, h, uv, nw: Math.max(1, Math.ceil(w * D)), nh: Math.max(1, Math.ceil(h * D)), st: q.v.map((v, i) => [(s[i] - s0) / w, (t[i] - t0) / h]) });
  }
  // Raf yerleşimi
  const PAD = 2, sira = yl.slice().sort((a, b) => b.nh - a.nh || b.nw - a.nw); let X = 0, Y = 0, RH = 0;
  for (const f of sira) { const W = f.nw + PAD * 2, Hh = f.nh + PAD * 2; if (W > atlasW) throw Error('yüz atlastan geniş ' + f.w); if (X + W > atlasW) { X = 0; Y += RH; RH = 0; } f.px = X + PAD; f.py = Y + PAD; X += W; RH = Math.max(RH, Hh); }
  const atlasH = Math.ceil((Y + RH) / 64) * 64;
  return { yl, atlasW, atlasH, atilan };
}
/* ---------- Çakışan yüz denetimi ---------- */
export function cakisma(o) {
  const g = new Map(), kot = []; for (const f of o.yl) { const k = f.n.map(v => v.toFixed(3)).join() + '|' + Math.round(f.q.d * 500); (g.get(k) || g.set(k, []).get(k)).push(f); }
  const ic = (f, p) => { const c = [f.T, f.B].map(t => t[0] * (p[0] - f.P0[0]) + t[1] * (p[1] - f.P0[1]) + t[2] * (p[2] - f.P0[2])); const x = c[0] / f.w, y = c[1] / f.h; let k = false; for (let i = 0, j = f.st.length - 1; i < f.st.length; j = i++) { const [xi, yi] = f.st[i], [xj, yj] = f.st[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) k = !k; } return k; };
  for (const l of g.values()) for (let i = 0; i < l.length; i++) for (let j = i + 1; j < l.length; j++) {
    const a = l[i].w * l[i].h < l[j].w * l[j].h ? l[i] : l[j], b = a === l[i] ? l[j] : l[i]; let s = 0; let or = null;
    for (let u = 0; u < 9; u++) for (let v = 0; v < 9; v++) { const p = [0, 1, 2].map(k => a.P0[k] + a.T[k] * a.w * (u + .5) / 9 + a.B[k] * a.h * (v + .5) / 9); if (ic(a, p) && ic(b, p)) { s++; or = or || p; } }
    if (s && a.w * a.h * s / 81 > (a.q.m === b.q.m && a.q.t.join() === b.q.t.join() ? 0.03 : 0.008)) kot.push([a.q.m + '/' + b.q.m, a.n.map(v => +v.toFixed(2)), or.map(v => +v.toFixed(2)), +(a.w * a.h * s / 81).toFixed(3)]);
  }
  return kot;
}
/* ---------- Pişiriciye ve oyuna aktar ---------- */
export function pisirVerisi(y, o, sonda) {
  const f32 = [], gb = y.b.filter(b => b.gor && b.m !== 'su'); const alb = q => { const c = MAL[q.m].c; return c.map((v, i) => Math.min(0.9, lin(v / 255) * lin(q.t[i]))); };
  const bas = [gb.length, o.yl.length, o.atlasW, o.atlasH, sonda.length / 3, ...y.gun.yon, ...y.gun.renk, y.gun.boy, ...y.gok.ust, ...y.gok.ufuk, ...y.gok.yer, y.gok.kapali ? 1 : 0];
  f32.push(...bas);
  for (const b of gb) { f32.push(...b.a, ...b.b, b.yuz.length); for (const q of b.yuz) f32.push(...q.n, q.d, ...alb(q), ...(q.e || [0, 0, 0])); }
  for (const f of o.yl) { f32.push(f.px, f.py, f.nw, f.nh, ...f.P0, ...f.T.map(v => v * f.w), ...f.B.map(v => v * f.h), ...f.n, ...(f.q.eg || [0, 0, 0]), ...(f.q.e || [0, 0, 0]), f.st.length); for (const s of f.st) f32.push(...s); }
  for (const v of sonda) f32.push(v);
  return Buffer.from(new Float32Array(f32).buffer);
}
export function orguVerisi(o) {
  const g = {}; for (const f of o.yl) (g[f.q.m] ||= []).push(f);
  const gr = [], poz = [], nor = [], uv = [], uv1 = [], rk = [], ix = []; let vs = 0;
  for (const m of Object.keys(g).sort((a, b) => MALADI.indexOf(a) - MALADI.indexOf(b))) {
    const bas = ix.length;
    for (const f of g[m]) {
      f.q.v.forEach((v, i) => {
        poz.push(...v); nor.push(...f.n.map(c => Math.round(c * 127)), 0); uv.push(...f.uv[i]);
        uv1.push(Math.round((f.px + f.st[i][0] * f.nw) / o.atlasW * 65535), Math.round((f.py + f.st[i][1] * f.nh) / o.atlasH * 65535)); rk.push(...f.q.t.map(c => Math.round(lin(Math.min(1, c)) * 255)), 255);
      });
      for (let i = 1; i < f.q.v.length - 1; i++) ix.push(vs, vs + i, vs + i + 1); vs += f.q.v.length;
    }
    gr.push([MALADI.indexOf(m), bas, ix.length - bas]);
  }
  const b = [new Float32Array(poz), new Float32Array(uv), new Uint16Array(uv1), new Int8Array(nor), new Uint8Array(rk), new Uint32Array(ix)].map(a => Buffer.from(a.buffer));
  return { bas: { v: vs, i: ix.length, gr }, veri: Buffer.concat(b) };
}
// Dekallerin ışık haritası koordinatları altındaki yüzden alınır
export function dekalVerisi(y, o) {
  const Y = { 'x+': [[1, 0, 0], [0, 0, -1]], 'x-': [[-1, 0, 0], [0, 0, 1]], 'z+': [[0, 0, 1], [1, 0, 0]], 'z-': [[0, 0, -1], [-1, 0, 0]], 'y+': [[0, 1, 0], [1, 0, 0]] }, cik = [];
  for (const d of y.dek) {
    const [n, T0] = Y[d.yon]; let U0 = d.yon === 'y+' ? [0, 0, -1] : [0, 1, 0]; const r = d.don * Math.PI / 180, c = Math.cos(r), s = Math.sin(r), T = T0.map((v, i) => v * c + U0[i] * s), Up = U0.map((v, i) => v * c - T0[i] * s);
    let en = null, eu = 0.4;
    for (const f of o.yl) {
      if (f.n[0] * n[0] + f.n[1] * n[1] + f.n[2] * n[2] < 0.999) continue; const u = n[0] * d.p[0] + n[1] * d.p[1] + n[2] * d.p[2] - f.q.d; if (Math.abs(u) > eu) continue;
      const a = [f.T, f.B].map(t => t[0] * (d.p[0] - f.P0[0]) + t[1] * (d.p[1] - f.P0[1]) + t[2] * (d.p[2] - f.P0[2])); if (a[0] < -0.01 || a[0] > f.w + 0.01 || a[1] < -0.01 || a[1] > f.h + 0.01) continue; eu = Math.abs(u); en = f;
    }
    if (!en) { console.warn('  dekal yüzey bulamadı:', d.ad, d.p); continue; }
    const kay = en.q.d - (n[0] * d.p[0] + n[1] * d.p[1] + n[2] * d.p[2]) + 0.006, v = [], l = [];
    for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
      const p = [0, 1, 2].map(k => d.p[k] + T[k] * a * d.w / 2 + Up[k] * b * d.h / 2 + n[k] * kay); v.push(...p.map(q => Math.round(q * 1e4) / 1e4));
      const e = [en.T, en.B].map(t => t[0] * (p[0] - en.P0[0]) + t[1] * (p[1] - en.P0[1]) + t[2] * (p[2] - en.P0[2]));
      l.push(+((en.px + Math.min(1, Math.max(0, e[0] / en.w)) * en.nw) / o.atlasW).toFixed(5), +((en.py + Math.min(1, Math.max(0, e[1] / en.h)) * en.nh) / o.atlasH).toFixed(5));
    }
    cik.push({ d: d.ad, v, l, a: d.al, t: d.t });
  }
  return cik;
}
