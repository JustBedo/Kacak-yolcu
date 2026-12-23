// Oyuncu gövdeleri: halkalardan örülen, eklemleri iki kemikle bükülen asker modelleri. Ölçüler metre; ön -z, sağ +x.
import * as T from 'three';
import { Par, eller } from './model.js';
/* Kemikler: 0 kalça 1 gövde 2 kafa 3/4 sağ üst ve ön kol 5/6 sol kol 7/8/9 sağ uyluk, baldır, ayak 10/11/12 sol bacak
   13 sırttaki bomba 14 sağ el 15 sol el 16 alttan kavrayan sol el */
export const KEMIK = 17;
// serit: takım rengi (kol bandı, omuz, sırt), kam: kamuflaj kumaşı
export const TKG = {
  A: { gomlek: '#a5753f', pantolon: '#8f7a52', yelek: '#6b4526', bas: '#3b3326', ten: '#c08d6a', bot: '#5a4330', serit: '#ff7a1f', gog: '#463626', eldiven: '#40352a' },
  S: { gomlek: '#4a75a6', pantolon: '#50637a', yelek: '#24374c', bas: '#35597f', ten: '#cfa283', bot: '#25282d', serit: '#3fa9ff', gog: '#1d2630', eldiven: '#23282e' },
};
const yum = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }, cr = (a, b, c, d, t) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
// halka: [y, x, z, yarı genişlik, yarı derinlik, köşelilik (2 elips, 4 kutumsu)]; es(y): eklemde ikinci kemik [no, ağırlık, y kayması]; kiv: kumaş kıvrımı
function or(p, H, renk, mal, o = {}) {
  const sd = p.sade, n = o.n || (sd ? 9 : 18), ara = o.ara || (sd ? 1 : 3), L = [], h = (i, k) => H[Math.min(H.length - 1, Math.max(0, i))][k] ?? 2.3;
  for (let i = 0; i < H.length - 1; i++) for (let a = 0; a < ara; a++) { const t = a / ara, q = []; for (let k = 0; k < 6; k++) q.push(ara === 1 ? h(i, k) : cr(h(i - 1, k), h(i, k), h(i + 1, k), h(i + 2, k), t)); L.push(q); } L.push([0, 1, 2, 3, 4, 5].map(k => h(H.length - 1, k)));
  const P = [], I = []; for (const [y, x, z, a, b, us] of L) for (let i = 0; i < n; i++) { const t = i / n * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), e = 2 / us, kv = o.kiv && !sd ? 1 + o.kiv * (Math.sin(y * 95 + Math.sin(t * 2 + y * 9) * 1.9) * .55 + Math.sin(y * 43 - t * 3) * .45) : 1; P.push(x + Math.sign(c) * Math.abs(c) ** e * Math.max(.0005, a) * kv, y, z + Math.sign(s) * Math.abs(s) ** e * Math.max(.0005, b) * kv); }
  for (let j = 0; j < L.length - 1; j++) for (let i = 0; i < n; i++) { const a = j * n + i, b = j * n + (i + 1) % n, c = a + n, d = b + n; I.push(a, c, b, b, c, d); }
  if (!o.acik) for (const [j, t] of [[0, 1], [L.length - 1, 0]]) { const m = P.length / 3; P.push(L[j][1], L[j][0], L[j][2]); for (let i = 0; i < n; i++) { const a = j * n + i, b = j * n + (i + 1) % n; t ? I.push(m, a, b) : I.push(m, b, a); } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); p.es = o.es; p.ekle(g, renk, mal, o.m); p.es = null;
}
// Elleri kendi kemiğine kopyalar (birinci şahıstaki eldivenlerle aynı)
function elKoy(p, g, k, renk) { const a = g.attributes, c = new T.Color(renk), l = c.getHSL({}); void l; for (let i = 0; i < a.position.count; i++) { p.p.push(a.position.getX(i), a.position.getY(i), a.position.getZ(i)); p.n.push(a.normal.getX(i), a.normal.getY(i), a.normal.getZ(i)); p.r.push(a.renk.getX(i), a.renk.getY(i), a.renk.getZ(i), a.renk.getW(i)); p.k.push(k); p.by.push(0); p.e.push(0, 0, 0); } }
// Dış çizgi için aynı yerdeki köşelerin ortak yönü
function cizgiYon(p) { const n = p.k.length, m = new Map(), o = new Float32Array(n * 3); const an = i => p.k[i] + ',' + Math.round(p.p[i * 3] * 2000) + ',' + Math.round(p.p[i * 3 + 1] * 2000) + ',' + Math.round(p.p[i * 3 + 2] * 2000), A = []; for (let i = 0; i < n; i++) { const k = an(i); A.push(k); let v = m.get(k); if (!v) m.set(k, v = [0, 0, 0]); for (let j = 0; j < 3; j++) v[j] += p.n[i * 3 + j]; } for (let i = 0; i < n; i++) { const v = m.get(A[i]), L = Math.hypot(...v) || 1; for (let j = 0; j < 3; j++) o[i * 3 + j] = v[j] / L; } return new T.Float32BufferAttribute(o, 3); }

