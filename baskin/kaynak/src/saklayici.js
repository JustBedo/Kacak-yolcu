// Sayfa tarafı: yeni sürüm denetimi ve oyunun arka planda tarayıcıya saklanması. Asıl iş sw.js'te yürür.
const sw = globalThis.navigator?.serviceWorker;
const sor = (m, ms) => new Promise(c => { const k = sw?.controller; if (!k) return c(null); const h = new MessageChannel(), z = setTimeout(() => c(null), ms); h.port1.onmessage = e => { clearTimeout(z); c(e.data); }; k.postMessage(m, [h.port2]); });
export class Saklayici {
  // bos(): şu an arka planda indirme yapılabilir mi. degisti(): yeni sürüm hazır olunca çağrılır. hepsi: oynanmamış haritalar da saklansın mı
  constructor(o) { Object.assign(this, o); this.yeni = false; this.son = -1e12; this.ara = 3000; this.z = setTimeout(() => this.tur(), 2500); }
  get var() { return !!sw?.controller; }
  // Siteye yeni sürüm sorar, varsa arka planda indirir. { yeni, ulasti } ya da saklayıcı yoksa null döner
  bak() { this.son = performance.now(); return this.bakan ||= sor({ t: 'bak' }, 180000).then(r => { this.bakan = null; if (r) { this.yeni = !!r.yeni; this.degisti(); } return r; }); }
  // İnmiş yeni sürüme geçer, sayfa yenilenir. nazik: başka sekmede oyun açıksa vazgeçer
  async gec(nazik) { const r = await sor({ t: 'gec', zor: !nazik }, 8000); if (!r?.ok) { this.yeni = false; return false; } location.reload(); return new Promise(() => { }); }
  async tur() {
    let r = null; if (this.var && this.bos()) r = await sor({ t: 'sakla', hepsi: this.hepsi, adet: 4 }, 120000); if (r && r.kalan === 0) return; this.ara = r && !r.inen ? Math.min(60000, this.ara * 2) : r ? 400 : 3000; this.z = setTimeout(() => this.tur(), this.ara);
  }
}
