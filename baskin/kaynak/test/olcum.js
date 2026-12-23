// Gerçek ekran kartında kare hızı ölçümü. Sayfa açılmadan önce window.BASKIN_TEST='olc' verilir, bu dosya sayfada çalıştırılır, sonra:
//   await olc({ harita: 'tashan', kalite: 3, sis: 1, uzak: 7, ates: false, sure: 8 })
// sis: ekrandaki sis sayısı (0-3), uzak: ilk sise uzaklık (0: içinde durulur), ates: siste sürekli mermi deliği açılır
window.olc = async o => {
  const $ = i => document.getElementById(i), bek = ms => new Promise(c => setTimeout(c, ms)), olana = async (f, sn = 60) => { const t = performance.now(); while (!f()) { if (performance.now() - t > sn * 1000) throw Error('zaman aşımı: ' + f); await bek(50); } };
  o = { harita: 'tashan', kalite: 3, sis: 0, uzak: 7, ates: false, sure: 8, ...o }; if (B.ayar.kalite !== o.kalite) { B.ayar.kalite = o.kalite; $('aKal').querySelector(`[data-v="${o.kalite}"]`).click(); }
  if (!B.ist || B.ist.m.ad !== o.harita) {
    if (B.sun) { $('bCik2').click(); await olana(() => B.ek === 'menu'); } $('ad').value = 'Ölçüm'; $('bTek').click(); await olana(() => B.sun && B.ek === 'lobi'); Object.assign(B.sun.ayar, { harita: o.harita, mod: 'bomba', bot: 1, boy: 5, hedef: 99 }); B.sun.lobi(); $('bBas').click(); await olana(() => B.ist?.d && B.ek === 'hud', 120); await bek(300); $('bDev').click();
    const m = B.sun.mac; m.faz = 'oyun'; m.son = performance.now() + 9e6; m.durum(); for (const b of B.sun.bot.l.values()) b.tik = () => { }; m.patHasar = m.hasar = () => { }; await bek(500);
  }
  const m = B.sun.mac, i = B.ist, N = m.nav, w = m.w, p = m.pl.get(B.benId); if (!i.canli) m.dogur(p);
  // En uzağı gören düz yer: her açılışta aynı çıkar
  if (!m.olcYer) { let en = 0; for (let a = 0; a < N.n; a += 9) for (let k = 0; k < 8; k++) { const A = k * Math.PI / 4, dx = -Math.sin(A), dz = -Math.cos(A), x = N.x[a], y = N.y[a], z = N.z[a], r = w.tara(x, y + 1.5, z, x + dx * 40, y + 1.5, z + dz * 40, .3, .3, .3, false).t * 40; if (r <= en) continue; let duz = true; for (const u of [4, 7, 12]) { const j = N.yakin(x + dx * u, y, z + dz * u, 1.2); if (j < 0 || Math.abs(N.y[j] - y) > .4) duz = false; } if (duz) { en = r; m.olcYer = { x, y, z, A, dx, dz, r }; } } }
  const q = m.olcYer; for (const d of m.duman) d.son = 0; i.ef.sisTemizle(); await bek(300);
  i.g.x = q.x; i.g.y = q.y + .02; i.g.z = q.z; i.g.vx = i.g.vz = 0; i.eski = { x: q.x, y: q.y, z: q.z }; i.yaw = q.A; i.pitch = 0;
  for (let k = 0; k < o.sis; k++) { const u = o.uzak + k * 5; m.patlat({ tip: 'sis', id: 7000 + ++window.olcN, kim: p.id, x: q.x + q.dx * u, y: q.y + .05, z: q.z + q.dz * u }); } await bek(o.sis ? 2200 : 600);
  let z = 0; if (o.ates) { p.bir = m.yeniS('kurt', p); m.env(p); await bek(200); i.sec('kurt'); await bek(1500); z = setInterval(() => { p.bir.m = 30; const e = i.env.bir; if (e) e.m = 30; }, 200); B.girdi.fare0 = true; }
  const l = []; await new Promise(c => { let s = 0; const b = performance.now(), f = n => { if (s) l.push(n - s); s = n; if (n - b < o.sure * 1000) requestAnimationFrame(f); else c(); }; requestAnimationFrame(f); }); clearInterval(z); B.girdi.fare0 = false;
  const t = l.reduce((a, b) => a + b, 0), s = l.slice().sort((a, b) => b - a), n1 = Math.max(1, Math.round(l.length * .01)); const g = B.r.getContext(), e = g.getExtension('WEBGL_debug_renderer_info');
  return { ...o, ort: +(1000 * l.length / t).toFixed(1), dusuk1: +(1000 * n1 / s.slice(0, n1).reduce((a, b) => a + b, 0)).toFixed(1), enUzunMs: +s[0].toFixed(1), kare: l.length, sisKalan: m.duman.length, boyut: [B.r.domElement.width, B.r.domElement.height], kart: String(g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER)) };
};
window.olcN = 0;
// Hazır dizi: her satır bir ölçüm
window.olcDizi = async (harita, sure = 6) => { const r = []; for (const k of [3, 2, 1]) for (const [sis, uzak, ates] of [[0, 7, false], [1, 7, false], [1, 0, false], [3, 5, false], [1, 7, true]]) r.push(await olc({ harita, kalite: k, sis, uzak, ates, sure })); return r; };
'hazır';