const gB = new Map();
export function govdeGeo(tk, sade = false) {
  const an = tk + (sade ? 1 : 0); if (gB.has(an)) return gB.get(an); const p = new Par(), c = TKG[tk], A = tk === 'A', KU = 'kumas', KM = 'ahsap', PL = 'plastik', K = (...a) => p.kutu(...a); p.sade = sade; p.e = []; if (sade) p.kutu = (x, y, z, sx, sy, sz, renk, mal, rx = 0, ry = 0, rz = 0) => p.ekle(new T.BoxGeometry(sx, sy, sz), renk, mal, p.mat(x, y, z, rx, ry, rz));
  /* gövde: belin altı kalçayla birlikte döner */
  const bel = y => [0, 1 - yum(-.05, .11, y), .07], kol = y => [0, yum(.215, .325, y), -.27], diz = y => [0, yum(.35, .49, y), -.42];
  p.kemik(1); or(p, [[-.1, 0, 0, .150, .112], [-.02, 0, 0, .152, .110], [.07, 0, 0, .148, .106], [.17, 0, -.002, .162, .116], [.28, 0, -.006, .184, .127], [.36, 0, 0, .200, .118], [.415, 0, .008, .182, .092], [.45, 0, .008, .122, .080], [.475, 0, .006, .086, .072], [.5, 0, .004, .066, .064]], c.gomlek, KU, { es: bel, kiv: .02 });
  p.kemik(0); or(p, [[-.165, 0, .004, .075, .085], [-.13, 0, .004, .150, .118], [-.06, 0, .006, .172, .128], [.03, 0, .004, .163, .120], [.075, 0, 0, .152, .113]], c.pantolon, KM, { kiv: .012 });
  or(p, [[.04, 0, 0, .160, .119], [.085, 0, 0, .158, .117]], c.bot, KU, { ara: 1, n: sade ? 9 : 18 }); K(0, .062, -.121, .05, .036, .014, '#9aa0a4', 'metal');
  // boyun
  p.kemik(1); or(p, [[.44, 0, .004, .064, .066], [.52, 0, -.012, .056, .060], [.6, 0, -.03, .056, .062]], A ? c.bas : c.gog, KU, { n: sade ? 8 : 14 });
  if (A) {
    // Saldırı: boyunda turuncu atkı, göğüste şarjörlük, sırtta küçük çanta
    or(p, [[.415, 0, -.004, .098, .100], [.445, 0, -.012, .122, .118], [.48, 0, -.014, .114, .112], [.505, 0, -.014, .094, .096], [.53, 0, -.016, .098, .098], [.55, 0, -.016, .074, .078]], c.serit, KU, { kiv: .05 }); K(.045, .37, -.142, .085, .13, .02, c.serit, KU, .1, 0, .2, .4);
    or(p, [[.03, 0, 0, .156, .114], [.05, 0, -.002, .163, .122], [.14, 0, -.004, .170, .129], [.27, 0, -.008, .190, .140], [.31, 0, -.006, .190, .136]], c.yelek, KU, { n: sade ? 9 : 18 });
    for (const x of [-.117, -.039, .039, .117]) { const z = -.146 + Math.abs(x) * .16, r = -x * 1.4; K(x, .165, z, .068, .135, .044, c.gog, KU, 0, r, 0, .22); K(x, .222, z - .006, .070, .036, .046, c.yelek, KU, 0, r, 0, .25); if (!sade) K(x, .192, z - .026, .018, .05, .006, c.bas, PL, 0, r, 0); }
    for (const x of [-.115, .115]) { p.uzuv([x, .30, -.13], [x * 1.02, .425, -.02], .019, .021, c.yelek, KU, 6).uzuv([x * 1.02, .425, -.02], [x, .3, .125], .021, .019, c.yelek, KU, 6); }
    K(0, .27, .155, .25, .3, .1, c.gog, KU, 0, 0, 0, .3); K(0, .2, .212, .19, .13, .05, c.yelek, KU, 0, 0, 0, .3); K(0, .345, .207, .17, .075, .02, c.serit, KU, 0, 0, 0, .2); K(0, .435, .15, .22, .06, .075, c.pantolon, KM, 0, 0, 0, .45);
  } else {
    // Savunma: plakalı yelek, telsiz, omuzluk
    or(p, [[.02, 0, 0, .158, .117], [.04, 0, -.002, .165, .126], [.12, 0, -.002, .172, .134], [.24, 0, -.006, .192, .146], [.3, 0, -.006, .190, .142]], c.yelek, KU, { n: sade ? 9 : 18 });
    K(0, .285, -.134, .265, .275, .05, c.yelek, KU, .03, 0, 0, .28); K(0, .285, .134, .27, .3, .05, c.yelek, KU, -.02, 0, 0, .28); K(0, .355, -.162, .165, .058, .012, c.serit, KU, .03); K(0, .36, .162, .2, .075, .012, c.serit, KU, -.02);
    for (const x of [-.08, 0, .08]) { K(x, .205, -.168, .070, .115, .036, c.gog, KU, 0, 0, 0, .25); if (!sade) K(x, .247, -.187, .05, .03, .008, c.yelek, KU); } K(.145, .19, -.11, .05, .1, .07, c.gog, KU, 0, -.6, 0, .3); K(-.15, .2, -.1, .05, .11, .06, c.gog, KU, 0, .6, 0, .3);
    for (const x of [-.12, .12]) p.uzuv([x, .38, -.115], [x, .432, -.01], .027, .03, c.yelek, KU, 6).uzuv([x, .432, -.01], [x, .38, .12], .03, .027, c.yelek, KU, 6); K(-.115, .36, -.17, .045, .1, .034, '#15181c', PL, 0, 0, .1, .2); if (!sade) p.uzuv([-.122, .4, -.165], [-.15, .56, -.12], .004, .003, '#15181c', PL, 5);
    or(p, [[.44, 0, 0, .1, .098], [.485, 0, -.004, .092, .092], [.505, 0, -.006, .078, .08]], c.yelek, KU, { n: sade ? 8 : 16 });
  }
  /* kafa (merkez 0 = isabet merkezi) */
  const kafa = (b, renk, mal, u0 = -.13, u1 = .12) => or(p, [[-.128, 0, -.050, .020, .022], [-.112, 0, -.042, .042, .050], [-.085, 0, -.026, .056, .070], [-.045, 0, -.008, .066, .087], [0, 0, .001, .073, .097], [.04, 0, .003, .076, .100], [.08, 0, .005, .066, .088], [.106, 0, .008, .042, .058], [.118, 0, .01, .012, .016]].filter(h => h[0] >= u0 && h[0] <= u1).map(h => [h[0], h[1], h[2], h[3] + b, h[4] + b, 2.15]), renk, mal, { n: sade ? 10 : 20 });
  p.kemik(2); kafa(0, c.ten, PL);
  const goz = () => { if (sade) return; for (const x of [-.03, .03]) { p.top(x, .008, -.090, .0135, .0085, .008, '#f1ece2', PL, 0, 0, 0, 8).top(x, .008, -.0965, .0062, .0066, .004, '#2a1a10', 'cam', 0, 0, 0, 6); K(x, .0265, -.0945, .034, .007, .012, '#2b1d14', KU, .2, 0, x * 2.5, .4); } if (A) p.top(0, -.012, -.1, .0115, .024, .016, c.ten, PL, -.25, 0, 0, 10); };
  goz();
  if (A) {
    // kar maskesi: göz çizgisi açık
    or(p, [[-.133, 0, -.05, .022, .026], [-.115, 0, -.042, .050, .058], [-.085, 0, -.026, .064, .079], [-.045, 0, -.009, .0735, .0955], [-.02, 0, -.004, .076, .1005]], c.bas, KU, { n: sade ? 10 : 20 }); or(p, [[.032, 0, .002, .0815, .1065], [.05, 0, .003, .083, .108], [.08, 0, .005, .074, .097], [.108, 0, .008, .049, .066], [.126, 0, .01, .014, .018]], c.bas, KU, { n: sade ? 10 : 20 });
    or(p, [[-.03, 0, .028, .078, .078], [.04, 0, .028, .0815, .083]], c.bas, KU, { ara: 1, n: sade ? 10 : 20 }); or(p, [[.042, 0, .003, .087, .112], [.074, 0, .005, .081, .105]], c.serit, KU, { ara: 1, n: sade ? 10 : 20 }); if (!sade) { K(.02, .045, .115, .03, .05, .012, c.serit, KU, .3, 0, .5, .4); K(-.02, .03, .117, .028, .075, .012, c.serit, KU, .3, 0, -.4, .4); }
  } else {
    // yüz örtüsü, miğfer, kulaklık, gözlük
    or(p, [[-.133, 0, -.05, .022, .026], [-.115, 0, -.042, .050, .058], [-.085, 0, -.026, .063, .078], [-.045, 0, -.009, .073, .095], [-.03, 0, -.005, .075, .0985]], c.gog, KU, { n: sade ? 10 : 20 }); or(p, [[-.055, 0, .032, .076, .074], [.03, 0, .03, .080, .084]], c.gog, KU, { ara: 1, n: sade ? 10 : 20 });
    or(p, [[.028, 0, .006, .099, .124], [.05, 0, .007, .101, .126], [.085, 0, .008, .093, .116], [.115, 0, .009, .070, .088], [.135, 0, .01, .036, .046], [.142, 0, .01, .008, .01]], c.bas, PL, { n: sade ? 10 : 22 }); or(p, [[-.03, 0, .04, .096, .088], [.035, 0, .034, .101, .100]], c.bas, PL, { ara: 1, n: sade ? 10 : 22 });
    K(0, .036, -.120, .15, .014, .03, c.bas, PL, .22, 0, 0, .4); for (const x of [-1, 1]) { K(x * .102, -.02, .012, .032, .082, .074, c.gog, PL, 0, 0, 0, .4); K(x * .102, .052, .012, .014, .026, .13, '#1b2027', PL); } K(0, .088, -.108, .048, .045, .026, '#1b2027', 'metal', -.35); K(0, .098, .112, .1, .04, .014, c.serit, KU, .45);
    K(0, .008, -.092, .152, .054, .036, '#161b21', PL, 0, 0, 0, .42); K(0, .009, -.108, .134, .038, .016, '#5fb4e6', 'cam', 0, 0, 0, .45); or(p, [[-.004, 0, .004, .0835, .101], [.02, 0, .005, .0845, .102]], '#161b21', KU, { ara: 1, n: sade ? 10 : 20 });
  }
  /* kollar: +z dirseğin dış yanı */
  for (const [u, s] of [[3, 1], [5, -1]]) {
    const es = y => [u + 1, kol(y)[1], -.27]; p.kemik(u); or(p, [[-.050, 0, 0, .018, .020], [-.034, 0, 0, .042, .048], [.005, 0, 0, .056, .063], [.06, 0, 0, .057, .062], [.14, 0, 0, .054, .056], [.21, 0, .002, .051, .053], [.27, 0, .007, .050, .054], [.32, 0, 0, .052, .053], [.38, 0, 0, .045, .046], [.45, 0, 0, .036, .037], [.475, 0, 0, .037, .038], [.49, 0, 0, .031, .032]], c.gomlek, KU, { es, kiv: .045 });
    or(p, [[.055, 0, 0, .062, .065], [.07, 0, 0, .066, .069], [.12, 0, 0, .061, .063], [.132, 0, 0, .055, .057]], c.serit, KU, { n: sade ? 9 : 18 });
    if (!A) { or(p, [[-.04, 0, 0, .040, .046], [-.018, 0, 0, .056, .063], [.03, 0, 0, .062, .068], [.042, 0, 0, .056, .061]], c.yelek, KU, { n: sade ? 9 : 18 }); p.kemik(u + 1).kutu(0, .005, .05, .075, .1, .034, c.gog, PL, 0, 0, 0, .42); }
    p.kemik(u + 1); or(p, [[.195, 0, 0, .035, .036], [.24, 0, 0, .031, .033], [.262, 0, 0, .026, .028]], c.eldiven, KU, { n: sade ? 8 : 14 }); if (!sade && s < 0) K(0, .2, .037, .04, .03, .014, '#15181c', PL);
  }
  /* bacaklar: ön -z */
  for (const [u, s] of [[7, 1], [10, -1]]) {
    const es = y => [u + 1, diz(y)[1], -.42]; p.kemik(u); or(p, [[-.07, 0, .004, .040, .046], [-.03, 0, .006, .086, .1], [.05, 0, .004, .095, .103], [.15, 0, 0, .087, .094], [.27, 0, -.004, .080, .087], [.37, 0, -.008, .073, .079], [.42, 0, -.012, .072, .079], [.48, 0, -.002, .070, .075], [.55, 0, .012, .075, .082], [.62, 0, .01, .072, .076], [.68, 0, .004, .071, .073], [.71, 0, .002, .074, .078], [.735, 0, .002, .054, .058]], c.pantolon, KM, { es, kiv: .035 });
    p.kemik(u).kutu(s * .083, .2, .002, .04, .15, .13, c.pantolon, KM, 0, 0, 0, .35).kutu(s * .09, .142, .002, .042, .045, .134, c.pantolon, KU, 0, 0, 0, .3);
    if (!A && s > 0) { K(.102, .1, -.01, .045, .17, .075, '#15181c', PL, 0, 0, 0, .3); K(.108, .02, .005, .032, .06, .05, '#22272d', PL, .25, 0, 0, .3); } if (A && s < 0) K(-.1, .09, 0, .05, .13, .1, c.gog, KU, 0, 0, 0, .3);
    p.kemik(u + 1); if (!A) { K(0, -.005, -.072, .108, .135, .036, c.gog, PL, -.08, 0, 0, .42); K(0, -.005, -.092, .07, .08, .012, c.bas, PL, -.08, 0, 0, .4); } else if (s > 0) K(0, -.005, -.07, .1, .11, .03, c.gog, KU, -.08, 0, 0, .42);
    or(p, [[.275, 0, .004, .054, .058], [.29, 0, .004, .057, .062], [.35, 0, .004, .048, .055], [.415, 0, .004, .045, .055]], c.bot, KU, { n: sade ? 8 : 16 });
    // ayak: halkalar topuktan buruna
    p.kemik(u + 2); const m = new T.Matrix4().makeRotationX(-Math.PI / 2); or(p, [[-.078, 0, -.06, .022, .022], [-.066, 0, -.045, .040, .042], [-.03, 0, -.034, .046, .056], [.03, 0, -.034, .045, .055], [.085, 0, -.05, .049, .040], [.135, 0, -.059, .052, .031], [.175, 0, -.064, .044, .025], [.2, 0, -.068, .02, .014]], c.bot, KU, { m, n: sade ? 8 : 16 }); K(0, -.088, -.012, .092, .02, .165, '#15161a', PL, 0, 0, 0, .3); K(0, -.088, -.118, .1, .02, .135, '#15161a', PL, 0, 0, 0, .3);
    if (!sade) for (let i = 0; i < 4; i++) K(0, -.004 - i * .008, -.052 - i * .02, .05, .006, .008, '#cfc6b2', KU, .4);
  }
  /* bomba ve eller */
  p.kemik(13).kutu(0, .23, .25, .26, .3, .12, '#3a3c34', KU, 0, 0, 0, .3).kutu(0, .28, .32, .16, .12, .05, '#4a4c42', KU, 0, 0, 0, .3).kutu(.06, .36, .315, .02, .02, .012, '#ff4a35', PL);
  if (sade) for (const [k, s] of [[14, 1], [15, -1], [16, -1]]) p.kemik(k).top(s * .008, 0, -.004, .034, .046, .046, c.eldiven, KU, 0, 0, 0, 8); else { const e = eller(); elKoy(p, e.sag, 14); elKoy(p, e.sol, 15); elKoy(p, e.alt, 16); }
  const g = p.geo(); g.setAttribute('es', new T.Float32BufferAttribute(p.e, 3)); g.setAttribute('yonC', cizgiYon(p)); gB.set(an, g); return g;
}
