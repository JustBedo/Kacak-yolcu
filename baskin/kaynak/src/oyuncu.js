// Diğer oyuncuların görünümü: kodla yürüyen iskelet (iki kemikli ters kinematik).
import * as T from 'three';
import { silahGeo, modelMal, isikla, modelId, cizgiMal, GOVDE_GLSL } from './model.js';
import { govdeGeo, KEMIK } from './govde.js';
import { DERIN, derinMal } from './cizim.js';
import { SILAH } from './ayar.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), lerp = (a, b, t) => a + (b - a) * t, kis = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), yum = t => t * t * (3 - 2 * t);
const m1 = new T.Matrix4(), m2 = new T.Matrix4(), q1 = new T.Quaternion(), BIR = V(1, 1, 1), YUK = V(0, 1, 0), e1 = new T.Euler();
const a1 = V(), a2 = V(), a3 = V(), a4 = V();
// a -> hedef b, uzunluklar l1,l2, dirsek yönü p. Orta eklemi j'ye yazar, b'yi erişime kırpar.
function ik(a, b, l1, l2, p, j) { a1.subVectors(b, a); let d = a1.length(); const mx = (l1 + l2) * .999; if (d > mx) { a1.multiplyScalar(mx / d); b.addVectors(a, a1); d = mx; } a1.normalize(); const c = kis((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1), s = Math.sqrt(1 - c * c); a2.copy(p).addScaledVector(a1, -p.dot(a1)).normalize(); return j.copy(a).addScaledVector(a1, l1 * c).addScaledVector(a2, l1 * s); }
function kemik(M, a, b, on) { a3.subVectors(b, a).normalize(); if (on) { a4.crossVectors(on, a3).normalize(); a2.crossVectors(a4, a3).normalize(); m1.makeBasis(a4, a3, a2); m1.setPosition(a); M.copy(m1); } else { q1.setFromUnitVectors(YUK, a3); M.compose(a, q1, BIR); } }
const derin = (g, k, u, gv) => { const m = new T.Mesh(g, derinMal(k, u, gv)); m.frustumCulled = false; m.matrixAutoUpdate = false; m.layers.set(DERIN); return m; };
export class OyuncuGor {
  constructor(sahne, tk) { this.sahne = sahne; this.kok = new T.Group(); this.kok.matrixAutoUpdate = false; this.faz = Math.random(); this.tk = null; this.takim(tk); this.sm = modelMal(3); this.sil = new T.Mesh(silahGeo('bicak').geo, this.sm); this.sil.frustumCulled = false; this.sil.matrixAutoUpdate = false; this.silId = this.mid = 'bicak'; this.silD = derin(this.sil.geometry, 3, this.sm.uniforms.uK); this.silD.matrix = this.sil.matrix; this.kok.add(this.sil, this.silD); sahne.add(this.kok); this.vx = this.vz = 0; this.cuk = 0; this.yon = 0; this.hava = 0; this.ol = 0; this.tep = 0; this.dol = 0; this.namlu = V(); this.gor = true; this.isT = 0; this.zx = 0; this.sil2 = 0; }
  takim(tk) {
    if (tk === this.tk) return; this.tk = tk; this.uz = false; const g = govdeGeo(tk); if (this.mesh) { this.mesh.geometry = this.derM.geometry = this.cz.geometry = g; return; }
    this.mal = modelMal(KEMIK, { govde: 1 }); const u = this.mal.uniforms.uK, M = m => { m.frustumCulled = false; m.matrixAutoUpdate = false; return m; }; this.mesh = M(new T.Mesh(g, this.mal)); this.derM = derin(g, KEMIK, u, GOVDE_GLSL); this.cz = M(new T.Mesh(g, cizgiMal(KEMIK, u))); this.cz.visible = false; this.kok.add(this.mesh, this.derM, this.cz);
  }
  // Takım çizgisinin rengi; null ise çizgi yok
  cizgi(r) { if (r === this.czR) return; this.czR = r; if (r) this.cz.material.uniforms.uR.value.setStyle(r, T.LinearSRGBColorSpace); }
  // Uzaktaki oyuncu sade modelle çizilir
  ayrinti(uz) { if (uz === this.uz) return; this.uz = uz; this.mesh.geometry = this.derM.geometry = this.cz.geometry = govdeGeo(this.tk, uz); }
  silah(id, kap = 0, bic = '') { const m = modelId(id, bic); this.sm.uniforms.uKap.value = kap; if (m === this.mid || !SILAH[id]) return; this.silId = id; this.mid = m; this.sil.geometry = this.silD.geometry = silahGeo(m).geo; this.cekT = .3; }
  // d: {x,y,z,yaw,pitch,cuk,yer,vx,vz,silah,dol,canli,c4,olYon}
  guncelle(d, dt, harita, uzak) {
    const K = this.mal.uniforms.uK.value, sg = silahGeo(this.mid || this.silId), k0 = 1 - Math.exp(-dt * 10); this.vx += (d.vx - this.vx) * k0; this.vz += (d.vz - this.vz) * k0; this.cuk += ((d.cuk ? 1 : 0) - this.cuk) * (1 - Math.exp(-dt * 13)); this.hava += ((d.yer ? 0 : 1) - this.hava) * (1 - Math.exp(-dt * 12));
    this.tep = Math.max(0, this.tep - dt * 9); this.cekT = Math.max(0, (this.cekT || 0) - dt); const olu = !d.canli; this.ol = olu ? Math.min(1, this.ol + dt * 1.9) : 0; const c = olu ? lerp(this.cuk, .5, yum(this.ol)) : this.cuk, O = yum(kis(this.ol * 1.15));
    const sn = Math.sin(d.yaw), cs = Math.cos(d.yaw), lx = this.vx * cs - this.vz * sn, lz = this.vx * sn + this.vz * cs, hiz = olu ? 0 : Math.hypot(lx, lz); const f = hiz < .15 ? 0 : 1.15 + hiz * .17; this.faz = (this.faz + dt * f) % 1;
    const yr = kis(hiz / 1.2), L = Math.min(.78, hiz * .5 / Math.max(.6, f) * .62), dx = hiz > .1 ? lx / hiz : 0, dz = hiz > .1 ? lz / hiz : -1; let hy = hiz > .4 ? Math.atan2(-dx, -dz) : 0; if (hy > 1.6) hy -= Math.PI; if (hy < -1.6) hy += Math.PI; this.yon += (kis(hy, -.8, .8) * yr - this.yon) * k0;
    const pel = lerp(.955, .53, c) - Math.abs(Math.sin(this.faz * 2 * Math.PI)) * .035 * yr - this.hava * .02 - O * .1, egim = lerp(.05, .34, c) + Math.min(.16, hiz * .022) * (dz < .2 ? 1 : -.4) + (olu ? 0 : -d.pitch * .16);
    // kalça ve gövde
    K[0].compose(a1.set(0, pel, .015 + c * .05), q1.setFromEuler(e1.set(-egim * .35, this.yon * .75, 0, 'YXZ')), BIR); const tab = sg.tab || sg.el || sg.c4, don = tab ? -.06 : -.42; K[1].compose(a1.set(0, pel + .07, .01 + c * .05), q1.setFromEuler(e1.set(-egim, don * (1 - O) + this.yon * .25, 0, 'YXZ')), BIR); K[13].copy(K[1]); if (!d.c4 || olu) K[13].makeScale(0, 0, 0); this.ayrinti(!!uzak);
    const by = lerp(1.66, 1.19, c) - Math.abs(Math.sin(this.faz * 2 * Math.PI)) * .012 * yr, bz = lerp(-.05, -.14, c); if (olu) { a1.set(0, .60, -.01).applyMatrix4(K[1]); K[2].compose(a1, q1.setFromEuler(e1.set(.3 * O, .4 * O, .25 * O, 'YXZ')), BIR); } else K[2].compose(a1.set(0, by, bz), q1.setFromEuler(e1.set(d.pitch * .8, 0, 0, 'YXZ')), BIR);
    // silah
    const G = this.sil.matrix, tp = this.tep * .035, ck = this.cekT / .3; let pv, of; if (sg.c4) { pv = [0, by - .42, -.1]; of = [0, 0, -.26]; } else if (sg.el || this.silId === 'bicak') { pv = [.2, by - .26, -.02]; of = [0, this.at ? .25 : 0, -.36]; } else if (sg.tab) { pv = [.03, by - .135, 0]; of = [0, .02, -.43 + tp]; } else { pv = [.115, by - .185, -.03]; of = [-.03, .035, -.31 + tp]; }
    m1.compose(a1.set(...pv), q1.setFromEuler(e1.set((olu ? -.9 * O : d.pitch) + this.tep * .05 - ck * .8 - (this.dol ? .25 : 0), sg.tab || sg.el ? 0 : .05, this.dol ? .35 : 0, 'YXZ')), BIR); m2.makeTranslation(...of); G.multiplyMatrices(m1, m2); if (this.silId === 'bicak') G.multiply(m2.makeRotationX(.6));
    this.sil.visible = this.silD.visible = !olu; this.cz.visible = !!this.czR && !olu; this.at = Math.max(0, (this.at || 0) - dt * 3); this.dol = d.dol ? this.dol + dt : 0; const SK = this.sm.uniforms.uK.value; if (this.dol && !sg.tekTek) { const t = this.dol % 2.4, y = t > .5 && t < 1.2 ? -.3 : 0; SK[1].makeTranslation(0, y, 0); } else SK[1].identity();
    // kollar
    const sag = a4.clone().set(...(sg.sag || [0, 0, 0])), sol = V(...(sg.sol || [-.3, -.1, .1])); if (olu) { sag.set(.42 * O + .1, pel + .25, -.25 + .3 * O); sol.set(-.45 * O - .1, pel + .3, -.2 + .25 * O); } else { sag.applyMatrix4(G); if (sg.sol) { if (this.dol) { const t = (this.dol % 1.6) / 1.6, q = Math.sin(t * Math.PI); sol.x -= .06 * q; sol.y -= .2 * q; sol.z += .16 * q; } sol.applyMatrix4(G); } else sol.set(-.24, by - .55, -.2); }
    // eller silaha oturur, bilek elin arkasında kalır
    const alt = sg.sol && !sg.tab && !sg.el && !sg.c4 && !sg.kap; for (const k of [14, 15, 16]) K[k].makeScale(0, 0, 0);
    for (const [u, o, s, h, p, el, bi] of [[3, 4, .185, sag, V(.62, -1, .35), 14, [.012, -.02, .07]], [5, 6, -.185, sol, V(-.55, -1, .2), alt ? 16 : 15, [-.008, -.02, .07]]]) {
      const E = K[el]; if (olu || (s < 0 && !sg.sol)) E.makeRotationFromEuler(e1.set(s < 0 ? -1.2 : -.9, 0, 0)); else { E.extractRotation(G); if (s > 0 && (sg.el || this.silId === 'bicak')) E.multiply(m2.makeRotationX(-.2)); if (s < 0 && sg.tab) E.multiply(m2.makeRotationY(-.35)); } E.setPosition(h); const bl = V(...bi).applyMatrix4(E), bl0 = bl.clone();
      const om = V(s, .4, .005).applyMatrix4(K[1]), j = ik(om, bl, .27, .236, p, V()), yan = a2.clone(); E.setPosition(h.add(bl.clone().sub(bl0))); kemik(K[u], om, j, yan); kemik(K[o], j, bl, yan);
    }
    // bacaklar
    for (const [u, b, a, s, fz] of [[7, 8, 9, 1, 0], [10, 11, 12, -1, .5]]) {
      const kl = V(s * .095, -.05, 0).applyMatrix4(K[0]), t = (this.faz + fz) % 1; let il, kd = 0, py = 0; if (t < .5) il = lerp(.5, -.5, t * 2); else { const q = (t - .5) * 2; il = lerp(-.5, .5, yum(q)); kd = Math.sin(q * Math.PI) * lerp(.2, .09, c) * kis(hiz / 3.2); py = -Math.sin(q * Math.PI) * .55 * kis(hiz / 4); }
      const dur = 1 - yr, ay = V(s * lerp(.115, .13, c) + dx * L * il * yr, .098 + kd * yr, dz * L * il * yr + (s > 0 ? lerp(.13, .24, c) : lerp(-.12, -.16, c)) * dur + c * .06); if (this.hava > .02) { ay.y += this.hava * (s > 0 ? .24 : .13); ay.z += this.hava * (s > 0 ? .16 : -.1); py -= this.hava * .4; } if (olu) { ay.y = lerp(ay.y, .1, O); ay.z += O * (s > 0 ? -.05 : .1); ay.x += s * O * .08; }
      const ty = this.yon * .8 + s * -.12 * dur, on = V(-Math.sin(ty), .1, -Math.cos(ty)), j = ik(kl, ay, .42, .41, on, V()); kemik(K[u], kl, j, V(-on.x, 0, -on.z)); kemik(K[b], j, ay, V(-on.x, 0, -on.z)); K[a].compose(ay, q1.setFromEuler(e1.set(py, ty, 0, 'YXZ')), BIR);
    }
    // dünya
    const M = this.kok.matrix; M.compose(a1.set(d.x, d.y, d.z), q1.setFromEuler(e1.set(0, d.yaw, 0)), BIR); if (olu) { const y = (d.olYon || 0) - d.yaw, ax = Math.cos(y), az = -Math.sin(y); m1.makeRotationAxis(a1.set(ax, 0, az), O * 1.5 + Math.sin(O * Math.PI) * .05); M.multiply(m2.makeTranslation(0, O * .11, 0)).multiply(m1); }
    this.kok.matrixWorldNeedsUpdate = true; this.kok.visible = this.gor; this.namlu.set(...sg.nam).applyMatrix4(G).applyMatrix4(M);
    this.isT -= dt; if (this.isT <= 0 || this.ilk === undefined) { this.isT = uzak ? .12 : .05; const k = this.ilk === undefined ? 1 : .35; this.ilk = 1; isikla(this.mal, harita, d.x, d.y + 1.1, d.z, k); isikla(this.sm, harita, d.x, d.y + 1.1, d.z, k); }
  }
  ates() { this.tep = 1; } vurulma() { this.sil2 = 1; }
  yoket() { this.sahne.remove(this.kok); this.mal.dispose(); this.sm.dispose(); this.derM.material.dispose(); this.cz.material.dispose(); this.silD.material.dispose(); }
}
