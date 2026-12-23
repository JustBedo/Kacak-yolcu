// Dumanı ekrana çizer. Önce sahnenin derinliği küçük bir görüntüye alınır, sonra her pikselin ışını dumanın içinde
// adım adım yürür, çıkan görüntü asıl sahneye bindirilir. Görünürde duman yoksa hiçbir şey çalışmaz.
import * as T from 'three';
import { ORT, ORTAK_GLSL, MOBIL, DERIN } from './cizim.js';
import { SG, SX, SY, SZ } from './sis.js';
const AZ = 8, N = SX * SY * SZ, NX = 12, NY = 7, NZ = 12; // aynı anda en çok 8 duman; ışık 1 m aralıkla ölçülür
const KALITE = MOBIL ? [0, [.28, 20, .28, .5], [.34, 24, .23, .44], [.42, 30, .19, .38]] : [0, [.34, 24, .24, .46], [.44, 32, .19, .38], [.5, 42, .16, .32]]; // [ölçek, en çok adım, duman içi adım, boşluk adımı]
// Döşenebilir 32³ gürültü: r pamuk gibi topaklar, g ve b kıvrım
function gurDoku() {
  const n = 32, d = new Uint8Array(n * n * n * 4); let t = 7; const r = () => { t = (t * 16807) % 2147483647; return t / 2147483647; };
  const hucre = m => { const P = new Float32Array(m * m * m * 3).map(r), o = new Float32Array(n * n * n); for (let k = 0, q = 0; k < n; k++) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++, q++) { const x = i / n * m, y = j / n * m, z = k / n * m, X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z); let en = 9; for (let c = -1; c <= 1; c++) for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { const h = (((Z + c + m) % m) * m + (Y + b + m) % m) * m + (X + a + m) % m, u = X + a + P[h * 3] - x, v = Y + b + P[h * 3 + 1] - y, w = Z + c + P[h * 3 + 2] - z, e = u * u + v * v + w * w; if (e < en) en = e; } o[q] = Math.max(0, 1 - Math.sqrt(en)); } return o; };
  const deger = m => { const P = new Float32Array(m * m * m).map(r), o = new Float32Array(n * n * n), s = v => v * v * (3 - 2 * v); for (let k = 0, q = 0; k < n; k++) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++, q++) { const x = i / n * m, y = j / n * m, z = k / n * m, X = x | 0, Y = y | 0, Z = z | 0, u = s(x - X), v = s(y - Y), w = s(z - Z), g = (a, b, c) => P[(((Z + c) % m) * m + (Y + b) % m) * m + (X + a) % m], l = (a, b, k) => a + (b - a) * k; o[q] = l(l(l(g(0, 0, 0), g(1, 0, 0), u), l(g(0, 1, 0), g(1, 1, 0), u), v), l(l(g(0, 0, 1), g(1, 0, 1), u), l(g(0, 1, 1), g(1, 1, 1), u), v), w); } return o; };
  const a = hucre(4), b = hucre(8), c = deger(4), e = deger(4), f = deger(8); for (let q = 0; q < n * n * n; q++) { d[q * 4] = Math.min(255, (a[q] * .66 + b[q] * .34 - .12) * 1.45 * 255); d[q * 4 + 1] = c[q] * 255; d[q * 4 + 2] = (e[q] * .7 + f[q] * .3) * 255; d[q * 4 + 3] = 255; }
  const D = new T.Data3DTexture(d, n, n, n); D.format = T.RGBAFormat; D.minFilter = D.magFilter = T.LinearFilter; D.wrapS = D.wrapT = D.wrapR = T.RepeatWrapping; D.needsUpdate = true; return D;
}
const ISIN = `uniform vec3 uIl,uSg,uYk,uKa[${AZ}],uKb[${AZ}];uniform vec2 uYf,uBoy;uniform int uKn;
vec2 kutu(vec3 a,vec3 b,vec3 d){vec3 p=(a-uKam)/d,q=(b-uKam)/d,m=min(p,q),M=max(p,q);return vec2(max(max(m.x,m.y),m.z),min(min(M.x,M.y),M.z));}
float giris(vec3 d){float g=1e9;for(int i=0;i<${AZ};i++){if(i>=uKn)break;vec2 t=kutu(uKa[i],uKb[i],d);if(t.y>max(t.x,0.))g=min(g,max(t.x,0.));}return g;}
vec3 isin(){vec2 e=gl_FragCoord.xy/uBoy*2.-1.;vec3 d=uIl+uSg*e.x+uYk*e.y;return d+step(abs(d),vec3(1e-5))*2e-5;}`;
// Işığın alt sınırı: karanlık yerde duman kararmaz, gri kalır (.125)
const YF = `uniform highp sampler3D uH,uN;uniform highp sampler2D uDer;uniform vec3 uO,uA,uB,uAmb,uGnr,uTon;uniform float uSol,uFaz;${ORTAK_GLSL}${ISIN}
void main(){vec3 d=isin();vec2 k=kutu(uA,uB,d);float a=max(k.x,uYf.x),b=k.y;if(b<=a)discard;
 float z=texelFetch(uDer,ivec2(gl_FragCoord.xy),0).r,s=uYf.x*uYf.y/(uYf.y-z*(uYf.y-uYf.x));if(s>giris(d))b=min(b,s);if(b<=a)discard;
 float L=length(d),g=1.,w=0.,tw=0.,t=a+gurultu(gl_FragCoord.xy)*DOLU/L;vec3 C=vec3(0.);
 for(int i=0;i<ADIM;i++){if(t>=b||g<.015)break;vec3 p=uKam+d*t,n=textureLod(uN,p*vec3(.29,.33,.29)+vec3(uFaz*.004,-uFaz*.026,uFaz*.007),0.).rgb;
  vec3 x=textureLod(uH,(p+(n.gbr-.5)*vec3(.5,.34,.5)-uO)*vec3(${(1 / (SX * SG)).toFixed(6)},${(1 / (SY * SG)).toFixed(6)},${(1 / (SZ * SG)).toFixed(6)}),0.).rgb;float u=BOS;
  if(x.r>.01){u=DOLU;float y=n.r*.6+textureLod(uN,p*.93+vec3(.3,-uFaz*.045,.1),0.).r*.4,D=clamp((x.r-(1.-uSol)*1.3-(1.-y)*.80)*2.3,0.,1.);
   if(D>0.){float l=1.-exp(-6.*D*min(u,(b-t)*L));vec3 q=uAmb*x.g*x.g+uGnr*x.b;q+=max(0.,.125/uPoz-dot(q,vec3(.3,.6,.1)));C+=g*l*q*(.42+.72*y);tw+=g*l*t;w+=g*l;g*=1.-l;}}
  t+=u/L;}
 float A=min(1.,(1.-g)*1.02);if(A<.004)discard;vec3 P=uKam+d*(tw/w),c=C/w*uTon+disik(P,-d/L)*.6;gl_FragColor=vec4(bitir(tonla(c),P)*A,A);}`;
