// Ekrandaki göstergeler ve menü parçaları.
import { SILAH, SIL, EKIP, ELLER, TUR_AD, magaza, MOD, tkAd } from './ayar.js';
export const $ = i => document.getElementById(i);
export const kac = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const IK = [...SIL, 'kafa', 'dus', 'yelek', 'kask', 'kit', 'duvar', 'sisli', 'korlu', 'durbunsuz'], IS = 8, IA = 7;
export const ikon = (id, ek = '') => { const i = Math.max(0, IK.indexOf(id)); return `<span class="ik ${ek}" style="background-position:${i % IS * 100 / (IS - 1)}% ${Math.floor(i / IS) * 100 / (IA - 1)}%"></span>`; };
export const htm = (e, v) => { if (e._v !== v) { e._v = v; e.innerHTML = v; } };
const yazd = (e, v) => { if (e._v !== v) { e._v = v; e.textContent = v; } }, gst = (e, v) => { if (e.hidden === !!v) e.hidden = !v; };
const sure = s => { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
export const NEDEN = { oldu: 'Rakip takım tükendi', sure: 'Süre doldu', patladi: 'Bomba patladı', cozuldu: 'Bomba çözüldü', kule: 'Rakip bitti, kule alındı', kuleS: 'Süre dolduğunda kule onlardaydı', kuleyok: 'Rakip kuleyi zamanında alamadı', sahip: 'Kuleyi kimse almadı, arena onların tarafında' };
export class Hud {
  constructor() { this.nisI = [...$('nis').children]; this.isrT = 0; this.kanA = 0; this.yonL = []; this.msT = 0; this.soh = []; this.olT = []; this.yG = null; this.ipE = ''; this.ipT = 0; this.rk = '#7dff6a'; }
  sifirla() { $('olay').innerHTML = ''; this.kanA = 0; this.yonL.forEach(y => y.e.remove()); this.yonL = []; $('kan').style.opacity = 0; $('flas').style.opacity = 0; this.mesaj('', '', 0); $('sohl').innerHTML = ''; this.arenalar(null); this.kartlar(null); this.ipucu(''); this.ilerleme(null); this.izle(null); }
  can(c, z, k) { const a = $('hC'), b = $('hZ'); yazd(a.children[1], Math.max(0, c)); a.classList.toggle('az', c <= 25); a.querySelector('i').style.width = Math.max(0, c) + '%'; yazd(b.children[1], z); yazd(b.firstChild, k ? 'Zırh, kask' : 'Zırh'); b.querySelector('i').style.width = z + '%'; }
  mermi(id, e, el, sr) { const s = SILAH[id], M = $('mer'); yazd(M.firstElementChild, (s?.ad || '') + (sr ? ', üçlü' : '')); htm(M.children[1], e && !s.menzil ? `${e.m} <small>${s.tekTek ? '/ ' + e.y : e.y > 4 ? '× ' + e.y : e.y ? '<i class="sj"></i>'.repeat(e.y) : 'yedek yok'}</small>` : s?.menzil ? (e?.m ? 'Hazır' : 'Doluyor') : s?.yuva === 4 ? `${el}` : ''); M.classList.toggle('az', !!e && e.m <= s.sar * .2); }
  silahlar(env, sec) { let h = ''; const S = (id, n) => { h += `<div data-id="${id}" data-n="${n}" class="${id === sec ? 'sec' : ''}">${ikon(id)}<span>${String(n)[0]}</span></div>`; }; if (env.bir) S(env.bir.s, 1); if (env.iki) S(env.iki.s, 2); S('bicak', 3); if (env.sok) S('sok', 3); for (const e of ELLER) for (let i = 0; i < (this.dk ? Math.min(1, env.el[e] || 0) : env.el[e] || 0); i++) S(e, this.dk && env.el[e] > 1 ? '4" data-ad="' + env.el[e] : 4); if (env.c4) S('c4', 5); htm($('slh'), h); }
  // Para, Silah yarışı'nda seviye
  para(h, yr) { const e = $('par'); e.classList.toggle('yr', !!yr); htm(e, h); }
  ust(d, saat) { const kal = (d.son - saat) / 1000, k = d.faz === 'kurulu', e = $('sure'); yazd($('skA'), d.gA ?? d.sk[0]); yazd($('skS'), d.gS ?? d.sk[1]); yazd(e, k ? 'BOMBA' : d.faz === 'bekle' ? '...' : d.faz === 'bitti' ? 'SON' : sure(kal)); e.className = 'sr' + (k ? ' b' : kal < 11 && d.faz !== 'don' ? ' az' : ''); }
  // ad: tur yoksa iki yana yazılacak adlar
  // Üstteki oyuncu kartları. Can ve silah yalnızca kendi takımı için gösterilir
  canlar(l, ad, o = {}) { $('sag2').classList.toggle('kr', !ad); if (ad) { htm($('cA'), `<b>${kac(ad[0])}</b>`); htm($('cS'), `<b>${kac(ad[1])}</b>`); return; } for (const [t, i] of [['A', 'cA'], ['S', 'cS']]) htm($(i), l.filter(p => p.tk === t).map(p => { const b = p.tk === o.tk || !o.tk; return `<i class="${p.canli ? '' : 'o'}${p.id === o.ben ? ' ben' : ''}" style="--r:${b ? o.renk?.(p) || 'transparent' : 'transparent'}"><em>${p.canli ? kac([...p.ad.replace(/^BOT /, '')][0]?.toLocaleUpperCase('tr') || '?') : ikon('kafa')}</em>${b && p.canli ? `<u style="width:${Math.max(4, Math.min(100, p.can))}%" class="${p.can < 35 ? 'az' : ''}"></u>${o.don && (p.bir || p.iki) ? ikon(p.bir || p.iki, 'krs') : ''}` : ''}</i>`; }).join('')); }
  yer(x) { yazd($('yer'), x); } bilgi(x) { yazd($('bil'), x); }
  nisan(aralik, gor) { const n = $('nis'); gst(n, gor); if (!gor) return; const a = Math.round(aralik), I = this.nisI, L = 6, K = 2; const y = (e, l, t, w, h) => { e.style.cssText = `left:${l}px;top:${t}px;width:${w}px;height:${h}px;background:${this.rk}`; }; if (this._na === a && this._nr === this.rk) return; this._na = a; this._nr = this.rk; y(I[0], -a - L, -K / 2, L, K); y(I[1], a, -K / 2, L, K); y(I[2], -K / 2, -a - L, K, L); y(I[3], -K / 2, a, K, L); y(I[4], -1, -1, 2, 2); }
  isaret(k) { const e = $('isr'); e.className = 'p' + (k ? ' k' : ''); this.isrT = k ? .32 : .2; }
  hasar(h, aci) { this.kanA = Math.min(1, this.kanA + .22 + h / 90); if (aci === null) return; const e = document.createElement('i'); $('yonv').appendChild(e); this.yonL.push({ e, a: aci, t: 1.1 }); }
  mesaj(b, s = '', t = 3, r = '') { const m = $('msj'); yazd(m.firstElementChild, b); m.firstElementChild.style.color = r; yazd(m.children[1], s); m.style.opacity = b || s ? 1 : 0; this.msT = t; }
  ipucu(x, t = 0) { if (t) { this.ipT = t; this.ipG = x; } else this.ipE = x; const v = this.ipT > 0 ? this.ipG : this.ipE; htm($('ipu'), v || ''); }
  ilerleme(ad, o) { const e = $('ilr'); gst(e, ad); if (!ad) return; yazd(e.firstElementChild, ad); e.querySelector('i').style.cssText = `width:${Math.min(100, o * 100)}%;transition:none`; }
  olay(o, B) { const e = document.createElement('div'), a = p => p ? `<span class="c${p.tk}">${kac(p.ad)}</span>` : ''; e.innerHTML = `${a(o.k)}${o.k && o.y ? ' + ' + a(o.y) : ''}${ikon(o.s === 'dus' ? 'dus' : o.s)}${o.hs ? ikon('kafa', 'kc') : ''}${a(o.o)}`; if (o.k?.id === B || o.o?.id === B) e.className = 'b'; $('olay').appendChild(e); while ($('olay').children.length > 6) $('olay').firstChild.remove(); setTimeout(() => e.remove(), 6500); }
  sohbet(h) { const p = document.createElement('p'); p.innerHTML = h; $('sohl').appendChild(p); while ($('sohl').children.length > 7) $('sohl').firstChild.remove(); setTimeout(() => p.remove(), 11000); }
  // Hücum şeridi: soldaki arenalar Batı'nın, sağdakiler Doğu'nun, ortadaki oynanan. o: kule alınırken ilerleme
  arenalar(e, l, o) { const k = $('hcm'); gst(k, e); if (!e) return; htm(k, l.map((a, i) => `<i class="${i < e.ar ? 'a' : i > e.ar ? 's' : 'o' + (e.kule || '')}"></i>`).join('')); const q = k.children[e.ar]; if (q) q.style.background = e.al ? `linear-gradient(90deg,var(--${e.al.tk.toLowerCase()}) ${(o * 100).toFixed(0)}%,var(--ok) 0)` : ''; }
  // Geri alma kartları
  kartlar(l, n, dk) { const k = $('krt'); gst(k, l); if (!l) return; htm(k, `<p>${dk ? 'Kartına dokun' : 'Kartını seç'}</p><div>${l.map(([ad, es], i) => `<button data-k="${i}" class="${i === n ? 'sec' : ''}"><b>${dk ? '' : `<kbd>${i + 1}</kbd>`}${kac(ad)}</b><span>${es.map(s => ikon(s)).join('')}</span></button>`).join('')}</div>`); }
  izle(h) { gst($('izl'), h); if (h) htm($('izl'), h); }
  kare(dt, yaw) { if (this.isrT > 0) { this.isrT -= dt; $('isr').style.opacity = Math.min(1, this.isrT * 9); } else if ($('isr').style.opacity !== '0') $('isr').style.opacity = 0; if (this.kanA > 0) { this.kanA = Math.max(0, this.kanA - dt * .9); $('kan').style.opacity = this.kanA; } for (let i = this.yonL.length - 1; i >= 0; i--) { const y = this.yonL[i]; y.t -= dt; if (y.t <= 0) { y.e.remove(); this.yonL.splice(i, 1); continue; } y.e.style.opacity = Math.min(1, y.t * 2); y.e.style.transform = `rotate(${(yaw - y.a) * 180 / Math.PI}deg) translateY(-150px)`; } if (this.msT > 0) { this.msT -= dt; if (this.msT <= 0) $('msj').style.opacity = 0; } if (this.ipT > 0) { this.ipT -= dt; if (this.ipT <= 0) htm($('ipu'), this.ipE || ''); } }
}
/* ---- skor tablosu ---- */
export function skorYaz(d, l, ben, baslik, ek, son) {
  const M = MOD[d.mod] || MOD.bomba, yr = d.mod === 'yaris', ug = yr ? 'Seviye' : M.para ? 'Para' : ''; yazd($('skB'), baslik); yazd($('skK'), ek); const st = p => `<tr class="${p.canli || son ? '' : 'o'} ${p.id === ben ? 'ben' : ''}"><td>${p.renk ? `<i class="rnk" style="background:${p.renk}"></i>` : ''}${kac(p.ad)}</td><td>${p.k}</td><td>${p.a}</td><td>${p.d}</td><td>${p.puan}</td><td>${yr ? p.sv + 1 : !ug || p.gizli ? '' : p.para + ' ₺'}</td><td>${p.bot ? '' : p.ping}</td></tr>`, bs = (ad, r) => `<table><thead><tr><th style="color:${r}">${ad}</th><th>Öldürme</th><th>Asist</th><th>Ölüm</th><th>Puan</th><th>${ug}</th><th>ms</th></tr></thead><tbody>`; const srt = q => q.sort((a, b) => (yr ? b.sv - a.sv || b.svk - a.svk : 0) || b.puan - a.puan || b.k - a.k);
  htm($('skT'), M.ffa ? bs('Oyuncular', 'var(--kum)') + srt(l).map(st).join('') + '</tbody></table>' : ['A', 'S'].map((t, i) => bs(tkAd(t, d.mod) + (yr ? '' : ' ' + d.sk[i]), t === 'A' ? 'var(--a)' : 'var(--s)') + srt(l.filter(p => p.tk === t)).map(st).join('') + '</tbody></table>').join(''));
}
/* ---- mağaza: 5 sütun, sayı tuşları önce sütun sonra satır seçer ---- */
export class Magaza {
  constructor(o) { Object.assign(this, o); this.sec = -1; this.x = innerWidth / 2; this.y = innerHeight / 2; this.uz = null; }
  get acik() { return !$('mag').hidden; }
  ac(env, tk, dm) { this.sec = -1; this.x = innerWidth / 2; this.y = innerHeight * .55; this.ciz(env, tk, dm); $('mag').hidden = false; $('iml').hidden = !!this.dk; this.tasi(0, 0); }
  kapat() { $('mag').hidden = true; $('iml').hidden = true; }
  ciz(env, tk, dm) {
    this.L = magaza(this.tec(), tk); const al = env.al || []; yazd($('mPr'), dm ? 'Ücretsiz' : env.para + ' ₺'); yazd($('mGl'), dm ? '' : `Kaybedersek gelecek tur en az ${Math.min(this.azami, env.para + (env.kay || 0))} ₺`);
    htm($('mgk'), this.L.map(([tur, l], i) => `<div data-g="${i}"><h3><kbd>${i + 1}</kbd>${TUR_AD[tur]}</h3>${l.map((s, j) => {
      const q = EKIP[s] || SILAH[s], el = q.yuva === 4, f = dm ? 0 : s === 'kask' && env.zirh >= 100 && !env.kask ? 350 : q.fiyat, e = env.bir?.s === s ? env.bir : env.iki?.s === s ? env.iki : null, n = el ? env.el[s] || 0 : 0, var_ = s === 'yelek' ? env.zirh >= 100 : s === 'kask' ? env.kask && env.zirh >= 100 : s === 'kit' ? env.kit : s === 'sok' ? !!env.sok : el ? n >= q.azami : !!e;
      const ia = !dm && al.includes(s) && (el ? n > 0 : s === 'yelek' ? !al.includes('kask') : s === 'sok' ? !!env.sok?.m : !e || e.m === q.sar), dolu = el && !var_ && ELLER.reduce((t, k) => t + (env.el[k] || 0), 0) >= this.elAz;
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
