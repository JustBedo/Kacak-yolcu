// Oda sahibinin tarafı: lobi, oyuncu listesi, maç ve botlar.
import { Kurucu, sayac } from './ag.js';
import { Mac } from './kural.js';
import { Botlar } from './bot.js';
import { Dunya } from './world.js';
import { Nav } from './nav.js';
import { haritaUygula, navDuzelt, dogrula } from './duzen.js';
import { BOTAD, BOTAD_ILK, SURUM, KAP, BICAK, KAPLI, kozDuz } from './ayar.js';
import { durumOku, kareYaz } from './paket.js';
export const EN_COK = 10;
const temiz = s => String(s || '').replace(/[\u0000-\u001f\u007f<>]/g, '').trim().slice(0, 16) || 'Oyuncu';
export class Sunucu {
  // o: {kod, ad, tok, ayar, yerel(msg), yerelIkili(u8), agli, haritaVer(ad)->{m,nav}, agDurum}
  constructor(o) {
    Object.assign(this, o); this.k = new Map(); this.no = 1; this.durum = 'lobi'; this.eski = new Map(); this.mac = null; this.bot = null; this.son = performance.now(); this.kareT = 0; this.sonLobi = 0;
    this.ben = this.yeni(o.ad, o.tok, null); if (o.agli) this.ag = new Kurucu(o.kod, { ad: b => this.kabul(b), katil: (b, v) => this.katil(b, v), ayril: (b, y) => this.ayril(b, y), mesaj: (b, m) => { if (b.oy) this.mesaj(b.oy.id, m); }, ikili: (b, u) => this.ikili(b, u), mod: () => this.lobi(), durum: () => o.agDurum?.(this.ag?.posta?.acik() || 0) });
    // Sekme arkada kalsa da oyun yürüsün diye sayaç ayrı iş parçacığında
    this.dur = sayac(0, () => this.tik());
  }
  yeni(ad, tok, bag) { const id = this.no++ % 250 || this.no++; ad = temiz(ad); let a = ad, i = 2; while ([...this.k.values()].some(q => q.ad.toLocaleLowerCase('tr') === a.toLocaleLowerCase('tr'))) a = ad.slice(0, 13) + ' ' + i++; const e = this.eski.get(tok), n = t => [...this.k.values()].filter(q => q.tk === t).length; const oy = { id, ad: a, tok, bag, tk: e?.tk || (n('A') <= n('S') ? 'A' : 'S'), hazir: false, ping: 0 }; this.k.set(id, oy); return oy; }
  kabul(b) { if (b.sur !== SURUM) return 'surum:' + SURUM; if ([...this.k.values()].filter(q => q.tok !== b.tok).length >= EN_COK) return 'dolu'; return null; }
  katil(bag, b) { for (const q of [...this.k.values()]) if (q.tok === b.tok && q.bag) { this.ayril(q.bag, true); } const oy = this.yeni(b.ad, b.tok, bag); bag.oy = oy; this.ver(oy.id, { t: 'hos', id: oy.id }); this.lobi(); this.yaz(`${oy.ad} katıldı`); if (this.durum === 'mac') this.ver(oy.id, this.yukleMesaji()); }
  ayril(bag, yeniden) { const oy = bag.oy; if (!oy || !this.k.has(oy.id)) return; bag.oy = null; const p = this.mac?.pl.get(oy.id); this.eski.set(oy.tok, { tk: p?.tk || oy.tk, k: p?.k || 0, a: p?.a || 0, d: p?.d || 0, para: p?.para, puan: p?.puan || 0, mac: this.mac }); this.k.delete(oy.id); if (this.mac) { this.mac.cikar(oy.id); this.botDenge(); } if (!yeniden) this.yaz(`${oy.ad} ayrıldı`); this.lobi(); }
  /* ---- mesajlaşma ---- */
  ver(id, m) { const oy = this.k.get(id); if (!oy) return; if (oy.bag) oy.bag.gonder(m); else queueMicrotask(() => this.yerel(m)); }
  hepsi(m) { for (const oy of this.k.values()) this.ver(oy.id, m); }
  yaz(x) { this.hepsi({ t: 'yazi', x }); }
  lobi() { this.sonLobi = performance.now(); const m = this.mac; this.hepsi({ t: 'lobi', kod: this.kod, d: this.durum, ayar: this.ayar, sahip: this.ben.id, k: [...this.k.values()].map(q => ({ id: q.id, ad: q.ad, tk: m?.pl.get(q.id)?.tk || q.tk, mik: q.mik ? 1 : 0, ping: Math.round(q.bag?.rtt || 0), mod: q.bag ? q.bag.mod : 'sahip', h: q.hazir ? 1 : 0 })) }); }
  ikili(b, u) { if (u[0] === 252) { this.ag.at(b.uz); return; } if (u[0] !== 2 || !b.oy || !this.mac) return; const s = durumOku(u); if (b.sira !== undefined && ((s.sira - b.sira) & 65535) > 32768) return; b.sira = s.sira; this.mac.konum(b.oy.id, s); }
  yerelDurum(u) { if (this.mac) this.mac.konum(this.ben.id, durumOku(u)); }
  mesaj(id, m) {
    const oy = this.k.get(id); if (!oy) return; const sahip = oy === this.ben;
    switch (m.t) {
      case 'tk': if (!['A', 'S'].includes(m.tk) || m.tk === oy.tk && !this.mac) return; if (this.mac) return this.takimDegis(oy, m.tk); oy.tk = m.tk; return this.lobi();
      case 'ad': oy.ad = temiz(m.ad); return this.lobi(); case 'sohbet': { const x = String(m.x || '').slice(0, 120).trim(), n = performance.now(); if (!x || n - (oy.sohT || 0) < 500) return; oy.sohT = n; return this.hepsi({ t: 'sohbet', i: id, ad: oy.ad, tk: this.mac?.pl.get(id)?.tk || oy.tk, x }); }
      case 'ayar': if (sahip && this.durum === 'lobi') { Object.assign(this.ayar, m.a); this.lobi(); } else if (sahip && this.ayar.bot && m.a?.bot > 0) { this.ayar.bot = m.a.bot; this.bot?.zorluk(m.a.bot); this.lobi(); } return; case 'basla': if (sahip) this.basla(); return; case 'lobiye': if (sahip) this.lobiyeDon(); return; case 'at': if (m.kisi) { if (sahip) { const q = this.k.get(m.kisi); if (q?.bag) { q.bag.gonder({ t: 'atildin' }); const u = q.bag.uz; setTimeout(() => this.ag?.at(u), 300); } } return; } break;
      case 'hazir': if (m.kz) oy.kz = kozDuz(m.kz); return this.hazir(oy); case 'koz': { oy.kz = kozDuz(m.kz); const p = this.mac?.pl.get(id); if (p) { p.kz = oy.kz; this.mac.kirli = true; } return; }
      // sesli sohbet: mikrofon durumu, konuşma işareti ve iki oyuncu arasındaki tanışma mesajı
      case 'mik': oy.mik = !!m.v; return this.lobi(); case 'kon': for (const q of this.k.values()) if (q !== oy && this.duyar(oy, q)) this.ver(q.id, { t: 'kon', i: id, v: m.v ? 1 : 0 }); return; case 'sesl': if (this.k.has(m.k) && m.k !== id) this.ver(m.k, { t: 'sesl', i: id, m: m.m }); return;
    } this.mac?.mesaj(id, m);
  }
  duyar(a, b) { const M = this.mac; if (this.ayar.ses !== 'takim' || !M || M.dm || M.faz === 'bitti' || M.faz === 'bekle') return true; return M.pl.get(a.id)?.tk === M.pl.get(b.id)?.tk; }
  /* ---- maç ---- */
  yeterli() { const n = this.k.size; return n >= 2 || this.ayar.bot > 0; }
  yukleMesaji() { return { t: 'yukle', harita: this.ayar.harita, mod: this.ayar.mod, ...(this.dz ? { dz: this.dz } : {}) }; }
  async basla() { if (!this.yeterli() || this.durum === 'mac') return; this.durum = 'mac'; for (const q of this.k.values()) q.hazir = false; this.eski.clear(); this.lobi(); let h; try { h = await this.haritaVer(this.ayar.harita); } catch (e) { if (this.durum === 'mac') { this.durum = 'lobi'; this.lobi(); this.yaz('Harita indirilemedi, yeniden dene'); } return; } if (this.durum !== 'mac') return; this.dz = this.ayar.dz ? dogrula(this.duzenVer?.(this.ayar.harita), h.m) : null; this.hepsi(this.yukleMesaji()); const hm = haritaUygula(h.m, this.dz), w = new Dunya(hm.carp), nav = this.dz ? navDuzelt(h.nav, h.m, this.dz) : new Nav(h.nav); this.mac = new Mac({ harita: hm, dunya: w, nav, ayar: { mod: this.ayar.mod, hedef: this.ayar.hedef, uz: this.ayar.uz ?? 1 }, simdi: () => performance.now(), gonder: (id, m) => id ? this.ver(id, m) : this.hepsiMac(m) }); this.mac.yarida = () => { for (const e of this.eski.values()) if (e.mac === this.mac) e.tk = e.tk === 'A' ? 'S' : 'A'; }; this.bot = new Botlar(this.mac, this.ayar.bot || 2); this.basT = performance.now() + 14000; this.basladi = false; for (const q of this.k.values()) if (q.hazir) this.macaEkle(q); }
  hepsiMac(m) { for (const q of this.k.values()) if (q.hazir) this.ver(q.id, m); }
  hazir(oy) { if (this.durum !== 'mac') return; oy.hazir = true; this.hepsi({ t: 'bekle', n: [...this.k.values()].filter(q => q.hazir).length, m: this.k.size }); if (this.mac) this.macaEkle(oy); }
  macaEkle(oy) { const M = this.mac; if (M.pl.has(oy.id)) return; let tk = oy.tk; if (this.basladi) { const e = this.eski.get(oy.tok), a = [...M.pl.values()].filter(p => p.tk === 'A' && !p.bot).length, s = [...M.pl.values()].filter(p => p.tk === 'S' && !p.bot).length; tk = e?.mac === M ? e.tk : a === s ? tk : a < s ? 'A' : 'S'; } const p = M.ekle(oy.id, oy.ad, tk, 0, oy.kz), e = this.eski.get(oy.tok); if (e?.mac === M) { p.k = e.k; p.a = e.a; p.d = e.d; p.puan = e.puan; if (e.para !== undefined) p.para = e.para; } if (this.basladi) { this.botDenge(); M.tamDurum(oy.id); } }
  botEkle(tk) { const M = this.mac, kul = new Set([...M.pl.values()].map(p => p.ad)), bos = l => l.map(a => 'BOT ' + a).filter(a => !kul.has(a)), ilk = bos(BOTAD.slice(0, BOTAD_ILK)), ad = ilk.length ? ilk : bos(BOTAD); let id = 200; while (M.pl.has(id)) id++; const kz = { b: '', k: {} }; if (Math.random() < .55) { const b = Object.keys(BICAK); if (Math.random() < .5) kz.b = b[Math.floor(Math.random() * b.length)]; for (const s of KAPLI) if (Math.random() < .3) kz.k[s] = 1 + Math.floor(Math.random() * (KAP.length - 1)); } const p = M.ekle(id, ad[Math.floor(Math.random() * ad.length)] || 'BOT', tk, 1, kz); this.bot.ekle(p); if (p.canli) p.dogdu(); }
  botSil(tk) { const M = this.mac, p = [...M.pl.values()].filter(q => q.bot && q.tk === tk).sort((a, b) => a.canli - b.canli)[0]; if (!p) return false; this.bot.cikar(p.id); M.cikar(p.id); return true; }
  botDenge() { if (!this.mac) return; const M = this.mac, say = (t, b) => [...M.pl.values()].filter(p => p.tk === t && (b === undefined || !!p.bot === b)).length; if (!this.ayar.bot) { for (const t of ['A', 'S']) while (this.botSil(t)); return; } for (const t of ['A', 'S']) { const ist = Math.max(0, this.ayar.boy - say(t, false)); while (say(t, true) > ist) if (!this.botSil(t)) break; while (say(t, true) < ist && M.pl.size < 20) this.botEkle(t); } }
  takimDegis(oy, tk) { const M = this.mac, p = M.pl.get(oy.id); if (!p || p.tk === tk) return; if (M.dm) return; const n = t => [...M.pl.values()].filter(q => q.tk === t && !q.bot).length; if (!this.ayar.bot && n(tk) > n(p.tk) - 1) return this.ver(oy.id, { t: 'yazi', x: 'O takım zaten kalabalık' }); if (p.canli) M.oldur(p, null, 'dus', {}); p.tk = tk; oy.tk = tk; M.renkVer(p); M.bosalt(p); p.para = Math.min(p.para, 800 + (M.tur > 1 ? 1000 : 0)); M.kirli = true; this.yaz(`${oy.ad} takım değiştirdi`); this.botDenge(); M.denetle(); this.lobi(); }
  lobiyeDon() { this.durum = 'lobi'; this.mac = null; this.bot = null; this.basladi = false; for (const q of this.k.values()) q.hazir = false; this.hepsi({ t: 'lobiye' }); this.lobi(); }
  yenidenBasla() { if (this.mac) { this.botDenge(); this.mac.basla(); } }
  tik() {
    const n = performance.now(), dt = Math.min(.25, (n - this.son) / 1000); if (dt < 1 / 34) return; this.son = n; if (n - this.sonLobi > 3000) this.lobi(); const M = this.mac; if (!M) return;
    if (!this.basladi) { const h = [...this.k.values()]; if (h.length && (h.every(q => q.hazir) || (n > this.basT && this.ben.hazir))) { this.basladi = true; this.botDenge(); M.basla(); this.lobi(); } else return; }
    for (const q of this.k.values()) { const p = M.pl.get(q.id); if (p) p.ping = Math.round(q.bag?.rtt || 0); } let k = dt; while (k > 0) { const a = Math.min(k, 1 / 20); M.tik(a); this.bot.tik(a); k -= a; }
    const u = kareYaz(n, [...M.pl.values()]); this.kareT++; for (const q of this.k.values()) { if (!q.hazir) continue; if (!q.bag) this.yerelIkili(u); else if (q.bag.dog || this.kareT % 3 === 0) q.bag.hizli(u.slice()); }
  }
  kapat() { this.dur(); this.ag?.kapat(); this.mac = null; }
}
