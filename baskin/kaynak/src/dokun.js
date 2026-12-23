// Dokunmatik kumanda: hareket çubuğu, bakış alanı ve düğmeler. Yalnızca telefonda ve tablette görünür.
import { $ } from './arayuz.js';
const S = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`, P = d => S(`<path d="${d}"/>`);
const DG = [
  ['ates', 'Ateş', P('M12 1.500c3 2.600 4.200 5.800 4.200 9.500v6.500H7.800V11c0-3.700 1.200-6.900 4.200-9.500zM7.800 19.200h8.400v3.300H7.800z')], ['ates2', 'Ateş', P('M12 1.500c3 2.600 4.200 5.800 4.200 9.500v6.500H7.800V11c0-3.700 1.200-6.900 4.200-9.500zM7.800 19.200h8.400v3.300H7.800z')],
  ['nis', 'Dürbün', S('<circle cx="12" cy="12" r="7.500" fill="none" stroke="currentColor" stroke-width="2"/><path d="M11 1h2v6h-2zM11 17h2v6h-2zM1 11h6v2H1zM17 11h6v2h-6z"/>')], ['zip', 'Zıpla', P('M12 2l8 9h-5v6H9v-6H4zM5 19.500h14V22H5z')], ['com', 'Çömel', P('M12 17.500l-8-9h5V2.500h6v6h5zM5 19.500h14V22H5z')],
  ['dol', 'Şarjör', P('M12 4.500a7.500 7.500 0 1 0 7.300 9.300h-2.400A5.200 5.200 0 1 1 12 6.800v3.400l5.800-4.600L12 1z')], ['kul', 'Kullan', ''], ['sat', 'Satın al', P('M2 3h3.600l1.100 3H22l-3.200 9H8L4.200 5H2zM9.500 21a2 2 0 1 0 0-4 2 2 0 0 0 0 4zm7.500 0a2 2 0 1 0 0-4 2 2 0 0 0 0 4z')],
  ['pin', 'Yer göster', S('<path fill-rule="evenodd" d="M12 1.500a8 8 0 0 1 8 8c0 5.200-8 13-8 13s-8-7.800-8-13a8 8 0 0 1 8-8zm0 4.700a3.300 3.300 0 1 0 0 6.600 3.300 3.300 0 0 0 0-6.600z"/>')], ['mik', 'Mikrofon', P('M12 14.500a3.300 3.300 0 0 0 3.300-3.300V5.300a3.300 3.300 0 0 0-6.600 0v5.900a3.300 3.300 0 0 0 3.300 3.300zM5.500 11a6.500 6.500 0 0 0 5.400 6.400V22h2.200v-4.600a6.500 6.500 0 0 0 5.400-6.400h-2.200a4.300 4.300 0 0 1-8.600 0z')], ['soh', 'Mesaj', P('M3 4h18v12H11l-5 4.500V16H3z')], ['dur', 'Menü', P('M3 5h18v3H3zM3 10.500h18v3H3zM3 16h18v3H3z')],
];
export class Dokun {
  constructor(app) {
    this.app = app; const k = this.k = $('dok'); k.innerHTML = '<div id="dba"></div><div id="dha"></div><div id="djs"><i></i></div>' + DG.map(([id, ad, s]) => `<button class="db" data-d="${id}" aria-label="${ad}">${s}</button>`).join(''); this.b = {}; for (const e of k.querySelectorAll('[data-d]')) this.b[e.dataset.d] = e;
    this.pr = new Map(); this.com = false; this.jx = this.jy = 0;
    k.addEventListener('pointerdown', e => this.bas(e)); k.addEventListener('pointermove', e => this.oynat(e)); for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) k.addEventListener(t, e => this.birak(e)); k.addEventListener('contextmenu', e => e.preventDefault());
    for (const t of ['touchstart', 'touchmove', 'touchend']) k.addEventListener(t, e => { if (e.cancelable) e.preventDefault(); }, { passive: false }); for (const t of ['gesturestart', 'gesturechange', 'dblclick']) document.addEventListener(t, e => { if (app.ek === 'hud') e.preventDefault(); }, { passive: false });
    $('slh').addEventListener('pointerdown', e => { const q = e.target.closest('[data-id]'); if (q && app.dk && app.ist) { e.preventDefault(); e.stopPropagation(); const i = app.ist; if (q.dataset.id === i.sil && q.dataset.n !== '3') { this.uzT = setTimeout(() => { i.tus('KeyG'); navigator.vibrate?.(20); }, 650); } else i.sec(q.dataset.id); } }); for (const t of ['pointerup', 'pointercancel', 'pointerleave']) $('slh').addEventListener(t, () => clearTimeout(this.uzT));
    $('ust').addEventListener('pointerdown', () => { if (!app.dk || !app.ist) return; app.ist.skorA = !app.ist.skorA; app.ist.skorA ? app.ist.skor() : app.skorGoster(false); });
    $('krt').addEventListener('pointerdown', e => { const q = e.target.closest('[data-k]'); if (!q || !app.dk || !app.ist) return; e.preventDefault(); e.stopPropagation(); app.ist.kartSec(+q.dataset.k); });
    addEventListener('devicemotion', e => this.jiro(e));
  }
  get g() { return this.app.girdi; }
  bas(e) {
    const a = this.app, i = a.ist; if (!i) return; const d = e.target.closest?.('[data-d]')?.dataset.d; try { this.k.setPointerCapture(e.pointerId); } catch (x) { } e.preventDefault();
    const q = d ? null : $('rad').getBoundingClientRect(); if (q && e.clientX < q.right && e.clientY < q.bottom && e.clientX > q.left) { i.harAc = !i.harAc; return; } if (!i.canli && !d) { i.izSonraki(1); return; } if (!d && e.clientX < innerWidth * .42 && ![...this.pr.values()].some(p => p.t === 'cub')) { this.pr.set(e.pointerId, { t: 'cub', x: e.clientX, y: e.clientY }); const s = $('djs').style; s.left = e.clientX + 'px'; s.top = e.clientY + 'px'; s.bottom = 'auto'; $('djs').classList.add('ac'); return; }
    this.pr.set(e.pointerId, { t: d || 'bak', x: e.clientX, y: e.clientY, d, b: performance.now() }); if (d) clearTimeout(this['z' + d]); if (!d) return; this.b[d].classList.add('bas'); const g = this.g;
    switch (d) {
      case 'ates': case 'ates2': g.fare0 = true; break; case 'nis': g.fare2 = true; break; case 'zip': g.t.Space = true; break; case 'com': this.com = !this.com; g.t.KeyC = this.com; break; case 'dol': i.tus('KeyR'); g.t.KeyR = true; break;
      case 'kul': if (i.kulYer()) g.t.KeyE = true; else i.tus('KeyE'); break; case 'sat': i.mag.acik ? i.kapaMag() : i.acMag(); break; case 'dur': a.duraklat(); break; case 'soh': a.sohbetAc(); break; case 'pin': i.pin(); break; case 'mik': a.mikTus(true); break;
    }
  }
  oynat(e) {
    const p = this.pr.get(e.pointerId); if (!p) return; const dx = e.clientX - p.x, dy = e.clientY - p.y;
    if (p.t === 'cub') { const R = Math.max(38, innerHeight * .15); let x = dx / R, y = dy / R; const u = Math.hypot(x, y); if (u > 1) { x /= u; y /= u; if (u > 1.5) { p.x = e.clientX - x * R * 1.5; p.y = e.clientY - y * R * 1.5; $('djs').style.left = p.x + 'px'; $('djs').style.top = p.y + 'px'; } } const o = u < .14 ? 0 : 1; this.jx = x * o; this.jy = -y * o; $('djs').firstElementChild.style.transform = `translate(${x * R * .8}px,${y * R * .8}px)`; return; }
    if (p.t === 'bak' || p.t === 'ates' || p.t === 'nis' || p.t === 'ates2') { p.x = e.clientX; p.y = e.clientY; this.app.ist?.bakDokun(dx, dy); }
  }
  birak(e) {
    const p = this.pr.get(e.pointerId); if (!p) return; this.pr.delete(e.pointerId); if (p.t === 'cub') { this.jx = this.jy = 0; const s = $('djs').style; s.left = s.top = s.bottom = ''; $('djs').firstElementChild.style.transform = ''; $('djs').classList.remove('ac'); return; } if (!p.d) return; this.b[p.d].classList.toggle('bas', p.d === 'com' && this.com); const g = this.g;
    // Çok kısa dokunuş iki kare arasında kaybolmasın
    const gec = Math.max(0, 100 - (performance.now() - p.b)), B = f => { if (gec) this['z' + p.d] = setTimeout(f, gec); else f(); };
    switch (p.d) { case 'ates': case 'ates2': B(() => { if (![...this.pr.values()].some(q => q.t === 'ates' || q.t === 'ates2')) g.fare0 = false; }); break; case 'nis': B(() => { g.fare2 = false; }); break; case 'zip': B(() => { g.t.Space = false; }); break; case 'dol': g.t.KeyR = false; break; case 'kul': g.t.KeyE = false; break; case 'mik': this.app.mikTus(false); break; }
  }
  sifirla() { this.pr.clear(); this.jx = this.jy = 0; this.com = false; for (const b of Object.values(this.b)) b.classList.remove('bas'); $('djs').style.left = $('djs').style.top = $('djs').style.bottom = ''; $('djs').classList.remove('ac'); $('djs').firstElementChild.style.transform = ''; }
  // İsteğe bağlı: telefonu eğerek ince nişan
  jiro(e) { const a = this.app, r = e.rotationRate; if (!a.dk || !a.ayar.jiro || !r || !a.kilitli || !a.ist?.canli) return; const t = Math.min(.05, (e.interval > 1 ? e.interval / 1000 : e.interval) || .016), k = Math.PI / 180 * t * 1.1, q = screen.orientation?.angle ?? window.orientation ?? 90, s = q === 90 ? 1 : -1; const y = r.alpha || 0, z = r.beta || 0; if (Math.abs(y) + Math.abs(z) < .6) return; a.ist.jiroBak(z * s * k, -y * s * k); }
  // Duruma göre değişen düğmeler
  guncelle(i) {
    const b = this.b, kul = i.canli && i.kulYer(), y = !kul && i.canli && i.yerBak(), t = kul === 'kur' ? 'Kur' : kul === 'coz' ? 'Çöz' : kul === 'kule' ? 'Kule' : y ? 'Al' : ''; if (this._k !== t) { this._k = t; b.kul.textContent = t; b.kul.hidden = !t; if (!t) this.g.t.KeyE = false; } const s = i.canli && i.satAcik(); if (this._s !== s) { this._s = s; b.sat.hidden = !s; }
    const pn = i.canli && !i.dm; if (this._p !== pn) { this._p = pn; b.pin.hidden = !pn; } const c = i.canli; if (this._c !== c) { this._c = c; for (const q of ['ates', 'ates2', 'nis', 'zip', 'com', 'dol']) b[q].hidden = !c; $('djs').hidden = !c; if (!c) { this.com = false; this.g.t.KeyC = false; b.com.classList.remove('bas'); } } const m = !this.app.agli; if (this._m !== m) { this._m = m; b.mik.hidden = b.soh.hidden = m; } const k = this.app.sesli.kon; if (this._o !== k) { this._o = k; b.mik.classList.toggle('kon', k); }
  }
}
