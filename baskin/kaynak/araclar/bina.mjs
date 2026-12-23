// Bina cepheleri: pencere, kepenk, saçak, cumba. Açıkta kalan duvarlara kendiliğinden yerleşir.
import { Yapi, carpisma, renk } from './yapi.mjs';
import { Dunya } from '../src/world.js';
Yapi.prototype.bina = function (x0, z0, x1, z1, h, o = {}) {
  const b = this.kutu(x0, o.alt ?? -1, z0, x1, h, z1, o.mat || 'tas', { t: o.t, of: o.of });
  (this.binalar ||= []).push({ x0, z0, x1, z1, h, alt: o.alt ?? -1, o }); return b;
};
Yapi.prototype.cepheler = function (s) {
  const w = new Dunya(carpisma(this)), r = this.r, bos = (x, y, z) => !w.dolu(x, y, z, 0.01, 0.01, 0.01, false);
  for (const B of this.binalar || []) {
    const o = B.o; if (o.sade) continue;
    for (const [e, yon] of [['x', -1], ['x', 1], ['z', -1], ['z', 1]]) {
      if (o.yon && !o.yon.includes(e + (yon > 0 ? '+' : '-'))) continue;
      const k = e === 'x' ? (yon > 0 ? B.x1 : B.x0) : (yon > 0 ? B.z1 : B.z0), a0 = e === 'x' ? B.z0 : B.x0, a1 = e === 'x' ? B.z1 : B.x1;
      const P = (a, y, d) => e === 'x' ? [k + yon * d, y, a] : [a, y, k + yon * d], acik = (a, y, d) => bos(...P(a, y, d)) && !bos(...P(a, y, -0.1));
      // kutu yardımcı: a aralığı, y aralığı, d derinlik aralığı
      const K = (p0, p1, y0, y1, d0, d1, m, q) => e === 'x' ? this.kutu(k + yon * d0, y0, p0, k + yon * d1, y1, p1, m, q) : this.kutu(p0, y0, k + yon * d0, p1, y1, k + yon * d1, m, q);
      // saçak: açık parçalar
      const adim = 0.5; let bas = null; const parca = [];
      for (let a = a0 + adim / 2; a < a1; a += adim) { const v = acik(a, B.h - 0.2, 0.12); if (v && bas === null) bas = a - adim / 2; if (!v && bas !== null) { parca.push([bas, a - adim / 2]); bas = null; } } if (bas !== null) parca.push([bas, a1]);
      for (const [p, q] of parca) if (q - p > 0.9) { K(p, q, B.h - 0.32, B.h - 0.1, 0, 0.16, o.sacak || s.sacak || 'tas', { t: s.sacakRenk, kat: false, lm: 0.4 }); if (s.cift) K(p, q, B.h - 0.48, B.h - 0.32, 0, 0.08, o.sacak || s.sacak || 'tas', { t: s.sacakRenk, kat: false, lm: 0.4 }); }
      // pencereler
      const aralik = o.aralik || s.aralik || 3.2, n = Math.floor((a1 - a0 - 0.8) / aralik), pay = (a1 - a0 - n * aralik) / 2;
      for (let i = 0; i < n; i++) {
        const m = a0 + pay + aralik * (i + 0.5);
        // yerel zemin
        const q = P(m, B.h - 0.3, 0.7), t = w.tara(q[0], q[1], q[2], q[0], -3, q[2], 0, 0, 0, false); if (t.ic) continue; const zem = q[1] + (-3 - q[1]) * t.t;
        for (let kat = 0; kat < 3; kat++) {
          const W = s.gen || 0.95, Hh = kat ? s.yuk || 1.5 : s.yuk0 || 1.15, y = zem + (kat ? 1.65 + kat * 3.0 : 1.95); if (y + Hh + 0.7 > B.h) continue;
          if (kat === 0 && r.al() < (s.altBos ?? 0.45)) continue; if (kat && r.al() < 0.1) continue;
          let tm = true; for (const da of [-W / 2 - 0.35, 0, W / 2 + 0.35]) for (const dy of [-0.35, Hh / 2, Hh + 0.4]) if (!acik(m + da, y + dy, 0.1) || !bos(...P(m + da, y + dy, 0.55))) tm = false;
          if (!tm) continue;
          const yn = e + (yon > 0 ? '+' : '-'); if (this.dek.some(d => d.yon === yn && Math.abs((e === 'x' ? d.p[0] : d.p[2]) - k) < 0.3 && !/leke|catlak/.test(d.ad) && Math.abs((e === 'x' ? d.p[2] : d.p[0]) - m) < d.w / 2 + W / 2 + 0.55 && Math.abs(d.p[1] - y - Hh / 2) < d.h / 2 + Hh / 2 + 0.4)) continue;
          s.pencere(this, K, { a: m, y, w: W, h: Hh, kat, r, yon: e + (yon > 0 ? '+' : '-'), P });
        }
      }
    }
  }
};
// Taş söveli, kemerli Anadolu penceresi
export function tasPencere(ren) {
  return (y, K, { a, y: b, w, h, kat, r }) => {
    const S = { t: ren.sove, kat: false, lm: 0.5 }, x0 = a - w / 2, x1 = a + w / 2;
    K(x0, x1, b, b + h, 0, 0.02, 'cam', { kat: false, lm: 0.5, t: r.al() < 0.12 ? '#ffd9a0' : '#ffffff' });
    K(x0 - 0.16, x0, b - 0.02, b + h, 0, 0.09, 'tas', S); K(x1, x1 + 0.16, b - 0.02, b + h, 0, 0.09, 'tas', S);
    K(x0 - 0.26, x1 + 0.26, b - 0.16, b - 0.02, 0, 0.16, 'tas', S); K(x0 - 0.22, x1 + 0.22, b + h, b + h + 0.2, 0, 0.11, 'tas', S);
    if (kat) K(a - 0.14, a + 0.14, b + h + 0.2, b + h + 0.34, 0, 0.1, 'tas', S);
    const z = r.al();
    if (z < 0.55) { const kr = r.sec(ren.kepenk), Q = { t: kr, kat: false, lm: 0.5 }; if (z < 0.3) { K(x0 - 0.16 - w / 2, x0 - 0.17, b, b + h, 0, 0.06, 'ahsap', Q); K(x1 + 0.17, x1 + 0.16 + w / 2, b, b + h, 0, 0.06, 'ahsap', Q); } else { K(x0, a - 0.01, b, b + h, 0.02, 0.06, 'ahsap', Q); K(a + 0.01, x1, b, b + h, 0.02, 0.06, 'ahsap', Q); } }
    else { K(a - 0.025, a + 0.025, b, b + h, 0.02, 0.05, 'ahsap', { t: '#7a5b3c', kat: false, lm: 0.4 }); K(x0, x1, b + h * 0.6, b + h * 0.6 + 0.05, 0.02, 0.045, 'ahsap', { t: '#7a5b3c', kat: false, lm: 0.4 });
      if (!kat) for (let i = 1; i < 5; i++) K(x0 + w * i / 5 - 0.012, x0 + w * i / 5 + 0.012, b, b + h, 0.06, 0.085, 'metal', { t: '#3a3836', kat: false, lm: 0.3 }); }
  };
}
