// Harita düzeni: hazır haritanın üstüne uygulanan değişiklik listesi. DOM'a bağlı değildir; hakem, istemci ve düzenleyici aynı kodu kullanır.
// { h: harita, z: haritanın özü, k: [nesne], y: [duvar işi] }
//   nesne: { i: [özgün fırça], d: [dx, dy, dz], r: derece, c: 1 kopya, sil: 1 } ya da yeni kutu { b: [en, boy, derinlik], p: [x, taban y, z], r, m: malzeme, t: renk }
//   duvar işi: { i: yerini aldığı özgün dekal ya da -1, v: [dört köşe], d: atlastaki resim ya da yazi, ar, on (renkler), sil: 1 }
import { MAL, MALADI } from './malzeme.js';
import { Dunya } from './world.js';
import { Nav } from './nav.js';
export const D_AZAMI = 300, KUTU_MAL = { sandik: 'Sandık', ahsap: 'Ahşap', tas: 'Taş', beton: 'Beton', tugla: 'Tuğla', metal: 'Metal', oluklu: 'Oluklu sac', mermer: 'Mermer', kumas: 'Kumaş' };
export const ozu = m => m.orgu.v + '.' + (m.carp0 || m.carp).length + '.' + m.dek.length;
const s3 = v => Math.round(v * 1e3) / 1e3, sayi = (v, a, b) => { v = +v; return Number.isFinite(v) ? s3(Math.min(b, Math.max(a, v))) : 0; }, uc = (l, a, b) => [0, 1, 2].map(k => sayi(l?.[k], a, b)), renk = (r, y) => /^#[0-9a-f]{6}$/i.test(r) ? r : y;
// Ağdan ya da kopyalanan koddan gelen düzeni süzer; başka haritanın ya da eski haritanın düzeni boş sayılır
export function dogrula(D, m) {
  if (!D || typeof D !== 'object' || D.h !== m.ad || D.z !== ozu(m)) return null; const n = (m.carp0 || m.carp).length, k = [], y = [];
  for (const o of (Array.isArray(D.k) ? D.k : []).slice(0, D_AZAMI)) {
    if (Array.isArray(o?.b)) k.push({ b: uc(o.b, .1, 20), p: uc(o.p, -400, 400), r: sayi(o.r, -360, 360), m: KUTU_MAL[o.m] ? o.m : 'sandik', t: renk(o.t, '#ffffff') });
    else if (Array.isArray(o?.i)) { const i = [...new Set(o.i)].filter(v => Number.isInteger(v) && v >= 0 && v < n).slice(0, 60); if (i.length) k.push({ i, d: uc(o.d, -400, 400), r: sayi(o.r, -360, 360), ...(o.c ? { c: 1 } : {}), ...(o.sil ? { sil: 1 } : {}) }); }
  }
  for (const o of (Array.isArray(D.y) ? D.y : []).slice(0, D_AZAMI)) {
    const i = Number.isInteger(o?.i) && o.i >= 0 && o.i < m.dek.length ? o.i : -1; if (o?.sil) { if (i >= 0) y.push({ i, sil: 1 }); continue; } if (!Array.isArray(o?.v) || o.v.length !== 12) continue;
    const e = { i, v: o.v.map(v => sayi(v, -400, 400)) }; if (typeof o.yazi === 'string') Object.assign(e, { yazi: o.yazi.replace(/[\u0000-\u001f\u007f]/g, '').slice(0, 40), ar: o.ar === '' ? '' : renk(o.ar, '#1c404a'), on: renk(o.on, '#f0d6a0') }); else e.d = String(o.d || '').slice(0, 20); y.push(e);
  }
  return k.length || y.length ? { h: m.ad, z: D.z, k, y } : null;
}
/* ---- fırça geometrisi ---- */
export const duzlem = f => f.p || [1, 0, 0, f.b[0], -1, 0, 0, -f.a[0], 0, 1, 0, f.b[1], 0, -1, 0, -f.a[1], 0, 0, 1, f.b[2], 0, 0, -1, -f.a[2]];
export const icinde = (f, x, y, z, e) => { if (x < f.a[0] - e || x > f.b[0] + e || y < f.a[1] - e || y > f.b[1] + e || z < f.a[2] - e || z > f.b[2] + e) return false; const p = f.p; if (p) for (let j = 0; j < p.length; j += 4) if (p[j] * x + p[j + 1] * y + p[j + 2] * z > p[j + 3] + e) return false; return true; };
// Dışbükey gövdenin yüzleri: { n, d, v: sıralı köşeler }
export function yuzler(f) {
  const p = duzlem(f), N = p.length / 4, l = [], K = [];
  for (let a = 0; a < N; a++) for (let b = a + 1; b < N; b++) for (let c = b + 1; c < N; c++) {
    const [A, B, C] = [a, b, c].map(q => p.slice(q * 4, q * 4 + 4)), bx = [B[1] * C[2] - B[2] * C[1], B[2] * C[0] - B[0] * C[2], B[0] * C[1] - B[1] * C[0]], d = A[0] * bx[0] + A[1] * bx[1] + A[2] * bx[2]; if (Math.abs(d) < 1e-5) continue;
    const cx = [C[1] * A[2] - C[2] * A[1], C[2] * A[0] - C[0] * A[2], C[0] * A[1] - C[1] * A[0]], ax = [A[1] * B[2] - A[2] * B[1], A[2] * B[0] - A[0] * B[2], A[0] * B[1] - A[1] * B[0]], v = [0, 1, 2].map(k => (A[3] * bx[k] + B[3] * cx[k] + C[3] * ax[k]) / d); let ic = true; for (let j = 0; j < N && ic; j++) if (p[j * 4] * v[0] + p[j * 4 + 1] * v[1] + p[j * 4 + 2] * v[2] > p[j * 4 + 3] + 2e-3) ic = false;
    if (ic && !K.some(q => Math.abs(q[0] - v[0]) + Math.abs(q[1] - v[1]) + Math.abs(q[2] - v[2]) < 4e-3)) K.push(v);
  }
  for (let j = 0; j < N; j++) {
    const n = p.slice(j * 4, j * 4 + 3), d = p[j * 4 + 3], v = K.filter(q => Math.abs(n[0] * q[0] + n[1] * q[1] + n[2] * q[2] - d) < 4e-3); if (v.length < 3) continue;
    const o = [0, 1, 2].map(k => v.reduce((s, q) => s + q[k], 0) / v.length), [T, B] = taban(n), ac = q => Math.atan2(B[0] * (q[0] - o[0]) + B[1] * (q[1] - o[1]) + B[2] * (q[2] - o[2]), T[0] * (q[0] - o[0]) + T[1] * (q[1] - o[1]) + T[2] * (q[2] - o[2])); v.sort((a, b) => ac(a) - ac(b)); l.push({ n, d, v, T, B });
  }
  return l;
}
// Yüzün üstünde yatay ve dikey eksen (T x B = n)
export function taban(n) { let T, B; if (Math.abs(n[1]) > .999) { T = [1, 0, 0]; B = [0, 0, n[1] > 0 ? -1 : 1]; } else { const l = Math.hypot(n[0], n[2]); T = [n[2] / l, 0, -n[0] / l]; B = [n[1] * T[2] - n[2] * T[1], n[2] * T[0] - n[0] * T[2], n[0] * T[1] - n[1] * T[0]]; } return [T, B]; }
const kutuF = (x, y, z, b, r, m) => cevir({ a: [x - b[0] / 2, y, z - b[2] / 2], b: [x + b[0] / 2, y + b[1], z + b[2] / 2], m }, { o: [x, y, z], d: [0, 0, 0], r });
// Dönüşüm: { o: dönme merkezi, d: kayma, r: derece }
export const nokta = (T, x, y, z) => { const a = T.r * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), u = x - T.o[0], w = z - T.o[2]; return [T.o[0] + u * c + w * s + T.d[0], y + T.d[1], T.o[2] - u * s + w * c + T.d[2]]; };
export const yonu = (T, x, y, z) => { const a = T.r * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return [x * c + z * s, y, -x * s + z * c]; };
function cevir(f, T) {
  const q = { ...f }; if (!(T.r % 360)) { q.a = f.a.map((v, k) => v + T.d[k]); q.b = f.b.map((v, k) => v + T.d[k]); if (f.p) { q.p = f.p.slice(); for (let j = 0; j < q.p.length; j += 4) q.p[j + 3] += q.p[j] * T.d[0] + q.p[j + 1] * T.d[1] + q.p[j + 2] * T.d[2]; } return q; }
  const Y = yuzler(f), P = []; q.a = [1e9, 1e9, 1e9]; q.b = [-1e9, -1e9, -1e9]; for (const y of Y) { y.v = y.v.map(v => nokta(T, ...v)); const n = yonu(T, ...y.n); P.push(...n, n[0] * y.v[0][0] + n[1] * y.v[0][1] + n[2] * y.v[0][2]); for (const v of y.v) for (let k = 0; k < 3; k++) { q.a[k] = Math.min(q.a[k], v[k]); q.b[k] = Math.max(q.b[k], v[k]); } }
  for (let e = 0; e < 3; e++) for (const s of [1, -1]) { let var_ = false; for (let j = 0; j < P.length; j += 4) if (P[j + e] * s > .99999) var_ = true; if (!var_) P.push(...[0, 1, 2].map(k => k === e ? s : 0), s > 0 ? q.b[e] : -q.a[e]); } q.p = P.map(v => Math.round(v * 1e6) / 1e6); return q;
}
export const sinir = l => l.reduce((s, f) => ({ a: s.a.map((v, k) => Math.min(v, f.a[k])), b: s.b.map((v, k) => Math.max(v, f.b[k])) }), { a: [1e9, 1e9, 1e9], b: [-1e9, -1e9, -1e9] });
export function donusum(o, C) { if (o.b) return { o: o.p, d: [0, 0, 0], r: 0 }; const s = sinir(o.i.map(i => C[i])); return { o: [(s.a[0] + s.b[0]) / 2, s.a[1], (s.a[2] + s.b[2]) / 2], d: o.d, r: o.r }; }
export const firca = (o, C) => o.sil ? [] : o.b ? [kutuF(...o.p, o.b, o.r, MALADI.indexOf(o.m))] : o.i.map(i => cevir(C[i], donusum(o, C)));
// Çarpışma listesi ve her fırçanın geldiği yer: { o: nesne no ya da -1, i: özgün no ya da -1 }
export function carpUygula(C, D) {
  const gid = new Set(), c = [], kay = []; for (const o of D?.k || []) if (o.i && !o.c) for (const i of o.i) gid.add(i); C.forEach((f, i) => { if (!gid.has(i)) { c.push(f); kay.push({ o: -1, i }); } }); (D?.k || []).forEach((o, n) => firca(o, C).forEach((f, q) => { c.push(f); kay.push({ o: n, i: o.i ? o.i[q] : -1 }); })); return { c, kay, gid };
}
export function haritaUygula(m, D) { D = dogrula(D, m); const C = m.carp0 || m.carp; return D ? { ...m, carp0: C, carp: carpUygula(C, D).c } : { ...m, carp: C }; }
/* ---- yol ağı ve denetim ---- */
// Değişen yerlerin çevresinde artık durulamayan düğümleri ve kesilen geçişleri kapatır. Boşalan yerlere yeni düğüm eklenmez.
export function navDuzelt(buf, m, D) {
  const nav = new Nav(buf.slice(0)), C = m.carp0 || m.carp; D = dogrula(D, m); if (!D?.k.length) return nav; const y = new Dunya(carpUygula(C, D).c), e = new Dunya(C), A = []; for (const o of D.k) { if (o.i && !o.c) A.push(sinir(o.i.map(i => C[i]))); const f = firca(o, C); if (f.length) A.push(sinir(f)); }
  const yer = (w, x, h, z) => w.tara(x, h + .25, z, x, h - .3, z, .05, .01, .05, true).t < 1, dol = (w, x, h, z) => w.dolu(x, h + .95, z, .3, .7, .3, true), kot = new Uint8Array(nav.n), yakin = [];
  for (let i = 0; i < nav.n; i++) { const X = nav.x[i], Y = nav.y[i], Z = nav.z[i]; if (!A.some(q => X > q.a[0] - 1.6 && X < q.b[0] + 1.6 && Z > q.a[2] - 1.6 && Z < q.b[2] + 1.6 && Y > q.a[1] - 2.5 && Y < q.b[1] + 1)) continue; yakin.push(i); if (dol(y, X, Y, Z) && !dol(e, X, Y, Z) || !yer(y, X, Y, Z) && yer(e, X, Y, Z)) kot[i] = 1; }
  const gec = (w, a, b) => { const o = w.tara(nav.x[a], nav.y[a] + 1.05, nav.z[a], nav.x[b], nav.y[b] + 1.05, nav.z[b], .3, .5, .3, true); return o.t >= .999 && !o.ic; }, yk = new Set(yakin); for (let i = 0; i < nav.n; i++) for (let c = 0; c < 8; c++) { const j = nav.k[i * 8 + c]; if (j < 0) continue; if (kot[i] || kot[j] || yk.has(i) && yk.has(j) && !gec(y, i, j) && gec(e, i, j)) nav.k[i * 8 + c] = -1; }
  // Kapanan düğüm en yakın düğüm olarak da bulunmasın
  for (const [a, l] of nav.iz) { const q = l.filter(i => !kot[i]); if (q.length !== l.length) nav.iz.set(a, q); } return nav;
}
// Oynamayı bozan şeyler: birbirini gören ya da sıkışan doğuşlar, kapanan yollar
export function denetle(m, buf, D) {
  const C = m.carp0 || m.carp, w = new Dunya(carpUygula(C, D).c), e = new Dunya(C), nav = navDuzelt(buf, m, D), ene = new Nav(buf), u = [], KAY = [[0, 0], [.5, 0], [-.5, 0], [0, .5], [0, -.5]];
  for (const b of m.arena || [{ ad: '', A: m.dogA, S: m.dogS, hedef: m.hedef }]) {
    const on = b.ad ? b.ad + ': ' : '', gor = (W, a, h) => KAY.some(([p, q]) => KAY.some(([r, t]) => [.15, .95, 1.6, 1.8].some(y => W.gorur(a[0] + p, a[1] + 1.63, a[2] + q, h[0] + r, h[1] + y, h[2] + t)))); let g = 0; for (const a of b.A) for (const s of b.S) if ((gor(w, a, s) || gor(w, s, a)) && !(gor(e, a, s) || gor(e, s, a))) g++;
    if (g) u.push(on + 'İki takım doğduğu yerden birbirini görüyor. Aradaki engeli geri koy.'); const sik = [...b.A, ...b.S].filter(p => w.dolu(p[0], p[1] + .95, p[2], .38, .9, .38, true)).length; if (sik) u.push(on + `${sik} doğuş yeri bir nesnenin içinde kaldı.`);
    const bos = [...b.A, ...b.S].filter(p => w.tara(p[0], p[1] + .3, p[2], p[0], p[1] - .6, p[2], .1, .05, .1, true).t >= 1).length; if (bos) u.push(on + `${bos} doğuş yerinin altında zemin yok.`);
    const N = (n, x, y, z) => n.yakin(x, y, z, 3), kap = (P, ad, x, y, z) => { const a = N(nav, ...P), c = N(nav, x, y, z), p = N(ene, ...P), q = N(ene, x, y, z); if (ene.yol(p, q) && !nav.yol(a, c)) u.push(on + ad); };
    if (b.kule) for (const [t, l] of [['Saldırı', b.A], ['Savunma', b.S]]) kap(l[0].slice(0, 3), `${t} kuleye ulaşamıyor.`, b.kule[0], b.kule[1], b.kule[2]); else for (const h of b.hedef || []) for (const [t, l] of [['Saldırı', b.A], ['Savunma', b.S]]) kap(l[0].slice(0, 3), `${t} takımının ${h.ad} alanına yolu kapandı.`, (h.k[0] + h.k[2]) / 2, h.k[4] + .3, (h.k[1] + h.k[3]) / 2);
  }
  return u;
}
