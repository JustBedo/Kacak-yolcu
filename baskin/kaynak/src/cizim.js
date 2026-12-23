// Görüntü motoru: harita örgüsü, ışık haritası, gökyüzü, dinamik gölge ve ışıklar.
import * as T from 'three';
import { MAL, MALADI } from './malzeme.js';
export const LMOL = 4;
export const KOK = { v: 'varlik/' };
const yuk = u => fetch(KOK.v + u).then(r => { if (!r.ok) throw Error('Yüklenemedi: ' + u); return r; });
export const MOBIL = typeof matchMedia !== 'undefined' && matchMedia('(pointer:coarse)').matches && !matchMedia('(any-pointer:fine)').matches;
export const G_AZ = MOBIL ? 5 : 12, I_AZ = MOBIL ? 3 : 6;
// Bütün malzemelerin ortak değişkenleri
export const ORT = {
  uKam: { value: new T.Vector3() }, uGun: { value: new T.Vector3(0, 1, 0) }, uSis: { value: new T.Color() }, uSisA: { value: new T.Vector2(40, 200) }, uPoz: { value: 1 },
  uG: { value: Array.from({ length: G_AZ }, () => new T.Vector4()) }, uGn: { value: 0 }, uI: { value: Array.from({ length: I_AZ }, () => new T.Vector4()) }, uIr: { value: Array.from({ length: I_AZ }, () => new T.Vector3()) }, uIn: { value: 0 }, uGo: { value: 0.3 }, uZ: { value: 0 },
};
export const ORTAK_GLSL = `
uniform vec3 uKam,uGun,uSis; uniform vec2 uSisA; uniform float uPoz,uZ;
uniform vec4 uI[${I_AZ}]; uniform vec3 uIr[${I_AZ}]; uniform int uIn;
vec3 tonla(vec3 x){x*=uPoz;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return pow(clamp(x,0.,1.),vec3(1./2.2));}
vec3 disik(vec3 p,vec3 n){vec3 l=vec3(0.);for(int i=0;i<${I_AZ};i++){if(i>=uIn)break;vec3 q=uI[i].xyz-p;float d=length(q),a=max(0.,1.-d/uI[i].w);l+=uIr[i]*a*a*(.3+.7*max(dot(n,q/max(d,.001)),0.));}return l;}
float gurultu(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 bitir(vec3 c,vec3 p){float f=smoothstep(uSisA.x,uSisA.y,distance(p,uKam));c=mix(c,uSis,f);return c+(gurultu(gl_FragCoord.xy)-.5)/255.;}
`;
const DV = `attribute vec2 uv1;attribute vec3 renk;varying vec2 vUv,vLm;varying vec3 vP,vN,vR;
void main(){vUv=uv;vLm=uv1;vR=renk;vN=normal;vP=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`;
const DF = `varying vec2 vUv,vLm;varying vec3 vP,vN,vR;uniform sampler2D uD,uLm;uniform float uLs,uPar,uGo;uniform vec4 uG[${G_AZ}];uniform int uGn;
${ORTAK_GLSL}
void main(){vec4 t=texture2D(uD,vUv);
#ifdef DEKAL
 if(t.a<.02)discard;
#endif
 vec3 a=t.rgb*vR,L=texture2D(uLm,vLm).rgb*uLs,n=normalize(vN);
 float lu=dot(L,vec3(.3,.6,.1)),gu=smoothstep(.45,1.1,lu)*step(.02,dot(n,uGun)),go=0.,ao=0.;
 for(int i=0;i<${G_AZ};i++){if(i>=uGn)break;vec3 w=vP-uG[i].xyz;float h=uG[i].w;
  float dd=dot(w.xz,w.xz);if(dd>36.)continue;
  ao=max(ao,.55*smoothstep(.62,.08,sqrt(dd))*smoothstep(.75,.0,abs(w.y))*max(n.y,0.));
  float b=uGun.y,d=dot(uGun,w),e=w.y,k=1.-b*b,q=clamp((e-b*d)/k,.12,h-.14);vec3 c=vec3(0.,q,0.)-w;float s=dot(c,uGun);if(s>0.){float m=length(c-uGun*s),y=.05+s*.035;go=max(go,1.-smoothstep(.25-y,.25+y,m));}}
 L*=mix(1.,uGo,go*gu)*(1.-ao);
 L+=disik(vP,n)+vec3(.03,.032,.036);
 vec3 c=a*L;
 if(uPar>0.){vec3 v=normalize(uKam-vP);float f=pow(1.-max(dot(n,v),0.),4.);c+=L*f*uPar;}
 gl_FragColor=vec4(bitir(tonla(c),vP),
#ifdef DEKAL
 t.a
#else
 1.
#endif
 );}`;
