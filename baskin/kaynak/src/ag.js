// Ağ: oyuncular birbirine doğrudan bağlanır (WebRTC). Tanışma mesajları ve gerekirse oyun verisi herkese açık
// ücretsiz sunuculardan, oda koduyla şifrelenmiş olarak geçer.
const te = new TextEncoder(), td = new TextDecoder();
export const rid = n => { const a = new Uint32Array(n); crypto.getRandomValues(a); return Array.from(a, v => 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'[v % 31]).join(''); };
const AYAR = globalThis.BASKIN_AG || {};
const SUNUCU = AYAR.mqtt || [['wss://broker.emqx.io:8084/mqtt'], ['wss://broker.hivemq.com:8884/mqtt'], ['wss://public.cloud.shiftr.io/mqtt', 'public', 'public'], ['wss://test.mosquitto.org:8081/mqtt']];
const PEER = AYAR.peer === undefined ? 'wss://0.peerjs.com/peerjs?key=peerjs' : AYAR.peer;
export const ICE = AYAR.ice || [{ urls: ['stun:stun.l.google.com:19302', 'stun:stun.cloudflare.com:3478'] }, { urls: ['turn:eu-0.turn.peerjs.com:3478', 'turn:us-0.turn.peerjs.com:3478'], username: 'peerjs', credential: 'peerjsp' }];
const simdi = () => performance.now();
/* Ortak sayaç: tarayıcılar arkadaki sekmede setInterval'ı kısar, ayrı iş parçacığındakini kısmaz */
const say = { l: new Set(), w: null };
export function sayac(ms, f) {
  const k = { ms, f, s: simdi() }; say.l.add(k);
  if (!say.w) { const tik = () => { const n = simdi(); for (const q of [...say.l]) if (n - q.s >= q.ms - 4) { q.s = n; try { q.f(); } catch (e) { console.error(e); } } }; try { const w = new Worker(URL.createObjectURL(new Blob(['setInterval(()=>postMessage(0),1000/60)'], { type: 'text/javascript' }))); w.onmessage = tik; say.w = () => w.terminate(); } catch (e) { const i = setInterval(tik, 16); say.w = () => clearInterval(i); } }
  return () => { say.l.delete(k); if (!say.l.size && say.w) { say.w(); say.w = null; } };
}

/* ---- Küçük MQTT 3.1.1 istemcisi (QoS 0) ---- */
class Hat {
  constructor([url, kul, sif], konu, onmsg, onst) { Object.assign(this, { url, kul, sif, konu, onmsg, onst, ok: false, w: 1000, bitti: false }); this.bag(); }
  str(s) { const b = te.encode(s); return [b.length >> 8, b.length & 255, ...b]; }
  pkt(h, b) { let n = b.length; const l = []; do { const d = n % 128; n = n >> 7; l.push(n ? d | 128 : d); } while (n); const r = new Uint8Array(1 + l.length + b.length); r[0] = h; r.set(l, 1); r.set(b, 1 + l.length); return r; }
  bag() {
    if (this.bitti) return; clearTimeout(this.rt); this.pt?.(); this.buf = new Uint8Array(0); let ws; try { ws = this.ws = new WebSocket(this.url, 'mqtt'); } catch (e) { return this.tekrar(); } ws.binaryType = 'arraybuffer';
    const zam = setTimeout(() => { if (!this.ok && ws === this.ws) this.koptu(ws); }, 9000);
    ws.onopen = () => ws.send(this.pkt(0x10, [...this.str('MQTT'), 4, 2 | (this.kul ? 0xC0 : 0), 0, 30, ...this.str('bskn' + rid(14)), ...(this.kul ? [...this.str(this.kul), ...this.str(this.sif)] : [])]));
    ws.onmessage = e => { if (ws !== this.ws) return; this.last = Date.now(); const a = new Uint8Array(e.data), b = new Uint8Array(this.buf.length + a.length); b.set(this.buf); b.set(a, this.buf.length); this.buf = b; this.oku(); }; ws.onclose = () => { clearTimeout(zam); this.koptu(ws); }; ws.onerror = () => { };
  }
  koptu(ws) { if (ws !== this.ws) return; this.ws = null; const e = this.ok; this.ok = false; this.pt?.(); try { ws.close(); } catch (e) { } if (e) this.onst(false); this.tekrar(); }
  tekrar() { if (this.bitti) return; clearTimeout(this.rt); this.rt = setTimeout(() => this.bag(), this.w); this.w = Math.min(this.w * 1.8, 20000); }
  oku() {
    for (;;) {
      const b = this.buf; let n = 0, m = 1, i = 1; for (;;) { if (i >= b.length) return; const d = b[i++]; n += (d & 127) * m; m *= 128; if (!(d & 128)) break; if (i > 4) return this.koptu(this.ws); } if (b.length < i + n) return; const h = b[0], p = b.slice(i, i + n); this.buf = b.slice(i + n);
      if (h >> 4 === 2) { if (p[1] !== 0) return this.koptu(this.ws); this.ws.send(this.pkt(0x82, [0, 1, ...this.str(this.konu), 0])); this.pt?.(); this.pt = sayac(15000, () => { if (Date.now() - this.last > 45000) this.koptu(this.ws); else if (this.ws?.readyState === 1) this.ws.send(new Uint8Array([0xC0, 0])); }); }
      else if (h >> 4 === 9) { this.ok = true; this.w = 1000; this.onst(true); } else if (h >> 4 === 3) { const tl = p[0] << 8 | p[1]; this.onmsg(p.slice(2 + tl)); }
    }
  }
  yay(k, u) { if (!this.ok || this.ws?.readyState !== 1 || this.ws.bufferedAmount > 60000) return false; const t = te.encode(k), b = new Uint8Array(2 + t.length + u.length); b[0] = t.length >> 8; b[1] = t.length & 255; b.set(t, 2); b.set(u, 2 + t.length); this.ws.send(this.pkt(0x30, b)); return true; }
  kapat() { this.bitti = true; clearTimeout(this.rt); this.pt?.(); try { this.ws?.close(); } catch (e) { } }
}
const b64 = u => { let s = ''; for (let i = 0; i < u.length; i++) s += String.fromCharCode(u[i]); return btoa(s); }, u64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
/* ---- PeerServer hattı: yalnızca tanışma mesajları ---- */
class PeerHat {
  constructor(id, tok, onmsg, onst) { Object.assign(this, { id, tok, onmsg, onst, ok: false, w: 1500, bitti: false }); this.bag(); }
  bag() { if (this.bitti) return; let ws; try { ws = this.ws = new WebSocket(`${PEER}&id=${this.id}&token=${this.tok}&version=1.5.5`); } catch (e) { return; } ws.onmessage = e => { let m; try { m = JSON.parse(e.data); } catch (x) { return; } if (m.type === 'OPEN') { this.ok = true; this.w = 1500; this.onst(true); } else if (m.type === 'OFFER' && m.payload?.v) { try { this.onmsg(u64(m.payload.v)); } catch (x) { } } }; ws.onclose = () => { if (ws !== this.ws) return; this.ok = false; this.pt?.(); if (!this.bitti) { this.rt = setTimeout(() => this.bag(), this.w); this.w = Math.min(this.w * 2, 30000); } }; ws.onerror = () => { }; this.pt?.(); this.pt = sayac(5000, () => { if (ws.readyState === 1) ws.send('{"type":"HEARTBEAT"}'); }); }
  yay(dst, u) { if (this.ok && this.ws.readyState === 1) this.ws.send(JSON.stringify({ type: 'OFFER', dst, payload: { v: b64(u) } })); }
  kapat() { this.bitti = true; clearTimeout(this.rt); this.pt?.(); try { this.ws?.close(); } catch (e) { } }
}
/* ---- Şifreli posta: kontrol mesajları bütün hatlardan, oyun verisi tek hattan ---- */
class Posta {
  constructor(kod, ben, al, durum) { this.kod = kod; this.ben = ben; this.al = al; this.durum = durum; this.gor = new Set(); this.hat = []; }
  async basla() {
    const m = await crypto.subtle.importKey('raw', te.encode(this.kod), 'PBKDF2', false, ['deriveBits']), b = new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: te.encode('baskin-2'), iterations: 120000 }, m, 384)); this.key = await crypto.subtle.importKey('raw', b.slice(0, 32), 'AES-GCM', false, ['encrypt', 'decrypt']); this.taban = [...b.slice(32)].map(x => x.toString(16).padStart(2, '0')).join('');
    if (this.bitti) return; this.hat = SUNUCU.map((s, i) => new Hat(s, this.konu(this.ben), u => this.gelen(u, i), () => this.durum())); if (PEER) this.peer = new PeerHat('bk' + this.taban + this.ben, this.ben === 'h' ? 't' + this.taban.slice(0, 10) : rid(12), u => this.gelen(u, -1), () => this.durum());
  }
  konu(k) { return `baskin/${this.taban}/${k}`; }
  acik() { return this.hat.filter(h => h.ok).length + (this.peer?.ok ? 1 : 0); }
  aktarir() { return this.hat.some(h => h.ok); }
  async sifre(u) { const iv = crypto.getRandomValues(new Uint8Array(12)), c = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, this.key, u)), r = new Uint8Array(12 + c.length); r.set(iv); r.set(c, 12); return r; }
  cerceve(tip, u) { const s = te.encode(this.ben.padEnd(8, ' ')), r = new Uint8Array(13 + u.length); r[0] = tip; r.set(s, 1); crypto.getRandomValues(r.subarray(9, 13)); r.set(u, 13); return r; }
  async kontrol(k, o) { if (!this.key) return; const u = await this.sifre(this.cerceve(1, te.encode(JSON.stringify(o)))); for (const h of this.hat) h.yay(this.konu(k), u); this.peer?.yay('bk' + this.taban + k, u); }
  async veri(k, tip, u, i) { if (!this.key) return; const c = await this.sifre(this.cerceve(tip, u)), h = this.hat[i]; if (h?.ok && h.yay(this.konu(k), c)) return; for (const q of this.hat) if (q.yay(this.konu(k), c)) return; }
  async gelen(u, i) { let p; try { p = new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: u.slice(0, 12) }, this.key, u.slice(12))); } catch (e) { return; } const tip = p[0], kim = td.decode(p.subarray(1, 9)).trim(), v = p.slice(13); if (kim === this.ben) return; if (tip === 1) { const id = kim + (p[9] | p[10] << 8 | p[11] << 16) + p[12]; if (this.gor.has(id)) return; this.gor.add(id); if (this.gor.size > 600) this.gor.delete(this.gor.values().next().value); try { this.al(kim, 1, JSON.parse(td.decode(v)), i); } catch (e) { console.warn(e); } } else this.al(kim, tip, v, i); }
  kapat() { this.bitti = true; this.hat.forEach(h => h.kapat()); this.peer?.kapat(); }
}
/* ---- İki oyuncu arasındaki bağ: güvenilir (sıralı) + hızlı (kayıplı) kanal ---- */
class Bag {
  constructor(ag, uz, ot) { Object.assign(this, { ag, uz, ot, oN: 1, oB: new Map(), iN: 1, iB: new Map(), sonAl: simdi(), rtt: 0, hat: 0, ackT: 0, bekA: [], kapali: false, dog: false, bas: simdi(), sonP: 0, den: 0 }); }
  get mod() { return this.dog ? 'dogrudan' : 'aktarma'; }
  gonder(o) { const n = this.oN++, s = JSON.stringify(o); this.oB.set(n, { s, t: simdi(), k: 0 }); this.yolla(n, s); }
  yolla(n, s) { this.ackT = 0; const m = n + '|' + (this.iN - 1) + '|' + s; if (this.dog) { try { this.g.send(m); return; } catch (e) { } } this.ag.posta.veri(this.uz, 2, te.encode(m), this.hat); }
  hizli(u) { if (this.dog && this.k.readyState === 'open') { if (this.k.bufferedAmount < 24000) try { this.k.send(u); } catch (e) { } return true; } this.ag.posta.veri(this.uz, 3, u, this.hat); return false; }
  alMetin(m) { this.sonAl = simdi(); const a = m.indexOf('|'), b = m.indexOf('|', a + 1), n = +m.slice(0, a), ack = +m.slice(a + 1, b); for (const k of this.oB.keys()) { if (k > ack) break; this.oB.delete(k); } if (!n) return; if (!this.ackT) this.ackT = simdi(); if (n < this.iN) return; this.iB.set(n, m.slice(b + 1)); while (this.iB.has(this.iN)) { const s = this.iB.get(this.iN); this.iB.delete(this.iN++); let o; try { o = JSON.parse(s); } catch (e) { continue; } this.ag.olay.mesaj(this, o); if (this.kapali) return; } }
  alIkili(u) { this.sonAl = simdi(); if (u[0] === 250) { u[0] = 251; this.hizli(u); } else if (u[0] === 251) { const t = new DataView(u.buffer, u.byteOffset).getFloat64(1); const r = simdi() - t; this.rtt = this.rtt ? this.rtt * .7 + r * .3 : r; } else this.ag.olay.ikili(this, u); }
  tik(n) { if (this.ackT && n - this.ackT > 60) { this.ackT = 0; const m = '0|' + (this.iN - 1) + '|'; if (this.dog) try { this.g.send(m); } catch (e) { } else this.ag.posta.veri(this.uz, 2, te.encode(m), this.hat); } let i = 0; const rto = this.dog ? 1600 : 500 + this.rtt * 1.5; for (const [k, e] of this.oB) { if (i++ > 12) break; if (n - e.t > rto * (1 + e.k * .6)) { e.t = n; e.k++; this.yolla(k, e.s); } } if (n - this.sonP > (this.dog ? 1000 : 2000)) { this.sonP = n; const u = new Uint8Array(9); u[0] = 250; new DataView(u.buffer).setFloat64(1, n); this.hizli(u); } }
  /* WebRTC */
  pcKur() {
    this.pcKapat(); if (typeof RTCPeerConnection === 'undefined' || AYAR.rtc === false) return null; const pc = this.pc = new RTCPeerConnection({ iceServers: ICE }); this.uzak = false; this.adB = []; this.adGel = [];
    pc.onicecandidate = e => { if (!e.candidate || pc !== this.pc) return; this.adB.push(e.candidate.toJSON()); clearTimeout(this.adT); this.adT = setTimeout(() => { const c = this.adB; this.adB = []; this.ag.posta.kontrol(this.uz, { t: 'aday', r: this.rn, c }); }, 120); };
    pc.onconnectionstatechange = () => { if (pc === this.pc && (pc.connectionState === 'failed' || pc.connectionState === 'closed')) this.dogKop(); }; return pc;
  }
  kanal(c) { if (c.label === 'g') { this.g = c; c.onmessage = e => this.alMetin(e.data); } else { this.k = c; c.binaryType = 'arraybuffer'; c.onmessage = e => this.alIkili(new Uint8Array(e.data)); } const bak = () => { if (this.g?.readyState === 'open' && this.k?.readyState === 'open' && !this.dog) { this.dog = true; this.ag.olay.mod?.(this); } }; c.onopen = bak; c.onclose = () => { if (c === this.g || c === this.k) this.dogKop(); }; bak(); }
  dogKop() { if (!this.dog) return; this.dog = false; this.kopT = simdi(); this.ag.olay.mod?.(this); }
  async teklif() { const pc = this.pcKur(); if (!pc) return; this.rn = rid(6); this.den++; this.sonDen = simdi(); this.kanal(pc.createDataChannel('g', { ordered: true })); this.kanal(pc.createDataChannel('k', { ordered: false, maxRetransmits: 0 })); try { await pc.setLocalDescription(await pc.createOffer()); if (pc === this.pc) this.ag.posta.kontrol(this.uz, { t: 'tek', r: this.rn, s: pc.localDescription.sdp }); } catch (e) { console.warn('teklif', e); } }
  async rtcAl(m) {
    try {
      if (m.t === 'tek') { const er = this.erken?.[m.r] || []; const pc = this.pcKur(); if (!pc) return; this.rn = m.r; pc.ondatachannel = e => this.kanal(e.channel); await pc.setRemoteDescription({ type: 'offer', sdp: m.s }); this.uzak = true; for (const c of [...er, ...this.adGel]) pc.addIceCandidate(c).catch(() => { }); await pc.setLocalDescription(await pc.createAnswer()); if (pc === this.pc) this.ag.posta.kontrol(this.uz, { t: 'cev', r: m.r, s: pc.localDescription.sdp }); }
      else if (m.t === 'cev') { if (m.r !== this.rn || !this.pc || this.uzak) return; await this.pc.setRemoteDescription({ type: 'answer', sdp: m.s }); this.uzak = true; for (const c of this.adGel) this.pc.addIceCandidate(c).catch(() => { }); }
      else if (m.t === 'aday') { if (m.r !== this.rn) { (this.erken ||= {})[m.r] = (this.erken[m.r] || []).concat(m.c); return; } for (const c of m.c) this.uzak ? this.pc.addIceCandidate(c).catch(() => { }) : this.adGel.push(c); }
    } catch (e) { console.warn('rtc', e); }
  }
  pcKapat() { const p = this.pc; this.pc = this.g = this.k = null; this.dog = false; try { p?.close(); } catch (e) { } }
  kapat() { this.kapali = true; this.pcKapat(); }
}
const SURE = 10000;
/* ---- Oda sahibi ---- */
export class Kurucu {
  // olay: {ad(bilgi)->red nedeni|null, katil(bag,bilgi), ayril(bag), mesaj(bag,o), ikili(bag,u8), mod?, durum?}
  constructor(kod, olay) { this.olay = olay; this.bag = new Map(); this.ot = rid(6); this.posta = new Posta(kod, 'h', (k, t, v, i) => this.al(k, t, v, i), () => olay.durum?.()); this.posta.basla(); this.dur = sayac(50, () => this.tik()); }
  al(k, tip, v, i) {
    let b = this.bag.get(k); if (tip === 1) {
      if (v.t === 'sel') { if (!b || b.ot !== v.o) { const red = this.olay.ad(v); if (red) return this.posta.kontrol(k, { t: 'red', n: red, o: v.o }); if (b) { b.kapat(); this.bag.delete(k); this.olay.ayril(b, true); } b = new Bag(this, k, v.o); if (i >= 0) b.hat = i; this.bag.set(k, b); this.olay.katil(b, v); } this.posta.kontrol(k, { t: 'selam', o: v.o, h: this.ot }); return; }
      if (!b) return; if (v.t === 'gule') { this.at(k); return; } b.rtcAl(v); return;
    } if (!b) return; if (i >= 0) b.hat = i; if (tip === 2) b.alMetin(td.decode(v)); else b.alIkili(v);
  }
  at(k) { const b = this.bag.get(k); if (!b) return; b.kapat(); this.bag.delete(k); this.olay.ayril(b); }
  tik() { const n = simdi(); for (const [k, b] of this.bag) { b.tik(n); if (n - b.sonAl > SURE) this.at(k); } }
  herkese(o) { for (const b of this.bag.values()) b.gonder(o); }
  kapat() { for (const b of this.bag.values()) { b.gonder({ t: 'kapandi' }); } this.dur(); setTimeout(() => { this.bag.forEach(b => b.kapat()); this.posta.kapat(); }, 400); }
}
/* ---- Konuk ---- */
export class Konuk {
  // olay: {baglandi(), koptu(), red(neden), mesaj(bag,o), ikili(bag,u8), mod?, durum?}
  constructor(kod, bilgi, olay) { this.olay = olay; this.bilgi = bilgi; this.cid = rid(8); this.ot = rid(6); this.b = null; this.bas = simdi(); this.posta = new Posta(kod, this.cid, (k, t, v, i) => this.al(k, t, v, i), () => olay.durum?.()); this.posta.basla(); this.sonS = -1e9; this.dur = sayac(50, () => this.tik()); }
  al(k, tip, v, i) {
    if (k !== 'h') return; const b = this.b; if (tip === 1) {
      if (v.t === 'red' && v.o === this.ot) { this.olay.red(v.n); return; }
      if (v.t === 'selam' && v.o === this.ot) { if (!b) { const q = this.b = new Bag(this, 'h', this.ot); q.hid = v.h; if (i >= 0) q.hat = i; this.olay.baglandi(q); q.teklif(); } return; } b?.rtcAl(v); return;
    } if (!b) return; if (i >= 0) b.hat = i; if (tip === 2) b.alMetin(td.decode(v)); else b.alIkili(v);
  }
  gonder(o) { this.b?.gonder(o); }
  tik() {
    const n = simdi(); if (!this.b) { if (n - this.sonS > 1500 && this.posta.acik()) { this.sonS = n; this.posta.kontrol('h', { t: 'sel', o: this.ot, ...this.bilgi }); } return; }
    this.b.tik(n); if (n - this.b.sonAl > SURE) { this.b.kapat(); this.b = null; this.ot = rid(6); this.sonS = -1e9; this.olay.koptu(); return; }
    if (!this.b.dog && this.b.sonDen && n - this.b.sonDen > (this.b.den < 3 ? 11000 : 40000)) this.b.teklif();
  }
  kapat() { try { if (this.b?.dog) this.b.hizli(new Uint8Array([252])); } catch (e) { } this.posta.kontrol('h', { t: 'gule' }); this.dur(); const b = this.b; setTimeout(() => { b?.kapat(); this.posta.kapat(); }, 350); }
}
