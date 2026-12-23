// Oyun türlerine özgü kurallar: Hücum, Geri alma, Silah yarışı. Hakem (kural.js) bu kancaları çağırır; DOM'a bağlı değildir.
import { SILAH, SUR, HUC, YARIS, YARIS_SURE, KART, ELLER } from './ayar.js';
/* ---- Hücum: yedi arena, kazanan bir adım ilerler ---- */
const hucum = {
  basla(m) { m.hc = { ar: 3, kay: 0, kule: null, al: null, say: null }; },
  turBasla(m) { Object.assign(m.hc, { ar: m.hc.ar + m.hc.kay, kay: 0, kule: null, al: null, say: null, kendi: false }); },
  arena(m) { return m.m.arena[m.hc.ar]; },
  kale(m) { return m.hc.ar === 0 || m.hc.ar === 6; },
  // Arena kimin yarısında: ortadaki kimsenin değil
  sahip(m) { return m.hc.ar < 3 ? 'A' : m.hc.ar > 3 ? 'S' : null; },
  yerler(m) { const a = this.arena(m); const [, z0, , z1] = a.k, bak = (p, d) => { const o = (z0 + z1) / 2, ust = p[2] === o ? m.rast() < .5 : p[2] < o; return [...p, Math.atan2(-d * 1.8, -((ust ? z0 + 3 : z1 - 3) - p[2]))]; }; return { A: m.karis(a.A).map(p => bak(p, 1)), S: m.karis(a.S).map(p => bak(p, -1)) }; }, // perdenin yakın ucuna bakarak doğulur
  yer(m, p) { return m.sec(this.yerler(m)[p.tk]); },
  sure(m) { return this.kale(m) ? HUC.sureK : m.mo.sure; },
  oldu(m, v, p) { m.hc.kendi = !p; },
  // Rakip bitince kule senin değilse kısa sürede alman gerekir. Son rakip kendini indirdiyse gerekmez.
  denetle(m, a, s) {
    const h = m.hc; if (m.faz !== 'oyun' || a && s) return; if (!a && !s) return m.turBitir(h.kule || this.sahip(m), 'oldu'); const k = a ? 'A' : 'S'; if (h.kule === k || h.kendi) return m.turBitir(k, 'oldu'); if (h.say) return;
    h.say = k; m.son = m.simdi() + (this.kale(m) ? HUC.sayK : HUC.say) * 1000; m.gonder(null, { t: 'say', tk: k }); m.durum();
  },
  tik(m, n) {
    if (m.faz !== 'oyun') return; const h = m.hc, [kx, ky, kz, kr] = this.arena(m).kule, ic = p => p.canli && p.kul && p.yerde && Math.hypot(p.x - kx, p.z - kz) < kr && Math.abs(p.y - ky) < 1.4;
    if (h.al) { const p = m.pl.get(h.al.kim); if (!p || !ic(p) || Math.hypot(p.x - h.al.x, p.z - h.al.z) > .6) { h.al = null; m.durum(); } else if (n - h.al.bas >= h.al.sure) { h.kule = p.tk; h.al = null; p.puan += 2; m.paraVer(p, m.pr.kule); m.gonder(null, { t: 'kule', tk: p.tk, i: p.id }); m.durum(); if (h.say === p.tk) m.turBitir(p.tk, 'kule'); } }
    if (!h.al && m.faz === 'oyun' && n < m.son) for (const p of m.pl.values()) if (p.tk !== h.kule && ic(p)) { h.al = { kim: p.id, tk: p.tk, bas: n, sure: HUC.al * 1000, x: p.x, z: p.z }; m.durum(); break; }
  },
  sureBitti(m) { const h = m.hc; if (h.al && (!h.say || h.al.tk === h.say)) return; if (h.say) return m.turBitir(h.say === 'A' ? 'S' : 'A', 'kuleyok'); m.turBitir(h.kule || this.sahip(m), h.kule ? 'kuleS' : 'sahip'); },
  turBitti(m, kaz) { m.hc.kay = kaz === 'A' ? 1 : kaz ? -1 : 0; },
  bitti(m) { const a = m.hc.ar + m.hc.kay; return a < 0 || a > 6 || Math.max(m.skor.A, m.skor.S) >= HUC.tur; },
  kazanan(m) { return m.sonKaz; },
  acik(m) { const h = m.hc; return { ar: h.ar, kule: h.kule, al: h.al && { kim: h.al.kim, tk: h.al.tk, bas: h.al.bas, sure: h.al.sure }, say: h.say }; },
};
/* ---- Geri alma: bomba kurulu başlar ---- */
// Bombadan yürüme uzaklıkları
function uzaklik(N, b) { const u = new Float32Array(N.n).fill(1e9), l = [b]; u[b] = 0; for (let i = 0; i < l.length; i++) { const a = l[i]; for (let c = 0; c < 8; c++) { const j = N.k[a * 8 + c]; if (j < 0) continue; const v = u[a] + Math.hypot(N.x[a] - N.x[j], N.y[a] - N.y[j], N.z[a] - N.z[j]); if (v < u[j] - .02) { u[j] = v; l.push(j); } } } return u; }
const geri = {
  basla(m) { m.gr = { ad: '', n: 0, yer: { A: [], S: [] } }; },
  // Aynı alan üst üste en çok iki kez gelir
  turBasla(m) {
    for (const p of m.pl.values()) p.kart = null; const g = m.gr, H = m.m.hedef, l = H.filter(h => h.ad !== g.ad || g.n < 2), h = m.sec(l.length ? l : H), N = m.nav; g.n = h.ad === g.ad ? g.n + 1 : 1; g.ad = h.ad; let b = -1;
    for (let i = 0; i < 80 && b < 0; i++) { const x = h.k[0] + 1 + m.rast() * (h.k[2] - h.k[0] - 2), z = h.k[1] + 1 + m.rast() * (h.k[3] - h.k[1] - 2), j = N.yakin(x, h.k[4] + .3, z, 2); if (j >= 0 && Math.abs(N.y[j] - h.k[4] - .2) < .5 && N.x[j] > h.k[0] + .4 && N.x[j] < h.k[2] - .4 && N.z[j] > h.k[1] + .4 && N.z[j] < h.k[3] - .4) b = j; }
    if (b < 0) b = N.yakin((h.k[0] + h.k[2]) / 2, h.k[4] + .3, (h.k[1] + h.k[3]) / 2, 6); m.c4 = { d: 'kurulu', x: +N.x[b].toFixed(2), y: +N.y[b].toFixed(2), z: +N.z[b].toFixed(2), a: +(m.rast() * 6.28).toFixed(2), son: 0, h: h.ad }; g.yer = this.diz(m, b);
  },
  // Saldırı bombanın çevresine, savunma görünmeden iki ayrı yönden 20-35 m uzağa dizilir
  diz(m, b) {
    const N = m.nav, w = m.w, r = m.rast, u = uzaklik(N, b), kom = j => { let k = 0; for (let c = 0; c < 8; c++) if (N.k[j * 8 + c] >= 0) k++; return k; }, say = t => m.hepsi(t).length + 2, gor = (a, c) => [1.62, .9].some(h => w.gorur(N.x[a], N.y[a] + 1.62, N.z[a], N.x[c], N.y[c] + h, N.z[c])), ay = (a, c) => Math.hypot(N.x[a] - N.x[c], N.z[a] - N.z[c]) + Math.abs(N.y[a] - N.y[c]), yan = (a, c) => Math.abs(N.y[a] - N.y[c]) > 2.2 || Math.hypot(N.x[a] - N.x[c], N.z[a] - N.z[c]) > .95; let enU = 0; for (let j = 0; j < N.n; j++) if (u[j] < 1e8 && u[j] > enU) enU = u[j];
    const kar = m.karis(Array.from({ length: N.n }, (_, j) => j).filter(j => u[j] < 1e8 && kom(j) > 5)), A = []; for (const ar of [3, 2, 1.1]) for (const j of kar) { if (A.length >= say('A')) break; if (u[j] > 2 && u[j] < 13 && Math.abs(N.y[j] - N.y[b]) < 3.2 && A.every(q => yan(q, j) && ay(q, j) > ar)) A.push(j); }
    // Savunmanın yerleri: ne bombayı ne de saldırıdan birini gören, bombaya yolu olan düğümler
    const giz = new Map(), gizli = j => { let g = giz.get(j); if (g === undefined) giz.set(j, g = !gor(j, b) && !A.some(q => gor(q, j)) && !!N.yol(j, b)); return g; }, uy = (a, c, n) => { const l = []; for (const j of kar) if (u[j] > a && u[j] < c && gizli(j)) { l.push(j); if (l.length >= n) break; } return l; };
    let ar = [20, 35], l = uy(20, 35, 40); if (l.length < 8) l = uy(...ar = [Math.min(20, enU * .45), Math.min(35, enU * .9)], 40); if (l.length < 8) l = uy(...ar = [Math.min(14, enU * .35), enU + 1], 40); if (!l.length) l = kar.filter(j => u[j] > enU * .6).slice(0, 40);
    const a0 = l[0], a1 = l.reduce((e, j) => ay(j, a0) > ay(e, a0) ? j : e, a0), tut = ay(a0, a1) > 9 ? [a0, a1] : [a0], S = [], cev = tut.map(t => kar.filter(j => u[j] > ar[0] - 2 && u[j] < ar[1] + 2 && ay(j, t) < 9).sort((p, q) => ay(p, t) - ay(q, t)));
    for (let i = 0; i < say('S'); i++) { const bos = j => S.every(s => yan(s, j)) && gizli(j); S.push(cev[i % tut.length].find(bos) ?? cev[(i + 1) % tut.length].find(bos) ?? l.find(bos) ?? kar.find(j => S.every(s => yan(s, j)) && u[j] > ar[0]) ?? tut[0]); }
    const bak = j => { const y = N.yol(j, b), q = y?.[Math.min(y.length - 1, 9)] ?? b; return Math.atan2(-(N.x[q] - N.x[j]), -(N.z[q] - N.z[j])); }; return { A: A.map(j => [N.x[j], N.y[j], N.z[j], Math.atan2(-(N.x[j] - N.x[b]), -(N.z[j] - N.z[b])) + (r() - .5)]), S: S.map(j => [N.x[j], N.y[j], N.z[j], bak(j)]).reverse() };
  },
  yerler(m) { return m.gr.yer; }, yer(m, p) { return m.gr.yer[p.tk].pop(); },
  donat(m, p) { const l = KART[m.yariBas ? 'tab' : 'tam'][p.tk], K = m.karis(l), dolu = k => k[2] && m.hepsi(p.tk).filter(q => q !== p && q.kart === k[0]).length >= k[2]; p.kartL = K.slice(0, 4); if (p.kartL.every(dolu)) p.kartL[0] = K.find(k => !k[2]); p.kart = null; this.giy(m, p, p.kartL.findIndex(k => !dolu(k))); },
  giy(m, p, i) {
    const k = p.kartL?.[i]; if (!k || p.kart === k[0]) return false; if (k[2] && m.hepsi(p.tk).filter(q => q !== p && q.kart === k[0]).length >= k[2]) { m.gonder(p.id, { t: 'yazi', x: `${k[0]} kartını takımdan biri aldı` }); return false; }
    m.bosalt(p); p.kart = k[0]; p.kartN = i; p.kit = p.tk === 'S'; p.iki = m.yeniS(p.tk === 'A' ? 'serce' : 'kumru', p); for (const s of k[1]) if (s === 'yelek' || s === 'kask') { p.zirh = 100; p.kask = s === 'kask'; } else if (ELLER.includes(s)) p.el[s] = (p.el[s] || 0) + 1; else p[SILAH[s].yuva === 1 ? 'bir' : 'iki'] = m.yeniS(s, p); p.sil = (p.bir || p.iki).s; return true;
  },
  dogdu(m, p) { if (!p.bot) this.kartVer(m, p); },
  kartVer(m, p) { m.gonder(p.id, { t: 'kart', l: p.kartL.map(k => [k[0], k[1]]), n: p.kartN }); },
  mesaj(m, p, q) { if (q.t !== 'kart' || m.faz !== 'don' || !p.canli) return; if (this.giy(m, p, q.n)) { m.env(p); m.gonder(p.id, { t: 'aldin', s: p.sil }); } this.kartVer(m, p); },
  donBitti(m, n) { m.c4.son = n + SUR.c4 * 1000; m.faz = 'kurulu'; m.son = m.c4.son; m.durum(); m.gonder(null, { t: 'bas' }); m.denetle(); },
  // Saldırı bitti, süre yetiyor ve yakında tehlike yoksa bomba beklemeden çözülür
  tik(m, n) { const c = m.c4; if (m.faz !== 'kurulu' || c.d !== 'coz' || m.hepsi('A', true).length || m.eller.some(e => e.tip === 'he' || e.tip === 'molotof') || m.ates.some(a => Math.hypot(a.x - c.x, a.z - c.z) < 5)) return; if (n + c.sure - (n - c.bas) < c.son) c.bas = n - c.sure; },
};
/* ---- Silah yarışı: iki öldürmede bir sonraki silah ---- */
const yaris = {
  basla(m) { m.sira = [...YARIS.flatMap(([l, n]) => m.karis(l).slice(0, n)), 'bicak']; for (const p of m.pl.values()) p.sv = p.svk = 0; m.son = m.simdi() + YARIS_SURE * 1000; },
  katil(m, p) { const l = [...m.pl.values()].filter(q => q !== p).map(q => q.sv || 0); p.sv = l.length ? Math.min(...l) : 0; p.svk = 0; },
  donat(m, p) { p.zirh = 100; p.kask = true; p.bir = p.iki = null; p.el = {}; const s = m.sira?.[p.sv || 0] || 'bicak', S = SILAH[s]; if (s !== 'bicak') p[S.yuva === 1 ? 'bir' : 'iki'] = m.yeniS(s, p); p.sil = s; },
  lider(m) { let en = null; for (const p of m.pl.values()) if (!en || p.sv > en.sv || p.sv === en.sv && p.svk > en.svk) en = p; return en; },
  // Bıçakla öldüren rakibin seviyesini çalar, lideri indiren hemen seviye atlar
  oldu(m, v, p, sil) {
    if (!p || p === v || m.faz !== 'oyun') return; const son = m.sira.length - 1, lid = this.lider(m) === v && v.sv > p.sv; if (p.sv >= son) { if (sil === 'bicak') m.macBitir(p); return; }
    let a = false; if (sil === 'bicak') { a = true; if (v.sv > 0) { v.sv--; v.svk = 0; } m.gonder(v.id, { t: 'sv', n: v.sv, cal: p.id }); } else a = lid || ++p.svk >= 2; if (!a) return void m.gonder(p.id, { t: 'sv', n: p.sv, k: p.svk });
    p.sv++; p.svk = 0; if (p.canli) { const c = p.can; this.donat(m, p); p.can = c; m.env(p); m.gonder(p.id, { t: 'aldin', s: p.sil }); } m.gonder(p.id, { t: 'sv', n: p.sv, art: 1, lid: lid ? 1 : 0 }); if (p.sv === son) m.gonder(null, { t: 'altin', i: p.id });
  },
  bitis(m) { return this.lider(m); },
  acik(m) { return { sira: m.sira || [] }; },
};
export const TURLER = { hucum, geri, yaris };
