// Sis: atıldığı odayı dolduran, mermiyle delinen, el bombasıyla açılan duman. DOM'a bağlı değildir.
// Oda sahibi botların görüşünü, her oyuncu kendi ekranındaki dumanı aynı hesapla bulur; ağdan yalnızca patlama yeri gider.
export const SG = .25, SX = 44, SY = 24, SZ = 44; // hücre kenarı (m) ve ızgara boyu
const N = SX * SY * SZ, YOK = 65535, HACIM = 5000, EN_UZAK = 215, KENAR = 32, ALT = 8; // yol maliyeti: 10 = bir hücre
export const SIS_AC = 1, SIS_SON = 2; // saniye: açılma ve sonunda dağılma süresi
const idx = (i, j, k) => (k * SY + j) * SX + i, kis = (v, a, b) => v < a ? a : v > b ? b : v, yum = t => t * t * (3 - 2 * t);
// 26 komşu: yukarı çıkmak zor, aşağı akmak kolay
const KOM = []; for (let c = -1; c <= 1; c++) for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) if (a || b || c) KOM.push([a, b, c, idx(a, b, c), Math.round(10 * Math.sqrt(a * a + c * c + (b > 0 ? 1.5 : b < 0 ? .9 : 0)))]);

const ALTI = KOM.filter(q => Math.abs(q[0]) + Math.abs(q[1]) + Math.abs(q[2]) === 1);

