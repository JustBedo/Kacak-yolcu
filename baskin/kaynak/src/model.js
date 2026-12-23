// Silah ve oyuncu modelleri: hepsi kodla üretilir.
import * as T from 'three';
import { ORT, ORTAK_GLSL, doku } from './cizim.js';
import { ekTan } from './model2.js';
const KOD = { plastik: 0, metal: .25, ahsap: .5, kumas: .75, cam: 1 };
const lin = v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;
export const rk = h => [1, 3, 5].map(i => lin(parseInt(h.slice(i, i + 2), 16) / 255));
const _m = new T.Matrix4(), _q = new T.Quaternion(), _e = new T.Euler(), _v = new T.Vector3(), _s = new T.Vector3(1, 1, 1);
// Parça toplayıcı. Koordinatlar: x sağ, y yukarı, -z ileri. Silah profilleri (ileri, yukarı) santimetre olarak yazılır.
export class Par {
  constructor() { this.p = []; this.n = []; this.r = []; this.k = []; this.b = 0; this.ox = 0; this.by = []; this.boya = false; }
  kemik(i) { this.b = i; return this; }
  ekle(g, renk, mal, m) {
    if (g.index) g = g.toNonIndexed(); if (m) g.applyMatrix4(m); const p = g.attributes.position, n = g.attributes.normal, c = typeof renk === 'string' ? rk(renk) : renk, a = KOD[mal] ?? 0; let by = 0; if (this.boya && mal !== 'cam' && mal !== 'kumas' && renk !== SR && renk !== '#e8e8e0') { g.computeBoundingBox(); const q = g.boundingBox, d = [q.max.x - q.min.x, q.max.y - q.min.y, q.max.z - q.min.z].sort((x, y) => y - x); if (d[0] > .05 && d[1] > .0195) by = 1; }
    for (let i = 0; i < p.count; i++) { this.p.push(p.getX(i) + this.ox, p.getY(i), p.getZ(i)); this.n.push(n.getX(i), n.getY(i), n.getZ(i)); this.r.push(c[0], c[1], c[2], a); this.k.push(this.b); this.by.push(by); } g.dispose(); return this;
  }
  mat(x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) { return new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), new T.Vector3(sx, sy, sz)); }
  // Yan profil: pts [(ileri, yukarı)] cm, w genişlik cm, kay yana kayma
  prof(pts, w, renk, mal, o = {}) {
    const s = new T.Shape(pts.map(p => new T.Vector2(p[0] / 100, p[1] / 100))), pah = (o.pah ?? .18) / 100, W = w / 100; const g = new T.ExtrudeGeometry(s, { depth: Math.max(.0005, W - pah * 2), bevelEnabled: pah > 0, bevelSize: pah, bevelOffset: -pah, bevelThickness: pah, bevelSegments: o.yum || 1, curveSegments: 6 });
    g.translate(0, 0, -(W - pah * 2) / 2); const m = new T.Matrix4().set(0, 0, 1, (o.kay || 0) / 100, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1); return this.ekle(g, renk, mal, m);
  }
  // cm cinsinden kutu: f0..f1 ileri, u0..u1 yukarı, w genişlik
  kut(f0, f1, u0, u1, w, renk, mal, o = {}) { return this.prof([[f0, u0], [f1, u0], [f1, u1], [f0, u1]], w, renk, mal, o); }
  // ileri eksende silindir (cm)
  boru(f0, f1, u, r0, renk, mal, o = {}) { const L = (f1 - f0) / 100, g = new T.CylinderGeometry((o.r1 ?? r0) / 100, r0 / 100, L, o.n || 12, 1, !!o.acik); return this.ekle(g, renk, mal, this.mat((o.kay || 0) / 100, u / 100, -(f0 + f1) / 200, -Math.PI / 2, 0, 0)); }
  // yana eksende silindir
  mil(f, u, k0, k1, r, renk, mal, n = 10) { const g = new T.CylinderGeometry(r / 100, r / 100, Math.abs(k1 - k0) / 100, n); return this.ekle(g, renk, mal, this.mat((k0 + k1) / 200, u / 100, -f / 100, 0, 0, Math.PI / 2)); }
  kutu(x, y, z, sx, sy, sz, renk, mal, rx = 0, ry = 0, rz = 0, yum = .15) { const g = yuvarlakKutu(sx, sy, sz, Math.min(sx, sy, sz) * yum); return this.ekle(g, renk, mal, this.mat(x, y, z, rx, ry, rz)); }
  top(x, y, z, sx, sy, sz, renk, mal, rx = 0, ry = 0, rz = 0, n = 12) { return this.ekle(new T.SphereGeometry(1, n, Math.round(n * .7)), renk, mal, this.mat(x, y, z, rx, ry, rz, sx, sy, sz)); }
  // iki nokta arası kapsül (r0 -> r1)
  uzuv(a, b, r0, r1, renk, mal, n = 9) { const d = new T.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]), L = d.length(); d.normalize(); const pts = []; for (let i = 0; i <= 4; i++) { const t = -Math.PI / 2 + i / 4 * Math.PI / 2; pts.push(new T.Vector2(Math.cos(t) * r0, Math.sin(t) * r0)); } for (let i = 0; i <= 4; i++) { const t = i / 4 * Math.PI / 2; pts.push(new T.Vector2(Math.cos(t) * r1, L + Math.sin(t) * r1)); } const g = new T.LatheGeometry(pts, n); const q = new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 1, 0), d); return this.ekle(g, renk, mal, new T.Matrix4().compose(new T.Vector3(...a), q, new T.Vector3(1, 1, 1))); }
  // Tabanca gezi: ortası çentikli, arkasında iki beyaz nokta
  gez(f0, f1, u0, u1, w) { this.kut(f0, f1, u0, u0 + (u1 - u0) * .35, w, SR, 'metal', { pah: .04 }); for (const k of [-1, 1]) this.kut(f0, f1, u0, u1, w * .34, SR, 'metal', { kay: k * w * .33, pah: .04 }).kut(f0 - .03, f0 + .01, u0 + (u1 - u0) * .42, u0 + (u1 - u0) * .78, .16, '#d9d9d0', 'plastik', { kay: k * w * .33, pah: 0 }); return this; }
  // Tüfek gezi: iki kanat arasında halka
  halka(f, u, h = 3, w = 1.9) { this.prof([[f - 2, u], [f - 1.8, u + h * .3], [f + 1.8, u + h * .3], [f + 2.2, u]], w, SR, 'metal', { pah: .12 }); for (const k of [-1, 1]) this.prof([[f - 1.3, u + h * .2], [f - .9, u + h], [f + .6, u + h], [f + 1.2, u + h * .2]], .26, S, 'metal', { kay: k * (w * .5 - .16), pah: .06 }); return this.kut(f - .25, f + .15, u + h * .25, u + h * .5, .55, SR, 'metal', { pah: .05 }).ekle(new T.TorusGeometry(.0040, .0011, 6, 14), SR, 'metal', this.mat(0, (u + h * .68) / 100, -f / 100)); }
  // Dürbünün göze bakan ucu: bilezik, içe doğru karanlık boru ve cam
  goz(f, u, r, renk = S) { const ic = (r - .34) / 100; this.ekle(new T.RingGeometry(ic, r / 100, 20), renk, 'metal', this.mat(0, u / 100, -f / 100)).ekle(new T.CylinderGeometry(ic, ic, .014, 20, 1, true), '#0c0d0e', 'plastik', this.mat(0, u / 100, -f / 100 - .007, -Math.PI / 2, 0, 0, -1)); return this.ekle(new T.CircleGeometry(ic, 20), '#15202f', 'cam', this.mat(0, u / 100, -f / 100 - .013)); }
  geo() { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(this.n, 3)); g.setAttribute('renk', new T.Float32BufferAttribute(this.r, 4)); g.setAttribute('kemik', new T.Float32BufferAttribute(this.k, 1)); g.setAttribute('boya', new T.Float32BufferAttribute(this.by, 1)); return g; }
}
function yuvarlakKutu(x, y, z, r) { // pahlı kutu (24+ üçgen)
  const s = new T.Shape(), a = x / 2, b = y / 2; s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.lineTo(a, -b + r); s.lineTo(a, b - r); s.lineTo(a - r, b); s.lineTo(-a + r, b); s.lineTo(-a, b - r); s.lineTo(-a, -b + r); s.closePath(); const g = new T.ExtrudeGeometry(s, { depth: Math.max(.0004, z - 2 * r), bevelEnabled: true, bevelSize: r, bevelOffset: -r, bevelThickness: r, bevelSegments: 1 }); g.translate(0, 0, -(z - 2 * r) / 2); return g;
}
export const KAPLAMA = { value: null }; let kapY; export const kaplamaYukle = () => kapY ||= doku('kaplama', { an: 4 }).then(t => { t.flipY = false; t.wrapS = t.wrapT = T.ClampToEdgeWrapping; t.needsUpdate = true; KAPLAMA.value = t; return t; }).catch(e => console.warn(e));
/* ---------- Ortak model gölgelendiricisi ---------- */
const MV = `attribute vec4 renk;attribute float kemik,boya;uniform mat4 uK[KEMIK];varying vec3 vP,vN,vO,vNo;varying vec4 vR;varying float vB;
void main(){vNo=normal;vB=boya;mat4 k=modelMatrix*uK[int(kemik+.5)];vec4 p=k*vec4(position,1.);vP=p.xyz;vN=mat3(k)*normal;vO=position;vR=renk;gl_Position=projectionMatrix*viewMatrix*p;}`;
const MF = `varying vec3 vP,vN,vO,vNo;varying vec4 vR;varying float vB;uniform vec3 uAu,uAd,uGr,uVur;uniform float uSv,uKor;uniform int uKap;uniform sampler2D uKapD;
${ORTAK_GLSL}
float hs(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float gr(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){vec3 n=normalize(vN),v=normalize(uKam-vP),a=vR.rgb;float m=vR.a,sp=.10,gl=14.;
 vec2 ku=(abs(vNo.x)>.5?vec2(-vO.z,-vO.y):abs(vNo.y)>.5?vec2(-vO.z,vO.x):vec2(vO.x,-vO.y))*6.4,kx=dFdx(ku),ky=dFdy(ku);
 if(uKap>0&&vB>.5){float i=float(uKap-1);vec2 q=(vec2(mod(i,4.),floor(i/4.))+mix(vec2(.008),vec2(.992),fract(ku)))/vec2(4.,3.);vec3 k=textureGrad(uKapD,q,kx/vec2(4.,3.),ky/vec2(4.,3.)).rgb;float kl=clamp(dot(a,vec3(.333))*1.1+.82,.82,1.12);a=k*kl;m=uKap==8||uKap==12?.25:m>.12&&m<.37?.25:.0;if(uKap==8||uKap==9||uKap==7)a*=1.12;}
 if(m>.87){sp=.9;gl=90.;}else if(m>.62){a*=.86+.26*gr(vO*90.);sp=.02;gl=6.;}
 else if(m>.37){float t=gr(vec3(vO.x*90.,vO.y*110.,vO.z*9.));float t2=gr(vec3(vO.x*260.,vO.y*300.,vO.z*26.));a*=.62+.55*t+.18*t2;sp=.16;gl=26.;}
 else if(m>.12){a*=.86+.2*gr(vO*vec3(60.,60.,14.))+.10*gr(vO*320.);sp=.55;gl=38.;}
 else a*=.92+.14*gr(vO*240.);
 vec3 am=mix(uAd,uAu,n.y*.5+.5)*(1.+.16*dot(n,normalize(vec3(.5,.3,.6))));float d=max(dot(n,uGun),0.);
 vec3 dl=disik(vP,n),L=am*1.08+uGr*uSv*d*.82+dl+vec3(.05);vec3 c=a*L;vec3 h=normalize(uGun+v);
 float f=pow(1.-max(dot(n,v),0.),3.);vec3 r=reflect(-v,n);vec3 ys=mix(uAd,uAu,smoothstep(-.35,.6,r.y));
 c+=sp*(uGr*uSv*pow(max(dot(n,h),0.),gl)*step(.001,d)*1.3+ys*(.16+1.5*f)*(m>.12&&m<.37?mix(vec3(1.),a*3.,.5):vec3(1.))+dl*.4);
 c=mix(c,uVur,uKor);
 gl_FragColor=vec4(bitir(tonla(c),vP),1.);}`;
