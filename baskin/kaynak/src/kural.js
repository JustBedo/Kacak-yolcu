// Maçın hakemi: turlar, para, hasar, bomba, yerdeki silahlar. Oda sahibinde çalışır; DOM'a bağlı değildir.
import { SILAH, SIL, EKIP, PARA, PARA_H, SUR, CARPAN, menzilHasar, zirhla, DM_SURE, DM_HEDEF, ELLER, EL_AZAMI, elTur, kozDuz, MOD, uzYari, UZ_PARA, alimYeri } from './ayar.js';
import { TURLER } from './turler.js';
import { yeniEl, elAdim, elBitti, EL_DT } from './atilan.js';
import { H_AYAK, H_CUK, R } from './world.js';
import { Sis, sisDelik, sisKapali, sisYolu } from './sis.js';
// Ölüm maçı doğuşunda rakibe bakılan hatlar: [göz yüksekliği, hedefte yükseklik, yana kayma]
const GOR = [[1.6, 1.5, 0], [1.6, .4, 0], [1.6, 1.5, .7], [1.6, 1.5, -.7], [1.1, 1.6, 0]];
const elTop = p => ELLER.reduce((t, e) => t + (p.el[e] || 0), 0), YAKIN = ['bicak', 'sok'];
export const kars = p => p.y + (p.egik ? 1.0 : 1.25);
export class Mac {
  constructor({ harita, dunya, nav, ayar, gonder, simdi, rast }) {
    Object.assign(this, { m: harita, w: dunya, nav, ayar, gonder, simdi, rast: rast || Math.random }); this.pl = new Map(); this.faz = 'bekle'; this.son = 0; this.tur = 0; this.skor = { A: 0, S: 0 }; this.seri = { A: 0, S: 0 };
    this.c4 = { d: 'yok' }; this.yer = new Map(); this.eller = []; this.duman = []; this.ates = []; this.sayac = 1; this.kirli = true; this.sonDurum = 0; this.birik = 0; this.sesler = []; this.mo = MOD[ayar.mod] || MOD.bomba; this.dm = !!this.mo.ffa; this.dg = !!this.mo.dogar; this.T = TURLER[ayar.mod] || {}; this.pr = ayar.mod === 'hucum' ? PARA_H : PARA; this.uz = 0; this.gecmis = []; this.yem = [];
  }
  /* ---- oyuncular ---- */
  ekle(id, ad, tk, bot = 0, kz = null) {
    const p = { id, ad, tk, bot, can: 0, canli: false, zirh: 0, kask: false, kit: false, para: this.pr.bas, bir: null, iki: null, sok: null, el: {}, kz: kozDuz(kz), alis: [], c4: false, sil: 'bicak', k: 0, a: 0, d: 0, puan: 0, ver: new Map(), ping: 0, x: 0, y: 0, z: 0, vx: 0, vz: 0, yaw: 0, pitch: 0, egik: false, yerde: true, bay: 0, dn: 0, kul: false, jeton: 4, jz: 0, sesT: 0, dogT: 0 };
    this.pl.set(id, p); this.renkVer(p); this.T.katil?.(this, p); this.kirli = true; if (this.dg && this.faz === 'oyun') p.dogT = this.simdi() + 300; else if (this.faz === 'don') this.dogur(p, true); return p;
  }
  // Takım içindeki boş ilk renk
  renkVer(p) { const d = new Set(this.hepsi(p.tk).filter(q => q !== p).map(q => q.rk)); let i = 0; while (d.has(i)) i++; p.rk = i; }
  cikar(id) { const p = this.pl.get(id); if (!p) return; if (p.canli) { p.canli = false; this.dok(p); } if (this.c4.kim === id && (this.c4.d === 'kur' || this.c4.d === 'coz')) this.c4Birak(); this.pl.delete(id); this.kirli = true; this.denetle(); }
  hepsi(tk, canli) { return [...this.pl.values()].filter(p => (!tk || p.tk === tk) && (canli === undefined || p.canli === canli)); }
  dusman(a, b) { return a !== b && (this.dm || a.tk !== b.tk); }
  /* ---- tur akışı ---- */
  basla() { this.skor = { A: 0, S: 0 }; this.seri = { A: 0, S: 0 }; this.tur = this.uz = 0; for (const p of this.pl.values()) { p.k = p.a = p.d = p.puan = 0; p.para = this.pr.bas; this.bosalt(p); p.canli = false; } this.T.basla?.(this); if (this.dg) { this.faz = 'oyun'; this.tur = 1; if (this.dm) this.son = this.simdi() + DM_SURE * 1000; for (const p of this.pl.values()) this.dogur(p); this.durum(); } else this.turBasla(); }
  dengele() { for (let i = 0; i < 6; i++) { const a = this.hepsi('A'), s = this.hepsi('S'); if (Math.abs(a.length - s.length) < 2 && a.length && s.length) return true; const [b, k] = a.length > s.length ? [a, 'S'] : [s, 'A']; if (b.length < 2) return a.length > 0 && s.length > 0; const p = b.find(q => q.bot) || b[b.length - 1]; p.tk = k; this.renkVer(p); this.bosalt(p); this.gonder(null, { t: 'yazi', x: `${p.ad} ${k === 'A' ? 'Saldırı' : 'Savunma'} takımına geçti` }); } return true; }
  turBasla() {
    if (!this.dengele()) { this.faz = 'bekle'; this.son = 0; this.tur = Math.max(0, this.tur); this.durum(); return; }
    this.tur++; const H = this.ayar.hedef, U = uzYari(H), K = this.skor, yari = !this.mo.yarim ? '' : this.tur === H && H > 1 ? 'devre' : this.ayar.uz && K.A === K.S && K.A === H - 1 + this.uz * U ? 'uzatma' : this.uz && this.tur === this.uzT + U ? 'uzdevre' : ''; this.yariBas = this.tur === 1 || !!yari; if (yari) this.yari(yari);
    this.yer.clear(); this.eller = []; this.duman = []; this.ates = []; this.yem = []; this.kuran = null; this.c4 = { d: 'yok' }; this.sesler = [];
    this.T.turBasla?.(this); this.yeniTur?.(); const l = this.T.yerler?.(this) || { A: this.karis(this.m.dogA), S: this.karis(this.m.dogS) }; for (const p of this.pl.values()) this.dogur(p, false, l[p.tk].pop() || this.T.yer?.(this, p) || this.m['dog' + p.tk][0]);
    const a = this.mo.c4 ? this.hepsi('A', true) : [], ins = a.filter(p => !p.bot), t = this.sec(ins.length && this.rast() < .5 ? ins : a); if (t) { t.c4 = true; this.c4 = { d: 'tas', t: t.id }; }
    this.faz = 'don'; const n = this.simdi(), don = (this.mo.don ?? SUR.don) + (this.tur === 1 ? 6 : 0); this.son = n + don * 1000; this.satinSon = n + (don + SUR.satin) * 1000; for (const p of this.pl.values()) this.env(p); this.durum(); this.gonder(null, { t: 'tur', n: this.tur });
  }
  // Devre ve uzatma başı: para ve eşya sıfırlanır, uzatmanın ilk yarısı dışında takımlar yer değiştirir
  yari(t) {
    const yer = t !== 'uzatma'; if (!yer) { this.uz++; this.uzT = this.tur; } for (const p of this.pl.values()) { if (yer) p.tk = p.tk === 'A' ? 'S' : 'A'; this.bosalt(p); p.para = this.uz ? UZ_PARA : this.pr.bas; p.canli = false; }
    if (yer) this.skor = { A: this.skor.S, S: this.skor.A }; this.seri = { A: 0, S: 0 }; this.gonder(null, { t: 'devre', uz: this.uz, yer: yer ? 1 : 0 }); if (yer) this.yarida?.();
  }
  // Maçı bitiren tur sayısı (uzatmada artar)
  get hd() { const H = this.ayar.hedef; return this.uz ? H + this.uz * uzYari(H) : H; }
  bittiMi() { return this.T.bitti ? this.T.bitti(this) : Math.max(this.skor.A, this.skor.S) >= this.hd; }
  bosalt(p) { p.bir = p.iki = p.sok = null; p.zirh = 0; p.kask = p.kit = false; p.el = {}; p.alis = []; }
  karis(d) { const a = d.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(this.rast() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  sec(d) { return d[Math.floor(this.rast() * d.length)]; }
  dogur(p, yeni, yer) {
    const eski = p.canli; p.can = 100; p.canli = true; p.ver.clear(); p.c4 = false; p.kul = false; p.jeton = 4; p.koruma = this.dg ? this.simdi() + SUR.koruma * 1000 : 0;
    if (!eski && !this.dg || this.T.donat) this.bosalt(p); p.alis = [];
    if (this.dm) { p.zirh = 100; p.kask = true; if (!p.iki) p.iki = this.yeniS('sahin', p); if (!p.bir) p.bir = this.yeniS(this.sec(['kurt', 'pars', 'vasak', 'cakal', 'aslan']), p); p.el = { he: 1 }; }
    if (this.T.donat) this.T.donat(this, p); else if (!p.iki) p.iki = this.yeniS(p.tk === 'A' ? 'serce' : 'kumru', p); for (const s of [p.bir, p.iki, p.sok]) if (s) { s.m = SILAH[s.s].sar; s.y = SILAH[s.s].yed; }
    p.sil = p.bir?.s || p.iki?.s || 'bicak'; const d = yer || (this.dg ? this.dmYer(p) : this.T.yer?.(this, p) || this.sec(this.m['dog' + p.tk])); p.x = d[0]; p.y = d[1] + .02; p.z = d[2]; p.yaw = d[3]; p.pitch = 0; p.vx = p.vz = 0; p.egik = false; p.dn = (p.dn + 1) & 255;
    this.gonder(p.id, { t: 'dog', dn: p.dn, p: [p.x, p.y, p.z, p.yaw], s: p.sil }); this.env(p); this.kirli = true; p.dogdu?.(); this.T.dogdu?.(this, p);
  }
  yeniS(s, p) { return { s, m: SILAH[s].sar, y: SILAH[s].yed, k: p?.kz?.k[s] || 0 }; }
  kayBonus(tk) { return this.pr.kayip[Math.min(4, this.seri[tk])]; }
  // Ölüm maçı doğuşu: rakiplerin göremediği ve onlara uzak bir yer. Yerler uzaklığa göre sıralanır, kimsenin görmediği ilk yer seçilir
  dmYer(p) {
    const n = this.nav, d = this.hepsi(null, true).filter(q => this.dusman(p, q)), w = this.w, l = []; for (let i = 0; i < 90; i++) { const j = Math.floor(this.rast() * n.n); let u = 24, k = 0; for (const q of d) u = Math.min(u, Math.hypot(q.x - n.x[j], q.z - n.z[j]) + Math.abs(q.y - n.y[j])); for (let c = 0; c < 8; c++) if (n.k[j * 8 + c] >= 0) k++; l.push([u + (k < 7 ? -8 : 0) + this.rast() * 6, j, u]); }
    l.sort((a, b) => b[0] - a[0]); let en = l[0][1], ep = -1e9; for (const [, j, u] of l) { let g = 0; for (const q of d) if (GOR.some(([a, b, y]) => { const dx = q.x - n.x[j], dz = q.z - n.z[j], L = Math.hypot(dx, dz) || 1; return w.gorur(n.x[j] - dz / L * y, n.y[j] + a, n.z[j] + dx / L * y, q.x, q.y + b, q.z); })) g++; const s = u - g * 40; if (s > ep) { ep = s; en = j; } if (!g) break; }
    const x = n.x[en], z = n.z[en], cx = (this.m.sonda.x + this.m.sonda.nx * this.m.sonda.g / 2) - x, cz = (this.m.sonda.z + this.m.sonda.nz * this.m.sonda.g / 2) - z; return [x, n.y[en], z, Math.atan2(-cx, -cz)];
  }
  turBitir(kaz, neden) {
    if (this.faz === 'son' || this.faz === 'bitti' || this.dg) return; const kay = kaz === 'A' ? 'S' : 'A', P = this.pr, kp = { A: this.kayBonus('A'), S: this.kayBonus('S') }; for (const t of ['A', 'S']) this.seri[t] = t === kaz ? Math.max(0, this.seri[t] - 1) : this.seri[t] + 1; if (kaz) this.skor[kaz]++; this.sonKaz = kaz; this.T.turBitti?.(this, kaz);
    for (const p of this.pl.values()) { let q = p.tk === kaz ? (neden === 'patladi' || neden === 'cozuldu' ? P.bomba : P.kazan) : kp[p.tk] + (kay === 'A' && this.kuran ? P.kurdu : 0); if (p.tk === 'A' && kay === 'A' && neden === 'sure' && p.canli) q = 0; this.paraVer(p, q); }
    const ad = kaz && this.hepsi(kaz).sort((a, b) => (b.turK || 0) - (a.turK || 0) || b.puan - a.puan)[0], mvp = neden === 'cozuldu' ? this.pl.get(this.c4.kim) : neden === 'patladi' ? this.pl.get(this.kuran) || ad : ad; if (mvp) mvp.puan += 2;
    this.faz = 'son'; this.son = this.simdi() + SUR.son * 1000; this.gecmis.push([kaz, neden]); this.gonder(null, { t: 'son', kaz, neden, mvp: mvp?.id, sk: [this.skor.A, this.skor.S] }); for (const p of this.pl.values()) p.turK = 0; this.durum();
  }
  paraVer(p, n) { if (!this.mo.para) return; p.para = Math.max(0, Math.min(this.pr.azami, p.para + n)); this.env(p); }
  denetle() {
    if (this.dg || (this.faz !== 'oyun' && this.faz !== 'kurulu')) return; const a = this.hepsi('A', true).length, s = this.hepsi('S', true).length; if (this.T.denetle) return this.T.denetle(this, a, s);
    if (this.faz === 'oyun') { if (!a) this.turBitir('S', 'oldu'); else if (!s) this.turBitir('A', 'oldu'); } else if (!s) this.turBitir('A', 'oldu');
  }
  /* ---- bildirim ---- */
  env(p) { this.gonder(p.id, { t: 'env', can: p.can, zirh: p.zirh, kask: p.kask, kit: p.kit, para: p.para, bir: p.bir && { ...p.bir }, iki: p.iki && { ...p.iki }, sok: p.sok && { ...p.sok }, el: { ...p.el }, al: p.alis.map(a => a.s), kay: this.kayBonus(p.tk), c4: p.c4, sat: this.dm ? 1e15 : this.mo.para ? this.satinSon || 0 : 0 }); this.kirli = true; }
  acik() { const c = this.c4; return { t: 'd', faz: this.faz, son: this.son, tur: this.tur, sk: [this.skor.A, this.skor.S], hedef: this.hd, uz: this.uz, mod: this.ayar.mod, e: this.T.acik?.(this), c4: { ...c }, yer: [...this.yer.values()], pl: [...this.pl.values()].map(p => [p.id, p.ad, p.tk, p.bot ? 1 : 0, p.canli ? 1 : 0, p.can, p.k, p.a, p.d, p.para, p.ping, p.bir?.s || '', p.iki?.s || '', p.zirh, p.kask ? 1 : 0, p.kit ? 1 : 0, p.puan, p.bir?.k || 0, p.iki?.k || 0, p.kz.b, p.kz.k.bicak || 0, p.rk, p.sv || 0, p.svk || 0]) }; }
  durum() { this.kirli = false; this.sonDurum = this.simdi(); this.gonder(null, this.acik()); }
  tamDurum(id) { this.gonder(id, this.acik()); for (const d of this.duman) this.gonder(id, { t: 'pat', tip: 'sis', p: [d.x, d.y, d.z], son: d.son, id: d.id, tk: d.tk, sessiz: 1 }); for (const d of this.ates) this.gonder(id, { t: 'pat', tip: 'molotof', p: [d.x, d.y, d.z], son: d.son, id: d.id, tk: d.tk, sessiz: 1 }); }
  /* ---- istemciden gelenler ---- */
  konum(id, s) { const p = this.pl.get(id); if (!p || !p.canli || s.dn !== p.dn) return; const dt = Math.max(.01, Math.min(.5, (this.simdi() - (p.konT || 0)) / 1000)); p.konT = this.simdi(); if (this.faz === 'don' && !this.dm && Math.hypot(s.x - p.x, s.z - p.z) > 1.2) { s.x = p.x; s.z = p.z; }
    p.vx = (s.x - p.x) / dt; p.vz = (s.z - p.z) / dt; p.x = s.x; p.y = s.y; p.z = s.z; p.yaw = s.yaw; p.pitch = s.pitch; p.egik = !!(s.bay & 2); p.yerde = !!(s.bay & 4); p.kul = !!(s.bay & 64); p.bay = s.bay; const k = SIL[s.sil]; if (k) p.sil = k; const e = p.bir?.s === k ? p.bir : p.iki?.s === k ? p.iki : null; if (e && s.m <= SILAH[k].sar) { if (s.m < e.m || s.y2 < e.y) e.kul = 1; e.m = s.m; if (s.y2 !== undefined) e.y = Math.min(e.y, s.y2); } }
  mesaj(id, m) {
    const p = this.pl.get(id); if (!p) return;
    switch (m.t) {
      case 'at': return this.atis(p, m); case 'bic': return this.bicakla(p, m); case 'el': return this.firlat(p, m); case 'sat': return this.sat(p, m.s); case 'iade': return this.iade(p, m.s); case 'brk': return this.birak(p, m.s); case 'al': return this.al(p, m.id);
      case 'dus': if (p.canli && m.h > 0) this.hasar(p, p, Math.min(200, m.h), null, 1, { dus: 1 }); return;
      case 'intihar': if (p.canli) this.oldur(p, null, 'dus', {}); return; case 'pin': return this.pin(p, m);
    } this.T.mesaj?.(this, p, m);
  }
  // İşaret yalnızca takım arkadaşlarına gider. Arka arkaya en çok beş, sonra 1,2 saniyede bir.
  pin(p, m) {
    if (this.dm || !p.canli || this.faz === 'bitti' || !Array.isArray(m.p) || m.p.length !== 3 || !m.p.every(Number.isFinite)) return; const n = this.simdi(); p.pinJ = Math.min(5, (p.pinJ ?? 5) + (n - (p.pinT || 0)) / 1200); p.pinT = n; if (p.pinJ < 1) return; p.pinJ--;
    const q = m.p.map(v => +Math.max(-500, Math.min(500, v)).toFixed(2)), k = [1, 2, 3, 4].includes(m.k) ? m.k : 0, ms = { t: 'pin', i: p.id, p: q, k }; if (k === 3) { if (!SILAH[m.s]) return; ms.s = m.s; } for (const d of this.hepsi(p.tk)) if (d !== p && !d.bot) this.gonder(d.id, ms); this.pinli?.(p, q, k);
  }
  atis(p, m) {
    const s = SILAH[m.s]; if (!s || !p.canli || !s.rpm || s.tur === 'bicak' || (this.faz !== 'oyun' && this.faz !== 'kurulu' && this.faz !== 'son')) return; const e = p.bir?.s === m.s ? p.bir : p.iki?.s === m.s ? p.iki : p.sok?.s === m.s ? p.sok : null; if (!e || (s.menzil && !e.m)) return; e.kul = 1;
    const n = this.simdi(); p.jeton = Math.min(5, p.jeton + (n - p.jz) / 60000 * Math.max(s.rpm, s.seri?.[1] || 0) * 1.15); p.jz = n; if (p.jeton < .6) return; p.jeton--; if (e.m > 0) e.m--; if (s.menzil) { e.t = n + s.sarj * 1000; this.env(p); } p.koruma = 0; p.sil = m.s;
    this.sesler.push({ x: p.x, y: p.y + 1.5, z: p.z, r: s.sessiz ? 13 : 55, id: p.id, tip: 'at' }); const ms = { t: 'at', i: p.id, s: m.s, u: m.u, n: m.n }, g = Array.isArray(m.o) && m.o.length === 3 && Math.hypot(m.o[0] - p.x, m.o[1] - p.y - 1.4, m.o[2] - p.z) < 2 ? m.o : [p.x, p.y + (p.egik ? 1.17 : 1.63), p.z]; if (this.sisDel(g, m.u, s)) ms.o = g.map(v => +v.toFixed(2)); this.gonder(null, ms);
    for (const [vid, b, uz, dl, ad] of m.h || []) { const v = this.pl.get(vid); if (!v || !v.canli || !this.dusman(p, v) || (s.menzil && Math.hypot(v.x - p.x, v.z - p.z) > s.menzil + 1)) continue; let top = 0; for (let i = 0; i < Math.min(9, ad || 1); i++) top += menzilHasar(s, Math.max(0, uz)) * CARPAN[b] * Math.min(1, dl || 1); this.hasar(v, p, top, m.s, b, { del: (dl || 1) < 1, sis: this.sisten(p, v) }); }
  }
  bicakla(p, m) { if (!p.canli || this.faz === 'don') return; const n = this.simdi(); if (n - (p.bz || 0) < 330) return; p.bz = n; this.gonder(null, { t: 'bic', i: p.id, g: m.g ? 1 : 0 }); const v = this.pl.get(m.h); if (!v || !v.canli || !this.dusman(p, v) || Math.hypot(v.x - p.x, v.z - p.z) > 2.6) return; const ark = Math.cos(v.yaw - p.yaw) > .5; this.hasar(v, p, m.g ? (ark ? 180 : 65) : (ark ? 90 : 40), 'bicak', 1, {}); }
  sisten(p, v) { return this.sisKeser(p.x, p.y + 1.5, p.z, v.x, v.y + 1.3, v.z); }
  sisKeser(ax, ay, az, bx, by, bz) { return this.duman.length > 0 && sisKapali(this.duman.map(d => d.s), ax, ay, az, bx, by, bz); }
  // Merminin geçtiği sislerde tünel açılır. o: göz, u: iz noktaları
  sisDel(o, u, s) { let v = false; if (!this.duman.length || !(u?.length >= 3)) return v; const y = sisYolu(o, u, s), [r, g] = sisDelik(s); for (const d of this.duman) if (d.s.del(o[0], o[1], o[2], ...y, r, g)) v = true; return v; }
  hasar(v, p, h, sil, b, ek) {
    if (!v.canli || h <= 0 || (v.koruma && this.simdi() < v.koruma) || this.faz === 'don') return; const kor = ek.dus ? false : b === 0 ? v.kask && v.zirh > 0 : b !== 3 && v.zirh > 0, or = ek.oran ?? SILAH[sil]?.zirh ?? 1; const [c, z] = zirhla(h, or, v.zirh, kor); v.zirh = Math.max(0, v.zirh - z); if (!v.zirh) v.kask = false; const g = Math.min(v.can, c); v.can -= c; if (p !== v) v.ver.set(p.id, (v.ver.get(p.id) || 0) + g); p.toplam = (p.toplam || 0) + g;
    const ms = { t: 'vur', v: v.id, p: p.id, h: g, b, can: Math.max(0, v.can), zirh: v.zirh, kor: kor ? 1 : 0, x: ek.x ?? p.x, y: ek.y ?? p.y, z: ek.z ?? p.z }; this.gonder(v.id, ms); if (p !== v) this.gonder(p.id, ms); this.gonder(null, { t: 'ac', v: v.id, b }); v.vuruldu?.(p, g); this.kirli = true; if (v.can <= 0) this.oldur(v, p === v ? null : p, sil || 'dus', { hs: b === 0, ...ek });
  }
  oldur(v, p, sil, ek) {
    if (!v.canli) return; v.can = 0; v.canli = false; v.d++; let y = null; if (p) for (const [i, h] of v.ver) if (h >= 40 && i !== p?.id && this.pl.has(i)) y = this.pl.get(i); if (y) { y.a++; y.puan++; } if (p) { p.k++; p.turK = (p.turK || 0) + 1; p.puan += 2; this.paraVer(p, SILAH[sil]?.odul ?? 300); }
    this.gonder(null, { t: 'ol', o: v.id, k: p?.id ?? 0, y: y?.id ?? 0, s: sil, hs: ek.hs ? 1 : 0, dl: ek.del ? 1 : 0, sm: ek.sis ? 1 : 0, yon: p ? Math.atan2(v.x - p.x, v.z - p.z) : 0 }); if (this.c4.kim === v.id && (this.c4.d === 'kur' || this.c4.d === 'coz')) this.c4Birak(); this.dok(v); v.oldu?.(); this.T.oldu?.(this, v, p, sil);
    if (this.dg) v.dogT = this.simdi() + SUR.dogum * 1000; if (this.dm && p && p.k >= DM_HEDEF) this.macBitir(); this.kirli = true; this.denetle();
  }
  dok(p) { const s = p.bir || (p.iki && !['serce', 'kumru'].includes(p.iki.s) ? p.iki : null) || p.iki; if (s && !this.elsiz && (this.dm || !this.dg)) this.yereKoy(s.s, s.m, s.y, p, 1.1, undefined, s.k); if (!this.dg) for (const e of ELLER) if (p.el[e]) { this.yereKoy(e, 1, 0, p, .8); break; } if (p.c4) { p.c4 = false; this.c4Dusur(p); } p.bir = p.iki = p.sok = null; p.el = {}; p.kit = false; p.alis = []; }
  konumBul(x, y, z, vx, vz) { const e = yeniEl(0, 'x', [x, y, z], [vx, 1.4, vz]); for (let i = 0; i < 160 && !e.dur; i++) elAdim(this.w, e); const o = this.w.tara(e.x, e.y, e.z, e.x, e.y - 30, e.z, .05, .05, .05, false); return [e.x, e.y - 30 * o.t - .04, e.z]; }
  yereKoy(s, m, y, p, hiz, yon, kp) { const a = yon ?? this.rast() * 6.283, h = hiz * (yon === undefined ? this.rast() : 1), q = this.konumBul(p.x, p.y + 1.1, p.z, -Math.sin(a) * h, -Math.cos(a) * h), id = this.sayac++; const d = { id, s, m, y, x: +q[0].toFixed(2), h: +q[1].toFixed(2), z: +q[2].toFixed(2), a: +(this.rast() * 6.28).toFixed(2), bas: this.simdi() + (yon === undefined ? 250 : 900), kim: p.id }; if (kp) d.k = kp; this.yer.set(id, d); if (this.yer.size > 30) this.yer.delete(this.yer.keys().next().value); this.kirli = true; return d; }
  /* ---- satın alma, bırakma, alma ---- */
  satabilir(p) { if (!p.canli || !this.mo.para && !this.dm) return false; if (this.dm) return true; const a = alimYeri(this.m, p.tk, this.hc?.ar), n = this.simdi(); return (this.faz === 'don' || this.faz === 'oyun') && n < this.satinSon && p.x > a[0] - .5 && p.x < a[2] + .5 && p.z > a[1] - .5 && p.z < a[3] + .5; }
  fiyat(p, s) { if (this.dm) return 0; if (EKIP[s]) return s === 'kask' && p.zirh >= 100 ? 350 : EKIP[s].fiyat; return SILAH[s].fiyat; }
  sat(p, s) {
    const E = EKIP[s], S = SILAH[s]; if ((!E && !S?.fiyat) || !this.satabilir(p)) return false; const tk = (E || S).tk; if (tk && tk !== p.tk && !this.dm) return false; const f = this.fiyat(p, s); if (p.para < f) return false;
    if (s === 'yelek') { if (p.zirh >= 100) return false; p.zirh = 100; } else if (s === 'kask') { if (p.kask && p.zirh >= 100) return false; p.kask = true; p.zirh = 100; } else if (s === 'kit') { if (p.kit || this.dm) return false; p.kit = true; } else if (s === 'sok') { if (p.sok) return false; p.sok = this.yeniS('sok', p); }
    else if (S.yuva === 4) { if ((p.el[s] || 0) >= S.azami || elTop(p) >= (this.mo.bomba ?? EL_AZAMI)) return false; p.el[s] = (p.el[s] || 0) + 1; }
    else { const y = S.yuva === 1 ? 'bir' : 'iki'; if (p[y]?.s === s) return false; if (p[y] && !this.dm) { this.yereKoy(p[y].s, p[y].m, p[y].y, p, 1.5, p.yaw, p[y].k); p.alis = p.alis.filter(a => a.s !== p[y].s); } p[y] = this.yeniS(s, p); p.sil = s; }
    p.para -= f; if (!this.dm) p.alis.push({ s, f }); this.env(p); this.gonder(p.id, { t: 'aldin', s }); return true;
  }
  // Kullanılmamış eşya satın alma süresinde geri verilir
  iade(p, s) {
    if (this.dm || !this.satabilir(p)) return false; const i = p.alis.map(a => a.s).lastIndexOf(s); if (i < 0) return false; const a = p.alis[i];
    if (EKIP[s]) { if (s === 'kit') { if (!p.kit) return false; p.kit = false; } else { if (p.zirh < 100) return false; if (s === 'kask') { p.kask = false; if (a.f >= EKIP.kask.fiyat) p.zirh = 0; } else { if (p.alis.some(q => q.s === 'kask')) return false; p.zirh = 0; } } }
    else if (s === 'sok') { if (!p.sok || !p.sok.m) return false; p.sok = null; } else if (SILAH[s].yuva === 4) { if (!p.el[s]) return false; p.el[s]--; }
    else { const y = SILAH[s].yuva === 1 ? 'bir' : 'iki', e = p[y]; if (e?.s !== s || e.kul || e.m < SILAH[s].sar) return false; p[y] = y === 'iki' ? this.yeniS(p.tk === 'A' ? 'serce' : 'kumru', p) : null; }
    p.alis.splice(i, 1); p.para = Math.min(this.pr.azami, p.para + a.f); this.env(p); this.gonder(p.id, { t: 'iade', s }); return true;
  }
  birak(p, s) { if (!p.canli) return; if (s === 'c4') { if (!p.c4 || this.c4.d === 'kur') return; p.c4 = false; this.c4Dusur(p, true); this.env(p); return; } const y = p.bir?.s === s ? 'bir' : p.iki?.s === s ? 'iki' : null; if (y) { const e = p[y]; p[y] = null; p.alis = p.alis.filter(a => a.s !== s); this.yereKoy(e.s, e.m, e.y, p, 4.2, p.yaw, e.k); this.env(p); } }
  al(p, id) { const d = this.yer.get(id); if (!d || !p.canli || Math.hypot(d.x - p.x, d.z - p.z) > 2.6 || Math.abs(d.h - p.y) > 2.4) return; this.alver(p, d); }
  alver(p, d) { const S = SILAH[d.s]; if (S.yuva === 4) { if ((p.el[d.s] || 0) >= S.azami || elTop(p) >= (this.mo.bomba ?? EL_AZAMI)) return; p.el[d.s] = (p.el[d.s] || 0) + 1; } else { const y = S.yuva === 1 ? 'bir' : 'iki'; if (p[y]) { this.yereKoy(p[y].s, p[y].m, p[y].y, p, 2, p.yaw, p[y].k); p.alis = p.alis.filter(a => a.s !== p[y].s); } p[y] = { s: d.s, m: d.m, y: d.y, k: d.k || 0, kul: 1 }; } this.yer.delete(d.id); this.env(p); this.gonder(p.id, { t: 'aldin', s: d.s, yer: 1 }); }
  /* ---- el bombaları ---- */
  firlat(p, m) { if (!p.canli || !p.el[m.tip] || this.faz === 'don' || this.faz === 'bekle') return; p.el[m.tip]--; const i = p.alis.findIndex(a => a.s === m.tip); if (i >= 0) p.alis.splice(i, 1); const e = yeniEl(this.sayac++, elTur(m.tip), m.o, m.v); e.ad = m.tip; e.kim = p.id; this.eller.push(e); this.gonder(null, { t: 'el', id: e.id, tip: e.tip, ad: m.tip, o: m.o, v: m.v, i: p.id }); this.env(p); }
  patlat(e) {
    const n = this.simdi(), kim = this.pl.get(e.kim), ms = { t: 'pat', tip: e.tip, id: e.id, p: [+e.x.toFixed(2), +e.y.toFixed(2), +e.z.toFixed(2)] };
    if (e.tip === 'he') { this.sesler.push({ x: e.x, y: e.y, z: e.z, r: 60, id: e.kim, tip: 'pat' }); for (const d of this.duman) d.s.patlat(...ms.p); this.gonder(null, ms); this.patHasar(e.x, e.y, e.z, 99, 3.25, 9.7, .575, kim, 'he'); return; }
    if (e.tip === 'flas') { this.gonder(null, ms); this.sesler.push({ x: e.x, y: e.y, z: e.z, r: 40, id: e.kim, tip: 'pat' }); for (const p of this.hepsi(null, true)) if (p.bot && p.kor && Math.hypot(p.x - e.x, p.z - e.z) < 28 && this.w.gorur(p.x, p.y + 1.6, p.z, e.x, e.y + .1, e.z)) { const a = Math.atan2(-(e.x - p.x), -(e.z - p.z)) - p.yaw, c = Math.cos(a); p.kor(n + (c > .5 ? 2600 : c > 0 ? 1500 : 500)); } return; }
    if (e.tip === 'sis') { const [x, y, z] = ms.p, d = { id: e.id, x, y, z, bas: n, son: n + SUR.sis * 1000, tk: kim?.tk, s: new Sis(this.w, x, y, z), b: 0 }; this.ates = this.ates.filter(a => { if (this.sisSondur(d, a)) { this.gonder(null, { t: 'sondu', id: a.id }); return false; } return true; }); this.duman.push(d); this.gonder(null, { ...ms, son: d.son, tk: d.tk }); return; }
    if (e.tip === 'yem') { const p = kim, s = p?.bir?.s || p?.iki?.s || 'kurt'; this.yem.push({ id: e.id, x: e.x, y: e.y, z: e.z, s, kim: e.kim, bas: n, son: n + SUR.yem * 1000, sira: n + 400 }); this.gonder(null, { ...ms, son: n + SUR.yem * 1000 }); return; }
    const o = this.w.tara(e.x, e.y, e.z, e.x, e.y - 3.2, e.z, .05, .05, .05, false); if (o.t >= 1) { this.gonder(null, { ...ms, tip: 'bos' }); return; } const y = e.y - 3.2 * o.t; if (this.duman.some(d => this.sisSondur(d, { x: e.x, y, z: e.z }))) { this.gonder(null, { ...ms, tip: 'bos' }); return; } this.ates.push({ id: e.id, x: e.x, y, z: e.z, bas: n, son: n + SUR.ates * 1000, kim: e.kim, tk: kim?.tk, ad: e.ad || 'molotof', son2: 0 }); ms.p[1] = +y.toFixed(2); this.gonder(null, { ...ms, son: n + SUR.ates * 1000, tk: kim?.tk });
  }
  // Duman ateşin ortasına ya da iki yanına ulaşıyorsa ateş söner
  sisSondur(d, a) { let k = d.s.kaplar(a.x, a.y + .4, a.z) ? 2 : 0; for (const [x, z] of [[1.5, 0], [-1.5, 0], [0, 1.5], [0, -1.5]]) if (d.s.kaplar(a.x + x, a.y + .4, a.z + z)) k++; return k >= 2; }
  patHasar(x, y, z, az, sig, r, oran, kim, sil) { for (const v of this.hepsi(null, true)) { const cy = kars(v) - .25, d = Math.hypot(v.x - x, cy - y, v.z - z); if (d > r) continue; if (sil !== 'c4' && !this.w.gorur(x, y + .12, z, v.x, cy, v.z) && !this.w.gorur(x, y + .12, z, v.x, v.y + 1.6, v.z)) continue; if (kim && kim !== v && !this.dusman(kim, v)) continue; this.hasar(v, kim || v, az * Math.exp(-d * d / (2 * sig * sig)), sil, 1, { oran, x, y, z }); } }
  /* ---- bomba ---- */
  bolgede(p) { return this.m.hedef.find(h => p.x > h.k[0] && p.x < h.k[2] && p.z > h.k[1] && p.z < h.k[3] && p.y > h.k[4] && p.y < h.k[5]); }
  c4Dusur(p, at) { const q = this.konumBul(p.x, p.y + 1, p.z, at ? -Math.sin(p.yaw) * 4 : 0, at ? -Math.cos(p.yaw) * 4 : 0); this.c4 = { d: 'yer', x: +q[0].toFixed(2), y: +q[1].toFixed(2), z: +q[2].toFixed(2), bas: this.simdi() + (at ? 1200 : 0), at: at ? p.id : 0 }; this.durum(); }
  c4Birak() { const c = this.c4; if (c.d === 'kur') this.c4 = { d: 'tas', t: c.kim }; else if (c.d === 'coz') { c.d = 'kurulu'; delete c.kim; } this.durum(); }
  c4Tik(n) {
    const c = this.c4;
    if (c.d === 'yer') { for (const p of this.hepsi('A', true)) if (Math.hypot(p.x - c.x, p.z - c.z) < .95 && Math.abs(p.y - c.y) < 1.2 && !(p.id === c.at && n < c.bas)) { p.c4 = true; this.c4 = { d: 'tas', t: p.id }; this.env(p); this.gonder(p.id, { t: 'aldin', s: 'c4', yer: 1 }); this.durum(); break; } }
    else if (c.d === 'tas' && this.faz === 'oyun') { const p = this.pl.get(c.t); const h = p?.canli && p.kul && p.yerde && this.bolgede(p); if (h) { this.c4 = { d: 'kur', kim: p.id, t: p.id, bas: n, sure: SUR.kur * 1000, h: h.ad, x: p.x, z: p.z }; this.durum(); } }
    else if (c.d === 'kur') { const p = this.pl.get(c.kim); if (!p?.canli || !p.kul || Math.hypot(p.x - c.x, p.z - c.z) > .5 || this.faz !== 'oyun') this.c4Birak(); else if (n - c.bas >= c.sure) { p.c4 = false; const o = this.w.tara(p.x, p.y + .5, p.z, p.x, p.y - 2, p.z, .1, .05, .1, false); this.kuran = p.id; p.puan += 2; this.paraVer(p, PARA.kuran); this.c4 = { d: 'kurulu', x: +p.x.toFixed(2), y: +(p.y + .5 - 2.5 * o.t - .05).toFixed(2), z: +p.z.toFixed(2), a: +p.yaw.toFixed(2), son: n + SUR.c4 * 1000, h: c.h }; this.faz = 'kurulu'; this.son = this.c4.son; this.env(p); this.gonder(null, { t: 'kuruldu', h: c.h, i: p.id }); this.durum(); this.denetle(); } }
    else if (c.d === 'kurulu') { if (this.faz === 'kurulu') { const p = this.hepsi('S', true).filter(q => q.kul && q.yerde && Math.hypot(q.x - c.x, q.z - c.z) < 1.5 && Math.abs(q.y - c.y) < 1.4)[0]; if (p) { c.d = 'coz'; c.kim = p.id; c.bas = n; c.sure = (p.kit ? SUR.kit : SUR.coz) * 1000; this.durum(); } } }
    else if (c.d === 'coz') { const p = this.pl.get(c.kim); if (!p?.canli || !p.kul || Math.hypot(p.x - c.x, p.z - c.z) > 1.8) this.c4Birak(); else if (n - c.bas >= c.sure) { c.d = 'cozuldu'; p.puan += 2; this.paraVer(p, PARA.cozen); this.gonder(null, { t: 'cozuldu', i: p.id }); this.turBitir('S', 'cozuldu'); } }
    if ((this.c4.d === 'kurulu' || this.c4.d === 'coz') && n >= this.c4.son && this.faz === 'kurulu') { const q = this.c4; q.d = 'patladi'; this.gonder(null, { t: 'patladi', p: [q.x, q.y, q.z] }); this.turBitir('A', 'patladi'); this.patHasar(q.x, q.y + .3, q.z, 500, 7.2, 21, 1, null, 'c4'); }
  }
  macBitir(kim) { if (this.faz === 'bitti') return; this.faz = 'bitti'; this.son = this.simdi() + 60000; const s = kim || this.T.bitis?.(this) || [...this.pl.values()].sort((a, b) => b.k - a.k || a.d - b.d)[0]; this.gonder(null, { t: 'bitti', kaz: this.dm ? null : this.dg ? s?.tk : this.T.kazanan?.(this) || (this.skor.A > this.skor.S ? 'A' : 'S'), en: s?.id }); this.durum(); }
  /* ---- zaman ---- */
  tik(dt) {
    const n = this.simdi(); if (this.faz === 'bitti') { if (this.kirli && n - this.sonDurum > 300) this.durum(); return; }
    if (this.faz === 'bekle') { if (this.hepsi('A').length + this.hepsi('S').length >= 2) this.turBasla(); else if (n - this.sonDurum > 2000) this.durum(); return; }
    this.birik = Math.min(.25, this.birik + dt); while (this.birik >= EL_DT) { this.birik -= EL_DT; for (let i = this.eller.length - 1; i >= 0; i--) { const e = this.eller[i]; elAdim(this.w, e); if (elBitti(e)) { this.eller.splice(i, 1); this.patlat(e); } else if (e.y < -30) this.eller.splice(i, 1); } }
    this.duman = this.duman.filter(d => n < d.son); for (const d of this.duman) if ((d.b += dt) >= .05) { d.s.ilerle(d.b, (d.son - n) / 1000); d.b = 0; } this.ates = this.ates.filter(a => n < a.son);
    for (const a of this.ates) if (n - a.son2 > 250) { a.son2 = n; const k = this.pl.get(a.kim), r = Math.min(2.7, .8 + (n - a.bas) / 400); for (const v of this.hepsi(null, true)) if (Math.hypot(v.x - a.x, v.z - a.z) < r + R * .5 && v.y > a.y - .7 && v.y < a.y + 1.3 && (v === k || !k || this.dusman(k, v))) this.hasar(v, k || v, 9, a.ad, 3, { x: a.x, y: a.y, z: a.z }); }
    // yem: atan kişinin silahını taklit eder, sonunda küçük patlar
    for (let i = this.yem.length - 1; i >= 0; i--) { const d = this.yem[i]; if (n >= d.son) { this.yem.splice(i, 1); this.gonder(null, { t: 'ybit', id: d.id, p: [d.x, d.y, d.z] }); this.patHasar(d.x, d.y, d.z, 5, 1.2, 3, 1, this.pl.get(d.kim), 'yem'); continue; } if (n < d.sira) continue; const S = SILAH[d.s], ar = 60000 / S.rpm; if (!d.kal) d.kal = S.oto ? 2 + Math.floor(this.rast() * 6) : 1 + Math.floor(this.rast() * 2); d.kal--; d.sira = n + (d.kal ? ar : 700 + this.rast() * 1900); this.gonder(null, { t: 'yat', id: d.id, s: d.s, p: [d.x, d.y, d.z] }); this.sesler.push({ x: d.x, y: d.y, z: d.z, r: S.sessiz ? 13 : 50, id: d.kim, tip: 'at' }); }
    for (const p of this.pl.values()) if (p.sok && !p.sok.m && n >= (p.sok.t || 0)) { p.sok.m = 1; this.env(p); }
    // ayak sesleri (botlar duysun)
    for (const p of this.pl.values()) if (p.canli && p.yerde && !p.egik && n - p.sesT > 330 && Math.hypot(p.vx, p.vz) > 3.4) { p.sesT = n; this.sesler.push({ x: p.x, y: p.y, z: p.z, r: 15, id: p.id, tip: 'adim' }); }
    if (this.faz !== 'don') for (const p of this.pl.values()) if (p.canli) { if (p.y < -12) { this.oldur(p, null, 'dus', {}); continue; } for (const d of this.yer.values()) { if (n < d.bas) continue; const S = SILAH[d.s], y = S.yuva === 1 ? 'bir' : S.yuva === 2 ? 'iki' : 0; if (y ? p[y] : false) continue; if (Math.abs(d.x - p.x) > .8 || Math.hypot(d.x - p.x, d.z - p.z) > .8 || Math.abs(d.h - p.y) > 1.2) continue; this.alver(p, d); break; } }
    if (!this.dg) this.c4Tik(n); this.T.tik?.(this, n);
    if (this.dg) { for (const p of this.pl.values()) if (!p.canli && n >= p.dogT) this.dogur(p); if (n >= this.son) this.macBitir(); }
    else if (n >= this.son) {
      if (this.faz === 'don') { if (this.T.donBitti) return this.T.donBitti(this, n); this.faz = 'oyun'; this.son = n + (this.T.sure?.(this) ?? this.mo.sure ?? SUR.tur) * 1000; this.durum(); this.gonder(null, { t: 'bas' }); this.denetle(); }
      else if (this.faz === 'oyun') { if (this.T.sureBitti) this.T.sureBitti(this); else this.turBitir('S', 'sure'); }
      else if (this.faz === 'son') { if (this.bittiMi()) this.macBitir(); else this.turBasla(); }
    }
    if (this.kirli && n - this.sonDurum > 220) this.durum(); else if (n - this.sonDurum > 3000) this.durum();
  }
}
