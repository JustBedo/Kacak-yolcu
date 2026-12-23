// Saklayıcı: oyunu tarayıcıda tutar. Bir kez açılan oyun, siteye o an ulaşılamasa da açılır.
// Hangi dosyanın hangi içerikte olduğu liste.json'dan gelir (yol: SHA-256 özeti). Dosyalar özetiyle saklanır, sürümler birbirine karışmaz.
// İndirme koparsa yeniden dener. Özeti tutmayan (yarım kalmış ya da başka sürümden) dosya hiç kullanılmaz.
const AD = 'baskin-dosya', KOK = new URL('./', self.location).href, KP = new URL(KOK).pathname, ETKIN = KOK + '!etkin', HAZIR = KOK + '!hazir';
const TUR = { html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8', json: 'application/json', webmanifest: 'application/manifest+json', webp: 'image/webp', png: 'image/png', woff2: 'font/woff2' };
const bekle = ms => new Promise(c => setTimeout(c, ms)), anahtar = (y, h) => KOK + y + '?h=' + h, metin = b => new TextDecoder().decode(b), dolap = () => caches.open(AD);
const yanit = (b, y) => new Response(b, { headers: { 'content-type': TUR[y.slice(y.lastIndexOf('.') + 1)] || 'application/octet-stream' } });
const ozet = async b => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].slice(0, 16).map(v => v.toString(16).padStart(2, '0')).join('');
/* ---- indirme ---- */
// Uzun süre hiç veri gelmeyen bağlantı ölü sayılır, büyük dosyanın yavaş inmesi sorun değildir
async function cek(url, sec) {
  const k = new AbortController(); let z = 0; const kur = () => { clearTimeout(z); z = setTimeout(() => k.abort(), 9000); }; kur();
  try { const r = await fetch(url, { credentials: 'omit', ...sec, signal: k.signal }); if (!r.ok) throw Error('durum'); const o = r.body.getReader(), p = []; let n = 0, i = 0; for (;;) { kur(); const { done, value } = await o.read(); if (done) break; p.push(value); n += value.length; } const b = new Uint8Array(n); for (const q of p) { b.set(q, i); i += q.length; } return b; } finally { clearTimeout(z); }
}
const getir = async (yol, ek, dogru) => { try { const b = await cek(KOK + yol + ek, { cache: 'no-store' }); return await dogru(b) ? b : null; } catch (e) { return null; } };
const yolda = new Map(); // aynı dosyayı iki kez indirmemek için
function indir(l, y, kez = 5) {
  const h = l.dosya[y]; let p = yolda.get(h); if (!p) yolda.set(h, p = (async () => { for (let i = 0; i < kez; i++) { if (i) await bekle(Math.min(6000, 300 * 2 ** i)); const b = await getir(y, '?h=' + h, async b => await ozet(b) === h); if (b) { try { await (await dolap()).put(anahtar(y, h), yanit(b, y)); } catch (e) { } return b; } } return null; })().finally(() => yolda.delete(h))); return p;
}
/* ---- sürümler: etkin olan çalışır, hazır olan inmiştir ve geçilmeyi bekler ---- */
const oku = async a => { const r = await (await dolap()).match(a); return r ? r.json() : null; }, yaz = async (a, l) => (await dolap()).put(a, new Response(JSON.stringify(l)));
const yeniListe = async (kez = 1) => { for (let i = 0; i < kez; i++) { if (i) await bekle(Math.min(8000, 400 * 2 ** i)); const b = await getir('liste.json', '?t=' + Date.now(), b => { const l = JSON.parse(metin(b)); return l.no > 0 && !!l.dosya['index.html']; }); if (b) return JSON.parse(metin(b)); } return null; };
let ET = null, ETS = null; const etkin = () => ET ? Promise.resolve(ET) : ETS ||= (async () => { try { ET = await oku(ETKIN); if (!ET && (ET = await yeniListe(3))) await yaz(ETKIN, ET).catch(() => { }); return ET; } finally { ETS = null; } })();
async function temizle() { const c = await dolap(), v = new Set([ETKIN, HAZIR]); for (const l of [ET, await oku(HAZIR)]) if (l) for (const y in l.dosya) v.add(anahtar(y, l.dosya[y])); for (const k of await c.keys()) if (!v.has(k.url)) await c.delete(k); }
const eksik = async (l, d) => { const v = new Set((await (await dolap()).keys()).map(k => k.url)); return d.filter(y => !v.has(anahtar(y, l.dosya[y]))); };
const IS = {
  async sahip() { await self.clients.claim(); return {}; }, async no() { return { no: (await etkin())?.no || 0 }; },
  // Yeni sürüm var mı? Varsa kabuğunu indirir, geçişe sayfa karar verir
  async bak() {
    const e = await etkin(), h = await oku(HAZIR), l = await yeniListe(4); if (!e || !l) return { yeni: !!h, ulasti: !!l }; if (l.no <= e.no) return { yeni: false, ulasti: true }; if (h?.no !== l.no) { const s = await eksik(l, l.kabuk); let ok = true; await Promise.all([0, 1, 2, 3].map(async () => { while (s.length) if (!await indir(l, s.shift())) ok = false; })); if (!ok) return { yeni: !!h, ulasti: true, eksik: true }; await yaz(HAZIR, l); } return { yeni: true, ulasti: true };
  },
  async gec({ zor }) { const h = await oku(HAZIR); if (!h) return { ok: false }; if (!zor && (await self.clients.matchAll({ type: 'window', includeUncontrolled: true })).filter(c => c.url.startsWith(KOK)).length > 1) return { ok: false }; ET = h; await yaz(ETKIN, h); await (await dolap()).delete(HAZIR); await temizle(); return { ok: true }; },
  // Arka planda saklama küçük parçalarla yürür, sayfa kalan bitene kadar yeniden ister
  async sakla({ hepsi, adet }) { const l = await etkin(); if (!l) return { kalan: 0 }; const e = await eksik(l, hepsi ? Object.keys(l.dosya) : l.kabuk), r = await Promise.all(e.slice(0, adet || 4).map(y => indir(l, y, 1))), n = r.filter(Boolean).length; return { kalan: e.length - n, inen: n }; },
};
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(etkin().then(l => l && indir(l, 'index.html', 3)).catch(() => { })); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('message', e => { const m = e.data, p = e.ports[0]; if (m && Object.hasOwn(IS, m.t)) e.waitUntil(IS[m.t](m).catch(() => null).then(r => p?.postMessage(r))); });
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url); if (q.method !== 'GET' || !u.href.startsWith(KOK)) return; const y = u.pathname.slice(KP.length) || 'index.html'; if (y === 'sw.js' || y === 'liste.json') return;
  e.respondWith((async () => { const l = await etkin().catch(() => null), h = l?.dosya[y]; if (!h) return fetch(q); const r = await (await dolap()).match(anahtar(y, h)); if (r) return r; const b = await indir(l, y); return b ? yanit(b, y) : fetch(q); })());
});