export function modelMal(kemik, o = {}) { return new T.ShaderMaterial({ vertexShader: MV, fragmentShader: MF, defines: { KEMIK: kemik }, side: o.cift ? T.DoubleSide : T.FrontSide, uniforms: { ...ORT, uK: { value: Array.from({ length: kemik }, () => new T.Matrix4()) }, uAu: { value: new T.Vector3(.5, .5, .5) }, uAd: { value: new T.Vector3(.3, .3, .3) }, uGr: { value: new T.Vector3() }, uSv: { value: 0 }, uVur: { value: new T.Vector3(1, .2, .1) }, uKor: { value: 0 }, uKap: { value: 0 }, uKapD: KAPLAMA } }); }
const _o = new Float32Array(7);
export function isikla(mal, h, x, y, z, k = 1) { h.sonda(x, y, z, _o); const u = mal.uniforms, y1 = u.uAu.value, y2 = u.uAd.value; if (k >= 1) { y1.set(_o[0], _o[1], _o[2]); y2.set(_o[3], _o[4], _o[5]); u.uSv.value = _o[6]; } else { y1.x += (_o[0] - y1.x) * k; y1.y += (_o[1] - y1.y) * k; y1.z += (_o[2] - y1.z) * k; y2.x += (_o[3] - y2.x) * k; y2.y += (_o[4] - y2.y) * k; y2.z += (_o[5] - y2.z) * k; u.uSv.value += (_o[6] - u.uSv.value) * k; } const g = h.m.gun.renk; u.uGr.value.set(g[0], g[1], g[2]); }

/* ---------- Silahlar ----------
   kemik 0: gövde, 1: şarjör, 2: sürgü/kurma kolu. Tutma noktaları metre. */
