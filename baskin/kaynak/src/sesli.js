// Sesli sohbet: oyuncular birbirine doğrudan ses bağlantısı kurar, tanışma mesajları oda sahibinin kanalından geçer.
import { ICE } from './ag.js';
export class SesliSohbet {
  // o: {yolla(kime,m), kon(v), mik(v), izin(id), ciz()}
  constructor(o) { this.o = o; this.k = new Map(); this.susan = new Set(); this.konusan = new Map(); this.mik = null; this.mod = 'bas'; this.guc = 1; this.bas = false; this.kon = false; this.duz = 0; this.ben = 0; this.l = []; }
  get acik() { return !!this.mik; }
  get var_() { return !!(navigator.mediaDevices?.getUserMedia && typeof RTCPeerConnection !== 'undefined'); }
  /* ---- mikrofon ---- */
  async ac(cihaz) {
    if (!this.var_) throw Object.assign(Error('yok'), { name: 'NotFoundError' }); const s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true, ...(cihaz ? { deviceId: { ideal: cihaz } } : {}) } }); this.birak(); this.mik = s; this.cihaz = s.getAudioTracks()[0]?.getSettings?.().deviceId || '';
    s.getAudioTracks()[0].onended = () => { if (this.mik === s) this.kapaMik(); };
    try { const C = window.AudioContext || window.webkitAudioContext; this.ac_ = new C(); const g = this.ac_.createMediaStreamSource(s); this.an = this.ac_.createAnalyser(); this.an.fftSize = 1024; g.connect(this.an); this.anD = new Float32Array(1024); } catch (e) { this.an = null; }
    clearInterval(this.iv); this.iv = setInterval(() => this.tik(), 50); for (const q of this.k.values()) this.izTak(q); this.o.mik(true); this.o.ciz();
  }
  birak() { clearInterval(this.iv); this.mik?.getTracks().forEach(t => { t.onended = null; t.stop(); }); this.mik = null; try { this.ac_?.close(); } catch (e) { } this.ac_ = this.an = null; this.duz = 0; for (const q of this.k.values()) { q.iz?.stop(); q.iz = null; q.gon?.replaceTrack(null).catch(() => { }); } }
  kapaMik() { this.birak(); if (this.kon) { this.kon = false; this.o.kon(false); } this.o.mik(false); this.o.ciz(); }
  bastir(v) { this.bas = v; if (v) { this.birT = 0; this.tik(); } }
  // Ses düzeyi ölçülür; sürekli açık kipte sessizlikte gönderim kesilir
  tik() {
    const n = performance.now(); if (this.an) { this.an.getFloatTimeDomainData(this.anD); let t = 0; for (const v of this.anD) t += v * v; const r = Math.sqrt(t / this.anD.length); this.duz = Math.max(r, this.duz * .82); }
    let v; if (this.mod === 'acik') { if (this.duz > .012) this.sonSes = n; v = n - (this.sonSes || -1e9) < 450; } else { if (this.bas) this.sonBas = n; v = this.bas || n - (this.sonBas || -1e9) < 160; }
    v = v && !!this.mik; if (v !== this.kon) { this.kon = v; this.o.kon(v); this.o.ciz(); } for (const [id, q] of this.k) if (q.iz) { const e = v && this.o.izin(id); if (q.iz.enabled !== e) q.iz.enabled = e; } this.o.olcu?.(this.duz);
  }
  /* ---- bağlantılar ---- */
  // l: [{id, mik}]; sonradan gelen (numarası büyük olan) arar
  guncelle(l, ben) {
    this.l = l; this.ben = ben; const v = new Set(), b = l.find(p => p.id === ben); for (const p of l) { if (p.id === ben) continue; v.add(p.id); if (!(p.mik || b?.mik) || !this.var_) continue; const q = this.k.get(p.id); if (ben > p.id && (!q || (q.bitti && performance.now() - q.bitti > 3000 && q.den < 6))) this.ara(p.id, (q?.den || 0) + 1); }
    for (const [id] of this.k) if (!v.has(id)) this.sil(id); for (const id of [...this.konusan.keys()]) if (!v.has(id)) this.konusan.delete(id);
  }
  yeni(id, no) {
    this.sil(id); const pc = new RTCPeerConnection({ iceServers: ICE }), q = { id, no, pc, ad: [], uz: false, bek: [], den: 0 }; this.k.set(id, q);
    pc.onicecandidate = e => { if (!e.candidate) return; q.ad.push(e.candidate.toJSON()); clearTimeout(q.adT); q.adT = setTimeout(() => { const c = q.ad; q.ad = []; this.o.yolla(id, { r: no, c }); }, 120); };
    pc.ontrack = e => { const a = q.el ||= new Audio(); a.autoplay = true; a.srcObject = e.streams[0] || new MediaStream([e.track]); this.sesAyar(q); a.play?.().catch(() => { }); };
    pc.onconnectionstatechange = () => { if (pc !== q.pc) return; if (pc.connectionState === 'connected') q.den = 0; if (pc.connectionState === 'failed') q.bitti = performance.now(); this.o.ciz(); }; return q;
  }
  izTak(q) { if (!q.gon) return; q.iz?.stop(); const t = this.mik?.getAudioTracks()[0]; q.iz = t ? t.clone() : null; if (q.iz) q.iz.enabled = false; q.gon.replaceTrack(q.iz).then(() => { try { const p = q.gon.getParameters(); if (p.encodings?.length) { p.encodings[0].maxBitrate = 32000; q.gon.setParameters(p).catch(() => { }); } } catch (e) { } }).catch(() => { }); }
  async ara(id, den) { const no = Math.random().toString(36).slice(2, 8), q = this.yeni(id, no); q.den = den; try { q.gon = q.pc.addTransceiver('audio', { direction: 'sendrecv' }).sender; this.izTak(q); await q.pc.setLocalDescription(await q.pc.createOffer()); this.o.yolla(id, { r: no, o: q.pc.localDescription.sdp }); } catch (e) { console.warn('ses', e); } }
  async al(id, m) {
    let q = this.k.get(id); try {
      if (m.o) { const er = this.erken?.[m.r] || []; q = this.yeni(id, m.r); await q.pc.setRemoteDescription({ type: 'offer', sdp: m.o }); q.uz = true; const t = q.pc.getTransceivers()[0]; t.direction = 'sendrecv'; q.gon = t.sender; this.izTak(q); for (const c of [...er, ...q.bek]) q.pc.addIceCandidate(c).catch(() => { }); await q.pc.setLocalDescription(await q.pc.createAnswer()); this.o.yolla(id, { r: m.r, a: q.pc.localDescription.sdp }); }
      else if (!q || q.no !== m.r) { if (m.c) (this.erken ||= {})[m.r] = (this.erken[m.r] || []).concat(m.c); }
      else if (m.a) { await q.pc.setRemoteDescription({ type: 'answer', sdp: m.a }); q.uz = true; for (const c of q.bek) q.pc.addIceCandidate(c).catch(() => { }); }
      else if (m.c) for (const c of m.c) q.uz ? q.pc.addIceCandidate(c).catch(() => { }) : q.bek.push(c);
    } catch (e) { console.warn('ses', e); }
  }
  sil(id) { const q = this.k.get(id); if (!q) return; this.k.delete(id); clearTimeout(q.adT); q.iz?.stop(); try { q.pc.close(); } catch (e) { } if (q.el) { q.el.srcObject = null; } }
  bagli(id) { return this.k.get(id)?.pc.connectionState === 'connected'; }
  /* ---- dinleme ---- */
  sesAyar(q) { if (q.el) { q.el.volume = Math.min(1, this.guc); q.el.muted = this.susan.has(q.id); } }
  ayarla(guc, mod) { this.guc = guc; if (mod !== this.mod) { this.mod = mod; this.sonSes = this.sonBas = -1e9; } for (const q of this.k.values()) this.sesAyar(q); }
  sustur(id) { this.susan.has(id) ? this.susan.delete(id) : this.susan.add(id); const q = this.k.get(id); if (q) this.sesAyar(q); this.o.ciz(); }
  konustu(id, v) { if (v) this.konusan.set(id, performance.now()); else this.konusan.delete(id); this.o.ciz(); }
  kapat() { for (const id of [...this.k.keys()]) this.sil(id); this.birak(); this.konusan.clear(); this.susan.clear(); this.kon = this.bas = false; this.l = []; this.erken = null; }
}
