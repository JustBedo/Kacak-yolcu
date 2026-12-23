// Hücum kulesi: bayrak sahibinin renginde dalgalanır, el değiştirirken iner ve yenisi çıkar. Yerdeki halka alma ilerlemesini gösterir.
import * as T from 'three';
import { ORT, ORTAK_GLSL } from './cizim.js';
import { TKR } from './ayar.js';
const BV = `uniform float uZ;varying vec2 vU;varying vec3 vP;varying float vK;
void main(){vU=uv;vec3 p=position;float w=uv.x,t=uZ*5.2;p.z+=(sin(w*6.5-t)*.15+sin(w*11.-t*1.7+uv.y*2.)*.05)*w;p.y-=w*w*.13+sin(t*.5)*.03*w;vK=cos(w*6.5-t)*w;vec4 d=modelMatrix*vec4(p,1.);vP=d.xyz;gl_Position=projectionMatrix*viewMatrix*d;}`;
const BF = `varying vec2 vU;varying vec3 vP;varying float vK;uniform vec3 uR,uL;
${ORTAK_GLSL}
float kut(vec2 p,vec2 a,vec2 b){vec2 s=smoothstep(a-.012,a+.012,p)*(1.-smoothstep(b-.012,b+.012,p));return s.x*s.y;}
void main(){vec2 q=(vU-vec2(.45,.5))*vec2(1.6,1.);float m=max(kut(q,vec2(-.16,-.34),vec2(.16,.14)),kut(q,vec2(-.24,.1),vec2(.24,.22)));
 for(int i=-1;i<2;i++){float x=float(i)*.18;m=max(m,kut(q,vec2(x-.06,.2),vec2(x+.06,.35)));}
 m*=1.-max(kut(q,vec2(-.06,-.4),vec2(.06,-.16)),1.-smoothstep(.05,.074,length(q-vec2(0.,-.16))));
 vec3 c=mix(uR,vec3(.78,.72,.58),m);c*=1.-.35*step(vU.x,.05);c*=.8+.32*vK*(gl_FrontFacing?1.:-1.);
 gl_FragColor=vec4(bitir(tonla(c*uL+c*disik(vP,vec3(0.,1.,0.))),vP),1.);}`;
const HV = `varying vec2 vU;varying vec3 vP;void main(){vU=position.xy;vec4 d=modelMatrix*vec4(position,1.);vP=d.xyz;gl_Position=projectionMatrix*viewMatrix*d;}`;
const HF = `varying vec2 vU;varying vec3 vP;uniform vec3 uS,uA;uniform float uO,uV;
${ORTAK_GLSL}
void main(){float a=fract(atan(vU.x,vU.y)/6.2831853+1.),d=step(a,uO),k=mix(uV,1.,d);if(k<.02)discard;gl_FragColor=vec4(bitir(tonla(mix(uS,uA,d)*1.5),vP),.86*k);}`;
const R0 = 1.8, R1 = 2.02, ALT = .55, UST = 5.08;
export class Kule {
  constructor(sahne, h) {
    this.s = sahne; this.h = h; this.k = new T.Group(); this.y = 0; this.tk = null; this.a = null; this.C = { A: new T.Color(TKR.A), S: new T.Color(TKR.S) }; const u = { ...ORT, uR: { value: new T.Color() }, uL: { value: new T.Vector3(1, 1, 1) } };
    const g = new T.PlaneGeometry(1.75, 1.1, 20, 6); g.translate(.93, .55, 0); this.b = new T.Mesh(g, new T.ShaderMaterial({ uniforms: u, vertexShader: BV, fragmentShader: BF, side: T.DoubleSide })); this.b.rotation.y = .35; this.b.frustumCulled = false;
    this.r = new T.Mesh(new T.RingGeometry(R0, R1, 72, 1), new T.ShaderMaterial({ uniforms: { ...ORT, uS: { value: new T.Color() }, uA: { value: new T.Color() }, uO: { value: 0 }, uV: { value: 0 } }, vertexShader: HV, fragmentShader: HF, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 })); this.r.rotation.x = -Math.PI / 2; this.k.add(this.b, this.r); sahne.add(this.k);
  }
  // e: { kule: sahibi, al: { tk, bas, sure } }, a: oynanan arena
  kare(dt, e, a, saat) {
    this.k.visible = !!(e && a); if (!e || !a) return; if (this.a !== a) { this.a = a; this.y = e.kule ? 1 : 0; this.tk = e.kule; const [x, y, z] = a.kule, o = this.h.sonda(x, y + 3, z, new Float32Array(7)), g = this.h.m.gun.renk; this.k.position.set(x, y, z); this.b.material.uniforms.uL.value.set(...[0, 1, 2].map(i => o[i] * .62 + o[3 + i] * .38 + o[6] * g[i] * .5 + .03)); }
    let tk = e.kule, y = tk ? 1 : 0, o = 0; if (e.al) { o = Math.min(1, Math.max(0, (saat - e.al.bas) / e.al.sure)); if (!e.kule) { tk = e.al.tk; y = o; } else if (o < .5) y = 1 - o * 2; else { tk = e.al.tk; y = o * 2 - 1; } }
    // Renk ancak bayrak aşağıdayken değişir
    if (tk !== this.tk && this.y > .06) y = 0; else if (tk) this.tk = tk; const h = dt * 2.6; this.y += Math.max(-h, Math.min(h, y - this.y)); this.b.visible = this.y > .03 && !!this.tk; if (this.b.visible) { this.b.position.y = ALT + (UST - ALT) * this.y; this.b.material.uniforms.uR.value.copy(this.C[this.tk]); }
    const U = this.r.material.uniforms; U.uO.value = o; U.uV.value = e.kule ? .75 : 0; if (e.kule) U.uS.value.copy(this.C[e.kule]); if (e.al) U.uA.value.copy(this.C[e.al.tk]);
  }
  yoket() { this.s.remove(this.k); for (const m of [this.b, this.r]) { m.geometry.dispose(); m.material.dispose(); } }
}