const S = '#26282b', S2 = '#34373b', G = '#8d9297', G2 = '#5a5f64', AH = '#8a5230', AH2 = '#6e3f24', YS = '#5d6b43', KM = '#b79a6d', SR = '#1a1b1d';
const TETIK = (p, f, u, r = S) => p.prof([[f - 2.6, u], [f - 2.6, u - .5], [f - 1.2, u - 2.4], [f + 2.2, u - 2.4], [f + 3.2, u], [f + 2.6, u], [f + 1.8, u - 1.8], [f - 1, u - 1.8], [f - 2.1, u - .3], [f - 2.1, u]], .9, r, 'metal', { pah: .08 }).prof([[f - .2, u], [f + .5, u], [f + .1, u - 1.5], [f - .5, u - 1.4]], .6, r, 'metal', { pah: .05 });
const DURBUN = (p, f, u, L, r = S) => { p.boru(f - L * .5, f + L * .5, u, 1.55, r, 'metal').boru(f + L * .5 - 1, f + L * .5 + 7, u, 2.6, r, 'metal', { n: 16 }).boru(f + L * .5 - 3.5, f + L * .5 - 1, u, 1.55, r, 'metal', { r1: 2.6, n: 16 }).boru(f - L * .5 - 6, f - L * .5 + .5, u, 2.05, r, 'metal', { n: 20, acik: 1 }).goz(f - L * .5 - 6, u, 2.05, r).boru(f - L * .5 + .5, f - L * .5 + 2.5, u, 2.15, r, 'metal', { r1: 1.55, n: 16 }); p.boru(f + L * .5 + 6.4, f + L * .5 + 6.7, u, 2.35, '#3a5a8a', 'cam', { n: 16 }); p.boru(-.01, .01, u, .01, r, 'metal'); p.mil(f, u, 0, 2.9, 1.15, r, 'metal').kut(f - 1.1, f + 1.1, u, u + 2.8, 2.2, r, 'metal'); };
const kabza = (p, f, u, r, mal, w = 2.6) => p.prof([[f - 2.4, u], [f + 2.2, u], [f + .5, u - 4.6], [f - 1.4, u - 9.8], [f - 6.2, u - 8.9], [f - 4.6, u - 4]], w, r, mal, { pah: .5 });
const TAN = {
  kurt(p) {
    p.prof([[-14, -4], [-14, 1.5], [-10.5, 2.4], [10, 2.4], [12, 1.3], [12, -3.6], [8, -4.2]], 3.2, S2, 'metal').prof([[-13.4, 2], [-12.6, 3], [-11.6, 3.35], [8.4, 3.35], [9.6, 2.6], [9.8, 2]], 2.7, S, 'metal', { pah: .55 });
    p.prof([[-13.6, 1.2], [-13.6, -3.6], [-19, -4.4], [-36.4, -10.6], [-37.6, -10.2], [-38, -.4], [-36.6, .2], [-20, .9]], 3.4, AH, 'ahsap', { pah: .7 }).prof([[-37.4, -10.4], [-38.2, -10.2], [-38.6, -.4], [-37.8, .1]], 3.2, S, 'metal', { pah: .1 });
    kabza(p, -4.2, -4, AH2, 'ahsap'); TETIK(p, 1.6, -4);
    p.prof([[12, -3.3], [12, .7], [30.6, 1], [31.6, -.4], [31.2, -2.6], [27, -3.7], [16, -3.7]], 4.2, AH, 'ahsap', { pah: .9 }).prof([[14.4, 1.4], [14.8, 3.9], [28.6, 3.9], [29.6, 1.6]], 3, AH, 'ahsap', { pah: .7 });
    p.prof([[9.6, 2.3], [10, 3.7], [14.6, 4.1], [15.4, 2.3]], 2.4, S, 'metal').gez(10, 11.2, 3.7, 4.7, 1.7).boru(29.4, 38.4, 2.8, .9, S2, 'metal').prof([[36.6, -1], [36.6, 1.4], [37.4, 3.9], [39.6, 3.9], [40.2, -1]], 2, S, 'metal').boru(30, 53.6, 0, .78, G2, 'metal').boru(53.4, 57.2, 0, 1.1, S, 'metal');
    p.prof([[45.6, -1], [45.8, 1.1], [47, 5], [48.6, 5], [49.6, 1.1], [49.8, -1]], 1.5, S, 'metal').kut(31, 52, -1.75, -1.35, .5, G2, 'metal', { pah: .06 }); p.kut(-6, 4.4, -.1, 1.5, .4, SR, 'metal', { kay: 1.55, pah: .05 });
    p.kemik(1).prof([[3, -3.2], [9.6, -3.2], [10.3, -8.4], [12.2, -13.4], [16.2, -18.8], [11.4, -22.3], [7.2, -16.6], [4.6, -10.2]], 2.3, S2, 'metal', { pah: .3 }); for (const [a, b] of [[4.6, 9.4], [5.6, 10.2]]) p.prof([[a, -6], [b, -6], [b + 1, -11], [b + 4.4, -17.4], [b + 3.6, -17.9], [a + 5.4, -16.4], [a + 1.4, -10.6]], 2.5, S, 'metal', { pah: .1 });
    p.kemik(2).kut(-5, 3.8, .1, 1.3, .5, G, 'metal', { kay: 1.5, pah: .1 }).mil(3, .9, 1.4, 3.6, .5, G, 'metal');
    return { nam: [0, 0, -.575], sag: [0, -.078, .062], sol: [0, -.035, -.225], arp: .034, boy: .95 };
  },
  pars(p) {
    p.prof([[-12, -1.8], [-12, 2.1], [10.4, 2.1], [11.4, 1], [11.4, -1.8]], 2.8, S, 'metal').prof([[-12, -1.6], [11.2, -1.6], [11.2, -5.8], [3.8, -5.8], [3, -4.2], [-10.4, -4.2], [-12, -2.8]], 2.7, S2, 'metal').kut(-11, 10.4, 2.1, 2.8, 2, SR, 'metal', { pah: .1 }); for (let i = 0; i < 10; i++) p.kut(-10.4 + i * 2.1, -9.2 + i * 2.1, 2.7, 3.1, 2, SR, 'metal', { pah: .06 });
    p.boru(-28, -11.6, .5, 1.5, S2, 'metal').prof([[-19, 2.2], [-34.6, 2.6], [-36.6, 1.8], [-37, -8.6], [-33.4, -8.8], [-27.4, -2.9], [-19, -1.7]], 3, S, 'plastik', { pah: .5 }).kut(-37.6, -36.6, -8.6, 2, 2.7, SR, 'plastik');
    kabza(p, -4.6, -4.1, S, 'plastik', 2.5); TETIK(p, .8, -4.1);
    p.boru(11, 31.4, 0, 2.55, S2, 'plastik', { n: 8 }).kut(11.4, 31, 2.1, 2.9, 1.9, S, 'metal', { pah: .1 }).kut(12, 30.4, -2.95, -2.2, 1.9, S, 'metal', { pah: .1 }); for (const k of [-2.45, 2.45]) p.kut(13, 30, -.8, .8, .5, S, 'metal', { kay: k, pah: .08 });
    p.boru(31, 45.4, 0, .82, S, 'metal').boru(45, 49.6, 0, 1.15, S2, 'metal').prof([[32.6, -.6], [32.6, 1], [35.4, 5.4], [36.8, 5.4], [37.4, 1], [37.4, -.6]], 1.4, S, 'metal').halka(-7.6, 2.9, 3); p.kut(-4, 5.4, -.9, 1.2, .4, SR, 'metal', { kay: 1.28, pah: .05 });
    p.kemik(1).prof([[4.2, -5], [10.8, -5], [11.3, -11], [13, -17.6], [7.1, -19.2], [5, -12.4]], 2.1, G2, 'metal', { pah: .25 }).prof([[6.8, -18.8], [13.3, -17.2], [13.5, -18.2], [6.9, -19.8]], 2.4, S, 'plastik');
    p.kemik(2).kut(-11.8, -9.4, 1.9, 2.6, 3.2, S2, 'metal', { pah: .1 });
    return { nam: [0, 0, -.5], sag: [0, -.078, .066], sol: [0, -.034, -.22], arp: .06, boy: .87 };
  },
  cakal(p) {
    p.prof([[-13, -3.8], [-13, 1.6], [-9, 2.8], [11, 2.8], [12.6, 1.4], [12.6, -3.8]], 3.2, S2, 'metal'); p.boru(-34, -12.6, -.4, .75, S, 'metal', { kay: -.9 }).boru(-34, -12.6, -.4, .75, S, 'metal', { kay: .9 }).prof([[-34, 1.2], [-36.4, .8], [-36.8, -8.2], [-34.6, -8.4], [-32.4, -2]], 3.1, S, 'plastik', { pah: .4 }).prof([[-33, -1.4], [-33, -2.2], [-15, -4], [-15, -3.2]], 1.4, S, 'metal');
    kabza(p, -4, -3.8, S, 'plastik'); TETIK(p, 1.6, -3.8); p.prof([[12.6, -3.6], [12.6, 1.6], [29, 1.8], [30.4, .4], [30, -2.8], [25, -3.8]], 4.4, KM, 'plastik', { pah: .8 }); for (let i = 0; i < 6; i++) p.kut(14.4 + i * 2.5, 15.4 + i * 2.5, -1.4, .6, 4.6, SR, 'plastik', { pah: .1 });
    p.boru(28, 44, 2.6, .85, S, 'metal').boru(30, 50, 0, .8, G2, 'metal').boru(49.6, 53.4, 0, 1.15, S, 'metal').prof([[42.6, -1], [42.8, 1.4], [43.8, 5], [45.4, 5], [46, -1]], 1.5, S, 'metal').halka(-6.4, 3.2, 2.2); p.kut(-12, 9.6, 2.6, 3.3, 2.4, S, 'metal', { pah: .25 });
    p.kemik(1).prof([[3.4, -3.2], [9.8, -3.2], [10.6, -9], [12.4, -14.6], [15, -18.6], [9.8, -21], [7, -15.6], [5, -10]], 2.3, S, 'metal', { pah: .3 }); p.kemik(2).kut(-4, 4, .4, 1.5, .5, G, 'metal', { kay: 1.5, pah: .1 }).mil(3.4, 1.4, 1.4, 3.4, .5, G, 'metal');
    return { nam: [0, 0, -.54], sag: [0, -.076, .06], sol: [0, -.035, -.21], arp: .05, boy: .9 };
  },
  kartal(p) {
    p.prof([[-43, .9], [-43.6, -9.4], [-37, -10.4], [-25, -7], [-12.6, -6.4], [-10.6, -11.8], [-5.8, -12.4], [-4.4, -5.6], [-1.6, -4.8], [22, -4.6], [27, -2.6], [27.4, .7], [-9, .9], [-17, 1.4], [-24, 1.4]], 4.6, YS, 'plastik', { pah: 1 }).prof([[-38, .8], [-38, 2.8], [-23, 2.8], [-20.6, .8]], 3.4, S2, 'plastik', { pah: .6 }).kut(-44.4, -43.2, -9.6, .8, 4, SR, 'plastik');
    p.boru(-10, 18, 1.7, 1.7, S2, 'metal', { n: 14 }).boru(17.6, 66, 1.7, 1.15, S, 'metal', { n: 12, r1: .95 }).kut(65.6, 72.4, .2, 3.2, 3.6, S, 'metal', { pah: .4 }); for (const a of [67, 69.2]) p.kut(a, a + 1, .7, 2.7, 3.8, SR, 'metal', { pah: .05 });
    DURBUN(p, 3, 7.4, 17); for (const f of [-3.4, 9]) p.kut(f - 1, f + 1, 2.9, 6.4, 1.8, S, 'metal'); TETIK(p, .4, -4.9); p.boru(20, 34, -3.4, .7, S, 'metal', { kay: -1.7 }).boru(20, 34, -3.4, .7, S, 'metal', { kay: 1.7 });
    p.kemik(1).prof([[2.6, -4], [10.6, -4], [10.6, -8.6], [3, -8.2]], 2.8, S, 'metal', { pah: .3 }); p.kemik(2).boru(-9, -5, 1.7, 1.2, G, 'metal').mil(-6.6, 1.2, 1, 4.6, .5, G, 'metal').ekle(new T.SphereGeometry(.011, 10, 8), S, 'metal', p.mat(.05, .003, .066));
    return { nam: [0, .017, -.73], sag: [0, -.082, .088], sol: [0, -.045, -.2], arp: .105, boy: 1.16 };
  },
  atmaca(p) {
    p.prof([[-38, 1], [-38.8, -7.6], [-33, -8.2], [-30, -3], [-16, -3.4], [-9.6, -5.2], [-10.8, -11.2], [-6, -11.6], [-3.6, -4.8], [16, -3.6], [24, -2.4], [24.4, .6], [-9, .8], [-14, 1.6], [-30, 1.8]], 3.6, S2, 'plastik', { pah: .8 }).kut(-39.6, -38.4, -7.6, 1.2, 3.2, SR, 'plastik');
    p.boru(-9, 14, 1.4, 1.35, G2, 'metal').boru(13.6, 57, 1.4, .75, S, 'metal').boru(56.6, 60, 1.4, 1.05, S, 'metal'); DURBUN(p, 1, 6.2, 14); for (const f of [-3.6, 6]) p.kut(f - .8, f + .8, 2.2, 5.2, 1.6, S, 'metal'); TETIK(p, .4, -4.4);
    p.kemik(1).prof([[2.4, -3.2], [8.6, -3.2], [8.8, -7.6], [2.8, -7.4]], 2.3, S, 'plastik', { pah: .3 }); p.kemik(2).boru(-8.4, -5, 1.4, 1, G, 'metal').mil(-6.4, 1, .8, 3.8, .42, G, 'metal').ekle(new T.SphereGeometry(.009, 10, 8), S, 'plastik', p.mat(.041, .004, .064));
    return { nam: [0, .014, -.605], sag: [0, -.078, .085], sol: [0, -.036, -.17], arp: .09, boy: 1 };
  },
  ari(p) {
    p.prof([[-10, -2.4], [-10, 2.6], [-9, 3.4], [14.6, 3.4], [15.8, 2.2], [15.8, -1.4], [5, -1.8], [3.6, -2.8]], 3.4, S2, 'plastik', { pah: .5 }).kut(-9, 14, 3.3, 4, 1.9, S, 'metal', { pah: .1 }).prof([[-5, -2.4], [1, -2.4], [-.2, -10.6], [-5.2, -10.4]], 2.9, S, 'plastik', { pah: .5 }).prof([[9.8, -1.6], [13.6, -1.6], [13.2, -7.4], [10.2, -7.6]], 2.6, S, 'plastik', { pah: .6 });
    TETIK(p, 3.6, -2.4); p.boru(15.6, 23.4, .8, .95, G2, 'metal').boru(-26, -9.6, .6, .6, S, 'metal', { kay: 1.4 }).boru(-26, -9.6, .6, .6, S, 'metal', { kay: -1.4 }).kut(-27, -25.6, -6, 1.6, 3.4, S, 'plastik'); p.kut(10.4, 11.4, 4, 5.4, .8, S, 'metal').kut(-7.4, -6.4, 4, 5.4, 1.6, S, 'metal'); p.kut(0, 6, .4, 2.2, .4, SR, 'metal', { kay: 1.62, pah: .05 });
    p.kemik(1).prof([[-4.4, -8], [-.6, -8], [-1.4, -21], [-5, -20.8]], 2, G2, 'metal', { pah: .25 }); p.kemik(2).kut(-2, 2, 3.2, 4.6, 1.1, G2, 'metal');
    return { nam: [0, .008, -.24], sag: [0, -.066, .028], sol: [0, -.045, -.118], arp: .054, boy: .5, kap: 1, gor: [.115, -.12, -.28], srj: [-.012, -.13, .03] };
  },
  kirkayak(p) {
    p.prof([[-27, -6.4], [-27.6, 1.4], [-26, 2.6], [15, 2.6], [19.6, .8], [20, -1.2], [16.4, -3.4], [14, -8.8], [10.4, -9.8], [7.6, -8.6], [6.6, -4.6], [1.6, -4.4], [-.4, -9.6], [-4.4, -10.2], [-7, -8.6], [-8.4, -6.4]], 4.6, S2, 'plastik', { pah: .9 }).prof([[2.4, -4.6], [6.8, -4.6], [7.4, -8.4], [4, -9.4], [.6, -9]], 1, S, 'plastik', { pah: .1 });
    p.prof([[-6, 4.4], [-5, 6.8], [10, 6.8], [12, 4.4]], 2.6, S, 'metal', { pah: .4 }).boru(4, 10, 6.9, 1.3, S, 'metal').boru(9.8, 10.1, 6.9, 1.1, '#3a5a8a', 'cam').boru(19, 27, 0, .95, S, 'metal').kut(-27.8, -26.8, -6, 1.8, 3.8, SR, 'plastik');
    p.kemik(1).kut(-23, 13.4, 2.5, 4.6, 3.4, '#7a6a4a', 'cam', { pah: .5 }); for (let i = 0; i < 12; i++) p.boru(-21 + i * 2.8, -19 + i * 2.8, 3.5, .55, '#c49a48', 'metal', { n: 6 }); p.kemik(2).kut(-4, 0, .4, 1.6, 5.2, S, 'metal');
    return { nam: [0, 0, -.275], sag: [0, -.062, .03], sol: [0, -.062, -.11], arp: .07, boy: .55, kap: 1, gor: [.1, -.14, -.24], srj: [-.02, .04, .05] };
  },
  kirpi(p) {
    p.prof([[-12, -3.2], [-12, 1.8], [-10, 2.6], [9, 2.6], [9.8, 1.6], [9.8, -3.2]], 3.6, S2, 'metal').prof([[-11.6, 1.6], [-11.6, -3], [-16, -4.6], [-20, -5], [-38, -9.6], [-39, -9], [-39, .2], [-37.6, .8], [-20, 1.4]], 3.4, AH2, 'ahsap', { pah: .8 }).kut(-40, -38.8, -9.4, .4, 3.4, SR, 'plastik');
    p.prof([[-9.4, -3], [-5, -3], [-7.8, -8.6], [-12.6, -7.6]], 2.6, AH2, 'ahsap', { pah: .6 }); TETIK(p, -1.6, -3.1); p.boru(9.4, 55, 1.2, 1.15, S, 'metal', { n: 14 }).boru(9.4, 48, -1.6, 1.25, S2, 'metal', { n: 14 }).boru(47.6, 49.4, -1.6, 1.4, S, 'metal').kut(44, 45.6, -2.2, 2, 2.2, S, 'metal').ekle(new T.SphereGeometry(.0032, 8, 6), G, 'metal', p.mat(0, .027, -.535)); p.kut(-3, 5, -.6, 1.4, .4, SR, 'metal', { kay: 1.7, pah: .05 });
    p.kemik(2).prof([[17, -3.8], [17, .2], [32, .2], [32, -3.8]], 4.4, AH2, 'ahsap', { pah: 1 }); for (let i = 0; i < 6; i++) p.kut(18.6 + i * 2.1, 19.3 + i * 2.1, -3.9, -.2, 4.7, '#4f2c18', 'ahsap', { pah: .12 }); p.kemik(1).boru(-.01, .01, 0, .01, S, 'metal');
    return { nam: [0, .012, -.555], sag: [0, -.066, .092], sol: [0, -.045, -.245], arp: .03, boy: .95, pompa: 1 };
  },
  serce(p) {
    p.prof([[-6.6, .15], [10.2, .15], [10.2, -1.7], [3, -2.2], [2, -2.8], [-.8, -3], [-2.6, -10.4], [-7.8, -9.9], [-5.9, -3], [-8.4, -1]], 2.5, S, 'plastik', { pah: .35 }); TETIK(p, 2.2, -1.8, S); p.boru(9, 11.4, 1.1, .7, G2, 'metal').kut(-8, 11, -.35, .3, 2.1, S2, 'metal', { pah: .1 });
    p.kemik(1).prof([[-6.8, -9.4], [-2.8, -9.8], [-3, -11.2], [-7.8, -10.8]], 2.6, SR, 'plastik', { pah: .3 }); p.kemik(2).prof([[-8.6, .1], [-8.6, 2.7], [-8, 3], [10.8, 3], [11.3, 2.5], [11.3, .1]], 2.6, S2, 'metal', { pah: .3 }); for (let i = 0; i < 5; i++) p.kut(-7.8 + i * .75, -7.4 + i * .75, .6, 2.6, 2.75, SR, 'metal', { pah: .04 }); p.kut(9.6, 10.4, 3, 3.5, .4, '#e8e8e0', 'plastik', { pah: .04 }).gez(-7.8, -7, 3, 3.5, 1.5).kut(-1.4, 2.4, 1.2, 2.9, .3, SR, 'metal', { kay: 1.2, pah: .03 });
    return { nam: [0, .011, -.12], sag: [0, -.058, .042], sol: [-.012, -.064, .03], arp: .036, boy: .2, tab: 1 };
  },
  kumru(p) {
    p.prof([[-6.8, .15], [10, .15], [10, -2.2], [4, -2.4], [2.2, -3], [-.8, -3.2], [-2.4, -10.6], [-7.8, -10.2], [-6, -3.2], [-8.6, -1]], 2.6, S, 'plastik', { pah: .35 }); TETIK(p, 2.4, -1.9, S); p.boru(10.6, 29.4, 1.2, 1.75, S, 'metal', { n: 16 }).boru(10.4, 11.2, 1.2, 1.5, G2, 'metal').boru(28.8, 29.6, 1.2, 1.6, SR, 'metal'); p.kemik(1).prof([[-6.8, -9.8], [-2.6, -10.2], [-2.8, -11.4], [-7.8, -11]], 2.7, SR, 'plastik', { pah: .3 });
    p.kemik(2).prof([[-8.8, .1], [-8.8, 2.8], [-8, 3.2], [9.6, 3.2], [10.8, 2.4], [10.8, .1]], 2.7, G2, 'metal', { pah: .35 }); for (let i = 0; i < 5; i++) p.kut(-8 + i * .8, -7.6 + i * .8, .6, 2.8, 2.85, S, 'metal', { pah: .04 }); p.kut(9, 9.8, 3.2, 3.7, .4, '#e8e8e0', 'plastik', { pah: .04 }).gez(-7.8, -7, 3.2, 3.7, 1.6);
    return { nam: [0, .012, -.3], sag: [0, -.06, .042], sol: [-.012, -.066, .03], arp: .038, boy: .38, tab: 1 };
  },
  dogan(p) {
    p.prof([[-6, .15], [8.6, .15], [8.6, -2], [3, -2.3], [2, -2.9], [-.8, -3], [-2.2, -9.4], [-7.2, -9], [-5.6, -3], [-7.8, -1]], 2.6, KM, 'plastik', { pah: .35 }); TETIK(p, 2.2, -1.9, S); p.boru(8, 9.8, 1.2, .7, G2, 'metal'); p.kemik(1).prof([[-6.4, -8.6], [-2.2, -9], [-2.4, -10.3], [-7.2, -9.9]], 2.7, '#8f7850', 'plastik', { pah: .3 });
    p.kemik(2).prof([[-8, .1], [-8, 2.9], [-7.2, 3.2], [8.2, 3.2], [9.6, 2], [9.6, .1]], 2.7, S2, 'metal', { pah: .4 }); for (let i = 0; i < 4; i++) p.kut(-7.2 + i * .85, -6.8 + i * .85, .6, 2.8, 2.85, SR, 'metal', { pah: .04 }); p.kut(7.6, 8.4, 3.2, 3.7, .4, '#e8e8e0', 'plastik', { pah: .04 }).gez(-7, -6.2, 3.2, 3.7, 1.6);
    return { nam: [0, .012, -.1], sag: [0, -.056, .04], sol: [-.012, -.062, .028], arp: .038, boy: .18, tab: 1 };
  },
  sahin(p) {
    p.prof([[-8, .1], [14.6, .1], [14.6, -2.2], [5, -2.6], [3, -3.4], [-.8, -3.6], [-2.4, -12], [-8.6, -11.4], [-6.8, -3.6], [-10.4, -1.4]], 2.9, S, 'metal', { pah: .4 }).prof([[-1.8, -3.8], [-3.4, -11.4], [-8, -11], [-6.2, -4]], 3.3, SR, 'plastik', { pah: .5 }); TETIK(p, 2.8, -2.2, G2); p.boru(14, 17, 1.6, .95, SR, 'metal');
    p.kemik(1).prof([[-8, -11], [-2.8, -11.6], [-3, -13], [-8.6, -12.4]], 3, SR, 'plastik', { pah: .3 }); p.kemik(2).prof([[-10.4, 0], [-10.4, 2.8], [-9, 3.7], [6, 3.7], [8, 3.9], [15.8, 3.2], [16.4, 1.8], [16.4, 0]], 3.2, G, 'metal', { pah: .6 }); for (let i = 0; i < 5; i++) p.kut(-9.8 + i * .9, -9.4 + i * .9, .4, 3, 3.35, G2, 'metal', { pah: .05 }); p.kut(14, 15.2, 3.2, 4.2, .5, S, 'metal', { pah: .06 }).gez(-9.4, -8.4, 3.6, 4.4, 2).kut(-2, 3, 1.2, 3.4, .3, S, 'metal', { kay: 1.5, pah: .03 });
    return { nam: [0, .016, -.175], sag: [0, -.066, .046], sol: [-.012, -.072, .034], arp: .046, boy: .26, tab: 1 };
  },
  bicak(p) {
    p.prof([[3, -.9], [3, 1.5], [15, 1.7], [19.6, .6], [22, -.9], [17, -1.5], [8, -1.6]], .42, '#b9bfc4', 'metal', { pah: .16 }).prof([[4, 1.2], [14.6, 1.4], [14.6, 1.0], [4, .8]], .5, G2, 'metal', { pah: .04 }).kut(1.8, 3.2, -2.2, 2.2, 1.6, S, 'metal', { pah: .25 }).prof([[2, -1.3], [2, 1.3], [-4, 1.5], [-9.4, 1.2], [-10.4, 0], [-9.4, -1.5], [-4, -1.2]], 2.3, S2, 'plastik', { pah: .6 }); for (let i = 0; i < 4; i++) p.kut(-7.6 + i * 2.1, -6.8 + i * 2.1, -1.5, 1.6, 2.45, SR, 'plastik', { pah: .15 }); p.kemik(1).boru(-.01, .01, 0, .01, S, 'metal').kemik(2).boru(-.01, .01, 0, .01, S, 'metal');
    return { nam: [0, 0, -.2], sag: [0, 0, .03], sol: null, arp: .02, boy: .3, tab: 1 };
  },
  he(p) { p.top(0, 0, 0, .034, .042, .034, YS, 'metal', 0, 0, 0, 14); for (let i = 0; i < 3; i++) p.ekle(new T.TorusGeometry(.034 - Math.abs(i - 1) * .004, .0022, 5, 16), '#4a5636', 'metal', p.mat(0, (i - 1) * .017, 0, Math.PI / 2)); p.ekle(new T.CylinderGeometry(.012, .014, .02, 10), G2, 'metal', p.mat(0, .046, 0)).kutu(.018, .03, 0, .006, .06, .013, G2, 'metal', 0, 0, .28).ekle(new T.TorusGeometry(.011, .0018, 5, 12), G, 'metal', p.mat(-.02, .052, 0)); return { nam: [0, 0, 0], sag: [0, 0, 0], sol: null, el: 1, boy: .1 }; },
  flas(p) { p.ekle(new T.CylinderGeometry(.026, .026, .092, 14), '#8f959a', 'metal').ekle(new T.CylinderGeometry(.0285, .0285, .012, 14), S2, 'metal', p.mat(0, .043, 0)).ekle(new T.CylinderGeometry(.0285, .0285, .012, 14), S2, 'metal', p.mat(0, -.043, 0)).ekle(new T.CylinderGeometry(.0265, .0265, .014, 14), '#3f79b8', 'plastik', p.mat(0, .012, 0)); for (let i = 0; i < 6; i++) p.ekle(new T.SphereGeometry(.0052, 6, 5), SR, 'metal', p.mat(Math.cos(i * 1.047) * .0245, -.014, Math.sin(i * 1.047) * .0245)); p.ekle(new T.CylinderGeometry(.011, .012, .018, 10), G2, 'metal', p.mat(0, .057, 0)).kutu(.017, .034, 0, .005, .062, .012, G, 'metal', 0, 0, .22); return { nam: [0, 0, 0], sag: [0, 0, 0], sol: null, el: 1, boy: .1 }; },
  sis(p) { p.ekle(new T.CylinderGeometry(.029, .029, .11, 16), '#6d7470', 'metal').ekle(new T.CylinderGeometry(.0296, .0296, .02, 16), '#d9d4c4', 'plastik', p.mat(0, .02, 0)).ekle(new T.CylinderGeometry(.0296, .0296, .008, 16), '#4f8a52', 'plastik', p.mat(0, -.004, 0)).ekle(new T.CylinderGeometry(.031, .031, .006, 16), S2, 'metal', p.mat(0, .054, 0)).ekle(new T.CylinderGeometry(.031, .031, .006, 16), S2, 'metal', p.mat(0, -.054, 0)).ekle(new T.CylinderGeometry(.011, .012, .018, 10), G2, 'metal', p.mat(0, .066, 0)).kutu(.018, .04, 0, .005, .07, .012, G, 'metal', 0, 0, .2); return { nam: [0, 0, 0], sag: [0, 0, 0], sol: null, el: 1, boy: .12 }; },
  molotof(p) { p.ekle(new T.CylinderGeometry(.033, .034, .1, 14), '#4f7a4a', 'cam', p.mat(0, -.03, 0)).ekle(new T.CylinderGeometry(.013, .033, .04, 14), '#4f7a4a', 'cam', p.mat(0, .04, 0)).ekle(new T.CylinderGeometry(.013, .013, .05, 12), '#4f7a4a', 'cam', p.mat(0, .083, 0)).ekle(new T.CylinderGeometry(.0345, .0345, .035, 14), '#e2d7ba', 'plastik', p.mat(0, -.03, 0)).kutu(.008, .115, 0, .018, .05, .016, '#cfc3a8', 'kumas', .2, 0, -.5).kutu(.028, .1, .004, .016, .045, .014, '#b3a78c', 'kumas', 0, .4, -1); return { nam: [0, .12, 0], sag: [0, 0, 0], sol: null, el: 1, boy: .2 }; },
  c4(p) { for (const x of [-.045, 0, .045]) p.kutu(x, 0, 0, .042, .045, .2, '#c9b48a', 'plastik'); for (const z of [-.06, .06]) p.kutu(0, 0, z, .142, .05, .022, '#2b2d2f', 'kumas'); p.kutu(0, .032, 0, .095, .02, .11, S2, 'plastik').kutu(0, .044, -.03, .07, .006, .03, '#16301c', 'cam').kutu(.034, .045, .042, .012, .008, .012, '#d83a2a', 'plastik'); for (let i = 0; i < 9; i++) p.kutu(-.026 + (i % 3) * .018, .044, .002 + Math.floor(i / 3) * .016, .012, .006, .011, G2, 'plastik'); p.uzuv([.05, .02, -.08], [.02, .04, -.05], .003, .003, '#b8392c', 'plastik', 5).uzuv([-.05, .02, -.08], [-.02, .04, -.05], .003, .003, '#2f6a9c', 'plastik', 5); return { nam: [0, 0, 0], sag: [.06, -.02, .04], sol: [-.06, -.02, .04], c4: 1, boy: .2 }; },
};
Object.assign(TAN, ekTan({ T, S, S2, G, G2, AH, AH2, YS, KM, SR, TETIK, DURBUN, kabza }));
const sB = new Map();
// Bıçak modeli oyuncunun seçimine göre değişir
export const modelId = (id, bic) => id === 'bicak' && bic ? 'bicak_' + bic : id;
export function silahGeo(id) { if (!sB.has(id)) { const p = new Par(); p.boya = true; const b = (TAN[id] || TAN.bicak)(p); sB.set(id, { geo: p.geo(), ...b }); } return sB.get(id); }

