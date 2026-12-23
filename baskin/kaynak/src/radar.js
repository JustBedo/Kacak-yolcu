// Radar tuvali ve dünyadaki işaretler (takım arkadaşları, ping).
import * as T from 'three';
import { $, ikon, kac } from './arayuz.js';
import { SILAH } from './ayar.js';
const KOYU = '#14180f', KIR = '#ef5a43', TAU = Math.PI * 2;
// Son görüldüğü yer kaç ms gösterilir, ping kaç ms durur
export const SON_GOR = 5000, PIN_SURE = 7000;
/* ---- radar ---- */
export class Radar {
  constructor(m, kok) { this.e = $('rad'); this.c = this.e.getContext('2d'); this.r = m.radar; this.tam = false; this.im = this.r.kat.map((_, i) => { const g = new Image(); g.src = `${kok}r_${m.ad}${this.r.kat.length > 1 ? '_' + i : ''}.webp`; return g; }); this.tamYap(false); }
  // Bütün haritayı gösteren kare görünüm (skor tablosu açıkken ya da telefonda radara dokununca)
  tamYap(v) { if (this.tam === v && this.W) return; this.tam = v; this.e.classList.toggle('tam2', v); this.W = this.e.width = this.e.height = v ? Math.max(424, Math.min(840, Math.round(this.e.clientWidth * 2))) : 424; }
  // d: { x, y, z, yaw, nok: oyuncular, c4, hedef, alan: sis ve ateş, pin, renk } a: { don, mer, yak }
  ciz(d, a) {
    const c = this.c, W = this.W, H = W / 2, r = this.r, tam = this.tam, en = r.w / r.o, boy = r.h / r.o, dn = tam || !a.don ? 0 : d.yaw, cs = Math.cos(dn), sn = Math.sin(dn); let O, X = d.x, Z = d.z;
    if (tam) { O = Math.max(3.6, (W - 20) / Math.max(en, boy)); const q = (v, b, u) => u * O <= W ? b + u / 2 : Math.max(b + H / O, Math.min(b + u - H / O, v)); X = q(d.x, r.x, en); Z = q(d.z, r.z, boy); }
    else if (a.mer) O = Math.max(5.4, Math.min(8.4, 400 / Math.max(en, boy))) * a.yak; else { O = Math.max(3.6, W * .97 / Math.hypot(en, boy)); X = r.x + en / 2; Z = r.z + boy / 2; if (Math.hypot(en, boy) * O > W * 1.05) X = d.x, Z = d.z; }
    c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, W); c.translate(H, H); c.rotate(dn); c.scale(O / r.o, O / r.o); const k = r.kat.length > 1 && d.y > r.kat[0] - .3 ? 1 : 0; for (let i = 0; i < this.im.length; i++) { const g = this.im[i]; if (!g.complete || !g.naturalWidth) continue; c.globalAlpha = i === k ? 1 : .28; c.drawImage(g, -(X - r.x) * r.o, -(Z - r.z) * r.o); } c.globalAlpha = 1;
    // Tuvaldeki yer: kenardan taşan işaretler kenara çekilir
    const P = (wx, wz, pay = 20) => { const dx = (wx - X) * O, dz = (wz - Z) * O; let x = dx * cs - dz * sn, y = dx * sn + dz * cs, tas = false; if (tam) { const m = H - pay; tas = Math.abs(x) > m || Math.abs(y) > m; x = Math.max(-m, Math.min(m, x)); y = Math.max(-m, Math.min(m, y)); } else { const u = Math.hypot(x, y), m = H - pay; if (u > m) { tas = true; x *= m / u; y *= m / u; } } return [x, y, tas]; };
    const kutu = (x, y, renk, b = 9) => { c.fillStyle = renk; c.fillRect(x - b, y - b * .78, b * 2, b * 1.56); c.strokeStyle = KOYU; c.lineWidth = 3; c.strokeRect(x - b, y - b * .78, b * 2, b * 1.56); }, yaz = (x, y, s, renk, b) => { c.font = `700 ${b}px Sten,Sai,sans-serif`; c.fillStyle = 'rgba(20,24,16,.75)'; c.fillText(s, x + 2, y + 3); c.fillStyle = renk; c.fillText(s, x, y + 1); };
    c.setTransform(1, 0, 0, 1, H, H); c.textAlign = 'center'; c.textBaseline = 'middle';
    for (const q of d.alan) { const [x, y, tas] = P(q.x, q.z, 0); if (tas) continue; c.globalAlpha = q.ates ? .62 : .58; c.fillStyle = q.ates ? '#f0742c' : '#cfd2c8'; c.beginPath(); c.arc(x, y, q.r * O, 0, TAU); c.fill(); } c.globalAlpha = 1;
    for (const h of d.hedef) { const [x, y] = P((h.k[0] + h.k[2]) / 2, (h.k[1] + h.k[3]) / 2); yaz(x, y, h.ad, h.renk || (h.ad === 'A' ? '#f08a3c' : '#62b1ea'), 40); }
    // Hücum kulesi: sahibinin renginde bayrak, alınırken çevresinde ilerleme halkası
    if (d.kule) { const [x, y] = P(d.kule.x, d.kule.z, 24); c.save(); c.translate(x, y); if (d.kule.o > 0) { c.strokeStyle = d.kule.oR; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 25, -TAU / 4, -TAU / 4 + TAU * d.kule.o); c.stroke(); } c.lineJoin = 'round'; c.strokeStyle = KOYU; c.fillStyle = d.kule.r; c.lineWidth = 9; c.beginPath(); c.moveTo(-6, 17); c.lineTo(-6, -17); c.lineTo(15, -8); c.lineTo(-6, 1); c.stroke(); c.lineWidth = 4; c.strokeStyle = d.kule.r; c.stroke(); c.fill(); c.restore(); }
    if (d.c4) { const [x, y] = P(d.c4.x, d.c4.z); kutu(x, y, d.c4.yan ? KIR : '#f2c14e'); }
    for (const n of d.nok) {
      const [x, y, tas] = P(n.x, n.z, 20); if (!n.dost && tas) continue; c.save(); c.translate(x, y); c.globalAlpha = n.al ?? 1;
      if (n.olu) { c.strokeStyle = n.r; c.lineWidth = 5; c.beginPath(); c.moveTo(-8, -8); c.lineTo(8, 8); c.moveTo(8, -8); c.lineTo(-8, 8); c.stroke(); }
      else if (n.soru) yaz(0, 0, '?', KIR, 34);
      else {
        c.rotate(dn - n.yaw); c.fillStyle = n.r; c.strokeStyle = KOYU; c.lineWidth = 3; c.beginPath(); c.moveTo(-7, -9); c.lineTo(0, -21); c.lineTo(7, -9); c.closePath(); c.stroke(); c.fill(); c.beginPath(); c.arc(0, 0, 10, 0, TAU); c.fill(); c.stroke(); c.beginPath(); c.moveTo(-6, -10); c.lineTo(0, -20); c.lineTo(6, -10); c.fill(); c.rotate(n.yaw - dn);
        const dy = n.y - d.y; if (Math.abs(dy) > 2.2) { const s = dy > 0 ? -1 : 1; c.fillStyle = KOYU; c.beginPath(); c.moveTo(-6, -2 * s); c.lineTo(6, -2 * s); c.lineTo(0, 6 * s); c.fill(); } if (n.c4) kutu(11, 10, '#f2c14e', 6);
      } c.restore();
    }
    for (const p of d.pin) { const [x, y] = P(p.x, p.z), t = p.t / 1000, v = t % 1.1 / 1.1, s = Math.min(1, (PIN_SURE / 1000 - t) / .6); c.strokeStyle = p.r; c.fillStyle = p.r; c.lineWidth = 5; c.globalAlpha = Math.max(0, s * (1 - v)); c.beginPath(); c.arc(x, y, 8 + v * 26, 0, TAU); c.stroke(); c.globalAlpha = Math.max(0, s); c.beginPath(); c.moveTo(x, y - 11); c.lineTo(x + 9, y); c.lineTo(x, y + 11); c.lineTo(x - 9, y); c.closePath(); c.fill(); c.strokeStyle = KOYU; c.lineWidth = 3; c.stroke(); } c.globalAlpha = 1;
    // Kendi okun: beyaz gövde, takım içindeki renginle çevrili
    if (!d.ben) return; const [x, y] = P(d.x, d.z); c.translate(x, y); c.rotate(dn - d.yaw); c.lineJoin = 'round'; c.beginPath(); c.moveTo(0, -17); c.lineTo(12, 13); c.lineTo(0, 6); c.lineTo(-12, 13); c.closePath(); c.strokeStyle = KOYU; c.lineWidth = 10; c.stroke(); c.strokeStyle = d.renk; c.lineWidth = 5; c.stroke(); c.fillStyle = '#fff'; c.fill(); c.lineJoin = 'miter';
  }
}
/* ---- dünyadaki işaretler ---- */
const SV = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`, V = new T.Vector3();
const PS = [
  SV('<path d="M12 1.500a8 8 0 0 1 8 8c0 5.200-8 13-8 13s-8-7.800-8-13a8 8 0 0 1 8-8z"/><circle cx="12" cy="9.500" r="3.300" fill="#14180f"/>'),
  SV('<path d="M12 1.500L23.500 22H.5z"/><path d="M10.800 8.500h2.400l-.4 7h-1.600zM10.800 17h2.400v2.400h-2.400z" fill="#14180f"/>'),
  SV('<path fill-rule="evenodd" d="M10.800 1h2.400v3.300a7.800 7.800 0 0 1 6.500 6.500H23v2.400h-3.300a7.800 7.800 0 0 1-6.500 6.500V23h-2.400v-3.300a7.800 7.800 0 0 1-6.500-6.500H1v-2.400h3.300a7.800 7.800 0 0 1 6.500-6.500zM12 6.500a5.500 5.500 0 1 0 0 11 5.500 5.500 0 0 0 0-11z"/><circle cx="12" cy="12" r="2.200"/>'),
];
// Ping türleri: 0 yer, 1 tehlike, 2 rakip, 3 yerdeki eşya, 4 bomba
const PAD = ['', 'Dikkat', 'Rakip', '', 'Bomba'];
export class Isaretler {
  constructor() { this.k = $('isl'); this.k.innerHTML = ''; this.p = new Map(); this.d = new Map(); }
  // o: { i: kim, ad, r: renk, x, y, z, k: tür, s: eşya }. Bir oyuncunun aynı anda tek işareti olur.
  pin(o, n) { this.sil(this.p, o.i); const e = document.createElement('div'); e.className = 'pn k' + o.k; e.style.color = o.k === 1 || o.k === 2 ? KIR : o.r; e.innerHTML = `<i>${o.k > 2 ? ikon(o.k === 4 ? 'c4' : o.s) : PS[o.k]}</i><p><b style="color:${o.r}">${kac(o.ad)}</b> <span>${PAD[o.k] || (o.k === 3 ? kac(SILAH[o.s]?.ad || '') : '')}</span> <em></em></p>`; this.k.append(e); this.p.set(o.i, { ...o, e, em: e.querySelector('em'), bas: n }); }
  sil(m, i) { const q = m.get(i); if (q) { q.e.remove(); m.delete(i); } }
  temizle() { for (const m of [this.p, this.d]) for (const i of [...m.keys()]) this.sil(m, i); }
  // Dünya noktasını ekrana taşır: [x, y, önde mi]
  yer(K, x, y, z, W, H) { V.set(x, y, z).applyMatrix4(K.matrixWorldInverse); const f = 1 / Math.tan(K.fov * Math.PI / 360), on = V.z < -.1, b = on ? -V.z : Math.max(.1, Math.abs(V.z)); return [W / 2 + V.x * f / b * H / 2, H / 2 - V.y * f / b * H / 2, on]; }
  // l: canlı takım arkadaşları { id, ad, r, x, y (baş üstü), z, gor: arada duvar yok, acik: adı hep yazılsın }
  kare(K, n, g, l, dar) {
    const W = innerWidth, H = innerHeight, var_ = new Set(), adY = []; if (l.length || this.p.size) { K.updateMatrixWorld(); }
    for (const q of l) {
      const [x, y, on] = this.yer(K, q.x, q.y, q.z, W, H), u = Math.hypot(q.x - g.x, q.z - g.z); if (!on || u < 1.4 || x < -20 || x > W + 20 || y < -20 || y > H + 20) continue; var_.add(q.id); let o = this.d.get(q.id); if (!o) { const e = document.createElement('div'); e.className = 'ds'; e.innerHTML = '<svg viewBox="0 0 20 12" aria-hidden="true"><path d="M2 2h16l-8 9z"/></svg><p></p>'; this.k.append(e); this.d.set(q.id, o = { e, p: e.lastChild }); } if (o.r !== q.r) o.e.style.color = o.r = q.r; if (o.ad !== q.ad) o.p.textContent = o.ad = q.ad;
      const m = Math.hypot(x - W / 2, y - H / 2) / H, yak = q.acik || m < .13, s = u < 9 ? 1 : Math.max(.8, 1 - (u - 9) / 90); if (o.yak !== yak) o.e.classList.toggle('ac', o.yak = yak); let kat = 0; if (yak) { const g2 = o.p.offsetWidth * s / 2, bh = o.p.offsetHeight * s + 2; while (kat < 4 && adY.some(b => Math.abs(b[0] - x) < b[2] + g2 && Math.abs(b[1] - (y - kat * bh)) < bh)) kat++; adY.push([x, y - kat * bh, g2]); } if (o.kat !== kat) o.p.style.marginTop = (o.kat = kat) ? -kat * (o.p.offsetHeight + 2) + 'px' : ''; o.e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(2)})`; o.e.style.opacity = ((q.gor ? 1 : .55) * (dar ? Math.min(1, .15 + m * 4) : Math.min(1, .35 + m * 9))).toFixed(2);
    }
    for (const i of [...this.d.keys()]) if (!var_.has(i)) this.sil(this.d, i);
    for (const q of [...this.p.values()]) {
      const t = n - q.bas; if (t > PIN_SURE) { this.sil(this.p, q.i); continue; } const kx = innerWidth < 900 ? 30 : 54, ky = 72; let [x, y, on] = this.yer(K, q.x, q.y, q.z, W, H), kn = !on || x < kx || x > W - kx || y < ky || y > H - ky;
      if (kn) { let dx = x - W / 2, dy = y - H / 2; if (!on && Math.abs(dx) < 1) dx = 1; const a = Math.min((W / 2 - kx) / Math.max(.01, Math.abs(dx)), (H / 2 - ky) / Math.max(.01, Math.abs(dy))); x = W / 2 + dx * a; y = H / 2 + dy * a; } if (q.kn !== kn) q.e.classList.toggle('kn', q.kn = kn);
      const m = Math.hypot(x - W / 2, y - H / 2) / H, u = Math.round(Math.hypot(q.x - g.x, q.y - g.y, q.z - g.z)); if (q.u !== u) q.em.textContent = (q.u = u) + ' m'; q.e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; q.e.style.opacity = (Math.min(1, (PIN_SURE - t) / 500) * Math.min(1, .4 + m * 7)).toFixed(2);
    }
  }
}
