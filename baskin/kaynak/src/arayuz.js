// Ekrandaki göstergeler ve menü parçaları.
import { SILAH, SIL, EKIP, TKAD, ELLER, TUR_AD, magaza } from './ayar.js';
export const $ = i => document.getElementById(i);
export const kac = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const IK = [...SIL, 'kafa', 'dus', 'yelek', 'kask', 'kit', 'duvar', 'sisli', 'korlu', 'durbunsuz'], IS = 8, IA = 7;
export const ikon = (id, ek = '') => { const i = Math.max(0, IK.indexOf(id)); return `<span class="ik ${ek}" style="background-position:${i % IS * 100 / (IS - 1)}% ${Math.floor(i / IS) * 100 / (IA - 1)}%"></span>`; };
export const htm = (e, v) => { if (e._v !== v) { e._v = v; e.innerHTML = v; } };
const yazd = (e, v) => { if (e._v !== v) { e._v = v; e.textContent = v; } }, gst = (e, v) => { if (e.hidden === !!v) e.hidden = !v; };
const sure = s => { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
export const NEDEN = { oldu: 'Rakip takım tükendi', sure: 'Süre doldu', patladi: 'Bomba patladı', cozuldu: 'Bomba çözüldü' };
export class Hud {
  constructor() { this.nisI = [...$('nis').children]; this.isrT = 0; this.kanA = 0; this.yonL = []; this.msT = 0; this.soh = []; this.olT = []; this.yG = null; this.ipE = ''; this.ipT = 0; this.rk = '#7dff6a'; }
  sifirla() { $('olay').innerHTML = ''; this.kanA = 0; this.yonL.forEach(y => y.e.remove()); this.yonL = []; $('kan').style.opacity = 0; $('flas').style.opacity = 0; this.mesaj('', '', 0); $('sohl').innerHTML = ''; this.ipucu(''); this.ilerleme(null); this.izle(null); }
  can(c, z, k) { const a = $('hC'), b = $('hZ'); yazd(a.children[1], Math.max(0, c)); a.classList.toggle('az', c <= 25); a.querySelector('i').style.width = Math.max(0, c) + '%'; yazd(b.children[1], z); yazd(b.firstChild, k ? 'Zırh, kask' : 'Zırh'); b.querySelector('i').style.width = z + '%'; }
  mermi(id, e, el, sr) { const s = SILAH[id], M = $('mer'); yazd(M.firstElementChild, (s?.ad || '') + (sr ? ', üçlü' : '')); htm(M.children[1], e && !s.menzil ? `${e.m} <small>${s.tekTek ? '/ ' + e.y : e.y > 4 ? '× ' + e.y : e.y ? '<i class="sj"></i>'.repeat(e.y) : 'yedek yok'}</small>` : s?.menzil ? (e?.m ? 'Hazır' : 'Doluyor') : s?.yuva === 4 ? `${el}` : ''); M.classList.toggle('az', !!e && e.m <= s.sar * .2); }
  silahlar(env, sec) { let h = ''; const S = (id, n) => { h += `<div data-id="${id}" data-n="${n}" class="${id === sec ? 'sec' : ''}">${ikon(id)}<span>${String(n)[0]}</span></div>`; }; if (env.bir) S(env.bir.s, 1); if (env.iki) S(env.iki.s, 2); S('bicak', 3); if (env.sok) S('sok', 3); for (const e of ELLER) for (let i = 0; i < (this.dk ? Math.min(1, env.el[e] || 0) : env.el[e] || 0); i++) S(e, this.dk && env.el[e] > 1 ? '4" data-ad="' + env.el[e] : 4); if (env.c4) S('c4', 5); htm($('slh'), h); }
  para(p, dm) { yazd($('par'), dm ? '' : p + ' ₺'); }
  ust(d, saat) { const kal = (d.son - saat) / 1000, k = d.faz === 'kurulu', e = $('sure'); yazd($('skA'), d.mod === 'dm' ? d.dmB : d.sk[0]); yazd($('skS'), d.mod === 'dm' ? d.dmE : d.sk[1]); yazd(e, k ? 'BOMBA' : d.faz === 'bekle' ? '...' : d.faz === 'bitti' ? 'SON' : sure(kal)); e.className = 'sr' + (k ? ' b' : kal < 11 && d.faz !== 'don' ? ' az' : ''); }
  canlar(l, dm) { if (dm) { htm($('cA'), '<b>Sen</b>'); htm($('cS'), '<b>En iyi rakip</b>'); return; } for (const [t, i] of [['A', 'cA'], ['S', 'cS']]) htm($(i), l.filter(p => p.tk === t).sort((a, b) => b.canli - a.canli).map(p => `<i class="${p.canli ? '' : 'o'}"></i>`).join('')); }
  yer(x) { yazd($('yer'), x); } bilgi(x) { yazd($('bil'), x); }
  nisan(aralik, gor) { const n = $('nis'); gst(n, gor); if (!gor) return; const a = Math.round(aralik), I = this.nisI, L = 6, K = 2; const y = (e, l, t, w, h) => { e.style.cssText = `left:${l}px;top:${t}px;width:${w}px;height:${h}px;background:${this.rk}`; }; if (this._na === a && this._nr === this.rk) return; this._na = a; this._nr = this.rk; y(I[0], -a - L, -K / 2, L, K); y(I[1], a, -K / 2, L, K); y(I[2], -K / 2, -a - L, K, L); y(I[3], -K / 2, a, K, L); y(I[4], -1, -1, 2, 2); }
  isaret(k) { const e = $('isr'); e.className = 'p' + (k ? ' k' : ''); this.isrT = k ? .32 : .2; }
  hasar(h, aci) { this.kanA = Math.min(1, this.kanA + .22 + h / 90); if (aci === null) return; const e = document.createElement('i'); $('yonv').appendChild(e); this.yonL.push({ e, a: aci, t: 1.1 }); }
  mesaj(b, s = '', t = 3, r = '') { const m = $('msj'); yazd(m.firstElementChild, b); m.firstElementChild.style.color = r; yazd(m.children[1], s); m.style.opacity = b || s ? 1 : 0; this.msT = t; }
  ipucu(x, t = 0) { if (t) { this.ipT = t; this.ipG = x; } else this.ipE = x; const v = this.ipT > 0 ? this.ipG : this.ipE; htm($('ipu'), v || ''); }
  ilerleme(ad, o) { const e = $('ilr'); gst(e, ad); if (!ad) return; yazd(e.firstElementChild, ad); e.querySelector('i').style.cssText = `width:${Math.min(100, o * 100)}%;transition:none`; }
  olay(o, B) { const e = document.createElement('div'), a = p => p ? `<span class="c${p.tk}">${kac(p.ad)}</span>` : ''; e.innerHTML = `${a(o.k)}${o.k && o.y ? ' + ' + a(o.y) : ''}${ikon(o.s === 'dus' ? 'dus' : o.s)}${o.hs ? ikon('kafa', 'kc') : ''}${a(o.o)}`; if (o.k?.id === B || o.o?.id === B) e.className = 'b'; $('olay').appendChild(e); while ($('olay').children.length > 6) $('olay').firstChild.remove(); setTimeout(() => e.remove(), 6500); }
  sohbet(h) { const p = document.createElement('p'); p.innerHTML = h; $('sohl').appendChild(p); while ($('sohl').children.length > 7) $('sohl').firstChild.remove(); setTimeout(() => p.remove(), 11000); }
  izle(h) { gst($('izl'), h); if (h) htm($('izl'), h); }
  kare(dt, yaw) { if (this.isrT > 0) { this.isrT -= dt; $('isr').style.opacity = Math.min(1, this.isrT * 9); } else if ($('isr').style.opacity !== '0') $('isr').style.opacity = 0; if (this.kanA > 0) { this.kanA = Math.max(0, this.kanA - dt * .9); $('kan').style.opacity = this.kanA; } for (let i = this.yonL.length - 1; i >= 0; i--) { const y = this.yonL[i]; y.t -= dt; if (y.t <= 0) { y.e.remove(); this.yonL.splice(i, 1); continue; } y.e.style.opacity = Math.min(1, y.t * 2); y.e.style.transform = `rotate(${(yaw - y.a) * 180 / Math.PI}deg) translateY(-150px)`; } if (this.msT > 0) { this.msT -= dt; if (this.msT <= 0) $('msj').style.opacity = 0; } if (this.ipT > 0) { this.ipT -= dt; if (this.ipT <= 0) htm($('ipu'), this.ipE || ''); } }
}
/* ---- skor tablosu ---- */
export function skorYaz(d, l, ben, baslik, ek, son) {
  yazd($('skB'), baslik); yazd($('skK'), ek); const st = p => `<tr class="${p.canli || son ? '' : 'o'} ${p.id === ben ? 'ben' : ''}"><td>${kac(p.ad)}</td><td>${p.k}</td><td>${p.a}</td><td>${p.d}</td><td>${p.puan}</td><td>${d.mod === 'dm' || p.gizli ? '' : p.para + ' ₺'}</td><td>${p.bot ? '' : p.ping}</td></tr>`, bs = (ad, r) => `<table><thead><tr><th style="color:${r}">${ad}</th><th>Öldürme</th><th>Asist</th><th>Ölüm</th><th>Puan</th><th>${d.mod === 'dm' ? '' : 'Para'}</th><th>ms</th></tr></thead><tbody>`; const srt = q => q.sort((a, b) => b.puan - a.puan || b.k - a.k);
  htm($('skT'), d.mod === 'dm' ? bs('Oyuncular', 'var(--kum)') + srt(l).map(st).join('') + '</tbody></table>' : ['A', 'S'].map((t, i) => bs(`${TKAD[t]} ${d.sk[i]}`, t === 'A' ? 'var(--a)' : 'var(--s)') + srt(l.filter(p => p.tk === t)).map(st).join('') + '</tbody></table>').join(''));
}
/* ---- mağaza: 5 sütun, sayı tuşları önce sütun sonra satır seçer ---- */
export class Magaza {
  constructor(o) { Object.assign(this, o); this.sec = -1; this.x = innerWidth / 2; this.y = innerHeight / 2; this.uz = null; }
  get acik() { return !$('mag').hidden; }
  ac(env, tk, dm) { this.sec = -1; this.x = innerWidth / 2; this.y = innerHeight * .55; this.ciz(env, tk, dm); $('mag').hidden = false; $('iml').hidden = !!this.dk; this.tasi(0, 0); }
  kapat() { $('mag').hidden = true; $('iml').hidden = true; }
  ciz(env, tk, dm) {
    this.L = magaza(this.tec(), tk); const al = env.al || []; yazd($('mPr'), dm ? 'Ücretsiz' : env.para + ' ₺'); yazd($('mGl'), dm ? '' : `Kaybedersek gelecek tur en az ${Math.min(16000, env.para + (env.kay || 0))} ₺`);
    htm($('mgk'), this.L.map(([tur, l], i) => `<div data-g="${i}"><h3><kbd>${i + 1}</kbd>${TUR_AD[tur]}</h3>${l.map((s, j) => {
      const q = EKIP[s] || SILAH[s], el = q.yuva === 4, f = dm ? 0 : s === 'kask' && env.zirh >= 100 && !env.kask ? 350 : q.fiyat, e = env.bir?.s === s ? env.bir : env.iki?.s === s ? env.iki : null, n = el ? env.el[s] || 0 : 0, var_ = s === 'yelek' ? env.zirh >= 100 : s === 'kask' ? env.kask && env.zirh >= 100 : s === 'kit' ? env.kit : s === 'sok' ? !!env.sok : el ? n >= q.azami : !!e;
      const ia = !dm && al.includes(s) && (el ? n > 0 : s === 'yelek' ? !al.includes('kask') : s === 'sok' ? !!env.sok?.m : !e || e.m === q.sar), dolu = el && !var_ && ELLER.reduce((t, k) => t + (env.el[k] || 0), 0) >= 4;
      return `<div class="mlk"><button class="ml ${var_ ? 'var' : dolu || f > env.para ? 'yok' : ''}" data-al="${s}"><sup>${j + 1}</sup>${ikon(s)}<span class="ad"><span>${q.ad}${n > 1 ? ' ×' + n : ''}</span><em>${var_ ? 'Var' : dm ? '' : f + ' ₺'}</em></span><small>${q.acik}</small></button>${ia ? `<button class="mia" data-ia="${s}">Geri ver</button>` : ''}</div>`;
    }).join('')}</div>`).join(''));
    const D = this.dost(); $('mDs').hidden = !D.length; htm($('mDs'), D.length ? '<h3>Takım</h3>' + D.map(p => `<div><b>${kac(p.ad)}</b><em>${p.para} ₺</em>${ikon(p.bir || p.iki || 'bicak')}</div>`).join('') : ''); this.secG();
  }
  secG() { for (const g of $('mgk').children) g.classList.toggle('sec', +g.dataset.g === this.sec); }
  tus(n) { if (this.sec < 0) { if (n < this.L.length) { this.sec = n; this.secG(); this.dokun(); } return; } const s = this.L[this.sec][1][n]; if (s) this.al(s); if (this.L[this.sec][0] !== 'el') this.sec = -1; this.secG(); }
  geri() { if (this.sec >= 0) { this.sec = -1; this.secG(); return true; } return false; }
  tasi(dx, dy) { this.x = Math.max(2, Math.min(innerWidth - 4, this.x + dx)); this.y = Math.max(2, Math.min(innerHeight - 4, this.y + dy)); $('iml').style.transform = `translate(${this.x}px,${this.y}px)`; const e = document.elementFromPoint(this.x, this.y)?.closest?.('[data-al],[data-ia]') || null; if (e !== this.uz) { this.uz?.classList.remove('uz'); this.uz = e; e?.classList.add('uz'); } }
  tik() { this.bas(document.elementFromPoint(this.x, this.y)); }
  bas(h) { const e = h?.closest?.('[data-al],[data-ia]'); if (!e) return; if (e.dataset.ia) this.iade(e.dataset.ia); else this.al(e.dataset.al); }
}
/* ---- radar ---- */
export class Radar {
  constructor(m, kok) { this.c = $('rad').getContext('2d'); this.r = m.radar; this.m = m; this.im = this.r.kat.map((_, i) => { const g = new Image(); g.src = `${kok}r_${m.ad}${this.r.kat.length > 1 ? '_' + i : ''}.webp`; return g; }); }
  ciz(x, y, z, yaw, noktalar, c4, hedef) {
    const c = this.c, W = 424, r = this.r, O = Math.max(5.4, Math.min(8.4, 400 / Math.max(r.w, r.h) * r.o)); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, W); c.translate(W / 2, W / 2); c.rotate(yaw); c.scale(O / r.o, O / r.o); const k = r.kat.length > 1 && y > r.kat[0] - .3 ? 1 : 0; for (let i = 0; i < this.im.length; i++) { const g = this.im[i]; if (!g.complete || !g.naturalWidth) continue; c.globalAlpha = i === k ? 1 : .28; c.drawImage(g, -(x - r.x) * r.o, -(z - r.z) * r.o); } c.globalAlpha = 1;
    const P = (wx, wz, kes) => { const dx = (wx - x) * O, dz = (wz - z) * O, cs = Math.cos(yaw), sn = Math.sin(yaw); let a = dx * cs - dz * sn, b = dx * sn + dz * cs; const d = Math.hypot(a, b), mx = W / 2 - 20; if (kes && d > mx) { a *= mx / d; b *= mx / d; } return [a, b, d]; };
    c.setTransform(1, 0, 0, 1, W / 2, W / 2); c.textAlign = 'center'; c.textBaseline = 'middle'; for (const h of hedef) { const [a, b] = P((h.k[0] + h.k[2]) / 2, (h.k[1] + h.k[3]) / 2, true); c.font = '700 40px Sten,Sai,sans-serif'; c.fillStyle = 'rgba(20,24,16,.75)'; c.fillText(h.ad, a + 2, b + 3); c.fillStyle = h.ad === 'A' ? '#f08a3c' : '#62b1ea'; c.fillText(h.ad, a, b + 1); }
    if (c4) { const [a, b] = P(c4.x, c4.z, true); c.fillStyle = c4.yan ? '#ef5a43' : '#f2c14e'; c.fillRect(a - 9, b - 7, 18, 14); c.strokeStyle = '#14180f'; c.lineWidth = 3; c.strokeRect(a - 9, b - 7, 18, 14); }
    for (const n of noktalar) { const [a, b, d] = P(n.x, n.z, n.dost); if (!n.dost && d > W / 2 - 8) continue; c.save(); c.translate(a, b); c.globalAlpha = n.al ?? 1; if (n.olu) { c.strokeStyle = n.r; c.lineWidth = 5; c.beginPath(); c.moveTo(-8, -8); c.lineTo(8, 8); c.moveTo(8, -8); c.lineTo(-8, 8); c.stroke(); } else { c.rotate(yaw - n.yaw); c.fillStyle = n.r; c.strokeStyle = '#14180f'; c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 10, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.moveTo(-6, -11); c.lineTo(0, -20); c.lineTo(6, -11); c.fill(); const dy = n.y - y; if (Math.abs(dy) > 2.2) { c.rotate(n.yaw - yaw); c.fillStyle = '#14180f'; c.beginPath(); const s = dy > 0 ? -1 : 1; c.moveTo(-5, -2 * s); c.lineTo(5, -2 * s); c.lineTo(0, 5 * s); c.fill(); } } c.restore(); }
    c.fillStyle = '#fff'; c.strokeStyle = '#14180f'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, -15); c.lineTo(10, 11); c.lineTo(0, 5); c.lineTo(-10, 11); c.closePath(); c.fill(); c.stroke();
  }
}