// Duvarların kapladığı hücreler. Hücreye değen her fırça onu kapatır, böylece ince duvardan duman sızmaz
function katilar(w, ox, oy, oz) {
  const K = new Uint8Array(N), e = .03, h = SG / 2 - .02;
  const ar = (a, b, o, n) => { let i = Math.floor((a - o + e) / SG), j = Math.ceil((b - o - e) / SG) - 1; if (j < i) i = j = Math.floor(((a + b) / 2 - o) / SG); return [Math.max(0, i), Math.min(n - 1, j)]; };
  for (const f of w.f) {
    if (f.f & 1 || f.a[0] > ox + SX * SG || f.b[0] < ox || f.a[1] > oy + SY * SG || f.b[1] < oy || f.a[2] > oz + SZ * SG || f.b[2] < oz) continue;
    const [i0, i1] = ar(f.a[0], f.b[0], ox, SX), [j0, j1] = ar(f.a[1], f.b[1], oy, SY), [k0, k1] = ar(f.a[2], f.b[2], oz, SZ), p = f.p;
    for (let k = k0; k <= k1; k++) for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const q = idx(i, j, k); if (K[q]) continue; let dis = false;
      if (p) { const x = ox + (i + .5) * SG, y = oy + (j + .5) * SG, z = oz + (k + .5) * SG; for (let m = 0; m < p.length; m += 4) if (p[m] * x + p[m + 1] * y + p[m + 2] * z - p[m + 3] > (Math.abs(p[m]) + Math.abs(p[m + 1]) + Math.abs(p[m + 2])) * h) { dis = true; break; } }
      if (!dis) K[q] = 1;
    }
  }
  return K;
}
// Bir hücreden başlayıp boşluklardan yayılır: her hücreye en kısa yolun maliyeti. enN hücre dolunca durur
function yayil(K, bas, enC, enN) {
  const M = new Uint16Array(N).fill(YOK), sira = Array.from({ length: enC + 20 }, () => null), l = []; let c = 0; M[bas] = 0; sira[0] = [bas];
  for (; c <= enC && l.length < enN; c++) {
    const s = sira[c]; if (!s) continue;
    for (let q = 0; q < s.length; q++) {
      const a = s[q]; if (M[a] !== c) continue; l.push(a); const i = a % SX, j = (a / SX | 0) % SY, k = a / (SX * SY) | 0;
      for (const [x, y, z, d, u] of KOM) { const X = i + x, Y = j + y, Z = k + z; if (X < 0 || Y < 0 || Z < 0 || X >= SX || Y >= SY || Z >= SZ) continue; const b = a + d, t = c + u; if (K[b] || t >= M[b] || t > enC) continue; M[b] = t; (sira[t] ||= []).push(b); }
    }
  }
  return { M, l, c: Math.max(1, c - 1) };
}
// Aynı sis hem oda sahibinin kurallarında hem ekranında lazım: son hesaplananlar saklanır
const bellek = new Map();
function kalip(w, x, y, z) {
  const ad = `${w.f.length}|${x}|${y}|${z}`, v = bellek.get(ad); if (v && v.w === w.f) return v;
  const ox = (Math.floor(x / SG) - SX / 2) * SG, oy = (Math.floor(y / SG) - ALT) * SG, oz = (Math.floor(z / SG) - SZ / 2) * SG, K = katilar(w, ox, oy, oz);
  let bas = -1, eu = 1e9; const ci = SX / 2, cj = Math.floor((y + .2 - oy) / SG), ck = SZ / 2; // yerdeki bombanın hemen üstü, doluysa en yakın boşluk
  for (let k = -3; k <= 3; k++) for (let j = -2; j <= 4; j++) for (let i = -3; i <= 3; i++) { const Y = cj + j; if (Y < 0 || Y >= SY) continue; const q = idx(ci + i, Y, ck + k), u = i * i + k * k + (j < 0 ? 3 : 1) * j * j; if (!K[q] && u < eu) { eu = u; bas = q; } }
  const s = { w: w.f, ox, oy, oz, K, M: null, l: [], c: 1 }; if (bas >= 0) { const r = yayil(K, bas, EN_UZAK, HACIM); s.M = r.M; s.l = r.l; s.c = r.c; }
  // Duvarın içine bir hücre taşır ki duman yüzeye boşluksuz otursun. İnce duvarın öbür yüzü açıksa taşmaz
  const ek = new Map(), bos6 = (i, j, k) => { for (const [X, Y, Z] of ALTI) { const a = i + X, b = j + Y, c = k + Z; if (a < 0 || b < 0 || c < 0 || a >= SX || b >= SY || c >= SZ) continue; const q = idx(a, b, c); if (!K[q] && s.M[q] === YOK) return true; } return false; };
  for (const a of s.l) { const i = a % SX, j = (a / SX | 0) % SY, k = a / (SX * SY) | 0, m = s.M[a]; for (const [X, Y, Z, d] of KOM) { const b = a + d; if (i + X < 0 || j + Y < 0 || k + Z < 0 || i + X >= SX || j + Y >= SY || k + Z >= SZ || !K[b]) continue; const e = ek.get(b); if (e === undefined) ek.set(b, bos6(i + X, j + Y, k + Z) ? YOK : m); else if (e !== YOK && m < e) ek.set(b, m); } }
  for (const [b, m] of ek) if (m === YOK) ek.delete(b);
  s.li = Int32Array.from([...s.l, ...ek.keys()]); s.mal = Uint16Array.from([...s.l.map(a => s.M[a]), ...ek.values()]);
  // Izgaranın sınırına dayanan duman bıçakla kesilmiş gibi bitmesin
  s.kes = Uint8Array.from(s.li, a => { const i = a % SX, j = (a / SX | 0) % SY, k = a / (SX * SY) | 0; return Math.min(255, 64 * Math.min(i, j, k, SX - 1 - i, SY - 1 - j, SZ - 1 - k)); });
  const mn = [SX, SY, SZ], mx = [0, 0, 0]; for (const a of s.li) [a % SX, (a / SX | 0) % SY, a / (SX * SY) | 0].forEach((v, e) => { if (v < mn[e]) mn[e] = v; if (v > mx[e]) mx[e] = v; });
  s.a = [ox + mn[0] * SG, oy + mn[1] * SG, oz + mn[2] * SG]; s.b = [ox + (mx[0] + 1) * SG, oy + (mx[1] + 1) * SG, oz + (mx[2] + 1) * SG];
  bellek.set(ad, s); if (bellek.size > 12) bellek.delete(bellek.keys().next().value); return s;
}
export class Sis {
  // w: çarpışma dünyası, (x,y,z): bombanın durduğu yer (iki ondalık, herkeste aynı)
  constructor(w, x, y, z) { this.k = kalip(w, x, y, z); this.x = x; this.y = y; this.z = z; this.d = new Uint8Array(N + 1); this.dl = []; this.t = 0; this.F = -1; this.tam = null; this.sol = 1; this.kirli = true; this.bos = !this.k.l.length; }
  // Mermi yolu: a'dan b'ye r yarıçaplı tünel. guc: açık kalma çarpanı
  del(ax, ay, az, bx, by, bz, r, guc = 1) {
    // Sisin kutusuna giren parça yeter
    const { a, b } = this.k, A = [ax, ay, az], D = [bx - ax, by - ay, bz - az]; let t0 = 0, t1 = 1; for (let e = 0; e < 3; e++) { if (Math.abs(D[e]) < 1e-9) { if (A[e] < a[e] - r || A[e] > b[e] + r) return false; continue; } let p = (a[e] - r - A[e]) / D[e], q = (b[e] + r - A[e]) / D[e]; if (p > q) [p, q] = [q, p]; t0 = Math.max(t0, p); t1 = Math.min(t1, q); } if (t0 >= t1) return false;
    if (this.dl.length > 27) this.dl.splice(this.dl.findIndex(q => !q.mes), 1); this.dl.push({ x: ax + D[0] * t0, y: ay + D[1] * t0, z: az + D[2] * t0, X: ax + D[0] * t1, Y: ay + D[1] * t1, Z: az + D[2] * t1, r, t: 0, tut: .32 * guc, kap: .62 * guc }); this.taze = true; return true;
  }
  // El bombası: patladığı yerden duvarların izin verdiği kadar açar, duman kenarlardan geri dolar
  patlat(x, y, z, r = 4.7) {
    const { ox, oy, oz, K } = this.k, i = Math.floor((x - ox) / SG), j = Math.floor((y + .15 - oy) / SG), k = Math.floor((z - oz) / SG); let mes = null;
    if (i >= 0 && j >= 0 && k >= 0 && i < SX && j < SY && k < SZ) { let bas = idx(i, j, k); if (K[bas] && j + 1 < SY) bas += SX; if (!K[bas]) mes = yayil(K, bas, Math.ceil(r / SG * 10) + 12, 1e9).M; }
    this.dl.push({ x, y, z, r, mes, kure: 1, t: 0, tut: 1.1, kap: 1.7 }); this.taze = true;
  }
  // dt: geçen süre, kal: dağılmasına kalan süre (sn). Yoğunluk değiştiyse true döner
  ilerle(dt, kal = 1e9) {
    this.t += dt; this.taze = false; this.sol = kis(kal / SIS_SON, 0, 1); const { li, mal, kes, c } = this.k, d = this.d, u = kis(this.t / SIS_AC, 0, 1), F = c * (1 - (1 - u) ** 3) + (u >= 1 ? 0 : -2), eskiD = this.dl.length; for (const h of this.dl) h.t += dt; this.dl = this.dl.filter(h => h.t < h.tut + h.kap);
    if (this.F === F && !this.dl.length && !eskiD && !this.kirli) return false;
    if (this.F !== F || !this.tam) { this.tam ||= new Uint8Array(N); for (let q = 0; q < li.length; q++) { const e = (F - mal[q]) / KENAR; this.tam[li[q]] = e <= 0 ? 0 : e >= 1 ? kes[q] : e * kes[q]; } this.F = F; }
    d.set(this.tam); for (const h of this.dl) { const s = Math.min(1, h.t / .05) * (h.t < h.tut ? 1 : 1 - yum((h.t - h.tut) / h.kap)); if (h.kure) this.kureOy(h, s); else this.tunelOy(h, s); } this.kirli = false; return true;
  }
  tunelOy(h, s) {
    const { ox, oy, oz } = this.k, d = this.d, r = h.r * (.5 + .5 * s), a = [(h.x - ox) / SG - .5, (h.y - oy) / SG - .5, (h.z - oz) / SG - .5], b = [(h.X - ox) / SG - .5, (h.Y - oy) / SG - .5, (h.Z - oz) / SG - .5], v = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], L2 = v[0] ** 2 + v[1] ** 2 + v[2] ** 2 || 1, R = r / SG, e = Math.abs(v[0]) > Math.abs(v[1]) ? (Math.abs(v[0]) > Math.abs(v[2]) ? 0 : 2) : (Math.abs(v[1]) > Math.abs(v[2]) ? 1 : 2), f = e === 0 ? 1 : 0, g = e === 2 ? 1 : 2, B = [SX, SY, SZ], P = [1, SX, SX * SY], g1 = 1 - s;
    // Baskın eksen boyunca dilim dilim gez, her dilimde ışının çevresindeki birkaç hücreye bak
    const u0 = Math.max(0, Math.floor(Math.min(a[e], b[e]) - R)), u1 = Math.min(B[e] - 1, Math.ceil(Math.max(a[e], b[e]) + R)), W = Math.ceil(R * 1.75 + .5);
    for (let u = u0; u <= u1; u++) {
      const t = kis((u - a[e]) / (v[e] || 1e-9), 0, 1), cf = a[f] + v[f] * t, cg = a[g] + v[g] * t;
      for (let m = Math.max(0, Math.round(cf) - W), m1 = Math.min(B[f] - 1, Math.round(cf) + W); m <= m1; m++) for (let n = Math.max(0, Math.round(cg) - W), n1 = Math.min(B[g] - 1, Math.round(cg) + W); n <= n1; n++) {
        const q = u * P[e] + m * P[f] + n * P[g]; if (!d[q]) continue; const x = u - a[e], y = m - a[f], z = n - a[g], w = kis((x * v[e] + y * v[f] + z * v[g]) / L2, 0, 1), X = x - v[e] * w, Y = y - v[f] * w, Z = z - v[g] * w, o = Math.sqrt(X * X + Y * Y + Z * Z) / R; if (o >= 1.3) continue; const y1 = o <= .55 ? 1 : 1 - yum((o - .55) / .75); d[q] *= 1 - y1 * (1 - g1);
      }
    }
  }
  kureOy(h, s) {
    // Kapanırken açıklık kenardan merkeze doğru küçülür
    const { ox, oy, oz, li } = this.k, d = this.d, r = h.r * (h.t < h.tut ? Math.min(1, .3 + h.t / .12) : .25 + .75 * s), g = Math.min(1, s * 2.2), ic = r - .9;
    for (let q = 0; q < li.length; q++) { const a = li[q]; if (!d[a]) continue; let u; if (h.mes && h.mes[a] !== YOK) u = h.mes[a] * SG / 10; else if (h.mes) { if (!this.k.K[a]) continue; u = this.uzak(a, h); } else u = this.uzak(a, h); if (u >= r) continue; d[a] *= 1 - g * (u <= ic ? 1 : 1 - yum((u - ic) / .9)); }
  }
  uzak(a, h) { const { ox, oy, oz } = this.k; return Math.sqrt((ox + (a % SX + .5) * SG - h.x) ** 2 + (oy + ((a / SX | 0) % SY + .5) * SG - h.y) ** 2 + (oz + ((a / (SX * SY) | 0) + .5) * SG - h.z) ** 2); }
  // Duman bu noktaya ulaşıyor mu? (yangın söndürme)
  kaplar(x, y, z) { const { ox, oy, oz, M } = this.k, i = Math.floor((x - ox) / SG), j = Math.floor((y - oy) / SG), k = Math.floor((z - oz) / SG); return !!M && i >= 0 && j >= 0 && k >= 0 && i < SX && j < SY && k < SZ && M[idx(i, j, k)] <= this.k.c - KENAR / 2; }
  // Noktadaki yoğunluk (0-1)
  yog(x, y, z) { const { ox, oy, oz } = this.k, i = Math.floor((x - ox) / SG), j = Math.floor((y - oy) / SG), k = Math.floor((z - oz) / SG); return i < 0 || j < 0 || k < 0 || i >= SX || j >= SY || k >= SZ ? 0 : this.d[idx(i, j, k)] / 255; }
  // İki nokta arasında kaç metre yoğun duman var? Yarım metreden çoğu görüşü kapatır
  arada(ax, ay, az, bx, by, bz, yeter = 1e9) {
    const { a, b } = this.k, A = [ax, ay, az], D = [bx - ax, by - ay, bz - az], L = Math.sqrt(D[0] ** 2 + D[1] ** 2 + D[2] ** 2); if (L < 1e-6) return 0; let t0 = 0, t1 = 1; for (let e = 0; e < 3; e++) { if (Math.abs(D[e]) < 1e-9) { if (A[e] < a[e] || A[e] > b[e]) return 0; continue; } let p = (a[e] - A[e]) / D[e], q = (b[e] - A[e]) / D[e]; if (p > q) [p, q] = [q, p]; if (p > t0) t0 = p; if (q < t1) t1 = q; } if (t0 >= t1) return 0;
    const n = Math.ceil((t1 - t0) * L / .2), du = (t1 - t0) * L / n; let o = 0; for (let i = 0; i < n; i++) { const t = t0 + (t1 - t0) * (i + .5) / n, e = this.yog(ax + D[0] * t, ay + D[1] * t, az + D[2] * t) * this.sol; if (e > .12) { o += du * (e >= .5 ? 1 : yum((e - .12) / .38)); if (o > yeter) return o; } } return o;
  }
}
export const SIS_KAPAR = .5;
// Sislerin toplamı bu iki noktayı birbirinden gizliyor mu?
export function sisKapali(l, ax, ay, az, bx, by, bz) { let o = 0; for (const s of l) { o += s.arada(ax, ay, az, bx, by, bz, SIS_KAPAR); if (o > SIS_KAPAR) return true; } return false; }
// Merminin sisteki yolu: tek mermide en uzak iz noktası, saçmada iz noktalarının ortası
export function sisYolu(o, u, s) { let k = 0; if (s.sacma) { const c = [0, 0, 0], n = u.length / 3; for (let i = 0; i < u.length; i++) c[i % 3] += u[i] / n; return c; } let en = -1; for (let i = 0; i < u.length; i += 3) { const d = (u[i] - o[0]) ** 2 + (u[i + 1] - o[1]) ** 2 + (u[i + 2] - o[2]) ** 2; if (d > en) { en = d; k = i; } } return [u[k], u[k + 1], u[k + 2]]; }
// Silahın siste açtığı deliğin yarıçapı ve açık kalma çarpanı
export const sisDelik = s => s.sacma ? [.62, 1.25] : s.tur === 'nisanci' ? [s.yari ? .42 : .55, 1.6] : s.tur === 'tufek' || s.tur === 'agir' ? [.36, 1] : s.hasar > 50 ? [.4, 1.1] : [.3, .9];
