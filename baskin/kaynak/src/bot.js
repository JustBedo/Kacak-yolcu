// Yapay zekâ oyuncular. Oda sahibinde çalışır, insanlarla aynı hareket ve silah kurallarına uyar.
import { hareket, yeniGovde, boy, goz, U, ADIM, R, H_AYAK, HIZ } from './world.js';
import { SILAH, SIL, sapma, ELLER } from './ayar.js';
import { tetik } from './isabet.js';
import { elAt, EL_HIZ, EL_G } from './atilan.js';
// Zorluklar: 1 çok kolay, 2 kolay, 3 orta, 4 zor.  tepki: fark etme (ms), hata: nişan kayması (derece), don: dönüş hızı (derece/sn), kafa: kafaya nişan oranı,
// kon: nişanı oturtma hızı, aci: görüş yarı açısı, tol: hedefin ne kadar yanındayken de ateş ettiği, ara: seriler arası bekleme, gor: en uzak görüş (m), tut/sap: yerini tutan savunmanın tepki ve nişan çarpanı
export const ZOR = [null,
  { tepki: 1400, hata: 10, don: 105, kafa: 0, kon: 1, aci: .66, tol: 3, ara: 3.6, gor: 40, tut: .95, sap: 1 },
  { tepki: 950, hata: 6.6, don: 150, kafa: .02, kon: 1.25, aci: .76, tol: 2.3, ara: 2.6, gor: 52, tut: .85, sap: .95 },
  { tepki: 650, hata: 3.9, don: 220, kafa: .07, kon: 1.8, aci: .86, tol: 1.7, ara: 1.7, gor: 68, tut: .7, sap: .85 },
  { tepki: 420, hata: 1.9, don: 340, kafa: .22, kon: 3, aci: .95, tol: 1.15, ara: 1.1, gor: 75, tut: .5, sap: .65 }];
