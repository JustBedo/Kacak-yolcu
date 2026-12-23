// Teçhizat ekranı: satın alma menüsünde görünecek silahlar, kaplamalar ve bıçak. Hepsi açık, para ya da kutu yok.
import * as T from 'three';
import { ORT } from './cizim.js';
import { silahGeo, modelMal, modelId } from './model.js';
import { SILAH, KAP, BICAK, KAPLI, TUR_AD, havuz } from './ayar.js';
import { $, ikon, htm } from './arayuz.js';
const TUR = ['tab', 'orta', 'tuf', 'bic'], ADT = { tab: 'Tabanca', orta: 'Orta sınıf', tuf: 'Tüfek', bic: 'Bıçak' };
export class Tec {
  constructor(app) {
    this.app = app; this.tk = 'A'; this.tur = 'tuf'; this.sil = 'kurt'; this.sah = new T.Scene(); this.kam = new T.PerspectiveCamera(26, 16 / 9, .01, 20); this.mal = modelMal(3); this.ag = new T.Mesh(silahGeo('bicak').geo, this.mal); this.ag.frustumCulled = false; this.sah.add(this.ag); this.a = .55; this.b = .16; this.va = 0; this.t = 0; const u = this.mal.uniforms; u.uAu.value.set(.82, .86, .92); u.uAd.value.set(.40, .37, .33); u.uGr.value.set(2, 1.85, 1.6); u.uSv.value = 1;
    const k = $('tec'); k.addEventListener('click', e => this.tikla(e)); const o = $('tcO'); o.addEventListener('pointerdown', e => { this.su = [e.clientX, e.clientY]; o.setPointerCapture(e.pointerId); }); o.addEventListener('pointermove', e => { if (!this.su) return; this.a -= (e.clientX - this.su[0]) * .01; this.b = Math.max(-.9, Math.min(.9, this.b + (e.clientY - this.su[1]) * .008)); this.va = 0; this.t = -3; this.su = [e.clientX, e.clientY]; }); for (const t of ['pointerup', 'pointercancel']) o.addEventListener(t, () => { this.su = null; });
  }
  get acik() { return !$('tec').hidden; }
  ac(tk) { if (tk) this.tk = tk; if (this.sil !== 'bicak' && SILAH[this.sil].tk && SILAH[this.sil].tk !== this.tk) this.sec(this.liste()[0]); this.ciz(); $('tec').hidden = false; document.body.classList.add('tca'); }
  kapat() { $('tec').hidden = true; document.body.classList.remove('tca'); }
  liste() { return this.tur === 'bic' ? ['bicak', 'sok'] : havuz(this.tur, this.tk); }
  sec(s) { this.sil = s; this.a = .55; this.b = .16; this.t = 0; }
  tikla(e) {
    const b = e.target.closest('button'); if (!b) return; const A = this.app, d = b.dataset; A.ses.cal('tikla', { g: .6, duz: 1 }); if (b.id === 'tcK') return this.kapat();
    if (d.tk) { this.tk = d.tk; if (!this.liste().includes(this.sil)) this.sec(this.liste().find(s => A.tec[this.tk][this.tur]?.includes(s)) || this.liste()[0]); } else if (d.tur) { this.tur = d.tur; if (!this.liste().includes(this.sil)) this.sec(d.tur === 'bic' ? 'bicak' : A.tec[this.tk][d.tur][d.tur === 'tuf' ? 1 : 0]); }
    else if (d.s) this.sec(d.s); else if (d.b !== undefined) A.koz.b = d.b; else if (d.k !== undefined) { const v = +d.k; if (v) A.koz.k[this.sil] = v; else delete A.koz.k[this.sil]; } else if (d.hep !== undefined) { const v = A.koz.k[this.sil] || 0; for (const s of KAPLI) if (v) A.koz.k[s] = v; else delete A.koz.k[s]; this.not = 'Bütün silahlara uygulandı'; } else if (d.m !== undefined) this.menu();
    A.tecKaydet(); this.ciz();
  }
  // Satın alma menüsüne ekle / çıkar: her türden 5 silah, ilk tabanca sabit
  menu() { const l = this.app.tec[this.tk][this.tur], i = l.indexOf(this.sil); if (i >= 0) return; const j = l.length - 1, cik = l[j]; l.splice(j, 1); l.splice(this.tur === 'tab' ? 1 : 0, 0, this.sil); this.not = `${SILAH[this.sil].ad} eklendi, ${SILAH[cik].ad} çıktı`; }
  ciz() {
    const A = this.app, t = A.tec[this.tk], bic = this.tur === 'bic', S = SILAH[this.sil], l = this.liste(), m = t[this.tur] || []; for (const b of $('tcT').children) b.classList.toggle('sec', b.dataset.tk === this.tk); $('tcT').hidden = bic; for (const b of $('tcU').children) b.classList.toggle('sec', b.dataset.tur === this.tur);
    htm($('tcL'), bic ? Object.keys(BICAK).map(b => `<button data-b="${b}" class="${A.koz.b === b && this.sil === 'bicak' ? 'sec' : ''}"><span>${BICAK[b]}</span></button>`).join('') + `<button data-s="sok" class="${this.sil === 'sok' ? 'sec' : ''}">${ikon('sok')}<span>Şok</span></button>` : l.map(s => `<button data-s="${s}" class="${s === this.sil ? 'sec' : ''}">${ikon(s)}<span>${SILAH[s].ad}</span>${m.includes(s) ? '<em>Menüde</em>' : ''}</button>`).join(''));
    if (bic && this.sil !== 'sok') this.sil = 'bicak'; const k = A.koz.k[this.sil] || 0; $('tcA').textContent = this.sil === 'bicak' ? BICAK[A.koz.b] : S.ad; $('tcB').textContent = this.sil === 'bicak' ? '' : S.acik;
    const c = (a, v, q) => `<div><span>${a}</span><b>${v}</b><i style="width:${Math.min(100, Math.max(4, q * 100))}%"></i></div>`; htm($('tcI'), S.rpm && S.yuva < 3 ? c('Hasar', S.sacma ? `${S.hasar} × ${S.sacma}` : S.hasar, S.sacma ? 1 : S.hasar / 115) + c('Zırh delme', '%' + Math.round(S.zirh * 100), S.zirh) + c('Atış hızı', S.rpm + '/dk', S.rpm / 860) + c('Şarjör', S.sar, S.sar / 60) + c('Yürüyüş', S.hiz, (S.hiz - 130) / 120) : '');
    const v = $('tcM'); v.hidden = bic; if (!bic) { const i = m.includes(this.sil); v.disabled = i; v.textContent = i ? 'Satın alma menüsünde' : 'Satın alma menüsüne ekle'; } $('tcF').textContent = bic ? '' : `${S.fiyat} ₺`; $('tcN').textContent = this.not || ''; this.not = '';
    htm($('tcP'), KAP.map((a, i) => `<button data-k="${i}" class="${i === k ? 'sec' : ''}" aria-label="${a}"><i ${i ? `style="background-position:${(i - 1) % 4 * 100 / 3}% ${Math.floor((i - 1) / 4) * 50}%"` : 'class="fb"'}></i><span>${a}</span></button>`).join('')); $('tcH').hidden = !KAPLI.includes(this.sil);
  }
  // Ortadaki dönen model
  kare(dt, r) {
    const id = modelId(this.sil, this.app.koz.b), g = silahGeo(id); if (this.ag.geometry !== g.geo) { this.ag.geometry = g.geo; if (!g.geo.boundingBox) g.geo.computeBoundingBox(); } this.mal.uniforms.uKap.value = this.app.koz.k[this.sil] || 0; this.t += dt; if (!this.su && this.t > 0) this.a += dt * .35;
    const b = g.geo.boundingBox, cx = (b.min.x + b.max.x) / 2, cy = (b.min.y + b.max.y) / 2, cz = (b.min.z + b.max.z) / 2, o = $('tcO').getBoundingClientRect(), W = innerWidth, H = innerHeight, L = Math.max(b.max.z - b.min.z, (b.max.y - b.min.y) * 1.5); const K = this.kam; K.aspect = W / H; const tv = Math.tan(K.fov * Math.PI / 360), d = L * .62 / (tv * Math.min(o.width / H, o.height / H * 1.9)) + .1; K.position.set(cx + Math.sin(this.a + Math.PI / 2) * Math.cos(this.b) * d, cy + Math.sin(this.b) * d, cz + Math.cos(this.a + Math.PI / 2) * Math.cos(this.b) * d); K.lookAt(cx, cy, cz); K.setViewOffset(W, H, W / 2 - (o.left + o.width / 2), H / 2 - (o.top + o.height / 2), W, H);
    const U = ['uKam', 'uGun', 'uSisA'].map(q => ORT[q].value.clone()), p = ORT.uPoz.value, n = ORT.uIn.value; ORT.uKam.value.copy(K.position); ORT.uGun.value.set(.5, .75, .45).normalize(); ORT.uSisA.value.set(100, 200); ORT.uPoz.value = 1; ORT.uIn.value = 0; r.setClearColor(0x20271a, 1); r.clear(); r.render(this.sah, K); ['uKam', 'uGun', 'uSisA'].forEach((q, i) => ORT[q].value.copy(U[i])); ORT.uPoz.value = p; ORT.uIn.value = n;
  }
}
