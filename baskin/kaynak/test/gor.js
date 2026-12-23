import * as T from 'three'; import { Harita, ORT, cizici, KOK } from '../src/cizim.js';
KOK.v = '/varlik/'; const cv = document.querySelector('canvas'), r = cizici(cv, { sakla: 1 }), kam = new T.PerspectiveCamera(75, 16 / 9, 0.05, 400), sah = new T.Scene(); let h;
window.yukle = async ad => { h = await Harita.yukle(ad); sah.clear(); sah.add(h.kok); h.uygula(); FER.value = .3 / h.m.pozlama; return true; };
window.cek = (x, y, z, yaw, pitch, w = 960, hh = 540, fov = 75, poz) => { r.setSize(w, hh, false); CIZGI.en.value.set(3.2 / w, 3.2 / hh); kam.aspect = w / hh; kam.fov = T.MathUtils.radToDeg(2 * Math.atan(Math.tan(T.MathUtils.degToRad(fov) / 2) / Math.max(1, 1))) ; kam.updateProjectionMatrix(); kam.rotation.order = 'YXZ'; kam.rotation.set(pitch, yaw, 0); kam.position.set(x, y, z); ORT.uKam.value.set(x, y, z); if (poz) ORT.uPoz.value = poz; r.clear(); r.render(sah, kam); return cv.toDataURL('image/jpeg', 0.9); };

import { Elde } from '../src/elde.js'; import { OyuncuGor } from '../src/oyuncu.js'; import { SILAH } from '../src/ayar.js'; import { FER, CIZGI } from '../src/model.js';
let el, og = [];
window.elde = (id, x, y, z, yaw, pitch, an, t, tk = 'A', w = 800, hh = 450, kisiler = [], ek = {}) => { el ||= new Elde(); el.takim(tk); const f = 1 / 60; el.sec(id); el.an = null; el.tep = 0; const o = { hiz: 0, yer: true, dx: 0, dy: 0, harita: h, x, y, z, cuk: 0, zum: false, ...ek }; el.isB = 0; el.isT = 0; for (let i = 0; i < 20; i++) el.guncelle(f, o); if (an === 'ates') { el.ates(SILAH[id]); el.guncelle(.004, o); } else if (an) { el.oyna(an, 1, ek.ek); el.guncelle(t, o); }
  og.forEach(g => g.yoket()); og = kisiler.map(k => { const g = new OyuncuGor(sah, k.tk); g.silah(k.s); const d = { yaw: 0, pitch: 0, cuk: 0, yer: true, vx: 0, vz: 0, canli: true, ...k }; g.faz = k.faz || 0; for (let i = 0; i < 40; i++) g.guncelle(d, f, h); return g; }); ORT.uGn.value = kisiler.length; kisiler.forEach((k, i) => ORT.uG.value[i].set(k.x, k.y, k.z, k.cuk ? 1.3 : 1.8));
  cek(x, y, z, yaw, pitch, w, hh, 74); r.clearDepth(); el.kam.aspect = w / hh; el.kam.updateProjectionMatrix(); const s = ORT.uKam.value.clone(), g0 = ORT.uGun.value.clone(); ORT.uKam.value.set(0, 0, 0); ORT.uGun.value.applyQuaternion(kam.quaternion.clone().invert()); r.render(el.sah, el.kam); ORT.uKam.value.copy(s); ORT.uGun.value.copy(g0); return cv.toDataURL('image/jpeg', .9); };
window.hazir = true;

// Duman denemesi: sisKur(x,y,z,saniye,tk) ekler, sisDel/sisPat uygular, sisCek kare alır
import { Sis } from '../src/sis.js'; import { SisCiz } from '../src/sisciz.js'; import { Dunya } from '../src/world.js';
let sc, wd, sl = [];
window.sisKur = (x, y, z, sn = 2, tk) => { sc ||= new SisCiz(sah); wd ||= new Dunya(h.m.carp); const s = new Sis(wd, x, y, z); for (let t = 0; t < sn; t += 1 / 60) s.ilerle(1 / 60); const t0 = performance.now(); sc.ekle(s, h, tk); sl.push(s); return [s.k.l.length, +(performance.now() - t0).toFixed(1)]; };
window.sisIler = (sn, kal) => { for (let t = 0; t < sn; t += 1 / 60) for (const s of sl) s.ilerle(1 / 60, kal); for (const s of sl) sc.degisti(s); };
window.sisDel = (...a) => sl.map(s => s.del(...a)); window.sisPat = (...a) => sl.forEach(s => s.patlat(...a)); window.sisBit = () => { for (const s of sl) sc?.sil(s); sl = []; };
window.sisCek = (x, y, z, yaw, pitch, w = 960, hh = 540, fov = 75, kal = 3) => { cek(x, y, z, yaw, pitch, w, hh, fov); r.setSize(w, hh, false); const v = sc.hazirla(r, kam, w, hh, kal); r.clear(); r.render(sah, kam); return cv.toDataURL('image/jpeg', .92); };
window.kisiler = l => { og.forEach(g => g.yoket()); og = l.map(k => { const g = new OyuncuGor(sah, k.tk); g.silah(k.s || 'kurt'); const d = { yaw: 0, pitch: 0, cuk: 0, yer: true, vx: 0, vz: 0, canli: true, ...k }; for (let i = 0; i < 40; i++) g.guncelle(d, 1 / 60, h, k.uz); g.cizgi(k.cz || null); g.guncelle(d, 1 / 60, h, k.uz); return g; }); };
window.harBak = () => ({ g: ORT.uGun.value.toArray(), alim: h.m.alim, hedef: h.m.hedef });
window.duzen = D => { h.duzenle(null); h.duzenle({ h: h.m.ad, z: h.m0 ? window.ozu(h.m0) : window.ozu(h.m), k: [], y: [], ...D }); return cek(...D.bak, 960, 540); }; import { ozu } from '../src/duzen.js'; window.ozu = ozu;