const AY = globalThis.BOT_AY || { esik: 1.3, ara: 0, sav: .85 };
const aci = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
export class Botlar {
  constructor(mac, zor) { this.mac = mac; this.zor = ZOR[zor] || ZOR[2]; this.l = new Map(); this.tahta = { A: {}, S: {} }; mac.yeniTur = () => this.yeniTur(); mac.pinli = (p, q, k) => this.isaret(p, q, k); this.sira = 0; }
  zorluk(z) { this.zor = ZOR[z] || ZOR[2]; for (const b of this.l.values()) b.ayarla(); }
  ekle(p) { const b = new Bot(this, p); this.l.set(p.id, b); p.kor = t => { b.kor = Math.max(b.kor, t); }; p.vuruldu = (k) => b.vuruldu(k); p.dogdu = () => b.dogdu(); return b; }
  cikar(id) { this.l.delete(id); }
  yeniTur() {
    const m = this.mac.m, r = this.mac.rast, h = m.hedef.map(q => q.ad); if (!h.length) { this.tahta = { A: { tarz: '' }, S: { al: {} } }; return; } this.tahta.A = { hedef: this.mac.gr?.ad || h[Math.floor(r() * h.length)], tarz: r() < .35 ? 'hizli' : r() < .6 ? 'bol' : 'yavas' }; this.tahta.S = { al: {} };
    const s = this.mac.hepsi('S').filter(p => p.bot); s.forEach((p, i) => { const b = this.l.get(p.id); if (b) b.gorev = i < h.length * 2 ? h[(i + Math.floor(this.mac.tur / 2)) % h.length] : (m.tut.O ? 'O' : h[0]); if (b && s.length >= 3 && i === 2 && m.tut.O && r() < .6) b.gorev = 'O'; });
    for (const p of this.mac.hepsi('A')) { const b = this.l.get(p.id); if (b) { const l = m.rota[this.tahta.A.hedef]; b.rotaNo = this.tahta.A.tarz === 'bol' ? Math.floor(r() * l.length) : (this.mac.tur * 7) % l.length; } }
  }
  // İnsanın işareti: bomba alanını gösterirse takım oraya yönelir, başka yeri gösterirse en yakın iki bot gider, rakibi gösterirse herkes o yana döner
  isaret(p, [x, y, z], k) {
    const m = this.mac, n = m.simdi(), r = m.rast, N = m.nav, yer = { x, y, z }, l = [...this.l.values()].filter(b => b.p.tk === p.tk && b.p.canli).sort((a, b) => a.uzak(yer) - b.uzak(yer)); if (!l.length || m.dg) return;
    const soyle = (b, t) => { if (n - (this.sozT || -1e9) < 2500) return; this.sozT = n; for (const q of m.hepsi(p.tk)) if (!q.bot) m.gonder(q.id, { t: 'sohbet', i: b.p.id, ad: b.p.ad, tk: p.tk, x: t }); };
    if (k === 2) { for (const b of l) if (!b.he) { b.sonKon = { x, y: y - 1.9, z, t: n, kesin: 1 }; b.uyar = n + 1500; } return soyle(l[0], 'Gördüm'); }
    const h = k !== 3 && m.faz !== 'kurulu' && !m.gr && m.m.hedef.find(h => x > h.k[0] - 3 && x < h.k[2] + 3 && z > h.k[1] - 3 && z < h.k[3] + 3 && y > h.k[4] - 1 && y < h.k[5] + .5);
    if (h && p.tk === 'A') { if (this.tahta.A.hedef !== h.ad) { this.tahta.A.hedef = h.ad; for (const b of l) { b.rotaNo = Math.floor(r() * m.m.rota[h.ad].length); b.rotaI = m.faz === 'don' ? 0 : 99; b.kurYer = b.yer = b.emir = null; } } return soyle(l[0], `Tamam, ${h.ad} alanına`); }
    if (h) { for (const b of l.slice(0, 2)) { b.gorev = h.ad; b.tutNo = -1; b.kaydi = n + 20000; b.emir = null; } return soyle(l[0], `${h.ad} alanı bende`); }
    const i = N.yakin(x, y, z, 4), g = l.filter(b => !b.p.c4 && !b.kul).slice(0, 2); if (i < 0 || !g.length) return; g.forEach((b, j) => { b.emir = { ...(j ? b.pusu(yer, 1, 4) : { x: N.x[i], y: N.y[i], z: N.z[i] }), t: (m.faz === 'don' ? m.son : n) + 13000, faz: m.faz }; b.karT = 0; }); soyle(g[0], 'Geliyorum');
  }
  tik(dt) {
    const n = this.mac.simdi(), ses = this.mac.sesler; this.mac.sesler = []; for (const s of ses) for (const b of this.l.values()) if (b.p.canli && s.id !== b.p.id) { const k = this.mac.pl.get(s.id); if (!k || !this.mac.dusman(b.p, k)) continue; const u = Math.hypot(s.x - b.p.x, s.z - b.p.z); if (u < s.r) b.duy(s, u, n); }
    for (const b of this.l.values()) b.tik(n, dt);
  }
}
class Bot {
  constructor(u, p) { this.u = u; this.p = p; this.mac = u.mac; this.ayarla(); this.g = yeniGovde(); this.kor = 0; this.sifirla(); }
  ayarla() { const r = this.mac.rast; this.z = { ...this.u.zor }; for (const k in this.z) this.z[k] *= .85 + r() * .3; }
  sifirla() { Object.assign(this, { yol: null, yi: 0, hedef: null, he: null, ilk: 0, sonG: 0, sonKon: null, ates: 0, seri: 0, sbek: 0, dolBit: 0, ex: 0, ey: 0, tex: 0, tey: 0, teT: 0, algT: 0, karT: 0, takT: 0, tak: 0, takX: 0, takZ: 0, yan: 0, yanT: 0, rotaI: 0, tutNo: -1, tutT: 0, bakT: 0, bakY: null, satT: 0, kurYer: null, isi: 0, atS: 0, sekX: 0, sekY: 0, durb: 0, elT: 0, cekBit: 0, comel: 0, bekle: 0, silS: null }); this.gorevD = this.emir = null; }
  dogdu() { const p = this.p; this.sifirla(); this.g = yeniGovde(p.x, p.y, p.z); this.g.yer = true; this.yaw = p.yaw; this.pitch = 0; const n = this.mac.simdi(); this.satT = n + 400 + this.mac.rast() * 2600; this.bekle = this.mac.rast() * (p.tk === 'A' && this.u.tahta.A.tarz === 'yavas' ? 7000 : 900); }
  vuruldu(k) { if (!k || k === this.p) return; const n = this.mac.simdi(); this.g.yavas = .35; if (!this.he) { this.sonKon = { x: k.x, y: k.y, z: k.z, t: n, kesin: 1 }; this.bakY = null; this.uyar = n + 1500; } }
  duy(s, u, n) { if (this.he) return; const y = 1 + u * .12, r = this.mac.rast; if (!this.sonKon || n - this.sonKon.t > 900 || s.tip === 'at') this.sonKon = { x: s.x + (r() - .5) * y, y: s.y - 1.4, z: s.z + (r() - .5) * y, t: n, kesin: 0, u }; this.uyar = n + 1200; if (this.p.tk === 'S') this.bildir(s.x, s.z, s.tip === 'adim' ? .16 : .34, n, s.y - 1); }
  bildir(x, z, k, n, y) { const t = this.u.tahta.S.al; if (!t) return; for (const h of this.mac.m.hedef) { const d = Math.hypot((h.k[0] + h.k[2]) / 2 - x, (h.k[1] + h.k[3]) / 2 - z) + Math.max(0, Math.abs(h.k[4] - y) - 2.4) * 9; if (d < 19) { const q = t[h.ad] ||= { k: 0, t: n, s: 0 }; if (n - q.s < AY.ara) continue; q.s = n; q.k = Math.min(4, Math.max(0, q.k - (n - q.t) / 5000) + k); q.t = n; } } }
  /* ---- algı ---- */
  gorur(q, n) { const p = this.p, w = this.mac.w, dx = q.x - p.x, dz = q.z - p.z, u = Math.hypot(dx, dz); if (u > this.z.gor) return false; const a = Math.abs(aci(Math.atan2(-dx, -dz) - this.yaw)); if (a > (n < (this.uyar || 0) ? this.z.aci + .75 : u < 3 ? 1.6 : this.z.aci)) return false; const e = p.y + goz(this.g), k = q.egik ? 1.15 : 1.62; if (!w.gorur(p.x, e, p.z, q.x, q.y + k, q.z) && !w.gorur(p.x, e, p.z, q.x, q.y + k * .6, q.z)) return false; return !this.mac.sisKeser(p.x, e, p.z, q.x, q.y + 1.2, q.z); }
  algila(n) {
    const p = this.p; if (n < this.kor) { this.he = null; return; } let en = null, ep = 1e9; for (const q of this.mac.pl.values()) { if (!q.canli || !this.mac.dusman(p, q)) continue; if (!this.gorur(q, n)) continue; const u = Math.hypot(q.x - p.x, q.z - p.z), a = Math.abs(aci(Math.atan2(-(q.x - p.x), -(q.z - p.z)) - this.yaw)), s = u + a * 9 - (q === this.he ? 6 : 0); if (s < ep) { ep = s; en = q; } }
    if (en) { if (en !== this.he) { const r = this.mac.rast, u = Math.hypot(en.x - p.x, en.z - p.z), taze = n - this.sonG < 1200 && this.sonHe === en.id; this.ilk = n + this.z.tepki * (taze ? .35 : 1) * (p.tk === 'S' ? (this.vardi ? this.z.tut : AY.sav) : 1) * (.75 + r() * .5) * (u > 26 ? 1.25 : 1); const h = this.z.hata * (taze ? 1.2 : 2.6) * (p.tk === 'S' && this.vardi ? this.z.sap : 1), a = r() * 6.28; this.ex = Math.cos(a) * h; this.ey = Math.sin(a) * h * .5; this.nisanK = r() < this.z.kafa; this.seri = 0; } this.he = en; this.sonHe = en.id; this.sonG = n; this.sonKon = { x: en.x, y: en.y, z: en.z, t: n, kesin: 1 }; if (p.tk === 'S') this.bildir(en.x, en.z, .5, n, en.y); }
    else if (this.he) { this.he = null; }
  }
  /* ---- satın alma ---- */
  satinAl() {
    const p = this.p, m = this.mac, r = m.rast, s = k => m.sat(p, k), A = p.tk === 'A', sec = l => l[Math.floor(r() * l.length)], T = A ? (p.para > 4300 && r() < .22 ? 'sirtlan' : 'kurt') : ('pars'); if (!m.mo.para) return; const kz = SILAH[T].fiyat, ucuz = A ? ['ari', 'ari', 'kostebek', 'kunduz', 'akrep'] : ['esek', 'esek', 'kostebek', 'baykus', 'akrep'], pomp = A ? ['kirpi', 'yaban', 'porsuk'] : ['kirpi', 'koc', 'porsuk'];
    if (p.para >= 5750 && r() < .16 && (!p.bir || SILAH[p.bir.s].fiyat < 3000)) { s(r() < .85 ? 'kartal' : 'akbaba') || s('kartal'); s('kask'); }
    else if (p.para >= kz + 650) { if (!p.bir || SILAH[p.bir.s].fiyat < 2500) s(T); p.para >= 1000 ? s('kask') : s('yelek'); }
    else if (p.bir) { s('kask') || s('yelek'); }
    else if (p.para >= 2600 && r() < .6) { s(r() < .55 ? (A ? 'cakal' : 'tilki') : r() < .2 && p.para > 3100 ? 'kirkayak' : sec(ucuz)); s('yelek'); }
    else if (p.para >= 1900 && r() < .5) { s(r() < .72 ? sec(ucuz) : sec(pomp)); s('yelek'); }
    else if (p.para <= 850) { r() < .55 ? s('yelek') : s(sec(['dogan', 'dogan', 'ikiz', A ? 'engerek' : 'saksagan'])); }
    else if (r() < .4) s(sec(['sahin', 'sahin', 'dogan', A ? 'engerek' : 'saksagan', 'tazi']));
    if (p.tk === 'S' && p.para >= 500 && r() < .7) s('kit'); if (p.para >= 700 && r() < .5) s('he'); if (p.para >= 500 && r() < .5) s('flas'); if (p.para >= 900 && r() < .3) s(A ? 'molotof' : 'yangin'); if (p.para >= 600 && r() < .25) s('sis');
  }
  /* ---- karar ---- */
  git(x, y, z, neden, dag) { const n = this.mac.nav, h = this.hedef; if (h && h.neden === neden && Math.hypot(h.x - x, h.z - z) < .8 && this.yol) return; this.hedef = { x, y, z, neden }; const a = n.yakin(this.p.x, this.p.y, this.p.z), b = n.yakin(x, y, z, 6); this.yol = n.yol(a, b, dag ?? this.p.id); this.yi = 0; this.tak = 0; }
  dur() { this.hedef = null; this.yol = null; }
  uzak(q) { return Math.hypot(q.x - this.p.x, q.z - this.p.z) + Math.abs((q.y ?? this.p.y) - this.p.y) * .7; }
  karar(n) {
    const m = this.mac, p = this.p, c = m.c4, r = m.rast; this.kul = false; this.yurusun = false;
    if (this.he && this.bicakli()) return this.git(this.he.x, this.he.y, this.he.z, 'bicak' + Math.floor(n / 400)); if (m.hc) return this.hucum(n);
    if (m.dg) { if (this.sonKon && n - this.sonKon.t < 6000 && !this.he) return this.git(this.sonKon.x, this.sonKon.y, this.sonKon.z, 'av'); if (!this.yol || this.vardi) { const i = Math.floor(r() * m.nav.n); this.git(m.nav.x[i], m.nav.y[i], m.nav.z[i], 'gez' + i); } return; }
    if (this.emir) { const e = this.emir; if (n > e.t || m.faz === 'kurulu' && e.faz !== 'kurulu' || p.c4) this.emir = null; else return this.git(e.x, e.y, e.z, 'emir'); }
    if (p.tk === 'A') {
      if (m.faz === 'kurulu') { const d = this.uzak(c), kal = c.son - n; if (kal < 7500 && d < 24) { const q = m.m.dogA[0]; return this.git(q[0], q[1], q[2], 'kac'); } if (c.d === 'coz') return this.git(c.x, c.y, c.z, 'engelle'); if (!this.kors || this.kors.t !== c.son) { this.kors = this.pusu(c, 5, 13); this.kors.t = c.son; } return this.git(this.kors.x, this.kors.y, this.kors.z, 'koru'); }
      if (c.d === 'yer') { const y = m.hepsi('A', true).filter(q => q.bot).sort((a, b) => Math.hypot(a.x - c.x, a.z - c.z) - Math.hypot(b.x - c.x, b.z - c.z))[0]; if (y === p) return this.git(c.x, c.y, c.z, 'bomba'); }
      const t = this.u.tahta.A, B = m.m.hedef.find(h => h.ad === t.hedef), l = m.m.rota[t.hedef], ro = l[this.rotaNo % l.length], ic = m.bolgede(p);
      if (p.c4) { if (ic && ic.ad === t.hedef || (ic && this.kurYer)) { if (!this.kurYer) this.kurYer = this.bolgeYeri(ic); const d = this.uzak(this.kurYer); if (d < .7 || c.d === 'kur') { this.dur(); if (!this.he || c.d === 'kur' && n - c.bas > 1900) this.kul = true; return; } return this.git(this.kurYer.x, this.kurYer.y, this.kurYer.z, 'kur'); } }
      if (this.rotaI < ro.length) { const q = ro[this.rotaI]; if (Math.hypot(q[0] - p.x, q[2] - p.z) < 2.2 && Math.abs(q[1] - p.y) < 1.5) { this.rotaI++; if (this.rotaI === ro.length - 1 && t.tarz === 'yavas' && !p.c4 && r() < .5) this.bekle = 600 + r() * 1500; if (this.rotaI >= ro.length - 1) this.elDene(n, (B.k[0] + B.k[2]) / 2, B.k[4] + .3, (B.k[1] + B.k[3]) / 2); return this.karar(n); } const kalan = m.son - n; if (kalan < 32000 && p.c4) this.rotaI = ro.length; return this.git(q[0], q[1], q[2], 'rota' + this.rotaI + t.hedef); }
      if (p.c4) { const k = this.bolgeYeri(B); this.kurYer = k; return this.git(k.x, k.y, k.z, 'kur'); }
      if (!this.yer || this.yer.tur !== m.tur || n > this.yerT) { this.yer = this.pusu({ x: (B.k[0] + B.k[2]) / 2, y: B.k[4] + .2, z: (B.k[1] + B.k[3]) / 2 }, 2, 9); this.yer.tur = m.tur; this.yerT = n + 6000 + r() * 6000; } return this.git(this.yer.x, this.yer.y, this.yer.z, 'alan');
    }
    // Savunma
    if (m.faz === 'kurulu') {
      const d = this.uzak(c), y = m.hepsi('S', true).filter(q => q.bot).sort((a, b) => Math.hypot(a.x - c.x, a.z - c.z) - Math.hypot(b.x - c.x, b.z - c.z))[0], sur = (p.kit ? 5 : 10) * 1000, kal = c.son - n; const ins = c.d === 'coz' && m.pl.get(c.kim); if (kal < sur - 300 && !(ins === p) && d < 24 && !(ins)) { const q = m.m.dogS[0]; return this.git(q[0], q[1], q[2], 'kac'); }
      if (y === p && !(ins && ins !== p)) { if (d < 1.15) { this.dur(); if (!this.he || kal < sur + 2500) this.kul = true; return; } return this.git(c.x, c.y, c.z, 'coz'); }
      if (!this.kors || this.kors.t !== c.son) { this.kors = this.pusu(c, 3, 9); this.kors.t = c.son; } return this.git(this.kors.x, this.kors.y, this.kors.z, 'cevre');
    }
    const al = this.u.tahta.S.al || {}, kend = al[this.gorev] && n - al[this.gorev].t < 5000 ? al[this.gorev].k : 0; for (const k in al) if (k !== this.gorev && al[k].k - kend > AY.esik && n - al[k].t < 5000 && !(this.kaydi > n) && r() < .35) { this.gorev = k; this.tutNo = -1; this.kaydi = n + 9000; } const T = m.m.tut[this.gorev] || m.m.tut.A;
    if (this.tutNo < 0 || n > this.tutT) { const dolu = new Set([...this.u.l.values()].filter(b => b !== this && b.gorev === this.gorev && b.p.canli).map(b => b.tutNo)); let i = Math.floor(r() * T.length); for (let q = 0; q < 6 && dolu.has(i); q++) i = Math.floor(r() * T.length); this.tutNo = i; this.tutT = n + 14000 + r() * 16000; } const q = T[this.tutNo % T.length]; this.bakis = [q[3], q[4]]; if (Math.hypot(q[0] - p.x, q[2] - p.z) < 5 && this.yol && m.son - n < 80000) this.yurusun = r() < .5; return this.git(q[0], q[1], q[2], 'tut' + this.gorev + this.tutNo);
  }
  bicakli() { return !this.p.bir && !this.p.iki; }
  // Hücum: kuleye en yakın bot kuleyi alır, ötekiler çevresini tutar
  hucum(n) {
    const m = this.mac, p = this.p, h = m.hc, a = m.T.arena(m), [x, y, z] = a.kule, r = m.rast, d = this.uzak({ x, y, z }), bizim = m.hepsi(p.tk, true), en = bizim.filter(q => q.bot).sort((q, w) => Math.hypot(q.x - x, q.z - z) - Math.hypot(w.x - x, w.z - z))[0], ins = bizim.some(q => !q.bot && Math.hypot(q.x - x, q.z - z) < 3); this.bakis = p.tk === 'A' ? [a.k[2], z + (r() - .5) * 14] : [a.k[0], z + (r() - .5) * 14];
    if (h.kule !== p.tk && en === p && !(ins && h.say !== p.tk)) { if (d < 1.9 && Math.abs(y - p.y) < 1) { this.dur(); if (!this.he || h.say === p.tk || h.al?.kim === p.id) this.kul = true; return; } if (this.bekle > 0 && m.son - n > 22000) return this.git(x, y, z, 'yaklas'); return this.git(x + (p.tk === 'A' ? -1.1 : 1.1), y, z, 'kule'); }
    if (!this.yer || this.yer.tur !== m.tur || n > this.yerT) { this.yer = this.pusu({ x: x + (p.tk === 'A' ? -1 : 1) * (h.kule === p.tk ? 2 : 4), y, z }, 1.5, 7); this.yer.tur = m.tur; this.yerT = n + 5000 + r() * 6000; } return this.git(this.yer.x, this.yer.y, this.yer.z, 'cevre' + Math.floor(this.yer.x * 9 + this.yer.z));
  }
  bolgeYeri(h) { const n = this.mac.nav, r = this.mac.rast; for (let i = 0; i < 60; i++) { const x = h.k[0] + 1 + r() * (h.k[2] - h.k[0] - 2), z = h.k[1] + 1 + r() * (h.k[3] - h.k[1] - 2), j = n.yakin(x, h.k[4] + .3, z, 2); if (j >= 0 && Math.abs(n.y[j] - h.k[4] - .2) < .5 && n.x[j] > h.k[0] + .4 && n.x[j] < h.k[2] - .4 && n.z[j] > h.k[1] + .4 && n.z[j] < h.k[3] - .4) return { x: n.x[j], y: n.y[j], z: n.z[j] }; } return { x: (h.k[0] + h.k[2]) / 2, y: h.k[4] + .2, z: (h.k[1] + h.k[3]) / 2 }; }
  pusu(c, a, b) { const n = this.mac.nav, r = this.mac.rast, w = this.mac.w; let en = null, ep = -1; for (let i = 0; i < 40; i++) { const t = r() * 6.28, u = a + r() * (b - a), j = n.yakin(c.x + Math.cos(t) * u, c.y, c.z + Math.sin(t) * u, 2); if (j < 0 || Math.abs(n.y[j] - c.y) > 3.2) continue; let k = 0; for (let q = 0; q < 8; q++) if (n.k[j * 8 + q] < 0) k++; const g = w.gorur(n.x[j], n.y[j] + 1.5, n.z[j], c.x, c.y + .6, c.z) ? 3 : 0, s = g + Math.min(k, 3) + r() * 1.5; if (s > ep) { ep = s; en = { x: n.x[j], y: n.y[j], z: n.z[j] }; } } return en || { x: c.x, y: c.y, z: c.z }; }
  elDene(n, x, y, z) { const p = this.p, u = Math.hypot(x - p.x, z - p.z); if (n < this.elT || u < 7 || u > 26) return false; const tip = ['flas', 'molotof', 'yangin', 'he'].find(t => p.el[t] && this.mac.rast() < .8); if (!tip) return false; this.elH = { tip, x, y, z, t: n + 500 }; this.elT = n + 5000; return true; }
  elAt_(n) { const h = this.elH, p = this.p, e = p.y + goz(this.g), d = Math.hypot(h.x - p.x, h.z - p.z), dy = h.y - e, v = EL_HIZ, k = v ** 4 - EL_G * (EL_G * d * d + 2 * dy * v * v); if (k < 0) { this.elH = null; return; } const a = Math.atan((v * v - Math.sqrt(k)) / (EL_G * d)), pt = (a - .1728) / (a > .1728 ? .89 : 1.11); this.istY = Math.atan2(-(h.x - p.x), -(h.z - p.z)); this.istP = pt; if (n >= h.t && Math.abs(aci(this.istY - this.yaw)) < .06) { const q = elAt([p.x, e, p.z], this.istY, pt, [this.g.vx, 0, this.g.vz], false); if (this.mac.w.isin(p.x, e, p.z, q.v[0] / v, q.v[1] / v, q.v[2] / v, 2.5).t > .98) this.mac.firlat(p, { tip: h.tip, o: q.o, v: q.v }); this.elH = null; this.cekBit = n + 500; } else if (n > h.t + 1500) this.elH = null; }
  /* ---- silah ---- */
  silahSec(n, u) { const p = this.p, b = p.bir, i = p.iki; let s = b && (b.m > 0 || b.y > 0) ? b : i; if (b && !b.m && this.he && u < 16 && i && i.m > 0) s = i; if (!s) return null; if (this.silS !== s.s) { this.silS = s.s; this.cekBit = n + SILAH[s.s].cek * 1000; this.dolBit = 0; this.isi = 0; this.atS = 0; } p.sil = s.s; return s; }
  atesEt(n, dt) {
    const p = this.p, m = this.mac, h = this.he, u = h ? this.uzak(h) : 99, e = this.silahSec(n, u); if (!e) { p.sil = 'bicak'; if (h && u < 1.75 && n > this.ates && Math.abs(aci(this.hy - this.yaw)) < .5) { this.ates = n + 520 + m.rast() * 200; m.mesaj(p.id, { t: 'bic', g: 0, h: h.id }); } return; } const s = SILAH[e.s]; this.isi = Math.max(0, this.isi - dt * s.sap[4] * 6 / Math.max(.2, s.top)); if (n - this.ates > 350) this.atS = Math.max(0, this.atS - dt * 22);
    if (this.dolBit) { if (n >= this.dolBit) { e.m = s.tekTek ? e.m + 1 : s.sar; e.y--; if (s.tekTek && e.m < s.sar && e.y > 0 && !this.he) this.dolBit = n + s.dol * 1000; else this.dolBit = 0; } else if (!(s.tekTek && this.he && e.m > 0)) return; else this.dolBit = 0; }
    if (e.m <= 0 || (!h && e.m < s.sar * (s.tekTek ? .75 : .3) && n - this.sonG > 1800)) { if (e.y > 0) this.dolBit = n + s.dol * 1000; return; }
    this.durb = s.durbun && h && u > 7 ? 1 : 0; if (!h || n < this.ilk || n < this.cekBit || m.faz === 'don') return; const by = Math.abs(aci(this.hy - this.yaw)), bp = Math.abs(this.hp - this.pitch), tol = Math.atan(.42 * this.z.tol / Math.max(1, u)) + .008; if (by > tol || bp > tol * 1.3) return;
    if (s.durbun && Math.hypot(this.g.vx, this.g.vz) > 1.2) return; if (n < this.ates || n < this.sbek) return;
    const r = m.rast, hizO = Math.hypot(this.g.vx, this.g.vz) / (s.hiz * U), sp = sapma(s, this.g, hizO, this.durb, this.isi) + (u > 20 ? .002 : 0), d = s.desen ? s.desen[Math.min(s.desen.length - 1, Math.floor(this.atS))] : [0, 0], kt = 1 - Math.min(.92, .45 + this.z.kon * .08), D = Math.PI / 180;
    const hs = [...m.pl.values()].filter(q => q.canli && m.dusman(p, q)), t = tetik(m.w, hs, [p.x, p.y + goz(this.g), p.z], this.yaw - d[0] * D * kt, this.pitch + d[1] * D * kt, s, sp, r); m.atis(p, { t: 'at', s: e.s, ...t }); this.isi += s.sap[4]; this.atS++;
    const ar = 60000 / s.rpm; this.ates = n + ar * (s.oto ? 1 : (1.15 + r() * .5) * (.6 + this.z.ara * .4)) + (!s.oto && u > 14 ? 90 * this.z.ara : 0); if (s.oto) { if (this.seri <= 0) this.seri = u < 8 ? 9 + r() * 10 : u < 18 ? 4 + r() * 5 : 2 + r() * 3; if (--this.seri <= 0) this.sbek = n + (170 + r() * (u > 18 ? 420 : 220)) * this.z.ara; }
  }
  /* ---- ana adım ---- */
  tik(n, dt) {
    const p = this.p, m = this.mac, g = this.g, r = m.rast; if (!p.canli) return;
    if (m.faz === 'don' || m.faz === 'bekle') { if (this.satT && n > this.satT) { this.satT = 0; this.satinAl(); } this.yaz(false); return; }
    if (this.satT) { this.satT = 0; this.satinAl(); }
    if (n > this.algT) { this.algT = n + 90 + r() * 40; this.algila(n); } if (n > this.karT) { this.karT = n + 260 + r() * 120; this.karar(n); }
    if (this.bekle > 0) this.bekle -= dt * 1000; const h = this.he, u = h ? this.uzak(h) : 0;
    // nişan
    let iy = null, ip = 0; const ey = p.y + goz(g);
    if (h) { if (n > this.teT) { this.teT = n + 260 + r() * 300; const q = this.z.hata, a = r() * 6.28; this.tex = Math.cos(a) * q * r(); this.tey = Math.sin(a) * q * r() * .6; } const k = Math.min(1, dt * this.z.kon); this.ex += (this.tex - this.ex) * k; this.ey += (this.tey - this.ey) * k; const hy = h.y + (h.egik ? (this.nisanK ? 1.17 : .8) : (this.nisanK ? 1.64 : 1.12)); this.hy = Math.atan2(-(h.x - p.x), -(h.z - p.z)); this.hp = Math.atan2(hy - ey, Math.max(.3, Math.hypot(h.x - p.x, h.z - p.z))); const f = Math.PI / 180 * Math.min(1, 9 / Math.max(3, u) + .25); iy = this.hy + this.ex * f; ip = this.hp + this.ey * f; }
    else if (this.elH) { this.elAt_(n); iy = this.istY; ip = this.istP; }
    else if (this.sonKon && n - this.sonKon.t < (this.sonKon.kesin ? 3200 : 1800)) { iy = Math.atan2(-(this.sonKon.x - p.x), -(this.sonKon.z - p.z)); ip = Math.atan2(this.sonKon.y + 1.3 - ey, Math.max(2, this.uzak(this.sonKon))); if (this.sonKon.kesin && n - this.sonKon.t > 500 && n - this.sonKon.t < 900 && r() < dt * 1.2) this.elDene(n, this.sonKon.x, this.sonKon.y, this.sonKon.z); }
    else if (this.yol && !this.vardi) { const N = m.nav, i = this.yol[Math.min(this.yol.length - 1, this.yi + 7)], dx = N.x[i] - p.x, dz = N.z[i] - p.z; if (dx * dx + dz * dz > .7) { iy = Math.atan2(-dx, -dz); ip = Math.atan2(N.y[i] + 1.5 - ey, Math.hypot(dx, dz)) * .6; } }
    else { if (n > this.bakT) { this.bakT = n + 1300 + r() * 2200; const b = m.faz === 'kurulu' ? [m.c4.x, m.c4.z] : this.bakis && (p.tk === 'S' || m.hc) ? this.bakis : [p.x + r() * 20 - 10, p.z + r() * 20 - 10]; this.bakY = Math.atan2(-(b[0] - p.x), -(b[1] - p.z)) + (r() - .5) * (p.tk === 'S' ? .5 : 1.6); } iy = this.bakY; ip = 0; }
    if (n < this.kor) { iy = this.yaw + Math.sin(n / 170) * .4; }
    if (iy !== null) { const dy = aci(iy - this.yaw), dp = ip - this.pitch, mx = this.z.don * Math.PI / 180 * dt, k = Math.min(1, dt * (h ? 11 : 6)); this.yaw = aci(this.yaw + Math.max(-mx, Math.min(mx, dy * k + Math.sign(dy) * Math.min(Math.abs(dy), .004)))); this.pitch += Math.max(-mx, Math.min(mx, dp * k)); this.pitch = Math.max(-1.4, Math.min(1.4, this.pitch)); }
    this.atesEt(n, dt);
    // hareket isteği (dünya ekseninde)
    let wx = 0, wz = 0, zip = false, com = false, yuru = false; const sil = SILAH[p.sil] || SILAH.bicak;
    if (h && this.bicakli()) { const y = u > 1.2 && this.yuru(n, dt); if (y) [wx, wz, zip] = y; else if (u > 1) { wx = h.x - p.x; wz = h.z - p.z; } }
    else if (h && n > this.ilk - 250 && !this.kul) {
      const uzakT = sil.tur === 'tufek' || sil.tur === 'nisanci'; if (n > this.yanT) { this.yanT = n + 280 + r() * 620; const dur = uzakT && u > 9; this.yan = dur && r() < .62 ? 0 : r() < .5 ? -1 : 1; this.comel = u > 9 && r() < .22 ? n + 700 : 0; }
      const atiyor = sil.oto || uzakT ? n - this.ates < 60 && u > 7 : false; const sx = Math.cos(this.yaw), sz = -Math.sin(this.yaw); if (!atiyor || sil.tur === 'smg') { wx = sx * this.yan; wz = sz * this.yan; } if (sil.tur === 'pompali' && u > 5) { wx -= Math.sin(this.yaw); wz -= Math.cos(this.yaw); } com = n < this.comel;
      if (wx || wz) { const L = Math.hypot(wx, wz), t = m.w.tara(p.x + wx / L * .7, p.y + .6, p.z + wz / L * .7, p.x + wx / L * .7, p.y - 1.1, p.z + wz / L * .7, .1, .1, .1, true); if (t.t >= 1) { wx = wz = 0; this.yan *= -1; } }
    } else if (this.kul) { com = true; } else if (this.bekle <= 0 && !this.elH) { const y = this.yuru(n, dt); if (y) { [wx, wz, zip] = y; yuru = this.yurusun; com = y[3]; } }
    const hv = Math.hypot(wx, wz); if (hv > 1) { wx /= hv; wz /= hv; } const fx = -Math.sin(this.yaw), fz = -Math.cos(this.yaw), gi = { ileri: wx * fx + wz * fz, yan: wx * -fz + wz * fx, zipla: zip, comel: com, yuru, yaw: this.yaw, azami: sil.hiz * U * (this.durb && sil.hizD ? sil.hizD / sil.hiz : 1) };
    for (let i = 0; i < 2; i++) { hareket(m.w, g, gi, dt / 2); if (g.dusus) { m.mesaj(p.id, { t: 'dus', h: g.dusus }); g.dusus = 0; if (!p.canli) return; } } this.ayir(dt); this.yaz(true);
  }
  yaz() { const p = this.p, g = this.g; p.vx = g.vx; p.vz = g.vz; p.x = g.x; p.y = g.y; p.z = g.z; p.yaw = this.yaw; p.pitch = this.pitch; p.egik = g.egik; p.yerde = g.yer; p.kul = !!this.kul; p.bay = 1 | (g.egik ? 2 : 0) | (g.yer ? 4 : 0) | (this.durb ? 16 : 0) | (this.dolBit ? 32 : 0) | (this.kul ? 64 : 0); }
  ayir(dt) { const p = this.p, g = this.g; for (const q of this.mac.pl.values()) { if (q === p || !q.canli) continue; const dx = g.x - q.x, dz = g.z - q.z, d = Math.hypot(dx, dz); if (d < .72 && d > .001 && Math.abs(q.y - g.y) < 1.5) { const k = Math.min(.72 - d, dt * 2.2), o = this.mac.w.tara(g.x, g.y + boy(g) / 2 + .02, g.z, g.x + dx / d * k, g.y + boy(g) / 2 + .02, g.z + dz / d * k, R, boy(g) / 2, R, true); if (!o.ic) { g.x += dx / d * k * o.t; g.z += dz / d * k * o.t; } } } }
  yuru(n, dt) {
    const N = this.mac.nav, Y = this.yol, g = this.g, w = this.mac.w; this.vardi = false; if (!Y) { this.vardi = true; return null; } let i = this.yi;
    for (let j = Math.min(Y.length - 1, i + 7); j >= i; j--) if (Math.hypot(N.x[Y[j]] - g.x, N.z[Y[j]] - g.z) < .48 && Math.abs(N.y[Y[j]] - g.y) < .6) { i = Math.min(Y.length - 1, j + 1); break; } this.yi = i; if (i >= Y.length - 1 && Math.hypot(N.x[Y[i]] - g.x, N.z[Y[i]] - g.z) < .5) { this.vardi = true; return null; }
    const tur = (a, b) => { for (let c = 0; c < 8; c++) if (N.k[a * 8 + c] === b) return N.tur[a * 8 + c]; return 0; }; let h = i, zip = false, com = false;
    if (i > 0 && tur(Y[i - 1], Y[i]) === 1 && N.y[Y[i]] - g.y > .3) { const u = Math.hypot(N.x[Y[i]] - g.x, N.z[Y[i]] - g.z); zip = g.yer && u < 1.05; com = !g.yer; }
    else for (let k = Math.min(Y.length - 1, i + 5); k > i; k--) { let ok = Math.abs(N.y[Y[k]] - g.y) < .35; for (let q = Math.max(1, i); q <= k && ok; q++) if (tur(Y[q - 1], Y[q])) ok = false; if (!ok) continue; const X = N.x[Y[k]], Z = N.z[Y[k]], hh = boy(g) / 2, t = w.tara(g.x, g.y + hh + .3, g.z, X, N.y[Y[k]] + hh + .3, Z, R + .02, hh - .15, R + .02, true); if (t.t < 1 || t.ic) continue; const o = w.tara((g.x + X) / 2, g.y + .5, (g.z + Z) / 2, (g.x + X) / 2, g.y - .6, (g.z + Z) / 2, .1, .1, .1, true); if (o.t >= 1) continue; h = k; break; }
    let dx = N.x[Y[h]] - g.x, dz = N.z[Y[h]] - g.z; const L = Math.hypot(dx, dz) || 1; dx /= L; dz /= L;
    if (n > this.takT) { const d = Math.hypot(g.x - this.takX, g.z - this.takZ); this.takX = g.x; this.takZ = g.z; this.takT = n + 450; if (d < .22) this.tak++; else this.tak = Math.max(0, this.tak - 1); if (this.tak === 4) { const q = this.hedef; this.hedef = null; if (q) this.git(q.x, q.y, q.z, q.neden, this.p.id + Math.floor(n) % 97); } if (this.tak > 7) { this.tak = 0; this.kacY = n + 500; this.kacA = this.mac.rast() * 6.28; } }
    if (this.tak >= 2 && g.yer && !zip) zip = this.mac.rast() < dt * 5; if (n < (this.kacY || 0)) { dx = Math.cos(this.kacA); dz = Math.sin(this.kacA); } return [dx, dz, zip, com];
  }
}