/* ---------- Eldiven ---------- */
let eB = null;
export function eller() { if (eB) return eB; const yap = (sag) => { const p = new Par(), k = sag ? 1 : -1, E = '#3a3b38', E2 = '#4c4d48'; p.kutu(k * .012, -.002, .018, .036, .082, .062, E, 'kumas', .12, 0, 0, .3).kutu(k * .03, .004, .016, .01, .055, .045, E2, 'plastik', .12, 0, 0, .3);
    for (let i = 0; i < 3; i++) { const y = .012 - i * .0215; p.uzuv([k * .026, y, -.008], [k * .012, y - .001, -.032], .0105, .0100, E, 'kumas', 7).uzuv([k * .012, y - .001, -.032], [-k * .016, y - .002, -.029], .0100, .0095, E, 'kumas', 7).uzuv([-k * .016, y - .002, -.029], [-k * .021, y - .002, -.008], .0095, .0085, E2, 'kumas', 7); }
    p.uzuv([k * .024, .034, -.006], [k * .02, .036, -.044], .0105, .0098, E, 'kumas', 7).uzuv([k * .02, .036, -.044], [k * .008, .034, -.062], .0098, .0085, E2, 'kumas', 7); p.uzuv([k * .002, .036, .034], [-k * .02, .044, .012], .0125, .0112, E, 'kumas', 7).uzuv([-k * .02, .044, .012], [-k * .021, .043, -.016], .0112, .0095, E2, 'kumas', 7); return p.geo(); };
  // Alttan kavrayan el (tüfek ön kabzası)
  const alt = (() => { const p = new Par(), E = '#3a3b38', E2 = '#4c4d48'; p.kutu(-.004, -.016, .004, .06, .03, .09, E, 'kumas', 0, 0, .1, .35).kutu(-.004, -.029, .004, .045, .008, .06, E2, 'plastik', 0, 0, .1, .35); for (let i = 0; i < 4; i++) { const z = .03 - i * .0215; p.uzuv([.02, -.012, z], [.036, .006, z - .003], .0108, .0102, E, 'kumas', 7).uzuv([.036, .006, z - .003], [.026, .026, z - .004], .0102, .0088, E2, 'kumas', 7); } p.uzuv([-.026, -.012, .034], [-.038, .008, .012], .0128, .0115, E, 'kumas', 7).uzuv([-.038, .008, .012], [-.032, .026, -.012], .0115, .0095, E2, 'kumas', 7); return p.geo(); })();
  return eB = { sag: yap(true), sol: yap(false), alt }; }