const BF = `uniform sampler2D uS;uniform vec2 uTb;${ORTAK_GLSL}${ISIN}
void main(){vec3 d=isin();float g=giris(d);if(g>1e8)discard;vec2 u=gl_FragCoord.xy/uBoy;vec4 c=(texture2D(uS,u-uTb*.5)+texture2D(uS,u+uTb*.5)+texture2D(uS,u+uTb*vec2(.5,-.5))+texture2D(uS,u+uTb*vec2(-.5,.5)))*.25;if(c.a<.003)discard;
 gl_FragDepth=g<=uYf.x?0.:clamp(uYf.y/(uYf.y-uYf.x)*(1.-uYf.x/g),0.,1.);gl_FragColor=vec4(c.rgb+(gurultu(gl_FragCoord.xy)-.5)/255.*c.a,c.a);}`;
const LG = new Float32Array(256).map((_, i) => Math.sqrt(.30 + .70 * Math.exp(-i / 255 * 2.4))), LS = new Float32Array(256).map((_, i) => Math.exp(-i / 255 * 2.6));
const ON = { blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, transparent: true, depthWrite: false };
let gur = null; const o7 = new Float32Array(7), v0 = new T.Vector3(), v1 = new T.Vector3(), v2 = new T.Vector3(), m4 = new T.Matrix4(), pr = new T.Frustum(), rn = new T.Color();
export class SisCiz {
  constructor(sahne) {
    this.sahne = sahne; this.y = []; this.gor = []; this.sah = new T.Scene(); gur ||= gurDoku(); this.kal = 0; this.rw = this.rh = 0;
    this.K = { uIl: { value: new T.Vector3() }, uSg: { value: new T.Vector3() }, uYk: { value: new T.Vector3() }, uKa: { value: Array.from({ length: AZ }, () => new T.Vector3()) }, uKb: { value: Array.from({ length: AZ }, () => new T.Vector3()) }, uYf: { value: new T.Vector2() }, uKn: { value: 0 } }; this.uBoy = { value: new T.Vector2() }; this.uDer = { value: null }; this.uS = { value: null }; this.uTam = { value: new T.Vector2() }; this.uTb = { value: new T.Vector2() };
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3)); this.son = new T.Mesh(g, new T.ShaderMaterial({ vertexShader: 'void main(){gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: BF, uniforms: { ...ORT, ...this.K, uBoy: this.uTam, uS: this.uS, uTb: this.uTb }, ...ON })); this.son.frustumCulled = false; this.son.renderOrder = 4.5; this.son.visible = false; sahne.add(this.son);
  }
  yuva() {
    let y = this.y.find(q => !q.s); if (y) return y; if (this.y.length >= AZ) return null; const dat = new Uint8Array(N * 4), dok = new T.Data3DTexture(dat, SX, SY, SZ); dok.format = T.RGBAFormat; dok.minFilter = dok.magFilter = T.LinearFilter; const Q = KALITE[this.kal || 2];
    const m = new T.ShaderMaterial({ vertexShader: 'void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}', fragmentShader: YF, side: T.BackSide, depthTest: false, defines: { ADIM: Q[1], DOLU: Q[2].toFixed(3), BOS: Q[3].toFixed(3) }, uniforms: { ...ORT, ...this.K, uBoy: this.uBoy, uDer: this.uDer, uH: { value: dok }, uN: { value: gur }, uO: { value: new T.Vector3() }, uA: { value: new T.Vector3() }, uB: { value: new T.Vector3() }, uAmb: { value: new T.Vector3() }, uGnr: { value: new T.Vector3() }, uTon: { value: new T.Vector3(1, 1, 1) }, uSol: { value: 1 }, uFaz: { value: 0 } }, ...ON });
    y = { s: null, dat, dok, g: new Float32Array(N), b: new Float32Array(N), kom: null, mesh: new T.Mesh(this.kg ||= new T.BoxGeometry(1, 1, 1), m), kutu: new T.Box3() }; y.mesh.frustumCulled = false; this.sah.add(y.mesh); this.y.push(y); return y;
  }
  // s: Sis, h: Harita (ışık ölçümü), tk: atanın takımı (hafif renk)
  ekle(s, h, tk) {
    const y = this.yuva(); if (!y || s.bos) return null; const { ox, oy, oz, li, a, b } = s.k, gr = h.m.gun.renk, u = y.mesh.material.uniforms, A = new Float32Array(NX * NY * NZ), G = new Float32Array(NX * NY * NZ), rk = [0, 0, 0]; let en = .02, tp = 0;
    for (let k = 0, q = 0; k < NZ; k++) for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++, q++) { const X = ox + i, Y = oy + j, Z = oz + k; h.sonda(X, Y, Z, o7); const c = [0, 1, 2].map(e => o7[e] * .66 + o7[3 + e] * .34 + .02), l = c[0] * .3 + c[1] * .6 + c[2] * .1; A[q] = l; G[q] = o7[6]; if (X > a[0] - .5 && X < b[0] + .5 && Y > a[1] && Y < b[1] + .5 && Z > a[2] - .5 && Z < b[2] + .5) { en = Math.max(en, l); tp += l; for (let e = 0; e < 3; e++) rk[e] += c[e]; } }
    for (let k = 0, q = 0; k < SZ; k++) { const z = Math.min(NZ - 1.001, (k + .5) * SG), Z = z | 0, w = z - Z; for (let j = 0; j < SY; j++) { const f = Math.min(NY - 1.001, (j + .5) * SG), Y = f | 0, v = f - Y; for (let i = 0; i < SX; i++, q++) { const x = Math.min(NX - 1.001, (i + .5) * SG), X = x | 0, t = x - X, p = (Z * NY + Y) * NX + X; let c = 0, d = 0; for (let e = 0; e < 8; e++) { const wg = (e & 1 ? t : 1 - t) * (e & 2 ? v : 1 - v) * (e & 4 ? w : 1 - w), n = p + (e & 1) + (e & 2 ? NX : 0) + (e & 4 ? NX * NY : 0); c += A[n] * wg; d += G[n] * wg; } y.g[q] = Math.sqrt(Math.min(1, c / en)) * 255; y.b[q] = d * 255; } } }
    // Her hücrenin üstündeki ve güneş yönündeki üçer komşusu: dumanın kendi gölgesi. N, hep boş olan hücre
    const kom = y.kom = new Int32Array(li.length * 6), g = ORT.uGun.value; for (let q = 0; q < li.length; q++) { const c = li[q], i = c % SX, j = (c / SX | 0) % SY, k = c / (SX * SY) | 0; [1, 3, 5].forEach((e, m) => { kom[q * 6 + m] = j + e < SY ? c + e * SX : N; }); [1.6, 3.6, 6.5].forEach((e, m) => { const X = Math.round(i + g.x * e), Y = Math.round(j + g.y * e), Z = Math.round(k + g.z * e); kom[q * 6 + 3 + m] = X < 0 || Y < 0 || Z < 0 || X >= SX || Y >= SY || Z >= SZ ? N : (Z * SY + Y) * SX + X; }); }
    for (let q = 0; q < N; q++) { y.dat[q * 4] = 0; y.dat[q * 4 + 1] = y.g[q]; y.dat[q * 4 + 2] = y.b[q]; }
    const t = tp || 1; u.uAmb.value.set(rk[0] / t * en, rk[1] / t * en, rk[2] / t * en).multiplyScalar(.70); u.uGnr.value.set(gr[0], gr[1], gr[2]).multiplyScalar(.30); u.uTon.value.set(...(tk === 'A' ? [1.03, 1, .95] : tk === 'S' ? [.95, .99, 1.04] : [1, 1, 1])); u.uO.value.set(ox, oy, oz); u.uA.value.set(a[0] - .4, a[1] - .4, a[2] - .4); u.uB.value.set(b[0] + .4, b[1] + .4, b[2] + .4);
    y.kutu.min.copy(u.uA.value); y.kutu.max.copy(u.uB.value); y.kutu.getCenter(y.mesh.position); y.kutu.getSize(y.mesh.scale); y.s = s; y.mesh.visible = false; y.bayat = true; this.yaz(y); return y;
  }
  sil(s) { const y = this.y.find(q => q.s === s); if (y) { y.s = null; y.mesh.visible = false; } }
  degisti(s) { const y = this.y.find(q => q.s === s); if (y) y.bayat = true; }
  yaz(y) { const { li } = y.s.k, d = y.s.d, D = y.dat, K = y.kom, g = y.g, b = y.b; for (let q = 0, p = 0; q < li.length; q++, p += 6) { const a = li[q], c = a * 4; D[c] = d[a]; D[c + 1] = g[a] * LG[(d[K[p]] + d[K[p + 1]] + d[K[p + 2]]) / 3 | 0]; D[c + 2] = b[a] * LS[(d[K[p + 3]] + d[K[p + 4]] + d[K[p + 5]]) / 3 | 0]; } y.dok.needsUpdate = true; y.bayat = false; }
  boyutla(W, H, kal) {
    if (this.kal !== kal) { this.kal = kal; const Q = KALITE[kal]; for (const y of this.y) { const m = y.mesh.material; m.defines = { ADIM: Q[1], DOLU: Q[2].toFixed(3), BOS: Q[3].toFixed(3) }; m.needsUpdate = true; } }
    const o = KALITE[kal][0], w = Math.max(64, Math.round(W * o)), h = Math.max(36, Math.round(H * o)); this.uTam.value.set(W, H); if (w === this.rw && h === this.rh) return; this.rw = w; this.rh = h; this.rtD?.depthTexture.dispose(); this.rtD?.dispose(); this.rtS?.dispose(); const d = new T.DepthTexture(w, h, T.UnsignedIntType); d.minFilter = d.magFilter = T.NearestFilter;
    this.rtD = new T.WebGLRenderTarget(w, h, { minFilter: T.NearestFilter, magFilter: T.NearestFilter, depthTexture: d, depthBuffer: true, stencilBuffer: false }); this.rtS = new T.WebGLRenderTarget(w, h, { minFilter: T.LinearFilter, magFilter: T.LinearFilter, depthBuffer: false }); this.uDer.value = d; this.uS.value = this.rtS.texture; this.uBoy.value.set(w, h); this.uTb.value.set(1 / w, 1 / h);
  }
  // Asıl çizimden hemen önce çağrılır
  hazirla(r, kam, W, H, kal) {
    const l = this.gor; l.length = 0; this.son.visible = false; let var_ = false; for (const y of this.y) { y.mesh.visible = false; if (y.s) var_ = true; } if (!var_) return false; kam.updateMatrixWorld(); pr.setFromProjectionMatrix(m4.multiplyMatrices(kam.projectionMatrix, kam.matrixWorldInverse)); const k = ORT.uKam.value; for (const y of this.y) if (y.s && y.s.sol > 0 && pr.intersectsBox(y.kutu)) { y.u = y.kutu.distanceToPoint(k) * 100 + y.mesh.position.distanceTo(k); l.push(y); } if (!l.length) return false;
    this.boyutla(W, H, kal); l.sort((a, b) => b.u - a.u); const e = kam.matrixWorld.elements, P = kam.projectionMatrix.elements, K = this.K; K.uSg.value.set(e[0], e[1], e[2]).multiplyScalar(1 / P[0]); K.uYk.value.set(e[4], e[5], e[6]).multiplyScalar(1 / P[5]); K.uIl.value.set(-e[8], -e[9], -e[10]); K.uYf.value.set(kam.near, kam.far); K.uKn.value = l.length;
    l.forEach((y, i) => { const u = y.mesh.material.uniforms; K.uKa.value[i].copy(u.uA.value); K.uKb.value[i].copy(u.uB.value); y.mesh.visible = true; y.mesh.renderOrder = i; u.uSol.value = y.s.sol; u.uFaz.value = y.s.t; if (y.bayat) this.yaz(y); });
    r.getClearColor(rn); const ca = r.getClearAlpha(), mk = kam.layers.mask; kam.layers.set(DERIN); r.setRenderTarget(this.rtD); r.clear(false, true, false); r.render(this.sahne, kam); kam.layers.mask = mk; r.setRenderTarget(this.rtS); r.setClearColor(0, 0); r.clear(true, false, false); r.render(this.sah, kam); r.setRenderTarget(null); r.setClearColor(rn, ca); this.son.visible = true; return true;
  }
  yoket() { this.sahne.remove(this.son); this.son.geometry.dispose(); this.son.material.dispose(); for (const y of this.y) { y.dok.dispose(); y.mesh.material.dispose(); } this.kg?.dispose(); this.rtD?.depthTexture.dispose(); this.rtD?.dispose(); this.rtS?.dispose(); this.y.length = 0; }
}
