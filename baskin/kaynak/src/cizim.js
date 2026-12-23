// Görüntü motoru: harita örgüsü, ışık haritası, gökyüzü, dinamik gölge ve ışıklar.
import * as T from 'three';
import { MAL, MALADI } from './malzeme.js';
import { haritaUygula } from './duzen.js';
import { DuzenCiz } from './duzenciz.js';
export const LMOL = 4;
export const KOK = { v: 'varlik/' };
// Bağlantı koparsa birkaç kez yeniden dener (saklayıcı yokken gerekir, varken yeniden denemeyi o yapar)
export async function dene(f, kez = 4) { for (let i = 1; ; i++) try { return await f(); } catch (e) { if (i >= kez) throw e; await new Promise(c => setTimeout(c, 350 * 2 ** i)); } }
export const yuk = (u, al) => dene(async () => { const r = await fetch(KOK.v + u); if (!r.ok) throw Error('Yüklenemedi: ' + u); return r[al](); });
export const MOBIL = typeof matchMedia !== 'undefined' && matchMedia('(pointer:coarse)').matches && !matchMedia('(any-pointer:fine)').matches;
export const G_AZ = MOBIL ? 5 : 12, I_AZ = MOBIL ? 3 : 6;
// Bütün malzemelerin ortak değişkenleri
export const ORT = {
  uKam: { value: new T.Vector3() }, uGun: { value: new T.Vector3(0, 1, 0) }, uSis: { value: new T.Color() }, uSisA: { value: new T.Vector2(40, 200) }, uPoz: { value: 1 },
  uG: { value: Array.from({ length: G_AZ }, () => new T.Vector4()) }, uGn: { value: 0 }, uI: { value: Array.from({ length: I_AZ }, () => new T.Vector4()) }, uIr: { value: Array.from({ length: I_AZ }, () => new T.Vector3()) }, uIn: { value: 0 }, uGo: { value: 0.3 }, uZ: { value: 0 }, uIst: { value: new T.Vector3() },
};
export const ORTAK_GLSL = `
uniform vec3 uKam,uGun,uSis; uniform vec2 uSisA; uniform float uPoz,uZ;
uniform vec4 uI[${I_AZ}]; uniform vec3 uIr[${I_AZ}]; uniform int uIn;
vec3 tonla(vec3 x){x*=uPoz*.92;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=pow(clamp(x,0.,1.),vec3(1./2.2));float l=dot(x,vec3(.3,.59,.11));x=mix(vec3(l)*vec3(1.,.995,.985),x,.84-.20*smoothstep(.45,.95,l));return clamp(mix(x,x*x*(3.-2.*x),.10)*vec3(.985,.985,1.005),0.,1.);}
vec3 disik(vec3 p,vec3 n){vec3 l=vec3(0.);for(int i=0;i<${I_AZ};i++){if(i>=uIn)break;vec3 q=uI[i].xyz-p;float d=length(q),a=max(0.,1.-d/uI[i].w);l+=uIr[i]*a*a*(.3+.7*max(dot(n,q/max(d,.001)),0.));}return l;}
float gurultu(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 bitir(vec3 c,vec3 p){float f=smoothstep(uSisA.x,uSisA.y,distance(p,uKam));c=mix(c,uSis,f);return c+(gurultu(gl_FragCoord.xy)-.5)/255.;}
`;
const DV = `#ifdef SONDALI
attribute vec3 isik;varying vec3 vIs;
#endif
attribute vec2 uv1;attribute vec3 renk;varying vec2 vUv,vLm;varying vec3 vP,vN,vR;
void main(){
#ifdef SONDALI
vIs=isik;
#endif
vUv=uv;vLm=uv1;vR=renk;vN=normal;vP=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`;
const DF = `#ifdef SONDALI
varying vec3 vIs;
#endif
varying vec2 vUv,vLm;varying vec3 vP,vN,vR;uniform sampler2D uD,uLm;uniform float uLs,uPar,uGo;uniform vec3 uIst;uniform vec4 uG[${G_AZ}];uniform int uGn;
${ORTAK_GLSL}
void main(){
#ifdef SU
 vec3 L=texture2D(uLm,vLm).rgb*uLs,v=normalize(uKam-vP);float ds=distance(uKam,vP),yu=step(.5,abs(vN.y));vec2 q=mix(vec2(vP.x+vP.z,vP.y*.35),vP.xz,yu);vec2 a1=mix(vec2(0.,uZ*1.1),vec2(uZ*.035,uZ*.06),yu),a2=mix(vec2(.4,uZ*1.45),vec2(-uZ*.05,uZ*.03),yu);
 vec3 t1=texture2D(uD,q*.23+a1).rgb,t2=texture2D(uD,q*.41+a2+.37).rgb,t3=texture2D(uD,q*.9-a1*1.7).rgb;float h=t1.g+t2.g*.7+t3.g*.35;vec2 e=vec2(t1.r-t2.b*.8+(t3.r-t3.b*.7)*.4,t2.r-t1.b*.8+(t3.g-t3.b)*.3)-.02;
 vec3 n=normalize(mix(normalize(vN),vec3(0.,1.,0.),yu)+vec3(e.x,0.,e.y)*1.1/(1.+ds*.05));float f=.03+.97*pow(1.-clamp(dot(n,v),0.,1.),4.);vec3 r=reflect(-v,n);float lu=dot(L,vec3(.3,.6,.1));
 vec3 gk=mix(uSis,uSis*vec3(.42,.6,.82),clamp(r.y*1.3,0.,1.));gk*=gk*1.05;vec3 c=vec3(.035,.105,.095)*L*(.55+h)+gk*f*.85*clamp(lu*1.6,.12,1.)+uIst*pow(max(dot(r,uGun),0.),260.)*step(.5,lu);
 float kp=smoothstep(1.12,1.42,h)*.35+(1.-yu)*(.35+.5*smoothstep(.55,1.1,h));c=mix(c,L*.62,kp);c+=disik(vP,n)*.2;gl_FragColor=vec4(bitir(tonla(c),vP),clamp(.62+f*.5+kp,0.,1.));
#else
 vec4 t=texture2D(uD,vUv);
#ifdef DEKAL
 if(t.a<.02)discard;
#endif
#ifdef SONDALI
 vec3 a=t.rgb*vR,L=vIs,n=normalize(vN);
#else
 vec3 a=t.rgb*vR,L=texture2D(uLm,vLm).rgb*uLs,n=normalize(vN);
#endif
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
 );
#endif
}`;
const GV = `varying vec3 vY;void main(){vY=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}`;
const GF = `varying vec3 vY;uniform sampler2D uD;float gur(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}void main(){vec3 d=normalize(vY);float u=atan(d.x,d.z)/6.2831853,e=asin(d.y)/1.5707963;vec2 q=vec2(u,(e+.35)/1.35);
vec2 dx=dFdx(q),dy=dFdy(q);dx.x-=floor(dx.x+.5);dy.x-=floor(dy.x+.5);
vec3 c=textureGrad(uD,q,dx,dy).rgb;gl_FragColor=vec4(c+(gur(gl_FragCoord.xy)-.5)/255.,1.);}`;