const GV = `varying vec3 vY;void main(){vY=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}`;
const GF = `varying vec3 vY;uniform sampler2D uD;float gur(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}void main(){vec3 d=normalize(vY);float u=atan(d.x,d.z)/6.2831853,e=asin(d.y)/1.5707963;vec2 q=vec2(u,(e+.35)/1.35);
vec2 dx=dFdx(q),dy=dFdy(q);dx.x-=floor(dx.x+.5);dy.x-=floor(dy.x+.5);
vec3 c=textureGrad(uD,q,dx,dy).rgb;gl_FragColor=vec4(c+(gur(gl_FragCoord.xy)-.5)/255.,1.);}`;

const dokuB = new Map();
export function doku(ad, o = {}) {
  if (dokuB.has(ad)) return dokuB.get(ad);
  const s = new Promise((ok, no) => new T.TextureLoader().load(KOK.v + ad + '.webp', t => {
    t.colorSpace = o.duz ? T.NoColorSpace : T.SRGBColorSpace; if (o.sar !== false) t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = o.an ?? (MOBIL ? 4 : 8);
    if (o.lm) { t.flipY = false; t.generateMipmaps = false; t.minFilter = T.LinearFilter; t.wrapS = t.wrapT = T.ClampToEdgeWrapping; t.anisotropy = 1; } ok(t);
  }, undefined, () => no(Error('Doku yüklenemedi: ' + ad)))); dokuB.set(ad, s); return s;
}
export class Harita {
  static async yukle(ad, ilerle = () => { }) {
    const h = new Harita(), m = h.m = await (await yuk(ad + '.json')).json(); ilerle(0.15);
    const [bin, son, lm, dk, dkj, gk] = await Promise.all([yuk(ad + '.bin').then(r => r.arrayBuffer()), yuk(ad + '.son').then(r => r.arrayBuffer()), doku(ad + '_lm', { lm: 1 }), doku('dekal', { sar: false }), yuk('dekal.json').then(r => r.json()), doku('g_' + m.gokdoku, { duz: 1 })]); ilerle(0.6);
    h.son = new Uint8Array(son); h.lmDoku = lm; h.dkAtlas = dkj; const g = new T.BufferGeometry(), { v, i, gr } = m.orgu; let o = 0;
    const al = (C, n) => { const a = new C(bin, o, n); o += a.byteLength; return a; };
    g.setAttribute('position', new T.BufferAttribute(al(Float32Array, v * 3), 3)); g.setAttribute('uv', new T.BufferAttribute(al(Float32Array, v * 2), 2)); g.setAttribute('uv1', new T.BufferAttribute(al(Uint16Array, v * 2), 2, true));
    g.setAttribute('normal', new T.BufferAttribute(al(Int8Array, v * 4), 4, true)); g.setAttribute('renk', new T.BufferAttribute(al(Uint8Array, v * 4), 4, true)); g.setIndex(new T.BufferAttribute(al(Uint32Array, i), 1));
    const ms = []; const PAR = { karo: .10, cam: .5, fayans: .10, metal: .05 };
    const td = await Promise.all(gr.map(q => doku('d_' + MALADI[q[0]]))); ilerle(0.9);
    gr.forEach((q, k) => { g.addGroup(q[1], q[2], k); ms.push(new T.ShaderMaterial({ vertexShader: DV, fragmentShader: DF, uniforms: { ...ORT, uD: { value: td[k] }, uLm: { value: lm }, uLs: { value: LMOL }, uPar: { value: PAR[MALADI[q[0]]] || 0 } } })); });
    g.computeBoundingSphere(); h.kok = new T.Group(); h.orgu = new T.Mesh(g, ms); h.orgu.frustumCulled = false; h.kok.add(h.orgu);
    // Dekaller
    const dn = m.dek.length, dp = [], du = [], dl = [], dr = [], dN = [], di = [];
    m.dek.forEach((d, k) => { const a = dkj[d.d]; if (!a) { console.warn('dekal yok', d.d); return; } const b = dp.length / 3; dp.push(...d.v); du.push(a[0], a[1], a[2], a[1], a[2], a[3], a[0], a[3]); dl.push(...d.l); const e = [0, 1, 2].map(q => d.v[3 + q] - d.v[q]), f = [0, 1, 2].map(q => d.v[9 + q] - d.v[q]); const n = [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]], u = Math.hypot(...n); for (let q = 0; q < 4; q++) { dr.push(...d.t); dN.push(n[0] / u, n[1] / u, n[2] / u); } di.push(b, b + 1, b + 2, b, b + 2, b + 3); });
    if (dn) { const q = new T.BufferGeometry(); for (const [a, s, d] of [['position', 3, dp], ['uv', 2, du], ['uv1', 2, dl], ['renk', 3, dr], ['normal', 3, dN]]) q.setAttribute(a, new T.Float32BufferAttribute(d, s)); q.setIndex(di); const M = new T.ShaderMaterial({ vertexShader: DV, fragmentShader: DF, defines: { DEKAL: 1 }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, uniforms: { ...ORT, uD: { value: dk }, uLm: { value: lm }, uLs: { value: LMOL }, uPar: { value: 0 } } }); const ms2 = new T.Mesh(q, M); ms2.frustumCulled = false; ms2.renderOrder = 1; h.kok.add(ms2); }
    const gs = new T.Mesh(new T.BoxGeometry(2, 2, 2), new T.ShaderMaterial({ vertexShader: GV, fragmentShader: GF, uniforms: { uD: { value: gk } }, side: T.BackSide, depthWrite: false, depthFunc: T.LessEqualDepth })); gs.frustumCulled = false; gs.renderOrder = 0.5; h.kok.add(gs);
    ilerle(1); return h;
  }
  uygula() {
    const m = this.m; ORT.uGun.value.set(...m.gun.yon).normalize(); ORT.uSis.value.set(m.sis.renk); const c = parseInt(m.sis.renk.slice(1), 16); ORT.uSis.value.r = (c >> 16) / 255; ORT.uSis.value.g = (c >> 8 & 255) / 255; ORT.uSis.value.b = (c & 255) / 255;
    ORT.uSisA.value.set(m.sis.yakin, m.sis.uzak); ORT.uPoz.value = m.pozlama; ORT.uGo.value = m.gok.kapali ? 1 : 0.3;
  }
  // Işık sondası: konumdaki üst/alt ortam ışığı ve güneş görünürlüğü
  sonda(x, y, z, o) {
    const s = this.m.sonda, ny = s.ys.length; let k = 0; while (k < ny - 2 && y > s.ys[k + 1]) k++; const ty = ny > 1 ? Math.min(1, Math.max(0, (y - s.ys[k]) / (s.ys[k + 1] - s.ys[k]))) : 0;
    const fx = Math.min(s.nx - 1.001, Math.max(0, (x - s.x) / s.g - .5)), fz = Math.min(s.nz - 1.001, Math.max(0, (z - s.z) / s.g - .5)), ix = fx | 0, iz = fz | 0, tx = fx - ix, tz = fz - iz, d = this.son; o.fill(0);
    for (let c = 0; c < 8; c++) { const a = c & 1, b = c >> 1 & 1, e = c >> 2, w = (a ? tx : 1 - tx) * (b ? tz : 1 - tz) * (e ? ty : 1 - ty); if (w < 1e-4) continue; const q = (((k + (e && ny > 1 ? 1 : 0)) * s.nz + iz + b) * s.nx + ix + a) * 7; for (let i = 0; i < 6; i++) { const v = d[q + i] / 255; o[i] += v * v * LMOL * w; } o[6] += d[q + 6] / 255 * w; }
    return o;
  }
  yoket() { this.kok.traverse(o => { o.geometry?.dispose(); [].concat(o.material || []).forEach(m => m.dispose()); }); this.lmDoku.dispose(); dokuB.delete(this.m.ad + '_lm'); }
}
// Kısa ömürlü ışıklar (namlu alevi, patlama)
const isl = [];
export function isikEkle(x, y, z, yari, r, g, b, sure) { isl.push({ x, y, z, w: yari, r, g, b, t: sure, s: sure }); if (isl.length > 24) isl.shift(); }
export function isiklariGuncelle(dt, ek) {
  for (let i = isl.length - 1; i >= 0; i--) { isl[i].t -= dt; if (isl[i].t <= 0) isl.splice(i, 1); }
  const l = (ek ? isl.concat(ek) : isl).slice(-I_AZ); ORT.uIn.value = l.length; l.forEach((q, i) => { const k = q.s ? q.t / q.s : 1; ORT.uI.value[i].set(q.x, q.y, q.z, q.w); ORT.uIr.value[i].set(q.r * k, q.g * k, q.b * k); });
}
export function cizici(tuval, o = {}) {
  const r = new T.WebGLRenderer({ canvas: tuval, antialias: o.kenar !== false, powerPreference: 'high-performance', stencil: false, preserveDrawingBuffer: !!o.sakla });
  r.toneMapping = T.NoToneMapping; r.autoClear = false; r.info.autoReset = false; return r;
}
