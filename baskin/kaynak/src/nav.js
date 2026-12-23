// Yol ağı: botlar için ızgara düğümleri ve geçişler.
export class Nav {
  // veri: Int16 [n, g*100, x0*10, z0*10] + n*(ix,iz,y*100) + n*8 hedef (tür = üst 2 bit ayrı dizide)
  constructor(buf) {
    const h = new Int16Array(buf, 0, 4); this.n = h[0]; this.g = h[1] / 100; this.x0 = h[2] / 10; this.z0 = h[3] / 10; const n = this.n; let o = 8;
    this.d = new Int16Array(buf, o, n * 3); o += n * 6; this.k = new Int16Array(buf, o, n * 8); o += n * 16; this.tur = new Uint8Array(buf, o, n * 8);
    this.x = new Float32Array(n); this.y = new Float32Array(n); this.z = new Float32Array(n); this.iz = new Map();
    for (let i = 0; i < n; i++) { this.x[i] = this.x0 + (this.d[i * 3] + .5) * this.g; this.z[i] = this.z0 + (this.d[i * 3 + 1] + .5) * this.g; this.y[i] = this.d[i * 3 + 2] / 100; const a = this.d[i * 3] * 1000 + this.d[i * 3 + 1]; (this.iz.get(a) || this.iz.set(a, []).get(a)).push(i); }
    this.G = new Float32Array(n); this.F = new Float32Array(n); this.P = new Int32Array(n); this.S = new Int32Array(n); this.sira = 0; this.tehlike = new Float32Array(n);
  }
  yakin(x, y, z, r = 3) {
    const ix = Math.floor((x - this.x0) / this.g), iz = Math.floor((z - this.z0) / this.g); let en = -1, eu = 1e9;
    for (let q = 0; q <= r; q++) { for (let a = -q; a <= q; a++) for (let b = -q; b <= q; b++) { if (Math.max(Math.abs(a), Math.abs(b)) !== q) continue; for (const i of this.iz.get((ix + a) * 1000 + iz + b) || []) { const dy = this.y[i] - y, u = (this.x[i] - x) ** 2 + (this.z[i] - z) ** 2 + dy * dy * (dy > 0.6 ? 12 : 4); if (u < eu) { eu = u; en = i; } } } if (en >= 0 && eu < (q * this.g) ** 2 + 0.5) break; } return en;
  }
  // A*: düğüm listesi döndürür
  yol(a, b, dag = 0) {
    if (a < 0 || b < 0) return null; if (a === b) return [a]; const { G, F, P, S, k, tur } = this, s = ++this.sira, yig = [a]; const h = i => Math.hypot(this.x[i] - this.x[b], (this.y[i] - this.y[b]) * 1.5, this.z[i] - this.z[b]);
    G[a] = 0; F[a] = h(a); P[a] = -1; S[a] = s * 2; let ad = 0;
    const it = (i) => { let c = yig.length; yig.push(i); while (c) { const p = (c - 1) >> 1; if (F[yig[p]] <= F[i]) break; yig[c] = yig[p]; c = p; } yig[c] = i; };
    const ce = () => { const t = yig[0], l = yig.pop(); if (yig.length) { let c = 0; const n = yig.length; for (;;) { let m = 2 * c + 1; if (m >= n) break; if (m + 1 < n && F[yig[m + 1]] < F[yig[m]]) m++; if (F[yig[m]] >= F[l]) break; yig[c] = yig[m]; c = m; } yig[c] = l; } return t; };
    while (yig.length && ad++ < 30000) {
      const i = ce(); if (S[i] === s * 2 + 1) continue; if (i === b) { const y = []; for (let q = b; q >= 0; q = P[q]) y.push(q); return y.reverse(); } S[i] = s * 2 + 1;
      for (let c = 0; c < 8; c++) { const j = k[i * 8 + c]; if (j < 0 || S[j] === s * 2 + 1) continue; const t = tur[i * 8 + c], u = Math.hypot(this.x[i] - this.x[j], this.y[i] - this.y[j], this.z[i] - this.z[j]) + (t === 1 ? 2.5 : t === 2 ? 1.5 : 0) + this.tehlike[j] + (dag ? ((j * 7919 + dag * 104729) % 97) / 97 * 0.8 : 0), g = G[i] + u; if (S[j] === s * 2 && g >= G[j]) continue; G[j] = g; F[j] = g + h(j); P[j] = i; S[j] = s * 2; it(j); }
    }
    return null;
  }
  uzunluk(y) { let u = 0; for (let i = 1; i < y.length; i++) u += Math.hypot(this.x[y[i]] - this.x[y[i - 1]], this.z[y[i]] - this.z[y[i - 1]]); return u; }
}