// Yalnızca derinlik çizilen katman: duman, önündeki ve içindeki şeyleri buradan öğrenir
export const DERIN = 1;
export const derinMal = (kemik, uK, govde) => new T.ShaderMaterial({ vertexShader: govde ? `attribute float kemik;uniform mat4 uK[KEMIK];\n${govde}\nvoid main(){vec3 q,n;govde(vec3(0.,1.,0.),q,n);gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(q,1.);}` : kemik ? 'attribute float kemik;uniform mat4 uK[KEMIK];void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*uK[int(kemik+.5)]*vec4(position,1.);}' : 'void main(){gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}', fragmentShader: 'void main(){gl_FragColor=vec4(1.);}', defines: kemik ? { KEMIK: kemik, ...(govde ? { GOVDE: 1 } : {}) } : {}, uniforms: kemik ? { uK } : {}, colorWrite: false });

const dokuB = new Map();
export function doku(ad, o = {}) {
  if (dokuB.has(ad)) return dokuB.get(ad);
  const s = dene(() => new Promise((ok, no) => new T.TextureLoader().load(KOK.v + ad + '.webp', t => {
    t.colorSpace = o.duz ? T.NoColorSpace : T.SRGBColorSpace; if (o.sar !== false) t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = o.an ?? (MOBIL ? 4 : 8);
    if (o.lm) { t.flipY = false; t.generateMipmaps = false; t.minFilter = T.LinearFilter; t.wrapS = t.wrapT = T.ClampToEdgeWrapping; t.anisotropy = 1; } ok(t);
  }, undefined, () => no(Error('Doku yüklenemedi: ' + ad))))); dokuB.set(ad, s); s.catch(() => dokuB.delete(ad)); return s;
}
const PAR = { karo: .10, cam: .5, fayans: .10, metal: .05, mermer: .14 };
// Düzenleyicinin taşıdığı nesneler: ışık haritası yerine ışık sondalarından aydınlanır (isik özniteliği)
export const sondaMal = (uD, o = {}) => new T.ShaderMaterial({ vertexShader: DV, fragmentShader: DF, defines: { SONDALI: 1, ...(o.dekal ? { DEKAL: 1 } : {}) }, ...(o.dekal ? { transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 } : {}), uniforms: { ...ORT, uD: { value: uD }, uPar: { value: PAR[o.m] || 0 } } });
export class Harita {
  static async yukle(ad, ilerle = () => { }) {
    const h = new Harita(), m = h.m = await yuk(ad + '.json', 'json'); ilerle(0.15);
    const [bin, son, lm, dk, dkj, gk] = await Promise.all([yuk(ad + '.bin', 'arrayBuffer'), yuk(ad + '.son', 'arrayBuffer'), doku(ad + '_lm', { lm: 1 }), doku('dekal', { sar: false }), yuk('dekal.json', 'json'), doku('g_' + m.gokdoku, { duz: 1 })]); ilerle(0.6);
    h.son = new Uint8Array(son); h.lmDoku = lm; h.dkAtlas = dkj; const g = new T.BufferGeometry(), { v, i, gr } = m.orgu; let o = 0;
    const al = (C, n) => { const a = new C(bin, o, n); o += a.byteLength; return a; };
    g.setAttribute('position', new T.BufferAttribute(al(Float32Array, v * 3), 3)); g.setAttribute('uv', new T.BufferAttribute(al(Float32Array, v * 2), 2)); g.setAttribute('uv1', new T.BufferAttribute(al(Uint16Array, v * 2), 2, true));
    g.setAttribute('normal', new T.BufferAttribute(al(Int8Array, v * 4), 4, true)); g.setAttribute('renk', new T.BufferAttribute(al(Uint8Array, v * 4), 4, true)); g.setIndex(new T.BufferAttribute(al(Uint32Array, i), 1));
    const ms = [];
    const td = await Promise.all(gr.map(q => doku('d_' + MALADI[q[0]]))); ilerle(0.9);
    gr.forEach((q, k) => { const su = MALADI[q[0]] === 'su'; g.addGroup(q[1], q[2], k); ms.push(new T.ShaderMaterial({ vertexShader: DV, fragmentShader: DF, ...(su ? { defines: { SU: 1 }, transparent: true, depthWrite: false } : {}), uniforms: { ...ORT, uD: { value: td[k] }, uLm: { value: lm }, uLs: { value: LMOL }, uPar: { value: PAR[MALADI[q[0]]] || 0 } } })); });
    g.computeBoundingSphere(); h.kok = new T.Group(); h.orgu = new T.Mesh(g, ms); h.orgu.frustumCulled = false; h.kok.add(h.orgu);
    const dg = new T.BufferGeometry(); dg.setAttribute('position', g.attributes.position); dg.setIndex(g.index); let sg = null; for (const q of gr) { if (MALADI[q[0]] === 'su') continue; if (sg && sg.start + sg.count === q[1]) sg.count += q[2]; else { dg.addGroup(q[1], q[2], 0); sg = dg.groups[dg.groups.length - 1]; } } const der = new T.Mesh(dg, [derinMal()]); der.frustumCulled = false; der.layers.set(DERIN); h.kok.add(der);
    // Dekaller
    const dn = m.dek.length, dp = [], du = [], dl = [], dr = [], dN = [], di = [];
    m.dek.forEach((d, k) => { const a = dkj[d.d]; if (!a) { console.warn('dekal yok', d.d); return; } const b = dp.length / 3; dp.push(...d.v); du.push(a[0], a[1], a[2], a[1], a[2], a[3], a[0], a[3]); dl.push(...d.l); const e = [0, 1, 2].map(q => d.v[3 + q] - d.v[q]), f = [0, 1, 2].map(q => d.v[9 + q] - d.v[q]); const n = [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]], u = Math.hypot(...n); for (let q = 0; q < 4; q++) { dr.push(...d.t); dN.push(n[0] / u, n[1] / u, n[2] / u); } di.push(b, b + 1, b + 2, b, b + 2, b + 3); });
    if (dn) { const q = new T.BufferGeometry(); for (const [a, s, d] of [['position', 3, dp], ['uv', 2, du], ['uv1', 2, dl], ['renk', 3, dr], ['normal', 3, dN]]) q.setAttribute(a, new T.Float32BufferAttribute(d, s)); q.setIndex(di); const M = new T.ShaderMaterial({ vertexShader: DV, fragmentShader: DF, defines: { DEKAL: 1 }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, uniforms: { ...ORT, uD: { value: dk }, uLm: { value: lm }, uLs: { value: LMOL }, uPar: { value: 0 } } }); const ms2 = new T.Mesh(q, M); ms2.frustumCulled = false; ms2.renderOrder = 1; h.kok.add(ms2); h.dekM = ms2; h.dkDoku = dk; }
    if (m.isin?.length) { // ışık huzmeleri
      const p = [], n = [], t = [], ix = [], N = 12; for (const [x0, y0, z0, x1, y1, z1, r0, r1] of m.isin) { const b = p.length / 3; for (let i = 0; i <= N; i++) { const a = i / N * Math.PI * 2, c = Math.cos(a), s = Math.sin(a); p.push(x0 + c * r0, y0, z0 + s * r0, x1 + c * r1, y1, z1 + s * r1); n.push(c, 0, s, c, 0, s); t.push(0, 1); if (i < N) ix.push(b + i * 2, b + i * 2 + 1, b + i * 2 + 2, b + i * 2 + 1, b + i * 2 + 3, b + i * 2 + 2); } }
      const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(p, 3)); q.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); q.setAttribute('t', new T.Float32BufferAttribute(t, 1)); q.setIndex(ix);
      const me = new T.Mesh(q, new T.ShaderMaterial({ uniforms: { uKam: ORT.uKam, uZ: ORT.uZ, uR: { value: new T.Vector3(...(m.isinG || [.085, .09, .085])) } }, vertexShader: 'attribute float t;varying float vT;varying vec3 vP,vN;void main(){vT=t;vP=position;vN=normal;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}', fragmentShader: 'varying float vT;varying vec3 vP,vN;uniform vec3 uKam,uR;uniform float uZ;void main(){vec3 v=normalize(uKam-vP);float a=abs(dot(normalize(vN),normalize(vec3(v.x,0.,v.z)+1e-4)));a=a*a*(1.-vT*.72)*smoothstep(0.,1.2,distance(uKam,vP));a*=.86+.14*sin(vP.x*1.7+vP.z*2.3+uZ*.5);gl_FragColor=vec4(uR*a,1.);}', transparent: true, depthWrite: false, blending: T.AdditiveBlending, side: T.DoubleSide })); me.frustumCulled = false; me.renderOrder = 3; h.kok.add(me);
    }
    const gs = new T.Mesh(new T.BoxGeometry(2, 2, 2), new T.ShaderMaterial({ vertexShader: GV, fragmentShader: GF, uniforms: { uD: { value: gk } }, side: T.BackSide, depthWrite: false, depthFunc: T.LessEqualDepth })); gs.frustumCulled = false; gs.renderOrder = 0.5; h.kok.add(gs);
    ilerle(1); return h;
  }
  // Harita düzenini uygular (null: özgün hali). Çizim kısmı duzenciz.js
  duzenle(D) { this.m0 ||= this.m; if (!D && !this.dc) return; this.dc ||= new DuzenCiz(this); this.dc.uygula(D); this.m = haritaUygula(this.m0, D); }
  uygula() {
    const m = this.m; ORT.uGun.value.set(...m.gun.yon).normalize(); ORT.uSis.value.set(m.sis.renk); const c = parseInt(m.sis.renk.slice(1), 16); ORT.uSis.value.r = (c >> 16) / 255; ORT.uSis.value.g = (c >> 8 & 255) / 255; ORT.uSis.value.b = (c & 255) / 255;
    ORT.uSisA.value.set(m.sis.yakin, m.sis.uzak); ORT.uPoz.value = m.pozlama; ORT.uGo.value = m.gok.kapali ? 1 : 0.3; ORT.uIst.value.set(...(m.gok.kapali ? [0, 0, 0] : m.gun.renk)).multiplyScalar(m.gun.boy > 3 ? 0.4 : 2.2);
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