const kB = new Map();
export function kolGeo(tk) { if (!kB.has(tk)) { const p = new Par(), r = TKG[tk]; p.uzuv([0, 0, 0], [0, .3, 0], .036, .056, r.gomlek, 'kumas', 12).ekle(new T.CylinderGeometry(.0385, .0385, .034, 12), '#2c2d2b', 'kumas', p.mat(0, .012, 0)).ekle(new T.CylinderGeometry(.041, .04, .012, 12), r.serit, 'kumas', p.mat(0, .06, 0)); kB.set(tk, p.geo()); } return kB.get(tk); }

/* ---------- Oyuncu gövdesi: 16 kemik ----------
 0 kalça 1 gövde 2 kafa 3 sağ üst kol 4 sağ ön kol 5 sol üst kol 6 sol ön kol 7 sağ uyluk 8 sağ baldır 9 sağ ayak 10 sol uyluk 11 sol baldır 12 sol ayak 13 sırt çantası(bomba) */
export const TKG = {
  A: { gomlek: '#8c6a42', pantolon: '#5b5038', yelek: '#6f4a2a', bas: '#3d3a2c', ten: '#b98a66', bot: '#4a3626', serit: '#e8742c', gog: '#3a2f22' },
  S: { gomlek: '#4d6b8c', pantolon: '#454f5a', yelek: '#2f4256', bas: '#41566c', ten: '#c49a78', bot: '#23262a', serit: '#4a9fd8', gog: '#1c2126' },
};
const gB = new Map();
export function govdeGeo(tk) {
  if (gB.has(tk)) return gB.get(tk); const p = new Par(), c = TKG[tk], A = tk === 'A';
  // kalça (merkez 0)
  p.kemik(0).kutu(0, 0, 0, .33, .19, .215, c.pantolon, 'kumas', 0, 0, 0, .35).kutu(0, .085, 0, .345, .05, .235, c.bot, 'kumas', 0, 0, 0, .25).kutu(0, .085, -.118, .05, .036, .012, '#8d9297', 'metal').kutu(.17, .02, .01, .06, .11, .1, c.gog, 'plastik').kutu(-.17, .04, -.03, .05, .09, .09, c.yelek, 'kumas');
  // gövde (merkez: göğüs altı, y 0 = bel)
  p.kemik(1).kutu(0, .1, 0, .345, .3, .215, c.gomlek, 'kumas', 0, 0, 0, .4).kutu(0, .33, .005, .4, .25, .225, c.gomlek, 'kumas', 0, 0, 0, .42).top(.185, .4, .005, .075, .07, .08, c.gomlek, 'kumas').top(-.185, .4, .005, .075, .07, .08, c.gomlek, 'kumas');
  p.kutu(0, .275, -.012, .345, .32, .262, c.yelek, 'kumas', 0, 0, 0, .22).kutu(.11, .43, 0, .06, .05, .25, c.yelek, 'kumas').kutu(-.11, .43, 0, .06, .05, .25, c.yelek, 'kumas'); for (const x of [-.105, 0, .105]) p.kutu(x, .17, -.152, .085, .12, .045, c.gog, 'kumas', 0, 0, 0, .2).kutu(x, .222, -.156, .087, .03, .05, c.yelek, 'kumas'); p.kutu(.09, .345, -.15, .09, .07, .03, c.gog, 'kumas').kutu(-.1, .36, -.15, .05, .11, .035, '#1e2022', 'plastik').uzuv([-.1, .41, -.15], [-.115, .53, -.13], .004, .003, '#1e2022', 'plastik', 5).kutu(0, .3, .15, .24, .26, .06, c.gog, 'kumas', 0, 0, 0, .25).kutu(0, .385, -.147, .1, .03, .014, c.serit, 'kumas').kutu(0, .4, .184, .15, .035, .01, c.serit, 'kumas');
  p.uzuv([0, .42, .005], [0, .53, -.005], .062, .056, A ? c.bas : c.ten, A ? 'kumas' : 'plastik', 10);
  // kafa (merkez 0 = isabet merkezi)
  p.kemik(2).top(0, 0, 0, .094, .122, .108, c.ten, 'plastik', 0, 0, 0, 16);
  if (A) { const P = '#6b5636', P2 = '#8a3a2a'; p.top(0, .032, .006, .1, .102, .114, c.bas, 'kumas', -.12, 0, 0, 16).kutu(0, .02, 0, .198, .036, .222, '#2e2b20', 'kumas', -.1, 0, 0, .35).kutu(0, .03, .118, .05, .03, .012, c.serit, 'kumas'); p.top(0, -.054, -.006, .1, .074, .114, P, 'kumas', .1, 0, 0, 14).kutu(0, -.078, -.092, .1, .07, .045, P, 'kumas', .3, 0, 0, .4).kutu(0, -.136, .008, .2, .075, .205, P, 'kumas', 0, 0, 0, .42).kutu(0, -.045, -.108, .118, .012, .022, P2, 'kumas', .1).kutu(0, -.082, -.114, .1, .01, .02, P2, 'kumas', .3).kutu(0, -.13, .01, .206, .014, .211, P2, 'kumas', 0, 0, 0, .3).uzuv([.06, -.13, .1], [.1, -.3, .15], .03, .018, P, 'kumas', 7); for (const x of [-.036, .036]) p.top(x, .0, -.097, .017, .0095, .011, '#e6e0d4', 'plastik', 0, 0, 0, 8).top(x, .0, -.106, .0072, .0085, .005, '#2a1c12', 'cam', 0, 0, 0, 6); }
  else { p.top(0, .04, .008, .122, .108, .136, c.bas, 'plastik', 0, 0, 0, 18).kutu(0, .038, -.115, .16, .022, .05, c.bas, 'plastik', .25).kutu(0, .012, .125, .2, .07, .04, c.bas, 'plastik', 0, 0, 0, .4).kutu(.118, -.012, .01, .03, .075, .075, c.gog, 'plastik', 0, 0, 0, .35).kutu(-.118, -.012, .01, .03, .075, .075, c.gog, 'plastik', 0, 0, 0, .35).kutu(0, .008, -.1, .165, .052, .045, '#20262c', 'plastik', 0, 0, 0, .4).kutu(0, .008, -.12, .145, .036, .016, '#4a7f9c', 'cam', 0, 0, 0, .4).kutu(0, -.066, -.075, .13, .075, .08, c.gog, 'kumas', .1, 0, 0, .4).kutu(0, .1, -.1, .045, .04, .03, '#2a3036', 'metal').kutu(0, .098, .132, .1, .03, .01, c.serit, 'kumas'); }
  // kollar: kemik ekseni +y boyunca (0 -> uzunluk)
  for (const [u, o] of [[3, 4], [5, 6]]) { p.kemik(u).uzuv([0, 0, 0], [0, .27, 0], .062, .05, c.gomlek, 'kumas', 10).ekle(new T.CylinderGeometry(.061, .064, .05, 12), c.serit, 'kumas', p.mat(0, .1, 0)); p.kemik(o).uzuv([0, 0, 0], [0, .215, 0], .05, .037, c.gomlek, 'kumas', 10).kutu(0, .02, .03, .07, .08, .04, c.gog, 'plastik', 0, 0, 0, .4).kutu(0, .262, 0, .052, .092, .07, '#3a3b38', 'kumas', 0, 0, 0, .4).ekle(new T.CylinderGeometry(.043, .043, .03, 10), '#2c2d2b', 'kumas', p.mat(0, .205, 0)); }
  for (const [u, b, a, k] of [[7, 8, 9, 1], [10, 11, 12, -1]]) { p.kemik(u).uzuv([0, 0, 0], [0, .42, 0], .104, .076, c.pantolon, 'kumas', 11).kutu(k * .085, .2, 0, .045, .13, .12, c.pantolon, 'kumas', 0, 0, 0, .3); p.kemik(b).uzuv([0, 0, 0], [0, .38, 0], .075, .055, c.pantolon, 'kumas', 10).kutu(0, .01, -.052, .1, .13, .045, A ? c.pantolon : '#22272c', A ? 'kumas' : 'plastik', 0, 0, 0, .4).uzuv([0, .24, .002], [0, .41, .002], .064, .06, c.bot, 'kumas', 10); p.kemik(a).kutu(0, -.045, -.045, .1, .085, .27, c.bot, 'kumas', 0, 0, 0, .35).kutu(0, -.085, -.045, .106, .022, .28, '#17181a', 'plastik', 0, 0, 0, .3); }
  p.kemik(13).kutu(0, .2, .24, .26, .3, .12, '#3a3c34', 'kumas', 0, 0, 0, .3).kutu(0, .25, .31, .16, .12, .05, '#4a4c42', 'kumas', 0, 0, 0, .3).kutu(.06, .33, .305, .02, .02, .012, '#d83a2a', 'plastik'); const g = p.geo(); gB.set(tk, g); return g;
}
