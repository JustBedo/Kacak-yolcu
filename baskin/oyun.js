(()=>{var Td=0,gc=1,wd=2;var oa=1,Ad=2,ir=3,on=0,ti=1,Ii=2,ps=0,nr=1,la=2,yc=3,xc=4,ha=5;var ms=100,Ed=101,kd=102,Rd=103,Cd=104,Id=200,sr=201,Pd=202,Ld=203,_c=204,ca=205,zd=206,Dd=207,Nd=208,Ud=209,Fd=210,Od=211,Bd=212,Gd=213,Vd=214,xo=0,_o=1,vo=2,Un=3,Mo=4,bo=5,So=6,To=7,vc=0,Hd=1,Wd=2,Pi=0,Mc=1,bc=2,Sc=3,Tc=4,wc=5,Ac=6,Ec=7;var kc=300,Mn=301,Wn=302,ua=303,da=304,Hs=1e3,Ri=1001,wo=1002,Pe=1003,tl=1004;var Rc=1005;var Qe=1006,Xd=1007;var gs=1008;var Si=1009,Cc=1010,Ic=1011,rr=1012,el=1013,Vi=1014,Ti=1015,Hi=1016,il=1017,nl=1018,ys=1020,Pc=35902,Lc=35899,zc=1021,Dc=1022,Wi=1023,en=1026,ln=1027,sl=1028,rl=1029,Xn=1030,al=1031;var ol=1033,fa=33776,pa=33777,ma=33778,ga=33779,ll=35840,hl=35841,cl=35842,ul=35843,dl=36196,fl=37492,pl=37496,ml=37488,gl=37489,ya=37490,yl=37491,xl=37808,_l=37809,vl=37810,Ml=37811,bl=37812,Sl=37813,Tl=37814,wl=37815,Al=37816,El=37817,kl=37818,Rl=37819,Cl=37820,Il=37821,Pl=36492,Ll=36494,zl=36495,Dl=36283,Nl=36284,xa=36285,Ul=36286;var Dr=2300,Ao=2301,mo=2302,ac=2303,oc=2400,lc=2401,hc=2402;var qd=3200;var Nc=0,Yd=1,Xi="",We="srgb",Nr="srgb-linear",Ur="linear",ye="srgb";var go=7680;var Kd=519,$d=512,Zd=513,Jd=514,Uc=515,jd=516,Qd=517,Fc=518,Oc=519,tf=35044,Bc=35048;var Gc="300 es",Ci=2e3,Fr=2001;function Kp(n){for(let t=n.length-1;t>=0;--t)if(n[t]>=65535)return!0;return!1}var $p={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&($p.Float16Array=Float16Array);function Zp(n){return ArrayBuffer.isView(n)&&!(n instanceof DataView)}function Ws(n){return document.createElementNS("http://www.w3.org/1999/xhtml",n)}function ef(){let n=Ws("canvas");return n.style.display="block",n}var Xu={},Xs=null;function Vc(...n){let t="THREE."+n.shift();Xs?Xs("log",t,...n):console.log(t,...n)}function nf(n){let t=n[0];if(typeof t=="string"&&t.startsWith("TSL:")){let e=n[1];e&&e.isStackTrace?n[0]+=" "+e.getLocation():n[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return n}function Wt(...n){n=nf(n);let t="THREE."+n.shift();if(Xs)Xs("warn",t,...n);else{let e=n[0];e&&e.isStackTrace?console.warn(e.getError(t)):console.warn(t,...n)}}function Gt(...n){n=nf(n);let t="THREE."+n.shift();if(Xs)Xs("error",t,...n);else{let e=n[0];e&&e.isStackTrace?console.error(e.getError(t)):console.error(t,...n)}}function tn(...n){let t=n.join(" ");t in Xu||(Xu[t]=!0,Wt(...n))}function sf(n,t,e){return new Promise(function(i,s){function r(){switch(n.clientWaitSync(t,n.SYNC_FLUSH_COMMANDS_BIT,0)){case n.WAIT_FAILED:s();break;case n.TIMEOUT_EXPIRED:setTimeout(r,e);break;default:i()}}setTimeout(r,e)})}var rf={[xo]:xo,[vo]:So,[Mo]:Mo,[Un]:bo,[_o]:_o,[So]:vo,[To]:To,[bo]:Un},nn=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let i=this._listeners;i[t]===void 0&&(i[t]=[]),i[t].indexOf(e)===-1&&i[t].push(e)}hasEventListener(t,e){let i=this._listeners;return i===void 0?!1:i[t]!==void 0&&i[t].indexOf(e)!==-1}removeEventListener(t,e){let i=this._listeners;if(i===void 0)return;let s=i[t];if(s!==void 0){let r=s.indexOf(e);r!==-1&&s.splice(r,1)}}dispatchEvent(t){let e=this._listeners;if(e===void 0)return;let i=e[t.type];if(i!==void 0){t.target=this;let s=i.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,t);t.target=null}}},ni=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var zh=Math.PI/180,Eo=180/Math.PI;function ar(){let n=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,i=Math.random()*4294967295|0;return(ni[n&255]+ni[n>>8&255]+ni[n>>16&255]+ni[n>>24&255]+"-"+ni[t&255]+ni[t>>8&255]+"-"+ni[t>>16&15|64]+ni[t>>24&255]+"-"+ni[e&63|128]+ni[e>>8&255]+"-"+ni[e>>16&255]+ni[e>>24&255]+ni[i&255]+ni[i>>8&255]+ni[i>>16&255]+ni[i>>24&255]).toLowerCase()}function te(n,t,e){return Math.max(t,Math.min(e,n))}function Jp(n,t){return(n%t+t)%t}function Dh(n,t,e){return(1-e)*n+e*t}function Fl(n){return Math.pow(2,Math.floor(Math.log2(n)))}function Hc(n){switch(n.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function jp(n,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return n;let e=Hc(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(n/e,-1)}function Qp(n,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return n;let e=Hc(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(n*e)}var ht=class{static{this.prototype.isVector2=!0}constructor(t=0,e=0){this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("THREE.Vector2: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,i=this.y,s=t.elements;return this.x=s[0]*e+s[3]*i+s[6],this.y=s[1]*e+s[4]*i+s[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=te(this.x,t.x,e.x),this.y=te(this.y,t.y,e.y),this}clampScalar(t,e){return this.x=te(this.x,t,e),this.y=te(this.y,t,e),this}clampLength(t,e){let i=this.length();return this.divideScalar(i||1).multiplyScalar(te(i,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let i=this.dot(t)/e;return Math.acos(te(i,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,i=this.y-t.y;return e*e+i*i}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,i){return this.x=t.x+(e.x-t.x)*i,this.y=t.y+(e.y-t.y)*i,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let i=Math.cos(e),s=Math.sin(e),r=this.x-t.x,a=this.y-t.y;return this.x=r*i-a*s+t.x,this.y=r*s+a*i+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Be=class{constructor(t=0,e=0,i=0,s=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=i,this._w=s}static slerpFlat(t,e,i,s,r,a,o){let l=i[s+0],h=i[s+1],u=i[s+2],f=i[s+3],c=r[a+0],d=r[a+1],p=r[a+2],x=r[a+3];if(f!==x||l!==c||h!==d||u!==p){let m=l*c+h*d+u*p+f*x;m<0&&(c=-c,d=-d,p=-p,x=-x,m=-m);let g=1-o;if(m<.9995){let _=Math.acos(m),b=Math.sin(_);g=Math.sin(g*_)/b,o=Math.sin(o*_)/b,l=l*g+c*o,h=h*g+d*o,u=u*g+p*o,f=f*g+x*o}else{l=l*g+c*o,h=h*g+d*o,u=u*g+p*o,f=f*g+x*o;let _=1/Math.sqrt(l*l+h*h+u*u+f*f);l*=_,h*=_,u*=_,f*=_}}t[e]=l,t[e+1]=h,t[e+2]=u,t[e+3]=f}static multiplyQuaternionsFlat(t,e,i,s,r,a){let o=i[s],l=i[s+1],h=i[s+2],u=i[s+3],f=r[a],c=r[a+1],d=r[a+2],p=r[a+3];return t[e]=o*p+u*f+l*d-h*c,t[e+1]=l*p+u*c+h*f-o*d,t[e+2]=h*p+u*d+o*c-l*f,t[e+3]=u*p-o*f-l*c-h*d,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,i,s){return this._x=t,this._y=e,this._z=i,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let i=t._x,s=t._y,r=t._z,a=t._order,o=Math.cos,l=Math.sin,h=o(i/2),u=o(s/2),f=o(r/2),c=l(i/2),d=l(s/2),p=l(r/2);switch(a){case"XYZ":this._x=c*u*f+h*d*p,this._y=h*d*f-c*u*p,this._z=h*u*p+c*d*f,this._w=h*u*f-c*d*p;break;case"YXZ":this._x=c*u*f+h*d*p,this._y=h*d*f-c*u*p,this._z=h*u*p-c*d*f,this._w=h*u*f+c*d*p;break;case"ZXY":this._x=c*u*f-h*d*p,this._y=h*d*f+c*u*p,this._z=h*u*p+c*d*f,this._w=h*u*f-c*d*p;break;case"ZYX":this._x=c*u*f-h*d*p,this._y=h*d*f+c*u*p,this._z=h*u*p-c*d*f,this._w=h*u*f+c*d*p;break;case"YZX":this._x=c*u*f+h*d*p,this._y=h*d*f+c*u*p,this._z=h*u*p-c*d*f,this._w=h*u*f-c*d*p;break;case"XZY":this._x=c*u*f-h*d*p,this._y=h*d*f-c*u*p,this._z=h*u*p+c*d*f,this._w=h*u*f+c*d*p;break;default:Wt("Quaternion: .setFromEuler() encountered an unknown order: "+a)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let i=e/2,s=Math.sin(i);return this._x=t.x*s,this._y=t.y*s,this._z=t.z*s,this._w=Math.cos(i),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,i=e[0],s=e[4],r=e[8],a=e[1],o=e[5],l=e[9],h=e[2],u=e[6],f=e[10],c=i+o+f;if(c>0){let d=.5/Math.sqrt(c+1);this._w=.25/d,this._x=(u-l)*d,this._y=(r-h)*d,this._z=(a-s)*d}else if(i>o&&i>f){let d=2*Math.sqrt(1+i-o-f);this._w=(u-l)/d,this._x=.25*d,this._y=(s+a)/d,this._z=(r+h)/d}else if(o>f){let d=2*Math.sqrt(1+o-i-f);this._w=(r-h)/d,this._x=(s+a)/d,this._y=.25*d,this._z=(l+u)/d}else{let d=2*Math.sqrt(1+f-i-o);this._w=(a-s)/d,this._x=(r+h)/d,this._y=(l+u)/d,this._z=.25*d}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let i=t.dot(e)+1;return i<1e-8?(i=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=i):(this._x=0,this._y=-t.z,this._z=t.y,this._w=i)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=i),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(te(this.dot(t),-1,1)))}rotateTowards(t,e){let i=this.angleTo(t);if(i===0)return this;let s=Math.min(1,e/i);return this.slerp(t,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let i=t._x,s=t._y,r=t._z,a=t._w,o=e._x,l=e._y,h=e._z,u=e._w;return this._x=i*u+a*o+s*h-r*l,this._y=s*u+a*l+r*o-i*h,this._z=r*u+a*h+i*l-s*o,this._w=a*u-i*o-s*l-r*h,this._onChangeCallback(),this}slerp(t,e){let i=t._x,s=t._y,r=t._z,a=t._w,o=this.dot(t);o<0&&(i=-i,s=-s,r=-r,a=-a,o=-o);let l=1-e;if(o<.9995){let h=Math.acos(o),u=Math.sin(h);l=Math.sin(l*h)/u,e=Math.sin(e*h)/u,this._x=this._x*l+i*e,this._y=this._y*l+s*e,this._z=this._z*l+r*e,this._w=this._w*l+a*e,this._onChangeCallback()}else this._x=this._x*l+i*e,this._y=this._y*l+s*e,this._z=this._z*l+r*e,this._w=this._w*l+a*e,this.normalize();return this}slerpQuaternions(t,e,i){return this.copy(t).slerp(e,i)}random(){let t=2*Math.PI*Math.random(),e=2*Math.PI*Math.random(),i=Math.random(),s=Math.sqrt(1-i),r=Math.sqrt(i);return this.set(s*Math.sin(t),s*Math.cos(t),r*Math.sin(e),r*Math.cos(e))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},z=class{static{this.prototype.isVector3=!0}constructor(t=0,e=0,i=0){this.x=t,this.y=e,this.z=i}set(t,e,i){return i===void 0&&(i=this.z),this.x=t,this.y=e,this.z=i,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("THREE.Vector3: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(qu.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(qu.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,i=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[3]*i+r[6]*s,this.y=r[1]*e+r[4]*i+r[7]*s,this.z=r[2]*e+r[5]*i+r[8]*s,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,i=this.y,s=this.z,r=t.elements,a=1/(r[3]*e+r[7]*i+r[11]*s+r[15]);return this.x=(r[0]*e+r[4]*i+r[8]*s+r[12])*a,this.y=(r[1]*e+r[5]*i+r[9]*s+r[13])*a,this.z=(r[2]*e+r[6]*i+r[10]*s+r[14])*a,this}applyQuaternion(t){let e=this.x,i=this.y,s=this.z,r=t.x,a=t.y,o=t.z,l=t.w,h=2*(a*s-o*i),u=2*(o*e-r*s),f=2*(r*i-a*e);return this.x=e+l*h+a*f-o*u,this.y=i+l*u+o*h-r*f,this.z=s+l*f+r*u-a*h,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,i=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[4]*i+r[8]*s,this.y=r[1]*e+r[5]*i+r[9]*s,this.z=r[2]*e+r[6]*i+r[10]*s,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=te(this.x,t.x,e.x),this.y=te(this.y,t.y,e.y),this.z=te(this.z,t.z,e.z),this}clampScalar(t,e){return this.x=te(this.x,t,e),this.y=te(this.y,t,e),this.z=te(this.z,t,e),this}clampLength(t,e){let i=this.length();return this.divideScalar(i||1).multiplyScalar(te(i,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,i){return this.x=t.x+(e.x-t.x)*i,this.y=t.y+(e.y-t.y)*i,this.z=t.z+(e.z-t.z)*i,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let i=t.x,s=t.y,r=t.z,a=e.x,o=e.y,l=e.z;return this.x=s*l-r*o,this.y=r*a-i*l,this.z=i*o-s*a,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let i=t.dot(this)/e;return this.copy(t).multiplyScalar(i)}projectOnPlane(t){return Nh.copy(this).projectOnVector(t),this.sub(Nh)}reflect(t){return this.sub(Nh.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let i=this.dot(t)/e;return Math.acos(te(i,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,i=this.y-t.y,s=this.z-t.z;return e*e+i*i+s*s}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,i){let s=Math.sin(e)*t;return this.x=s*Math.sin(i),this.y=Math.cos(e)*t,this.z=s*Math.cos(i),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,i){return this.x=t*Math.sin(e),this.y=i,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),i=this.setFromMatrixColumn(t,1).length(),s=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=i,this.z=s,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=Math.random()*Math.PI*2,e=Math.random()*2-1,i=Math.sqrt(1-e*e);return this.x=i*Math.cos(t),this.y=e,this.z=i*Math.sin(t),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Nh=new z,qu=new Be,Kt=class{static{this.prototype.isMatrix3=!0}constructor(t,e,i,s,r,a,o,l,h){this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,i,s,r,a,o,l,h)}set(t,e,i,s,r,a,o,l,h){let u=this.elements;return u[0]=t,u[1]=s,u[2]=o,u[3]=e,u[4]=r,u[5]=l,u[6]=i,u[7]=a,u[8]=h,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,i=t.elements;return e[0]=i[0],e[1]=i[1],e[2]=i[2],e[3]=i[3],e[4]=i[4],e[5]=i[5],e[6]=i[6],e[7]=i[7],e[8]=i[8],this}extractBasis(t,e,i){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),i.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let i=t.elements,s=e.elements,r=this.elements,a=i[0],o=i[3],l=i[6],h=i[1],u=i[4],f=i[7],c=i[2],d=i[5],p=i[8],x=s[0],m=s[3],g=s[6],_=s[1],b=s[4],v=s[7],A=s[2],M=s[5],y=s[8];return r[0]=a*x+o*_+l*A,r[3]=a*m+o*b+l*M,r[6]=a*g+o*v+l*y,r[1]=h*x+u*_+f*A,r[4]=h*m+u*b+f*M,r[7]=h*g+u*v+f*y,r[2]=c*x+d*_+p*A,r[5]=c*m+d*b+p*M,r[8]=c*g+d*v+p*y,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],i=t[1],s=t[2],r=t[3],a=t[4],o=t[5],l=t[6],h=t[7],u=t[8];return e*a*u-e*o*h-i*r*u+i*o*l+s*r*h-s*a*l}invert(){let t=this.elements,e=t[0],i=t[1],s=t[2],r=t[3],a=t[4],o=t[5],l=t[6],h=t[7],u=t[8],f=u*a-o*h,c=o*l-u*r,d=h*r-a*l,p=e*f+i*c+s*d;if(p===0)return this.set(0,0,0,0,0,0,0,0,0);let x=1/p;return t[0]=f*x,t[1]=(s*h-u*i)*x,t[2]=(o*i-s*a)*x,t[3]=c*x,t[4]=(u*e-s*l)*x,t[5]=(s*r-o*e)*x,t[6]=d*x,t[7]=(i*l-h*e)*x,t[8]=(a*e-i*r)*x,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,i,s,r,a,o){let l=Math.cos(r),h=Math.sin(r);return this.set(i*l,i*h,-i*(l*a+h*o)+a+t,-s*h,s*l,-s*(-h*a+l*o)+o+e,0,0,1),this}scale(t,e){return tn("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(Uh.makeScale(t,e)),this}rotate(t){return tn("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(Uh.makeRotation(-t)),this}translate(t,e){return tn("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(Uh.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),i=Math.sin(t);return this.set(e,-i,0,i,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,i=t.elements;for(let s=0;s<9;s++)if(e[s]!==i[s])return!1;return!0}fromArray(t,e=0){for(let i=0;i<9;i++)this.elements[i]=t[i+e];return this}toArray(t=[],e=0){let i=this.elements;return t[e]=i[0],t[e+1]=i[1],t[e+2]=i[2],t[e+3]=i[3],t[e+4]=i[4],t[e+5]=i[5],t[e+6]=i[6],t[e+7]=i[7],t[e+8]=i[8],t}clone(){return new this.constructor().fromArray(this.elements)}},Uh=new Kt,Yu=new Kt().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Ku=new Kt().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function tm(){let n={enabled:!0,workingColorSpace:Nr,spaces:{},convert:function(s,r,a){return this.enabled===!1||r===a||!r||!a||(this.spaces[r].transfer===ye&&(s.r=xn(s.r),s.g=xn(s.g),s.b=xn(s.b)),this.spaces[r].primaries!==this.spaces[a].primaries&&(s.applyMatrix3(this.spaces[r].toXYZ),s.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===ye&&(s.r=Vs(s.r),s.g=Vs(s.g),s.b=Vs(s.b))),s},workingToColorSpace:function(s,r){return this.convert(s,this.workingColorSpace,r)},colorSpaceToWorking:function(s,r){return this.convert(s,r,this.workingColorSpace)},getPrimaries:function(s){return this.spaces[s].primaries},getTransfer:function(s){return s===Xi?Ur:this.spaces[s].transfer},getToneMappingMode:function(s){return this.spaces[s].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(s,r=this.workingColorSpace){return s.fromArray(this.spaces[r].luminanceCoefficients)},define:function(s){Object.assign(this.spaces,s)},_getMatrix:function(s,r,a){return s.copy(this.spaces[a].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(s){return this.spaces[s].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(s=this.workingColorSpace){return this.spaces[s].workingColorSpaceConfig.unpackColorSpace}},t=[.64,.33,.3,.6,.15,.06],e=[.2126,.7152,.0722],i=[.3127,.329];return n.define({[Nr]:{primaries:t,whitePoint:i,transfer:Ur,toXYZ:Yu,fromXYZ:Ku,luminanceCoefficients:e,workingColorSpaceConfig:{unpackColorSpace:We},outputColorSpaceConfig:{drawingBufferColorSpace:We}},[We]:{primaries:t,whitePoint:i,transfer:ye,toXYZ:Yu,fromXYZ:Ku,luminanceCoefficients:e,outputColorSpaceConfig:{drawingBufferColorSpace:We}}}),n}var ce=tm();function xn(n){return n<.04045?n*.0773993808:Math.pow(n*.9478672986+.0521327014,2.4)}function Vs(n){return n<.0031308?n*12.92:1.055*Math.pow(n,.41666)-.055}var Es,ko=class{static getDataURL(t,e="image/png"){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let i;if(t instanceof HTMLCanvasElement)i=t;else{Es===void 0&&(Es=Ws("canvas")),Es.width=t.width,Es.height=t.height;let s=Es.getContext("2d");t instanceof ImageData?s.putImageData(t,0,0):s.drawImage(t,0,0,t.width,t.height),i=Es}return i.toDataURL(e)}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=Ws("canvas");e.width=t.width,e.height=t.height;let i=e.getContext("2d");i.drawImage(t,0,0,t.width,t.height);let s=i.getImageData(0,0,t.width,t.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=xn(r[a]/255)*255;return i.putImageData(s,0,0),e}else if(t.data){let e=t.data.slice(0);for(let i=0;i<e.length;i++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[i]=Math.floor(xn(e[i]/255)*255):e[i]=xn(e[i]);return{data:e,width:t.width,height:t.height}}else return Wt("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},em=0,qs=class{constructor(t=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:em++}),this.uuid=ar(),this.data=t,this.dataReady=!0,this.version=0}getSize(t){let e=this.data;return typeof HTMLVideoElement<"u"&&e instanceof HTMLVideoElement?t.set(e.videoWidth,e.videoHeight,0):typeof VideoFrame<"u"&&e instanceof VideoFrame?t.set(e.displayWidth,e.displayHeight,0):e!==null?t.set(e.width||0,e.height||0,e.depth||0):t.set(0,0,0),t}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let i={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(Fh(s[a].image)):r.push(Fh(s[a]))}else r=Fh(s);i.url=r}return e||(t.images[this.uuid]=i),i}};function Fh(n){return typeof HTMLImageElement<"u"&&n instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&n instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&n instanceof ImageBitmap?ko.getDataURL(n):n.data?{data:Array.from(n.data),width:n.width,height:n.height,type:n.data.constructor.name}:(Wt("Texture: Unable to serialize Texture."),{})}var im=0,Oh=new z,ai=class n extends nn{constructor(t=n.DEFAULT_IMAGE,e=n.DEFAULT_MAPPING,i=Ri,s=Ri,r=Qe,a=gs,o=Wi,l=Si,h=n.DEFAULT_ANISOTROPY,u=Xi){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:im++}),this.uuid=ar(),this.name="",this.source=new qs(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=i,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=h,this.format=o,this.internalFormat=null,this.type=l,this.offset=new ht(0,0),this.repeat=new ht(1,1),this.center=new ht(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Kt,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=u,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(t&&t.depth&&t.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(Oh).x}get height(){return this.source.getSize(Oh).y}get depth(){return this.source.getSize(Oh).z}get image(){return this.source.data}set image(t){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.normalized=t.normalized,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.mipmapsAutoUpdate=t.mipmapsAutoUpdate,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.renderTarget=t.renderTarget,this.isRenderTargetTexture=t.isRenderTargetTexture,this.isPMREMTexture=t.isPMREMTexture,this.isArrayTexture=t.isArrayTexture,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}setValues(t){for(let e in t){let i=t[e];if(i===void 0){Wt(`Texture.setValues(): parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){Wt(`Texture.setValues(): property '${e}' does not exist.`);continue}s&&i&&s.isVector2&&i.isVector2||s&&i&&s.isVector3&&i.isVector3||s&&i&&s.isMatrix3&&i.isMatrix3?s.copy(i):this[e]=i}}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let i={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(i.userData=this.userData),e||(t.textures[this.uuid]=i),i}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==kc)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case Hs:t.x=t.x-Math.floor(t.x);break;case Ri:t.x=t.x<0?0:1;break;case wo:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case Hs:t.y=t.y-Math.floor(t.y);break;case Ri:t.y=t.y<0?0:1;break;case wo:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(t){t===!0&&this.pmremVersion++}};ai.DEFAULT_IMAGE=null;ai.DEFAULT_MAPPING=kc;ai.DEFAULT_ANISOTROPY=1;var _e=class{static{this.prototype.isVector4=!0}constructor(t=0,e=0,i=0,s=1){this.x=t,this.y=e,this.z=i,this.w=s}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,i,s){return this.x=t,this.y=e,this.z=i,this.w=s,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("THREE.Vector4: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,i=this.y,s=this.z,r=this.w,a=t.elements;return this.x=a[0]*e+a[4]*i+a[8]*s+a[12]*r,this.y=a[1]*e+a[5]*i+a[9]*s+a[13]*r,this.z=a[2]*e+a[6]*i+a[10]*s+a[14]*r,this.w=a[3]*e+a[7]*i+a[11]*s+a[15]*r,this}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this.w/=t.w,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){let e=te(t.w,-1,1);this.w=2*Math.acos(e);let i=Math.sqrt(1-e*e);return i<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/i,this.y=t.y/i,this.z=t.z/i),this}setAxisAngleFromRotationMatrix(t){let e,i,s,r,l=t.elements,h=l[0],u=l[4],f=l[8],c=l[1],d=l[5],p=l[9],x=l[2],m=l[6],g=l[10];if(Math.abs(u-c)<.01&&Math.abs(f-x)<.01&&Math.abs(p-m)<.01){if(Math.abs(u+c)<.1&&Math.abs(f+x)<.1&&Math.abs(p+m)<.1&&Math.abs(h+d+g-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let b=(h+1)/2,v=(d+1)/2,A=(g+1)/2,M=(u+c)/4,y=(f+x)/4,T=(p+m)/4;return b>v&&b>A?b<.01?(i=0,s=.707106781,r=.707106781):(i=Math.sqrt(b),s=M/i,r=y/i):v>A?v<.01?(i=.707106781,s=0,r=.707106781):(s=Math.sqrt(v),i=M/s,r=T/s):A<.01?(i=.707106781,s=.707106781,r=0):(r=Math.sqrt(A),i=y/r,s=T/r),this.set(i,s,r,e),this}let _=Math.sqrt((m-p)*(m-p)+(f-x)*(f-x)+(c-u)*(c-u));return Math.abs(_)<.001&&(_=1),this.x=(m-p)/_,this.y=(f-x)/_,this.z=(c-u)/_,this.w=Math.acos((h+d+g-1)/2),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this.w=e[15],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=te(this.x,t.x,e.x),this.y=te(this.y,t.y,e.y),this.z=te(this.z,t.z,e.z),this.w=te(this.w,t.w,e.w),this}clampScalar(t,e){return this.x=te(this.x,t,e),this.y=te(this.y,t,e),this.z=te(this.z,t,e),this.w=te(this.w,t,e),this}clampLength(t,e){let i=this.length();return this.divideScalar(i||1).multiplyScalar(te(i,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,i){return this.x=t.x+(e.x-t.x)*i,this.y=t.y+(e.y-t.y)*i,this.z=t.z+(e.z-t.z)*i,this.w=t.w+(e.w-t.w)*i,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Ro=class extends nn{constructor(t=1,e=1,i={}){super(),i=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Qe,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},i),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=i.depth,this.scissor=new _e(0,0,t,e),this.scissorTest=!1,this.viewport=new _e(0,0,t,e),this.textures=[];let s=i.count;for(let r=0;r<s;r++)this.textures[r]=new ai({width:t,height:e,depth:i.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(i),this.depthBuffer=i.depthBuffer,this.stencilBuffer=i.stencilBuffer,this.resolveColorBuffer=i.resolveColorBuffer,this.resolveDepthBuffer=i.resolveDepthBuffer,this.resolveStencilBuffer=i.resolveStencilBuffer,this.storeMultisampledColorBuffer=i.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=i.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=i.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=i.depthTexture,this.samples=i.samples,this.multiview=i.multiview,this.useArrayDepthTexture=i.useArrayDepthTexture}_setTextureOptions(t={}){let e={minFilter:Qe,generateMipmaps:!1,flipY:!1,internalFormat:null};t.mapping!==void 0&&(e.mapping=t.mapping),t.wrapS!==void 0&&(e.wrapS=t.wrapS),t.wrapT!==void 0&&(e.wrapT=t.wrapT),t.wrapR!==void 0&&(e.wrapR=t.wrapR),t.magFilter!==void 0&&(e.magFilter=t.magFilter),t.minFilter!==void 0&&(e.minFilter=t.minFilter),t.format!==void 0&&(e.format=t.format),t.type!==void 0&&(e.type=t.type),t.anisotropy!==void 0&&(e.anisotropy=t.anisotropy),t.colorSpace!==void 0&&(e.colorSpace=t.colorSpace),t.flipY!==void 0&&(e.flipY=t.flipY),t.generateMipmaps!==void 0&&(e.generateMipmaps=t.generateMipmaps),t.mipmapsAutoUpdate!==void 0&&(e.mipmapsAutoUpdate=t.mipmapsAutoUpdate),t.internalFormat!==void 0&&(e.internalFormat=t.internalFormat);for(let i=0;i<this.textures.length;i++)this.textures[i].setValues(e)}get texture(){return this.textures[0]}set texture(t){this.textures[0]=t}set depthTexture(t){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),t!==null&&t.renderTarget===null&&(t.renderTarget=this),this._depthTexture=t}get depthTexture(){return this._depthTexture}setSize(t,e,i=1){if(this.width!==t||this.height!==e||this.depth!==i){this.width=t,this.height=e,this.depth=i;for(let r=0,a=this.textures.length;r<a;r++){let o=this.textures[r],l=o.images?o.images[0]:o.image;l.width=t,l.height=e,l.depth=i,o.isData3DTexture!==!0&&(o.isArrayTexture=l.depth>1)}let s=this._depthTexture;this.textures.length===0&&s!==null&&s.renderTarget===this&&(s.image.width=t,s.image.height=e,s.image.depth=i),this.dispose()}this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.textures.length=0;for(let e=0,i=t.textures.length;e<i;e++){this.textures[e]=t.textures[e].clone(),this.textures[e].isRenderTargetTexture=!0,this.textures[e].renderTarget=this;let s=Object.assign({},t.textures[e].image);this.textures[e].source=new qs(s)}if(this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,this.resolveColorBuffer=t.resolveColorBuffer,this.resolveDepthBuffer=t.resolveDepthBuffer,this.resolveStencilBuffer=t.resolveStencilBuffer,this.storeMultisampledColorBuffer=t.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=t.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=t.storeMultisampledStencilBuffer,t.depthTexture!==null)if(t.depthTexture.renderTarget===t){let e=t.depthTexture.clone();e.renderTarget=null,this.depthTexture=e}else this.depthTexture=t.depthTexture;else this.depthTexture=null;return this.samples=t.samples,this.multiview=t.multiview,this.useArrayDepthTexture=t.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},xi=class extends Ro{constructor(t=1,e=1,i={}){super(t,e,i),this.isWebGLRenderTarget=!0}},Or=class extends ai{constructor(t=null,e=1,i=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:i,depth:s},this.magFilter=Pe,this.minFilter=Pe,this.wrapR=Ri,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}addLayerUpdate(t){this.layerUpdates.add(t)}clearLayerUpdates(){this.layerUpdates.clear()}};var Co=class extends ai{constructor(t=null,e=1,i=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:i,depth:s},this.magFilter=Pe,this.minFilter=Pe,this.wrapR=Ri,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}};var oe=class n{static{this.prototype.isMatrix4=!0}constructor(t,e,i,s,r,a,o,l,h,u,f,c,d,p,x,m){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,i,s,r,a,o,l,h,u,f,c,d,p,x,m)}set(t,e,i,s,r,a,o,l,h,u,f,c,d,p,x,m){let g=this.elements;return g[0]=t,g[4]=e,g[8]=i,g[12]=s,g[1]=r,g[5]=a,g[9]=o,g[13]=l,g[2]=h,g[6]=u,g[10]=f,g[14]=c,g[3]=d,g[7]=p,g[11]=x,g[15]=m,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new n().fromArray(this.elements)}copy(t){let e=this.elements,i=t.elements;return e[0]=i[0],e[1]=i[1],e[2]=i[2],e[3]=i[3],e[4]=i[4],e[5]=i[5],e[6]=i[6],e[7]=i[7],e[8]=i[8],e[9]=i[9],e[10]=i[10],e[11]=i[11],e[12]=i[12],e[13]=i[13],e[14]=i[14],e[15]=i[15],this}copyPosition(t){let e=this.elements,i=t.elements;return e[12]=i[12],e[13]=i[13],e[14]=i[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,i){return this.determinantAffine()===0?(t.set(1,0,0),e.set(0,1,0),i.set(0,0,1),this):(t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),i.setFromMatrixColumn(this,2),this)}makeBasis(t,e,i){return this.set(t.x,e.x,i.x,0,t.y,e.y,i.y,0,t.z,e.z,i.z,0,0,0,0,1),this}extractRotation(t){if(t.determinantAffine()===0)return this.identity();let e=this.elements,i=t.elements,s=1/ks.setFromMatrixColumn(t,0).length(),r=1/ks.setFromMatrixColumn(t,1).length(),a=1/ks.setFromMatrixColumn(t,2).length();return e[0]=i[0]*s,e[1]=i[1]*s,e[2]=i[2]*s,e[3]=0,e[4]=i[4]*r,e[5]=i[5]*r,e[6]=i[6]*r,e[7]=0,e[8]=i[8]*a,e[9]=i[9]*a,e[10]=i[10]*a,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,i=t.x,s=t.y,r=t.z,a=Math.cos(i),o=Math.sin(i),l=Math.cos(s),h=Math.sin(s),u=Math.cos(r),f=Math.sin(r);if(t.order==="XYZ"){let c=a*u,d=a*f,p=o*u,x=o*f;e[0]=l*u,e[4]=-l*f,e[8]=h,e[1]=d+p*h,e[5]=c-x*h,e[9]=-o*l,e[2]=x-c*h,e[6]=p+d*h,e[10]=a*l}else if(t.order==="YXZ"){let c=l*u,d=l*f,p=h*u,x=h*f;e[0]=c+x*o,e[4]=p*o-d,e[8]=a*h,e[1]=a*f,e[5]=a*u,e[9]=-o,e[2]=d*o-p,e[6]=x+c*o,e[10]=a*l}else if(t.order==="ZXY"){let c=l*u,d=l*f,p=h*u,x=h*f;e[0]=c-x*o,e[4]=-a*f,e[8]=p+d*o,e[1]=d+p*o,e[5]=a*u,e[9]=x-c*o,e[2]=-a*h,e[6]=o,e[10]=a*l}else if(t.order==="ZYX"){let c=a*u,d=a*f,p=o*u,x=o*f;e[0]=l*u,e[4]=p*h-d,e[8]=c*h+x,e[1]=l*f,e[5]=x*h+c,e[9]=d*h-p,e[2]=-h,e[6]=o*l,e[10]=a*l}else if(t.order==="YZX"){let c=a*l,d=a*h,p=o*l,x=o*h;e[0]=l*u,e[4]=x-c*f,e[8]=p*f+d,e[1]=f,e[5]=a*u,e[9]=-o*u,e[2]=-h*u,e[6]=d*f+p,e[10]=c-x*f}else if(t.order==="XZY"){let c=a*l,d=a*h,p=o*l,x=o*h;e[0]=l*u,e[4]=-f,e[8]=h*u,e[1]=c*f+x,e[5]=a*u,e[9]=d*f-p,e[2]=p*f-d,e[6]=o*u,e[10]=x*f+c}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(nm,t,sm)}lookAt(t,e,i){let s=this.elements;return gi.subVectors(t,e),gi.lengthSq()===0&&(gi.z=1),gi.normalize(),Ln.crossVectors(i,gi),Ln.lengthSq()===0&&(Math.abs(i.z)===1?gi.x+=1e-4:gi.z+=1e-4,gi.normalize(),Ln.crossVectors(i,gi)),Ln.normalize(),Ba.crossVectors(gi,Ln),s[0]=Ln.x,s[4]=Ba.x,s[8]=gi.x,s[1]=Ln.y,s[5]=Ba.y,s[9]=gi.y,s[2]=Ln.z,s[6]=Ba.z,s[10]=gi.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let i=t.elements,s=e.elements,r=this.elements,a=i[0],o=i[4],l=i[8],h=i[12],u=i[1],f=i[5],c=i[9],d=i[13],p=i[2],x=i[6],m=i[10],g=i[14],_=i[3],b=i[7],v=i[11],A=i[15],M=s[0],y=s[4],T=s[8],I=s[12],k=s[1],D=s[5],U=s[9],L=s[13],N=s[2],V=s[6],B=s[10],C=s[14],W=s[3],H=s[7],Z=s[11],it=s[15];return r[0]=a*M+o*k+l*N+h*W,r[4]=a*y+o*D+l*V+h*H,r[8]=a*T+o*U+l*B+h*Z,r[12]=a*I+o*L+l*C+h*it,r[1]=u*M+f*k+c*N+d*W,r[5]=u*y+f*D+c*V+d*H,r[9]=u*T+f*U+c*B+d*Z,r[13]=u*I+f*L+c*C+d*it,r[2]=p*M+x*k+m*N+g*W,r[6]=p*y+x*D+m*V+g*H,r[10]=p*T+x*U+m*B+g*Z,r[14]=p*I+x*L+m*C+g*it,r[3]=_*M+b*k+v*N+A*W,r[7]=_*y+b*D+v*V+A*H,r[11]=_*T+b*U+v*B+A*Z,r[15]=_*I+b*L+v*C+A*it,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],i=t[4],s=t[8],r=t[12],a=t[1],o=t[5],l=t[9],h=t[13],u=t[2],f=t[6],c=t[10],d=t[14],p=t[3],x=t[7],m=t[11],g=t[15],_=l*d-h*c,b=o*d-h*f,v=o*c-l*f,A=a*d-h*u,M=a*c-l*u,y=a*f-o*u;return e*(x*_-m*b+g*v)-i*(p*_-m*A+g*M)+s*(p*b-x*A+g*y)-r*(p*v-x*M+m*y)}determinantAffine(){let t=this.elements,e=t[0],i=t[4],s=t[8],r=t[1],a=t[5],o=t[9],l=t[2],h=t[6],u=t[10];return e*(a*u-o*h)-i*(r*u-o*l)+s*(r*h-a*l)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,i){let s=this.elements;return t.isVector3?(s[12]=t.x,s[13]=t.y,s[14]=t.z):(s[12]=t,s[13]=e,s[14]=i),this}invert(){let t=this.elements,e=t[0],i=t[1],s=t[2],r=t[3],a=t[4],o=t[5],l=t[6],h=t[7],u=t[8],f=t[9],c=t[10],d=t[11],p=t[12],x=t[13],m=t[14],g=t[15],_=e*o-i*a,b=e*l-s*a,v=e*h-r*a,A=i*l-s*o,M=i*h-r*o,y=s*h-r*l,T=u*x-f*p,I=u*m-c*p,k=u*g-d*p,D=f*m-c*x,U=f*g-d*x,L=c*g-d*m,N=_*L-b*U+v*D+A*k-M*I+y*T;if(N===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let V=1/N;return t[0]=(o*L-l*U+h*D)*V,t[1]=(s*U-i*L-r*D)*V,t[2]=(x*y-m*M+g*A)*V,t[3]=(c*M-f*y-d*A)*V,t[4]=(l*k-a*L-h*I)*V,t[5]=(e*L-s*k+r*I)*V,t[6]=(m*v-p*y-g*b)*V,t[7]=(u*y-c*v+d*b)*V,t[8]=(a*U-o*k+h*T)*V,t[9]=(i*k-e*U-r*T)*V,t[10]=(p*M-x*v+g*_)*V,t[11]=(f*v-u*M-d*_)*V,t[12]=(o*I-a*D-l*T)*V,t[13]=(e*D-i*I+s*T)*V,t[14]=(x*b-p*A-m*_)*V,t[15]=(u*A-f*b+c*_)*V,this}scale(t){let e=this.elements,i=t.x,s=t.y,r=t.z;return e[0]*=i,e[4]*=s,e[8]*=r,e[1]*=i,e[5]*=s,e[9]*=r,e[2]*=i,e[6]*=s,e[10]*=r,e[3]*=i,e[7]*=s,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],i=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],s=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,i,s))}makeTranslation(t,e,i){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,i,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),i=Math.sin(t);return this.set(1,0,0,0,0,e,-i,0,0,i,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),i=Math.sin(t);return this.set(e,0,i,0,0,1,0,0,-i,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),i=Math.sin(t);return this.set(e,-i,0,0,i,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let i=Math.cos(e),s=Math.sin(e),r=1-i,a=t.x,o=t.y,l=t.z,h=r*a,u=r*o;return this.set(h*a+i,h*o-s*l,h*l+s*o,0,h*o+s*l,u*o+i,u*l-s*a,0,h*l-s*o,u*l+s*a,r*l*l+i,0,0,0,0,1),this}makeScale(t,e,i){return this.set(t,0,0,0,0,e,0,0,0,0,i,0,0,0,0,1),this}makeShear(t,e,i,s,r,a){return this.set(1,i,r,0,t,1,a,0,e,s,1,0,0,0,0,1),this}compose(t,e,i){let s=this.elements,r=e._x,a=e._y,o=e._z,l=e._w,h=r+r,u=a+a,f=o+o,c=r*h,d=r*u,p=r*f,x=a*u,m=a*f,g=o*f,_=l*h,b=l*u,v=l*f,A=i.x,M=i.y,y=i.z;return s[0]=(1-(x+g))*A,s[1]=(d+v)*A,s[2]=(p-b)*A,s[3]=0,s[4]=(d-v)*M,s[5]=(1-(c+g))*M,s[6]=(m+_)*M,s[7]=0,s[8]=(p+b)*y,s[9]=(m-_)*y,s[10]=(1-(c+x))*y,s[11]=0,s[12]=t.x,s[13]=t.y,s[14]=t.z,s[15]=1,this}decompose(t,e,i){let s=this.elements;t.x=s[12],t.y=s[13],t.z=s[14];let r=this.determinantAffine();if(r===0)return i.set(1,1,1),e.identity(),this;let a=ks.set(s[0],s[1],s[2]).length(),o=ks.set(s[4],s[5],s[6]).length(),l=ks.set(s[8],s[9],s[10]).length();r<0&&(a=-a),Ui.copy(this);let h=1/a,u=1/o,f=1/l;return Ui.elements[0]*=h,Ui.elements[1]*=h,Ui.elements[2]*=h,Ui.elements[4]*=u,Ui.elements[5]*=u,Ui.elements[6]*=u,Ui.elements[8]*=f,Ui.elements[9]*=f,Ui.elements[10]*=f,e.setFromRotationMatrix(Ui),i.x=a,i.y=o,i.z=l,this}makePerspective(t,e,i,s,r,a,o=Ci,l=!1){let h=this.elements,u=2*r/(e-t),f=2*r/(i-s),c=(e+t)/(e-t),d=(i+s)/(i-s),p,x;if(l)p=r/(a-r),x=a*r/(a-r);else if(o===Ci)p=-(a+r)/(a-r),x=-2*a*r/(a-r);else if(o===Fr)p=-a/(a-r),x=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return h[0]=u,h[4]=0,h[8]=c,h[12]=0,h[1]=0,h[5]=f,h[9]=d,h[13]=0,h[2]=0,h[6]=0,h[10]=p,h[14]=x,h[3]=0,h[7]=0,h[11]=-1,h[15]=0,this}makeOrthographic(t,e,i,s,r,a,o=Ci,l=!1){let h=this.elements,u=2/(e-t),f=2/(i-s),c=-(e+t)/(e-t),d=-(i+s)/(i-s),p,x;if(l)p=1/(a-r),x=a/(a-r);else if(o===Ci)p=-2/(a-r),x=-(a+r)/(a-r);else if(o===Fr)p=-1/(a-r),x=-r/(a-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return h[0]=u,h[4]=0,h[8]=0,h[12]=c,h[1]=0,h[5]=f,h[9]=0,h[13]=d,h[2]=0,h[6]=0,h[10]=p,h[14]=x,h[3]=0,h[7]=0,h[11]=0,h[15]=1,this}equals(t){let e=this.elements,i=t.elements;for(let s=0;s<16;s++)if(e[s]!==i[s])return!1;return!0}fromArray(t,e=0){for(let i=0;i<16;i++)this.elements[i]=t[i+e];return this}toArray(t=[],e=0){let i=this.elements;return t[e]=i[0],t[e+1]=i[1],t[e+2]=i[2],t[e+3]=i[3],t[e+4]=i[4],t[e+5]=i[5],t[e+6]=i[6],t[e+7]=i[7],t[e+8]=i[8],t[e+9]=i[9],t[e+10]=i[10],t[e+11]=i[11],t[e+12]=i[12],t[e+13]=i[13],t[e+14]=i[14],t[e+15]=i[15],t}},ks=new z,Ui=new oe,nm=new z(0,0,0),sm=new z(1,1,1),Ln=new z,Ba=new z,gi=new z,$u=new oe,Zu=new Be,_i=class n{constructor(t=0,e=0,i=0,s=n.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=i,this._order=s}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,i,s=this._order){return this._x=t,this._y=e,this._z=i,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,i=!0){let s=t.elements,r=s[0],a=s[4],o=s[8],l=s[1],h=s[5],u=s[9],f=s[2],c=s[6],d=s[10];switch(e){case"XYZ":this._y=Math.asin(te(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-u,d),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(c,h),this._z=0);break;case"YXZ":this._x=Math.asin(-te(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(o,d),this._z=Math.atan2(l,h)):(this._y=Math.atan2(-f,r),this._z=0);break;case"ZXY":this._x=Math.asin(te(c,-1,1)),Math.abs(c)<.9999999?(this._y=Math.atan2(-f,d),this._z=Math.atan2(-a,h)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-te(f,-1,1)),Math.abs(f)<.9999999?(this._x=Math.atan2(c,d),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-a,h));break;case"YZX":this._z=Math.asin(te(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-u,h),this._y=Math.atan2(-f,r)):(this._x=0,this._y=Math.atan2(o,d));break;case"XZY":this._z=Math.asin(-te(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(c,h),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-u,d),this._y=0);break;default:Wt("Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,i===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,i){return $u.makeRotationFromQuaternion(t),this.setFromRotationMatrix($u,e,i)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return Zu.setFromEuler(this),this.setFromQuaternion(Zu,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};_i.DEFAULT_ORDER="XYZ";var Br=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},rm=0,Ju=new z,Rs=new Be,fn=new oe,Ga=new z,Ar=new z,am=new z,om=new Be,ju=new z(1,0,0),Qu=new z(0,1,0),td=new z(0,0,1),ed={type:"added"},lm={type:"removed"},Cs={type:"childadded",child:null},Bh={type:"childremoved",child:null},Gh=!0,Vh=!0,sn=class n extends nn{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:rm++}),this.uuid=ar(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=n.DEFAULT_UP.clone();let t=new z,e=new _i,i=new Be,s=new z(1,1,1);function r(){i.setFromEuler(e,!1)}function a(){e.setFromQuaternion(i,void 0,!1)}e._onChange(r),i._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:i},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new oe},normalMatrix:{value:new Kt}}),this.matrix=new oe,this.matrixWorld=new oe,this.matrixAutoUpdate=Gh,this.matrixWorldAutoUpdate=Vh,this.matrixWorldNeedsUpdate=!1,this.layers=new Br,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return Rs.setFromAxisAngle(t,e),this.quaternion.multiply(Rs),this}rotateOnWorldAxis(t,e){return Rs.setFromAxisAngle(t,e),this.quaternion.premultiply(Rs),this}rotateX(t){return this.rotateOnAxis(ju,t)}rotateY(t){return this.rotateOnAxis(Qu,t)}rotateZ(t){return this.rotateOnAxis(td,t)}translateOnAxis(t,e){return Ju.copy(t).applyQuaternion(this.quaternion),this.position.add(Ju.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(ju,t)}translateY(t){return this.translateOnAxis(Qu,t)}translateZ(t){return this.translateOnAxis(td,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(fn.copy(this.matrixWorld).invert())}lookAt(t,e,i){t.isVector3?Ga.copy(t):Ga.set(t,e,i);let s=this.parent;this.updateWorldMatrix(!0,!1),Ar.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?fn.lookAt(Ar,Ga,this.up):fn.lookAt(Ga,Ar,this.up),this.quaternion.setFromRotationMatrix(fn),s&&(fn.extractRotation(s.matrixWorld),Rs.setFromRotationMatrix(fn),this.quaternion.premultiply(Rs.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(Gt("Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.removeFromParent(),t.parent=this,this.children.push(t),t.dispatchEvent(ed),Cs.child=t,this.dispatchEvent(Cs),Cs.child=null):Gt("Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let i=0;i<arguments.length;i++)this.remove(arguments[i]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(lm),Bh.child=t,this.dispatchEvent(Bh),Bh.child=null),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),fn.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),fn.multiply(t.parent.matrixWorld)),t.applyMatrix4(fn),t.removeFromParent(),t.parent=this,this.children.push(t),t.updateWorldMatrix(!1,!0),t.dispatchEvent(ed),Cs.child=t,this.dispatchEvent(Cs),Cs.child=null,this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let i=0,s=this.children.length;i<s;i++){let a=this.children[i].getObjectByProperty(t,e);if(a!==void 0)return a}}getObjectsByProperty(t,e,i=[]){this[t]===e&&i.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(t,e,i);return i}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ar,t,am),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ar,om,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(t){t(this);let e=this.children;for(let i=0,s=e.length;i<s;i++)e[i].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let i=0,s=e.length;i<s;i++)e[i].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let t=this.pivot;if(t!==null){let e=t.x,i=t.y,s=t.z,r=this.matrix.elements;r[12]+=e-r[0]*e-r[4]*i-r[8]*s,r[13]+=i-r[1]*e-r[5]*i-r[9]*s,r[14]+=s-r[2]*e-r[6]*i-r[10]*s}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let i=0,s=e.length;i<s;i++)e[i].updateMatrixWorld(t)}updateWorldMatrix(t,e,i=!1){let s=this.parent;if(t===!0&&s!==null&&s.updateWorldMatrix(!0,!1)===!0&&(i=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||i)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,i=!0),e===!0){let r=this.children;for(let a=0,o=r.length;a<o;a++)r[a].updateWorldMatrix(!1,!0,i)}return i}toJSON(t){let e=t===void 0||typeof t=="string",i={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},i.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,s.name=this.name,s.castShadow=this.castShadow,s.receiveShadow=this.receiveShadow,s.visible=this.visible,s.frustumCulled=this.frustumCulled,s.renderOrder=this.renderOrder,s.static=this.static,s.matrixAutoUpdate=this.matrixAutoUpdate,s.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.pivot!==null&&(s.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(s.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(s.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(s.count=this.count),this.isInstancedMesh&&(s.type="InstancedMesh",s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(s.morphTexture=this.morphTexture.toJSON(t))),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),s.instanceInfo=this._instanceInfo.map(o=>({...o})),s.availableInstanceIds=this._availableInstanceIds.slice(),s.availableGeometryIds=this._availableGeometryIds.slice(),s.nextIndexStart=this._nextIndexStart,s.nextVertexStart=this._nextVertexStart,s.geometryCount=this._geometryCount,s.maxInstanceCount=this._maxInstanceCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.matricesTexture=this._matricesTexture.toJSON(t),s.indirectTexture=this._indirectTexture.toJSON(t),this._colorsTexture!==null&&(s.colorsTexture=this._colorsTexture.toJSON(t)),this.boundingSphere!==null&&(s.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(s.boundingBox=this.boundingBox.toJSON()));function r(o,l){return o[l.uuid]===void 0&&(o[l.uuid]=l.toJSON(t)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(t.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let l=o.shapes;if(Array.isArray(l))for(let h=0,u=l.length;h<u;h++){let f=l[h];r(t.shapes,f)}else r(t.shapes,l)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let l=0,h=this.material.length;l<h;l++)o.push(r(t.materials,this.material[l]));s.material=o}else s.material=r(t.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(t).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let l=this.animations[o];s.animations.push(r(t.animations,l))}}if(e){let o=a(t.geometries),l=a(t.materials),h=a(t.textures),u=a(t.images),f=a(t.shapes),c=a(t.skeletons),d=a(t.animations),p=a(t.nodes);o.length>0&&(i.geometries=o),l.length>0&&(i.materials=l),h.length>0&&(i.textures=h),u.length>0&&(i.images=u),f.length>0&&(i.shapes=f),c.length>0&&(i.skeletons=c),d.length>0&&(i.animations=d),p.length>0&&(i.nodes=p)}return i.object=s,i;function a(o){let l=[];for(let h in o){let u=o[h];delete u.metadata,l.push(u)}return l}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.pivot=t.pivot!==null?t.pivot.clone():null,this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.static=t.static,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let i=0;i<t.children.length;i++){let s=t.children[i];this.add(s.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return tn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Gh}static set DEFAULT_MATRIX_AUTO_UPDATE(t){tn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Gh=t}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return tn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Vh}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(t){tn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Vh=t}};sn.DEFAULT_UP=new z(0,1,0);var ri=class extends sn{constructor(){super(),this.isGroup=!0,this.type="Group"}},hm={type:"move"},Ys=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new ri,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new ri,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new z,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new z),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new ri,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new z,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new z,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let i of t.hand.values())this._getHandJoint(e,i)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,i){let s=null,r=null,a=null,o=this._targetRay,l=this._grip,h=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(h&&t.hand){a=!0;for(let x of t.hand.values()){let m=e.getJointPose(x,i),g=this._getHandJoint(h,x);m!==null&&(g.matrix.fromArray(m.transform.matrix),g.matrix.decompose(g.position,g.quaternion,g.scale),g.matrixWorldNeedsUpdate=!0,g.jointRadius=m.radius),g.visible=m!==null}let u=h.joints["index-finger-tip"],f=h.joints["thumb-tip"],c=u.position.distanceTo(f.position),d=.02,p=.005;h.inputState.pinching&&c>d+p?(h.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!h.inputState.pinching&&c<=d-p&&(h.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else l!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,i),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1,l.eventsEnabled&&l.dispatchEvent({type:"gripUpdated",data:t,target:this})));o!==null&&(s=e.getPose(t.targetRaySpace,i),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(hm)))}return o!==null&&(o.visible=s!==null),l!==null&&(l.visible=r!==null),h!==null&&(h.visible=a!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let i=new ri;i.matrixAutoUpdate=!1,i.visible=!1,t.joints[e.jointName]=i,t.add(i)}return t.joints[e.jointName]}},af={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Fi={h:0,s:0,l:0},ns={h:0,s:0,l:0};function Hh(n,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?n+(t-n)*6*e:e<1/2?t:e<2/3?n+(t-n)*6*(2/3-e):n}var de=class{constructor(t,e,i){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,i)}set(t,e,i){if(e===void 0&&i===void 0){let s=t;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(t,e,i);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=We){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,ce.colorSpaceToWorking(this,e),this}setRGB(t,e,i,s=ce.workingColorSpace){return this.r=t,this.g=e,this.b=i,ce.colorSpaceToWorking(this,s),this}setHSL(t,e,i,s=ce.workingColorSpace){if(t=Jp(t,1),e=te(e,0,1),i=te(i,0,1),e===0)this.r=this.g=this.b=i;else{let r=i<=.5?i*(1+e):i+e-i*e,a=2*i-r;this.r=Hh(a,r,t+1/3),this.g=Hh(a,r,t),this.b=Hh(a,r,t-1/3)}return ce.colorSpaceToWorking(this,s),this}setStyle(t,e=We){function i(r){r!==void 0&&parseFloat(r)<1&&Wt("Color: Alpha component of "+t+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return i(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return i(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,e);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return i(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:Wt("Color: Unknown color model "+t)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(a===6)return this.setHex(parseInt(r,16),e);Wt("Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=We){let i=af[t.toLowerCase()];return i!==void 0?this.setHex(i,e):Wt("Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=xn(t.r),this.g=xn(t.g),this.b=xn(t.b),this}copyLinearToSRGB(t){return this.r=Vs(t.r),this.g=Vs(t.g),this.b=Vs(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=We){return ce.workingToColorSpace(si.copy(this),t),Math.round(te(si.r*255,0,255))*65536+Math.round(te(si.g*255,0,255))*256+Math.round(te(si.b*255,0,255))}getHexString(t=We){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=ce.workingColorSpace){ce.workingToColorSpace(si.copy(this),e);let i=si.r,s=si.g,r=si.b,a=Math.max(i,s,r),o=Math.min(i,s,r),l,h,u=(o+a)/2;if(o===a)l=0,h=0;else{let f=a-o;switch(h=u<=.5?f/(a+o):f/(2-a-o),a){case i:l=(s-r)/f+(s<r?6:0);break;case s:l=(r-i)/f+2;break;case r:l=(i-s)/f+4;break}l/=6}return t.h=l,t.s=h,t.l=u,t}getRGB(t,e=ce.workingColorSpace){return ce.workingToColorSpace(si.copy(this),e),t.r=si.r,t.g=si.g,t.b=si.b,t}getStyle(t=We){ce.workingToColorSpace(si.copy(this),t);let e=si.r,i=si.g,s=si.b;return t!==We?`color(${t} ${e.toFixed(3)} ${i.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(i*255)},${Math.round(s*255)})`}offsetHSL(t,e,i){return this.getHSL(Fi),this.setHSL(Fi.h+t,Fi.s+e,Fi.l+i)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,i){return this.r=t.r+(e.r-t.r)*i,this.g=t.g+(e.g-t.g)*i,this.b=t.b+(e.b-t.b)*i,this}lerpHSL(t,e){this.getHSL(Fi),t.getHSL(ns),Fi.s===0&&(Fi.h=ns.h),ns.s===0&&(ns.h=Fi.h);let i=Dh(Fi.h,ns.h,e),s=Dh(Fi.s,ns.s,e),r=Dh(Fi.l,ns.l,e);return this.setHSL(i,s,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,i=this.g,s=this.b,r=t.elements;return this.r=r[0]*e+r[3]*i+r[6]*s,this.g=r[1]*e+r[4]*i+r[7]*s,this.b=r[2]*e+r[5]*i+r[8]*s,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},si=new de;de.NAMES=af;var Fn=class extends sn{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new _i,this.environmentIntensity=1,this.environmentRotation=new _i,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),this.background=t.background!==null?t.background.clone():null,this.environment=t.environment!==null?t.environment.clone():null,this.fog=t.fog!==null?t.fog.clone():null,this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,this.backgroundRotation.copy(t.backgroundRotation),this.environmentIntensity=t.environmentIntensity,this.environmentRotation.copy(t.environmentRotation),this.overrideMaterial=t.overrideMaterial!==null?t.overrideMaterial.clone():null,this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),e.object.backgroundBlurriness=this.backgroundBlurriness,e.object.backgroundIntensity=this.backgroundIntensity,e.object.backgroundRotation=this.backgroundRotation.toArray(),e.object.environmentIntensity=this.environmentIntensity,e.object.environmentRotation=this.environmentRotation.toArray(),e}},Oi=new z,pn=new z,Wh=new z,mn=new z,Is=new z,Ps=new z,id=new z,Xh=new z,qh=new z,Yh=new z,Kh=new _e,$h=new _e,Zh=new _e,Gr=class n{constructor(t=new z,e=new z,i=new z){this.a=t,this.b=e,this.c=i}static getNormal(t,e,i,s){s.subVectors(i,e),Oi.subVectors(t,e),s.cross(Oi);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(t,e,i,s,r){Oi.subVectors(s,e),pn.subVectors(i,e),Wh.subVectors(t,e);let a=Oi.dot(Oi),o=Oi.dot(pn),l=Oi.dot(Wh),h=pn.dot(pn),u=pn.dot(Wh),f=a*h-o*o;if(f===0)return r.set(0,0,0),null;let c=1/f,d=(h*l-o*u)*c,p=(a*u-o*l)*c;return r.set(1-d-p,p,d)}static containsPoint(t,e,i,s){return this.getBarycoord(t,e,i,s,mn)===null?!1:mn.x>=0&&mn.y>=0&&mn.x+mn.y<=1}static getInterpolation(t,e,i,s,r,a,o,l){return this.getBarycoord(t,e,i,s,mn)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,mn.x),l.addScaledVector(a,mn.y),l.addScaledVector(o,mn.z),l)}static getInterpolatedAttribute(t,e,i,s,r,a){return Kh.setScalar(0),$h.setScalar(0),Zh.setScalar(0),Kh.fromBufferAttribute(t,e),$h.fromBufferAttribute(t,i),Zh.fromBufferAttribute(t,s),a.setScalar(0),a.addScaledVector(Kh,r.x),a.addScaledVector($h,r.y),a.addScaledVector(Zh,r.z),a}static isFrontFacing(t,e,i,s){return Oi.subVectors(i,e),pn.subVectors(t,e),Oi.cross(pn).dot(s)<0}set(t,e,i){return this.a.copy(t),this.b.copy(e),this.c.copy(i),this}setFromPointsAndIndices(t,e,i,s){return this.a.copy(t[e]),this.b.copy(t[i]),this.c.copy(t[s]),this}setFromAttributeAndIndices(t,e,i,s){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,i),this.c.fromBufferAttribute(t,s),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return Oi.subVectors(this.c,this.b),pn.subVectors(this.a,this.b),Oi.cross(pn).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return n.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return n.getBarycoord(t,this.a,this.b,this.c,e)}getInterpolation(t,e,i,s,r){return n.getInterpolation(t,this.a,this.b,this.c,e,i,s,r)}containsPoint(t){return n.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return n.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let i=this.a,s=this.b,r=this.c,a,o;Is.subVectors(s,i),Ps.subVectors(r,i),Xh.subVectors(t,i);let l=Is.dot(Xh),h=Ps.dot(Xh);if(l<=0&&h<=0)return e.copy(i);qh.subVectors(t,s);let u=Is.dot(qh),f=Ps.dot(qh);if(u>=0&&f<=u)return e.copy(s);let c=l*f-u*h;if(c<=0&&l>=0&&u<=0&&l-u>0)return a=l/(l-u),e.copy(i).addScaledVector(Is,a);Yh.subVectors(t,r);let d=Is.dot(Yh),p=Ps.dot(Yh);if(p>=0&&d<=p)return e.copy(r);let x=d*h-l*p;if(x<=0&&h>=0&&p<=0)return o=h/(h-p),e.copy(i).addScaledVector(Ps,o);let m=u*p-d*f;if(m<=0&&f-u>=0&&d-p>=0)return id.subVectors(r,s),o=(f-u)/(f-u+(d-p)),e.copy(s).addScaledVector(id,o);let g=1/(m+x+c);return a=x*g,o=c*g,e.copy(i).addScaledVector(Is,a).addScaledVector(Ps,o)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},rn=class{constructor(t=new z(1/0,1/0,1/0),e=new z(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,i=t.length;e<i;e+=3)this.expandByPoint(Bi.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,i=t.count;e<i;e++)this.expandByPoint(Bi.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,i=t.length;e<i;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let i=Bi.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(i),this.max.copy(t).add(i),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let i=t.geometry;if(i!==void 0){let r=i.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0&&t.isBatchedMesh!==!0)for(let a=0,o=r.count;a<o;a++)t.isMesh===!0?t.getVertexPosition(a,Bi):Bi.fromBufferAttribute(r,a),Bi.applyMatrix4(t.matrixWorld),this.expandByPoint(Bi);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Va.copy(t.boundingBox)):(i.boundingBox===null&&i.computeBoundingBox(),Va.copy(i.boundingBox)),Va.applyMatrix4(t.matrixWorld),this.union(Va)}let s=t.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],e);return this}containsPoint(t){return t.x>=this.min.x&&t.x<=this.max.x&&t.y>=this.min.y&&t.y<=this.max.y&&t.z>=this.min.z&&t.z<=this.max.z}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return t.max.x>=this.min.x&&t.min.x<=this.max.x&&t.max.y>=this.min.y&&t.min.y<=this.max.y&&t.max.z>=this.min.z&&t.min.z<=this.max.z}intersectsSphere(t){return t.isEmpty()?!1:(this.clampPoint(t.center,Bi),Bi.distanceToSquared(t.center)<=t.radius*t.radius)}intersectsPlane(t){let e,i;return t.normal.x>0?(e=t.normal.x*this.min.x,i=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,i=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,i+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,i+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,i+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,i+=t.normal.z*this.min.z),e<=-t.constant&&i>=-t.constant}intersectsTriangle(t){if(this.isEmpty()||(this.getCenter(Er),Ha.subVectors(this.max,Er),Ls.subVectors(t.a,Er),zs.subVectors(t.b,Er),Ds.subVectors(t.c,Er),!Jh(cm,Ls,zs,Ds,Ha)))return!1;zn.subVectors(zs,Ls),Dn.subVectors(Ds,zs),ss.subVectors(Ls,Ds);let e=[0,-zn.z,zn.y,0,-Dn.z,Dn.y,0,-ss.z,ss.y,zn.z,0,-zn.x,Dn.z,0,-Dn.x,ss.z,0,-ss.x,-zn.y,zn.x,0,-Dn.y,Dn.x,0,-ss.y,ss.x,0];return Jh(e,Ls,zs,Ds,Ha)?(Wa.crossVectors(zn,Dn),e=[Wa.x,Wa.y,Wa.z],Jh(e,Ls,zs,Ds,Ha)):!1}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,Bi).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(Bi).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(gn[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),gn[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),gn[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),gn[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),gn[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),gn[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),gn[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),gn[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(gn),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(t){return this.min.fromArray(t.min),this.max.fromArray(t.max),this}},gn=[new z,new z,new z,new z,new z,new z,new z,new z],Bi=new z,Va=new rn,Ls=new z,zs=new z,Ds=new z,zn=new z,Dn=new z,ss=new z,Er=new z,Ha=new z,Wa=new z,rs=new z,cm=[1,0,0,0,1,0,0,0,1];function Jh(n,t,e,i,s){for(let r=0,a=n.length-3;r<=a;r+=3){rs.fromArray(n,r);let o=s.x*Math.abs(rs.x)+s.y*Math.abs(rs.y)+s.z*Math.abs(rs.z),l=t.dot(rs),h=e.dot(rs),u=i.dot(rs);if(Math.max(-Math.max(l,h,u),Math.min(l,h,u))>o)return!1}return!0}var Oe=new z,Xa=new ht,um=0,Je=class extends nn{constructor(t,e,i=!1){if(super(),Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:um++}),this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=i,this.usage=tf,this.updateRanges=[],this.gpuType=Ti,this.version=0,this._normalizationScale=t!==void 0?Hc(t):void 0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this._normalizationScale=t._normalizationScale,this}copyAt(t,e,i){t*=this.itemSize,i*=e.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[t+s]=e.array[i+s];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,i=this.count;e<i;e++)Xa.fromBufferAttribute(this,e),Xa.applyMatrix3(t),this.setXY(e,Xa.x,Xa.y);else if(this.itemSize===3)for(let e=0,i=this.count;e<i;e++)Oe.fromBufferAttribute(this,e),Oe.applyMatrix3(t),this.setXYZ(e,Oe.x,Oe.y,Oe.z);return this}applyMatrix4(t){for(let e=0,i=this.count;e<i;e++)Oe.fromBufferAttribute(this,e),Oe.applyMatrix4(t),this.setXYZ(e,Oe.x,Oe.y,Oe.z);return this}applyNormalMatrix(t){for(let e=0,i=this.count;e<i;e++)Oe.fromBufferAttribute(this,e),Oe.applyNormalMatrix(t),this.setXYZ(e,Oe.x,Oe.y,Oe.z);return this}transformDirection(t){for(let e=0,i=this.count;e<i;e++)Oe.fromBufferAttribute(this,e),Oe.transformDirection(t),this.setXYZ(e,Oe.x,Oe.y,Oe.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let i=this.array[t*this.itemSize+e];return this.normalized&&(i=this._denormalize(i)),i}setComponent(t,e,i){return this.normalized&&(i=this._normalize(i)),this.array[t*this.itemSize+e]=i,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=this._denormalize(e)),e}setX(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=this._denormalize(e)),e}setY(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=this._denormalize(e)),e}setZ(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=this._denormalize(e)),e}setW(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,i){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),i=this._normalize(i)),this.array[t+0]=e,this.array[t+1]=i,this}setXYZ(t,e,i,s){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),i=this._normalize(i),s=this._normalize(s)),this.array[t+0]=e,this.array[t+1]=i,this.array[t+2]=s,this}setXYZW(t,e,i,s,r){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),i=this._normalize(i),s=this._normalize(s),r=this._normalize(r)),this.array[t+0]=e,this.array[t+1]=i,this.array[t+2]=s,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return t.name=this.name,t.usage=this.usage,t.gpuType=this.gpuType,t}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(t){let e=this._normalizationScale;return e!==void 0?Math.max(t/e,-1):jp(t,this.array)}_normalize(t){let e=this._normalizationScale;return e!==void 0?Math.round(t*e):Qp(t,this.array)}};var Vr=class extends Je{constructor(t,e,i){super(new Uint16Array(t),e,i)}};var Hr=class extends Je{constructor(t,e,i){super(new Uint32Array(t),e,i)}};var pe=class extends Je{constructor(t,e,i){super(new Float32Array(t),e,i)}},dm=new rn,kr=new z,jh=new z,On=class{constructor(t=new z,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let i=this.center;e!==void 0?i.copy(e):dm.setFromPoints(t).getCenter(i);let s=0;for(let r=0,a=t.length;r<a;r++)s=Math.max(s,i.distanceToSquared(t[r]));return this.radius=Math.sqrt(s),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return this.radius>=0&&t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){if(this.isEmpty()||t.isEmpty())return!1;let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let i=this.center.distanceToSquared(t);return e.copy(t),i>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;kr.subVectors(t,this.center);let e=kr.lengthSq();if(e>this.radius*this.radius){let i=Math.sqrt(e),s=(i-this.radius)*.5;this.center.addScaledVector(kr,s/i),this.radius+=s}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(jh.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(kr.copy(t.center).add(jh)),this.expandByPoint(kr.copy(t.center).sub(jh))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(t){return this.radius=t.radius,this.center.fromArray(t.center),this}},fm=0,ki=new oe,Qh=new sn,Ns=new z,yi=new rn,Rr=new rn,ji=new z,qa=new z,Ya=new z,Xe=class n extends nn{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:fm++}),this.uuid=ar(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Kp(t)?Hr:Vr)(t,1):this.index=t,this}setIndirect(t,e=0){return this.indirect=t,this.indirectOffset=e,this}getIndirect(){return this.indirect}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,i=0){this.groups.push({start:t,count:e,materialIndex:i})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let i=this.attributes.normal;if(i!==void 0){let r=new Kt().getNormalMatrix(t);i.applyNormalMatrix(r),i.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(t),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(t){return ki.makeRotationFromQuaternion(t),this.applyMatrix4(ki),this}rotateX(t){return ki.makeRotationX(t),this.applyMatrix4(ki),this}rotateY(t){return ki.makeRotationY(t),this.applyMatrix4(ki),this}rotateZ(t){return ki.makeRotationZ(t),this.applyMatrix4(ki),this}translate(t,e,i){return ki.makeTranslation(t,e,i),this.applyMatrix4(ki),this}scale(t,e,i){return ki.makeScale(t,e,i),this.applyMatrix4(ki),this}lookAt(t){return Qh.lookAt(t),Qh.updateMatrix(),this.applyMatrix4(Qh.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Ns).negate(),this.translate(Ns.x,Ns.y,Ns.z),this}setFromPoints(t){let e=this.getAttribute("position");if(e===void 0){let i=[];for(let s=0,r=t.length;s<r;s++){let a=t[s];i.push(a.x,a.y,a.z||0)}this.setAttribute("position",new pe(i,3))}else{let i=Math.min(t.length,e.count);for(let s=0;s<i;s++){let r=t[s];e.setXYZ(s,r.x,r.y,r.z||0)}t.length>e.count&&Wt("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),e.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new rn);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Gt("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new z(-1/0,-1/0,-1/0),new z(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let i=0,s=e.length;i<s;i++){let r=e[i];yi.setFromBufferAttribute(r),this.morphTargetsRelative?(qa.addVectors(this.boundingBox.min,yi.min),Ya.addVectors(this.boundingBox.max,yi.max),this.boundingBox.expandByPoint(qa),this.boundingBox.expandByPoint(Ya)):(this.boundingBox.expandByPoint(yi.min),this.boundingBox.expandByPoint(yi.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&Gt('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new On);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Gt("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new z,1/0);return}if(t){let i=this.boundingSphere.center;if(yi.setFromBufferAttribute(t),e)for(let r=0,a=e.length;r<a;r++){let o=e[r];Rr.setFromBufferAttribute(o),this.morphTargetsRelative?(qa.addVectors(yi.min,Rr.min),Ya.addVectors(yi.max,Rr.max),yi.expandByPoint(qa),yi.expandByPoint(Ya)):(yi.expandByPoint(Rr.min),yi.expandByPoint(Rr.max))}yi.getCenter(i);let s=0;for(let r=0,a=t.count;r<a;r++)ji.fromBufferAttribute(t,r),s=Math.max(s,i.distanceToSquared(ji));if(e)for(let r=0,a=e.length;r<a;r++){let o=e[r],l=this.morphTargetsRelative;for(let h=0,u=o.count;h<u;h++)ji.fromBufferAttribute(o,h),l&&(Ns.fromBufferAttribute(t,h),ji.add(Ns)),s=Math.max(s,i.distanceToSquared(ji))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&Gt('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){Gt("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let i=e.position,s=e.normal,r=e.uv,a=this.getAttribute("tangent");(a===void 0||a.count!==i.count)&&(a=new Je(new Float32Array(4*i.count),4),this.setAttribute("tangent",a));let o=[],l=[],h=new Uint8Array(i.count);for(let I=0;I<i.count;I++)o[I]=new z,l[I]=new z;let u=new z,f=new z,c=new z,d=new ht,p=new ht,x=new ht,m=new z,g=new z;function _(I,k,D){h[I]=h[k]=h[D]=1,u.fromBufferAttribute(i,I),f.fromBufferAttribute(i,k),c.fromBufferAttribute(i,D),d.fromBufferAttribute(r,I),p.fromBufferAttribute(r,k),x.fromBufferAttribute(r,D),f.sub(u),c.sub(u),p.sub(d),x.sub(d);let U=1/(p.x*x.y-x.x*p.y);isFinite(U)&&(m.copy(f).multiplyScalar(x.y).addScaledVector(c,-p.y).multiplyScalar(U),g.copy(c).multiplyScalar(p.x).addScaledVector(f,-x.x).multiplyScalar(U),o[I].add(m),o[k].add(m),o[D].add(m),l[I].add(g),l[k].add(g),l[D].add(g))}let b=this.groups;b.length===0&&(b=[{start:0,count:t.count}]);for(let I=0,k=b.length;I<k;++I){let D=b[I],U=D.start,L=D.count;for(let N=U,V=Math.min(t.count,U+L);N<V;N+=3)_(t.getX(N+0),t.getX(N+1),t.getX(N+2))}let v=new z,A=new z,M=new z,y=new z;function T(I){M.fromBufferAttribute(s,I),y.copy(M);let k=o[I];v.copy(k),v.sub(M.multiplyScalar(M.dot(k))).normalize(),v.lengthSq()===0&&(Math.abs(y.x)<.9?v.set(1,0,0):v.set(0,1,0),v.crossVectors(y,v).normalize()),A.crossVectors(y,k);let U=A.dot(l[I])<0?-1:1;a.setXYZW(I,v.x,v.y,v.z,U)}for(let I=0,k=i.count;I<k;++I)h[I]&&T(I);this._transformed=!0}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let i=this.getAttribute("normal");if(i===void 0||i.count!==e.count)i=new Je(new Float32Array(e.count*3),3),this.setAttribute("normal",i);else for(let c=0,d=i.count;c<d;c++)i.setXYZ(c,0,0,0);let s=new z,r=new z,a=new z,o=new z,l=new z,h=new z,u=new z,f=new z;if(t)for(let c=0,d=t.count;c<d;c+=3){let p=t.getX(c+0),x=t.getX(c+1),m=t.getX(c+2);s.fromBufferAttribute(e,p),r.fromBufferAttribute(e,x),a.fromBufferAttribute(e,m),u.subVectors(a,r),f.subVectors(s,r),u.cross(f),o.fromBufferAttribute(i,p),l.fromBufferAttribute(i,x),h.fromBufferAttribute(i,m),o.add(u),l.add(u),h.add(u),i.setXYZ(p,o.x,o.y,o.z),i.setXYZ(x,l.x,l.y,l.z),i.setXYZ(m,h.x,h.y,h.z)}else for(let c=0,d=e.count;c<d;c+=3)s.fromBufferAttribute(e,c+0),r.fromBufferAttribute(e,c+1),a.fromBufferAttribute(e,c+2),u.subVectors(a,r),f.subVectors(s,r),u.cross(f),i.setXYZ(c+0,u.x,u.y,u.z),i.setXYZ(c+1,u.x,u.y,u.z),i.setXYZ(c+2,u.x,u.y,u.z);this.normalizeNormals(),i.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,i=t.count;e<i;e++)ji.fromBufferAttribute(t,e),ji.normalize(),t.setXYZ(e,ji.x,ji.y,ji.z)}toNonIndexed(){function t(o,l){let h=o.array,u=o.itemSize,f=o.normalized,c=new h.constructor(l.length*u),d=0,p=0;for(let x=0,m=l.length;x<m;x++){o.isInterleavedBufferAttribute?d=l[x]*o.data.stride+o.offset:d=l[x]*u;for(let g=0;g<u;g++)c[p++]=h[d++]}return new Je(c,u,f)}if(this.index===null)return Wt("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new n,i=this.index.array,s=this.attributes;for(let o in s){let l=s[o],h=t(l,i);e.setAttribute(o,h)}let r=this.morphAttributes;for(let o in r){let l=[],h=r[o];for(let u=0,f=h.length;u<f;u++){let c=h[u],d=t(c,i);l.push(d)}e.morphAttributes[o]=l}e.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,l=a.length;o<l;o++){let h=a[o];e.addGroup(h.start,h.count,h.materialIndex)}return e}toJSON(){let t={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,t.name=this.name,Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let l=this.parameters;for(let h in l)l[h]!==void 0&&(t[h]=l[h]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let i=this.attributes;for(let l in i){let h=i[l];t.data.attributes[l]=h.toJSON(t.data)}let s={},r=!1;for(let l in this.morphAttributes){let h=this.morphAttributes[l],u=[];for(let f=0,c=h.length;f<c;f++){let d=h[f];u.push(d.toJSON(t.data))}u.length>0&&(s[l]=u,r=!0)}r&&(t.data.morphAttributes=s,t.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(t.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(t.data.boundingSphere=o.toJSON()),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let i=t.index;i!==null&&this.setIndex(i.clone());let s=t.attributes;for(let h in s){let u=s[h];this.setAttribute(h,u.clone(e))}let r=t.morphAttributes;for(let h in r){let u=[],f=r[h];for(let c=0,d=f.length;c<d;c++)u.push(f[c].clone(e));this.morphAttributes[h]=u}this.morphTargetsRelative=t.morphTargetsRelative;let a=t.groups;for(let h=0,u=a.length;h<u;h++){let f=a[h];this.addGroup(f.start,f.count,f.materialIndex)}let o=t.boundingBox;o!==null&&(this.boundingBox=o.clone());let l=t.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this._transformed=t._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}};var tc=new z,pm=new z,mm=new Kt,Gi=class{constructor(t=new z(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,i,s){return this.normal.set(t,e,i),this.constant=s,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,i){let s=tc.subVectors(i,e).cross(pm.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(s,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e,i=!0){let s=t.delta(tc),r=this.normal.dot(s);if(r===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let a=-(t.start.dot(this.normal)+this.constant)/r;return i===!0&&(a<0||a>1)?null:e.copy(t.start).addScaledVector(s,a)}intersectsLine(t){let e=this.distanceToPoint(t.start),i=this.distanceToPoint(t.end);return e<0&&i>0||i<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let i=e||mm.getNormalMatrix(t),s=this.coplanarPoint(tc).applyMatrix4(t),r=this.normal.applyMatrix3(i).normalize();return this.constant=-s.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(t){return this.normal.fromArray(t.normal),this.constant=t.constant,this}},gm=0,hs=class extends nn{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:gm++}),this.uuid=ar(),this.name="",this.type="Material",this.blending=nr,this.side=on,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=_c,this.blendDst=ca,this.blendEquation=ms,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new de(0,0,0),this.blendAlpha=0,this.depthFunc=Un,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Kd,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=go,this.stencilZFail=go,this.stencilZPass=go,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let i=t[e];if(i===void 0){Wt(`Material: parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){Wt(`Material: '${e}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(i):s&&s.isVector2&&i&&i.isVector2||s&&s.isEuler&&i&&i.isEuler||s&&s.isVector3&&i&&i.isVector3?s.copy(i):this[e]=i}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let i={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};i.uuid=this.uuid,i.type=this.type,i.blending=this.blending,i.side=this.side,i.shadowSide=this.shadowSide,i.vertexColors=this.vertexColors,i.opacity=this.opacity,i.transparent=this.transparent,i.blendSrc=this.blendSrc,i.blendDst=this.blendDst,i.blendEquation=this.blendEquation,i.blendSrcAlpha=this.blendSrcAlpha,i.blendDstAlpha=this.blendDstAlpha,i.blendEquationAlpha=this.blendEquationAlpha,i.blendColor=this.blendColor.getHex(),i.blendAlpha=this.blendAlpha,i.depthFunc=this.depthFunc,i.depthTest=this.depthTest,i.depthWrite=this.depthWrite,i.colorWrite=this.colorWrite,i.clipIntersection=this.clipIntersection,i.clipShadows=this.clipShadows,i.stencilWriteMask=this.stencilWriteMask,i.stencilFunc=this.stencilFunc,i.stencilRef=this.stencilRef,i.stencilFuncMask=this.stencilFuncMask,i.stencilFail=this.stencilFail,i.stencilZFail=this.stencilZFail,i.stencilZPass=this.stencilZPass,i.stencilWrite=this.stencilWrite,i.polygonOffset=this.polygonOffset,i.polygonOffsetFactor=this.polygonOffsetFactor,i.polygonOffsetUnits=this.polygonOffsetUnits,i.dithering=this.dithering,i.alphaTest=this.alphaTest,i.alphaHash=this.alphaHash,i.alphaToCoverage=this.alphaToCoverage,i.premultipliedAlpha=this.premultipliedAlpha,i.forceSinglePass=this.forceSinglePass,i.allowOverride=this.allowOverride,i.visible=this.visible,i.toneMapped=this.toneMapped,i.name=this.name,this.color&&this.color.isColor&&(i.color=this.color.getHex()),this.roughness!==void 0&&(i.roughness=this.roughness),this.metalness!==void 0&&(i.metalness=this.metalness),this.sheen!==void 0&&(i.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(i.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(i.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(i.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(i.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(i.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(i.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(i.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(i.shininess=this.shininess),this.clearcoat!==void 0&&(i.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(i.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(i.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(i.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(t).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(i.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(i.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(i.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,i.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(i.sheenColorMap=this.sheenColorMap.toJSON(t).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(i.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(t).uuid),this.dispersion!==void 0&&(i.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(i.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(i.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(i.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(i.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(i.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(i.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(i.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(i.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(i.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(i.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(i.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(i.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(i.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(i.lightMap=this.lightMap.toJSON(t).uuid,i.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(i.aoMap=this.aoMap.toJSON(t).uuid,i.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(i.bumpMap=this.bumpMap.toJSON(t).uuid,i.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(i.normalMap=this.normalMap.toJSON(t).uuid,i.normalMapType=this.normalMapType,i.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(i.displacementMap=this.displacementMap.toJSON(t).uuid,i.displacementScale=this.displacementScale,i.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(i.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(i.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(i.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(i.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(i.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(i.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(i.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(i.combine=this.combine)),this.envMapRotation!==void 0&&(i.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(i.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(i.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(i.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(i.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(i.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(i.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(i.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(i.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&(i.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(i.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(i.size=this.size),this.sizeAttenuation!==void 0&&(i.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(i.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(i.rotation=this.rotation),this.depthPacking!==void 0&&(i.depthPacking=this.depthPacking),this.linewidth!==void 0&&(i.linewidth=this.linewidth),this.linecap!==void 0&&(i.linecap=this.linecap),this.linejoin!==void 0&&(i.linejoin=this.linejoin),this.dashSize!==void 0&&(i.dashSize=this.dashSize),this.gapSize!==void 0&&(i.gapSize=this.gapSize),this.scale!==void 0&&(i.scale=this.scale),this.wireframe!==void 0&&(i.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(i.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(i.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(i.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(i.flatShading=this.flatShading),this.fog!==void 0&&(i.fog=this.fog),Object.keys(this.userData).length>0&&(i.userData=this.userData);function s(r){let a=[];for(let o in r){let l=r[o];delete l.metadata,a.push(l)}return a}if(e){let r=s(t.textures),a=s(t.images);r.length>0&&(i.textures=r),a.length>0&&(i.images=a)}return i}fromJSON(t,e){if(t.uuid!==void 0&&(this.uuid=t.uuid),t.name!==void 0&&(this.name=t.name),t.color!==void 0&&this.color!==void 0&&this.color.setHex(t.color),t.roughness!==void 0&&(this.roughness=t.roughness),t.metalness!==void 0&&(this.metalness=t.metalness),t.sheen!==void 0&&(this.sheen=t.sheen),t.sheenColor!==void 0&&(this.sheenColor=new de().setHex(t.sheenColor)),t.sheenRoughness!==void 0&&(this.sheenRoughness=t.sheenRoughness),t.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(t.emissive),t.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(t.specular),t.specularIntensity!==void 0&&(this.specularIntensity=t.specularIntensity),t.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(t.specularColor),t.shininess!==void 0&&(this.shininess=t.shininess),t.clearcoat!==void 0&&(this.clearcoat=t.clearcoat),t.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=t.clearcoatRoughness),t.diffuseRoughness!==void 0&&(this.diffuseRoughness=t.diffuseRoughness),t.dispersion!==void 0&&(this.dispersion=t.dispersion),t.retroreflectivity!==void 0&&(this.retroreflectivity=t.retroreflectivity),t.iridescence!==void 0&&(this.iridescence=t.iridescence),t.iridescenceIOR!==void 0&&(this.iridescenceIOR=t.iridescenceIOR),t.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessMinimum),t.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=t.iridescenceThicknessMaximum),t.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=t.iridescenceThicknessRange[1]),t.transmission!==void 0&&(this.transmission=t.transmission),t.thickness!==void 0&&(this.thickness=t.thickness),t.attenuationDistance!==void 0&&(this.attenuationDistance=t.attenuationDistance===null?1/0:t.attenuationDistance),t.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(t.attenuationColor),t.anisotropy!==void 0&&(this.anisotropy=t.anisotropy),t.anisotropyRotation!==void 0&&(this.anisotropyRotation=t.anisotropyRotation),t.fog!==void 0&&(this.fog=t.fog),t.flatShading!==void 0&&(this.flatShading=t.flatShading),t.blending!==void 0&&(this.blending=t.blending),t.combine!==void 0&&(this.combine=t.combine),t.side!==void 0&&(this.side=t.side),t.shadowSide!==void 0&&(this.shadowSide=t.shadowSide),t.opacity!==void 0&&(this.opacity=t.opacity),t.transparent!==void 0&&(this.transparent=t.transparent),t.alphaTest!==void 0&&(this.alphaTest=t.alphaTest),t.alphaHash!==void 0&&(this.alphaHash=t.alphaHash),t.depthFunc!==void 0&&(this.depthFunc=t.depthFunc),t.depthTest!==void 0&&(this.depthTest=t.depthTest),t.depthWrite!==void 0&&(this.depthWrite=t.depthWrite),t.colorWrite!==void 0&&(this.colorWrite=t.colorWrite),t.clippingPlanes!==void 0&&(this.clippingPlanes=t.clippingPlanes.map(i=>new Gi().fromJSON(i))),t.clipIntersection!==void 0&&(this.clipIntersection=t.clipIntersection),t.clipShadows!==void 0&&(this.clipShadows=t.clipShadows),t.depthPacking!==void 0&&(this.depthPacking=t.depthPacking),t.blendSrc!==void 0&&(this.blendSrc=t.blendSrc),t.blendDst!==void 0&&(this.blendDst=t.blendDst),t.blendEquation!==void 0&&(this.blendEquation=t.blendEquation),t.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=t.blendSrcAlpha),t.blendDstAlpha!==void 0&&(this.blendDstAlpha=t.blendDstAlpha),t.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=t.blendEquationAlpha),t.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(t.blendColor),t.blendAlpha!==void 0&&(this.blendAlpha=t.blendAlpha),t.stencilWriteMask!==void 0&&(this.stencilWriteMask=t.stencilWriteMask),t.stencilFunc!==void 0&&(this.stencilFunc=t.stencilFunc),t.stencilRef!==void 0&&(this.stencilRef=t.stencilRef),t.stencilFuncMask!==void 0&&(this.stencilFuncMask=t.stencilFuncMask),t.stencilFail!==void 0&&(this.stencilFail=t.stencilFail),t.stencilZFail!==void 0&&(this.stencilZFail=t.stencilZFail),t.stencilZPass!==void 0&&(this.stencilZPass=t.stencilZPass),t.stencilWrite!==void 0&&(this.stencilWrite=t.stencilWrite),t.wireframe!==void 0&&(this.wireframe=t.wireframe),t.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=t.wireframeLinewidth),t.wireframeLinecap!==void 0&&(this.wireframeLinecap=t.wireframeLinecap),t.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=t.wireframeLinejoin),t.rotation!==void 0&&(this.rotation=t.rotation),t.linewidth!==void 0&&(this.linewidth=t.linewidth),t.linecap!==void 0&&(this.linecap=t.linecap),t.linejoin!==void 0&&(this.linejoin=t.linejoin),t.dashSize!==void 0&&(this.dashSize=t.dashSize),t.gapSize!==void 0&&(this.gapSize=t.gapSize),t.scale!==void 0&&(this.scale=t.scale),t.polygonOffset!==void 0&&(this.polygonOffset=t.polygonOffset),t.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=t.polygonOffsetFactor),t.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=t.polygonOffsetUnits),t.dithering!==void 0&&(this.dithering=t.dithering),t.alphaToCoverage!==void 0&&(this.alphaToCoverage=t.alphaToCoverage),t.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=t.premultipliedAlpha),t.forceSinglePass!==void 0&&(this.forceSinglePass=t.forceSinglePass),t.allowOverride!==void 0&&(this.allowOverride=t.allowOverride),t.visible!==void 0&&(this.visible=t.visible),t.toneMapped!==void 0&&(this.toneMapped=t.toneMapped),t.userData!==void 0&&(this.userData=t.userData),t.vertexColors!==void 0&&(typeof t.vertexColors=="number"?this.vertexColors=t.vertexColors>0:this.vertexColors=t.vertexColors),t.size!==void 0&&(this.size=t.size),t.sizeAttenuation!==void 0&&(this.sizeAttenuation=t.sizeAttenuation),t.map!==void 0&&(this.map=e[t.map]||null),t.matcap!==void 0&&(this.matcap=e[t.matcap]||null),t.alphaMap!==void 0&&(this.alphaMap=e[t.alphaMap]||null),t.bumpMap!==void 0&&(this.bumpMap=e[t.bumpMap]||null),t.bumpScale!==void 0&&(this.bumpScale=t.bumpScale),t.normalMap!==void 0&&(this.normalMap=e[t.normalMap]||null),t.normalMapType!==void 0&&(this.normalMapType=t.normalMapType),t.normalScale!==void 0){let i=t.normalScale;Array.isArray(i)===!1&&(i=[i,i]),this.normalScale=new ht().fromArray(i)}return t.displacementMap!==void 0&&(this.displacementMap=e[t.displacementMap]||null),t.displacementScale!==void 0&&(this.displacementScale=t.displacementScale),t.displacementBias!==void 0&&(this.displacementBias=t.displacementBias),t.roughnessMap!==void 0&&(this.roughnessMap=e[t.roughnessMap]||null),t.metalnessMap!==void 0&&(this.metalnessMap=e[t.metalnessMap]||null),t.emissiveMap!==void 0&&(this.emissiveMap=e[t.emissiveMap]||null),t.emissiveIntensity!==void 0&&(this.emissiveIntensity=t.emissiveIntensity),t.specularMap!==void 0&&(this.specularMap=e[t.specularMap]||null),t.specularIntensityMap!==void 0&&(this.specularIntensityMap=e[t.specularIntensityMap]||null),t.specularColorMap!==void 0&&(this.specularColorMap=e[t.specularColorMap]||null),t.envMap!==void 0&&(this.envMap=e[t.envMap]||null),t.envMapRotation!==void 0&&this.envMapRotation.fromArray(t.envMapRotation),t.envMapIntensity!==void 0&&(this.envMapIntensity=t.envMapIntensity),t.reflectivity!==void 0&&(this.reflectivity=t.reflectivity),t.refractionRatio!==void 0&&(this.refractionRatio=t.refractionRatio),t.lightMap!==void 0&&(this.lightMap=e[t.lightMap]||null),t.lightMapIntensity!==void 0&&(this.lightMapIntensity=t.lightMapIntensity),t.aoMap!==void 0&&(this.aoMap=e[t.aoMap]||null),t.aoMapIntensity!==void 0&&(this.aoMapIntensity=t.aoMapIntensity),t.gradientMap!==void 0&&(this.gradientMap=e[t.gradientMap]||null),t.clearcoatMap!==void 0&&(this.clearcoatMap=e[t.clearcoatMap]||null),t.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=e[t.clearcoatRoughnessMap]||null),t.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=e[t.clearcoatNormalMap]||null),t.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new ht().fromArray(t.clearcoatNormalScale)),t.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=e[t.diffuseRoughnessMap]||null),t.iridescenceMap!==void 0&&(this.iridescenceMap=e[t.iridescenceMap]||null),t.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=e[t.iridescenceThicknessMap]||null),t.transmissionMap!==void 0&&(this.transmissionMap=e[t.transmissionMap]||null),t.thicknessMap!==void 0&&(this.thicknessMap=e[t.thicknessMap]||null),t.anisotropyMap!==void 0&&(this.anisotropyMap=e[t.anisotropyMap]||null),t.sheenColorMap!==void 0&&(this.sheenColorMap=e[t.sheenColorMap]||null),t.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=e[t.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,i=null;if(e!==null){let s=e.length;i=new Array(s);for(let r=0;r!==s;++r)i[r]=e[r].clone()}return this.clippingPlanes=i,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.allowOverride=t.allowOverride,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}};var yn=new z,ec=new z,Ka=new z,$a=new z,Io=class{constructor(t=new z,e=new z(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,yn)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let i=e.dot(this.direction);return i<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,i)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=yn.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(yn.copy(this.origin).addScaledVector(this.direction,e),yn.distanceToSquared(t))}distanceSqToSegment(t,e,i,s){ec.copy(t).add(e).multiplyScalar(.5),Ka.copy(e).sub(t).normalize(),$a.copy(this.origin).sub(ec);let r=t.distanceTo(e)*.5,a=-this.direction.dot(Ka),o=$a.dot(this.direction),l=-$a.dot(Ka),h=$a.lengthSq(),u=Math.abs(1-a*a),f,c,d,p;if(u>0)if(f=a*l-o,c=a*o-l,p=r*u,f>=0)if(c>=-p)if(c<=p){let x=1/u;f*=x,c*=x,d=f*(f+a*c+2*o)+c*(a*f+c+2*l)+h}else c=r,f=Math.max(0,-(a*c+o)),d=-f*f+c*(c+2*l)+h;else c=-r,f=Math.max(0,-(a*c+o)),d=-f*f+c*(c+2*l)+h;else c<=-p?(f=Math.max(0,-(-a*r+o)),c=f>0?-r:Math.min(Math.max(-r,-l),r),d=-f*f+c*(c+2*l)+h):c<=p?(f=0,c=Math.min(Math.max(-r,-l),r),d=c*(c+2*l)+h):(f=Math.max(0,-(a*r+o)),c=f>0?r:Math.min(Math.max(-r,-l),r),d=-f*f+c*(c+2*l)+h);else c=a>0?-r:r,f=Math.max(0,-(a*c+o)),d=-f*f+c*(c+2*l)+h;return i&&i.copy(this.origin).addScaledVector(this.direction,f),s&&s.copy(ec).addScaledVector(Ka,c),d}intersectSphere(t,e){if(t.radius<0)return null;yn.subVectors(t.center,this.origin);let i=yn.dot(this.direction),s=yn.dot(yn)-i*i,r=t.radius*t.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=i-a,l=i+a;return l<0?null:o<0?this.at(l,e):this.at(o,e)}intersectsSphere(t){return t.radius<0?!1:this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let i=-(this.origin.dot(t.normal)+t.constant)/e;return i>=0?i:null}intersectPlane(t,e){let i=this.distanceToPlane(t);return i===null?null:this.at(i,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let i,s,r,a,o,l,h=1/this.direction.x,u=1/this.direction.y,f=1/this.direction.z,c=this.origin;return h>=0?(i=(t.min.x-c.x)*h,s=(t.max.x-c.x)*h):(i=(t.max.x-c.x)*h,s=(t.min.x-c.x)*h),u>=0?(r=(t.min.y-c.y)*u,a=(t.max.y-c.y)*u):(r=(t.max.y-c.y)*u,a=(t.min.y-c.y)*u),i>a||r>s||((r>i||isNaN(i))&&(i=r),(a<s||isNaN(s))&&(s=a),f>=0?(o=(t.min.z-c.z)*f,l=(t.max.z-c.z)*f):(o=(t.max.z-c.z)*f,l=(t.min.z-c.z)*f),i>l||o>s)||((o>i||i!==i)&&(i=o),(l<s||s!==s)&&(s=l),s<0)?null:this.at(i>=0?i:s,e)}intersectsBox(t){return this.intersectBox(t,yn)!==null}intersectTriangle(t,e,i,s,r){let a=this.origin,o=this.direction,l=o.x,h=o.y,u=o.z,f=t.x-a.x,c=t.y-a.y,d=t.z-a.z,p=e.x-a.x,x=e.y-a.y,m=e.z-a.z,g=i.x-a.x,_=i.y-a.y,b=i.z-a.z,v=Math.abs(l),A=Math.abs(h),M=Math.abs(u),y,T,I,k,D,U,L,N,V,B,C,W;if(v>=A&&v>=M?(I=l,U=f,V=p,W=g,l>=0?(y=h,T=u,k=c,D=d,L=x,N=m,B=_,C=b):(y=u,T=h,k=d,D=c,L=m,N=x,B=b,C=_)):A>=M?(I=h,U=c,V=x,W=_,h>=0?(y=u,T=l,k=d,D=f,L=m,N=p,B=b,C=g):(y=l,T=u,k=f,D=d,L=p,N=m,B=g,C=b)):(I=u,U=d,V=m,W=b,u>=0?(y=l,T=h,k=f,D=c,L=p,N=x,B=g,C=_):(y=h,T=l,k=c,D=f,L=x,N=p,B=_,C=g)),I===0)return null;let H=y/I,Z=T/I,it=1/I,at=k-H*U,Rt=D-Z*U,K=L-H*V,ut=N-Z*V,St=B-H*W,Lt=C-Z*W,mt=St*ut-Lt*K,Ut=at*Lt-Rt*St,xe=K*Rt-ut*at;if(s){if(mt<0||Ut<0||xe<0)return null}else if((mt<0||Ut<0||xe<0)&&(mt>0||Ut>0||xe>0))return null;let Ft=mt+Ut+xe;if(Ft===0)return null;let Vt=it*(mt*U+Ut*V+xe*W);return(Ft>0?Vt<0:Vt>0)?null:this.at(Vt/Ft,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Ks=class extends hs{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new de(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new _i,this.combine=vc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}},nd=new oe,as=new Io,Za=new On,sd=new z,Ja=new z,ja=new z,Qa=new z,rd=new z,ad=new z,od=new z,to=new ht,eo=new ht,io=new ht,ic=new _e,no=new _e,ld=new z,so=new z,ve=class extends sn{constructor(t=new Xe,e=new Ks){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0?this.morphTargetInfluences=t.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,t.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this.count=t.count,this}updateMorphTargets(){let e=this.geometry.morphAttributes,i=Object.keys(e);if(i.length>0){let s=e[i[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(t,e){return this.getVertexAttribute("position",t,e)}getVertexAttribute(t,e,i){let s=this.geometry,r=s.attributes[t],a=s.morphAttributes[t],o=s.morphTargetsRelative;i.fromBufferAttribute(r,e);let l=this.morphTargetInfluences;if(a&&l){no.setScalar(0);for(let h=0,u=a.length;h<u;h++){let f=l[h];f!==0&&(ic.fromBufferAttribute(a[h],e),o?no.addScaledVector(ic,f):no.addScaledVector(ic.sub(i),f))}i.add(no)}return i}intersectsFrustum(t){return t.intersectsObject(this)}raycast(t,e){let i=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(i.boundingSphere===null&&i.computeBoundingSphere(),Za.copy(i.boundingSphere),Za.applyMatrix4(r),as.copy(t.ray).recast(t.near),!(Za.containsPoint(as.origin)===!1&&(as.intersectSphere(Za,sd)===null||as.origin.distanceToSquared(sd)>(t.far-t.near)**2))&&(nd.copy(r).invert(),as.copy(t.ray).applyMatrix4(nd),!(i.boundingBox!==null&&as.intersectsBox(i.boundingBox)===!1)&&this._computeIntersections(t,e,as)))}_computeIntersections(t,e,i){let s,r=this.geometry,a=this.material,o=r.index,l=r.attributes.position,h=r.attributes.uv,u=r.attributes.uv1,f=r.attributes.normal,c=r.groups,d=r.drawRange;if(o!==null)if(Array.isArray(a))for(let p=0,x=c.length;p<x;p++){let m=c[p],g=a[m.materialIndex],_=Math.max(m.start,d.start),b=Math.min(o.count,Math.min(m.start+m.count,d.start+d.count));for(let v=_,A=b;v<A;v+=3){let M=o.getX(v),y=o.getX(v+1),T=o.getX(v+2);s=ro(this,g,t,i,h,u,f,M,y,T),s&&(s.faceIndex=Math.floor(v/3),s.face.materialIndex=m.materialIndex,e.push(s))}}else{let p=Math.max(0,d.start),x=Math.min(o.count,d.start+d.count);for(let m=p,g=x;m<g;m+=3){let _=o.getX(m),b=o.getX(m+1),v=o.getX(m+2);s=ro(this,a,t,i,h,u,f,_,b,v),s&&(s.faceIndex=Math.floor(m/3),e.push(s))}}else if(l!==void 0)if(Array.isArray(a))for(let p=0,x=c.length;p<x;p++){let m=c[p],g=a[m.materialIndex],_=Math.max(m.start,d.start),b=Math.min(l.count,Math.min(m.start+m.count,d.start+d.count));for(let v=_,A=b;v<A;v+=3){let M=v,y=v+1,T=v+2;s=ro(this,g,t,i,h,u,f,M,y,T),s&&(s.faceIndex=Math.floor(v/3),s.face.materialIndex=m.materialIndex,e.push(s))}}else{let p=Math.max(0,d.start),x=Math.min(l.count,d.start+d.count);for(let m=p,g=x;m<g;m+=3){let _=m,b=m+1,v=m+2;s=ro(this,a,t,i,h,u,f,_,b,v),s&&(s.faceIndex=Math.floor(m/3),e.push(s))}}}};function ym(n,t,e,i,s,r,a,o){let l;if(t.side===ti?l=i.intersectTriangle(a,r,s,!0,o):l=i.intersectTriangle(s,r,a,t.side===on,o),l===null)return null;so.copy(o),so.applyMatrix4(n.matrixWorld);let h=e.ray.origin.distanceTo(so);return h<e.near||h>e.far?null:{distance:h,point:so.clone(),object:n}}function ro(n,t,e,i,s,r,a,o,l,h){n.getVertexAttribute("position",o,Ja),n.getVertexAttribute("position",l,ja),n.getVertexAttribute("position",h,Qa);let u=ym(n,t,e,i,Ja,ja,Qa,ld);if(u){let f=new z;Gr.getBarycoord(ld,Ja,ja,Qa,f),s&&(n.getVertexAttribute("uv",o,to),n.getVertexAttribute("uv",l,eo),n.getVertexAttribute("uv",h,io),u.uv=new ht().addScaledVector(to,f.x).addScaledVector(eo,f.y).addScaledVector(io,f.z)),r&&(n.getVertexAttribute("uv1",o,to),n.getVertexAttribute("uv1",l,eo),n.getVertexAttribute("uv1",h,io),u.uv1=new ht().addScaledVector(to,f.x).addScaledVector(eo,f.y).addScaledVector(io,f.z)),a&&(n.getVertexAttribute("normal",o,rd),n.getVertexAttribute("normal",l,ad),n.getVertexAttribute("normal",h,od),u.normal=new z().addScaledVector(rd,f.x).addScaledVector(ad,f.y).addScaledVector(od,f.z),u.normal.dot(i.direction)>0&&u.normal.multiplyScalar(-1));let c={a:o,b:l,c:h,normal:new z,materialIndex:0};Gr.getNormal(Ja,ja,Qa,c.normal),u.face=c,u.barycoord=f}return u}var Wr=class extends ai{constructor(t=null,e=1,i=1,s,r,a,o,l,h=Pe,u=Pe,f,c){super(null,a,o,l,h,u,s,r,f,c),this.isDataTexture=!0,this.image={data:t,width:e,height:i},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var vi=class extends Je{constructor(t,e,i,s=1){super(t,e,i),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=s}copy(t){return super.copy(t),this.meshPerAttribute=t.meshPerAttribute,this}toJSON(){let t=super.toJSON();return t.meshPerAttribute=this.meshPerAttribute,t.isInstancedBufferAttribute=!0,t}},Us=new oe,hd=new oe,ao=[],cd=new rn,xm=new oe,Cr=new ve,Ir=new On,Xr=class extends ve{constructor(t,e,i){super(t,e),this.isInstancedMesh=!0,this.instanceMatrix=new vi(new Float32Array(i*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=i,this.boundingBox=null,this.boundingSphere=null;for(let s=0;s<i;s++)this.setMatrixAt(s,xm)}computeBoundingBox(){let t=this.geometry,e=this.count;this.boundingBox===null&&(this.boundingBox=new rn),t.boundingBox===null&&t.computeBoundingBox(),this.boundingBox.makeEmpty();for(let i=0;i<e;i++)this.getMatrixAt(i,Us),cd.copy(t.boundingBox).applyMatrix4(Us),this.boundingBox.union(cd)}computeBoundingSphere(){let t=this.geometry,e=this.count;this.boundingSphere===null&&(this.boundingSphere=new On),t.boundingSphere===null&&t.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let i=0;i<e;i++)this.getMatrixAt(i,Us),Ir.copy(t.boundingSphere).applyMatrix4(Us),this.boundingSphere.union(Ir)}copy(t,e){return super.copy(t,e),this.instanceMatrix.copy(t.instanceMatrix),this.morphTexture=t.morphTexture!==null?t.morphTexture.clone():null,this.instanceColor=t.instanceColor!==null?t.instanceColor.clone():null,this.count=t.count,this.boundingBox=t.boundingBox!==null?t.boundingBox.clone():null,this.boundingSphere=t.boundingSphere!==null?t.boundingSphere.clone():null,this}getColorAt(t,e){return this.instanceColor===null?e.setRGB(1,1,1):e.fromArray(this.instanceColor.array,t*3)}getMatrixAt(t,e){return e.fromArray(this.instanceMatrix.array,t*16)}getMorphAt(t,e){let i=e.morphTargetInfluences,s=this.morphTexture.source.data.data,r=i.length+1,a=t*r+1;for(let o=0;o<i.length;o++)i[o]=s[a+o]}raycast(t,e){let i=this.matrixWorld,s=this.count;if(Cr.geometry=this.geometry,Cr.material=this.material,Cr.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Ir.copy(this.boundingSphere),Ir.applyMatrix4(i),t.ray.intersectsSphere(Ir)!==!1))for(let r=0;r<s;r++){this.getMatrixAt(r,Us),hd.multiplyMatrices(i,Us),Cr.matrixWorld=hd,Cr.raycast(t,ao);for(let a=0,o=ao.length;a<o;a++){let l=ao[a];l.instanceId=r,l.object=this,e.push(l)}ao.length=0}}setColorAt(t,e){return this.instanceColor===null&&(this.instanceColor=new vi(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),e.toArray(this.instanceColor.array,t*3),this}setMatrixAt(t,e){return e.toArray(this.instanceMatrix.array,t*16),this}setMorphAt(t,e){let i=e.morphTargetInfluences,s=i.length+1;this.morphTexture===null&&(this.morphTexture=new Wr(new Float32Array(s*this.count),s,this.count,sl,Ti));let r=this.morphTexture.source.data.data,a=0;for(let h=0;h<i.length;h++)a+=i[h];let o=this.geometry.morphTargetsRelative?1:1-a,l=s*t;return r[l]=o,r.set(i,l+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},os=new On,_m=new ht(.5,.5),oo=new z,cs=class{constructor(t=new Gi,e=new Gi,i=new Gi,s=new Gi,r=new Gi,a=new Gi){this.planes=[t,e,i,s,r,a]}set(t,e,i,s,r,a){let o=this.planes;return o[0].copy(t),o[1].copy(e),o[2].copy(i),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(t){let e=this.planes;for(let i=0;i<6;i++)e[i].copy(t.planes[i]);return this}setFromProjectionMatrix(t,e=Ci,i=!1){let s=this.planes,r=t.elements,a=r[0],o=r[1],l=r[2],h=r[3],u=r[4],f=r[5],c=r[6],d=r[7],p=r[8],x=r[9],m=r[10],g=r[11],_=r[12],b=r[13],v=r[14],A=r[15];if(s[0].setComponents(h-a,d-u,g-p,A-_).normalize(),s[1].setComponents(h+a,d+u,g+p,A+_).normalize(),s[2].setComponents(h+o,d+f,g+x,A+b).normalize(),s[3].setComponents(h-o,d-f,g-x,A-b).normalize(),i)s[4].setComponents(l,c,m,v).normalize(),s[5].setComponents(h-l,d-c,g-m,A-v).normalize();else if(s[4].setComponents(h-l,d-c,g-m,A-v).normalize(),e===Ci)s[5].setComponents(h+l,d+c,g+m,A+v).normalize();else if(e===Fr)s[5].setComponents(l,c,m,v).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),os.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),os.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(os)}intersectsSprite(t){os.center.set(0,0,0);let e=_m.distanceTo(t.center);return os.radius=.7071067811865476+e,os.applyMatrix4(t.matrixWorld),this.intersectsSphere(os)}intersectsSphere(t){let e=this.planes,i=t.center,s=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(i)<s)return!1;return!0}intersectsBox(t){let e=this.planes;for(let i=0;i<6;i++){let s=e[i];if(oo.x=s.normal.x>0?t.max.x:t.min.x,oo.y=s.normal.y>0?t.max.y:t.min.y,oo.z=s.normal.z>0?t.max.z:t.min.z,s.distanceToPoint(oo)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let i=0;i<6;i++)if(e[i].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},ud=new oe,Po=class n{constructor(){this.coordinateSystem=Ci,this._frustums=[],this._count=0}setFromArrayCamera(t){let e=t.cameras,i=this._frustums;for(let s=0;s<e.length;s++){let r=e[s];ud.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),i[s]===void 0&&(i[s]=new cs),i[s].setFromProjectionMatrix(ud,r.coordinateSystem,r.reversedDepth)}return this._count=e.length,this}getFrustum(t){return this._frustums[t]}intersectsObject(t){let e=this._frustums;for(let i=0;i<this._count;i++)if(e[i].intersectsObject(t))return!0;return!1}intersectsSprite(t){let e=this._frustums;for(let i=0;i<this._count;i++)if(e[i].intersectsSprite(t))return!0;return!1}intersectsSphere(t){let e=this._frustums;for(let i=0;i<this._count;i++)if(e[i].intersectsSphere(t))return!0;return!1}intersectsBox(t){let e=this._frustums;for(let i=0;i<this._count;i++)if(e[i].intersectsBox(t))return!0;return!1}containsPoint(t){let e=this._frustums;for(let i=0;i<this._count;i++)if(e[i].containsPoint(t))return!0;return!1}copy(t){this.coordinateSystem=t.coordinateSystem;let e=this._frustums,i=t._frustums;for(let s=0;s<t._count;s++)e[s]===void 0&&(e[s]=new cs),e[s].copy(i[s]);return this._count=t._count,this}clone(){return new n().copy(this)}};var qr=class extends ai{constructor(t=[],e=Mn,i,s,r,a,o,l,h,u){super(t,e,i,s,r,a,o,l,h,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}},us=class extends ai{constructor(t,e,i,s,r,a,o,l,h){super(t,e,i,s,r,a,o,l,h),this.isCanvasTexture=!0,this.needsUpdate=!0}};var _n=class extends ai{constructor(t,e,i=Vi,s,r,a,o=Pe,l=Pe,h,u=en,f=1){if(u!==en&&u!==ln)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let c={width:t,height:e,depth:f};super(c,s,r,a,o,l,u,i,h),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.source=new qs(Object.assign({},t.image)),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return e.compareFunction=this.compareFunction,e}},Yr=class extends _n{constructor(t,e=Vi,i=Mn,s,r,a=Pe,o=Pe,l,h=en){let u={width:t,height:t,depth:1},f=[u,u,u,u,u,u];super(t,t,e,i,s,r,a,o,l,h),this.image=f,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(t){this.image=t}},Kr=class extends ai{constructor(t=null){super(),this.sourceTexture=t,this.isExternalTexture=!0}copy(t){return super.copy(t),this.sourceTexture=t.sourceTexture,this}},Bn=class n extends Xe{constructor(t=1,e=1,i=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:i,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let l=[],h=[],u=[],f=[],c=0,d=0;p("z","y","x",-1,-1,i,e,t,a,r,0),p("z","y","x",1,-1,i,e,-t,a,r,1),p("x","z","y",1,1,t,i,e,s,a,2),p("x","z","y",1,-1,t,i,-e,s,a,3),p("x","y","z",1,-1,t,e,i,s,r,4),p("x","y","z",-1,-1,t,e,-i,s,r,5),this.setIndex(l),this.setAttribute("position",new pe(h,3)),this.setAttribute("normal",new pe(u,3)),this.setAttribute("uv",new pe(f,2));function p(x,m,g,_,b,v,A,M,y,T,I){let k=v/y,D=A/T,U=v/2,L=A/2,N=M/2,V=y+1,B=T+1,C=0,W=0,H=new z;for(let Z=0;Z<B;Z++){let it=Z*D-L;for(let at=0;at<V;at++){let Rt=at*k-U;H[x]=Rt*_,H[m]=it*b,H[g]=N,h.push(H.x,H.y,H.z),H[x]=0,H[m]=0,H[g]=M>0?1:-1,u.push(H.x,H.y,H.z),f.push(at/y),f.push(1-Z/T),C+=1}}for(let Z=0;Z<T;Z++)for(let it=0;it<y;it++){let at=c+it+V*Z,Rt=c+it+V*(Z+1),K=c+(it+1)+V*(Z+1),ut=c+(it+1)+V*Z;l.push(at,Rt,ut),l.push(Rt,K,ut),W+=6}o.addGroup(d,W,I),d+=W,c+=C}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new n(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};var Ae=class n extends Xe{constructor(t=1,e=1,i=1,s=32,r=1,a=!1,o=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:t,radiusBottom:e,height:i,radialSegments:s,heightSegments:r,openEnded:a,thetaStart:o,thetaLength:l};let h=this;s=Math.floor(s),r=Math.floor(r);let u=[],f=[],c=[],d=[],p=0,x=[],m=i/2,g=0;_(),a===!1&&(t>0&&b(!0),e>0&&b(!1)),this.setIndex(u),this.setAttribute("position",new pe(f,3)),this.setAttribute("normal",new pe(c,3)),this.setAttribute("uv",new pe(d,2));function _(){let v=new z,A=new z,M=0,y=(e-t)/i;for(let T=0;T<=r;T++){let I=[],k=T/r,D=k*(e-t)+t;for(let U=0;U<=s;U++){let L=U/s,N=L*l+o,V=Math.sin(N),B=Math.cos(N);A.x=D*V,A.y=-k*i+m,A.z=D*B,f.push(A.x,A.y,A.z),v.set(V,y,B).normalize(),c.push(v.x,v.y,v.z),d.push(L,1-k),I.push(p++)}x.push(I)}for(let T=0;T<s;T++)for(let I=0;I<r;I++){let k=x[I][T],D=x[I+1][T],U=x[I+1][T+1],L=x[I][T+1];(t>0||I!==0)&&(u.push(k,D,L),M+=3),(e>0||I!==r-1)&&(u.push(D,U,L),M+=3)}h.addGroup(g,M,0),g+=M}function b(v){let A=p,M=new ht,y=new z,T=0,I=v===!0?t:e,k=v===!0?1:-1;for(let U=1;U<=s;U++)f.push(0,m*k,0),c.push(0,k,0),d.push(.5,.5),p++;let D=p;for(let U=0;U<=s;U++){let N=U/s*l+o,V=Math.cos(N),B=Math.sin(N);y.x=I*B,y.y=m*k,y.z=I*V,f.push(y.x,y.y,y.z),c.push(0,k,0),M.x=V*.5+.5,M.y=B*.5*k+.5,d.push(M.x,M.y),p++}for(let U=0;U<s;U++){let L=A+U,N=D+U;v===!0?u.push(N,N+1,L):u.push(N+1,N,L),T+=3}h.addGroup(g,T,v===!0?1:2),g+=T}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new n(t.radiusTop,t.radiusBottom,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}};var Mi=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){Wt("Curve: .getPoint() not implemented.")}getPointAt(t,e){let i=this.getUtoTmapping(t);return this.getPoint(i,e)}getPoints(t=5){let e=[];for(let i=0;i<=t;i++)e.push(this.getPoint(i/t));return e}getSpacedPoints(t=5){let e=[];for(let i=0;i<=t;i++)e.push(this.getPointAt(i/t));return e}getLength(){let t=this.getLengths();return t[t.length-1]}getLengths(t=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===t+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let e=[],i,s=this.getPoint(0),r=0;e.push(0);for(let a=1;a<=t;a++)i=this.getPoint(a/t),r+=i.distanceTo(s),e.push(r),s=i;return this.cacheArcLengths=e,e}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(t,e=null){let i=this.getLengths(),s=0,r=i.length,a;e?a=e:a=t*i[r-1];let o=0,l=r-1,h;for(;o<=l;)if(s=Math.floor(o+(l-o)/2),h=i[s]-a,h<0)o=s+1;else if(h>0)l=s-1;else{l=s;break}if(s=l,i[s]===a)return s/(r-1);let u=i[s],c=i[s+1]-u,d=(a-u)/c;return(s+d)/(r-1)}getTangent(t,e){let s=t-1e-4,r=t+1e-4;s<0&&(s=0),r>1&&(r=1);let a=this.getPoint(s),o=this.getPoint(r),l=e||(a.isVector2?new ht:new z);return l.copy(o).sub(a).normalize(),l}getTangentAt(t,e){let i=this.getUtoTmapping(t);return this.getTangent(i,e)}computeFrenetFrames(t,e=!1){let i=new z,s=[],r=[],a=[],o=new z,l=new oe;for(let d=0;d<=t;d++){let p=d/t;s[d]=this.getTangentAt(p,new z)}r[0]=new z,a[0]=new z;let h=Number.MAX_VALUE,u=Math.abs(s[0].x),f=Math.abs(s[0].y),c=Math.abs(s[0].z);u<=h&&(h=u,i.set(1,0,0)),f<=h&&(h=f,i.set(0,1,0)),c<=h&&i.set(0,0,1),o.crossVectors(s[0],i).normalize(),r[0].crossVectors(s[0],o),a[0].crossVectors(s[0],r[0]);for(let d=1;d<=t;d++){if(r[d]=r[d-1].clone(),a[d]=a[d-1].clone(),o.crossVectors(s[d-1],s[d]),o.length()>Number.EPSILON){o.normalize();let p=Math.acos(te(s[d-1].dot(s[d]),-1,1));r[d].applyMatrix4(l.makeRotationAxis(o,p))}a[d].crossVectors(s[d],r[d])}if(e===!0){let d=Math.acos(te(r[0].dot(r[t]),-1,1));d/=t,s[0].dot(o.crossVectors(r[0],r[t]))>0&&(d=-d);for(let p=1;p<=t;p++)r[p].applyMatrix4(l.makeRotationAxis(s[p],d*p)),a[p].crossVectors(s[p],r[p])}return{tangents:s,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(t){return this.arcLengthDivisions=t.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let t={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return t.arcLengthDivisions=this.arcLengthDivisions,t.type=this.type,t}fromJSON(t){return this.arcLengthDivisions=t.arcLengthDivisions,this.cacheArcLengths=null,this}},$s=class extends Mi{constructor(t=0,e=0,i=1,s=1,r=0,a=Math.PI*2,o=!1,l=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=t,this.aY=e,this.xRadius=i,this.yRadius=s,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=l}getPoint(t,e=new ht){let i=e,s=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=s;for(;r>s;)r-=s;r<Number.EPSILON&&(a?r=0:r=s),this.aClockwise===!0&&!a&&(r===s?r=-s:r=r-s);let o=this.aStartAngle+t*r,l=this.aX+this.xRadius*Math.cos(o),h=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let u=Math.cos(this.aRotation),f=Math.sin(this.aRotation),c=l-this.aX,d=h-this.aY;l=c*u-d*f+this.aX,h=c*f+d*u+this.aY}return i.set(l,h)}copy(t){return super.copy(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}toJSON(){let t=super.toJSON();return t.aX=this.aX,t.aY=this.aY,t.xRadius=this.xRadius,t.yRadius=this.yRadius,t.aStartAngle=this.aStartAngle,t.aEndAngle=this.aEndAngle,t.aClockwise=this.aClockwise,t.aRotation=this.aRotation,t}fromJSON(t){return super.fromJSON(t),this.aX=t.aX,this.aY=t.aY,this.xRadius=t.xRadius,this.yRadius=t.yRadius,this.aStartAngle=t.aStartAngle,this.aEndAngle=t.aEndAngle,this.aClockwise=t.aClockwise,this.aRotation=t.aRotation,this}},Lo=class extends $s{constructor(t,e,i,s,r,a){super(t,e,i,i,s,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function Wc(){let n=0,t=0,e=0,i=0;function s(r,a,o,l){n=r,t=o,e=-3*r+3*a-2*o-l,i=2*r-2*a+o+l}return{initCatmullRom:function(r,a,o,l,h){s(a,o,h*(o-r),h*(l-a))},initNonuniformCatmullRom:function(r,a,o,l,h,u,f){let c=(a-r)/h-(o-r)/(h+u)+(o-a)/u,d=(o-a)/u-(l-a)/(u+f)+(l-o)/f;c*=u,d*=u,s(a,o,c,d)},calc:function(r){let a=r*r,o=a*r;return n+t*r+e*a+i*o}}}var dd=new z,fd=new z,nc=new Wc,sc=new Wc,rc=new Wc,zo=class extends Mi{constructor(t=[],e=!1,i="centripetal",s=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=t,this.closed=e,this.curveType=i,this.tension=s}getPoint(t,e=new z){let i=e,s=this.points,r=s.length,a=(r-(this.closed?0:1))*t,o=Math.floor(a),l=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:l===0&&o===r-1&&(o=r-2,l=1);let h,u;this.closed||o>0?h=s[(o-1)%r]:(fd.subVectors(s[0],s[1]).add(s[0]),h=fd);let f=s[o%r],c=s[(o+1)%r];if(this.closed||o+2<r?u=s[(o+2)%r]:(dd.subVectors(s[r-1],s[r-2]).add(s[r-1]),u=dd),this.curveType==="centripetal"||this.curveType==="chordal"){let d=this.curveType==="chordal"?.5:.25,p=Math.pow(h.distanceToSquared(f),d),x=Math.pow(f.distanceToSquared(c),d),m=Math.pow(c.distanceToSquared(u),d);x<1e-4&&(x=1),p<1e-4&&(p=x),m<1e-4&&(m=x),nc.initNonuniformCatmullRom(h.x,f.x,c.x,u.x,p,x,m),sc.initNonuniformCatmullRom(h.y,f.y,c.y,u.y,p,x,m),rc.initNonuniformCatmullRom(h.z,f.z,c.z,u.z,p,x,m)}else this.curveType==="catmullrom"&&(nc.initCatmullRom(h.x,f.x,c.x,u.x,this.tension),sc.initCatmullRom(h.y,f.y,c.y,u.y,this.tension),rc.initCatmullRom(h.z,f.z,c.z,u.z,this.tension));return i.set(nc.calc(l),sc.calc(l),rc.calc(l)),i}copy(t){super.copy(t),this.points=[];for(let e=0,i=t.points.length;e<i;e++){let s=t.points[e];this.points.push(s.clone())}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,i=this.points.length;e<i;e++){let s=this.points[e];t.points.push(s.toArray())}return t.closed=this.closed,t.curveType=this.curveType,t.tension=this.tension,t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,i=t.points.length;e<i;e++){let s=t.points[e];this.points.push(new z().fromArray(s))}return this.closed=t.closed,this.curveType=t.curveType,this.tension=t.tension,this}};function pd(n,t,e,i,s){let r=(i-t)*.5,a=(s-e)*.5,o=n*n,l=n*o;return(2*e-2*i+r+a)*l+(-3*e+3*i-2*r-a)*o+r*n+e}function vm(n,t){let e=1-n;return e*e*t}function Mm(n,t){return 2*(1-n)*n*t}function bm(n,t){return n*n*t}function Lr(n,t,e,i){return vm(n,t)+Mm(n,e)+bm(n,i)}function Sm(n,t){let e=1-n;return e*e*e*t}function Tm(n,t){let e=1-n;return 3*e*e*n*t}function wm(n,t){return 3*(1-n)*n*n*t}function Am(n,t){return n*n*n*t}function zr(n,t,e,i,s){return Sm(n,t)+Tm(n,e)+wm(n,i)+Am(n,s)}var $r=class extends Mi{constructor(t=new ht,e=new ht,i=new ht,s=new ht){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=t,this.v1=e,this.v2=i,this.v3=s}getPoint(t,e=new ht){let i=e,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return i.set(zr(t,s.x,r.x,a.x,o.x),zr(t,s.y,r.y,a.y,o.y)),i}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},Do=class extends Mi{constructor(t=new z,e=new z,i=new z,s=new z){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=t,this.v1=e,this.v2=i,this.v3=s}getPoint(t,e=new z){let i=e,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return i.set(zr(t,s.x,r.x,a.x,o.x),zr(t,s.y,r.y,a.y,o.y),zr(t,s.z,r.z,a.z,o.z)),i}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this.v3.copy(t.v3),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t.v3=this.v3.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this.v3.fromArray(t.v3),this}},Zr=class extends Mi{constructor(t=new ht,e=new ht){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=t,this.v2=e}getPoint(t,e=new ht){let i=e;return t===1?i.copy(this.v2):(i.copy(this.v2).sub(this.v1),i.multiplyScalar(t).add(this.v1)),i}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new ht){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},No=class extends Mi{constructor(t=new z,e=new z){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=t,this.v2=e}getPoint(t,e=new z){let i=e;return t===1?i.copy(this.v2):(i.copy(this.v2).sub(this.v1),i.multiplyScalar(t).add(this.v1)),i}getPointAt(t,e){return this.getPoint(t,e)}getTangent(t,e=new z){return e.subVectors(this.v2,this.v1).normalize()}getTangentAt(t,e){return this.getTangent(t,e)}copy(t){return super.copy(t),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Jr=class extends Mi{constructor(t=new ht,e=new ht,i=new ht){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=t,this.v1=e,this.v2=i}getPoint(t,e=new ht){let i=e,s=this.v0,r=this.v1,a=this.v2;return i.set(Lr(t,s.x,r.x,a.x),Lr(t,s.y,r.y,a.y)),i}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},Uo=class extends Mi{constructor(t=new z,e=new z,i=new z){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=t,this.v1=e,this.v2=i}getPoint(t,e=new z){let i=e,s=this.v0,r=this.v1,a=this.v2;return i.set(Lr(t,s.x,r.x,a.x),Lr(t,s.y,r.y,a.y),Lr(t,s.z,r.z,a.z)),i}copy(t){return super.copy(t),this.v0.copy(t.v0),this.v1.copy(t.v1),this.v2.copy(t.v2),this}toJSON(){let t=super.toJSON();return t.v0=this.v0.toArray(),t.v1=this.v1.toArray(),t.v2=this.v2.toArray(),t}fromJSON(t){return super.fromJSON(t),this.v0.fromArray(t.v0),this.v1.fromArray(t.v1),this.v2.fromArray(t.v2),this}},jr=class extends Mi{constructor(t=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=t}getPoint(t,e=new ht){let i=e,s=this.points,r=(s.length-1)*t,a=Math.floor(r),o=r-a,l=s[a===0?a:a-1],h=s[a],u=s[a>s.length-2?s.length-1:a+1],f=s[a>s.length-3?s.length-1:a+2];return i.set(pd(o,l.x,h.x,u.x,f.x),pd(o,l.y,h.y,u.y,f.y)),i}copy(t){super.copy(t),this.points=[];for(let e=0,i=t.points.length;e<i;e++){let s=t.points[e];this.points.push(s.clone())}return this}toJSON(){let t=super.toJSON();t.points=[];for(let e=0,i=this.points.length;e<i;e++){let s=this.points[e];t.points.push(s.toArray())}return t}fromJSON(t){super.fromJSON(t),this.points=[];for(let e=0,i=t.points.length;e<i;e++){let s=t.points[e];this.points.push(new ht().fromArray(s))}return this}},cc=Object.freeze({__proto__:null,ArcCurve:Lo,CatmullRomCurve3:zo,CubicBezierCurve:$r,CubicBezierCurve3:Do,EllipseCurve:$s,LineCurve:Zr,LineCurve3:No,QuadraticBezierCurve:Jr,QuadraticBezierCurve3:Uo,SplineCurve:jr}),Fo=class extends Mi{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(t){this.curves.push(t)}closePath(){let t=this.curves[0].getPoint(0),e=this.curves[this.curves.length-1].getPoint(1);if(!t.equals(e)){let i=t.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new cc[i](e,t))}return this}getPoint(t,e){let i=t*this.getLength(),s=this.getCurveLengths(),r=0;for(;r<s.length;){if(s[r]>=i){let a=s[r]-i,o=this.curves[r],l=o.getLength(),h=l===0?0:1-a/l;return o.getPointAt(h,e)}r++}return null}getLength(){let t=this.getCurveLengths();return t[t.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let t=[],e=0;for(let i=0,s=this.curves.length;i<s;i++)e+=this.curves[i].getLength(),t.push(e);return this.cacheLengths=t,t}getSpacedPoints(t=40){let e=[];for(let i=0;i<=t;i++)e.push(this.getPoint(i/t));return this.autoClose&&e.push(e[0]),e}getPoints(t=12){let e=[],i;for(let s=0,r=this.curves;s<r.length;s++){let a=r[s],o=a.isEllipseCurve?t*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?t*a.points.length:t,l=a.getPoints(o);for(let h=0;h<l.length;h++){let u=l[h];i&&i.equals(u)||(e.push(u),i=u)}}return this.autoClose&&e.length>1&&!e[e.length-1].equals(e[0])&&e.push(e[0]),e}copy(t){super.copy(t),this.curves=[];for(let e=0,i=t.curves.length;e<i;e++){let s=t.curves[e];this.curves.push(s.clone())}return this.autoClose=t.autoClose,this.cacheLengths=null,this}toJSON(){let t=super.toJSON();t.autoClose=this.autoClose,t.curves=[];for(let e=0,i=this.curves.length;e<i;e++){let s=this.curves[e];t.curves.push(s.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.autoClose=t.autoClose,this.curves=[];for(let e=0,i=t.curves.length;e<i;e++){let s=t.curves[e];this.curves.push(new cc[s.type]().fromJSON(s))}return this.cacheLengths=null,this}},Qr=class extends Fo{constructor(t){super(),this.type="Path",this.currentPoint=new ht,t&&this.setFromPoints(t)}setFromPoints(t){this.moveTo(t[0].x,t[0].y);for(let e=1,i=t.length;e<i;e++)this.lineTo(t[e].x,t[e].y);return this}moveTo(t,e){return this.currentPoint.set(t,e),this}lineTo(t,e){let i=new Zr(this.currentPoint.clone(),new ht(t,e));return this.curves.push(i),this.currentPoint.set(t,e),this}quadraticCurveTo(t,e,i,s){let r=new Jr(this.currentPoint.clone(),new ht(t,e),new ht(i,s));return this.curves.push(r),this.currentPoint.set(i,s),this}bezierCurveTo(t,e,i,s,r,a){let o=new $r(this.currentPoint.clone(),new ht(t,e),new ht(i,s),new ht(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(t){let e=[this.currentPoint.clone()].concat(t),i=new jr(e);return this.curves.push(i),this.currentPoint.copy(t[t.length-1]),this}arc(t,e,i,s,r,a){let o=this.currentPoint.x,l=this.currentPoint.y;return this.absarc(t+o,e+l,i,s,r,a),this}absarc(t,e,i,s,r,a){return this.absellipse(t,e,i,i,s,r,a),this}ellipse(t,e,i,s,r,a,o,l){let h=this.currentPoint.x,u=this.currentPoint.y;return this.absellipse(t+h,e+u,i,s,r,a,o,l),this}absellipse(t,e,i,s,r,a,o,l){let h=new $s(t,e,i,s,r,a,o,l);if(this.curves.length>0){let f=h.getPoint(0);f.equals(this.currentPoint)||this.lineTo(f.x,f.y)}this.curves.push(h);let u=h.getPoint(1);return this.currentPoint.copy(u),this}copy(t){return super.copy(t),this.currentPoint.copy(t.currentPoint),this}toJSON(){let t=super.toJSON();return t.currentPoint=this.currentPoint.toArray(),t}fromJSON(t){return super.fromJSON(t),this.currentPoint.fromArray(t.currentPoint),this}},ds=class extends Qr{constructor(t){super(t),this.uuid=ar(),this.type="Shape",this.holes=[]}getPointsHoles(t){let e=[];for(let i=0,s=this.holes.length;i<s;i++)e[i]=this.holes[i].getPoints(t);return e}extractPoints(t){return{shape:this.getPoints(t),holes:this.getPointsHoles(t)}}copy(t){super.copy(t),this.holes=[];for(let e=0,i=t.holes.length;e<i;e++){let s=t.holes[e];this.holes.push(s.clone())}return this}toJSON(){let t=super.toJSON();t.uuid=this.uuid,t.holes=[];for(let e=0,i=this.holes.length;e<i;e++){let s=this.holes[e];t.holes.push(s.toJSON())}return t}fromJSON(t){super.fromJSON(t),this.uuid=t.uuid,this.holes=[];for(let e=0,i=t.holes.length;e<i;e++){let s=t.holes[e];this.holes.push(new Qr().fromJSON(s))}return this}};function Em(n,t,e=2){let i=t&&t.length,s=i?t[0]*e:n.length,r=of(n,0,s,e,!0),a=[];if(!r||r.next===r.prev)return a;let o,l,h;if(i&&(r=Pm(n,t,r,e)),n.length>80*e){o=n[0],l=n[1];let u=o,f=l;for(let c=e;c<s;c+=e){let d=n[c],p=n[c+1];d<o&&(o=d),p<l&&(l=p),d>u&&(u=d),p>f&&(f=p)}h=Math.max(u-o,f-l),h=h!==0?32767/h:0}return ta(r,a,e,o,l,h,0),a}function of(n,t,e,i,s){let r;if(s===Hm(n,t,e,i)>0)for(let a=t;a<e;a+=i)r=md(a/i|0,n[a],n[a+1],r);else for(let a=e-i;a>=t;a-=i)r=md(a/i|0,n[a],n[a+1],r);return r&&Zs(r,r.next)&&(ia(r),r=r.next),r}function fs(n,t){if(!n)return n;t||(t=n);let e=n,i;do if(i=!1,!e.steiner&&(Zs(e,e.next)||Ie(e.prev,e,e.next)===0)){if(ia(e),e=t=e.prev,e===e.next)break;i=!0}else e=e.next;while(i||e!==t);return t}function ta(n,t,e,i,s,r,a){if(!n)return;!a&&r&&Um(n,i,s,r);let o=n;for(;n.prev!==n.next;){let l=n.prev,h=n.next;if(r?Rm(n,i,s,r):km(n)){t.push(l.i,n.i,h.i),ia(n),n=h.next,o=h.next;continue}if(n=h,n===o){a?a===1?(n=Cm(fs(n),t),ta(n,t,e,i,s,r,2)):a===2&&Im(n,t,e,i,s,r):ta(fs(n),t,e,i,s,r,1);break}}}function km(n){let t=n.prev,e=n,i=n.next;if(Ie(t,e,i)>=0)return!1;let s=t.x,r=e.x,a=i.x,o=t.y,l=e.y,h=i.y,u=Math.min(s,r,a),f=Math.min(o,l,h),c=Math.max(s,r,a),d=Math.max(o,l,h),p=i.next;for(;p!==t;){if(p.x>=u&&p.x<=c&&p.y>=f&&p.y<=d&&Pr(s,o,r,l,a,h,p.x,p.y)&&Ie(p.prev,p,p.next)>=0)return!1;p=p.next}return!0}function Rm(n,t,e,i){let s=n.prev,r=n,a=n.next;if(Ie(s,r,a)>=0)return!1;let o=s.x,l=r.x,h=a.x,u=s.y,f=r.y,c=a.y,d=Math.min(o,l,h),p=Math.min(u,f,c),x=Math.max(o,l,h),m=Math.max(u,f,c),g=uc(d,p,t,e,i),_=uc(x,m,t,e,i),b=n.prevZ,v=n.nextZ;for(;b&&b.z>=g&&v&&v.z<=_;){if(b.x>=d&&b.x<=x&&b.y>=p&&b.y<=m&&b!==s&&b!==a&&Pr(o,u,l,f,h,c,b.x,b.y)&&Ie(b.prev,b,b.next)>=0||(b=b.prevZ,v.x>=d&&v.x<=x&&v.y>=p&&v.y<=m&&v!==s&&v!==a&&Pr(o,u,l,f,h,c,v.x,v.y)&&Ie(v.prev,v,v.next)>=0))return!1;v=v.nextZ}for(;b&&b.z>=g;){if(b.x>=d&&b.x<=x&&b.y>=p&&b.y<=m&&b!==s&&b!==a&&Pr(o,u,l,f,h,c,b.x,b.y)&&Ie(b.prev,b,b.next)>=0)return!1;b=b.prevZ}for(;v&&v.z<=_;){if(v.x>=d&&v.x<=x&&v.y>=p&&v.y<=m&&v!==s&&v!==a&&Pr(o,u,l,f,h,c,v.x,v.y)&&Ie(v.prev,v,v.next)>=0)return!1;v=v.nextZ}return!0}function Cm(n,t){let e=n;do{let i=e.prev,s=e.next.next;!Zs(i,s)&&hf(i,e,e.next,s)&&ea(i,s)&&ea(s,i)&&(t.push(i.i,e.i,s.i),ia(e),ia(e.next),e=n=s),e=e.next}while(e!==n);return fs(e)}function Im(n,t,e,i,s,r){let a=n;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&Bm(a,o)){let l=cf(a,o);a=fs(a,a.next),l=fs(l,l.next),ta(a,t,e,i,s,r,0),ta(l,t,e,i,s,r,0);return}o=o.next}a=a.next}while(a!==n)}function Pm(n,t,e,i){let s=[];for(let r=0,a=t.length;r<a;r++){let o=t[r]*i,l=r<a-1?t[r+1]*i:n.length,h=of(n,o,l,i,!1);h===h.next&&(h.steiner=!0),s.push(Om(h))}s.sort(Lm);for(let r=0;r<s.length;r++)e=zm(s[r],e);return e}function Lm(n,t){let e=n.x-t.x;if(e===0&&(e=n.y-t.y,e===0)){let i=(n.next.y-n.y)/(n.next.x-n.x),s=(t.next.y-t.y)/(t.next.x-t.x);e=i-s}return e}function zm(n,t){let e=Dm(n,t);if(!e)return t;let i=cf(e,n);return fs(i,i.next),fs(e,e.next)}function Dm(n,t){let e=t,i=n.x,s=n.y,r=-1/0,a;if(Zs(n,e))return e;do{if(Zs(n,e.next))return e.next;if(s<=e.y&&s>=e.next.y&&e.next.y!==e.y){let f=e.x+(s-e.y)*(e.next.x-e.x)/(e.next.y-e.y);if(f<=i&&f>r&&(r=f,a=e.x<e.next.x?e:e.next,f===i))return a}e=e.next}while(e!==t);if(!a)return null;let o=a,l=a.x,h=a.y,u=1/0;e=a;do{if(i>=e.x&&e.x>=l&&i!==e.x&&lf(s<h?i:r,s,l,h,s<h?r:i,s,e.x,e.y)){let f=Math.abs(s-e.y)/(i-e.x);ea(e,n)&&(f<u||f===u&&(e.x>a.x||e.x===a.x&&Nm(a,e)))&&(a=e,u=f)}e=e.next}while(e!==o);return a}function Nm(n,t){return Ie(n.prev,n,t.prev)<0&&Ie(t.next,n,n.next)<0}function Um(n,t,e,i){let s=n;do s.z===0&&(s.z=uc(s.x,s.y,t,e,i)),s.prevZ=s.prev,s.nextZ=s.next,s=s.next;while(s!==n);s.prevZ.nextZ=null,s.prevZ=null,Fm(s)}function Fm(n){let t,e=1;do{let i=n,s;n=null;let r=null;for(t=0;i;){t++;let a=i,o=0;for(let h=0;h<e&&(o++,a=a.nextZ,!!a);h++);let l=e;for(;o>0||l>0&&a;)o!==0&&(l===0||!a||i.z<=a.z)?(s=i,i=i.nextZ,o--):(s=a,a=a.nextZ,l--),r?r.nextZ=s:n=s,s.prevZ=r,r=s;i=a}r.nextZ=null,e*=2}while(t>1);return n}function uc(n,t,e,i,s){return n=(n-e)*s|0,t=(t-i)*s|0,n=(n|n<<8)&16711935,n=(n|n<<4)&252645135,n=(n|n<<2)&858993459,n=(n|n<<1)&1431655765,t=(t|t<<8)&16711935,t=(t|t<<4)&252645135,t=(t|t<<2)&858993459,t=(t|t<<1)&1431655765,n|t<<1}function Om(n){let t=n,e=n;do(t.x<e.x||t.x===e.x&&t.y<e.y)&&(e=t),t=t.next;while(t!==n);return e}function lf(n,t,e,i,s,r,a,o){return(s-a)*(t-o)>=(n-a)*(r-o)&&(n-a)*(i-o)>=(e-a)*(t-o)&&(e-a)*(r-o)>=(s-a)*(i-o)}function Pr(n,t,e,i,s,r,a,o){return!(n===a&&t===o)&&lf(n,t,e,i,s,r,a,o)}function Bm(n,t){return n.next.i!==t.i&&n.prev.i!==t.i&&!Gm(n,t)&&(ea(n,t)&&ea(t,n)&&Vm(n,t)&&(Ie(n.prev,n,t.prev)||Ie(n,t.prev,t))||Zs(n,t)&&Ie(n.prev,n,n.next)>0&&Ie(t.prev,t,t.next)>0)}function Ie(n,t,e){return(t.y-n.y)*(e.x-t.x)-(t.x-n.x)*(e.y-t.y)}function Zs(n,t){return n.x===t.x&&n.y===t.y}function hf(n,t,e,i){let s=ho(Ie(n,t,e)),r=ho(Ie(n,t,i)),a=ho(Ie(e,i,n)),o=ho(Ie(e,i,t));return!!(s!==r&&a!==o||s===0&&lo(n,e,t)||r===0&&lo(n,i,t)||a===0&&lo(e,n,i)||o===0&&lo(e,t,i))}function lo(n,t,e){return t.x<=Math.max(n.x,e.x)&&t.x>=Math.min(n.x,e.x)&&t.y<=Math.max(n.y,e.y)&&t.y>=Math.min(n.y,e.y)}function ho(n){return n>0?1:n<0?-1:0}function Gm(n,t){let e=n;do{if(e.i!==n.i&&e.next.i!==n.i&&e.i!==t.i&&e.next.i!==t.i&&hf(e,e.next,n,t))return!0;e=e.next}while(e!==n);return!1}function ea(n,t){return Ie(n.prev,n,n.next)<0?Ie(n,t,n.next)>=0&&Ie(n,n.prev,t)>=0:Ie(n,t,n.prev)<0||Ie(n,n.next,t)<0}function Vm(n,t){let e=n,i=!1,s=(n.x+t.x)/2,r=(n.y+t.y)/2;do e.y>r!=e.next.y>r&&e.next.y!==e.y&&s<(e.next.x-e.x)*(r-e.y)/(e.next.y-e.y)+e.x&&(i=!i),e=e.next;while(e!==n);return i}function cf(n,t){let e=dc(n.i,n.x,n.y),i=dc(t.i,t.x,t.y),s=n.next,r=t.prev;return n.next=t,t.prev=n,e.next=s,s.prev=e,i.next=e,e.prev=i,r.next=i,i.prev=r,i}function md(n,t,e,i){let s=dc(n,t,e);return i?(s.next=i.next,s.prev=i,i.next.prev=s,i.next=s):(s.prev=s,s.next=s),s}function ia(n){n.next.prev=n.prev,n.prev.next=n.next,n.prevZ&&(n.prevZ.nextZ=n.nextZ),n.nextZ&&(n.nextZ.prevZ=n.prevZ)}function dc(n,t,e){return{i:n,x:t,y:e,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function Hm(n,t,e,i){let s=0;for(let r=t,a=e-i;r<e;r+=i)s+=(n[a]-n[r])*(n[r+1]+n[a+1]),a=r;return s}var fc=class{static triangulate(t,e,i=2){return Em(t,e,i)}},ls=class n{static area(t){let e=t.length,i=0;for(let s=e-1,r=0;r<e;s=r++)i+=t[s].x*t[r].y-t[r].x*t[s].y;return i*.5}static isClockWise(t){return n.area(t)<0}static triangulateShape(t,e){let i=[],s=[],r=[];gd(t),yd(i,t);let a=t.length;e.forEach(gd);for(let l=0;l<e.length;l++)s.push(a),a+=e[l].length,yd(i,e[l]);let o=fc.triangulate(i,s);for(let l=0;l<o.length;l+=3)r.push(o.slice(l,l+3));return r}};function gd(n){let t=n.length;t>2&&n[t-1].equals(n[0])&&n.pop()}function yd(n,t){for(let e=0;e<t.length;e++)n.push(t[e].x),n.push(t[e].y)}var Js=class n extends Xe{constructor(t=new ds([new ht(.5,.5),new ht(-.5,.5),new ht(-.5,-.5),new ht(.5,-.5)]),e={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:t,options:e},t=Array.isArray(t)?t:[t];let i=this,s=[],r=[];for(let o=0,l=t.length;o<l;o++){let h=t[o];a(h)}this.setAttribute("position",new pe(s,3)),this.setAttribute("uv",new pe(r,2)),this.computeVertexNormals();function a(o){let l=[],h=e.curveSegments!==void 0?e.curveSegments:12,u=e.steps!==void 0?e.steps:1,f=e.depth!==void 0?e.depth:1,c=e.bevelEnabled!==void 0?e.bevelEnabled:!0,d=e.bevelThickness!==void 0?e.bevelThickness:.2,p=e.bevelSize!==void 0?e.bevelSize:d-.1,x=e.bevelOffset!==void 0?e.bevelOffset:0,m=e.bevelSegments!==void 0?e.bevelSegments:3,g=e.extrudePath,_=e.UVGenerator!==void 0?e.UVGenerator:Wm,b,v=!1,A,M,y,T;if(g){b=g.getSpacedPoints(u),v=!0,c=!1;let tt=g.isCatmullRomCurve3?g.closed:!1;A=g.computeFrenetFrames(u,tt),M=new z,y=new z,T=new z}c||(m=0,d=0,p=0,x=0);let I=o.extractPoints(h),k=I.shape,D=I.holes;!ls.isClockWise(k)&&(k=k.reverse());for(let tt=0,ct=D.length;tt<ct;tt++){let ot=D[tt];ls.isClockWise(ot)&&(D[tt]=ot.reverse())}function L(tt){let ot=10000000000000001e-36,kt=tt[0];for(let _t=1;_t<=tt.length;_t++){let $t=_t%tt.length,Nt=tt[$t],se=Nt.x-kt.x,le=Nt.y-kt.y,me=se*se+le*le,O=Math.max(Math.abs(Nt.x),Math.abs(Nt.y),Math.abs(kt.x),Math.abs(kt.y)),Ue=ot*O*O;if(me<=Ue){tt.splice($t,1),_t--;continue}kt=Nt}}L(k),D.forEach(L);let N=D.length,V=k;for(let tt=0;tt<N;tt++){let ct=D[tt];k=k.concat(ct)}function B(tt,ct,ot){return ct||Gt("ExtrudeGeometry: vec does not exist"),tt.clone().addScaledVector(ct,ot)}let C=k.length;function W(tt,ct,ot){let kt,_t,$t,Nt=tt.x-ct.x,se=tt.y-ct.y,le=ot.x-tt.x,me=ot.y-tt.y,O=Nt*Nt+se*se,Ue=Nt*me-se*le;if(Math.abs(Ue)>Number.EPSILON){let re=Math.sqrt(O),Me=Math.sqrt(le*le+me*me),dt=ct.x-se/re,ze=ct.y+Nt/re,Bt=ot.x-me/Me,Yt=ot.y+le/Me,E=((Bt-dt)*me-(Yt-ze)*le)/(Nt*me-se*le);kt=dt+Nt*E-tt.x,_t=ze+se*E-tt.y;let S=kt*kt+_t*_t;if(S<=2)return new ht(kt,_t);$t=Math.sqrt(S/2)}else{let re=!1;Nt>Number.EPSILON?le>Number.EPSILON&&(re=!0):Nt<-Number.EPSILON?le<-Number.EPSILON&&(re=!0):Math.sign(se)===Math.sign(me)&&(re=!0),re?(kt=-se,_t=Nt,$t=Math.sqrt(O)):(kt=Nt,_t=se,$t=Math.sqrt(O/2))}return new ht(kt/$t,_t/$t)}let H=[];for(let tt=0,ct=V.length,ot=ct-1,kt=tt+1;tt<ct;tt++,ot++,kt++)ot===ct&&(ot=0),kt===ct&&(kt=0),H[tt]=W(V[tt],V[ot],V[kt]);let Z=[],it,at=H.concat();for(let tt=0,ct=N;tt<ct;tt++){let ot=D[tt];it=[];for(let kt=0,_t=ot.length,$t=_t-1,Nt=kt+1;kt<_t;kt++,$t++,Nt++)$t===_t&&($t=0),Nt===_t&&(Nt=0),it[kt]=W(ot[kt],ot[$t],ot[Nt]);Z.push(it),at=at.concat(it)}let Rt;if(m===0)Rt=ls.triangulateShape(V,D);else{let tt=[],ct=[];for(let ot=0;ot<m;ot++){let kt=ot/m,_t=d*Math.cos(kt*Math.PI/2),$t=p*Math.sin(kt*Math.PI/2)+x;for(let Nt=0,se=V.length;Nt<se;Nt++){let le=B(V[Nt],H[Nt],$t);Ut(le.x,le.y,-_t),kt===0&&tt.push(le)}for(let Nt=0,se=N;Nt<se;Nt++){let le=D[Nt];it=Z[Nt];let me=[];for(let O=0,Ue=le.length;O<Ue;O++){let re=B(le[O],it[O],$t);Ut(re.x,re.y,-_t),kt===0&&me.push(re)}kt===0&&ct.push(me)}}Rt=ls.triangulateShape(tt,ct)}let K=Rt.length,ut=p+x;for(let tt=0;tt<C;tt++){let ct=c?B(k[tt],at[tt],ut):k[tt];v?(y.copy(A.normals[0]).multiplyScalar(ct.x),M.copy(A.binormals[0]).multiplyScalar(ct.y),T.copy(b[0]).add(y).add(M),Ut(T.x,T.y,T.z)):Ut(ct.x,ct.y,0)}for(let tt=1;tt<=u;tt++)for(let ct=0;ct<C;ct++){let ot=c?B(k[ct],at[ct],ut):k[ct];v?(y.copy(A.normals[tt]).multiplyScalar(ot.x),M.copy(A.binormals[tt]).multiplyScalar(ot.y),T.copy(b[tt]).add(y).add(M),Ut(T.x,T.y,T.z)):Ut(ot.x,ot.y,f/u*tt)}for(let tt=m-1;tt>=0;tt--){let ct=tt/m,ot=d*Math.cos(ct*Math.PI/2),kt=p*Math.sin(ct*Math.PI/2)+x;for(let _t=0,$t=V.length;_t<$t;_t++){let Nt=B(V[_t],H[_t],kt);Ut(Nt.x,Nt.y,f+ot)}for(let _t=0,$t=D.length;_t<$t;_t++){let Nt=D[_t];it=Z[_t];for(let se=0,le=Nt.length;se<le;se++){let me=B(Nt[se],it[se],kt);v?Ut(me.x,me.y+b[u-1].y,b[u-1].x+ot):Ut(me.x,me.y,f+ot)}}}St(),Lt();function St(){let tt=s.length/3;if(c){let ct=0,ot=C*ct;for(let kt=0;kt<K;kt++){let _t=Rt[kt];xe(_t[2]+ot,_t[1]+ot,_t[0]+ot)}ct=u+m*2,ot=C*ct;for(let kt=0;kt<K;kt++){let _t=Rt[kt];xe(_t[0]+ot,_t[1]+ot,_t[2]+ot)}}else{for(let ct=0;ct<K;ct++){let ot=Rt[ct];xe(ot[2],ot[1],ot[0])}for(let ct=0;ct<K;ct++){let ot=Rt[ct];xe(ot[0]+C*u,ot[1]+C*u,ot[2]+C*u)}}i.addGroup(tt,s.length/3-tt,0)}function Lt(){let tt=s.length/3,ct=0;mt(V,ct),ct+=V.length;for(let ot=0,kt=D.length;ot<kt;ot++){let _t=D[ot];mt(_t,ct),ct+=_t.length}i.addGroup(tt,s.length/3-tt,1)}function mt(tt,ct){let ot=tt.length;for(;--ot>=0;){let kt=ot,_t=ot-1;_t<0&&(_t=tt.length-1);for(let $t=0,Nt=u+m*2;$t<Nt;$t++){let se=C*$t,le=C*($t+1),me=ct+kt+se,O=ct+_t+se,Ue=ct+_t+le,re=ct+kt+le;Ft(me,O,Ue,re)}}}function Ut(tt,ct,ot){l.push(tt),l.push(ct),l.push(ot)}function xe(tt,ct,ot){Vt(tt),Vt(ct),Vt(ot);let kt=s.length/3,_t=_.generateTopUV(i,s,kt-3,kt-2,kt-1);ne(_t[0]),ne(_t[1]),ne(_t[2])}function Ft(tt,ct,ot,kt){Vt(tt),Vt(ct),Vt(kt),Vt(ct),Vt(ot),Vt(kt);let _t=s.length/3,$t=_.generateSideWallUV(i,s,_t-6,_t-3,_t-2,_t-1);ne($t[0]),ne($t[1]),ne($t[3]),ne($t[1]),ne($t[2]),ne($t[3])}function Vt(tt){s.push(l[tt*3+0]),s.push(l[tt*3+1]),s.push(l[tt*3+2])}function ne(tt){r.push(tt.x),r.push(tt.y)}}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}toJSON(){let t=super.toJSON(),e=this.parameters.shapes,i=this.parameters.options;return Xm(e,i,t)}static fromJSON(t,e){let i=[];for(let r=0,a=t.shapes.length;r<a;r++){let o=e[t.shapes[r]];i.push(o)}let s=t.options.extrudePath;return s!==void 0&&(t.options.extrudePath=new cc[s.type]().fromJSON(s)),new n(i,t.options)}},Wm={generateTopUV:function(n,t,e,i,s){let r=t[e*3],a=t[e*3+1],o=t[i*3],l=t[i*3+1],h=t[s*3],u=t[s*3+1];return[new ht(r,a),new ht(o,l),new ht(h,u)]},generateSideWallUV:function(n,t,e,i,s,r){let a=t[e*3],o=t[e*3+1],l=t[e*3+2],h=t[i*3],u=t[i*3+1],f=t[i*3+2],c=t[s*3],d=t[s*3+1],p=t[s*3+2],x=t[r*3],m=t[r*3+1],g=t[r*3+2];return Math.abs(o-u)<Math.abs(a-h)?[new ht(a,1-l),new ht(h,1-f),new ht(c,1-p),new ht(x,1-g)]:[new ht(o,1-l),new ht(u,1-f),new ht(d,1-p),new ht(m,1-g)]}};function Xm(n,t,e){if(e.shapes=[],Array.isArray(n))for(let i=0,s=n.length;i<s;i++){let r=n[i];e.shapes.push(r.uuid)}else e.shapes.push(n.uuid);return e.options=Object.assign({},t),t.extrudePath!==void 0&&(e.options.extrudePath=t.extrudePath.toJSON()),e}var na=class n extends Xe{constructor(t=[new ht(0,-.5),new ht(.5,0),new ht(0,.5)],e=12,i=0,s=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:t,segments:e,phiStart:i,phiLength:s},e=Math.floor(e),s=te(s,0,Math.PI*2);let r=[],a=[],o=[],l=[],h=[],u=1/e,f=new z,c=new ht,d=new z,p=new z,x=new z,m=0,g=0;for(let _=0;_<=t.length-1;_++)switch(_){case 0:m=t[_+1].x-t[_].x,g=t[_+1].y-t[_].y,d.x=g*1,d.y=-m,d.z=g*0,x.copy(d),d.normalize(),l.push(d.x,d.y,d.z);break;case t.length-1:x.normalize(),l.push(x.x,x.y,x.z);break;default:m=t[_+1].x-t[_].x,g=t[_+1].y-t[_].y,d.x=g*1,d.y=-m,d.z=g*0,p.copy(d),d.x+=x.x,d.y+=x.y,d.z+=x.z,d.normalize(),l.push(d.x,d.y,d.z),x.copy(p)}for(let _=0;_<=e;_++){let b=i+_*u*s,v=Math.sin(b),A=Math.cos(b);for(let M=0;M<=t.length-1;M++){f.x=t[M].x*v,f.y=t[M].y,f.z=t[M].x*A,a.push(f.x,f.y,f.z),c.x=_/e,c.y=M/(t.length-1),o.push(c.x,c.y);let y=l[3*M+0]*v,T=l[3*M+1],I=l[3*M+0]*A;h.push(y,T,I)}}for(let _=0;_<e;_++)for(let b=0;b<t.length-1;b++){let v=b+_*t.length,A=v,M=v+t.length,y=v+t.length+1,T=v+1;r.push(A,M,T),r.push(y,T,M)}this.setIndex(r),this.setAttribute("position",new pe(a,3)),this.setAttribute("uv",new pe(o,2)),this.setAttribute("normal",new pe(h,3))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new n(t.points,t.segments,t.phiStart,t.phiLength)}};var an=class n extends Xe{constructor(t=1,e=1,i=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:i,heightSegments:s};let r=t/2,a=e/2,o=Math.floor(i),l=Math.floor(s),h=o+1,u=l+1,f=t/o,c=e/l,d=[],p=[],x=[],m=[];for(let g=0;g<u;g++){let _=g*c-a;for(let b=0;b<h;b++){let v=b*f-r;p.push(v,-_,0),x.push(0,0,1),m.push(b/o),m.push(1-g/l)}}for(let g=0;g<l;g++)for(let _=0;_<o;_++){let b=_+h*g,v=_+h*(g+1),A=_+1+h*(g+1),M=_+1+h*g;d.push(b,v,M),d.push(v,A,M)}this.setIndex(d),this.setAttribute("position",new pe(p,3)),this.setAttribute("normal",new pe(x,3)),this.setAttribute("uv",new pe(m,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new n(t.width,t.height,t.widthSegments,t.heightSegments)}};var vn=class n extends Xe{constructor(t=1,e=32,i=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:i,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},e=Math.max(3,Math.floor(e)),i=Math.max(2,Math.floor(i));let l=Math.min(a+o,Math.PI),h=0,u=[],f=new z,c=new z,d=[],p=[],x=[],m=[];for(let g=0;g<=i;g++){let _=[],b=g/i,v=a+b*o,A=t*Math.cos(v),M=Math.sqrt(t*t-A*A),y=0;g===0&&a===0?y=.5/e:g===i&&l===Math.PI&&(y=-.5/e);for(let T=0;T<=e;T++){let I=T/e,k=s+I*r;f.x=-M*Math.cos(k),f.y=A,f.z=M*Math.sin(k),p.push(f.x,f.y,f.z),c.copy(f).normalize(),x.push(c.x,c.y,c.z),m.push(I+y,1-b),_.push(h++)}u.push(_)}for(let g=0;g<i;g++)for(let _=0;_<e;_++){let b=u[g][_+1],v=u[g][_],A=u[g+1][_],M=u[g+1][_+1];(g!==0||a>0)&&d.push(b,v,M),(g!==i-1||l<Math.PI)&&d.push(v,A,M)}this.setIndex(d),this.setAttribute("position",new pe(p,3)),this.setAttribute("normal",new pe(x,3)),this.setAttribute("uv",new pe(m,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new n(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};var js=class n extends Xe{constructor(t=1,e=.4,i=12,s=48,r=Math.PI*2,a=0,o=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:i,tubularSegments:s,arc:r,thetaStart:a,thetaLength:o},i=Math.floor(i),s=Math.floor(s);let l=[],h=[],u=[],f=[],c=new z,d=new z,p=new z;for(let x=0;x<=i;x++){let m=a+x/i*o;for(let g=0;g<=s;g++){let _=g/s*r;d.x=(t+e*Math.cos(m))*Math.cos(_),d.y=(t+e*Math.cos(m))*Math.sin(_),d.z=e*Math.sin(m),h.push(d.x,d.y,d.z),c.x=t*Math.cos(_),c.y=t*Math.sin(_),p.subVectors(d,c).normalize(),u.push(p.x,p.y,p.z),f.push(g/s),f.push(x/i)}}for(let x=1;x<=i;x++)for(let m=1;m<=s;m++){let g=(s+1)*x+m-1,_=(s+1)*(x-1)+m-1,b=(s+1)*(x-1)+m,v=(s+1)*x+m;l.push(g,_,v),l.push(_,b,v)}this.setIndex(l),this.setAttribute("position",new pe(h,3)),this.setAttribute("normal",new pe(u,3)),this.setAttribute("uv",new pe(f,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new n(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc,t.thetaStart,t.thetaLength)}};function xs(n){let t={};for(let e in n){t[e]={};for(let i in n[e]){let s=n[e][i];if(xd(s))s.isRenderTargetTexture?(Wt("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][i]=null):t[e][i]=s.clone();else if(Array.isArray(s))if(xd(s[0])){let r=[];for(let a=0,o=s.length;a<o;a++)r[a]=s[a].clone();t[e][i]=r}else t[e][i]=s.slice();else t[e][i]=s}}return t}function oi(n){let t={};for(let e=0;e<n.length;e++){let i=xs(n[e]);for(let s in i)t[s]=i[s]}return t}function xd(n){return n&&(n.isColor||n.isMatrix3||n.isMatrix4||n.isVector2||n.isVector3||n.isVector4||n.isTexture||n.isQuaternion)}function qm(n){let t=[];for(let e=0;e<n.length;e++)t.push(n[e].clone());return t}function Xc(n){let t=n.getRenderTarget();return t===null?n.outputColorSpace:t.isXRRenderTarget===!0?t.texture.colorSpace:ce.workingColorSpace}var uf={clone:xs,merge:oi},Ym=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Km=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Ge=class extends hs{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=Ym,this.fragmentShader=Km,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=xs(t.uniforms),this.uniformsGroups=qm(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.linewidth=t.linewidth,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this.defaultAttributeValues=Object.assign({},t.defaultAttributeValues),this.index0AttributeName=t.index0AttributeName,this.uniformsNeedUpdate=t.uniformsNeedUpdate,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?e.uniforms[s]={type:"t",value:a.toJSON(t).uuid}:a&&a.isColor?e.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?e.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?e.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?e.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?e.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?e.uniforms[s]={type:"m4",value:a.toArray()}:e.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let i={};for(let s in this.extensions)this.extensions[s]===!0&&(i[s]=!0);return Object.keys(i).length>0&&(e.extensions=i),e}fromJSON(t,e){if(super.fromJSON(t,e),t.uniforms!==void 0)for(let i in t.uniforms){let s=t.uniforms[i];switch(this.uniforms[i]={},s.type){case"t":this.uniforms[i].value=e[s.value]||null;break;case"c":this.uniforms[i].value=new de().setHex(s.value);break;case"v2":this.uniforms[i].value=new ht().fromArray(s.value);break;case"v3":this.uniforms[i].value=new z().fromArray(s.value);break;case"v4":this.uniforms[i].value=new _e().fromArray(s.value);break;case"m3":this.uniforms[i].value=new Kt().fromArray(s.value);break;case"m4":this.uniforms[i].value=new oe().fromArray(s.value);break;default:this.uniforms[i].value=s.value}}if(t.defines!==void 0&&(this.defines=t.defines),t.vertexShader!==void 0&&(this.vertexShader=t.vertexShader),t.fragmentShader!==void 0&&(this.fragmentShader=t.fragmentShader),t.glslVersion!==void 0&&(this.glslVersion=t.glslVersion),t.extensions!==void 0)for(let i in t.extensions)this.extensions[i]=t.extensions[i];return t.lights!==void 0&&(this.lights=t.lights),t.clipping!==void 0&&(this.clipping=t.clipping),this}},Oo=class extends Ge{constructor(t){super(t),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}};var Bo=class extends hs{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=qd,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},Go=class extends hs{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}};function Fs(n,t){return!n||n.constructor===t?n:typeof t.BYTES_PER_ELEMENT=="number"?new t(n):Array.prototype.slice.call(n)}function co(n){return n!==void 0&&n.inTangents!==void 0&&n.outTangents!==void 0}var Gn=class{constructor(t,e,i,s){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new e.constructor(i),this.sampleValues=e,this.valueSize=i,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,i=this._cachedIndex,s=e[i],r=e[i-1];t:{e:{let a;i:{n:if(!(t<s)){for(let o=i+2;;){if(s===void 0){if(t<r)break n;return i=e.length,this._cachedIndex=i,this.copySampleValue_(i-1)}if(i===o)break;if(r=s,s=e[++i],t<s)break e}a=e.length;break i}if(!(t>=r)){let o=e[1];t<o&&(i=2,r=o);for(let l=i-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(i===l)break;if(s=r,r=e[--i-1],t>=r)break e}a=i,i=0;break i}break t}for(;i<a;){let o=i+a>>>1;t<e[o]?a=o:i=o+1}if(s=e[i],r=e[i-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return i=e.length,this._cachedIndex=i,this.copySampleValue_(i-1)}this._cachedIndex=i,this.intervalChanged_(i,r,s)}return this.interpolate_(i,r,t,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,i=this.sampleValues,s=this.valueSize,r=t*s;for(let a=0;a!==s;++a)e[a]=i[r+a];return e}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},Vo=class extends Gn{constructor(t,e,i,s){super(t,e,i,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:oc,endingEnd:oc}}intervalChanged_(t,e,i){let s=this.parameterPositions,r=t-2,a=t+1,o=s[r],l=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case lc:r=t,o=2*e-i;break;case hc:r=s.length-2,o=e+s[r]-s[r+1];break;default:r=t,o=i}if(l===void 0)switch(this.getSettings_().endingEnd){case lc:a=t,l=2*i-e;break;case hc:a=1,l=i+s[1]-s[0];break;default:a=t-1,l=e}let h=(i-e)*.5,u=this.valueSize;this._weightPrev=h/(e-o),this._weightNext=h/(l-i),this._offsetPrev=r*u,this._offsetNext=a*u}interpolate_(t,e,i,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=t*o,h=l-o,u=this._offsetPrev,f=this._offsetNext,c=this._weightPrev,d=this._weightNext,p=(i-e)/(s-e),x=p*p,m=x*p,g=-c*m+2*c*x-c*p,_=(1+c)*m+(-1.5-2*c)*x+(-.5+c)*p+1,b=(-1-d)*m+(1.5+d)*x+.5*p,v=d*m-d*x;for(let A=0;A!==o;++A)r[A]=g*a[u+A]+_*a[h+A]+b*a[l+A]+v*a[f+A];return r}},Ho=class extends Gn{constructor(t,e,i,s){super(t,e,i,s)}interpolate_(t,e,i,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=t*o,h=l-o,u=(i-e)/(s-e),f=1-u;for(let c=0;c!==o;++c)r[c]=a[h+c]*f+a[l+c]*u;return r}},Wo=class extends Gn{constructor(t,e,i,s){super(t,e,i,s)}interpolate_(t){return this.copySampleValue_(t-1)}},Xo=class extends Gn{interpolate_(t,e,i,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=t*o,h=l-o,u=this.inTangents,f=this.outTangents;if(!u||!f){let p=(i-e)/(s-e),x=1-p;for(let m=0;m!==o;++m)r[m]=a[h+m]*x+a[l+m]*p;return r}let c=o*2,d=t-1;for(let p=0;p!==o;++p){let x=a[h+p],m=a[l+p],g=d*c+p*2,_=f[g],b=f[g+1],v=t*c+p*2,A=u[v],M=u[v+1],y=Zm(i,e,_,A,s);r[p]=df(y,x,b,M,m)}return r}};function df(n,t,e,i,s){let r=1-n;return r*r*r*t+3*r*r*n*e+3*r*n*n*i+n*n*n*s}function $m(n,t,e,i,s){let r=1-n;return 3*r*r*(e-t)+6*r*n*(i-e)+3*n*n*(s-i)}function Zm(n,t,e,i,s){let r=(n-t)/(s-t);for(let a=0;a<8;a++){let o=df(r,t,e,i,s)-n;if(Math.abs(o)<1e-10)break;let l=$m(r,t,e,i,s);if(Math.abs(l)<1e-10)break;r=Math.max(0,Math.min(1,r-o/l))}return r}var bi=class{constructor(t,e,i,s){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=Fs(e,this.TimeBufferType),this.values=Fs(i,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,i;if(e.toJSON!==this.toJSON)i=e.toJSON(t);else{i={name:t.name,times:Fs(t.times,Array),values:Fs(t.values,Array)};let s=t.getInterpolation();s!==t.DefaultInterpolation&&(i.interpolation=s),co(t.settings)&&(i.settings={inTangents:Fs(t.settings.inTangents,Array),outTangents:Fs(t.settings.outTangents,Array)})}return i.type=t.ValueTypeName,i}InterpolantFactoryMethodDiscrete(t){return new Wo(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new Ho(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new Vo(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodBezier(t){let e=new Xo(this.times,this.values,this.getValueSize(),t);return this.settings&&(e.inTangents=this.settings.inTangents,e.outTangents=this.settings.outTangents),e}setInterpolation(t){let e;switch(t){case Dr:e=this.InterpolantFactoryMethodDiscrete;break;case Ao:e=this.InterpolantFactoryMethodLinear;break;case mo:e=this.InterpolantFactoryMethodSmooth;break;case ac:e=this.InterpolantFactoryMethodBezier;break}if(e===void 0){let i="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(i);return Wt("KeyframeTrack:",i),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Dr;case this.InterpolantFactoryMethodLinear:return Ao;case this.InterpolantFactoryMethodSmooth:return mo;case this.InterpolantFactoryMethodBezier:return ac}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let i=0,s=e.length;i!==s;++i)e[i]+=t;co(this.settings)&&(_d(this.settings.inTangents,t),_d(this.settings.outTangents,t))}return this}scale(t){if(t!==1){let e=this.times;for(let i=0,s=e.length;i!==s;++i)e[i]*=t;co(this.settings)&&(vd(this.settings.inTangents,t),vd(this.settings.outTangents,t))}return this}trim(t,e){let i=this.times,s=i.length,r=0,a=s-1;for(;r!==s&&i[r]<t;)++r;for(;a!==-1&&i[a]>e;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=i.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(Gt("KeyframeTrack: Invalid value size in track.",this),t=!1);let i=this.times,s=this.values,r=i.length;r===0&&(Gt("KeyframeTrack: Track is empty.",this),t=!1);let a=null;for(let o=0;o!==r;o++){let l=i[o];if(typeof l=="number"&&isNaN(l)){Gt("KeyframeTrack: Time is not a valid number.",this,o,l),t=!1;break}if(a!==null&&a>l){Gt("KeyframeTrack: Out of order keys.",this,o,l,a),t=!1;break}a=l}if(s!==void 0&&Zp(s))for(let o=0,l=s.length;o!==l;++o){let h=s[o];if(isNaN(h)){Gt("KeyframeTrack: Value is not a valid number.",this,o,h),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),i=this.getValueSize(),s=this.getInterpolation()===mo,r=t.length-1,a=1;for(let o=1;o<r;++o){let l=!1,h=t[o],u=t[o+1];if(h!==u&&(o!==1||h!==t[0]))if(s)l=!0;else{let f=o*i,c=f-i,d=f+i;for(let p=0;p!==i;++p){let x=e[f+p];if(x!==e[c+p]||x!==e[d+p]){l=!0;break}}}if(l){if(o!==a){t[a]=t[o];let f=o*i,c=a*i;for(let d=0;d!==i;++d)e[c+d]=e[f+d]}++a}}if(r>0){t[a]=t[r];for(let o=r*i,l=a*i,h=0;h!==i;++h)e[l+h]=e[o+h];++a}return a!==t.length?(this.times=t.slice(0,a),this.values=e.slice(0,a*i)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),i=this.constructor,s=new i(this.name,t,e);return s.createInterpolant=this.createInterpolant,co(this.settings)&&(s.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),s}};function _d(n,t){for(let e=0,i=n.length;e!==i;e+=2)n[e]+=t}function vd(n,t){for(let e=0,i=n.length;e!==i;e+=2)n[e]*=t}bi.prototype.ValueTypeName="";bi.prototype.TimeBufferType=Float32Array;bi.prototype.ValueBufferType=Float32Array;bi.prototype.DefaultInterpolation=Ao;var Vn=class extends bi{constructor(t,e,i){super(t,e,i)}};Vn.prototype.ValueTypeName="bool";Vn.prototype.ValueBufferType=Array;Vn.prototype.DefaultInterpolation=Dr;Vn.prototype.InterpolantFactoryMethodLinear=void 0;Vn.prototype.InterpolantFactoryMethodSmooth=void 0;var qo=class extends bi{constructor(t,e,i,s){super(t,e,i,s)}};qo.prototype.ValueTypeName="color";var Yo=class extends bi{constructor(t,e,i,s){super(t,e,i,s)}};Yo.prototype.ValueTypeName="number";var Ko=class extends Gn{constructor(t,e,i,s){super(t,e,i,s)}interpolate_(t,e,i,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=(i-e)/(s-e),h=t*o;for(let u=h+o;h!==u;h+=4)Be.slerpFlat(r,0,a,h-o,a,h,l);return r}},sa=class extends bi{constructor(t,e,i,s){super(t,e,i,s)}InterpolantFactoryMethodLinear(t){return new Ko(this.times,this.values,this.getValueSize(),t)}};sa.prototype.ValueTypeName="quaternion";sa.prototype.InterpolantFactoryMethodSmooth=void 0;var Hn=class extends bi{constructor(t,e,i){super(t,e,i)}};Hn.prototype.ValueTypeName="string";Hn.prototype.ValueBufferType=Array;Hn.prototype.DefaultInterpolation=Dr;Hn.prototype.InterpolantFactoryMethodLinear=void 0;Hn.prototype.InterpolantFactoryMethodSmooth=void 0;var $o=class extends bi{constructor(t,e,i,s){super(t,e,i,s)}};$o.prototype.ValueTypeName="vector";var yo={enabled:!1,files:{},add:function(n,t){this.enabled!==!1&&(Md(n)||(this.files[n]=t))},get:function(n){if(this.enabled!==!1&&!Md(n))return this.files[n]},remove:function(n){delete this.files[n]},clear:function(){this.files={}}};function Md(n){try{let t=n.slice(n.indexOf(":")+1);return new URL(t).protocol==="blob:"}catch{return!1}}var Zo=class{constructor(t,e,i){let s=this,r=!1,a=0,o=0,l,h=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=i,this._abortController=null,this.itemStart=function(u){o++,r===!1&&s.onStart!==void 0&&s.onStart(u,a,o),r=!0},this.itemEnd=function(u){a++,s.onProgress!==void 0&&s.onProgress(u,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(u){s.onError!==void 0&&s.onError(u)},this.resolveURL=function(u){return u=u.normalize("NFC"),l?l(u):u},this.setURLModifier=function(u){return l=u,this},this.addHandler=function(u,f){return h.push(u,f),this},this.removeHandler=function(u){let f=h.indexOf(u);return f!==-1&&h.splice(f,2),this},this.getHandler=function(u){for(let f=0,c=h.length;f<c;f+=2){let d=h[f],p=h[f+1];if(d.global&&(d.lastIndex=0),d.test(u))return p}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},ff=new Zo,Qs=class{constructor(t){this.manager=t!==void 0?t:ff,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(t,e){let i=this;return new Promise(function(s,r){i.load(t,s,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}setPriority(t){return this.priority=t,this}setCache(t){return this.cache=t,this}abort(){return this}};Qs.DEFAULT_MATERIAL_NAME="__DEFAULT";var Os=new WeakMap,Jo=class extends Qs{constructor(t){super(t)}load(t,e,i,s){this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=this,a=yo.get(`image:${t}`);if(a!==void 0){if(a.complete===!0)r.manager.itemStart(t),setTimeout(function(){e&&e(a),r.manager.itemEnd(t)},0);else{let f=Os.get(a);f===void 0&&(f=[],Os.set(a,f)),f.push({onLoad:e,onError:s})}return a}let o=Ws("img");function l(){u(),e&&e(this);let f=Os.get(this)||[];for(let c=0;c<f.length;c++){let d=f[c];d.onLoad&&d.onLoad(this)}Os.delete(this),r.manager.itemEnd(t)}function h(f){u(),s&&s(f),yo.remove(`image:${t}`);let c=Os.get(this)||[];for(let d=0;d<c.length;d++){let p=c[d];p.onError&&p.onError(f)}Os.delete(this),r.manager.itemError(t),r.manager.itemEnd(t)}function u(){o.removeEventListener("load",l,!1),o.removeEventListener("error",h,!1)}return o.addEventListener("load",l,!1),o.addEventListener("error",h,!1),t.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(o.crossOrigin=this.crossOrigin),yo.add(`image:${t}`,o),r.manager.itemStart(t),o.fetchPriority=this.priority,o.src=t,o}};var ra=class extends Qs{constructor(t){super(t)}load(t,e,i,s){let r=new ai,a=new Jo(this.manager);return a.setPriority(this.priority),a.setCache(this.cache),a.setCrossOrigin(this.crossOrigin),a.setPath(this.path),a.load(t,function(o){r.image=o,r.needsUpdate=!0,e!==void 0&&e(r)},i,s),r}};var uo=new z,fo=new Be,Qi=new z,aa=class extends sn{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new oe,this.projectionMatrix=new oe,this.projectionMatrixInverse=new oe,this.coordinateSystem=Ci,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorld.decompose(uo,fo,Qi),Qi.x===1&&Qi.y===1&&Qi.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(uo,fo,Qi.set(1,1,1)).invert()}updateWorldMatrix(t,e,i=!1){let s=super.updateWorldMatrix(t,e,i);return this.matrixWorld.decompose(uo,fo,Qi),Qi.x===1&&Qi.y===1&&Qi.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(uo,fo,Qi.set(1,1,1)).invert(),s}clone(){return new this.constructor().copy(this)}},Nn=new z,bd=new ht,Sd=new ht,je=class extends aa{constructor(t=50,e=1,i=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=i,this.far=s,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=Eo*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(zh*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return Eo*2*Math.atan(Math.tan(zh*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(t,e,i){Nn.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),e.set(Nn.x,Nn.y).multiplyScalar(-t/Nn.z),Nn.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),i.set(Nn.x,Nn.y).multiplyScalar(-t/Nn.z)}getViewSize(t,e){return this.getViewBounds(t,bd,Sd),e.subVectors(Sd,bd)}setViewOffset(t,e,i,s,r,a){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=i,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(zh*.5*this.fov)/this.zoom,i=2*e,s=this.aspect*i,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let l=a.fullWidth,h=a.fullHeight;r+=a.offsetX*s/l,e-=a.offsetY*i/h,s*=a.width/l,i*=a.height/h}let o=this.filmOffset;o!==0&&(r+=t*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,e,e-i,t,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}};var jo=class extends aa{constructor(t=-1,e=1,i=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=i,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,i,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=i,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),i=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=i-t,a=i+t,o=s+e,l=s-e;if(this.view!==null&&this.view.enabled){let h=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=h*this.view.offsetX,a=r+h*this.view.width,o-=u*this.view.offsetY,l=o-u*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}};var tr=class extends Xe{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(t){return super.copy(t),this.instanceCount=t.instanceCount,this}toJSON(){let t=super.toJSON();return t.instanceCount=this.instanceCount,t.isInstancedBufferGeometry=!0,t}};var Bs=-90,Gs=1,er=class extends sn{constructor(t,e,i){super(),this.type="CubeCamera",this.renderTarget=i,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new je(Bs,Gs,t,e);s.layers=this.layers,this.add(s);let r=new je(Bs,Gs,t,e);r.layers=this.layers,this.add(r);let a=new je(Bs,Gs,t,e);a.layers=this.layers,this.add(a);let o=new je(Bs,Gs,t,e);o.layers=this.layers,this.add(o);let l=new je(Bs,Gs,t,e);l.layers=this.layers,this.add(l);let h=new je(Bs,Gs,t,e);h.layers=this.layers,this.add(h)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[i,s,r,a,o,l]=e;for(let h of e)this.remove(h);if(t===Ci)i.up.set(0,1,0),i.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(t===Fr)i.up.set(0,-1,0),i.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let h of e)this.add(h),h.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:i,activeMipmapLevel:s}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,l,h,u]=this.children,f=t.getRenderTarget(),c=t.getActiveCubeFace(),d=t.getActiveMipmapLevel(),p=t.xr.enabled;t.xr.enabled=!1;let x=i.texture.mipmapsAutoUpdate;i.texture.mipmapsAutoUpdate=!1;let m=!1;t.isWebGLRenderer===!0?m=t.state.buffers.depth.getReversed():m=t.reversedDepthBuffer,t.setRenderTarget(i,0,s),m&&t.autoClear===!1&&t.clearDepth(),t.render(e,r),t.setRenderTarget(i,1,s),m&&t.autoClear===!1&&t.clearDepth(),t.render(e,a),t.setRenderTarget(i,2,s),m&&t.autoClear===!1&&t.clearDepth(),t.render(e,o),t.setRenderTarget(i,3,s),m&&t.autoClear===!1&&t.clearDepth(),t.render(e,l),t.setRenderTarget(i,4,s),m&&t.autoClear===!1&&t.clearDepth(),t.render(e,h),i.texture.mipmapsAutoUpdate=x,t.setRenderTarget(i,5,s),m&&t.autoClear===!1&&t.clearDepth(),t.render(e,u),t.setRenderTarget(f,c,d),t.xr.enabled=p,i.texture.needsPMREMUpdate=!0}},Qo=class extends je{constructor(t=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=t,this.perCameraFrustumCulled=!1}};var qc="\\[\\]\\.:\\/",Jm=new RegExp("["+qc+"]","g"),Yc="[^"+qc+"]",jm="[^"+qc.replace("\\.","")+"]",Qm=/((?:WC+[\/:])*)/.source.replace("WC",Yc),t0=/(WCOD+)?/.source.replace("WCOD",jm),e0=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Yc),i0=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Yc),n0=new RegExp("^"+Qm+t0+e0+i0+"$"),s0=["material","materials","bones","map"],po=["__proto__","constructor","prototype"],pc=class{constructor(t,e,i){let s=i||ke.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,s)}getValue(t,e){this.bind();let i=this._targetGroup.nCachedObjects_,s=this._bindings[i];s!==void 0&&s.getValue(t,e)}setValue(t,e){let i=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=i.length;s!==r;++s)i[s].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,i=t.length;e!==i;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,i=t.length;e!==i;++e)t[e].unbind()}},ke=class n{constructor(t,e,i){this.path=e,this.parsedPath=i||n.parseTrackName(e),this.node=n.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,i){return t&&t.isAnimationObjectGroup?new n.Composite(t,e,i):new n(t,e,i)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(Jm,"")}static parseTrackName(t){let e=n0.exec(t);if(e===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+t);let i={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},s=i.nodeName&&i.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=i.nodeName.substring(s+1);s0.indexOf(r)!==-1&&(i.nodeName=i.nodeName.substring(0,s),i.objectName=r)}if(i.propertyName===null||i.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+t);return i}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let i=t.skeleton.getBoneByName(e);if(i!==void 0)return i}if(t.children){let i=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===e||o.uuid===e)return o;let l=i(o.children);if(l)return l}return null},s=i(t.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let i=this.resolvedProperty;for(let s=0,r=i.length;s!==r;++s)t[e++]=i[s]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let i=this.resolvedProperty;for(let s=0,r=i.length;s!==r;++s)i[s]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let i=this.resolvedProperty;for(let s=0,r=i.length;s!==r;++s)i[s]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let i=this.resolvedProperty;for(let s=0,r=i.length;s!==r;++s)i[s]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,i=e.objectName,s=e.propertyName,r=e.propertyIndex;if(t||(t=n.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){Wt("PropertyBinding: No target node found for track: "+this.path+".");return}if(po.includes(i)||po.includes(e.objectIndex)||po.includes(s)||po.includes(r)){Gt("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(i){let h=e.objectIndex;switch(i){case"materials":if(!t.material){Gt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){Gt("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){Gt("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let u=0;u<t.length;u++)if(t[u].name===h){h=u;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){Gt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){Gt("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[i]===void 0){Gt("PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[i]}if(h!==void 0){if(t[h]===void 0){Gt("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[h]}}let a=t[s];if(a===void 0){let h=e.nodeName;Gt("PropertyBinding: Trying to update property for track: "+h+"."+s+" but it wasn't found.",t);return}let o=this.Versioning.None;this.targetObject=t,t.isMaterial===!0?o=this.Versioning.NeedsUpdate:t.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!t.geometry){Gt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){Gt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}if(a[r]===void 0){Gt("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",t);return}l=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(l=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};ke.Composite=pc;ke.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};ke.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};ke.prototype.GetterByBindingType=[ke.prototype._getValue_direct,ke.prototype._getValue_array,ke.prototype._getValue_arrayElement,ke.prototype._getValue_toArray];ke.prototype.SetterByBindingTypeAndVersioning=[[ke.prototype._setValue_direct,ke.prototype._setValue_direct_setNeedsUpdate,ke.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[ke.prototype._setValue_array,ke.prototype._setValue_array_setNeedsUpdate,ke.prototype._setValue_array_setMatrixWorldNeedsUpdate],[ke.prototype._setValue_arrayElement,ke.prototype._setValue_arrayElement_setNeedsUpdate,ke.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[ke.prototype._setValue_fromArray,ke.prototype._setValue_fromArray_setNeedsUpdate,ke.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var Nv=new Float32Array(1);var mc=class{static{this.prototype.isMatrix2=!0}constructor(t,e,i,s){this.elements=[1,0,0,1],t!==void 0&&this.set(t,e,i,s)}identity(){return this.set(1,0,0,1),this}fromArray(t,e=0){for(let i=0;i<4;i++)this.elements[i]=t[i+e];return this}set(t,e,i,s){let r=this.elements;return r[0]=t,r[2]=e,r[1]=i,r[3]=s,this}};function Kc(n,t,e,i){let s=r0(i);switch(e){case zc:return n*t;case sl:return n*t/s.components*s.byteLength;case rl:return n*t/s.components*s.byteLength;case Xn:return n*t*2/s.components*s.byteLength;case al:return n*t*2/s.components*s.byteLength;case Dc:return n*t*3/s.components*s.byteLength;case Wi:return n*t*4/s.components*s.byteLength;case ol:return n*t*4/s.components*s.byteLength;case fa:case pa:return Math.floor((n+3)/4)*Math.floor((t+3)/4)*8;case ma:case ga:return Math.floor((n+3)/4)*Math.floor((t+3)/4)*16;case hl:case ul:return Math.max(n,16)*Math.max(t,8)/4;case ll:case cl:return Math.max(n,8)*Math.max(t,8)/2;case dl:case fl:case ml:case gl:return Math.floor((n+3)/4)*Math.floor((t+3)/4)*8;case pl:case ya:case yl:return Math.floor((n+3)/4)*Math.floor((t+3)/4)*16;case xl:return Math.floor((n+3)/4)*Math.floor((t+3)/4)*16;case _l:return Math.floor((n+4)/5)*Math.floor((t+3)/4)*16;case vl:return Math.floor((n+4)/5)*Math.floor((t+4)/5)*16;case Ml:return Math.floor((n+5)/6)*Math.floor((t+4)/5)*16;case bl:return Math.floor((n+5)/6)*Math.floor((t+5)/6)*16;case Sl:return Math.floor((n+7)/8)*Math.floor((t+4)/5)*16;case Tl:return Math.floor((n+7)/8)*Math.floor((t+5)/6)*16;case wl:return Math.floor((n+7)/8)*Math.floor((t+7)/8)*16;case Al:return Math.floor((n+9)/10)*Math.floor((t+4)/5)*16;case El:return Math.floor((n+9)/10)*Math.floor((t+5)/6)*16;case kl:return Math.floor((n+9)/10)*Math.floor((t+7)/8)*16;case Rl:return Math.floor((n+9)/10)*Math.floor((t+9)/10)*16;case Cl:return Math.floor((n+11)/12)*Math.floor((t+9)/10)*16;case Il:return Math.floor((n+11)/12)*Math.floor((t+11)/12)*16;case Pl:case Ll:case zl:return Math.ceil(n/4)*Math.ceil(t/4)*16;case Dl:case Nl:return Math.ceil(n/4)*Math.ceil(t/4)*8;case xa:case Ul:return Math.ceil(n/4)*Math.ceil(t/4)*16}throw new Error(`Unable to determine texture byte length for ${e} format.`)}function r0(n){switch(n){case Si:case Cc:return{byteLength:1,components:1};case rr:case Ic:case Hi:return{byteLength:2,components:1};case il:case nl:return{byteLength:2,components:4};case Vi:case el:case Ti:return{byteLength:4,components:1};case Pc:case Lc:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${n}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Wt("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function Df(){let n=null,t=!1,e=null,i=null;function s(r,a){i=n.requestAnimationFrame(s),e(r,a)}return{start:function(){t!==!0&&e!==null&&n!==null&&(i=n.requestAnimationFrame(s),t=!0)},stop:function(){n!==null&&n.cancelAnimationFrame(i),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){n=r}}}function o0(n){let t=new WeakMap;function e(l,h){let u=l.array,f=l.usage,c=u.byteLength,d=n.createBuffer();n.bindBuffer(h,d),n.bufferData(h,u,f),l.onUploadCallback();let p;if(u instanceof Float32Array)p=n.FLOAT;else if(typeof Float16Array<"u"&&u instanceof Float16Array)p=n.HALF_FLOAT;else if(u instanceof Uint16Array)p=n.UNSIGNED_SHORT;else if(u instanceof Int16Array)p=n.SHORT;else if(u instanceof Uint32Array)p=n.UNSIGNED_INT;else if(u instanceof Int32Array)p=n.INT;else if(u instanceof Int8Array)p=n.BYTE;else if(u instanceof Uint8Array)p=n.UNSIGNED_BYTE;else if(u instanceof Uint8ClampedArray)p=n.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+u);return{buffer:d,type:p,bytesPerElement:u.BYTES_PER_ELEMENT,version:l.version,size:c}}function i(l,h,u){let f=h.array,c=h.updateRanges;if(n.bindBuffer(u,l),c.length===0)n.bufferSubData(u,0,f);else{c.sort(s);let d=0;for(let p=1;p<c.length;p++){let x=c[d],m=c[p];m.start<=x.start+x.count+1?x.count=Math.max(x.count,m.start+m.count-x.start):(++d,c[d]=m)}c.length=d+1;for(let p=0,x=c.length;p<x;p++){let m=c[p];n.bufferSubData(u,m.start*f.BYTES_PER_ELEMENT,f,m.start,m.count)}h.clearUpdateRanges()}h.onUploadCallback()}function s(l,h){return l.start-h.start}function r(l){return l.isInterleavedBufferAttribute&&(l=l.data),t.get(l)}function a(l){l.isInterleavedBufferAttribute&&(l=l.data);let h=t.get(l);h&&(n.deleteBuffer(h.buffer),t.delete(l))}function o(l,h){if(l.isInterleavedBufferAttribute&&(l=l.data),l.isGLBufferAttribute){let f=t.get(l);(!f||f.version<l.version)&&t.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}let u=t.get(l);if(u===void 0)t.set(l,e(l,h));else if(u.version<l.version){if(u.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");i(u.buffer,l,h),u.version=l.version}}return{get:r,remove:a,update:o}}var l0=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,h0=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,c0=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,u0=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,d0=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,f0=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,p0=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,m0=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,g0=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,y0=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,x0=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,_0=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,v0=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,M0=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,b0=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,S0=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,T0=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,w0=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,A0=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,E0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,k0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,R0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,C0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,I0=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,P0=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,L0=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,z0=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,D0=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,N0=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,U0="gl_FragColor = linearToOutputTexel( gl_FragColor );",F0=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,O0=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,B0=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,G0=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,V0=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,H0=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,W0=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,X0=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,q0=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Y0=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,K0=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,$0=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Z0=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,J0=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,j0=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,Q0=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,tg=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,eg=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,ig=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,ng=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,sg=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,rg=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,ag=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,og=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,lg=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,hg=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,cg=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,ug=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,dg=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,fg=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,pg=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,mg=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,gg=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,yg=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,xg=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,_g=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,vg=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,Mg=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,bg=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Sg=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,Tg=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,wg=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,Ag=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,Eg=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,kg=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Rg=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,Cg=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,Ig=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,Pg=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,Lg=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,zg=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,Dg=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,Ng=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,Ug=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,Fg=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,Og=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,Bg=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,Gg=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,Vg=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,Hg=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,Wg=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,Xg=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,qg=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,Yg=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,Kg=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,$g=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,Zg=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Jg=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,jg=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Qg=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,ty=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,ey=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,iy=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,ny=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,sy=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,ry=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,ay=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,oy=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,ly=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,hy=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,cy=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,uy=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,dy=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,fy=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,py=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,my=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,gy=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,yy=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,xy=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,_y=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,vy=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,My=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,by=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Sy=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Ty=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,wy=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,Ay=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Ey=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,ky=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,Ry=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Cy=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Iy=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,Py=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Ly=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,zy=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Dy=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,Ny=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Uy=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Fy=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Oy=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,By=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,jt={alphahash_fragment:l0,alphahash_pars_fragment:h0,alphamap_fragment:c0,alphamap_pars_fragment:u0,alphatest_fragment:d0,alphatest_pars_fragment:f0,aomap_fragment:p0,aomap_pars_fragment:m0,batching_pars_vertex:g0,batching_vertex:y0,begin_vertex:x0,beginnormal_vertex:_0,bsdfs:v0,iridescence_fragment:M0,bumpmap_pars_fragment:b0,clipping_planes_fragment:S0,clipping_planes_pars_fragment:T0,clipping_planes_pars_vertex:w0,clipping_planes_vertex:A0,color_fragment:E0,color_pars_fragment:k0,color_pars_vertex:R0,color_vertex:C0,common:I0,defaultnormal_vertex:P0,displacementmap_pars_vertex:L0,displacementmap_vertex:z0,emissivemap_fragment:D0,emissivemap_pars_fragment:N0,colorspace_fragment:U0,colorspace_pars_fragment:F0,envmap_fragment:O0,envmap_common_pars_fragment:B0,envmap_pars_fragment:G0,envmap_pars_vertex:V0,envmap_physical_pars_fragment:Q0,envmap_vertex:H0,fog_vertex:W0,fog_pars_vertex:X0,fog_fragment:q0,fog_pars_fragment:Y0,gradientmap_pars_fragment:K0,lightmap_pars_fragment:$0,lights_lambert_fragment:Z0,lights_lambert_pars_fragment:J0,lights_pars_begin:j0,lights_toon_fragment:tg,lights_toon_pars_fragment:eg,lights_phong_fragment:ig,lights_phong_pars_fragment:ng,lights_physical_fragment:sg,lights_physical_pars_fragment:rg,lights_fragment_begin:ag,lights_fragment_maps:og,lights_fragment_end:lg,lightprobes_pars_fragment:hg,logdepthbuf_fragment:cg,logdepthbuf_pars_fragment:ug,logdepthbuf_pars_vertex:dg,logdepthbuf_vertex:fg,map_fragment:pg,map_pars_fragment:mg,map_particle_fragment:gg,map_particle_pars_fragment:yg,metalnessmap_fragment:xg,metalnessmap_pars_fragment:_g,morphinstance_vertex:vg,morphcolor_vertex:Mg,morphnormal_vertex:bg,morphtarget_pars_vertex:Sg,morphtarget_vertex:Tg,normal_fragment_begin:wg,normal_fragment_maps:Ag,normal_pars_fragment:Eg,normal_pars_vertex:kg,normal_vertex:Rg,normalmap_pars_fragment:Cg,clearcoat_normal_fragment_begin:Ig,clearcoat_normal_fragment_maps:Pg,clearcoat_pars_fragment:Lg,iridescence_pars_fragment:zg,opaque_fragment:Dg,packing:Ng,premultiplied_alpha_fragment:Ug,project_vertex:Fg,dithering_fragment:Og,dithering_pars_fragment:Bg,roughnessmap_fragment:Gg,roughnessmap_pars_fragment:Vg,shadowmap_pars_fragment:Hg,shadowmap_pars_vertex:Wg,shadowmap_vertex:Xg,shadowmask_pars_fragment:qg,skinbase_vertex:Yg,skinning_pars_vertex:Kg,skinning_vertex:$g,skinnormal_vertex:Zg,specularmap_fragment:Jg,specularmap_pars_fragment:jg,tonemapping_fragment:Qg,tonemapping_pars_fragment:ty,transmission_fragment:ey,transmission_pars_fragment:iy,uv_pars_fragment:ny,uv_pars_vertex:sy,uv_vertex:ry,worldpos_vertex:ay,background_vert:oy,background_frag:ly,backgroundCube_vert:hy,backgroundCube_frag:cy,cube_vert:uy,cube_frag:dy,depth_vert:fy,depth_frag:py,distance_vert:my,distance_frag:gy,equirect_vert:yy,equirect_frag:xy,linedashed_vert:_y,linedashed_frag:vy,meshbasic_vert:My,meshbasic_frag:by,meshlambert_vert:Sy,meshlambert_frag:Ty,meshmatcap_vert:wy,meshmatcap_frag:Ay,meshnormal_vert:Ey,meshnormal_frag:ky,meshphong_vert:Ry,meshphong_frag:Cy,meshphysical_vert:Iy,meshphysical_frag:Py,meshtoon_vert:Ly,meshtoon_frag:zy,points_vert:Dy,points_frag:Ny,shadow_vert:Uy,shadow_frag:Fy,sprite_vert:Oy,sprite_frag:By},Ma=class extends xi{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let i={width:t,height:t,depth:1},s=[i,i,i,i,i,i];this.texture=new qr(s),this._setTextureOptions(e),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let i={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},s=new Bn(5,5,5),r=new Ge({name:"CubemapFromEquirect",uniforms:xs(i.uniforms),vertexShader:i.vertexShader,fragmentShader:i.fragmentShader,side:ti,blending:ps});r.uniforms.tEquirect.value=e;let a=new ve(s,r),o=e.minFilter;return e.minFilter===gs&&(e.minFilter=Qe),new er(1,10,this).update(t,a),e.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(t,e=!0,i=!0,s=!0){let r=t.getRenderTarget();for(let a=0;a<6;a++)t.setRenderTarget(this,a),t.clear(e,i,s);t.setRenderTarget(r)}},Gl=class{constructor(t,e){this._renderer=t,this._name=e,this._cubeCamera=new er(1,10,null),this._boxMesh=new ve(new Bn(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(t,e){let i;return t.mapping===Mn||t.mapping===Wn?(this._cubemapMaterial===null&&(this._cubemapMaterial=mf(this._name)),i=this._cubemapMaterial,i.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=pf(this._name)),i=this._equirectMaterial),i.uniforms.envMap.value=t,this.render(e,0,i),e}render(t,e,i){let s=this._boxMesh,r=this._cubeCamera;s.material=i,r.renderTarget=t,r.activeMipmapLevel=e;let a=t.width>>e;t.viewport.set(0,0,a,a),r.update(this._renderer,s),t.viewport.set(0,0,t.width,t.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=mf(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=pf(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(t){this._boxMesh.material=t,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function Vl(n,t,e){return new Ma(n,{minFilter:gs,generateMipmaps:t,type:Hi,colorSpace:Nr,depthBuffer:e})}function lr(n,t,e){return new Ge({name:n,uniforms:t,vertexShader:jt.cube_vert,fragmentShader:e,side:ti,blending:ps,depthTest:!1,depthWrite:!1})}function pf(n){return lr(n+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function mf(n){return lr(n+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var Gy=256,gf=256,Vy=512,Jc=class{constructor(t){this._cubeMapGenerator=new Gl(t,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(t,e,i=null){let s=e*9-1,r=(s<0?Math.max(s+1,0):Math.pow(2,s))/64,a=Math.min(Math.max(Fl(6/r),16),Gy),o=Math.min(2*a,gf),l=2/o,h=2/a,u=Math.max(Math.sqrt(Math.max(r*r-h*h/3-l*l/6,0)),.25*h);i!==null&&i.width!==a&&(i.dispose(),i=null),i===null&&(i=Vl(a,!1,!1),i.texture.minFilter=Qe);let f=this._getSourceTarget(t);this._blurMaterial===null&&(this._blurMaterial=Hy());let c=this._blurMaterial.uniforms;return c.envMap.value=f.texture,c.falloff.value=-.5/(u*u),c.level.value=Math.log2(f.width/o),c.sourceSize.value=o,c.radius.value=a>16?Math.ceil(4*u/l):0,this._cubeMapGenerator.render(i,0,this._blurMaterial),i}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(t){let e=t.image,s=t.mapping===Mn||t.mapping===Wn?e[0].width||e[0].image.width:e.width/8,r=Math.min(Math.max(Fl(s),gf),Vy);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=Vl(r,!0,!1)),this._cubeMapGenerator.fromTexture(t,this._sourceTarget),this._sourceTarget}};function Hy(){return lr("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var Tt={common:{diffuse:{value:new de(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Kt},alphaMap:{value:null},alphaMapTransform:{value:new Kt},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Kt}},envmap:{envMap:{value:null},envMapRotation:{value:new Kt},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Kt}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Kt}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Kt},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Kt},normalScale:{value:new ht(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Kt},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Kt}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Kt}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Kt}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new de(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new de(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Kt},alphaTest:{value:0},uvTransform:{value:new Kt}},sprite:{diffuse:{value:new de(16777215)},opacity:{value:1},center:{value:new ht(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Kt},alphaMap:{value:null},alphaMapTransform:{value:new Kt},alphaTest:{value:0}}},cn={basic:{uniforms:oi([Tt.common,Tt.specularmap,Tt.envmap,Tt.aomap,Tt.lightmap,Tt.fog]),vertexShader:jt.meshbasic_vert,fragmentShader:jt.meshbasic_frag},lambert:{uniforms:oi([Tt.common,Tt.specularmap,Tt.envmap,Tt.aomap,Tt.lightmap,Tt.emissivemap,Tt.bumpmap,Tt.normalmap,Tt.displacementmap,Tt.fog,Tt.lights,{emissive:{value:new de(0)},envMapIntensity:{value:1}}]),vertexShader:jt.meshlambert_vert,fragmentShader:jt.meshlambert_frag},phong:{uniforms:oi([Tt.common,Tt.specularmap,Tt.envmap,Tt.aomap,Tt.lightmap,Tt.emissivemap,Tt.bumpmap,Tt.normalmap,Tt.displacementmap,Tt.fog,Tt.lights,{emissive:{value:new de(0)},specular:{value:new de(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:jt.meshphong_vert,fragmentShader:jt.meshphong_frag},standard:{uniforms:oi([Tt.common,Tt.envmap,Tt.aomap,Tt.lightmap,Tt.emissivemap,Tt.bumpmap,Tt.normalmap,Tt.displacementmap,Tt.roughnessmap,Tt.metalnessmap,Tt.fog,Tt.lights,{emissive:{value:new de(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:jt.meshphysical_vert,fragmentShader:jt.meshphysical_frag},toon:{uniforms:oi([Tt.common,Tt.aomap,Tt.lightmap,Tt.emissivemap,Tt.bumpmap,Tt.normalmap,Tt.displacementmap,Tt.gradientmap,Tt.fog,Tt.lights,{emissive:{value:new de(0)}}]),vertexShader:jt.meshtoon_vert,fragmentShader:jt.meshtoon_frag},matcap:{uniforms:oi([Tt.common,Tt.bumpmap,Tt.normalmap,Tt.displacementmap,Tt.fog,{matcap:{value:null}}]),vertexShader:jt.meshmatcap_vert,fragmentShader:jt.meshmatcap_frag},points:{uniforms:oi([Tt.points,Tt.fog]),vertexShader:jt.points_vert,fragmentShader:jt.points_frag},dashed:{uniforms:oi([Tt.common,Tt.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:jt.linedashed_vert,fragmentShader:jt.linedashed_frag},depth:{uniforms:oi([Tt.common,Tt.displacementmap]),vertexShader:jt.depth_vert,fragmentShader:jt.depth_frag},normal:{uniforms:oi([Tt.common,Tt.bumpmap,Tt.normalmap,Tt.displacementmap,{opacity:{value:1}}]),vertexShader:jt.meshnormal_vert,fragmentShader:jt.meshnormal_frag},sprite:{uniforms:oi([Tt.sprite,Tt.fog]),vertexShader:jt.sprite_vert,fragmentShader:jt.sprite_frag},background:{uniforms:{uvTransform:{value:new Kt},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:jt.background_vert,fragmentShader:jt.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Kt}},vertexShader:jt.backgroundCube_vert,fragmentShader:jt.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:jt.cube_vert,fragmentShader:jt.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:jt.equirect_vert,fragmentShader:jt.equirect_frag},distance:{uniforms:oi([Tt.common,Tt.displacementmap,{referencePosition:{value:new z},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:jt.distance_vert,fragmentShader:jt.distance_frag},shadow:{uniforms:oi([Tt.lights,Tt.fog,{color:{value:new de(0)},opacity:{value:1}}]),vertexShader:jt.shadow_vert,fragmentShader:jt.shadow_frag}};cn.physical={uniforms:oi([cn.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Kt},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Kt},clearcoatNormalScale:{value:new ht(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Kt},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Kt},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Kt},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Kt},sheen:{value:0},sheenColor:{value:new de(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Kt},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Kt},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Kt},transmissionSamplerSize:{value:new ht},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Kt},attenuationDistance:{value:0},attenuationColor:{value:new de(0)},specularColor:{value:new de(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Kt},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Kt},anisotropyVector:{value:new ht},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Kt}}]),vertexShader:jt.meshphysical_vert,fragmentShader:jt.meshphysical_frag};var Ol={r:0,b:0,g:0},Wy=new oe,Nf=new Kt;Nf.set(-1,0,0,0,1,0,0,0,1);function Xy(n,t,e,i,s,r){let a=new de(0),o=s===!0?0:1,l,h,u=null,f=0,c=null,d=new WeakMap,p=null;function x(A){let M=A.isScene===!0?A.background:null;if(M&&M.isTexture){let y=M.mapping;(y===Mn||y===Wn||y===ua||y===da)&&A.backgroundBlurriness>0&&M.isPMREMTexture===!1?M=m(A):M=t.get(M)}return M}function m(A){let M=A.background,y=d.get(A);y===void 0&&(y={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){y.texture.removeEventListener("dispose",y.onTextureDispose),y.texture=null,y.renderTarget.dispose(),y.renderTarget=null}},d.set(A,y));let T=A.backgroundBlurriness;if(y.texture!==M||y.version!==M.pmremVersion||y.blurriness!==T){let I=M.image;if(!(I&&(M.isCubeTexture===!0?I.length===6&&I.includes(void 0)===!1:I.height>0)))return null;p===null&&(p=new Jc(n)),y.renderTarget=p.fromTexture(M,T,y.renderTarget),y.texture!==M&&(y.texture!==null&&y.texture.removeEventListener("dispose",y.onTextureDispose),M.addEventListener("dispose",y.onTextureDispose),y.texture=M),y.version=M.pmremVersion,y.blurriness=T}return y.renderTarget.texture}function g(A){let M=!1,y=x(A);y===null?b(a,o):y&&y.isColor&&(b(y,1),M=!0);let T=n.xr.getEnvironmentBlendMode();T==="additive"?e.buffers.color.setClear(0,0,0,1,r):T==="alpha-blend"&&e.buffers.color.setClear(0,0,0,0,r),(n.autoClear||M)&&(e.buffers.depth.setTest(!0),e.buffers.depth.setMask(!0),e.buffers.color.setMask(!0),n.clear(n.autoClearColor,n.autoClearDepth,n.autoClearStencil))}function _(A,M){let y=x(M);y&&y.isCubeTexture?(h===void 0&&(h=new ve(new Bn(1,1,1),new Ge({name:"BackgroundCubeMaterial",uniforms:xs(cn.backgroundCube.uniforms),vertexShader:cn.backgroundCube.vertexShader,fragmentShader:cn.backgroundCube.fragmentShader,side:ti,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),h.geometry.deleteAttribute("normal"),h.geometry.deleteAttribute("uv"),h.onBeforeRender=function(T,I,k){this.matrixWorld.copyPosition(k.matrixWorld)},Object.defineProperty(h.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),i.update(h)),h.material.uniforms.envMap.value=y,h.material.uniforms.backgroundBlurriness.value=M.backgroundBlurriness,h.material.uniforms.backgroundIntensity.value=M.backgroundIntensity,h.material.uniforms.backgroundRotation.value.setFromMatrix4(Wy.makeRotationFromEuler(M.backgroundRotation)).transpose(),y.isRenderTargetTexture===!1&&h.material.uniforms.backgroundRotation.value.premultiply(Nf),h.material.toneMapped=ce.getTransfer(y.colorSpace)!==ye,(u!==y||f!==y.version||c!==n.toneMapping)&&(h.material.needsUpdate=!0,u=y,f=y.version,c=n.toneMapping),h.layers.enableAll(),A.unshift(h,h.geometry,h.material,0,0,null)):y&&y.isTexture&&(l===void 0&&(l=new ve(new an(2,2),new Ge({name:"BackgroundMaterial",uniforms:xs(cn.background.uniforms),vertexShader:cn.background.vertexShader,fragmentShader:cn.background.fragmentShader,side:on,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),i.update(l)),l.material.uniforms.t2D.value=y,l.material.uniforms.backgroundIntensity.value=M.backgroundIntensity,l.material.toneMapped=ce.getTransfer(y.colorSpace)!==ye,y.matrixAutoUpdate===!0&&y.updateMatrix(),l.material.uniforms.uvTransform.value.copy(y.matrix),(u!==y||f!==y.version||c!==n.toneMapping)&&(l.material.needsUpdate=!0,u=y,f=y.version,c=n.toneMapping),l.layers.enableAll(),A.unshift(l,l.geometry,l.material,0,0,null))}function b(A,M){A.getRGB(Ol,Xc(n)),e.buffers.color.setClear(Ol.r,Ol.g,Ol.b,M,r)}function v(){h!==void 0&&(h.geometry.dispose(),h.material.dispose(),h=void 0),l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),d=new WeakMap,p!==null&&(p.dispose(),p=null)}return{getClearColor:function(){return a},setClearColor:function(A,M=1){a.set(A),o=M,b(a,o)},getClearAlpha:function(){return o},setClearAlpha:function(A){o=A,b(a,o)},render:g,addToRenderList:_,dispose:v}}function qy(n,t){let e=n.getParameter(n.MAX_VERTEX_ATTRIBS),i={},s=c(null),r=s,a=!1;function o(D,U,L,N,V){let B=!1,C=f(D,N,L,U);r!==C&&(r=C,h(r.object)),B=d(D,N,L,V),B&&p(D,N,L,V),V!==null&&t.update(V,n.ELEMENT_ARRAY_BUFFER),(B||a)&&(a=!1,v(D,U,L,N),V!==null&&n.bindBuffer(n.ELEMENT_ARRAY_BUFFER,t.get(V).buffer))}function l(){return n.createVertexArray()}function h(D){return n.bindVertexArray(D)}function u(D){return n.deleteVertexArray(D)}function f(D,U,L,N){let V=N.wireframe===!0,B=i[U.id];B===void 0&&(B={},i[U.id]=B);let C=D.isInstancedMesh===!0?D.id:0,W=B[C];W===void 0&&(W={},B[C]=W);let H=W[L.id];H===void 0&&(H={},W[L.id]=H);let Z=H[V];return Z===void 0&&(Z=c(l()),H[V]=Z),Z}function c(D){let U=[],L=[],N=[];for(let V=0;V<e;V++)U[V]=0,L[V]=0,N[V]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:U,enabledAttributes:L,attributeDivisors:N,object:D,attributes:{},index:null}}function d(D,U,L,N){let V=r.attributes,B=U.attributes,C=0,W=L.getAttributes();for(let H in W)if(W[H].location>=0){let it=V[H],at=B[H];if(at===void 0&&(H==="instanceMatrix"&&D.instanceMatrix&&(at=D.instanceMatrix),H==="instanceColor"&&D.instanceColor&&(at=D.instanceColor)),it===void 0||it.attribute!==at||at&&it.data!==at.data)return!0;C++}return r.attributesNum!==C||r.index!==N}function p(D,U,L,N){let V={},B=U.attributes,C=0,W=L.getAttributes();for(let H in W)if(W[H].location>=0){let it=B[H];it===void 0&&(H==="instanceMatrix"&&D.instanceMatrix&&(it=D.instanceMatrix),H==="instanceColor"&&D.instanceColor&&(it=D.instanceColor));let at={};at.attribute=it,it&&it.data&&(at.data=it.data),V[H]=at,C++}r.attributes=V,r.attributesNum=C,r.index=N}function x(){let D=r.newAttributes;for(let U=0,L=D.length;U<L;U++)D[U]=0}function m(D){g(D,0)}function g(D,U){let L=r.newAttributes,N=r.enabledAttributes,V=r.attributeDivisors;L[D]=1,N[D]===0&&(n.enableVertexAttribArray(D),N[D]=1),V[D]!==U&&(n.vertexAttribDivisor(D,U),V[D]=U)}function _(){let D=r.newAttributes,U=r.enabledAttributes;for(let L=0,N=U.length;L<N;L++)U[L]!==D[L]&&(n.disableVertexAttribArray(L),U[L]=0)}function b(D,U,L,N,V,B,C){C===!0?n.vertexAttribIPointer(D,U,L,V,B):n.vertexAttribPointer(D,U,L,N,V,B)}function v(D,U,L,N){x();let V=N.attributes,B=L.getAttributes(),C=U.defaultAttributeValues;for(let W in B){let H=B[W];if(H.location>=0){let Z=V[W];if(Z===void 0&&(W==="instanceMatrix"&&D.instanceMatrix&&(Z=D.instanceMatrix),W==="instanceColor"&&D.instanceColor&&(Z=D.instanceColor)),Z!==void 0){let it=Z.normalized,at=Z.itemSize,Rt=t.get(Z);if(Rt===void 0)continue;let K=Rt.buffer,ut=Rt.type,St=Rt.bytesPerElement,Lt=ut===n.INT||ut===n.UNSIGNED_INT||Z.gpuType===el;if(Z.isInterleavedBufferAttribute){let mt=Z.data,Ut=mt.isInterleavedBuffer===!0?mt.stride:mt.itemSize,xe=Z.offset;if(mt.isInstancedInterleavedBuffer||mt.isInstancedBufferAttribute){for(let Ft=0;Ft<H.locationSize;Ft++)g(H.location+Ft,mt.meshPerAttribute);D.isInstancedMesh!==!0&&N._maxInstanceCount===void 0&&(N._maxInstanceCount=mt.meshPerAttribute*mt.count)}else for(let Ft=0;Ft<H.locationSize;Ft++)m(H.location+Ft);n.bindBuffer(n.ARRAY_BUFFER,K);for(let Ft=0;Ft<H.locationSize;Ft++)b(H.location+Ft,at/H.locationSize,ut,it,Ut*St,(xe+at/H.locationSize*Ft)*St,Lt)}else{if(Z.isInstancedBufferAttribute){for(let mt=0;mt<H.locationSize;mt++)g(H.location+mt,Z.meshPerAttribute);D.isInstancedMesh!==!0&&N._maxInstanceCount===void 0&&(N._maxInstanceCount=Z.meshPerAttribute*Z.count)}else for(let mt=0;mt<H.locationSize;mt++)m(H.location+mt);n.bindBuffer(n.ARRAY_BUFFER,K);for(let mt=0;mt<H.locationSize;mt++)b(H.location+mt,at/H.locationSize,ut,it,at*St,at/H.locationSize*mt*St,Lt)}}else if(C!==void 0){let it=C[W];if(it!==void 0)switch(it.length){case 2:n.vertexAttrib2fv(H.location,it);break;case 3:n.vertexAttrib3fv(H.location,it);break;case 4:n.vertexAttrib4fv(H.location,it);break;default:n.vertexAttrib1fv(H.location,it)}}}}_()}function A(){I();for(let D in i){let U=i[D];for(let L in U){let N=U[L];for(let V in N){let B=N[V];for(let C in B)u(B[C].object),delete B[C];delete N[V]}}delete i[D]}}function M(D){if(i[D.id]===void 0)return;let U=i[D.id];for(let L in U){let N=U[L];for(let V in N){let B=N[V];for(let C in B)u(B[C].object),delete B[C];delete N[V]}}delete i[D.id]}function y(D){for(let U in i){let L=i[U];for(let N in L){let V=L[N];if(V[D.id]===void 0)continue;let B=V[D.id];for(let C in B)u(B[C].object),delete B[C];delete V[D.id]}}}function T(D){for(let U in i){let L=i[U],N=D.isInstancedMesh===!0?D.id:0,V=L[N];if(V!==void 0){for(let B in V){let C=V[B];for(let W in C)u(C[W].object),delete C[W];delete V[B]}delete L[N],Object.keys(L).length===0&&delete i[U]}}}function I(){k(),a=!0,r!==s&&(r=s,h(r.object))}function k(){s.geometry=null,s.program=null,s.wireframe=!1}return{setup:o,reset:I,resetDefaultState:k,dispose:A,releaseStatesOfGeometry:M,releaseStatesOfObject:T,releaseStatesOfProgram:y,initAttributes:x,enableAttribute:m,disableUnusedAttributes:_}}function Yy(n,t,e){let i;function s(l){i=l}function r(l,h){n.drawArrays(i,l,h),e.update(h,i,1)}function a(l,h,u){u!==0&&(n.drawArraysInstanced(i,l,h,u),e.update(h,i,u))}function o(l,h,u){if(u===0)return;t.get("WEBGL_multi_draw").multiDrawArraysWEBGL(i,l,0,h,0,u);let c=0;for(let d=0;d<u;d++)c+=h[d];e.update(c,i,1)}this.setMode=s,this.render=r,this.renderInstances=a,this.renderMultiDraw=o}function Ky(n,t,e,i){let s;function r(){if(s!==void 0)return s;if(t.has("EXT_texture_filter_anisotropic")===!0){let y=t.get("EXT_texture_filter_anisotropic");s=n.getParameter(y.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else s=0;return s}function a(y){return!(y!==Wi&&i.convert(y)!==n.getParameter(n.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(y){let T=y===Hi&&(t.has("EXT_color_buffer_half_float")||t.has("EXT_color_buffer_float"));return!(y!==Si&&y!==Ti&&!T&&i.convert(y)!==n.getParameter(n.IMPLEMENTATION_COLOR_READ_TYPE))}function l(y){if(y==="highp"){if(n.getShaderPrecisionFormat(n.VERTEX_SHADER,n.HIGH_FLOAT).precision>0&&n.getShaderPrecisionFormat(n.FRAGMENT_SHADER,n.HIGH_FLOAT).precision>0)return"highp";y="mediump"}return y==="mediump"&&n.getShaderPrecisionFormat(n.VERTEX_SHADER,n.MEDIUM_FLOAT).precision>0&&n.getShaderPrecisionFormat(n.FRAGMENT_SHADER,n.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let h=e.precision!==void 0?e.precision:"highp",u=l(h);u!==h&&(Wt("WebGLRenderer:",h,"not supported, using",u,"instead."),h=u);let f=e.reversedDepthBuffer===!0&&t.has("EXT_clip_control"),c=e.logarithmicDepthBuffer===!0&&f===!1;e.reversedDepthBuffer===!0&&f===!1&&Wt("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),e.logarithmicDepthBuffer===!0&&f===!0&&Wt("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let d=n.getParameter(n.MAX_TEXTURE_IMAGE_UNITS),p=n.getParameter(n.MAX_VERTEX_TEXTURE_IMAGE_UNITS),x=n.getParameter(n.MAX_TEXTURE_SIZE),m=n.getParameter(n.MAX_CUBE_MAP_TEXTURE_SIZE),g=n.getParameter(n.MAX_VERTEX_ATTRIBS),_=n.getParameter(n.MAX_VERTEX_UNIFORM_VECTORS),b=n.getParameter(n.MAX_VARYING_VECTORS),v=n.getParameter(n.MAX_FRAGMENT_UNIFORM_VECTORS),A=n.getParameter(n.MAX_SAMPLES),M=n.getParameter(n.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:l,textureFormatReadable:a,textureTypeReadable:o,precision:h,logarithmicDepthBuffer:c,reversedDepthBuffer:f,maxTextures:d,maxVertexTextures:p,maxTextureSize:x,maxCubemapSize:m,maxAttributes:g,maxVertexUniforms:_,maxVaryings:b,maxFragmentUniforms:v,maxSamples:A,samples:M}}function $y(n){let t=this,e=null,i=0,s=!1,r=!1,a=new Gi,o=new Kt,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(f,c){let d=f.length!==0||c||i!==0||s;return s=c,i=f.length,d},this.beginShadows=function(){r=!0,u(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(f,c){e=u(f,c,0)},this.setState=function(f,c,d){let p=f.clippingPlanes,x=f.clipIntersection,m=f.clipShadows,g=n.get(f);if(!s||p===null||p.length===0||r&&!m)r?u(null):h();else{let _=r?0:i,b=_*4,v=g.clippingState||null;l.value=v,v=u(p,c,b,d);for(let A=0;A!==b;++A)v[A]=e[A];g.clippingState=v,this.numIntersection=x?this.numPlanes:0,this.numPlanes+=_}};function h(){l.value!==e&&(l.value=e,l.needsUpdate=i>0),t.numPlanes=i,t.numIntersection=0}function u(f,c,d,p){let x=f!==null?f.length:0,m=null;if(x!==0){if(m=l.value,p!==!0||m===null){let g=d+x*4,_=c.matrixWorldInverse;o.getNormalMatrix(_),(m===null||m.length<g)&&(m=new Float32Array(g));for(let b=0,v=d;b!==x;++b,v+=4)a.copy(f[b]).applyMatrix4(_,o),a.normal.toArray(m,v),m[v+3]=a.constant}l.value=m,l.needsUpdate=!0}return t.numPlanes=x,t.numIntersection=0,m}}var yf=256,Zy=3,Jy=20,Uf=256,Ff=16,jy=3,Qy=new z,tx=new de,Hl=class n{constructor(t){this._renderer=t,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new Gl(t,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(t,e=0,i=.1,s=100,r={}){let{size:a=256,position:o=Qy}=r,l=this._renderer;this._setSize(a);let h=this._allocateTarget(),u=this._getSourceTarget(!0);e>0&&(u.texture.mipmapsAutoUpdate=!1);let f=l.autoClear,c=l.autoClearColor,d=l.autoClearDepth,p=l.autoClearStencil,x=t.background;l.autoClear=!0,l.autoClearColor=!0,l.autoClearDepth=!0,l.autoClearStencil=!0,x===null&&(t.background=l.getClearColor(tx));let m=new er(i,s,u);return m.position.copy(o),m.update(l,t),l.autoClear=f,l.autoClearColor=c,l.autoClearDepth=d,l.autoClearStencil=p,t.background=x,e>0&&(u.texture.mipmapsAutoUpdate=!0,this._blur(h,e)),this._applyPMREM(h),h}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(t,e){return e>0?1-Math.sqrt(1-t/e):0}_setSize(t){this._cubeSize=Math.max(yf,Fl(t))}_fromTexture(t,e){t.mapping===Mn||t.mapping===Wn?this._setSize(t.image.length===0?yf:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4);let i=e||this._allocateTarget();return this._cubeMapGenerator.fromTexture(t,this._getSourceTarget()),this._applyPMREM(i),i}_allocateTarget(){let t=this._cubeSize,e=Vl(t,!1,!1),i=Math.log2(t)-Zy;for(let s=0;s<=i;s++)e.texture.mipmaps.push({width:t>>s,height:t>>s});return e.texture.name="PMREM",e.texture.isPMREMTexture=!0,e}_getSourceTarget(t=!1){let e=this._cubeSize,i=this._sourceTarget;return(i===null||i.width!==e||t&&i.depthBuffer===!1)&&(i!==null&&i.dispose(),this._sourceTarget=Vl(e,!0,t)),this._sourceTarget}_applyPMREM(t){this._ggxMaterial===null&&(this._ggxMaterial=ex(),this._integrationMaterial=ix());let e=this._cubeSize,i=t.texture.mipmaps.length-1,s=this._ggxMaterial.uniforms;s.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(e/Ff);for(let a=0;a<=i;a++){let o=n.lodToRoughness(a,i);if(a>i-jy)r.roughness.value=o,this._cubeMapGenerator.render(t,a,this._integrationMaterial);else{let l=o>0?Math.log2(e)+.5*Math.log2(6/(Uf*Math.pow(o,4)))+.5:0;s.roughness.value=o,s.lodBias.value=l,this._cubeMapGenerator.render(t,a,this._ggxMaterial)}}}_blur(t,e){this._blurMaterial===null&&(this._blurMaterial=nx());let i=this._blurMaterial,s=i.uniforms,r=this._sourceTarget;s.sigma.value=Math.min(e,Math.PI)/Math.SQRT2,s.envMap.value=r.texture,this._cubeMapGenerator.render(t,0,i),s.envMap.value=t.texture,this._cubeMapGenerator.render(r,0,i)}};function ex(){return lr("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Uf}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function ix(){return lr("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Ff}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function nx(){return lr("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${Jy}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function sx(n){let t=new WeakMap,e=new WeakMap,i=null;function s(c,d=!1){return c==null?null:d?a(c):r(c)}function r(c){if(c&&c.isTexture){let d=c.mapping;if(d===ua||d===da)if(t.has(c)){let p=t.get(c).texture;return o(p,c.mapping)}else{let p=c.image;if(p&&p.height>0){let x=new Ma(p.height);return x.fromEquirectangularTexture(n,c),t.set(c,x),c.addEventListener("dispose",h),o(x.texture,c.mapping)}else return null}}return c}function a(c){if(c&&c.isTexture&&c.isPMREMTexture!==!0){let d=c.mapping,p=d===ua||d===da,x=d===Mn||d===Wn;if(p||x){let m=e.get(c),g=m!==void 0?m.texture.pmremVersion:0;if(c.isRenderTargetTexture&&c.pmremVersion!==g)return i===null&&(i=new Hl(n)),m=p?i.fromEquirectangular(c,m):i.fromCubemap(c,m),m.texture.pmremVersion=c.pmremVersion,e.set(c,m),m.texture;if(m!==void 0)return m.texture;{let _=c.image;return p&&_&&_.height>0||x&&_&&l(_)?(i===null&&(i=new Hl(n)),m=p?i.fromEquirectangular(c):i.fromCubemap(c),m.texture.pmremVersion=c.pmremVersion,e.set(c,m),c.addEventListener("dispose",u),m.texture):null}}}return c}function o(c,d){return d===ua?c.mapping=Mn:d===da&&(c.mapping=Wn),c}function l(c){let d=0,p=6;for(let x=0;x<p;x++)c[x]!==void 0&&d++;return d===p}function h(c){let d=c.target;d.removeEventListener("dispose",h);let p=t.get(d);p!==void 0&&(t.delete(d),p.dispose())}function u(c){let d=c.target;d.removeEventListener("dispose",u);let p=e.get(d);p!==void 0&&(e.delete(d),p.dispose())}function f(){t=new WeakMap,e=new WeakMap,i!==null&&(i.dispose(),i=null)}return{get:s,dispose:f}}function rx(n){let t={};function e(i){if(t[i]!==void 0)return t[i];let s=n.getExtension(i);return t[i]=s,s}return{has:function(i){return e(i)!==null},init:function(){e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance"),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture"),e("WEBGL_render_shared_exponent")},get:function(i){let s=e(i);return s===null&&tn("WebGLRenderer: "+i+" extension not supported."),s}}}function ax(n,t,e,i){let s={},r=new WeakMap,a=new FinalizationRegistry(p=>delete s[p]);function o(p){l(p.target)}function l(p){p.index!==null&&t.remove(p.index);for(let m in p.attributes)t.remove(p.attributes[m]);p.removeEventListener("dispose",o),delete s[p.id],a.unregister(p);let x=r.get(p);x&&(t.remove(x),r.delete(p)),i.releaseStatesOfGeometry(p),p.isInstancedBufferGeometry===!0&&delete p._maxInstanceCount,e.memory.geometries--}function h(p,x){return s[x.id]!==void 0||(x.addEventListener("dispose",o),s[x.id]=new WeakRef(x),a.register(x,x.id,x),e.memory.geometries++),x}function u(p){let x=p.attributes;for(let m in x)t.update(x[m],n.ARRAY_BUFFER)}function f(p){let x=p.index,m=p.attributes.position,g=0;if(m===void 0)return;let _=x!==null?x.count:m.count-1,b=m.count>=65535?Hr:Vr,v=new b(Math.ceil(_/3)*6,1),A=v.array;if(x!==null){let y=x.array;g=x.version;for(let T=0,I=0;T<_;T+=3){let k=y[T+0],D=y[T+1],U=y[T+2];A[I++]=k,A[I++]=D,A[I++]=D,A[I++]=U,A[I++]=U,A[I++]=k}}else{g=m.version;for(let y=0,T=0;y<_;y+=3){let I=y+0,k=y+1,D=y+2;A[T++]=I,A[T++]=k,A[T++]=k,A[T++]=D,A[T++]=D,A[T++]=I}}v.version=g;let M=r.get(p);M&&t.remove(M),r.set(p,v)}function c(p){let x=r.get(p);if(x){let m=p.index;m!==null&&x.version<m.version&&f(p)}else f(p);return r.get(p)}function d(){for(let p in s){let x=s[p].deref();x!==void 0&&l(x)}}return{get:h,update:u,getWireframeAttribute:c,dispose:d}}function ox(n,t,e){let i;function s(f){i=f}let r,a;function o(f){r=f.type,a=f.bytesPerElement}function l(f,c){n.drawElements(i,c,r,f*a),e.update(c,i,1)}function h(f,c,d){d!==0&&(n.drawElementsInstanced(i,c,r,f*a,d),e.update(c,i,d))}function u(f,c,d){if(d===0)return;t.get("WEBGL_multi_draw").multiDrawElementsWEBGL(i,c,0,r,f,0,d);let x=0;for(let m=0;m<d;m++)x+=c[m];e.update(x,i,1)}this.setMode=s,this.setIndex=o,this.render=l,this.renderInstances=h,this.renderMultiDraw=u}function lx(n){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function i(r,a,o){switch(e.calls++,a){case n.TRIANGLES:e.triangles+=o*(r/3);break;case n.LINES:e.lines+=o*(r/2);break;case n.LINE_STRIP:e.lines+=o*(r-1);break;case n.LINE_LOOP:e.lines+=o*r;break;case n.POINTS:e.points+=o*r;break;default:Gt("WebGLInfo: Unknown draw mode:",a);break}}function s(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:s,update:i}}function hx(n,t,e){let i=new WeakMap,s=new _e;function r(a,o,l){let h=a.morphTargetInfluences,u=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,f=u!==void 0?u.length:0,c=i.get(o);if(c===void 0||c.count!==f){let I=function(){y.dispose(),i.delete(o),o.removeEventListener("dispose",I)};c!==void 0&&c.texture.dispose();let d=o.morphAttributes.position!==void 0,p=o.morphAttributes.normal!==void 0,x=o.morphAttributes.color!==void 0,m=o.morphAttributes.position||[],g=o.morphAttributes.normal||[],_=o.morphAttributes.color||[],b=0;d===!0&&(b=1),p===!0&&(b=2),x===!0&&(b=3);let v=o.attributes.position.count*b,A=1;v>t.maxTextureSize&&(A=Math.ceil(v/t.maxTextureSize),v=t.maxTextureSize);let M=new Float32Array(v*A*4*f),y=new Or(M,v,A,f);y.type=Ti,y.needsUpdate=!0;let T=b*4;for(let k=0;k<f;k++){let D=m[k],U=g[k],L=_[k],N=v*A*4*k;for(let V=0;V<D.count;V++){let B=V*T;d===!0&&(s.fromBufferAttribute(D,V),M[N+B+0]=s.x,M[N+B+1]=s.y,M[N+B+2]=s.z,M[N+B+3]=0),p===!0&&(s.fromBufferAttribute(U,V),M[N+B+4]=s.x,M[N+B+5]=s.y,M[N+B+6]=s.z,M[N+B+7]=0),x===!0&&(s.fromBufferAttribute(L,V),M[N+B+8]=s.x,M[N+B+9]=s.y,M[N+B+10]=s.z,M[N+B+11]=L.itemSize===4?s.w:1)}}c={count:f,texture:y,size:new ht(v,A)},i.set(o,c),o.addEventListener("dispose",I)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)l.getUniforms().setValue(n,"morphTexture",a.morphTexture,e);else{let d=0;for(let x=0;x<h.length;x++)d+=h[x];let p=o.morphTargetsRelative?1:1-d;l.getUniforms().setValue(n,"morphTargetBaseInfluence",p),l.getUniforms().setValue(n,"morphTargetInfluences",h)}l.getUniforms().setValue(n,"morphTargetsTexture",c.texture,e),l.getUniforms().setValue(n,"morphTargetsTextureSize",c.size)}return{update:r}}function cx(n,t,e,i,s){let r=new WeakMap;function a(h){let u=s.render.frame,f=h.geometry,c=t.get(h,f);if(r.get(c)!==u&&(t.update(c),r.set(c,u)),h.isInstancedMesh&&(h.hasEventListener("dispose",l)===!1&&h.addEventListener("dispose",l),r.get(h)!==u&&(e.update(h.instanceMatrix,n.ARRAY_BUFFER),h.instanceColor!==null&&e.update(h.instanceColor,n.ARRAY_BUFFER),r.set(h,u))),h.isSkinnedMesh){let d=h.skeleton;r.get(d)!==u&&(d.update(),r.set(d,u))}return c}function o(){r=new WeakMap}function l(h){let u=h.target;u.removeEventListener("dispose",l),i.releaseStatesOfObject(u),e.remove(u.instanceMatrix),u.instanceColor!==null&&e.remove(u.instanceColor)}return{update:a,dispose:o}}var ux={[Mc]:"LINEAR_TONE_MAPPING",[bc]:"REINHARD_TONE_MAPPING",[Sc]:"CINEON_TONE_MAPPING",[Tc]:"ACES_FILMIC_TONE_MAPPING",[Ac]:"AGX_TONE_MAPPING",[Ec]:"NEUTRAL_TONE_MAPPING",[wc]:"CUSTOM_TONE_MAPPING"};function dx(n,t,e,i,s,r){let a=new xi(t,e,{type:n,depthBuffer:s,stencilBuffer:r,samples:i?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,l=null,h=null,u=new Xe;u.setAttribute("position",new pe([-1,3,0,-1,-1,0,3,-1,0],3)),u.setAttribute("uv",new pe([0,2,0,0,2,0],2));let f=new Oo({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),c=new ve(u,f),d=new jo(-1,1,1,-1,0,1),p=null,x=null,m=!1,g,_=null,b=[],v=!1,A=performance.now();this.setSize=function(M,y){a.setSize(M,y),o!==null&&o.setSize(M,y),l!==null&&l.setSize(M,y);for(let T=0;T<b.length;T++){let I=b[T];I.setSize&&I.setSize(M,y)}},this.setEffects=function(M){b=M,v=b.length>0&&b[0].isRenderPass===!0;let y=a.width,T=a.height;b.length>0&&o===null&&(o=new xi(y,T,{type:Hi,depthBuffer:!1,stencilBuffer:!1}),l=new xi(y,T,{type:Hi,depthBuffer:!1,stencilBuffer:!1}));let I=s===!0&&b.some(k=>k.needsDepthTexture===!0);I!==(a.depthTexture!==null)&&(I===!0&&h===null&&(h=new _n(y,T),r===!0&&(h.format=ln,h.type=ys)),a.dispose(),a.depthTexture=I?h:null,a.resolveDepthBuffer=I,a.storeMultisampledDepthBuffer=I);for(let k=0;k<b.length;k++){let D=b[k];D.setSize&&D.setSize(y,T),I&&D.needsDepthTexture===!0&&D.setDepthTexture&&D.setDepthTexture(h)}},this.begin=function(M,y){if(m||M.toneMapping===Pi&&b.length===0)return!1;if(_=y,y!==null){let T=y.width,I=y.height;(a.width!==T||a.height!==I)&&this.setSize(T,I)}return v===!1&&M.setRenderTarget(a),g=M.toneMapping,M.toneMapping=Pi,!0},this.hasRenderPass=function(){return v},this.end=function(M){M.toneMapping=g,m=!0;let y=performance.now(),T=(y-A)/1e3;A=y;let I=a,k=o;for(let D=0;D<b.length;D++){let U=b[D];U.enabled!==!1&&(U.render(M,k,I,T),U.needsSwap!==!1&&(I=k,k=k===o?l:o))}if(p!==M.outputColorSpace||x!==M.toneMapping){p=M.outputColorSpace,x=M.toneMapping,f.defines={},ce.getTransfer(p)===ye&&(f.defines.SRGB_TRANSFER="");let D=ux[x];D&&(f.defines[D]=""),f.needsUpdate=!0}f.uniforms.tDiffuse.value=I.texture,M.setRenderTarget(_),M.render(c,d),_=null,m=!1},this.isCompositing=function(){return m},this.dispose=function(){a.dispose(),o!==null&&o.dispose(),l!==null&&l.dispose(),h!==null&&h.dispose(),u.dispose(),f.dispose()}}var Of=new ai,Bf=new _n(1,1),Gf=new Yr(1),Vf=new Or,Hf=new Co,Wf=new qr,xf=[],_f=[],vf=new Float32Array(16),Mf=new Float32Array(9),bf=new Float32Array(4);function hr(n,t,e){let i=n[0];if(i<=0||i>0)return n;let s=t*e,r=xf[s];if(r===void 0&&(r=new Float32Array(s),xf[s]=r),t!==0){i.toArray(r,0);for(let a=1,o=0;a!==t;++a)o+=e,n[a].toArray(r,o)}return r}function qe(n,t){if(n.length!==t.length)return!1;for(let e=0,i=n.length;e<i;e++)if(n[e]!==t[e])return!1;return!0}function Ye(n,t){for(let e=0,i=t.length;e<i;e++)n[e]=t[e]}function Xl(n,t){let e=_f[t];e===void 0&&(e=new Int32Array(t),_f[t]=e);for(let i=0;i!==t;++i)e[i]=n.allocateTextureUnit();return e}function fx(n,t){let e=this.cache;e[0]!==t&&(n.uniform1f(this.addr,t),e[0]=t)}function px(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(n.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(qe(e,t))return;n.uniform2fv(this.addr,t),Ye(e,t)}}function mx(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(n.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(n.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(qe(e,t))return;n.uniform3fv(this.addr,t),Ye(e,t)}}function gx(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(n.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(qe(e,t))return;n.uniform4fv(this.addr,t),Ye(e,t)}}function yx(n,t){let e=this.cache,i=t.elements;if(i===void 0){if(qe(e,t))return;n.uniformMatrix2fv(this.addr,!1,t),Ye(e,t)}else{if(qe(e,i))return;bf.set(i),n.uniformMatrix2fv(this.addr,!1,bf),Ye(e,i)}}function xx(n,t){let e=this.cache,i=t.elements;if(i===void 0){if(qe(e,t))return;n.uniformMatrix3fv(this.addr,!1,t),Ye(e,t)}else{if(qe(e,i))return;Mf.set(i),n.uniformMatrix3fv(this.addr,!1,Mf),Ye(e,i)}}function _x(n,t){let e=this.cache,i=t.elements;if(i===void 0){if(qe(e,t))return;n.uniformMatrix4fv(this.addr,!1,t),Ye(e,t)}else{if(qe(e,i))return;vf.set(i),n.uniformMatrix4fv(this.addr,!1,vf),Ye(e,i)}}function vx(n,t){let e=this.cache;t=Number(t),e[0]!==t&&(n.uniform1i(this.addr,t),e[0]=t)}function Mx(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(n.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(qe(e,t))return;n.uniform2iv(this.addr,t),Ye(e,t)}}function bx(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(n.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(qe(e,t))return;n.uniform3iv(this.addr,t),Ye(e,t)}}function Sx(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(n.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(qe(e,t))return;n.uniform4iv(this.addr,t),Ye(e,t)}}function Tx(n,t){let e=this.cache;e[0]!==t&&(n.uniform1ui(this.addr,t),e[0]=t)}function wx(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(n.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(qe(e,t))return;n.uniform2uiv(this.addr,t),Ye(e,t)}}function Ax(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(n.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(qe(e,t))return;n.uniform3uiv(this.addr,t),Ye(e,t)}}function Ex(n,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(n.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(qe(e,t))return;n.uniform4uiv(this.addr,t),Ye(e,t)}}function ql(n){return n.version===0&&(n.compareFunction=Oc,n.needsUpdate=!0),n}function kx(n,t,e){let i=this.cache,s=e.allocateTextureUnit();i[0]!==s&&(n.uniform1i(this.addr,s),i[0]=s);let r;this.type===n.SAMPLER_2D_SHADOW?r=ql(Bf):r=Of,e.setTexture2D(t||r,s)}function Rx(n,t,e){let i=this.cache,s=e.allocateTextureUnit();i[0]!==s&&(n.uniform1i(this.addr,s),i[0]=s),e.setTexture3D(t||Hf,s)}function Cx(n,t,e){let i=this.cache,s=e.allocateTextureUnit();i[0]!==s&&(n.uniform1i(this.addr,s),i[0]=s);let r;this.type===n.SAMPLER_CUBE_SHADOW?r=ql(Gf):r=Wf,e.setTextureCube(t||r,s)}function Ix(n,t,e){let i=this.cache,s=e.allocateTextureUnit();i[0]!==s&&(n.uniform1i(this.addr,s),i[0]=s),e.setTexture2DArray(t||Vf,s)}function Px(n){switch(n){case 5126:return fx;case 35664:return px;case 35665:return mx;case 35666:return gx;case 35674:return yx;case 35675:return xx;case 35676:return _x;case 5124:case 35670:return vx;case 35667:case 35671:return Mx;case 35668:case 35672:return bx;case 35669:case 35673:return Sx;case 5125:return Tx;case 36294:return wx;case 36295:return Ax;case 36296:return Ex;case 35678:case 36198:case 36298:case 36306:case 35682:return kx;case 35679:case 36299:case 36307:return Rx;case 35680:case 36300:case 36308:case 36293:return Cx;case 36289:case 36303:case 36311:case 36292:return Ix}}function Lx(n,t){n.uniform1fv(this.addr,t)}function zx(n,t){let e=hr(t,this.size,2);n.uniform2fv(this.addr,e)}function Dx(n,t){let e=hr(t,this.size,3);n.uniform3fv(this.addr,e)}function Nx(n,t){let e=hr(t,this.size,4);n.uniform4fv(this.addr,e)}function Ux(n,t){let e=hr(t,this.size,4);n.uniformMatrix2fv(this.addr,!1,e)}function Fx(n,t){let e=hr(t,this.size,9);n.uniformMatrix3fv(this.addr,!1,e)}function Ox(n,t){let e=hr(t,this.size,16);n.uniformMatrix4fv(this.addr,!1,e)}function Bx(n,t){n.uniform1iv(this.addr,t)}function Gx(n,t){n.uniform2iv(this.addr,t)}function Vx(n,t){n.uniform3iv(this.addr,t)}function Hx(n,t){n.uniform4iv(this.addr,t)}function Wx(n,t){n.uniform1uiv(this.addr,t)}function Xx(n,t){n.uniform2uiv(this.addr,t)}function qx(n,t){n.uniform3uiv(this.addr,t)}function Yx(n,t){n.uniform4uiv(this.addr,t)}function Kx(n,t,e){let i=this.cache,s=t.length,r=Xl(e,s);qe(i,r)||(n.uniform1iv(this.addr,r),Ye(i,r));let a;this.type===n.SAMPLER_2D_SHADOW?a=ql(Bf):a=Of;for(let o=0;o!==s;++o)e.setTexture2D(t[o]||a,r[o])}function $x(n,t,e){let i=this.cache,s=t.length,r=Xl(e,s);qe(i,r)||(n.uniform1iv(this.addr,r),Ye(i,r));for(let a=0;a!==s;++a)e.setTexture3D(t[a]||Hf,r[a])}function Zx(n,t,e){let i=this.cache,s=t.length,r=Xl(e,s);qe(i,r)||(n.uniform1iv(this.addr,r),Ye(i,r));let a;this.type===n.SAMPLER_CUBE_SHADOW?a=ql(Gf):a=Wf;for(let o=0;o!==s;++o)e.setTextureCube(t[o]||a,r[o])}function Jx(n,t,e){let i=this.cache,s=t.length,r=Xl(e,s);qe(i,r)||(n.uniform1iv(this.addr,r),Ye(i,r));for(let a=0;a!==s;++a)e.setTexture2DArray(t[a]||Vf,r[a])}function jx(n){switch(n){case 5126:return Lx;case 35664:return zx;case 35665:return Dx;case 35666:return Nx;case 35674:return Ux;case 35675:return Fx;case 35676:return Ox;case 5124:case 35670:return Bx;case 35667:case 35671:return Gx;case 35668:case 35672:return Vx;case 35669:case 35673:return Hx;case 5125:return Wx;case 36294:return Xx;case 36295:return qx;case 36296:return Yx;case 35678:case 36198:case 36298:case 36306:case 35682:return Kx;case 35679:case 36299:case 36307:return $x;case 35680:case 36300:case 36308:case 36293:return Zx;case 36289:case 36303:case 36311:case 36292:return Jx}}var jc=class{constructor(t,e,i){this.id=t,this.addr=i,this.cache=[],this.type=e.type,this.setValue=Px(e.type)}},Qc=class{constructor(t,e,i){this.id=t,this.addr=i,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=jx(e.type)}},tu=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,i){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(t,e[o.id],i)}}},$c=/(\w+)(\])?(\[|\.)?/g;function Sf(n,t){n.seq.push(t),n.map[t.id]=t}function Qx(n,t,e){let i=n.name,s=i.length;for($c.lastIndex=0;;){let r=$c.exec(i),a=$c.lastIndex,o=r[1],l=r[2]==="]",h=r[3];if(l&&(o=o|0),h===void 0||h==="["&&a+2===s){Sf(e,h===void 0?new jc(o,n,t):new Qc(o,n,t));break}else{let f=e.map[o];f===void 0&&(f=new tu(o),Sf(e,f)),e=f}}}var or=class{constructor(t,e){this.seq=[],this.map={};let i=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let a=0;a<i;++a){let o=t.getActiveUniform(e,a),l=t.getUniformLocation(e,o.name);Qx(o,l,this)}let s=[],r=[];for(let a of this.seq)a.type===t.SAMPLER_2D_SHADOW||a.type===t.SAMPLER_CUBE_SHADOW||a.type===t.SAMPLER_2D_ARRAY_SHADOW?s.push(a):r.push(a);s.length>0&&(this.seq=s.concat(r))}setValue(t,e,i,s){let r=this.map[e];r!==void 0&&r.setValue(t,i,s)}setOptional(t,e,i){let s=e[i];s!==void 0&&this.setValue(t,i,s)}static upload(t,e,i,s){for(let r=0,a=e.length;r!==a;++r){let o=e[r],l=i[o.id];l.needsUpdate!==!1&&o.setValue(t,l.value,s)}}static seqWithValue(t,e){let i=[];for(let s=0,r=t.length;s!==r;++s){let a=t[s];a.id in e&&i.push(a)}return i}};function Tf(n,t,e){let i=n.createShader(t);return n.shaderSource(i,e),n.compileShader(i),i}var t_=37297,e_=0;function i_(n,t){let e=n.split(`
`),i=[],s=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let a=s;a<r;a++){let o=a+1;i.push(`${o===t?">":" "} ${o}: ${e[a]}`)}return i.join(`
`)}var wf=new Kt;function n_(n){ce._getMatrix(wf,ce.workingColorSpace,n);let t=`mat3( ${wf.elements.map(e=>e.toFixed(4))} )`;switch(ce.getTransfer(n)){case Ur:return[t,"LinearTransferOETF"];case ye:return[t,"sRGBTransferOETF"];default:return Wt("WebGLProgram: Unsupported color space: ",n),[t,"LinearTransferOETF"]}}function Af(n,t,e){let i=n.getShaderParameter(t,n.COMPILE_STATUS),r=(n.getShaderInfoLog(t)||"").trim();if(i&&r==="")return"";let a=/ERROR: 0:(\d+)/.exec(r);if(a){let o=parseInt(a[1]);return e.toUpperCase()+`

`+r+`

`+i_(n.getShaderSource(t),o)}else return r}function s_(n,t){let e=n_(t);return[`vec4 ${n}( vec4 value ) {`,`	return ${e[1]}( vec4( ${e[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var r_={[Mc]:"Linear",[bc]:"Reinhard",[Sc]:"Cineon",[Tc]:"ACESFilmic",[Ac]:"AgX",[Ec]:"Neutral",[wc]:"Custom"};function a_(n,t){let e=r_[t];return e===void 0?(Wt("WebGLProgram: Unsupported toneMapping:",t),"vec3 "+n+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+n+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}var Bl=new z;function o_(){ce.getLuminanceCoefficients(Bl);let n=Bl.x.toFixed(4),t=Bl.y.toFixed(4),e=Bl.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${n}, ${t}, ${e} );`,"	return dot( weights, rgb );","}"].join(`
`)}function l_(n){return[n.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",n.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(va).join(`
`)}function h_(n){let t=[];for(let e in n){let i=n[e];i!==!1&&t.push("#define "+e+" "+i)}return t.join(`
`)}function c_(n,t){let e={},i=n.getProgramParameter(t,n.ACTIVE_ATTRIBUTES);for(let s=0;s<i;s++){let r=n.getActiveAttrib(t,s),a=r.name,o=1;r.type===n.FLOAT_MAT2&&(o=2),r.type===n.FLOAT_MAT3&&(o=3),r.type===n.FLOAT_MAT4&&(o=4),e[a]={type:r.type,location:n.getAttribLocation(t,a),locationSize:o}}return e}function va(n){return n!==""}function Ef(n,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return n.replace(/NUM_SUN_LIGHTS/g,t.numSunLights).replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,t.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,t.numLightProbeGrids)}function kf(n,t){return n.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var u_=/^[ \t]*#include +<([\w\d./]+)>/gm;function eu(n){return n.replace(u_,d_)}function d_(n,t){let e=jt[t];if(e===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+t+">");return eu(e)}var f_=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function Rf(n){return n.replace(f_,p_)}function p_(n,t,e,i){let s="";for(let r=parseInt(t);r<parseInt(e);r++)s+=i.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Cf(n){let t=`precision ${n.precision} float;
	precision ${n.precision} int;
	precision ${n.precision} sampler2D;
	precision ${n.precision} samplerCube;
	precision ${n.precision} sampler3D;
	precision ${n.precision} sampler2DArray;
	precision ${n.precision} sampler2DShadow;
	precision ${n.precision} samplerCubeShadow;
	precision ${n.precision} sampler2DArrayShadow;
	precision ${n.precision} isampler2D;
	precision ${n.precision} isampler3D;
	precision ${n.precision} isamplerCube;
	precision ${n.precision} isampler2DArray;
	precision ${n.precision} usampler2D;
	precision ${n.precision} usampler3D;
	precision ${n.precision} usamplerCube;
	precision ${n.precision} usampler2DArray;
	`;return n.precision==="highp"?t+=`
#define HIGH_PRECISION`:n.precision==="mediump"?t+=`
#define MEDIUM_PRECISION`:n.precision==="lowp"&&(t+=`
#define LOW_PRECISION`),t}var m_={[oa]:"SHADOWMAP_TYPE_PCF",[ir]:"SHADOWMAP_TYPE_VSM"};function g_(n){return m_[n.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var y_={[Wn]:"ENVMAP_MODE_REFRACTION"};function x_(n){return n.envMap===!1?"ENVMAP_MODE_REFLECTION":y_[n.envMapMode]||"ENVMAP_MODE_REFLECTION"}var __={[vc]:"ENVMAP_BLENDING_MULTIPLY",[Hd]:"ENVMAP_BLENDING_MIX",[Wd]:"ENVMAP_BLENDING_ADD"};function v_(n){return n.envMap===!1?"ENVMAP_BLENDING_NONE":__[n.combine]||"ENVMAP_BLENDING_NONE"}function M_(n,t,e,i){let s=n.getContext(),r=e.defines,a=e.vertexShader,o=e.fragmentShader,l=g_(e),h=e.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",u=x_(e),f=v_(e),c=l_(e),d=h_(r),p=s.createProgram(),x,m,g=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(x=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d].filter(va).join(`
`),x.length>0&&(x+=`
`),m=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d].filter(va).join(`
`),m.length>0&&(m+=`
`)):(x=[Cf(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.batchingColor?"#define USE_BATCHING_COLOR":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.instancingMorph?"#define USE_INSTANCING_MORPH":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+u:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+e.diffuseRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexNormals?"#define HAS_NORMAL":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(va).join(`
`),m=[Cf(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+h:"",e.envMap?"#define "+u:"",e.envMap?"#define "+f:"",e.envMapPMREM?"#define ENVMAP_MAX_LOD "+e.envMapMaxLod+".0":"",e.envMapPMREM?"#define ENVMAP_SIZE "+e.envMapSize+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.dispersion?"#define USE_DISPERSION":"",e.retroreflection?"#define USE_RETROREFLECTION":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor?"#define USE_COLOR":"",e.vertexAlphas||e.batchingColor?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==Pi?"#define TONE_MAPPING":"",e.toneMapping!==Pi?jt.tonemapping_pars_fragment:"",e.toneMapping!==Pi?a_("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",jt.colorspace_pars_fragment,s_("linearToOutputTexel",e.outputColorSpace),o_(),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(va).join(`
`)),a=eu(a),a=Ef(a,e),a=kf(a,e),o=eu(o),o=Ef(o,e),o=kf(o,e),a=Rf(a),o=Rf(o),e.isRawShaderMaterial!==!0&&(g=`#version 300 es
`,x=[c,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+x,m=["#define varying in",e.glslVersion===Gc?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===Gc?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+m);let _=g+x+a,b=g+m+o,v=Tf(s,s.VERTEX_SHADER,_),A=Tf(s,s.FRAGMENT_SHADER,b);s.attachShader(p,v),s.attachShader(p,A),e.index0AttributeName!==void 0?s.bindAttribLocation(p,0,e.index0AttributeName):e.hasPositionAttribute===!0&&s.bindAttribLocation(p,0,"position"),s.linkProgram(p);function M(k){if(n.debug.checkShaderErrors){let D=s.getProgramInfoLog(p)||"",U=s.getShaderInfoLog(v)||"",L=s.getShaderInfoLog(A)||"",N=D.trim(),V=U.trim(),B=L.trim(),C=!0,W=!0;if(s.getProgramParameter(p,s.LINK_STATUS)===!1)if(C=!1,typeof n.debug.onShaderError=="function")n.debug.onShaderError(s,p,v,A);else{let H=Af(s,v,"vertex"),Z=Af(s,A,"fragment");Gt("WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(p,s.VALIDATE_STATUS)+`

Material Name: `+k.name+`
Material Type: `+k.type+`

Program Info Log: `+N+`
`+H+`
`+Z)}else N!==""?Wt("WebGLProgram: Program Info Log:",N):(V===""||B==="")&&(W=!1);W&&(k.diagnostics={runnable:C,programLog:N,vertexShader:{log:V,prefix:x},fragmentShader:{log:B,prefix:m}})}s.deleteShader(v),s.deleteShader(A),y=new or(s,p),T=c_(s,p)}let y;this.getUniforms=function(){return y===void 0&&M(this),y};let T;this.getAttributes=function(){return T===void 0&&M(this),T};let I=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return I===!1&&(I=s.getProgramParameter(p,t_)),I},this.destroy=function(){i.releaseStatesOfProgram(this),s.deleteProgram(p),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=e_++,this.cacheKey=t,this.usedTimes=1,this.program=p,this.vertexShader=v,this.fragmentShader=A,this}var b_=0,iu=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t,e,i){let s=this._getShaderCacheForMaterial(t);return s.has(e)===!1&&(s.add(e),e.usedTimes++),s.has(i)===!1&&(s.add(i),i.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let i of e)i.usedTimes--,i.usedTimes===0&&this.shaderCache.delete(i.code);return this.materialCache.delete(t),this}getVertexShaderStage(t){return this._getShaderStage(t.vertexShader)}getFragmentShaderStage(t){return this._getShaderStage(t.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,i=e.get(t);return i===void 0&&(i=new Set,e.set(t,i)),i}_getShaderStage(t){let e=this.shaderCache,i=e.get(t);return i===void 0&&(i=new nu(t),e.set(t,i)),i}},nu=class{constructor(t){this.id=b_++,this.code=t,this.usedTimes=0}};function S_(n){return n===Xn||n===ya||n===xa}function T_(n,t,e,i,s,r){let a=new Br,o=new iu,l=new Set,h=[],u=new Map,f=i.logarithmicDepthBuffer,c={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function d(y){return l.add(y),y===0?"uv":`uv${y}`}function p(y,T,I,k,D,U){let L=k.fog,N=D.geometry,V=y.isMeshStandardMaterial||y.isMeshLambertMaterial||y.isMeshPhongMaterial?k.environment:null,B=y.isMeshStandardMaterial||y.isMeshLambertMaterial&&!y.envMap||y.isMeshPhongMaterial&&!y.envMap,C=t.get(y.envMap||V,B),W=c[y.type],H=i.precision;y.precision!==null&&(H=i.getMaxPrecision(y.precision),H!==y.precision&&Wt("WebGLProgram.getParameters:",y.precision,"not supported, using",H,"instead."));let Z=N.morphAttributes.position||N.morphAttributes.normal||N.morphAttributes.color,it=Z!==void 0?Z.length:0,at=0;N.morphAttributes.position!==void 0&&(at=1),N.morphAttributes.normal!==void 0&&(at=2),N.morphAttributes.color!==void 0&&(at=3);let Rt,K,ut,St;if(W){let bt=cn[W];Rt=bt.vertexShader,K=bt.fragmentShader}else{Rt=y.vertexShader,K=y.fragmentShader;let bt=o.getVertexShaderStage(y),Jt=o.getFragmentShaderStage(y);o.update(y,bt,Jt),ut=bt.id,St=Jt.id}let Lt=n.getRenderTarget(),mt=n.state.buffers.depth.getReversed(),Ut=D.isInstancedMesh===!0,xe=D.isBatchedMesh===!0,Ft=!!y.map,Vt=!!y.matcap,ne=!!C,tt=ne&&C.isPMREMTexture===!0,ct=!!y.aoMap,ot=!!y.lightMap,kt=!!y.bumpMap&&y.wireframe===!1,_t=!!y.normalMap,$t=!!y.displacementMap,Nt=!!y.emissiveMap,se=!!y.metalnessMap,le=!!y.roughnessMap,me=y.anisotropy>0,O=y.clearcoat>0,Ue=y.diffuseRoughness>0,re=y.dispersion>0,Me=y.retroreflectivity>0,dt=y.iridescence>0,ze=y.sheen>0,Bt=y.transmission>0,Yt=me&&!!y.anisotropyMap,E=O&&!!y.clearcoatMap,S=O&&!!y.clearcoatNormalMap,X=O&&!!y.clearcoatRoughnessMap,nt=Ue&&!!y.diffuseRoughnessMap,et=dt&&!!y.iridescenceMap,ft=dt&&!!y.iridescenceThicknessMap,gt=ze&&!!y.sheenColorMap,j=ze&&!!y.sheenRoughnessMap,Q=!!y.specularMap,pt=!!y.specularColorMap,Ct=!!y.specularIntensityMap,P=Bt&&!!y.transmissionMap,J=Bt&&!!y.thicknessMap,st=!!y.gradientMap,lt=!!y.alphaMap,vt=y.alphaTest>0,Mt=!!y.alphaHash,Ht=!!y.extensions,rt=Pi;y.toneMapped&&(Lt===null||Lt.isXRRenderTarget===!0)&&(rt=n.toneMapping);let Zt=tt?C.isCompressedCubeTexture?C.image[0].mipmaps:C.mipmaps:null,Dt={shaderID:W,shaderType:y.type,shaderName:y.name,vertexShader:Rt,fragmentShader:K,defines:y.defines,customVertexShaderID:ut,customFragmentShaderID:St,isRawShaderMaterial:y.isRawShaderMaterial===!0,glslVersion:y.glslVersion,precision:H,batching:xe,batchingColor:xe&&D._colorsTexture!==null,instancing:Ut,instancingColor:Ut&&D.instanceColor!==null,instancingMorph:Ut&&D.morphTexture!==null,outputColorSpace:Lt===null?n.outputColorSpace:Lt.isXRRenderTarget===!0?Lt.texture.colorSpace:ce.workingColorSpace,alphaToCoverage:!!y.alphaToCoverage,map:Ft,matcap:Vt,envMap:ne,envMapMode:ne&&C.mapping,envMapPMREM:tt,envMapMaxLod:tt?Zt.length-1:null,envMapSize:tt?Zt[0].width:null,aoMap:ct,lightMap:ot,bumpMap:kt,normalMap:_t,displacementMap:$t,emissiveMap:Nt,normalMapObjectSpace:_t&&y.normalMapType===Yd,normalMapTangentSpace:_t&&y.normalMapType===Nc,packedNormalMap:_t&&y.normalMapType===Nc&&S_(y.normalMap.format),metalnessMap:se,roughnessMap:le,anisotropy:me,anisotropyMap:Yt,clearcoat:O,clearcoatMap:E,clearcoatNormalMap:S,clearcoatRoughnessMap:X,diffuseRoughness:Ue,diffuseRoughnessMap:nt,dispersion:re,retroreflection:Me,iridescence:dt,iridescenceMap:et,iridescenceThicknessMap:ft,sheen:ze,sheenColorMap:gt,sheenRoughnessMap:j,specularMap:Q,specularColorMap:pt,specularIntensityMap:Ct,transmission:Bt,transmissionMap:P,thicknessMap:J,gradientMap:st,opaque:y.transparent===!1&&y.blending===nr&&y.alphaToCoverage===!1,alphaMap:lt,alphaTest:vt,alphaHash:Mt,combine:y.combine,mapUv:Ft&&d(y.map.channel),aoMapUv:ct&&d(y.aoMap.channel),lightMapUv:ot&&d(y.lightMap.channel),bumpMapUv:kt&&d(y.bumpMap.channel),normalMapUv:_t&&d(y.normalMap.channel),displacementMapUv:$t&&d(y.displacementMap.channel),emissiveMapUv:Nt&&d(y.emissiveMap.channel),metalnessMapUv:se&&d(y.metalnessMap.channel),roughnessMapUv:le&&d(y.roughnessMap.channel),anisotropyMapUv:Yt&&d(y.anisotropyMap.channel),clearcoatMapUv:E&&d(y.clearcoatMap.channel),clearcoatNormalMapUv:S&&d(y.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:X&&d(y.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:nt&&d(y.diffuseRoughnessMap.channel),iridescenceMapUv:et&&d(y.iridescenceMap.channel),iridescenceThicknessMapUv:ft&&d(y.iridescenceThicknessMap.channel),sheenColorMapUv:gt&&d(y.sheenColorMap.channel),sheenRoughnessMapUv:j&&d(y.sheenRoughnessMap.channel),specularMapUv:Q&&d(y.specularMap.channel),specularColorMapUv:pt&&d(y.specularColorMap.channel),specularIntensityMapUv:Ct&&d(y.specularIntensityMap.channel),transmissionMapUv:P&&d(y.transmissionMap.channel),thicknessMapUv:J&&d(y.thicknessMap.channel),alphaMapUv:lt&&d(y.alphaMap.channel),vertexTangents:!!N.attributes.tangent&&(_t||me),vertexNormals:!!N.attributes.normal,vertexColors:y.vertexColors,vertexAlphas:y.vertexColors===!0&&!!N.attributes.color&&N.attributes.color.itemSize===4,pointsUvs:D.isPoints===!0&&!!N.attributes.uv&&(Ft||lt),fog:!!L,useFog:y.fog===!0,fogExp2:!!L&&L.isFogExp2,flatShading:y.wireframe===!1&&(y.flatShading===!0||N.attributes.normal===void 0&&_t===!1&&(y.isMeshLambertMaterial||y.isMeshPhongMaterial||y.isMeshStandardMaterial||y.isMeshPhysicalMaterial)),sizeAttenuation:y.sizeAttenuation===!0,logarithmicDepthBuffer:f,reversedDepthBuffer:mt,skinning:D.isSkinnedMesh===!0,hasPositionAttribute:N.attributes.position!==void 0,morphTargets:N.morphAttributes.position!==void 0,morphNormals:N.morphAttributes.normal!==void 0,morphColors:N.morphAttributes.color!==void 0,morphTargetsCount:it,morphTextureStride:at,numSunLights:T.sun.length,numDirLights:T.directional.length,numPointLights:T.point.length,numSpotLights:T.spot.length,numSpotLightMaps:T.spotLightMap.length,numRectAreaLights:T.rectArea.length,numHemiLights:T.hemi.length,numSunLightShadows:T.sunShadowMap.length,numDirLightShadows:T.directionalShadowMap.length,numPointLightShadows:T.pointShadowMap.length,numSpotLightShadows:T.spotShadowMap.length,numSpotLightShadowsWithMaps:T.numSpotLightShadowsWithMaps,numLightProbeGrids:U.filter(bt=>bt.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:y.dithering,shadowMapEnabled:n.shadowMap.enabled&&I.length>0,shadowMapType:n.shadowMap.type,toneMapping:rt,decodeVideoTexture:Ft&&y.map.isVideoTexture===!0&&ce.getTransfer(y.map.colorSpace)===ye,decodeVideoTextureEmissive:Nt&&y.emissiveMap.isVideoTexture===!0&&ce.getTransfer(y.emissiveMap.colorSpace)===ye,premultipliedAlpha:y.premultipliedAlpha,doubleSided:y.side===Ii,flipSided:y.side===ti,useDepthPacking:y.depthPacking>=0,depthPacking:y.depthPacking||0,index0AttributeName:y.index0AttributeName,extensionClipCullDistance:Ht&&y.extensions.clipCullDistance===!0&&e.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Ht&&y.extensions.multiDraw===!0||xe)&&e.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:e.has("KHR_parallel_shader_compile"),customProgramCacheKey:y.customProgramCacheKey()};return Dt.vertexUv1s=l.has(1),Dt.vertexUv2s=l.has(2),Dt.vertexUv3s=l.has(3),l.clear(),Dt}function x(y){let T=[];if(y.shaderID?T.push(y.shaderID):(T.push(y.customVertexShaderID),T.push(y.customFragmentShaderID)),y.defines!==void 0)for(let I in y.defines)T.push(I),T.push(y.defines[I]);return y.isRawShaderMaterial===!1&&(m(T,y),g(T,y)),T.push(y.customProgramCacheKey),T.join()}function m(y,T){y.push(T.precision),y.push(T.outputColorSpace),y.push(T.envMapMode),y.push(T.envMapPMREM),y.push(T.envMapMaxLod),y.push(T.envMapSize),y.push(T.mapUv),y.push(T.alphaMapUv),y.push(T.lightMapUv),y.push(T.aoMapUv),y.push(T.bumpMapUv),y.push(T.normalMapUv),y.push(T.displacementMapUv),y.push(T.emissiveMapUv),y.push(T.metalnessMapUv),y.push(T.roughnessMapUv),y.push(T.anisotropyMapUv),y.push(T.clearcoatMapUv),y.push(T.clearcoatNormalMapUv),y.push(T.clearcoatRoughnessMapUv),y.push(T.diffuseRoughnessMapUv),y.push(T.iridescenceMapUv),y.push(T.iridescenceThicknessMapUv),y.push(T.sheenColorMapUv),y.push(T.sheenRoughnessMapUv),y.push(T.specularMapUv),y.push(T.specularColorMapUv),y.push(T.specularIntensityMapUv),y.push(T.transmissionMapUv),y.push(T.thicknessMapUv),y.push(T.combine),y.push(T.fogExp2),y.push(T.sizeAttenuation),y.push(T.morphTargetsCount),y.push(T.numSunLights),y.push(T.numDirLights),y.push(T.numPointLights),y.push(T.numSpotLights),y.push(T.numSpotLightMaps),y.push(T.numHemiLights),y.push(T.numRectAreaLights),y.push(T.numSunLightShadows),y.push(T.numDirLightShadows),y.push(T.numPointLightShadows),y.push(T.numSpotLightShadows),y.push(T.numSpotLightShadowsWithMaps),y.push(T.numLightProbeGrids),y.push(T.shadowMapType),y.push(T.toneMapping),y.push(T.numClippingPlanes),y.push(T.numClipIntersection),y.push(T.depthPacking)}function g(y,T){a.disableAll(),T.instancing&&a.enable(0),T.instancingColor&&a.enable(1),T.instancingMorph&&a.enable(2),T.matcap&&a.enable(3),T.envMap&&a.enable(4),T.normalMapObjectSpace&&a.enable(5),T.normalMapTangentSpace&&a.enable(6),T.clearcoat&&a.enable(7),T.iridescence&&a.enable(8),T.alphaTest&&a.enable(9),T.vertexColors&&a.enable(10),T.vertexAlphas&&a.enable(11),T.vertexUv1s&&a.enable(12),T.vertexUv2s&&a.enable(13),T.vertexUv3s&&a.enable(14),T.vertexTangents&&a.enable(15),T.anisotropy&&a.enable(16),T.alphaHash&&a.enable(17),T.batching&&a.enable(18),T.dispersion&&a.enable(19),T.retroreflection&&a.enable(24),T.diffuseRoughness&&a.enable(25),T.batchingColor&&a.enable(20),T.gradientMap&&a.enable(21),T.packedNormalMap&&a.enable(22),T.vertexNormals&&a.enable(23),y.push(a.mask),a.disableAll(),T.fog&&a.enable(0),T.useFog&&a.enable(1),T.flatShading&&a.enable(2),T.logarithmicDepthBuffer&&a.enable(3),T.reversedDepthBuffer&&a.enable(4),T.skinning&&a.enable(5),T.morphTargets&&a.enable(6),T.morphNormals&&a.enable(7),T.morphColors&&a.enable(8),T.premultipliedAlpha&&a.enable(9),T.shadowMapEnabled&&a.enable(10),T.doubleSided&&a.enable(11),T.flipSided&&a.enable(12),T.useDepthPacking&&a.enable(13),T.dithering&&a.enable(14),T.transmission&&a.enable(15),T.sheen&&a.enable(16),T.opaque&&a.enable(17),T.pointsUvs&&a.enable(18),T.decodeVideoTexture&&a.enable(19),T.decodeVideoTextureEmissive&&a.enable(20),T.alphaToCoverage&&a.enable(21),T.numLightProbeGrids>0&&a.enable(22),T.hasPositionAttribute&&a.enable(23),y.push(a.mask)}function _(y){let T=c[y.type],I;if(T){let k=cn[T];I=uf.clone(k.uniforms)}else I=y.uniforms;return I}function b(y,T){let I=u.get(T);return I!==void 0?++I.usedTimes:(I=new M_(n,T,y,s),h.push(I),u.set(T,I)),I}function v(y){if(--y.usedTimes===0){let T=h.indexOf(y);h[T]=h[h.length-1],h.pop(),u.delete(y.cacheKey),y.destroy()}}function A(y){o.remove(y)}function M(){o.dispose()}return{getParameters:p,getProgramCacheKey:x,getUniforms:_,acquireProgram:b,releaseProgram:v,releaseShaderCache:A,programs:h,dispose:M}}function w_(){let n=new WeakMap;function t(a){return n.has(a)}function e(a){let o=n.get(a);return o===void 0&&(o={},n.set(a,o)),o}function i(a){n.delete(a)}function s(a,o,l){n.get(a)[o]=l}function r(){n=new WeakMap}return{has:t,get:e,remove:i,update:s,dispose:r}}function A_(n,t){return n.groupOrder!==t.groupOrder?n.groupOrder-t.groupOrder:n.renderOrder!==t.renderOrder?n.renderOrder-t.renderOrder:n.material.id!==t.material.id?n.material.id-t.material.id:n.materialVariant!==t.materialVariant?n.materialVariant-t.materialVariant:n.z!==t.z?n.z-t.z:n.id-t.id}function If(n,t){return n.groupOrder!==t.groupOrder?n.groupOrder-t.groupOrder:n.renderOrder!==t.renderOrder?n.renderOrder-t.renderOrder:n.z!==t.z?t.z-n.z:n.id-t.id}function Pf(){let n=[],t=0,e=[],i=[],s=[];function r(){t=0,e.length=0,i.length=0,s.length=0}function a(c){let d=0;return c.isInstancedMesh&&(d+=2),c.isSkinnedMesh&&(d+=1),d}function o(c,d,p,x,m,g){let _=n[t];return _===void 0?(_={id:c.id,object:c,geometry:d,material:p,materialVariant:a(c),groupOrder:x,renderOrder:c.renderOrder,z:m,group:g},n[t]=_):(_.id=c.id,_.object=c,_.geometry=d,_.material=p,_.materialVariant=a(c),_.groupOrder=x,_.renderOrder=c.renderOrder,_.z=m,_.group=g),t++,_}function l(c,d,p,x,m,g,_){_.reversedDepth===!0&&(m=-m);let b=o(c,d,p,x,m,g);p.transmission>0?i.push(b):p.transparent===!0?s.push(b):e.push(b)}function h(c,d,p,x,m,g){let _=o(c,d,p,x,m,g);p.transmission>0?i.unshift(_):p.transparent===!0?s.unshift(_):e.unshift(_)}function u(c,d){e.length>1&&e.sort(c||A_),i.length>1&&i.sort(d||If),s.length>1&&s.sort(d||If)}function f(){for(let c=t,d=n.length;c<d;c++){let p=n[c];if(p.id===null)break;p.id=null,p.object=null,p.geometry=null,p.material=null,p.group=null}}return{opaque:e,transmissive:i,transparent:s,init:r,push:l,unshift:h,finish:f,sort:u}}function E_(){let n=new WeakMap;function t(i,s){let r=n.get(i),a;return r===void 0?(a=new Pf,n.set(i,[a])):s>=r.length?(a=new Pf,r.push(a)):a=r[s],a}function e(){n=new WeakMap}return{get:t,dispose:e}}function k_(){let n={};return{get:function(t){if(n[t.id]!==void 0)return n[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={direction:new z,color:new de};break;case"SpotLight":e={position:new z,direction:new z,color:new de,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new z,color:new de,distance:0,decay:0};break;case"HemisphereLight":e={direction:new z,skyColor:new de,groundColor:new de};break;case"RectAreaLight":e={color:new de,position:new z,halfWidth:new z,halfHeight:new z};break}return n[t.id]=e,e}}}function R_(){let n={};return{get:function(t){if(n[t.id]!==void 0)return n[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ht};break;case"SpotLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ht};break;case"PointLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ht,shadowCameraNear:1,shadowCameraFar:1e3};break}return n[t.id]=e,e}}}var C_=0;function I_(n,t){return(t.castShadow?2:0)-(n.castShadow?2:0)+(t.map?1:0)-(n.map?1:0)}function P_(n){let t=new k_,e=R_(),i={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},s=new z,r=new oe,a=new oe;function o(h){let u=0,f=0,c=0,d=0,p=0,x=0,m=0,g=0,_=0,b=0,v=0,A=0,M=0,y=0,T=0,I=0;h.sort(I_);for(let D=0,U=h.length;D<U;D++){let L=h[D],N=L.color,V=L.intensity,B=L.distance,C=null;if(L.shadow&&L.shadow.map&&(L.shadow.map.texture.format===Xn?C=L.shadow.map.texture:C=L.shadow.map.depthTexture||L.shadow.map.texture),L.isAmbientLight)u+=N.r*V,f+=N.g*V,c+=N.b*V;else if(L.isSunLight){let W=t.get(L);if(W.color.copy(L.color).multiplyScalar(L.intensity),L.castShadow){let H=L.shadow,Z=e.get(L);Z.shadowIntensity=H.intensity,Z.shadowBias=H.bias,Z.shadowNormalBias=H.normalBias,Z.shadowRadius=H.radius,Z.shadowMapSize.copy(H.mapSize).multiply(H.getFrameExtents()),i.sunShadow[p]=Z,i.sunShadowMap[p]=C;let it=H.getViewportCount();for(let at=0;at<it;at++)i.sunShadowMatrix[x+at]=H.getMatrix(at),i.sunShadowCascade[x+at]=H._cascadeData[at];x+=it,p++}i.sun[d]=W,d++}else if(L.isDirectionalLight){let W=t.get(L);if(W.color.copy(L.color).multiplyScalar(L.intensity),L.castShadow){let H=L.shadow,Z=e.get(L);Z.shadowIntensity=H.intensity,Z.shadowBias=H.bias,Z.shadowNormalBias=H.normalBias,Z.shadowRadius=H.radius,Z.shadowMapSize=H.mapSize,i.directionalShadow[m]=Z,i.directionalShadowMap[m]=C,i.directionalShadowMatrix[m]=L.shadow.matrix,A++}i.directional[m]=W,m++}else if(L.isSpotLight){let W=t.get(L);W.position.setFromMatrixPosition(L.matrixWorld),W.color.copy(N).multiplyScalar(V),W.distance=B,W.coneCos=Math.cos(L.angle),W.penumbraCos=Math.cos(L.angle*(1-L.penumbra)),W.decay=L.decay,i.spot[_]=W;let H=L.shadow;if(L.map&&(i.spotLightMap[T]=L.map,T++,H.updateMatrices(L),L.castShadow&&I++),i.spotLightMatrix[_]=H.matrix,L.castShadow){let Z=e.get(L);Z.shadowIntensity=H.intensity,Z.shadowBias=H.bias,Z.shadowNormalBias=H.normalBias,Z.shadowRadius=H.radius,Z.shadowMapSize=H.mapSize,i.spotShadow[_]=Z,i.spotShadowMap[_]=C,y++}_++}else if(L.isRectAreaLight){let W=t.get(L);W.color.copy(N).multiplyScalar(V),W.halfWidth.set(L.width*.5,0,0),W.halfHeight.set(0,L.height*.5,0),i.rectArea[b]=W,b++}else if(L.isPointLight){let W=t.get(L);if(W.color.copy(L.color).multiplyScalar(L.intensity),W.distance=L.distance,W.decay=L.decay,L.castShadow){let H=L.shadow,Z=e.get(L);Z.shadowIntensity=H.intensity,Z.shadowBias=H.bias,Z.shadowNormalBias=H.normalBias,Z.shadowRadius=H.radius,Z.shadowMapSize=H.mapSize,Z.shadowCameraNear=H.camera.near,Z.shadowCameraFar=H.camera.far,i.pointShadow[g]=Z,i.pointShadowMap[g]=C,i.pointShadowMatrix[g]=L.shadow.matrix,M++}i.point[g]=W,g++}else if(L.isHemisphereLight){let W=t.get(L);W.skyColor.copy(L.color).multiplyScalar(V),W.groundColor.copy(L.groundColor).multiplyScalar(V),i.hemi[v]=W,v++}}b>0&&(n.has("OES_texture_float_linear")===!0?(i.rectAreaLTC1=Tt.LTC_FLOAT_1,i.rectAreaLTC2=Tt.LTC_FLOAT_2):(i.rectAreaLTC1=Tt.LTC_HALF_1,i.rectAreaLTC2=Tt.LTC_HALF_2)),i.ambient[0]=u,i.ambient[1]=f,i.ambient[2]=c;let k=i.hash;(k.sunLength!==d||k.directionalLength!==m||k.pointLength!==g||k.spotLength!==_||k.rectAreaLength!==b||k.hemiLength!==v||k.numSunShadows!==p||k.numDirectionalShadows!==A||k.numPointShadows!==M||k.numSpotShadows!==y||k.numSpotMaps!==T)&&(i.sun.length=d,i.directional.length=m,i.spot.length=_,i.rectArea.length=b,i.point.length=g,i.hemi.length=v,i.sunShadow.length=p,i.sunShadowMap.length=p,i.sunShadowMatrix.length=x,i.sunShadowCascade.length=x,i.directionalShadow.length=A,i.directionalShadowMap.length=A,i.directionalShadowMatrix.length=A,i.pointShadow.length=M,i.pointShadowMap.length=M,i.pointShadowMatrix.length=M,i.spotShadow.length=y,i.spotShadowMap.length=y,i.spotLightMatrix.length=y+T-I,i.spotLightMap.length=T,i.numSpotLightShadowsWithMaps=I,k.sunLength=d,k.directionalLength=m,k.pointLength=g,k.spotLength=_,k.rectAreaLength=b,k.hemiLength=v,k.numSunShadows=p,k.numDirectionalShadows=A,k.numPointShadows=M,k.numSpotShadows=y,k.numSpotMaps=T,i.version=C_++)}function l(h,u){let f=0,c=0,d=0,p=0,x=0,m=0,g=u.matrixWorldInverse;for(let _=0,b=h.length;_<b;_++){let v=h[_];if(v.isSunLight){let A=i.sun[f];A.direction.setFromMatrixPosition(v.matrixWorld),A.direction.transformDirection(g),f++}else if(v.isDirectionalLight){let A=i.directional[c];A.direction.setFromMatrixPosition(v.matrixWorld),s.setFromMatrixPosition(v.target.matrixWorld),A.direction.sub(s),A.direction.transformDirection(g),c++}else if(v.isSpotLight){let A=i.spot[p];A.position.setFromMatrixPosition(v.matrixWorld),A.position.applyMatrix4(g),A.direction.setFromMatrixPosition(v.matrixWorld),s.setFromMatrixPosition(v.target.matrixWorld),A.direction.sub(s),A.direction.transformDirection(g),p++}else if(v.isRectAreaLight){let A=i.rectArea[x];A.position.setFromMatrixPosition(v.matrixWorld),A.position.applyMatrix4(g),a.identity(),r.copy(v.matrixWorld),r.premultiply(g),a.extractRotation(r),A.halfWidth.set(v.width*.5,0,0),A.halfHeight.set(0,v.height*.5,0),A.halfWidth.applyMatrix4(a),A.halfHeight.applyMatrix4(a),x++}else if(v.isPointLight){let A=i.point[d];A.position.setFromMatrixPosition(v.matrixWorld),A.position.applyMatrix4(g),d++}else if(v.isHemisphereLight){let A=i.hemi[m];A.direction.setFromMatrixPosition(v.matrixWorld),A.direction.transformDirection(g),m++}}}return{setup:o,setupView:l,state:i}}function Lf(n){let t=new P_(n),e=[],i=[],s=[];function r(f){u.camera=f,e.length=0,i.length=0,s.length=0}function a(f){f.isLightProbeGrid?s.push(f):e.push(f)}function o(f){i.push(f)}function l(){t.setup(e),s.sort((f,c)=>f.priority-c.priority||f.id-c.id)}function h(f){t.setupView(e,f)}let u={lightsArray:e,shadowsArray:i,lightProbeGridArray:s,camera:null,lights:t,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:u,setupLights:l,setupLightsView:h,pushLight:a,pushShadow:o}}function L_(n){let t=new WeakMap;function e(s,r=0){let a=t.get(s),o;return a===void 0?(o=new Lf(n),t.set(s,[o])):r>=a.length?(o=new Lf(n),a.push(o)):o=a[r],o}function i(){t=new WeakMap}return{get:e,dispose:i}}var z_=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,D_=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,N_=[new z(1,0,0),new z(-1,0,0),new z(0,1,0),new z(0,-1,0),new z(0,0,1),new z(0,0,-1)],U_=[new z(0,-1,0),new z(0,-1,0),new z(0,0,1),new z(0,0,-1),new z(0,-1,0),new z(0,-1,0)],zf=new oe,_a=new z,Zc=new z;function F_(n,t,e){let i=new cs,s=new ht,r=new ht,a=new _e,o=new Bo,l=new Go,h={},u=e.maxTextureSize,f={[on]:ti,[ti]:on,[Ii]:Ii},c=new Ge({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new ht},radius:{value:4}},vertexShader:z_,fragmentShader:D_}),d=c.clone();d.defines.HORIZONTAL_PASS=1;let p=new Xe;p.setAttribute("position",new Je(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let x=new ve(p,c),m=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=oa;let g=this.type;this.render=function(M,y,T){if(m.enabled===!1||m.autoUpdate===!1&&m.needsUpdate===!1||M.length===0)return;this.type===Ad&&(Wt("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=oa);let I=n.getRenderTarget(),k=n.getActiveCubeFace(),D=n.getActiveMipmapLevel(),U=n.state;U.setBlending(ps),U.buffers.depth.getReversed()===!0?U.buffers.color.setClear(0,0,0,0):U.buffers.color.setClear(1,1,1,1),U.buffers.depth.setTest(!0),U.setScissorTest(!1);let L=g!==this.type;L&&y.traverse(function(N){N.material&&(Array.isArray(N.material)?N.material.forEach(V=>V.needsUpdate=!0):N.material.needsUpdate=!0)});for(let N=0,V=M.length;N<V;N++){let B=M[N],C=B.shadow;if(C===void 0){Wt("WebGLShadowMap:",B,"has no shadow.");continue}if(C.autoUpdate===!1&&C.needsUpdate===!1)continue;s.copy(C.mapSize);let W=C.getFrameExtents();s.multiply(W),r.copy(C.mapSize),(s.x>u||s.y>u)&&(s.x>u&&(r.x=Math.floor(u/W.x),s.x=r.x*W.x,C.mapSize.x=r.x),s.y>u&&(r.y=Math.floor(u/W.y),s.y=r.y*W.y,C.mapSize.y=r.y));let H=n.state.buffers.depth.getReversed();if(C.camera._reversedDepth=H,C.map===null||L===!0){if(C.map!==null&&(C.map.depthTexture!==null&&(C.map.depthTexture.dispose(),C.map.depthTexture=null),C.map.dispose()),this.type===ir){if(B.isPointLight){Wt("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}C.map=new xi(s.x,s.y,{format:Xn,type:Hi,minFilter:Qe,magFilter:Qe,generateMipmaps:!1}),C.map.texture.name=B.name+".shadowMap",C.map.depthTexture=new _n(s.x,s.y,Ti),C.map.depthTexture.name=B.name+".shadowMapDepth",C.map.depthTexture.format=en,C.map.depthTexture.compareFunction=null,C.map.depthTexture.minFilter=Pe,C.map.depthTexture.magFilter=Pe}else B.isPointLight?(C.map=new Ma(s.x),C.map.depthTexture=new Yr(s.x,Vi)):(C.map=new xi(s.x,s.y),C.map.depthTexture=new _n(s.x,s.y,Vi)),C.map.depthTexture.name=B.name+".shadowMap",C.map.depthTexture.format=en,this.type===oa?(C.map.depthTexture.compareFunction=H?Fc:Uc,C.map.depthTexture.minFilter=Qe,C.map.depthTexture.magFilter=Qe):(C.map.depthTexture.compareFunction=null,C.map.depthTexture.minFilter=Pe,C.map.depthTexture.magFilter=Pe);C.camera.updateProjectionMatrix()}C.map.isWebGLCubeRenderTarget!==!0&&(C.map.width!==s.x||C.map.height!==s.y)&&C.map.setSize(s.x,s.y);let Z=C.map.isWebGLCubeRenderTarget?6:C.getViewportCount();B.isPointLight!==!0&&C.updateMatrices(B,T);let it=(C.camera.layers.mask&4294967294)!==0?C.camera.layers:T.layers;for(let at=0;at<Z;at++){let Rt=C.getCamera(at);if(B.isPointLight){let K=C.camera,ut=C.matrix,St=B.distance||K.far;St!==K.far&&(K.far=St,K.updateProjectionMatrix()),_a.setFromMatrixPosition(B.matrixWorld),K.position.copy(_a),Zc.copy(K.position),Zc.add(N_[at]),K.up.copy(U_[at]),K.lookAt(Zc),K.updateMatrixWorld(),ut.makeTranslation(-_a.x,-_a.y,-_a.z),zf.multiplyMatrices(K.projectionMatrix,K.matrixWorldInverse),C._frustum.setFromProjectionMatrix(zf,K.coordinateSystem,K.reversedDepth)}if(C.map.isWebGLCubeRenderTarget)n.setRenderTarget(C.map,at),n.clear();else{at===0&&(n.setRenderTarget(C.map),n.clear());let K=C.getViewport(at);a.set(r.x*K.x,r.y*K.y,r.x*K.z,r.y*K.w),U.viewport(a)}i=C.getFrustum(at),v(y,T,Rt,B,it,this.type)}C.isPointLightShadow!==!0&&this.type===ir&&_(C,T),C.needsUpdate=!1}g=this.type,m.needsUpdate=!1,n.setRenderTarget(I,k,D)};function _(M,y){let T=t.update(x);c.defines.VSM_SAMPLES!==M.blurSamples&&(c.defines.VSM_SAMPLES=M.blurSamples,d.defines.VSM_SAMPLES=M.blurSamples,c.needsUpdate=!0,d.needsUpdate=!0),M.mapPass===null?M.mapPass=new xi(s.x,s.y,{format:Xn,type:Hi}):(M.mapPass.width!==M.map.width||M.mapPass.height!==M.map.height)&&M.mapPass.setSize(M.map.width,M.map.height),c.uniforms.shadow_pass.value=M.map.depthTexture,c.uniforms.resolution.value.set(M.map.width,M.map.height),c.uniforms.radius.value=M.radius,n.setRenderTarget(M.mapPass),n.clear(),n.renderBufferDirect(y,null,T,c,x,null),d.uniforms.shadow_pass.value=M.mapPass.texture,d.uniforms.resolution.value.set(M.map.width,M.map.height),d.uniforms.radius.value=M.radius,n.setRenderTarget(M.map),n.clear(),n.renderBufferDirect(y,null,T,d,x,null)}function b(M,y,T,I){let k=null,D=T.isPointLight===!0?M.customDistanceMaterial:M.customDepthMaterial;if(D!==void 0)k=D;else if(k=T.isPointLight===!0?l:o,n.localClippingEnabled&&y.clipShadows===!0&&Array.isArray(y.clippingPlanes)&&y.clippingPlanes.length!==0||y.displacementMap&&y.displacementScale!==0||y.alphaMap&&y.alphaTest>0||y.map&&y.alphaTest>0||y.alphaToCoverage===!0){let U=k.uuid,L=y.uuid,N=h[U];N===void 0&&(N={},h[U]=N);let V=N[L];V===void 0&&(V=k.clone(),N[L]=V,y.addEventListener("dispose",A)),k=V}if(k.visible=y.visible,k.wireframe=y.wireframe,I===ir?k.side=y.shadowSide!==null?y.shadowSide:y.side:k.side=y.shadowSide!==null?y.shadowSide:f[y.side],k.alphaMap=y.alphaMap,k.alphaTest=y.alphaToCoverage===!0?.5:y.alphaTest,k.map=y.map,k.clipShadows=y.clipShadows,k.clippingPlanes=y.clippingPlanes,k.clipIntersection=y.clipIntersection,k.displacementMap=y.displacementMap,k.displacementScale=y.displacementScale,k.displacementBias=y.displacementBias,k.wireframeLinewidth=y.wireframeLinewidth,k.linewidth=y.linewidth,T.isPointLight===!0&&k.isMeshDistanceMaterial===!0){let U=n.properties.get(k);U.light=T}return k}function v(M,y,T,I,k,D){if(M.visible===!1)return;if(M.layers.test(k)&&(M.isMesh||M.isLine||M.isPoints)&&(M.castShadow||M.receiveShadow&&D===ir)&&(!M.frustumCulled||M.intersectsFrustum(i))){M.modelViewMatrix.multiplyMatrices(T.matrixWorldInverse,M.matrixWorld);let N=t.update(M),V=M.material;if(Array.isArray(V)){let B=N.groups;for(let C=0,W=B.length;C<W;C++){let H=B[C],Z=V[H.materialIndex];if(Z&&Z.visible){let it=b(M,Z,I,D);M.onBeforeShadow(n,M,y,T,N,it,H),n.renderBufferDirect(T,null,N,it,M,H),M.onAfterShadow(n,M,y,T,N,it,H)}}}else if(V.visible){let B=b(M,V,I,D);M.onBeforeShadow(n,M,y,T,N,B,null),n.renderBufferDirect(T,null,N,B,M,null),M.onAfterShadow(n,M,y,T,N,B,null)}}let L=M.children;for(let N=0,V=L.length;N<V;N++)v(L[N],y,T,I,k,D)}function A(M){M.target.removeEventListener("dispose",A);for(let T in h){let I=h[T],k=M.target.uuid;k in I&&(I[k].dispose(),delete I[k])}}}function O_(n,t){function e(){let P=!1,J=new _e,st=null,lt=new _e(0,0,0,0);return{setMask:function(vt){st!==vt&&!P&&(n.colorMask(vt,vt,vt,vt),st=vt)},setLocked:function(vt){P=vt},setClear:function(vt,Mt,Ht,rt,Zt){Zt===!0&&(vt*=rt,Mt*=rt,Ht*=rt),J.set(vt,Mt,Ht,rt),lt.equals(J)===!1&&(n.clearColor(vt,Mt,Ht,rt),lt.copy(J))},reset:function(){P=!1,st=null,lt.set(-1,0,0,0)}}}function i(){let P=!1,J=!1,st=null,lt=null,vt=null;return{setReversed:function(Mt){if(J!==Mt){let Ht=t.get("EXT_clip_control");Mt?Ht.clipControlEXT(Ht.LOWER_LEFT_EXT,Ht.ZERO_TO_ONE_EXT):Ht.clipControlEXT(Ht.LOWER_LEFT_EXT,Ht.NEGATIVE_ONE_TO_ONE_EXT),J=Mt;let rt=vt;vt=null,this.setClear(rt)}},getReversed:function(){return J},setTest:function(Mt){Mt?mt(n.DEPTH_TEST):Ut(n.DEPTH_TEST)},setMask:function(Mt){st!==Mt&&!P&&(n.depthMask(Mt),st=Mt)},setFunc:function(Mt){if(J&&(Mt=rf[Mt]),lt!==Mt){switch(Mt){case xo:n.depthFunc(n.NEVER);break;case _o:n.depthFunc(n.ALWAYS);break;case vo:n.depthFunc(n.LESS);break;case Un:n.depthFunc(n.LEQUAL);break;case Mo:n.depthFunc(n.EQUAL);break;case bo:n.depthFunc(n.GEQUAL);break;case So:n.depthFunc(n.GREATER);break;case To:n.depthFunc(n.NOTEQUAL);break;default:n.depthFunc(n.LEQUAL)}lt=Mt}},setLocked:function(Mt){P=Mt},setClear:function(Mt){vt!==Mt&&(vt=Mt,J&&(Mt=1-Mt),n.clearDepth(Mt))},reset:function(){P=!1,st=null,lt=null,vt=null,J=!1}}}function s(){let P=!1,J=null,st=null,lt=null,vt=null,Mt=null,Ht=null,rt=null,Zt=null;return{setTest:function(Dt){P||(Dt?mt(n.STENCIL_TEST):Ut(n.STENCIL_TEST))},setMask:function(Dt){J!==Dt&&!P&&(n.stencilMask(Dt),J=Dt)},setFunc:function(Dt,bt,Jt){(st!==Dt||lt!==bt||vt!==Jt)&&(n.stencilFunc(Dt,bt,Jt),st=Dt,lt=bt,vt=Jt)},setOp:function(Dt,bt,Jt){(Mt!==Dt||Ht!==bt||rt!==Jt)&&(n.stencilOp(Dt,bt,Jt),Mt=Dt,Ht=bt,rt=Jt)},setLocked:function(Dt){P=Dt},setClear:function(Dt){Zt!==Dt&&(n.clearStencil(Dt),Zt=Dt)},reset:function(){P=!1,J=null,st=null,lt=null,vt=null,Mt=null,Ht=null,rt=null,Zt=null}}}let r=new e,a=new i,o=new s,l={},h=new WeakMap,u={},f={},c={},d=new WeakMap,p=[],x=null,m=!1,g=null,_=null,b=null,v=null,A=null,M=null,y=null,T=new de(0,0,0),I=0,k=!1,D=null,U=null,L=null,N=null,V=null,B=n.getParameter(n.MAX_COMBINED_TEXTURE_IMAGE_UNITS),C=!1,W=0,H=n.getParameter(n.VERSION);H.indexOf("WebGL")!==-1?(W=parseFloat(/^WebGL (\d)/.exec(H)[1]),C=W>=1):H.indexOf("OpenGL ES")!==-1&&(W=parseFloat(/^OpenGL ES (\d)/.exec(H)[1]),C=W>=2);let Z=null,it={},at=n.getParameter(n.SCISSOR_BOX),Rt=n.getParameter(n.VIEWPORT),K=new _e().fromArray(at),ut=new _e().fromArray(Rt);function St(P,J,st,lt){let vt=new Uint8Array(4),Mt=n.createTexture();n.bindTexture(P,Mt),n.texParameteri(P,n.TEXTURE_MIN_FILTER,n.NEAREST),n.texParameteri(P,n.TEXTURE_MAG_FILTER,n.NEAREST);for(let Ht=0;Ht<st;Ht++)P===n.TEXTURE_3D||P===n.TEXTURE_2D_ARRAY?n.texImage3D(J,0,n.RGBA,1,1,lt,0,n.RGBA,n.UNSIGNED_BYTE,vt):n.texImage2D(J+Ht,0,n.RGBA,1,1,0,n.RGBA,n.UNSIGNED_BYTE,vt);return Mt}let Lt={};Lt[n.TEXTURE_2D]=St(n.TEXTURE_2D,n.TEXTURE_2D,1),Lt[n.TEXTURE_CUBE_MAP]=St(n.TEXTURE_CUBE_MAP,n.TEXTURE_CUBE_MAP_POSITIVE_X,6),Lt[n.TEXTURE_2D_ARRAY]=St(n.TEXTURE_2D_ARRAY,n.TEXTURE_2D_ARRAY,1,1),Lt[n.TEXTURE_3D]=St(n.TEXTURE_3D,n.TEXTURE_3D,1,1),r.setClear(0,0,0,1),a.setClear(1),o.setClear(0),mt(n.DEPTH_TEST),a.setFunc(Un),_t(!1),$t(gc),mt(n.CULL_FACE),ot(ps);function mt(P){u[P]!==!0&&(n.enable(P),u[P]=!0)}function Ut(P){u[P]!==!1&&(n.disable(P),u[P]=!1)}function xe(P,J){return P===n.FRAMEBUFFER?c[n.DRAW_FRAMEBUFFER]===J&&c[n.READ_FRAMEBUFFER]===J?!1:(n.bindFramebuffer(n.FRAMEBUFFER,J),c[n.DRAW_FRAMEBUFFER]=J,c[n.READ_FRAMEBUFFER]=J,!0):c[P]===J?!1:(n.bindFramebuffer(P,J),c[P]=J,!0)}function Ft(P){return P===n.FRAMEBUFFER&&(P=n.DRAW_FRAMEBUFFER),c[P]||null}function Vt(P,J){let st=p,lt=!1;if(P){st=d.get(J),st===void 0&&(st=[],d.set(J,st));let vt=P.textures;if(st.length!==vt.length||st[0]!==n.COLOR_ATTACHMENT0){for(let Mt=0,Ht=vt.length;Mt<Ht;Mt++)st[Mt]=n.COLOR_ATTACHMENT0+Mt;st.length=vt.length,lt=!0}}else st[0]!==n.BACK&&(st[0]=n.BACK,lt=!0);lt&&n.drawBuffers(st)}function ne(P){return x!==P?(n.useProgram(P),x=P,!0):!1}let tt={[ms]:n.FUNC_ADD,[Ed]:n.FUNC_SUBTRACT,[kd]:n.FUNC_REVERSE_SUBTRACT};tt[Rd]=n.MIN,tt[Cd]=n.MAX;let ct={[Id]:n.ZERO,[sr]:n.ONE,[Pd]:n.SRC_COLOR,[_c]:n.SRC_ALPHA,[Fd]:n.SRC_ALPHA_SATURATE,[Nd]:n.DST_COLOR,[zd]:n.DST_ALPHA,[Ld]:n.ONE_MINUS_SRC_COLOR,[ca]:n.ONE_MINUS_SRC_ALPHA,[Ud]:n.ONE_MINUS_DST_COLOR,[Dd]:n.ONE_MINUS_DST_ALPHA,[Od]:n.CONSTANT_COLOR,[Bd]:n.ONE_MINUS_CONSTANT_COLOR,[Gd]:n.CONSTANT_ALPHA,[Vd]:n.ONE_MINUS_CONSTANT_ALPHA};function ot(P,J,st,lt,vt,Mt,Ht,rt,Zt,Dt){if(P===ps){m===!0&&(Ut(n.BLEND),m=!1);return}if(m===!1&&(mt(n.BLEND),m=!0),P!==ha){if(P!==g||Dt!==k){if((_!==ms||A!==ms)&&(n.blendEquation(n.FUNC_ADD),_=ms,A=ms),Dt)switch(P){case nr:n.blendFuncSeparate(n.ONE,n.ONE_MINUS_SRC_ALPHA,n.ONE,n.ONE_MINUS_SRC_ALPHA);break;case la:n.blendFunc(n.ONE,n.ONE);break;case yc:n.blendFuncSeparate(n.ZERO,n.ONE_MINUS_SRC_COLOR,n.ZERO,n.ONE);break;case xc:n.blendFuncSeparate(n.DST_COLOR,n.ONE_MINUS_SRC_ALPHA,n.ZERO,n.ONE);break;default:Gt("WebGLState: Invalid blending: ",P);break}else switch(P){case nr:n.blendFuncSeparate(n.SRC_ALPHA,n.ONE_MINUS_SRC_ALPHA,n.ONE,n.ONE_MINUS_SRC_ALPHA);break;case la:n.blendFuncSeparate(n.SRC_ALPHA,n.ONE,n.ONE,n.ONE);break;case yc:Gt("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case xc:Gt("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:Gt("WebGLState: Invalid blending: ",P);break}b=null,v=null,M=null,y=null,T.set(0,0,0),I=0,g=P,k=Dt}return}vt=vt||J,Mt=Mt||st,Ht=Ht||lt,(J!==_||vt!==A)&&(n.blendEquationSeparate(tt[J],tt[vt]),_=J,A=vt),(st!==b||lt!==v||Mt!==M||Ht!==y)&&(n.blendFuncSeparate(ct[st],ct[lt],ct[Mt],ct[Ht]),b=st,v=lt,M=Mt,y=Ht),(rt.equals(T)===!1||Zt!==I)&&(n.blendColor(rt.r,rt.g,rt.b,Zt),T.copy(rt),I=Zt),g=P,k=!1}function kt(P,J){P.side===Ii?Ut(n.CULL_FACE):mt(n.CULL_FACE);let st=P.side===ti;J&&(st=!st),_t(st),P.blending===nr&&P.transparent===!1?ot(ps):ot(P.blending,P.blendEquation,P.blendSrc,P.blendDst,P.blendEquationAlpha,P.blendSrcAlpha,P.blendDstAlpha,P.blendColor,P.blendAlpha,P.premultipliedAlpha),a.setFunc(P.depthFunc),a.setTest(P.depthTest),a.setMask(P.depthWrite),r.setMask(P.colorWrite);let lt=P.stencilWrite;o.setTest(lt),lt&&(o.setMask(P.stencilWriteMask),o.setFunc(P.stencilFunc,P.stencilRef,P.stencilFuncMask),o.setOp(P.stencilFail,P.stencilZFail,P.stencilZPass)),se(P.polygonOffset,P.polygonOffsetFactor,P.polygonOffsetUnits),P.alphaToCoverage===!0?mt(n.SAMPLE_ALPHA_TO_COVERAGE):Ut(n.SAMPLE_ALPHA_TO_COVERAGE)}function _t(P){D!==P&&(P?n.frontFace(n.CW):n.frontFace(n.CCW),D=P)}function $t(P){P!==Td?(mt(n.CULL_FACE),P!==U&&(P===gc?n.cullFace(n.BACK):P===wd?n.cullFace(n.FRONT):n.cullFace(n.FRONT_AND_BACK))):Ut(n.CULL_FACE),U=P}function Nt(P){P!==L&&(C&&n.lineWidth(P),L=P)}function se(P,J,st){P?(mt(n.POLYGON_OFFSET_FILL),(N!==J||V!==st)&&(N=J,V=st,a.getReversed()&&(J=-J,st=-st),n.polygonOffset(J,st))):Ut(n.POLYGON_OFFSET_FILL)}function le(P){P?mt(n.SCISSOR_TEST):Ut(n.SCISSOR_TEST)}function me(P){P===void 0&&(P=n.TEXTURE0+B-1),Z!==P&&(n.activeTexture(P),Z=P)}function O(P,J,st){st===void 0&&(Z===null?st=n.TEXTURE0+B-1:st=Z);let lt=it[st];lt===void 0&&(lt={type:void 0,texture:void 0},it[st]=lt),(lt.type!==P||lt.texture!==J)&&(Z!==st&&(n.activeTexture(st),Z=st),n.bindTexture(P,J||Lt[P]),lt.type=P,lt.texture=J)}function Ue(){let P=it[Z];P!==void 0&&P.type!==void 0&&(n.bindTexture(P.type,null),P.type=void 0,P.texture=void 0)}function re(){try{n.compressedTexImage2D(...arguments)}catch(P){Gt("WebGLState:",P)}}function Me(){try{n.compressedTexImage3D(...arguments)}catch(P){Gt("WebGLState:",P)}}function dt(){try{n.texSubImage2D(...arguments)}catch(P){Gt("WebGLState:",P)}}function ze(){try{n.texSubImage3D(...arguments)}catch(P){Gt("WebGLState:",P)}}function Bt(){try{n.compressedTexSubImage2D(...arguments)}catch(P){Gt("WebGLState:",P)}}function Yt(){try{n.compressedTexSubImage3D(...arguments)}catch(P){Gt("WebGLState:",P)}}function E(){try{n.texStorage2D(...arguments)}catch(P){Gt("WebGLState:",P)}}function S(){try{n.texStorage3D(...arguments)}catch(P){Gt("WebGLState:",P)}}function X(){try{n.texImage2D(...arguments)}catch(P){Gt("WebGLState:",P)}}function nt(){try{n.texImage3D(...arguments)}catch(P){Gt("WebGLState:",P)}}function et(P){return f[P]!==void 0?f[P]:n.getParameter(P)}function ft(P,J){f[P]!==J&&(n.pixelStorei(P,J),f[P]=J)}function gt(P){K.equals(P)===!1&&(n.scissor(P.x,P.y,P.z,P.w),K.copy(P))}function j(P){ut.equals(P)===!1&&(n.viewport(P.x,P.y,P.z,P.w),ut.copy(P))}function Q(P,J){let st=h.get(J);st===void 0&&(st=new WeakMap,h.set(J,st));let lt=st.get(P);lt===void 0&&(lt=n.getUniformBlockIndex(J,P.name),n.uniformBlockBinding(J,lt,lt),st.set(P,lt))}function pt(P,J,st){let vt=h.get(J).get(P);l[vt]!==st&&(n.bindBufferBase(n.UNIFORM_BUFFER,vt,st),l[vt]=st)}function Ct(){n.disable(n.BLEND),n.disable(n.CULL_FACE),n.disable(n.DEPTH_TEST),n.disable(n.POLYGON_OFFSET_FILL),n.disable(n.SCISSOR_TEST),n.disable(n.STENCIL_TEST),n.disable(n.SAMPLE_ALPHA_TO_COVERAGE),n.blendEquation(n.FUNC_ADD),n.blendFunc(n.ONE,n.ZERO),n.blendFuncSeparate(n.ONE,n.ZERO,n.ONE,n.ZERO),n.blendColor(0,0,0,0),n.colorMask(!0,!0,!0,!0),n.clearColor(0,0,0,0),n.depthMask(!0),n.depthFunc(n.LESS),a.setReversed(!1),n.clearDepth(1),n.stencilMask(4294967295),n.stencilFunc(n.ALWAYS,0,4294967295),n.stencilOp(n.KEEP,n.KEEP,n.KEEP),n.clearStencil(0),n.cullFace(n.BACK),n.frontFace(n.CCW),n.polygonOffset(0,0),n.activeTexture(n.TEXTURE0),n.bindFramebuffer(n.FRAMEBUFFER,null),n.bindFramebuffer(n.DRAW_FRAMEBUFFER,null),n.bindFramebuffer(n.READ_FRAMEBUFFER,null),n.useProgram(null),n.lineWidth(1),n.scissor(0,0,n.canvas.width,n.canvas.height),n.viewport(0,0,n.canvas.width,n.canvas.height),n.pixelStorei(n.PACK_ALIGNMENT,4),n.pixelStorei(n.UNPACK_ALIGNMENT,4),n.pixelStorei(n.UNPACK_FLIP_Y_WEBGL,!1),n.pixelStorei(n.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),n.pixelStorei(n.UNPACK_COLORSPACE_CONVERSION_WEBGL,n.BROWSER_DEFAULT_WEBGL),n.pixelStorei(n.PACK_ROW_LENGTH,0),n.pixelStorei(n.PACK_SKIP_PIXELS,0),n.pixelStorei(n.PACK_SKIP_ROWS,0),n.pixelStorei(n.UNPACK_ROW_LENGTH,0),n.pixelStorei(n.UNPACK_IMAGE_HEIGHT,0),n.pixelStorei(n.UNPACK_SKIP_PIXELS,0),n.pixelStorei(n.UNPACK_SKIP_ROWS,0),n.pixelStorei(n.UNPACK_SKIP_IMAGES,0),u={},f={},Z=null,it={},c={},l={},d=new WeakMap,p=[],x=null,m=!1,g=null,_=null,b=null,v=null,A=null,M=null,y=null,T=new de(0,0,0),I=0,k=!1,D=null,U=null,L=null,N=null,V=null,K.set(0,0,n.canvas.width,n.canvas.height),ut.set(0,0,n.canvas.width,n.canvas.height),r.reset(),a.reset(),o.reset()}return{buffers:{color:r,depth:a,stencil:o},enable:mt,disable:Ut,bindFramebuffer:xe,getBoundFramebuffer:Ft,drawBuffers:Vt,useProgram:ne,setBlending:ot,setMaterial:kt,setFlipSided:_t,setCullFace:$t,setLineWidth:Nt,setPolygonOffset:se,setScissorTest:le,activeTexture:me,bindTexture:O,unbindTexture:Ue,compressedTexImage2D:re,compressedTexImage3D:Me,texImage2D:X,texImage3D:nt,pixelStorei:ft,getParameter:et,updateUBOMapping:Q,uniformBlockBinding:pt,texStorage2D:E,texStorage3D:S,texSubImage2D:dt,texSubImage3D:ze,compressedTexSubImage2D:Bt,compressedTexSubImage3D:Yt,scissor:gt,viewport:j,reset:Ct}}function B_(n,t,e,i,s,r,a){let o=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),h=new ht,u=new WeakMap,f=new Set,c,d=new WeakMap,p=new Set,x=new FinalizationRegistry(E=>p.delete(E)),m=!1;try{m=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function g(E,S){return m?new OffscreenCanvas(E,S):Ws("canvas")}function _(E,S,X){let nt=1,et=Yt(E);if((et.width>X||et.height>X)&&(nt=X/Math.max(et.width,et.height)),nt<1)if(typeof HTMLImageElement<"u"&&E instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&E instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&E instanceof ImageBitmap||typeof VideoFrame<"u"&&E instanceof VideoFrame){let ft=Math.floor(nt*et.width),gt=Math.floor(nt*et.height);c===void 0&&(c=g(ft,gt));let j=S?g(ft,gt):c;return j.width=ft,j.height=gt,j.getContext("2d").drawImage(E,0,0,ft,gt),Wt("WebGLRenderer: Texture has been resized from ("+et.width+"x"+et.height+") to ("+ft+"x"+gt+")."),j}else return"data"in E&&Wt("WebGLRenderer: Image in DataTexture is too big ("+et.width+"x"+et.height+")."),E;return E}function b(E){return E.type===Ti&&(t.has("OES_texture_float_linear")===!1||t.has("EXT_color_buffer_float")===!1)?!1:E.generateMipmaps}function v(E){n.generateMipmap(E)}function A(E){return E.isWebGLCubeRenderTarget?n.TEXTURE_CUBE_MAP:E.isWebGL3DRenderTarget?n.TEXTURE_3D:E.isWebGLArrayRenderTarget||E.isCompressedArrayTexture?n.TEXTURE_2D_ARRAY:n.TEXTURE_2D}function M(E,S,X,nt,et,ft=!1){if(E!==null){if(n[E]!==void 0)return n[E];Wt("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+E+"'")}let gt;nt&&(gt=t.get("EXT_texture_norm16"),gt||Wt("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let j=S;if(S===n.RED&&(X===n.FLOAT&&(j=n.R32F),X===n.HALF_FLOAT&&(j=n.R16F),X===n.UNSIGNED_BYTE&&(j=n.R8),X===n.UNSIGNED_SHORT&&gt&&(j=gt.R16_EXT),X===n.SHORT&&gt&&(j=gt.R16_SNORM_EXT)),S===n.RED_INTEGER&&(X===n.UNSIGNED_BYTE&&(j=n.R8UI),X===n.UNSIGNED_SHORT&&(j=n.R16UI),X===n.UNSIGNED_INT&&(j=n.R32UI),X===n.BYTE&&(j=n.R8I),X===n.SHORT&&(j=n.R16I),X===n.INT&&(j=n.R32I)),S===n.RG&&(X===n.FLOAT&&(j=n.RG32F),X===n.HALF_FLOAT&&(j=n.RG16F),X===n.UNSIGNED_BYTE&&(j=n.RG8),X===n.UNSIGNED_SHORT&&gt&&(j=gt.RG16_EXT),X===n.SHORT&&gt&&(j=gt.RG16_SNORM_EXT)),S===n.RG_INTEGER&&(X===n.UNSIGNED_BYTE&&(j=n.RG8UI),X===n.UNSIGNED_SHORT&&(j=n.RG16UI),X===n.UNSIGNED_INT&&(j=n.RG32UI),X===n.BYTE&&(j=n.RG8I),X===n.SHORT&&(j=n.RG16I),X===n.INT&&(j=n.RG32I)),S===n.RGB_INTEGER&&(X===n.UNSIGNED_BYTE&&(j=n.RGB8UI),X===n.UNSIGNED_SHORT&&(j=n.RGB16UI),X===n.UNSIGNED_INT&&(j=n.RGB32UI),X===n.BYTE&&(j=n.RGB8I),X===n.SHORT&&(j=n.RGB16I),X===n.INT&&(j=n.RGB32I)),S===n.RGBA_INTEGER&&(X===n.UNSIGNED_BYTE&&(j=n.RGBA8UI),X===n.UNSIGNED_SHORT&&(j=n.RGBA16UI),X===n.UNSIGNED_INT&&(j=n.RGBA32UI),X===n.BYTE&&(j=n.RGBA8I),X===n.SHORT&&(j=n.RGBA16I),X===n.INT&&(j=n.RGBA32I)),S===n.RGB&&(X===n.UNSIGNED_SHORT&&gt&&(j=gt.RGB16_EXT),X===n.SHORT&&gt&&(j=gt.RGB16_SNORM_EXT),X===n.UNSIGNED_INT_5_9_9_9_REV&&(j=n.RGB9_E5),X===n.UNSIGNED_INT_10F_11F_11F_REV&&(j=n.R11F_G11F_B10F)),S===n.RGBA){let Q=ft?Ur:ce.getTransfer(et);X===n.FLOAT&&(j=n.RGBA32F),X===n.HALF_FLOAT&&(j=n.RGBA16F),X===n.UNSIGNED_BYTE&&(j=Q===ye?n.SRGB8_ALPHA8:n.RGBA8),X===n.UNSIGNED_SHORT&&gt&&(j=gt.RGBA16_EXT),X===n.SHORT&&gt&&(j=gt.RGBA16_SNORM_EXT),X===n.UNSIGNED_SHORT_4_4_4_4&&(j=n.RGBA4),X===n.UNSIGNED_SHORT_5_5_5_1&&(j=n.RGB5_A1)}return(j===n.R16F||j===n.R32F||j===n.RG16F||j===n.RG32F||j===n.RGBA16F||j===n.RGBA32F)&&t.get("EXT_color_buffer_float"),j}function y(E,S){let X;return E?S===null||S===Vi||S===ys?X=n.DEPTH24_STENCIL8:S===Ti?X=n.DEPTH32F_STENCIL8:S===rr&&(X=n.DEPTH24_STENCIL8,Wt("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):S===null||S===Vi||S===ys?X=n.DEPTH_COMPONENT24:S===Ti?X=n.DEPTH_COMPONENT32F:S===rr&&(X=n.DEPTH_COMPONENT16),X}function T(E,S){return b(E)===!0||E.isFramebufferTexture&&E.minFilter!==Pe&&E.minFilter!==Qe?Math.log2(Math.max(S.width,S.height))+1:E.mipmaps.length>0?E.mipmaps.length:E.isCompressedTexture&&Array.isArray(E.image)?S.mipmaps.length:1}function I(E){let S=new WeakRef(E);i.get(E).__ref=S,p.add(S),x.register(E,S,S)}function k(E){let S=i.get(E).__ref;S!==void 0&&(p.delete(S),x.unregister(S))}function D(E){L(E.target)}function U(E){N(E.target)}function L(E){E.removeEventListener("dispose",D),k(E),B(E),E.isVideoTexture&&u.delete(E),E.isHTMLTexture&&f.delete(E)}function N(E){E.removeEventListener("dispose",U),k(E),W(E)}function V(){for(let E of p){let S=E.deref();S!==void 0&&(S.isRenderTarget===!0?N(S):L(S))}p.clear(),f.clear()}function B(E){let S=i.get(E);if(S.__webglInit===void 0)return;let X=E.source,nt=d.get(X);if(nt){let et=nt[S.__cacheKey];et.usedTimes--,et.usedTimes===0&&C(E),Object.keys(nt).length===0&&d.delete(X)}i.remove(E)}function C(E){let S=i.get(E);n.deleteTexture(S.__webglTexture);let X=E.source,nt=d.get(X);delete nt[S.__cacheKey],a.memory.textures--}function W(E){let S=i.get(E);S.__depthDisposeCallback&&S.__depthDisposeCallback();let X=E.depthTexture;if(X&&X.renderTarget===E&&L(X),E.isWebGLCubeRenderTarget)for(let et=0;et<6;et++){if(Array.isArray(S.__webglFramebuffer[et]))for(let ft=0;ft<S.__webglFramebuffer[et].length;ft++)n.deleteFramebuffer(S.__webglFramebuffer[et][ft]);else n.deleteFramebuffer(S.__webglFramebuffer[et]);S.__webglDepthbuffer&&n.deleteRenderbuffer(S.__webglDepthbuffer[et])}else{if(Array.isArray(S.__webglFramebuffer))for(let et=0;et<S.__webglFramebuffer.length;et++)n.deleteFramebuffer(S.__webglFramebuffer[et]);else n.deleteFramebuffer(S.__webglFramebuffer);if(S.__webglDepthbuffer&&n.deleteRenderbuffer(S.__webglDepthbuffer),S.__webglMultisampledFramebuffer&&n.deleteFramebuffer(S.__webglMultisampledFramebuffer),S.__webglColorRenderbuffer)for(let et=0;et<S.__webglColorRenderbuffer.length;et++)S.__webglColorRenderbuffer[et]&&n.deleteRenderbuffer(S.__webglColorRenderbuffer[et]);S.__webglDepthRenderbuffer&&n.deleteRenderbuffer(S.__webglDepthRenderbuffer)}let nt=E.textures;for(let et=0,ft=nt.length;et<ft;et++){let gt=i.get(nt[et]);gt.__webglTexture&&(n.deleteTexture(gt.__webglTexture),a.memory.textures--),i.remove(nt[et])}i.remove(E)}let H=0;function Z(){H=0}function it(){return H}function at(E){H=E}function Rt(){let E=H;return E>=s.maxTextures&&Wt("WebGLTextures: Trying to use "+(E+1)+" texture units while this GPU supports only "+s.maxTextures),H+=1,E}function K(E){let S=[];return S.push(E.wrapS),S.push(E.wrapT),S.push(E.wrapR||0),S.push(E.magFilter),S.push(E.minFilter),S.push(E.anisotropy),S.push(E.internalFormat),S.push(E.format),S.push(E.type),S.push(E.generateMipmaps),S.push(E.mipmapsAutoUpdate),S.push(E.premultiplyAlpha),S.push(E.flipY),S.push(E.unpackAlignment),S.push(E.colorSpace),S.join()}function ut(E,S){let X=i.get(E);if(E.isVideoTexture&&ze(E),E.isRenderTargetTexture===!1&&E.isExternalTexture!==!0&&E.version>0&&X.__version!==E.version){let nt=E.image;if(nt===null)Wt("WebGLRenderer: Texture marked for update but no image data found.");else if(nt.complete===!1)Wt("WebGLRenderer: Texture marked for update but image is incomplete");else{ot(X,E,S);return}}else E.isExternalTexture&&(X.__webglTexture=E.sourceTexture?E.sourceTexture:null);e.bindTexture(n.TEXTURE_2D,X.__webglTexture,n.TEXTURE0+S)}function St(E,S){let X=i.get(E);if(E.isRenderTargetTexture===!1&&E.version>0&&X.__version!==E.version){ot(X,E,S);return}else E.isExternalTexture&&(X.__webglTexture=E.sourceTexture?E.sourceTexture:null);e.bindTexture(n.TEXTURE_2D_ARRAY,X.__webglTexture,n.TEXTURE0+S)}function Lt(E,S){let X=i.get(E);if(E.isRenderTargetTexture===!1&&E.version>0&&X.__version!==E.version){ot(X,E,S);return}e.bindTexture(n.TEXTURE_3D,X.__webglTexture,n.TEXTURE0+S)}function mt(E,S){let X=i.get(E);if(E.version>0&&X.__version!==E.version){kt(X,E,S);return}e.bindTexture(n.TEXTURE_CUBE_MAP,X.__webglTexture,n.TEXTURE0+S)}let Ut={[Hs]:n.REPEAT,[Ri]:n.CLAMP_TO_EDGE,[wo]:n.MIRRORED_REPEAT},xe={[Pe]:n.NEAREST,[tl]:n.NEAREST_MIPMAP_NEAREST,[Rc]:n.NEAREST_MIPMAP_LINEAR,[Qe]:n.LINEAR,[Xd]:n.LINEAR_MIPMAP_NEAREST,[gs]:n.LINEAR_MIPMAP_LINEAR},Ft={[$d]:n.NEVER,[Oc]:n.ALWAYS,[Zd]:n.LESS,[Uc]:n.LEQUAL,[Jd]:n.EQUAL,[Fc]:n.GEQUAL,[jd]:n.GREATER,[Qd]:n.NOTEQUAL};function Vt(E,S){let X=S.magFilter,nt=S.minFilter;if(S.type===Ti&&S.format!==en&&S.format!==ln&&t.has("OES_texture_float_linear")===!1&&((X!==Pe||nt!==Pe&&nt!==tl)&&tn("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),X=Pe,nt=nt!==Pe&&nt!==Qe&&S.mipmaps.length>0?tl:Pe),n.texParameteri(E,n.TEXTURE_WRAP_S,Ut[S.wrapS]),n.texParameteri(E,n.TEXTURE_WRAP_T,Ut[S.wrapT]),(E===n.TEXTURE_3D||E===n.TEXTURE_2D_ARRAY)&&n.texParameteri(E,n.TEXTURE_WRAP_R,Ut[S.wrapR]),n.texParameteri(E,n.TEXTURE_MAG_FILTER,xe[X]),n.texParameteri(E,n.TEXTURE_MIN_FILTER,xe[nt]),S.compareFunction&&(n.texParameteri(E,n.TEXTURE_COMPARE_MODE,n.COMPARE_REF_TO_TEXTURE),n.texParameteri(E,n.TEXTURE_COMPARE_FUNC,Ft[S.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){if(S.magFilter===Pe||S.minFilter!==Rc&&S.minFilter!==gs||S.type===Ti&&t.has("OES_texture_float_linear")===!1)return;if(S.anisotropy>1||i.get(S).__currentAnisotropy){let et=t.get("EXT_texture_filter_anisotropic");n.texParameterf(E,et.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(S.anisotropy,s.getMaxAnisotropy())),i.get(S).__currentAnisotropy=S.anisotropy}}}function ne(E,S){let X=!1;E.__webglInit===void 0&&(E.__webglInit=!0,S.addEventListener("dispose",D),I(S));let nt=S.source,et=d.get(nt);et===void 0&&(et={},d.set(nt,et));let ft=K(S);if(ft!==E.__cacheKey){et[ft]===void 0&&(et[ft]={texture:n.createTexture(),usedTimes:0},a.memory.textures++,X=!0),et[ft].usedTimes++;let gt=et[E.__cacheKey];gt!==void 0&&(et[E.__cacheKey].usedTimes--,gt.usedTimes===0&&C(S)),E.__cacheKey=ft,E.__webglTexture=et[ft].texture}return X}function tt(E,S,X){return Math.floor(Math.floor(E/X)/S)}function ct(E,S,X,nt){let ft=E.updateRanges;if(ft.length===0)e.texSubImage2D(n.TEXTURE_2D,0,0,0,S.width,S.height,X,nt,S.data);else{ft.sort((Ct,P)=>Ct.start-P.start);let gt=0;for(let Ct=1;Ct<ft.length;Ct++){let P=ft[gt],J=ft[Ct],st=P.start+P.count,lt=tt(J.start,S.width,4),vt=tt(P.start,S.width,4);J.start<=st+1&&lt===vt&&tt(J.start+J.count-1,S.width,4)===lt?P.count=Math.max(P.count,J.start+J.count-P.start):(++gt,ft[gt]=J)}ft.length=gt+1;let j=e.getParameter(n.UNPACK_ROW_LENGTH),Q=e.getParameter(n.UNPACK_SKIP_PIXELS),pt=e.getParameter(n.UNPACK_SKIP_ROWS);e.pixelStorei(n.UNPACK_ROW_LENGTH,S.width);for(let Ct=0,P=ft.length;Ct<P;Ct++){let J=ft[Ct],st=Math.floor(J.start/4),lt=Math.ceil(J.count/4),vt=st%S.width,Mt=Math.floor(st/S.width),Ht=lt,rt=1;e.pixelStorei(n.UNPACK_SKIP_PIXELS,vt),e.pixelStorei(n.UNPACK_SKIP_ROWS,Mt),e.texSubImage2D(n.TEXTURE_2D,0,vt,Mt,Ht,rt,X,nt,S.data)}E.clearUpdateRanges(),e.pixelStorei(n.UNPACK_ROW_LENGTH,j),e.pixelStorei(n.UNPACK_SKIP_PIXELS,Q),e.pixelStorei(n.UNPACK_SKIP_ROWS,pt)}}function ot(E,S,X){let nt=n.TEXTURE_2D;(S.isDataArrayTexture||S.isCompressedArrayTexture)&&(nt=n.TEXTURE_2D_ARRAY),S.isData3DTexture&&(nt=n.TEXTURE_3D);let et=ne(E,S),ft=S.source;e.bindTexture(nt,E.__webglTexture,n.TEXTURE0+X);let gt=i.get(ft);if(ft.version!==gt.__version||et===!0){if(e.activeTexture(n.TEXTURE0+X),(typeof ImageBitmap<"u"&&S.image instanceof ImageBitmap)===!1){let rt=ce.getPrimaries(ce.workingColorSpace),Zt=S.colorSpace===Xi?null:ce.getPrimaries(S.colorSpace),Dt=S.colorSpace===Xi||rt===Zt?n.NONE:n.BROWSER_DEFAULT_WEBGL;e.pixelStorei(n.UNPACK_FLIP_Y_WEBGL,S.flipY),e.pixelStorei(n.UNPACK_PREMULTIPLY_ALPHA_WEBGL,S.premultiplyAlpha),e.pixelStorei(n.UNPACK_COLORSPACE_CONVERSION_WEBGL,Dt)}e.pixelStorei(n.UNPACK_ALIGNMENT,S.unpackAlignment);let Q=_(S.image,!1,s.maxTextureSize);Q=Bt(S,Q);let pt=r.convert(S.format,S.colorSpace),Ct=r.convert(S.type),P=M(S.internalFormat,pt,Ct,S.normalized,S.colorSpace,S.isVideoTexture);Vt(nt,S);let J,st=S.mipmaps,lt=S.isVideoTexture!==!0,vt=gt.__version===void 0||et===!0,Mt=ft.dataReady,Ht=T(S,Q);if(S.isDepthTexture)P=y(S.format===ln,S.type),vt&&(lt?e.texStorage2D(n.TEXTURE_2D,1,P,Q.width,Q.height):e.texImage2D(n.TEXTURE_2D,0,P,Q.width,Q.height,0,pt,Ct,null));else if(S.isDataTexture)if(st.length>0){lt&&vt&&e.texStorage2D(n.TEXTURE_2D,Ht,P,st[0].width,st[0].height);for(let rt=0,Zt=st.length;rt<Zt;rt++)J=st[rt],lt?Mt&&e.texSubImage2D(n.TEXTURE_2D,rt,0,0,J.width,J.height,pt,Ct,J.data):e.texImage2D(n.TEXTURE_2D,rt,P,J.width,J.height,0,pt,Ct,J.data);S.generateMipmaps=!1}else lt?(vt&&e.texStorage2D(n.TEXTURE_2D,Ht,P,Q.width,Q.height),Mt&&ct(S,Q,pt,Ct)):e.texImage2D(n.TEXTURE_2D,0,P,Q.width,Q.height,0,pt,Ct,Q.data);else if(S.isCompressedTexture)if(S.isCompressedArrayTexture){lt&&vt&&e.texStorage3D(n.TEXTURE_2D_ARRAY,Ht,P,st[0].width,st[0].height,Q.depth);for(let rt=0,Zt=st.length;rt<Zt;rt++)if(J=st[rt],S.format!==Wi)if(pt!==null)if(lt){if(Mt)if(S.layerUpdates.size>0){let Dt=Kc(J.width,J.height,S.format,S.type);for(let bt of S.layerUpdates){let Jt=J.data.subarray(bt*Dt/J.data.BYTES_PER_ELEMENT,(bt+1)*Dt/J.data.BYTES_PER_ELEMENT);e.compressedTexSubImage3D(n.TEXTURE_2D_ARRAY,rt,0,0,bt,J.width,J.height,1,pt,Jt)}}else e.compressedTexSubImage3D(n.TEXTURE_2D_ARRAY,rt,0,0,0,J.width,J.height,Q.depth,pt,J.data)}else e.compressedTexImage3D(n.TEXTURE_2D_ARRAY,rt,P,J.width,J.height,Q.depth,0,J.data,0,0);else Wt("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else lt?Mt&&e.texSubImage3D(n.TEXTURE_2D_ARRAY,rt,0,0,0,J.width,J.height,Q.depth,pt,Ct,J.data):e.texImage3D(n.TEXTURE_2D_ARRAY,rt,P,J.width,J.height,Q.depth,0,pt,Ct,J.data);S.layerUpdates.size>0&&S.clearLayerUpdates()}else{lt&&vt&&e.texStorage2D(n.TEXTURE_2D,Ht,P,st[0].width,st[0].height);for(let rt=0,Zt=st.length;rt<Zt;rt++)J=st[rt],S.format!==Wi?pt!==null?lt?Mt&&e.compressedTexSubImage2D(n.TEXTURE_2D,rt,0,0,J.width,J.height,pt,J.data):e.compressedTexImage2D(n.TEXTURE_2D,rt,P,J.width,J.height,0,J.data):Wt("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):lt?Mt&&e.texSubImage2D(n.TEXTURE_2D,rt,0,0,J.width,J.height,pt,Ct,J.data):e.texImage2D(n.TEXTURE_2D,rt,P,J.width,J.height,0,pt,Ct,J.data)}else if(S.isDataArrayTexture)if(lt){if(vt&&e.texStorage3D(n.TEXTURE_2D_ARRAY,Ht,P,Q.width,Q.height,Q.depth),Mt)if(S.layerUpdates.size>0){let rt=Kc(Q.width,Q.height,S.format,S.type);for(let Zt of S.layerUpdates){let Dt=Q.data.subarray(Zt*rt/Q.data.BYTES_PER_ELEMENT,(Zt+1)*rt/Q.data.BYTES_PER_ELEMENT);e.texSubImage3D(n.TEXTURE_2D_ARRAY,0,0,0,Zt,Q.width,Q.height,1,pt,Ct,Dt)}S.clearLayerUpdates()}else e.texSubImage3D(n.TEXTURE_2D_ARRAY,0,0,0,0,Q.width,Q.height,Q.depth,pt,Ct,Q.data)}else e.texImage3D(n.TEXTURE_2D_ARRAY,0,P,Q.width,Q.height,Q.depth,0,pt,Ct,Q.data);else if(S.isData3DTexture)lt?(vt&&e.texStorage3D(n.TEXTURE_3D,Ht,P,Q.width,Q.height,Q.depth),Mt&&e.texSubImage3D(n.TEXTURE_3D,0,0,0,0,Q.width,Q.height,Q.depth,pt,Ct,Q.data)):e.texImage3D(n.TEXTURE_3D,0,P,Q.width,Q.height,Q.depth,0,pt,Ct,Q.data);else if(S.isFramebufferTexture){if(vt)if(lt)e.texStorage2D(n.TEXTURE_2D,Ht,P,Q.width,Q.height);else{let rt=Q.width,Zt=Q.height;for(let Dt=0;Dt<Ht;Dt++)e.texImage2D(n.TEXTURE_2D,Dt,P,rt,Zt,0,pt,Ct,null),rt>>=1,Zt>>=1}}else if(S.isHTMLTexture){if(typeof n.texElementSubImage2D=="function"){let rt=n.canvas;if(rt.getAttribute("content")!=="drawable"&&rt.setAttribute("content","drawable"),Q.hasAttribute("drawable")||Q.setAttribute("drawable",""),Q.parentNode!==rt){rt.appendChild(Q),f.add(S),rt.onpaint=Jt=>{let Fe=Jt.changedElements;for(let Di of f)Fe.includes(Di.image)&&(Di.needsUpdate=!0)},rt.requestPaint();return}let Zt;try{Zt=rt.getElementImageDefaultSize(Q)}catch(Jt){if(Jt.name!=="InvalidStateError")throw Jt;rt.requestPaint();return}let Dt=Math.ceil(Zt.width),bt=Math.ceil(Zt.height);if(Dt===0||bt===0)return;(vt||E.__width!==Dt||E.__height!==bt)&&(e.texImage2D(n.TEXTURE_2D,0,n.RGBA8,Dt,bt,0,n.RGBA,n.UNSIGNED_BYTE,null),E.__width=Dt,E.__height=bt),n.texElementSubImage2D(n.TEXTURE_2D,0,0,0,Q,{width:Dt,height:bt}),n.texParameteri(n.TEXTURE_2D,n.TEXTURE_MIN_FILTER,n.LINEAR),n.texParameteri(n.TEXTURE_2D,n.TEXTURE_WRAP_S,n.CLAMP_TO_EDGE),n.texParameteri(n.TEXTURE_2D,n.TEXTURE_WRAP_T,n.CLAMP_TO_EDGE)}}else if(st.length>0){if(lt&&vt){let rt=Yt(st[0]);e.texStorage2D(n.TEXTURE_2D,Ht,P,rt.width,rt.height)}for(let rt=0,Zt=st.length;rt<Zt;rt++)J=st[rt],lt?Mt&&e.texSubImage2D(n.TEXTURE_2D,rt,0,0,pt,Ct,J):e.texImage2D(n.TEXTURE_2D,rt,P,pt,Ct,J);S.generateMipmaps=!1}else if(lt){if(vt){let rt=Yt(Q);e.texStorage2D(n.TEXTURE_2D,Ht,P,rt.width,rt.height)}Mt&&e.texSubImage2D(n.TEXTURE_2D,0,0,0,pt,Ct,Q)}else e.texImage2D(n.TEXTURE_2D,0,P,pt,Ct,Q);b(S)&&S.mipmapsAutoUpdate===!0&&v(nt),gt.__version=ft.version,S.onUpdate&&S.onUpdate(S)}E.__version=S.version}function kt(E,S,X){if(S.image.length!==6)return;let nt=ne(E,S),et=S.source;e.bindTexture(n.TEXTURE_CUBE_MAP,E.__webglTexture,n.TEXTURE0+X);let ft=i.get(et);if(et.version!==ft.__version||nt===!0){e.activeTexture(n.TEXTURE0+X);let gt=ce.getPrimaries(ce.workingColorSpace),j=S.colorSpace===Xi?null:ce.getPrimaries(S.colorSpace),Q=S.colorSpace===Xi||gt===j?n.NONE:n.BROWSER_DEFAULT_WEBGL;e.pixelStorei(n.UNPACK_FLIP_Y_WEBGL,S.flipY),e.pixelStorei(n.UNPACK_PREMULTIPLY_ALPHA_WEBGL,S.premultiplyAlpha),e.pixelStorei(n.UNPACK_ALIGNMENT,S.unpackAlignment),e.pixelStorei(n.UNPACK_COLORSPACE_CONVERSION_WEBGL,Q);let pt=S.isCompressedTexture||S.image[0].isCompressedTexture,Ct=S.image[0]&&S.image[0].isDataTexture,P=[];for(let bt=0;bt<6;bt++)!pt&&!Ct?P[bt]=_(S.image[bt],!0,s.maxCubemapSize):P[bt]=Ct?S.image[bt].image:S.image[bt],P[bt]=Bt(S,P[bt]);let J=P[0],st=r.convert(S.format,S.colorSpace),lt=r.convert(S.type),vt=M(S.internalFormat,st,lt,S.normalized,S.colorSpace),Mt=S.isVideoTexture!==!0,Ht=ft.__version===void 0||nt===!0,rt=et.dataReady,Zt=T(S,J);Vt(n.TEXTURE_CUBE_MAP,S);let Dt;if(S.isDepthTexture){if(vt=y(S.format===ln,S.type),Ht)if(Mt)e.texStorage2D(n.TEXTURE_CUBE_MAP,1,vt,J.width,J.height);else for(let bt=0;bt<6;bt++)e.texImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,0,vt,J.width,J.height,0,st,lt,null)}else if(pt){Mt&&Ht&&e.texStorage2D(n.TEXTURE_CUBE_MAP,Zt,vt,J.width,J.height);for(let bt=0;bt<6;bt++){Dt=P[bt].mipmaps;for(let Jt=0;Jt<Dt.length;Jt++){let Fe=Dt[Jt];S.format!==Wi?st!==null?Mt?rt&&e.compressedTexSubImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt,0,0,Fe.width,Fe.height,st,Fe.data):e.compressedTexImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt,vt,Fe.width,Fe.height,0,Fe.data):Wt("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):Mt?rt&&e.texSubImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt,0,0,Fe.width,Fe.height,st,lt,Fe.data):e.texImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt,vt,Fe.width,Fe.height,0,st,lt,Fe.data)}}}else{if(Dt=S.mipmaps,Mt&&Ht){Dt.length>0&&Zt++;let bt=Yt(P[0]);e.texStorage2D(n.TEXTURE_CUBE_MAP,Zt,vt,bt.width,bt.height)}for(let bt=0;bt<6;bt++)if(Ct){Mt?rt&&e.texSubImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,0,0,0,P[bt].width,P[bt].height,st,lt,P[bt].data):e.texImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,0,vt,P[bt].width,P[bt].height,0,st,lt,P[bt].data);for(let Jt=0;Jt<Dt.length;Jt++){let Di=Dt[Jt].image[bt].image;Mt?rt&&e.texSubImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt+1,0,0,Di.width,Di.height,st,lt,Di.data):e.texImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt+1,vt,Di.width,Di.height,0,st,lt,Di.data)}}else{Mt?rt&&e.texSubImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,0,0,0,st,lt,P[bt]):e.texImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,0,vt,st,lt,P[bt]);for(let Jt=0;Jt<Dt.length;Jt++){let Fe=Dt[Jt];Mt?rt&&e.texSubImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt+1,0,0,st,lt,Fe.image[bt]):e.texImage2D(n.TEXTURE_CUBE_MAP_POSITIVE_X+bt,Jt+1,vt,st,lt,Fe.image[bt])}}}b(S)&&S.mipmapsAutoUpdate===!0&&v(n.TEXTURE_CUBE_MAP),ft.__version=et.version,S.onUpdate&&S.onUpdate(S)}E.__version=S.version}function _t(E,S,X,nt,et,ft){let gt=r.convert(X.format,X.colorSpace),j=r.convert(X.type),Q=M(X.internalFormat,gt,j,X.normalized,X.colorSpace),pt=i.get(S),Ct=i.get(X);if(Ct.__renderTarget=S,!pt.__hasExternalTextures){let P=Math.max(1,S.width>>ft),J=Math.max(1,S.height>>ft);et===n.TEXTURE_3D||et===n.TEXTURE_2D_ARRAY?e.texImage3D(et,ft,Q,P,J,S.depth,0,gt,j,null):e.texImage2D(et,ft,Q,P,J,0,gt,j,null)}e.bindFramebuffer(n.FRAMEBUFFER,E),dt(S)?o.framebufferTexture2DMultisampleEXT(n.FRAMEBUFFER,nt,et,Ct.__webglTexture,0,Me(S)):(et===n.TEXTURE_2D||et>=n.TEXTURE_CUBE_MAP_POSITIVE_X&&et<=n.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&n.framebufferTexture2D(n.FRAMEBUFFER,nt,et,Ct.__webglTexture,ft),e.bindFramebuffer(n.FRAMEBUFFER,null)}function $t(E,S,X){if(n.bindRenderbuffer(n.RENDERBUFFER,E),S.depthBuffer){let nt=S.depthTexture,et=nt&&nt.isDepthTexture?nt.type:null,ft=y(S.stencilBuffer,et),gt=S.stencilBuffer?n.DEPTH_STENCIL_ATTACHMENT:n.DEPTH_ATTACHMENT;dt(S)?o.renderbufferStorageMultisampleEXT(n.RENDERBUFFER,Me(S),ft,S.width,S.height):X?n.renderbufferStorageMultisample(n.RENDERBUFFER,Me(S),ft,S.width,S.height):n.renderbufferStorage(n.RENDERBUFFER,ft,S.width,S.height),n.framebufferRenderbuffer(n.FRAMEBUFFER,gt,n.RENDERBUFFER,E)}else{let nt=S.textures;for(let et=0;et<nt.length;et++){let ft=nt[et],gt=r.convert(ft.format,ft.colorSpace),j=r.convert(ft.type),Q=M(ft.internalFormat,gt,j,ft.normalized,ft.colorSpace);dt(S)?o.renderbufferStorageMultisampleEXT(n.RENDERBUFFER,Me(S),Q,S.width,S.height):X?n.renderbufferStorageMultisample(n.RENDERBUFFER,Me(S),Q,S.width,S.height):n.renderbufferStorage(n.RENDERBUFFER,Q,S.width,S.height)}}n.bindRenderbuffer(n.RENDERBUFFER,null)}function Nt(E,S,X){let nt=S.isWebGLCubeRenderTarget===!0;if(e.bindFramebuffer(n.FRAMEBUFFER,E),!(S.depthTexture&&S.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let et=i.get(S.depthTexture);et.__renderTarget=S;let ft=nt?S.depthTexture.image[0]:S.depthTexture.image;(!et.__webglTexture||ft.width!==S.width||ft.height!==S.height)&&(ft.width=S.width,ft.height=S.height,S.depthTexture.needsUpdate=!0),nt?mt(S.depthTexture,0):ut(S.depthTexture,0);let gt=et.__webglTexture,j=Me(S),Q=nt?n.TEXTURE_CUBE_MAP_POSITIVE_X+X:n.TEXTURE_2D,pt=S.depthTexture.format===ln?n.DEPTH_STENCIL_ATTACHMENT:n.DEPTH_ATTACHMENT;if(S.depthTexture.format===en)dt(S)?o.framebufferTexture2DMultisampleEXT(n.FRAMEBUFFER,pt,Q,gt,0,j):n.framebufferTexture2D(n.FRAMEBUFFER,pt,Q,gt,0);else if(S.depthTexture.format===ln)dt(S)?o.framebufferTexture2DMultisampleEXT(n.FRAMEBUFFER,pt,Q,gt,0,j):n.framebufferTexture2D(n.FRAMEBUFFER,pt,Q,gt,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function se(E){let S=i.get(E),X=E.isWebGLCubeRenderTarget===!0;if(S.__boundDepthTexture!==E.depthTexture){let nt=E.depthTexture;if(S.__depthDisposeCallback&&S.__depthDisposeCallback(),nt){let et=()=>{delete S.__boundDepthTexture,delete S.__depthDisposeCallback,nt.removeEventListener("dispose",et)};nt.addEventListener("dispose",et),S.__depthDisposeCallback=et}S.__boundDepthTexture=nt}if(E.depthTexture&&!S.__autoAllocateDepthBuffer)if(X)for(let nt=0;nt<6;nt++)Nt(S.__webglFramebuffer[nt],E,nt);else E.texture.mipmaps.length>0?Nt(S.__webglFramebuffer[0],E,0):Nt(S.__webglFramebuffer,E,0);else if(X){S.__webglDepthbuffer=[];for(let nt=0;nt<6;nt++)if(e.bindFramebuffer(n.FRAMEBUFFER,S.__webglFramebuffer[nt]),S.__webglDepthbuffer[nt]===void 0)S.__webglDepthbuffer[nt]=n.createRenderbuffer(),$t(S.__webglDepthbuffer[nt],E,!1);else{let et=E.stencilBuffer?n.DEPTH_STENCIL_ATTACHMENT:n.DEPTH_ATTACHMENT,ft=S.__webglDepthbuffer[nt];n.bindRenderbuffer(n.RENDERBUFFER,ft),n.framebufferRenderbuffer(n.FRAMEBUFFER,et,n.RENDERBUFFER,ft)}}else if(E.texture.mipmaps.length>0?e.bindFramebuffer(n.FRAMEBUFFER,S.__webglFramebuffer[0]):e.bindFramebuffer(n.FRAMEBUFFER,S.__webglFramebuffer),S.__webglDepthbuffer===void 0)S.__webglDepthbuffer=n.createRenderbuffer(),$t(S.__webglDepthbuffer,E,!1);else{let et=E.stencilBuffer?n.DEPTH_STENCIL_ATTACHMENT:n.DEPTH_ATTACHMENT,ft=S.__webglDepthbuffer;n.bindRenderbuffer(n.RENDERBUFFER,ft),n.framebufferRenderbuffer(n.FRAMEBUFFER,et,n.RENDERBUFFER,ft)}e.bindFramebuffer(n.FRAMEBUFFER,null)}function le(E,S,X){let nt=i.get(E);S!==void 0&&_t(nt.__webglFramebuffer,E,E.texture,n.COLOR_ATTACHMENT0,n.TEXTURE_2D,0),X!==void 0&&se(E)}function me(E){let S=E.texture,X=i.get(E),nt=i.get(S);E.addEventListener("dispose",U),I(E);let et=E.textures,ft=E.isWebGLCubeRenderTarget===!0,gt=et.length>1;if(gt||(nt.__webglTexture===void 0&&(nt.__webglTexture=n.createTexture()),nt.__version=S.version,a.memory.textures++),ft){X.__webglFramebuffer=[];for(let j=0;j<6;j++)if(S.mipmaps.length>0){X.__webglFramebuffer[j]=[];for(let Q=0;Q<S.mipmaps.length;Q++)X.__webglFramebuffer[j][Q]=n.createFramebuffer()}else X.__webglFramebuffer[j]=n.createFramebuffer()}else{if(S.mipmaps.length>0){X.__webglFramebuffer=[];for(let j=0;j<S.mipmaps.length;j++)X.__webglFramebuffer[j]=n.createFramebuffer()}else X.__webglFramebuffer=n.createFramebuffer();if(gt)for(let j=0,Q=et.length;j<Q;j++){let pt=i.get(et[j]);pt.__webglTexture===void 0&&(pt.__webglTexture=n.createTexture(),a.memory.textures++)}if(E.samples>0&&dt(E)===!1){X.__webglMultisampledFramebuffer=n.createFramebuffer(),X.__webglColorRenderbuffer=[],e.bindFramebuffer(n.FRAMEBUFFER,X.__webglMultisampledFramebuffer);for(let j=0;j<et.length;j++){let Q=et[j];X.__webglColorRenderbuffer[j]=n.createRenderbuffer(),n.bindRenderbuffer(n.RENDERBUFFER,X.__webglColorRenderbuffer[j]);let pt=r.convert(Q.format,Q.colorSpace),Ct=r.convert(Q.type),P=M(Q.internalFormat,pt,Ct,Q.normalized,Q.colorSpace,E.isXRRenderTarget===!0),J=Me(E);n.renderbufferStorageMultisample(n.RENDERBUFFER,J,P,E.width,E.height),n.framebufferRenderbuffer(n.FRAMEBUFFER,n.COLOR_ATTACHMENT0+j,n.RENDERBUFFER,X.__webglColorRenderbuffer[j])}n.bindRenderbuffer(n.RENDERBUFFER,null),E.depthBuffer&&(X.__webglDepthRenderbuffer=n.createRenderbuffer(),$t(X.__webglDepthRenderbuffer,E,!0)),e.bindFramebuffer(n.FRAMEBUFFER,null)}}if(ft){e.bindTexture(n.TEXTURE_CUBE_MAP,nt.__webglTexture),Vt(n.TEXTURE_CUBE_MAP,S);for(let j=0;j<6;j++)if(S.mipmaps.length>0)for(let Q=0;Q<S.mipmaps.length;Q++)_t(X.__webglFramebuffer[j][Q],E,S,n.COLOR_ATTACHMENT0,n.TEXTURE_CUBE_MAP_POSITIVE_X+j,Q);else _t(X.__webglFramebuffer[j],E,S,n.COLOR_ATTACHMENT0,n.TEXTURE_CUBE_MAP_POSITIVE_X+j,0);b(S)?v(n.TEXTURE_CUBE_MAP):S.mipmaps.length>0&&n.texParameteri(n.TEXTURE_CUBE_MAP,n.TEXTURE_MAX_LEVEL,S.mipmaps.length-1),e.unbindTexture()}else if(gt){for(let j=0,Q=et.length;j<Q;j++){let pt=et[j],Ct=i.get(pt),P=n.TEXTURE_2D;(E.isWebGL3DRenderTarget||E.isWebGLArrayRenderTarget)&&(P=E.isWebGL3DRenderTarget?n.TEXTURE_3D:n.TEXTURE_2D_ARRAY),e.bindTexture(P,Ct.__webglTexture),Vt(P,pt),_t(X.__webglFramebuffer,E,pt,n.COLOR_ATTACHMENT0+j,P,0),b(pt)&&v(P)}e.unbindTexture()}else{let j=n.TEXTURE_2D;if((E.isWebGL3DRenderTarget||E.isWebGLArrayRenderTarget)&&(j=E.isWebGL3DRenderTarget?n.TEXTURE_3D:n.TEXTURE_2D_ARRAY),e.bindTexture(j,nt.__webglTexture),Vt(j,S),S.mipmaps.length>0)for(let Q=0;Q<S.mipmaps.length;Q++)_t(X.__webglFramebuffer[Q],E,S,n.COLOR_ATTACHMENT0,j,Q);else _t(X.__webglFramebuffer,E,S,n.COLOR_ATTACHMENT0,j,0);b(S)?v(j):S.mipmaps.length>0&&n.texParameteri(j,n.TEXTURE_MAX_LEVEL,S.mipmaps.length-1),e.unbindTexture()}E.depthBuffer&&se(E)}function O(E){let S=E.textures;for(let X=0,nt=S.length;X<nt;X++){let et=S[X];if(b(et)&&et.mipmapsAutoUpdate===!0){let ft=A(E),gt=i.get(et).__webglTexture;e.bindTexture(ft,gt),v(ft),e.unbindTexture()}}}let Ue=[];function re(E){if(E.samples>0){if(dt(E)===!1){let S=E.textures,X=E.width,nt=E.height,et=n.COLOR_BUFFER_BIT,ft=E.stencilBuffer?n.DEPTH_STENCIL_ATTACHMENT:n.DEPTH_ATTACHMENT,gt=i.get(E),j=S.length>1;if(j)for(let pt=0;pt<S.length;pt++)e.bindFramebuffer(n.FRAMEBUFFER,gt.__webglMultisampledFramebuffer),n.framebufferRenderbuffer(n.FRAMEBUFFER,n.COLOR_ATTACHMENT0+pt,n.RENDERBUFFER,null),e.bindFramebuffer(n.FRAMEBUFFER,gt.__webglFramebuffer),n.framebufferTexture2D(n.DRAW_FRAMEBUFFER,n.COLOR_ATTACHMENT0+pt,n.TEXTURE_2D,null,0);e.bindFramebuffer(n.READ_FRAMEBUFFER,gt.__webglMultisampledFramebuffer),E.texture.mipmaps.length>0?e.bindFramebuffer(n.DRAW_FRAMEBUFFER,gt.__webglFramebuffer[0]):e.bindFramebuffer(n.DRAW_FRAMEBUFFER,gt.__webglFramebuffer);for(let pt=0;pt<S.length;pt++){if(E.resolveDepthBuffer&&(E.depthBuffer&&(et|=n.DEPTH_BUFFER_BIT),E.stencilBuffer&&E.resolveStencilBuffer&&(et|=n.STENCIL_BUFFER_BIT)),j){n.framebufferRenderbuffer(n.READ_FRAMEBUFFER,n.COLOR_ATTACHMENT0,n.RENDERBUFFER,gt.__webglColorRenderbuffer[pt]);let Ct=i.get(S[pt]).__webglTexture;n.framebufferTexture2D(n.DRAW_FRAMEBUFFER,n.COLOR_ATTACHMENT0,n.TEXTURE_2D,Ct,0)}n.blitFramebuffer(0,0,X,nt,0,0,X,nt,et,n.NEAREST),l===!0&&(Ue.length=0,Ue.push(n.COLOR_ATTACHMENT0+pt),E.depthBuffer&&E.storeMultisampledDepthBuffer===!1&&Ue.push(ft),n.invalidateFramebuffer(n.READ_FRAMEBUFFER,Ue))}if(e.bindFramebuffer(n.READ_FRAMEBUFFER,null),e.bindFramebuffer(n.DRAW_FRAMEBUFFER,null),j)for(let pt=0;pt<S.length;pt++){e.bindFramebuffer(n.FRAMEBUFFER,gt.__webglMultisampledFramebuffer),n.framebufferRenderbuffer(n.FRAMEBUFFER,n.COLOR_ATTACHMENT0+pt,n.RENDERBUFFER,gt.__webglColorRenderbuffer[pt]);let Ct=i.get(S[pt]).__webglTexture;e.bindFramebuffer(n.FRAMEBUFFER,gt.__webglFramebuffer),n.framebufferTexture2D(n.DRAW_FRAMEBUFFER,n.COLOR_ATTACHMENT0+pt,n.TEXTURE_2D,Ct,0)}e.bindFramebuffer(n.DRAW_FRAMEBUFFER,gt.__webglMultisampledFramebuffer)}else if(E.depthBuffer&&E.storeMultisampledDepthBuffer===!1&&l){let S=E.stencilBuffer?n.DEPTH_STENCIL_ATTACHMENT:n.DEPTH_ATTACHMENT;n.invalidateFramebuffer(n.DRAW_FRAMEBUFFER,[S])}}}function Me(E){return Math.min(s.maxSamples,E.samples)}function dt(E){let S=i.get(E);return E.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&S.__useRenderToTexture!==!1}function ze(E){let S=a.render.frame;u.get(E)!==S&&(u.set(E,S),E.update())}function Bt(E,S){let X=E.colorSpace,nt=E.format,et=E.type;return E.isCompressedTexture===!0||E.isVideoTexture===!0||X!==Nr&&X!==Xi&&(ce.getTransfer(X)===ye?(nt!==Wi||et!==Si)&&Wt("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):Gt("WebGLTextures: Unsupported texture color space:",X)),S}function Yt(E){return typeof HTMLImageElement<"u"&&E instanceof HTMLImageElement?(h.width=E.naturalWidth||E.width,h.height=E.naturalHeight||E.height):typeof VideoFrame<"u"&&E instanceof VideoFrame?(h.width=E.displayWidth,h.height=E.displayHeight):(h.width=E.width,h.height=E.height),h}this.allocateTextureUnit=Rt,this.resetTextureUnits=Z,this.getTextureUnits=it,this.setTextureUnits=at,this.setTexture2D=ut,this.setTexture2DArray=St,this.setTexture3D=Lt,this.setTextureCube=mt,this.rebindTextures=le,this.setupRenderTarget=me,this.updateRenderTargetMipmap=O,this.updateMultisampleRenderTarget=re,this.setupDepthRenderbuffer=se,this.setupFrameBufferTexture=_t,this.useMultisampledRTT=dt,this.dispose=V}function G_(n,t){function e(i,s=Xi){let r,a=ce.getTransfer(s);if(i===Si)return n.UNSIGNED_BYTE;if(i===il)return n.UNSIGNED_SHORT_4_4_4_4;if(i===nl)return n.UNSIGNED_SHORT_5_5_5_1;if(i===Pc)return n.UNSIGNED_INT_5_9_9_9_REV;if(i===Lc)return n.UNSIGNED_INT_10F_11F_11F_REV;if(i===Cc)return n.BYTE;if(i===Ic)return n.SHORT;if(i===rr)return n.UNSIGNED_SHORT;if(i===el)return n.INT;if(i===Vi)return n.UNSIGNED_INT;if(i===Ti)return n.FLOAT;if(i===Hi)return n.HALF_FLOAT;if(i===zc)return n.ALPHA;if(i===Dc)return n.RGB;if(i===Wi)return n.RGBA;if(i===en)return n.DEPTH_COMPONENT;if(i===ln)return n.DEPTH_STENCIL;if(i===sl)return n.RED;if(i===rl)return n.RED_INTEGER;if(i===Xn)return n.RG;if(i===al)return n.RG_INTEGER;if(i===ol)return n.RGBA_INTEGER;if(i===fa||i===pa||i===ma||i===ga)if(a===ye)if(r=t.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(i===fa)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(i===pa)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(i===ma)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(i===ga)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=t.get("WEBGL_compressed_texture_s3tc"),r!==null){if(i===fa)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(i===pa)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(i===ma)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(i===ga)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(i===ll||i===hl||i===cl||i===ul)if(r=t.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(i===ll)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(i===hl)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(i===cl)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(i===ul)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(i===dl||i===fl||i===pl||i===ml||i===gl||i===ya||i===yl)if(r=t.get("WEBGL_compressed_texture_etc"),r!==null){if(i===dl||i===fl)return a===ye?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(i===pl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(i===ml)return r.COMPRESSED_R11_EAC;if(i===gl)return r.COMPRESSED_SIGNED_R11_EAC;if(i===ya)return r.COMPRESSED_RG11_EAC;if(i===yl)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(i===xl||i===_l||i===vl||i===Ml||i===bl||i===Sl||i===Tl||i===wl||i===Al||i===El||i===kl||i===Rl||i===Cl||i===Il)if(r=t.get("WEBGL_compressed_texture_astc"),r!==null){if(i===xl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(i===_l)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(i===vl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(i===Ml)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(i===bl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(i===Sl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(i===Tl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(i===wl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(i===Al)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(i===El)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(i===kl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(i===Rl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(i===Cl)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(i===Il)return a===ye?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(i===Pl||i===Ll||i===zl)if(r=t.get("EXT_texture_compression_bptc"),r!==null){if(i===Pl)return a===ye?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(i===Ll)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(i===zl)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(i===Dl||i===Nl||i===xa||i===Ul)if(r=t.get("EXT_texture_compression_rgtc"),r!==null){if(i===Dl)return r.COMPRESSED_RED_RGTC1_EXT;if(i===Nl)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(i===xa)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(i===Ul)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return i===ys?n.UNSIGNED_INT_24_8:n[i]!==void 0?n[i]:null}return{convert:e}}var V_=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,H_=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,su=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(t,e){if(this.texture===null){let i=new Kr(t.texture);(t.depthNear!==e.depthNear||t.depthFar!==e.depthFar)&&(this.depthNear=t.depthNear,this.depthFar=t.depthFar),this.texture=i}}getMesh(t){if(this.texture!==null&&this.mesh===null){let e=t.cameras[0].viewport,i=new Ge({vertexShader:V_,fragmentShader:H_,uniforms:{depthColor:{value:this.texture},depthWidth:{value:e.z},depthHeight:{value:e.w}}});this.mesh=new ve(new an(20,20),i)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},ru=class extends nn{constructor(t,e){super();let i=this,s=null,r=1,a=null,o="local-floor",l=1,h=null,u=null,f=null,c=null,d=null,p=null,x=typeof XRWebGLBinding<"u",m=new su,g={},_=e.getContextAttributes(),b=null,v=null,A=[],M=[],y=new ht,T=null,I=null,k=new je;k.viewport=new _e;let D=new je;D.viewport=new _e;let U=[k,D],L=new Qo,N=null,V=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(K){let ut=A[K];return ut===void 0&&(ut=new Ys,A[K]=ut),ut.getTargetRaySpace()},this.getControllerGrip=function(K){let ut=A[K];return ut===void 0&&(ut=new Ys,A[K]=ut),ut.getGripSpace()},this.getHand=function(K){let ut=A[K];return ut===void 0&&(ut=new Ys,A[K]=ut),ut.getHandSpace()};function B(K){let ut=M.indexOf(K.inputSource);if(ut===-1)return;let St=A[ut];St!==void 0&&(St.update(K.inputSource,K.frame,h||a),St.dispatchEvent({type:K.type,data:K.inputSource}))}function C(){s.removeEventListener("select",B),s.removeEventListener("selectstart",B),s.removeEventListener("selectend",B),s.removeEventListener("squeeze",B),s.removeEventListener("squeezestart",B),s.removeEventListener("squeezeend",B),s.removeEventListener("end",C),s.removeEventListener("inputsourceschange",W);for(let K=0;K<A.length;K++){let ut=M[K];ut!==null&&(M[K]=null,A[K].disconnect(ut))}N=null,V=null,m.reset();for(let K in g)delete g[K];if(t.setRenderTarget(b),d=null,c=null,f=null,s=null,v=null,Rt.stop(),i.isPresenting=!1,t.setPixelRatio(T),t.setSize(y.width,y.height,!1),I!==null){let K=I.camera;K.fov=I.fov,K.zoom=I.zoom,K.updateProjectionMatrix(),I=null}i.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(K){r=K,i.isPresenting===!0&&Wt("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(K){o=K,i.isPresenting===!0&&Wt("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return h||a},this.setReferenceSpace=function(K){h=K},this.getBaseLayer=function(){return c!==null?c:d},this.getBinding=function(){return f===null&&x&&(f=new XRWebGLBinding(s,e)),f},this.getFrame=function(){return p},this.getSession=function(){return s},this.setSession=async function(K){if(s=K,s!==null){if(b=t.getRenderTarget(),s.addEventListener("select",B),s.addEventListener("selectstart",B),s.addEventListener("selectend",B),s.addEventListener("squeeze",B),s.addEventListener("squeezestart",B),s.addEventListener("squeezeend",B),s.addEventListener("end",C),s.addEventListener("inputsourceschange",W),_.xrCompatible!==!0&&await e.makeXRCompatible(),T=t.getPixelRatio(),t.getSize(y),x&&"createProjectionLayer"in XRWebGLBinding.prototype){let St=null,Lt=null,mt=null;_.depth&&(mt=_.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,St=_.stencil?ln:en,Lt=_.stencil?ys:Vi);let Ut={colorFormat:e.RGBA8,depthFormat:mt,scaleFactor:r};f=this.getBinding(),c=f.createProjectionLayer(Ut),s.updateRenderState({layers:[c]}),t.setPixelRatio(1),t.setSize(c.textureWidth,c.textureHeight,!1),v=new xi(c.textureWidth,c.textureHeight,{format:Wi,type:Si,depthTexture:new _n(c.textureWidth,c.textureHeight,Lt,void 0,void 0,void 0,void 0,void 0,void 0,St),stencilBuffer:_.stencil,colorSpace:t.outputColorSpace,samples:_.antialias?4:0,resolveDepthBuffer:c.ignoreDepthValues===!1,resolveStencilBuffer:c.ignoreDepthValues===!1,storeMultisampledDepthBuffer:c.ignoreDepthValues===!1,storeMultisampledStencilBuffer:c.ignoreDepthValues===!1})}else{let St={antialias:_.antialias,alpha:!0,depth:_.depth,stencil:_.stencil,framebufferScaleFactor:r};d=new XRWebGLLayer(s,e,St),s.updateRenderState({baseLayer:d}),t.setPixelRatio(1),t.setSize(d.framebufferWidth,d.framebufferHeight,!1),v=new xi(d.framebufferWidth,d.framebufferHeight,{format:Wi,type:Si,colorSpace:t.outputColorSpace,stencilBuffer:_.stencil,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1,storeMultisampledDepthBuffer:d.ignoreDepthValues===!1,storeMultisampledStencilBuffer:d.ignoreDepthValues===!1})}v.isXRRenderTarget=!0,this.setFoveation(l),h=null,a=await s.requestReferenceSpace(o),Rt.setContext(s),Rt.start(),i.isPresenting=!0,i.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode},this.getDepthTexture=function(){return m.getDepthTexture()};function W(K){for(let ut=0;ut<K.removed.length;ut++){let St=K.removed[ut],Lt=M.indexOf(St);Lt>=0&&(M[Lt]=null,A[Lt].disconnect(St))}for(let ut=0;ut<K.added.length;ut++){let St=K.added[ut],Lt=M.indexOf(St);if(Lt===-1){for(let Ut=0;Ut<A.length;Ut++)if(Ut>=M.length){M.push(St),Lt=Ut;break}else if(M[Ut]===null){M[Ut]=St,Lt=Ut;break}if(Lt===-1)break}let mt=A[Lt];mt&&mt.connect(St)}}function H(K,ut){ut===null?K.matrixWorld.copy(K.matrix):K.matrixWorld.multiplyMatrices(ut.matrixWorld,K.matrix),K.matrixWorldInverse.copy(K.matrixWorld).invert()}this.updateCamera=function(K){if(s===null)return;let ut=K.near,St=K.far;m.texture!==null&&(m.depthNear>0&&(ut=m.depthNear),m.depthFar>0&&(St=m.depthFar)),L.near=D.near=k.near=ut,L.far=D.far=k.far=St,(N!==L.near||V!==L.far)&&(s.updateRenderState({depthNear:L.near,depthFar:L.far}),N=L.near,V=L.far),L.layers.mask=K.layers.mask|6,k.layers.mask=L.layers.mask&-5,D.layers.mask=L.layers.mask&-3;let Lt=K.parent,mt=L.cameras;H(L,Lt);for(let Ut=0;Ut<mt.length;Ut++)H(mt[Ut],Lt);L.projectionMatrix.copy(k.projectionMatrix),L.projectionMatrixInverse.copy(k.projectionMatrixInverse),I===null&&K.isPerspectiveCamera&&(I={camera:K,fov:K.fov,zoom:K.zoom}),Z(K,L,Lt)};function Z(K,ut,St){St===null?K.matrix.copy(ut.matrixWorld):(K.matrix.copy(St.matrixWorld),K.matrix.invert(),K.matrix.multiply(ut.matrixWorld)),K.matrix.decompose(K.position,K.quaternion,K.scale),K.updateMatrixWorld(!0),K.projectionMatrix.copy(ut.projectionMatrix),K.projectionMatrixInverse.copy(ut.projectionMatrixInverse),K.isPerspectiveCamera&&(K.fov=Eo*2*Math.atan(1/K.projectionMatrix.elements[5]),K.zoom=1)}this.getCamera=function(){return L},this.getFoveation=function(){if(!(c===null&&d===null))return l},this.setFoveation=function(K){l=K,c!==null&&(c.fixedFoveation=K),d!==null&&d.fixedFoveation!==void 0&&(d.fixedFoveation=K)},this.hasDepthSensing=function(){return m.texture!==null},this.getDepthSensingMesh=function(){return m.getMesh(L)},this.getCameraTexture=function(K){return g[K]};let it=null;function at(K,ut){if(u=ut.getViewerPose(h||a),p=ut,u!==null){let St=u.views;d!==null&&(t.setRenderTargetFramebuffer(v,d.framebuffer),t.setRenderTarget(v));let Lt=!1;St.length!==L.cameras.length&&(L.cameras.length=0,Lt=!0);for(let Ft=0;Ft<St.length;Ft++){let Vt=St[Ft],ne=null;if(d!==null)ne=d.getViewport(Vt);else{let ct=f.getViewSubImage(c,Vt);ne=ct.viewport,Ft===0&&(t.setRenderTargetTextures(v,ct.colorTexture,ct.depthStencilTexture),t.setRenderTarget(v))}let tt=U[Ft];tt===void 0&&(tt=new je,tt.layers.enable(Ft),tt.viewport=new _e,U[Ft]=tt),tt.matrix.fromArray(Vt.transform.matrix),tt.matrix.decompose(tt.position,tt.quaternion,tt.scale),tt.projectionMatrix.fromArray(Vt.projectionMatrix),tt.projectionMatrixInverse.copy(tt.projectionMatrix).invert(),tt.viewport.set(ne.x,ne.y,ne.width,ne.height),Ft===0&&(L.matrix.copy(tt.matrix),L.matrix.decompose(L.position,L.quaternion,L.scale)),Lt===!0&&L.cameras.push(tt)}let mt=s.enabledFeatures;if(mt&&mt.includes("depth-sensing")&&s.depthUsage=="gpu-optimized"&&x){f=i.getBinding();let Ft=f.getDepthInformation(St[0]);Ft&&Ft.isValid&&Ft.texture&&m.init(Ft,s.renderState)}if(mt&&mt.includes("camera-access")&&x){t.state.unbindTexture(),f=i.getBinding();for(let Ft=0;Ft<St.length;Ft++){let Vt=St[Ft].camera;if(Vt){let ne=g[Vt];ne||(ne=new Kr,g[Vt]=ne);let tt=f.getCameraImage(Vt);ne.sourceTexture=tt}}}}for(let St=0;St<A.length;St++){let Lt=M[St],mt=A[St];Lt!==null&&mt!==void 0&&mt.update(Lt,ut,h||a)}it&&it(K,ut),ut.detectedPlanes&&i.dispatchEvent({type:"planesdetected",data:ut}),p=null}let Rt=new Df;Rt.setAnimationLoop(at),this.setAnimationLoop=function(K){it=K},this.dispose=function(){}}},W_=new oe,Xf=new Kt;Xf.set(-1,0,0,0,1,0,0,0,1);function X_(n,t){function e(m,g){m.matrixAutoUpdate===!0&&m.updateMatrix(),g.value.copy(m.matrix)}function i(m,g){g.color.getRGB(m.fogColor.value,Xc(n)),g.isFog?(m.fogNear.value=g.near,m.fogFar.value=g.far):g.isFogExp2&&(m.fogDensity.value=g.density)}function s(m,g,_,b,v){g.isNodeMaterial?g.uniformsNeedUpdate=!1:g.isMeshBasicMaterial?r(m,g):g.isMeshLambertMaterial?(r(m,g),g.envMap&&(m.envMapIntensity.value=g.envMapIntensity)):g.isMeshToonMaterial?(r(m,g),f(m,g)):g.isMeshPhongMaterial?(r(m,g),u(m,g),g.envMap&&(m.envMapIntensity.value=g.envMapIntensity)):g.isMeshStandardMaterial?(r(m,g),c(m,g),g.isMeshPhysicalMaterial&&d(m,g,v)):g.isMeshMatcapMaterial?(r(m,g),p(m,g)):g.isMeshDepthMaterial?r(m,g):g.isMeshDistanceMaterial?(r(m,g),x(m,g)):g.isMeshNormalMaterial?r(m,g):g.isLineBasicMaterial?(a(m,g),g.isLineDashedMaterial&&o(m,g)):g.isPointsMaterial?l(m,g,_,b):g.isSpriteMaterial?h(m,g):g.isShadowMaterial?(m.color.value.copy(g.color),m.opacity.value=g.opacity):g.isShaderMaterial&&(g.uniformsNeedUpdate=!1)}function r(m,g){m.opacity.value=g.opacity,g.color&&m.diffuse.value.copy(g.color),g.emissive&&m.emissive.value.copy(g.emissive).multiplyScalar(g.emissiveIntensity),g.map&&(m.map.value=g.map,e(g.map,m.mapTransform)),g.alphaMap&&(m.alphaMap.value=g.alphaMap,e(g.alphaMap,m.alphaMapTransform)),g.bumpMap&&(m.bumpMap.value=g.bumpMap,e(g.bumpMap,m.bumpMapTransform),m.bumpScale.value=g.bumpScale,g.side===ti&&(m.bumpScale.value*=-1)),g.normalMap&&(m.normalMap.value=g.normalMap,e(g.normalMap,m.normalMapTransform),m.normalScale.value.copy(g.normalScale),g.side===ti&&m.normalScale.value.negate()),g.displacementMap&&(m.displacementMap.value=g.displacementMap,e(g.displacementMap,m.displacementMapTransform),m.displacementScale.value=g.displacementScale,m.displacementBias.value=g.displacementBias),g.emissiveMap&&(m.emissiveMap.value=g.emissiveMap,e(g.emissiveMap,m.emissiveMapTransform)),g.specularMap&&(m.specularMap.value=g.specularMap,e(g.specularMap,m.specularMapTransform)),g.alphaTest>0&&(m.alphaTest.value=g.alphaTest);let _=t.get(g),b=_.envMap,v=_.envMapRotation;b&&(m.envMap.value=b,m.envMapRotation.value.setFromMatrix4(W_.makeRotationFromEuler(v)).transpose(),b.isCubeTexture&&b.isRenderTargetTexture===!1&&m.envMapRotation.value.premultiply(Xf),m.reflectivity.value=g.reflectivity,m.ior.value=g.ior,m.refractionRatio.value=g.refractionRatio),g.lightMap&&(m.lightMap.value=g.lightMap,m.lightMapIntensity.value=g.lightMapIntensity,e(g.lightMap,m.lightMapTransform)),g.aoMap&&(m.aoMap.value=g.aoMap,m.aoMapIntensity.value=g.aoMapIntensity,e(g.aoMap,m.aoMapTransform))}function a(m,g){m.diffuse.value.copy(g.color),m.opacity.value=g.opacity,g.map&&(m.map.value=g.map,e(g.map,m.mapTransform))}function o(m,g){m.dashSize.value=g.dashSize,m.totalSize.value=g.dashSize+g.gapSize,m.scale.value=g.scale}function l(m,g,_,b){m.diffuse.value.copy(g.color),m.opacity.value=g.opacity,m.size.value=g.size*_,m.scale.value=b*.5,g.map&&(m.map.value=g.map,e(g.map,m.uvTransform)),g.alphaMap&&(m.alphaMap.value=g.alphaMap,e(g.alphaMap,m.alphaMapTransform)),g.alphaTest>0&&(m.alphaTest.value=g.alphaTest)}function h(m,g){m.diffuse.value.copy(g.color),m.opacity.value=g.opacity,m.rotation.value=g.rotation,g.map&&(m.map.value=g.map,e(g.map,m.mapTransform)),g.alphaMap&&(m.alphaMap.value=g.alphaMap,e(g.alphaMap,m.alphaMapTransform)),g.alphaTest>0&&(m.alphaTest.value=g.alphaTest)}function u(m,g){m.specular.value.copy(g.specular),m.shininess.value=Math.max(g.shininess,1e-4)}function f(m,g){g.gradientMap&&(m.gradientMap.value=g.gradientMap)}function c(m,g){m.metalness.value=g.metalness,g.metalnessMap&&(m.metalnessMap.value=g.metalnessMap,e(g.metalnessMap,m.metalnessMapTransform)),m.roughness.value=g.roughness,g.roughnessMap&&(m.roughnessMap.value=g.roughnessMap,e(g.roughnessMap,m.roughnessMapTransform)),g.envMap&&(m.envMapIntensity.value=g.envMapIntensity)}function d(m,g,_){m.ior.value=g.ior,g.diffuseRoughness>0&&(m.diffuseRoughness.value=g.diffuseRoughness,g.diffuseRoughnessMap&&(m.diffuseRoughnessMap.value=g.diffuseRoughnessMap,e(g.diffuseRoughnessMap,m.diffuseRoughnessMapTransform))),g.sheen>0&&(m.sheenColor.value.copy(g.sheenColor).multiplyScalar(g.sheen),m.sheenRoughness.value=g.sheenRoughness,g.sheenColorMap&&(m.sheenColorMap.value=g.sheenColorMap,e(g.sheenColorMap,m.sheenColorMapTransform)),g.sheenRoughnessMap&&(m.sheenRoughnessMap.value=g.sheenRoughnessMap,e(g.sheenRoughnessMap,m.sheenRoughnessMapTransform))),g.clearcoat>0&&(m.clearcoat.value=g.clearcoat,m.clearcoatRoughness.value=g.clearcoatRoughness,g.clearcoatMap&&(m.clearcoatMap.value=g.clearcoatMap,e(g.clearcoatMap,m.clearcoatMapTransform)),g.clearcoatRoughnessMap&&(m.clearcoatRoughnessMap.value=g.clearcoatRoughnessMap,e(g.clearcoatRoughnessMap,m.clearcoatRoughnessMapTransform)),g.clearcoatNormalMap&&(m.clearcoatNormalMap.value=g.clearcoatNormalMap,e(g.clearcoatNormalMap,m.clearcoatNormalMapTransform),m.clearcoatNormalScale.value.copy(g.clearcoatNormalScale),g.side===ti&&m.clearcoatNormalScale.value.negate())),g.dispersion>0&&(m.dispersion.value=g.dispersion),g.retroreflectivity>0&&(m.retroreflectivity.value=g.retroreflectivity),g.iridescence>0&&(m.iridescence.value=g.iridescence,m.iridescenceIOR.value=g.iridescenceIOR,m.iridescenceThicknessMinimum.value=g.iridescenceThicknessMinimum,m.iridescenceThicknessMaximum.value=g.iridescenceThicknessMaximum,g.iridescenceMap&&(m.iridescenceMap.value=g.iridescenceMap,e(g.iridescenceMap,m.iridescenceMapTransform)),g.iridescenceThicknessMap&&(m.iridescenceThicknessMap.value=g.iridescenceThicknessMap,e(g.iridescenceThicknessMap,m.iridescenceThicknessMapTransform))),g.transmission>0&&(m.transmission.value=g.transmission,m.transmissionSamplerMap.value=_.texture,m.transmissionSamplerSize.value.set(_.width,_.height),g.transmissionMap&&(m.transmissionMap.value=g.transmissionMap,e(g.transmissionMap,m.transmissionMapTransform)),m.thickness.value=g.thickness,g.thicknessMap&&(m.thicknessMap.value=g.thicknessMap,e(g.thicknessMap,m.thicknessMapTransform)),m.attenuationDistance.value=g.attenuationDistance,m.attenuationColor.value.copy(g.attenuationColor)),g.anisotropy>0&&(m.anisotropyVector.value.set(g.anisotropy*Math.cos(g.anisotropyRotation),g.anisotropy*Math.sin(g.anisotropyRotation)),g.anisotropyMap&&(m.anisotropyMap.value=g.anisotropyMap,e(g.anisotropyMap,m.anisotropyMapTransform))),m.specularIntensity.value=g.specularIntensity,m.specularColor.value.copy(g.specularColor),g.specularColorMap&&(m.specularColorMap.value=g.specularColorMap,e(g.specularColorMap,m.specularColorMapTransform)),g.specularIntensityMap&&(m.specularIntensityMap.value=g.specularIntensityMap,e(g.specularIntensityMap,m.specularIntensityMapTransform))}function p(m,g){g.matcap&&(m.matcap.value=g.matcap)}function x(m,g){let _=t.get(g).light;m.referencePosition.value.setFromMatrixPosition(_.matrixWorld),m.nearDistance.value=_.shadow.camera.near,m.farDistance.value=_.shadow.camera.far}return{refreshFogUniforms:i,refreshMaterialUniforms:s}}function q_(n,t,e,i){let s={},r={};function a(_,b){let v=b.program;i.uniformBlockBinding(_,v,s[_.id])}function o(_,b){let v=s[_.id];v===void 0&&(p(_),v=l(_),s[_.id]=v,_.addEventListener("dispose",m));let A=b.program;i.updateUBOMapping(_,A);let M=t.render.frame;r[_.id]!==M&&(h(_),r[_.id]=M)}function l(_){let b=n.createBuffer(),v=_.__size,A=_.usage;return n.bindBuffer(n.UNIFORM_BUFFER,b),n.bufferData(n.UNIFORM_BUFFER,v,A),n.bindBuffer(n.UNIFORM_BUFFER,null),b}function h(_){let b=s[_.id],v=_.uniforms,A=_.__cache;n.bindBuffer(n.UNIFORM_BUFFER,b);for(let M=0,y=v.length;M<y;M++){let T=v[M];if(Array.isArray(T))for(let I=0,k=T.length;I<k;I++)u(T[I],M,I,A);else u(T,M,0,A)}n.bindBuffer(n.UNIFORM_BUFFER,null)}function u(_,b,v,A){if(c(_,b,v,A)===!0){let M=_.__offset,y=_.value;if(Array.isArray(y)){let T=0;for(let I=0;I<y.length;I++){let k=y[I],D=x(k,!0);f(k,_.__data,T),T+=D.storage/Float32Array.BYTES_PER_ELEMENT}}else f(y,_.__data,0);n.bufferSubData(n.UNIFORM_BUFFER,M,_.__data)}}function f(_,b,v){typeof _=="number"||typeof _=="boolean"?b[v]=_:_.isMatrix3?(b[v]=_.elements[0],b[v+1]=_.elements[1],b[v+2]=_.elements[2],b[v+3]=0,b[v+4]=_.elements[3],b[v+5]=_.elements[4],b[v+6]=_.elements[5],b[v+7]=0,b[v+8]=_.elements[6],b[v+9]=_.elements[7],b[v+10]=_.elements[8],b[v+11]=0):ArrayBuffer.isView(_)?b.set(_.subarray(0,b.length-v),v):_.toArray(b,v)}function c(_,b,v,A){let M=_.value,y=b+"_"+v;if(Array.isArray(M)){A[y]===void 0&&(A[y]=[]);let T=A[y],I=!1;for(let k=0;k<M.length;k++)d(M[k],T,k)===!0&&(I=!0);return I}return d(M,A,y)}function d(_,b,v){if(b[v]===void 0)return typeof _=="number"||typeof _=="boolean"?b[v]=_:ArrayBuffer.isView(_)?b[v]=_.slice():b[v]=_.clone(),!0;{let A=b[v];if(typeof _=="number"||typeof _=="boolean"){if(A!==_)return b[v]=_,!0}else{if(ArrayBuffer.isView(_))return!0;if(A.equals(_)===!1)return A.copy(_),!0}}return!1}function p(_){let b=_.uniforms,v=0,A=16;for(let y=0,T=b.length;y<T;y++){let I=Array.isArray(b[y])?b[y]:[b[y]];for(let k=0,D=I.length;k<D;k++){let U=I[k],L=Array.isArray(U.value)?U.value:[U.value],N=Array.isArray(b[y])||Array.isArray(U.value),V=v;for(let C=0,W=L.length;C<W;C++){let H=L[C],Z=x(H,N),it=v%A,at=it%Z.boundary,Rt=it+at;v+=at,Rt!==0&&A-Rt<Z.storage&&(v+=A-Rt),C===0&&(V=v),v+=Z.storage}let B=U.type==="int"?Int32Array:U.type==="uint"?Uint32Array:Float32Array;U.__data=new B((v-V)/Float32Array.BYTES_PER_ELEMENT),U.__offset=V}}let M=v%A;return M>0&&(v+=A-M),_.__size=v,_.__cache={},this}function x(_,b){let v={boundary:0,storage:0};return typeof _=="number"||typeof _=="boolean"?(v.boundary=4,v.storage=4):_.isVector2?(v.boundary=8,v.storage=8):_.isVector3||_.isColor?(v.boundary=16,v.storage=12):_.isVector4?(v.boundary=16,v.storage=16):_.isMatrix3?(v.boundary=16,v.storage=48):_.isMatrix4?(v.boundary=16,v.storage=64):_.isTexture?Wt("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(_)?(v.boundary=16,v.storage=_.byteLength):Wt("WebGLRenderer: Unsupported uniform value type.",_),b===!0&&(v.boundary=16,v.storage=Math.ceil(v.storage/16)*16),v}function m(_){let b=_.target;b.removeEventListener("dispose",m),n.deleteBuffer(s[b.id]),delete s[b.id],delete r[b.id]}function g(){for(let _ in s)n.deleteBuffer(s[_]);s={},r={}}return{bind:a,update:o,dispose:g}}var Y_=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),hn=null;function K_(){return hn===null&&(hn=new Wr(Y_,16,16,Xn,Hi),hn.name="DFG_LUT",hn.minFilter=Qe,hn.magFilter=Qe,hn.wrapS=Ri,hn.wrapT=Ri,hn.generateMipmaps=!1,hn.needsUpdate=!0),hn}var Wl=class{constructor(t={}){let{canvas:e=ef(),context:i=null,depth:s=!0,stencil:r=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:h=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:f=!1,reversedDepthBuffer:c=!1,outputBufferType:d=Si}=t;this.isWebGLRenderer=!0;let p;if(i!==null){if(typeof WebGLRenderingContext<"u"&&i instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");p=i.getContextAttributes().alpha}else p=a;let x=d,m=new Set([ol,al,rl]),g=new Set([Si,Vi,rr,ys,il,nl]),_=new Uint32Array(4),b=new Int32Array(4),v={textures:[],min:[],max:[],resolution:[],intensity:[]},A=null,M=null,y=[],T=[],I=null;this.domElement=e,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Pi,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let k=this,D=!1,U=null,L=null,N=null,V=null;this._outputColorSpace=We;let B=0,C=0,W=null,H=-1,Z=null,it=new _e,at=new _e,Rt=null,K=new de(0),ut=0,St=e.width,Lt=e.height,mt=1,Ut=null,xe=null,Ft=new _e(0,0,St,Lt),Vt=new _e(0,0,St,Lt),ne=!1,tt=new cs,ct=new Po,ot=!1,kt=!1,_t=new oe,$t=new z,Nt=new _e,se={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},le=!1;function me(){return W===null?mt:1}let O=i;function Ue(w,F){return e.getContext(w,F)}let re,Me,dt,ze,Bt,Yt,E,S,X,nt,et,ft,gt,j,Q,pt,Ct,P,J,st,lt,vt,Mt;try{let w={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:l,preserveDrawingBuffer:h,powerPreference:u,failIfMajorPerformanceCaveat:f};if("setAttribute"in e&&e.setAttribute("data-engine",`three.js r${"188"}`),e.addEventListener("webglcontextlost",Zt,!1),e.addEventListener("webglcontextrestored",Dt,!1),e.addEventListener("webglcontextcreationerror",bt,!1),O===null){let F="webgl2";if(O=Ue(F,w),O===null)throw Ue(F)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Ht()}catch(w){throw e.removeEventListener("webglcontextlost",Zt,!1),e.removeEventListener("webglcontextrestored",Dt,!1),e.removeEventListener("webglcontextcreationerror",bt,!1),Gt("WebGLRenderer: "+w.message),w}function Ht(){re=new rx(O),re.init(),lt=new G_(O,re),Me=new Ky(O,re,t,lt),dt=new O_(O,re),Me.reversedDepthBuffer&&c&&dt.buffers.depth.setReversed(!0),L=O.createFramebuffer(),N=O.createFramebuffer(),V=O.createFramebuffer(),ze=new lx(O),Bt=new w_,Yt=new B_(O,re,dt,Bt,Me,lt,ze),E=new sx(k),S=new o0(O),vt=new qy(O,S),X=new ax(O,S,ze,vt),nt=new cx(O,X,S,vt,ze),P=new hx(O,Me,Yt),Q=new $y(Bt),et=new T_(k,E,re,Me,vt,Q),ft=new X_(k,Bt),gt=new E_,j=new L_(re),Ct=new Xy(k,E,dt,nt,p,l),pt=new F_(k,nt,Me),Mt=new q_(O,ze,Me,dt),J=new Yy(O,re,ze),st=new ox(O,re,ze),ze.programs=et.programs,k.capabilities=Me,k.extensions=re,k.properties=Bt,k.renderLists=gt,k.shadowMap=pt,k.state=dt,k.info=ze}x!==Si&&(I=new dx(x,e.width,e.height,o,s,r));let rt=new ru(k,O);this.xr=rt,this.getContext=function(){return O},this.getContextAttributes=function(){return O.getContextAttributes()},this.forceContextLoss=function(){let w=re.get("WEBGL_lose_context");w&&w.loseContext()},this.forceContextRestore=function(){let w=re.get("WEBGL_lose_context");w&&w.restoreContext()},this.getPixelRatio=function(){return mt},this.setPixelRatio=function(w){w===void 0||w===mt||(mt=w,this.setSize(St,Lt,!1))},this.getSize=function(w){return w.set(St,Lt)},this.setSize=function(w,F,$=!0){if(rt.isPresenting){Wt("WebGLRenderer: Can't change size while VR device is presenting.");return}St=w,Lt=F,e.width=Math.floor(w*mt),e.height=Math.floor(F*mt),$===!0&&(e.style.width=w+"px",e.style.height=F+"px"),I!==null&&I.setSize(e.width,e.height),this.setViewport(0,0,w,F)},this.getDrawingBufferSize=function(w){return w.set(St*mt,Lt*mt).floor()},this.setDrawingBufferSize=function(w,F,$){St=w,Lt=F,mt=$,e.width=Math.floor(w*$),e.height=Math.floor(F*$),I!==null&&I.setSize(e.width,e.height),this.setViewport(0,0,w,F)},this.setEffects=function(w){if(x===Si){Gt("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(w){for(let F=0;F<w.length;F++)if(w[F].isOutputPass===!0){Wt("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}I.setEffects(w||[])},this.getCurrentViewport=function(w){return w.copy(it)},this.getViewport=function(w){return w.copy(Ft)},this.setViewport=function(w,F,$,q){w.isVector4?Ft.set(w.x,w.y,w.z,w.w):Ft.set(w,F,$,q),dt.viewport(it.copy(Ft).multiplyScalar(me()).round())},this.getScissor=function(w){return w.copy(Vt)},this.setScissor=function(w,F,$,q){w.isVector4?Vt.set(w.x,w.y,w.z,w.w):Vt.set(w,F,$,q),dt.scissor(at.copy(Vt).multiplyScalar(me()).round())},this.getScissorTest=function(){return ne},this.setScissorTest=function(w){dt.setScissorTest(ne=w)},this.setOpaqueSort=function(w){Ut=w},this.setTransparentSort=function(w){xe=w},this.getClearColor=function(w){return w.copy(Ct.getClearColor())},this.setClearColor=function(){Ct.setClearColor(...arguments)},this.getClearAlpha=function(){return Ct.getClearAlpha()},this.setClearAlpha=function(){Ct.setClearAlpha(...arguments)},this.clear=function(w=!0,F=!0,$=!0){let q=0;if(w){let Y=!1;if(W!==null){let yt=W.texture.format;Y=m.has(yt)}if(Y){let yt=W.texture.type,It=g.has(yt),xt=Ct.getClearColor(),wt=Ct.getClearAlpha(),Ot=xt.r,qt=xt.g,he=xt.b;It?(_[0]=Ot,_[1]=qt,_[2]=he,_[3]=wt,O.clearBufferuiv(O.COLOR,0,_)):(b[0]=Ot,b[1]=qt,b[2]=he,b[3]=wt,O.clearBufferiv(O.COLOR,0,b))}else q|=O.COLOR_BUFFER_BIT}F&&(q|=O.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),$&&(q|=O.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),q!==0&&O.clear(q)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(w){w.setRenderer(this),U=w},this.dispose=function(){e.removeEventListener("webglcontextlost",Zt,!1),e.removeEventListener("webglcontextrestored",Dt,!1),e.removeEventListener("webglcontextcreationerror",bt,!1),I!==null&&I.dispose(),Ct.dispose(),gt.dispose(),j.dispose(),Yt.dispose(),Bt.dispose(),E.dispose(),nt.dispose(),X.dispose(),vt.dispose(),Mt.dispose(),et.dispose(),rt.dispose(),rt.removeEventListener("sessionstart",Du),rt.removeEventListener("sessionend",Nu),ts.stop()};function Zt(w){w.preventDefault(),Vc("WebGLRenderer: Context Lost."),D=!0}function Dt(){Vc("WebGLRenderer: Context Restored."),D=!1;let w=ze.autoReset,F=pt.enabled,$=pt.autoUpdate,q=pt.needsUpdate,Y=pt.type;Ht(),ze.autoReset=w,pt.enabled=F,pt.autoUpdate=$,pt.needsUpdate=q,pt.type=Y}function bt(w){Gt("WebGLRenderer: A WebGL context could not be created. Reason: ",w.statusMessage)}function Jt(w){let F=w.target;F.removeEventListener("dispose",Jt),Fe(F)}function Fe(w){Di(w),Bt.remove(w)}function Di(w){let F=Bt.get(w).programs;F!==void 0&&(F.forEach(function($){et.releaseProgram($)}),(w.isShaderMaterial||w.isNodeMaterial)&&et.releaseShaderCache(w))}this.renderBufferDirect=function(w,F,$,q,Y,yt){F===null&&(F=se);let It=Y.isMesh&&Y.matrixWorld.determinantAffine()<0,xt=Xp(w,F,$,q,Y);dt.setMaterial(q,It);let wt=$.index,Ot=1;if(q.wireframe===!0){if(wt=X.getWireframeAttribute($),wt===void 0)return;Ot=2}let qt=$.drawRange,he=$.attributes.position,zt=qt.start*Ot,ae=(qt.start+qt.count)*Ot;yt!==null&&(zt=Math.max(zt,yt.start*Ot),ae=Math.min(ae,(yt.start+yt.count)*Ot)),wt!==null?(zt=Math.max(zt,0),ae=Math.min(ae,wt.count)):he!=null&&(zt=Math.max(zt,0),ae=Math.min(ae,he.count));let De=ae-zt;if(De<0||De===1/0)return;vt.setup(Y,q,xt,$,wt);let we,be=J;if(wt!==null&&(we=S.get(wt),be=st,be.setIndex(we)),Y.isMesh)q.wireframe===!0?(dt.setLineWidth(q.wireframeLinewidth*me()),be.setMode(O.LINES)):be.setMode(O.TRIANGLES);else if(Y.isLine){let ei=q.linewidth;ei===void 0&&(ei=1),dt.setLineWidth(ei*me()),Y.isLineSegments?be.setMode(O.LINES):Y.isLineLoop?be.setMode(O.LINE_LOOP):be.setMode(O.LINE_STRIP)}else Y.isPoints?be.setMode(O.POINTS):Y.isSprite&&be.setMode(O.TRIANGLES);if(Y.isBatchedMesh)if(re.get("WEBGL_multi_draw"))be.renderMultiDraw(Y._multiDrawStarts,Y._multiDrawCounts,Y._multiDrawCount);else{let ei=Y._multiDrawStarts,Pt=Y._multiDrawCounts,ci=Y._multiDrawCount,ge=wt?S.get(wt).bytesPerElement:1,es=Bt.get(q).currentProgram.getUniforms();for(let ii=0;ii<ci;ii++)es.setValue(O,"_gl_DrawID",ii),be.render(ei[ii]/ge,Pt[ii])}else if(Y.isInstancedMesh)be.renderInstances(zt,De,Y.count);else if($.isInstancedBufferGeometry){let ei=$._maxInstanceCount!==void 0?$._maxInstanceCount:1/0,Pt=Math.min($.instanceCount,ei);be.renderInstances(zt,De,Pt)}else be.render(zt,De)};function zu(w,F,$,q){U!==null&&w.isNodeMaterial&&U.setObject(q,w),ot===!0&&Q.setState(w,$,!1),w.transparent===!0&&w.side===Ii&&w.forceSinglePass===!1?(w.side=ti,w.needsUpdate=!0,wr(w,F,q),w.side=on,w.needsUpdate=!0,wr(w,F,q),w.side=Ii):wr(w,F,q)}this.compile=function(w,F,$=null){$===null&&($=w),U!==null&&U.renderStart(w,F,$),M=j.get($),M.init(F),T.push(M),$.traverseVisible(function(Y){Y.isLight&&Y.layers.test(F.layers)&&(M.pushLight(Y),Y.castShadow&&M.pushShadow(Y))}),w!==$&&w.traverseVisible(function(Y){Y.isLight&&Y.layers.test(F.layers)&&(M.pushLight(Y),Y.castShadow&&M.pushShadow(Y))}),M.setupLights(),U!==null&&U.updateLights(M.state.lightsArray),kt=this.localClippingEnabled,ot=Q.init(this.clippingPlanes,kt),ot===!0&&Q.setGlobalState(this.clippingPlanes,F),U!==null&&pt.render(M.state.shadowsArray,$,F);let q=new Set;return w.traverse(function(Y){if(!(Y.isMesh||Y.isPoints||Y.isLine||Y.isSprite))return;let yt=Y.material;if(yt)if(Array.isArray(yt))for(let It=0;It<yt.length;It++){let xt=yt[It];zu(xt,$,F,Y),q.add(xt)}else zu(yt,$,F,Y),q.add(yt)}),M=T.pop(),U!==null&&U.renderEnd(),q},this.compileAsync=function(w,F,$=null){let q=this.compile(w,F,$);return new Promise(Y=>{function yt(){if(q.forEach(function(It){let wt=Bt.get(It).currentProgram;(wt===void 0||wt.isReady())&&q.delete(It)}),q.size===0){Y(w);return}setTimeout(yt,10)}re.get("KHR_parallel_shader_compile")!==null?yt():setTimeout(yt,10)})};let Ph=null;function Hp(w){Ph&&Ph(w)}function Du(){ts.stop()}function Nu(){ts.start()}let ts=new Df;ts.setAnimationLoop(Hp),typeof self<"u"&&ts.setContext(self),this.setAnimationLoop=function(w){Ph=w,rt.setAnimationLoop(w),w===null?ts.stop():ts.start()},rt.addEventListener("sessionstart",Du),rt.addEventListener("sessionend",Nu),this.render=function(w,F){if(F!==void 0&&F.isCamera!==!0){Gt("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(D===!0)return;U!==null&&U.renderStart(w,F);let $=rt.enabled===!0&&rt.isPresenting===!0,q=I!==null&&(W===null||$)&&I.begin(k,W);if(w.matrixWorldAutoUpdate===!0&&w.updateMatrixWorld(),F.parent===null&&F.matrixWorldAutoUpdate===!0&&F.updateMatrixWorld(),rt.enabled===!0&&rt.isPresenting===!0&&(I===null||I.isCompositing()===!1)&&(rt.cameraAutoUpdate===!0&&rt.updateCamera(F),F=rt.getCamera()),w.isScene===!0&&w.onBeforeRender(k,w,F,W),M=j.get(w,T.length),M.init(F),M.state.textureUnits=Yt.getTextureUnits(),T.push(M),_t.multiplyMatrices(F.projectionMatrix,F.matrixWorldInverse),F.isArrayCamera?ct.setFromArrayCamera(F):tt.setFromProjectionMatrix(_t,Ci,F.reversedDepth),kt=this.localClippingEnabled,ot=Q.init(this.clippingPlanes,kt),A=gt.get(w,y.length),A.init(),y.push(A),this.info.render.frame++,rt.enabled===!0&&rt.isPresenting===!0){let It=k.xr.getDepthSensingMesh();It!==null&&Lh(It,F,-1/0,k.sortObjects)}Lh(w,F,0,k.sortObjects),A.finish(),U!==null&&U.updateLights(M.state.lightsArray),k.sortObjects===!0&&A.sort(Ut,xe),le=rt.enabled===!1||rt.isPresenting===!1||rt.hasDepthSensing()===!1,le&&Ct.addToRenderList(A,w),this.info.autoReset===!0&&this.info.reset(),ot===!0&&Q.beginShadows();let Y=M.state.shadowsArray;if(pt.render(Y,w,F),ot===!0&&Q.endShadows(),(q&&I.hasRenderPass())===!1){let It=A.opaque,xt=A.transmissive;if(M.setupLights(),F.isArrayCamera){let wt=F.cameras;if(xt.length>0)for(let Ot=0,qt=wt.length;Ot<qt;Ot++){let he=wt[Ot];Fu(It,xt,w,he)}le&&Ct.render(w);for(let Ot=0,qt=wt.length;Ot<qt;Ot++){let he=wt[Ot];Uu(A,w,he,he.viewport)}}else xt.length>0&&Fu(It,xt,w,F),le&&Ct.render(w),Uu(A,w,F)}W!==null&&C===0&&(Yt.updateMultisampleRenderTarget(W),Yt.updateRenderTargetMipmap(W)),q&&I.end(k),w.isScene===!0&&w.onAfterRender(k,w,F),vt.resetDefaultState(),H=-1,Z=null,T.pop(),T.length>0?(M=T[T.length-1],Yt.setTextureUnits(M.state.textureUnits),ot===!0&&Q.setGlobalState(k.clippingPlanes,M.state.camera)):M=null,y.pop(),y.length>0?A=y[y.length-1]:A=null,U!==null&&U.renderEnd()};function Lh(w,F,$,q){if(w.visible===!1)return;if(w.layers.test(F.layers)){if(w.isGroup)$=w.renderOrder;else if(w.isLOD)w.autoUpdate===!0&&w.update(F);else if(w.isLight)M.pushLight(w),w.castShadow&&M.pushShadow(w);else if(w.isSprite){let It=F.isArrayCamera?ct:tt;if(!w.frustumCulled||w.intersectsFrustum(It)){q&&Nt.setFromMatrixPosition(w.matrixWorld).applyMatrix4(_t);let xt=nt.update(w),wt=w.material;wt.visible&&A.push(w,xt,wt,$,Nt.z,null,F)}}else if(w.isMesh||w.isLine||w.isPoints){let It=F.isArrayCamera?ct:tt;if(!w.frustumCulled||w.intersectsFrustum(It)){let xt=nt.update(w),wt=w.material;if(q&&(w.boundingSphere!==void 0?(w.boundingSphere===null&&w.computeBoundingSphere(),Nt.copy(w.boundingSphere.center)):(xt.boundingSphere===null&&xt.computeBoundingSphere(),Nt.copy(xt.boundingSphere.center)),Nt.applyMatrix4(w.matrixWorld).applyMatrix4(_t)),Array.isArray(wt)){let Ot=xt.groups;for(let qt=0,he=Ot.length;qt<he;qt++){let zt=Ot[qt],ae=wt[zt.materialIndex];ae&&ae.visible&&A.push(w,xt,ae,$,Nt.z,zt,F)}}else wt.visible&&A.push(w,xt,wt,$,Nt.z,null,F)}}}let yt=w.children;for(let It=0,xt=yt.length;It<xt;It++)Lh(yt[It],F,$,q)}function Uu(w,F,$,q){let{opaque:Y,transmissive:yt,transparent:It}=w;M.setupLightsView($),ot===!0&&Q.setGlobalState(k.clippingPlanes,$),q&&dt.viewport(it.copy(q)),Y.length>0&&Fa(Y,F,$),yt.length>0&&Fa(yt,F,$),It.length>0&&Fa(It,F,$),dt.buffers.depth.setTest(!0),dt.buffers.depth.setMask(!0),dt.buffers.color.setMask(!0),dt.setPolygonOffset(!1)}function Fu(w,F,$,q){if(($.isScene===!0?$.overrideMaterial:null)!==null)return;if(M.state.transmissionRenderTarget[q.id]===void 0){let zt=re.has("EXT_color_buffer_half_float")||re.has("EXT_color_buffer_float");M.state.transmissionRenderTarget[q.id]=new xi(1,1,{generateMipmaps:!0,type:zt?Hi:Si,minFilter:gs,samples:Math.max(4,Me.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:ce.workingColorSpace})}let yt=M.state.transmissionRenderTarget[q.id],It=q.viewport||it;yt.setSize(It.z*k.transmissionResolutionScale,It.w*k.transmissionResolutionScale);let xt=k.getRenderTarget(),wt=k.getActiveCubeFace(),Ot=k.getActiveMipmapLevel();k.setRenderTarget(yt),k.getClearColor(K),ut=k.getClearAlpha(),ut<1&&k.setClearColor(16777215,.5),k.clear(),le&&Ct.render($);let qt=k.toneMapping;k.toneMapping=Pi;let he=q.viewport;if(q.viewport!==void 0&&(q.viewport=void 0),M.setupLightsView(q),ot===!0&&Q.setGlobalState(k.clippingPlanes,q),Fa(w,$,q),Yt.updateMultisampleRenderTarget(yt),Yt.updateRenderTargetMipmap(yt),re.has("WEBGL_multisampled_render_to_texture")===!1){let zt=!1;for(let ae=0,De=F.length;ae<De;ae++){let we=F[ae],{object:be,geometry:ei,material:Pt,group:ci}=we;if(Pt.side===Ii&&be.layers.test(q.layers)){let ge=Pt.side;Pt.side=ti,Pt.needsUpdate=!0,Ou(be,$,q,ei,Pt,ci),Pt.side=ge,Pt.needsUpdate=!0,zt=!0}}zt===!0&&(Yt.updateMultisampleRenderTarget(yt),Yt.updateRenderTargetMipmap(yt))}k.setRenderTarget(xt,wt,Ot),k.setClearColor(K,ut),he!==void 0&&(q.viewport=he),k.toneMapping=qt}function Fa(w,F,$){let q=F.isScene===!0?F.overrideMaterial:null;for(let Y=0,yt=w.length;Y<yt;Y++){let It=w[Y],{object:xt,geometry:wt,group:Ot}=It,qt=It.material;qt.allowOverride===!0&&q!==null&&(qt=q),xt.layers.test($.layers)&&Ou(xt,F,$,wt,qt,Ot)}}function Ou(w,F,$,q,Y,yt){U!==null&&Y.isNodeMaterial&&U.setObject(w,Y),w.onBeforeRender(k,F,$,q,Y,yt),w.modelViewMatrix.multiplyMatrices($.matrixWorldInverse,w.matrixWorld),w.normalMatrix.getNormalMatrix(w.modelViewMatrix),Y.onBeforeRender(k,F,$,q,w,yt),Y.transparent===!0&&Y.side===Ii&&Y.forceSinglePass===!1?(Y.side=ti,Y.needsUpdate=!0,k.renderBufferDirect($,F,q,Y,w,yt),Y.side=on,Y.needsUpdate=!0,k.renderBufferDirect($,F,q,Y,w,yt),Y.side=Ii):k.renderBufferDirect($,F,q,Y,w,yt),w.onAfterRender(k,F,$,q,Y,yt)}function Bu(w){let F=0;for(let $ of w)$.texture!==null&&F++;return F}function wr(w,F,$){F.isScene!==!0&&(F=se);let q=Bt.get(w),Y=M.state.lights,yt=M.state.shadowsArray,It=Y.state.version,xt=et.getParameters(w,Y.state,yt,F,$,M.state.lightProbeGridArray),wt=et.getProgramCacheKey(xt),Ot=q.programs;q.environment=w.isMeshStandardMaterial||w.isMeshLambertMaterial||w.isMeshPhongMaterial?F.environment:null,q.fog=F.fog;let qt=w.isMeshStandardMaterial||w.isMeshLambertMaterial&&!w.envMap||w.isMeshPhongMaterial&&!w.envMap;q.envMap=E.get(w.envMap||q.environment,qt),q.envMapRotation=q.environment!==null&&w.envMap===null?F.environmentRotation:w.envMapRotation,Ot===void 0&&(w.addEventListener("dispose",Jt),Ot=new Map,q.programs=Ot,q.programVariants=new Map);let he=Ot.get(wt);if(he!==void 0){if(q.currentProgram===he&&q.lightsStateVersion===It)return Vu(w,xt),he}else xt.uniforms=et.getUniforms(w),U!==null&&w.isNodeMaterial&&U.build(w,$,xt),w.onBeforeCompile(xt,k),he=et.acquireProgram(xt,wt),Ot.set(wt,he),q.uniforms=xt.uniforms;let zt=q.uniforms;return(!w.isShaderMaterial&&!w.isRawShaderMaterial||w.clipping===!0)&&(zt.clippingPlanes=Q.uniform),Vu(w,xt),q.needsLights=Yp(w),q.lightsStateVersion=It,q.needsLights&&(zt.ambientLightColor.value=Y.state.ambient,zt.sunLights.value=Y.state.sun,zt.sunLightShadows.value=Y.state.sunShadow,zt.directionalLights.value=Y.state.directional,zt.directionalLightShadows.value=Y.state.directionalShadow,zt.spotLights.value=Y.state.spot,zt.spotLightShadows.value=Y.state.spotShadow,zt.rectAreaLights.value=Y.state.rectArea,zt.ltc_1.value=Y.state.rectAreaLTC1,zt.ltc_2.value=Y.state.rectAreaLTC2,zt.pointLights.value=Y.state.point,zt.pointLightShadows.value=Y.state.pointShadow,zt.hemisphereLights.value=Y.state.hemi,zt.sunShadowMatrix.value=Y.state.sunShadowMatrix,zt.sunShadowCascade.value=Y.state.sunShadowCascade,zt.directionalShadowMatrix.value=Y.state.directionalShadowMatrix,zt.spotLightMatrix.value=Y.state.spotLightMatrix,zt.spotLightMap.value=Y.state.spotLightMap,zt.pointShadowMatrix.value=Y.state.pointShadowMatrix),q.numLightProbeGrids=Bu(M.state.lightProbeGridArray),q.currentProgram=he,q.uniformsList=null,he}function Wp(w,F,$,q,Y){let yt=Bt.get(w),It=yt.currentProgram.id+","+q+","+Y,xt=yt.programVariants.get(It);return xt===void 0?(xt=wr(w,F,$),yt.programVariants.set(It,xt)):(yt.currentProgram=xt,yt.uniformsList=null,yt.outputColorSpace=q,yt.toneMapping=Y),xt}function Gu(w){if(w.uniformsList===null){let F=w.currentProgram.getUniforms();w.uniformsList=or.seqWithValue(F.seq,w.uniforms)}return w.uniformsList}function Vu(w,F){let $=Bt.get(w);$.outputColorSpace=F.outputColorSpace,$.batching=F.batching,$.batchingColor=F.batchingColor,$.instancing=F.instancing,$.instancingColor=F.instancingColor,$.instancingMorph=F.instancingMorph,$.skinning=F.skinning,$.morphTargets=F.morphTargets,$.morphNormals=F.morphNormals,$.morphColors=F.morphColors,$.morphTargetsCount=F.morphTargetsCount,$.numClippingPlanes=F.numClippingPlanes,$.numIntersection=F.numClipIntersection,$.vertexAlphas=F.vertexAlphas,$.vertexTangents=F.vertexTangents,$.toneMapping=F.toneMapping}function Xp(w,F,$,q,Y){F.isScene!==!0&&(F=se),Yt.resetTextureUnits();let yt=F.fog,It=q.isMeshStandardMaterial||q.isMeshLambertMaterial||q.isMeshPhongMaterial?F.environment:null,xt=W===null?k.outputColorSpace:W.isXRRenderTarget===!0?W.texture.colorSpace:ce.workingColorSpace,wt=q.isMeshStandardMaterial||q.isMeshLambertMaterial&&!q.envMap||q.isMeshPhongMaterial&&!q.envMap,Ot=E.get(q.envMap||It,wt),qt=q.vertexColors===!0&&!!$.attributes.color&&$.attributes.color.itemSize===4,he=!!$.attributes.tangent&&(!!q.normalMap||q.anisotropy>0),zt=!!$.morphAttributes.position,ae=!!$.morphAttributes.normal,De=!!$.morphAttributes.color,we=Pi;q.toneMapped&&(W===null||W.isXRRenderTarget===!0)&&(we=k.toneMapping);let be=$.morphAttributes.position||$.morphAttributes.normal||$.morphAttributes.color,ei=be!==void 0?be.length:0,Pt=Bt.get(q),ci=M.state.lights;if(ot===!0&&(kt===!0||w!==Z)){let Ee=w===Z&&q.id===H;Q.setState(q,w,Ee)}let ge=!1,es=!1;q.version===Pt.__version?Pt.needsLights&&Pt.lightsStateVersion!==ci.state.version||Y.isBatchedMesh&&Pt.batching===!1||!Y.isBatchedMesh&&Pt.batching===!0||Y.isBatchedMesh&&Pt.batchingColor===!0&&Y._colorsTexture===null||Y.isBatchedMesh&&Pt.batchingColor===!1&&Y._colorsTexture!==null||Y.isInstancedMesh&&Pt.instancing===!1||!Y.isInstancedMesh&&Pt.instancing===!0||Y.isSkinnedMesh&&Pt.skinning===!1||!Y.isSkinnedMesh&&Pt.skinning===!0||Y.isInstancedMesh&&Pt.instancingColor===!0&&Y.instanceColor===null||Y.isInstancedMesh&&Pt.instancingColor===!1&&Y.instanceColor!==null||Y.isInstancedMesh&&Pt.instancingMorph===!0&&Y.morphTexture===null||Y.isInstancedMesh&&Pt.instancingMorph===!1&&Y.morphTexture!==null||Pt.envMap!==Ot||q.fog===!0&&Pt.fog!==yt||Pt.numClippingPlanes!==void 0&&(Pt.numClippingPlanes!==Q.numPlanes||Pt.numIntersection!==Q.numIntersection)||Pt.vertexAlphas!==qt||Pt.vertexTangents!==he||Pt.morphTargets!==zt||Pt.morphNormals!==ae||Pt.morphColors!==De||Pt.morphTargetsCount!==ei||Pt.numLightProbeGrids!==Bu(M.state.lightProbeGridArray)?ge=!0:(Pt.outputColorSpace!==xt||Pt.toneMapping!==we)&&(es=!0):(ge=!0,Pt.__version=q.version);let ii=Pt.currentProgram;(ge===!0||es===!0)&&(ii=es===!0?Wp(q,F,Y,xt,we):wr(q,F,Y),U&&q.isNodeMaterial&&U.onUpdateProgram(q,ii,Pt));let Oa=!1,Pn=!1,is=!1,fe=ii.getUniforms(),Ze=Pt.uniforms;if(dt.useProgram(ii.program)&&(Oa=!0,Pn=!0,is=!0),q.id!==H&&(H=q.id,Pn=!0),Oa||Z!==w){dt.buffers.depth.getReversed()&&w.reversedDepth!==!0&&(w._reversedDepth=!0,w.updateProjectionMatrix()),fe.setValue(O,"projectionMatrix",w.projectionMatrix),fe.setValue(O,"viewMatrix",w.matrixWorldInverse);let He=fe.map.cameraPosition;He!==void 0&&He.setValue(O,$t.setFromMatrixPosition(w.matrixWorld)),Me.logarithmicDepthBuffer&&fe.setValue(O,"logDepthBufFC",2/(Math.log(w.far+1)/Math.LN2)),(q.isMeshPhongMaterial||q.isMeshToonMaterial||q.isMeshLambertMaterial||q.isMeshBasicMaterial||q.isMeshStandardMaterial||q.isShaderMaterial)&&fe.setValue(O,"isOrthographic",w.isOrthographicCamera===!0),Z!==w&&(Z=w,Pn=!0,is=!0)}if(Pt.needsLights&&(ci.state.sunShadowMap.length>0&&fe.setValue(O,"sunShadowMap",ci.state.sunShadowMap,Yt),ci.state.directionalShadowMap.length>0&&fe.setValue(O,"directionalShadowMap",ci.state.directionalShadowMap,Yt),ci.state.spotShadowMap.length>0&&fe.setValue(O,"spotShadowMap",ci.state.spotShadowMap,Yt),ci.state.pointShadowMap.length>0&&fe.setValue(O,"pointShadowMap",ci.state.pointShadowMap,Yt)),Y.isSkinnedMesh){fe.setOptional(O,Y,"bindMatrix"),fe.setOptional(O,Y,"bindMatrixInverse");let Ee=Y.skeleton;Ee&&(Ee.boneTexture===null&&Ee.computeBoneTexture(),fe.setValue(O,"boneTexture",Ee.boneTexture,Yt))}Y.isBatchedMesh&&(fe.setOptional(O,Y,"batchingTexture"),fe.setValue(O,"batchingTexture",Y._matricesTexture,Yt),fe.setOptional(O,Y,"batchingIdTexture"),fe.setValue(O,"batchingIdTexture",Y._indirectTexture,Yt),fe.setOptional(O,Y,"batchingColorTexture"),Y._colorsTexture!==null&&fe.setValue(O,"batchingColorTexture",Y._colorsTexture,Yt));let Ni=$.morphAttributes;if((Ni.position!==void 0||Ni.normal!==void 0||Ni.color!==void 0)&&P.update(Y,$,ii),(Pn||Pt.receiveShadow!==Y.receiveShadow)&&(Pt.receiveShadow=Y.receiveShadow,fe.setValue(O,"receiveShadow",Y.receiveShadow)),(q.isMeshStandardMaterial||q.isMeshLambertMaterial||q.isMeshPhongMaterial)&&q.envMap===null&&F.environment!==null&&(Ze.envMapIntensity.value=F.environmentIntensity),Ze.dfgLUT!==void 0&&(Ze.dfgLUT.value=K_()),Pn){if(fe.setValue(O,"toneMappingExposure",k.toneMappingExposure),Pt.needsLights&&qp(Ze,is),yt&&q.fog===!0&&ft.refreshFogUniforms(Ze,yt),ft.refreshMaterialUniforms(Ze,q,mt,Lt,M.state.transmissionRenderTarget[w.id]),Pt.needsLights&&Pt.numLightProbeGrids>0){let Ee=v,He=0;for(let Ji of M.state.lightProbeGridArray)Ji.texture!==null&&(Ee.textures[He]=Ji.texture,Ee.min[He]=Ji.boundingBox.min,Ee.max[He]=Ji.boundingBox.max,Ee.resolution[He]=Ji.resolution,Ee.intensity[He]=Ji.intensity,He++);for(let Ji in Ee)Ee[Ji].length=He;Ze.probesSH.value=Ee.textures,Ze.probesMin.value=Ee.min,Ze.probesMax.value=Ee.max,Ze.probesResolution.value=Ee.resolution,Ze.probesIntensity.value=Ee.intensity}or.upload(O,Gu(Pt),Ze,Yt)}if(q.isShaderMaterial&&q.uniformsNeedUpdate===!0&&(or.upload(O,Gu(Pt),Ze,Yt),q.uniformsNeedUpdate=!1),q.isSpriteMaterial&&fe.setValue(O,"center",Y.center),fe.setValue(O,"modelViewMatrix",Y.modelViewMatrix),fe.setValue(O,"normalMatrix",Y.normalMatrix),fe.setValue(O,"modelMatrix",Y.matrixWorld),q.uniformsGroups!==void 0){let Ee=q.uniformsGroups;for(let He=0,Ji=Ee.length;He<Ji;He++){let Wu=Ee[He];Mt.update(Wu,ii),Mt.bind(Wu,ii)}}return ii}function qp(w,F){w.ambientLightColor.needsUpdate=F,w.sunLights.needsUpdate=F,w.sunLightShadows.needsUpdate=F,w.directionalLights.needsUpdate=F,w.directionalLightShadows.needsUpdate=F,w.pointLights.needsUpdate=F,w.pointLightShadows.needsUpdate=F,w.spotLights.needsUpdate=F,w.spotLightShadows.needsUpdate=F,w.rectAreaLights.needsUpdate=F,w.hemisphereLights.needsUpdate=F}function Yp(w){return w.isMeshLambertMaterial||w.isMeshToonMaterial||w.isMeshPhongMaterial||w.isMeshStandardMaterial||w.isShadowMaterial||w.isShaderMaterial&&w.lights===!0}this.getActiveCubeFace=function(){return B},this.getActiveMipmapLevel=function(){return C},this.getRenderTarget=function(){return W},this.setRenderTargetTextures=function(w,F,$){let q=Bt.get(w);q.__autoAllocateDepthBuffer=w.resolveDepthBuffer===!1,q.__autoAllocateDepthBuffer===!1&&(q.__useRenderToTexture=!1),Bt.get(w.texture).__webglTexture=F,Bt.get(w.depthTexture).__webglTexture=q.__autoAllocateDepthBuffer?void 0:$,q.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(w,F){let $=Bt.get(w);$.__webglFramebuffer=F,$.__useDefaultFramebuffer=F===void 0},this.setRenderTarget=function(w,F=0,$=0){W=w,B=F,C=$;let q=null,Y=!1,yt=!1;if(w){let xt=Bt.get(w);if(xt.__useDefaultFramebuffer!==void 0){dt.bindFramebuffer(O.FRAMEBUFFER,xt.__webglFramebuffer),it.copy(w.viewport),at.copy(w.scissor),Rt=w.scissorTest,dt.viewport(it),dt.scissor(at),dt.setScissorTest(Rt),H=-1;return}else if(xt.__webglFramebuffer===void 0)Yt.setupRenderTarget(w);else if(xt.__hasExternalTextures)Yt.rebindTextures(w,Bt.get(w.texture).__webglTexture,Bt.get(w.depthTexture).__webglTexture);else if(w.depthBuffer){let qt=w.depthTexture;if(xt.__boundDepthTexture!==qt){if(qt!==null&&Bt.has(qt)&&(w.width!==qt.image.width||w.height!==qt.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Yt.setupDepthRenderbuffer(w)}}let wt=w.texture;(wt.isData3DTexture||wt.isDataArrayTexture||wt.isCompressedArrayTexture)&&(yt=!0);let Ot=Bt.get(w).__webglFramebuffer;w.isWebGLCubeRenderTarget?(Array.isArray(Ot[F])?q=Ot[F][$]:q=Ot[F],Y=!0):w.samples>0&&Yt.useMultisampledRTT(w)===!1?q=Bt.get(w).__webglMultisampledFramebuffer:Array.isArray(Ot)?q=Ot[$]:q=Ot,it.copy(w.viewport),at.copy(w.scissor),Rt=w.scissorTest}else it.copy(Ft).multiplyScalar(mt).round(),at.copy(Vt).multiplyScalar(mt).round(),Rt=ne;if($!==0&&(q=L),dt.bindFramebuffer(O.FRAMEBUFFER,q)&&dt.drawBuffers(w,q),dt.viewport(it),dt.scissor(at),dt.setScissorTest(Rt),Y){let xt=Bt.get(w.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_CUBE_MAP_POSITIVE_X+F,xt.__webglTexture,$)}else if(yt){let xt=F;for(let wt=0;wt<w.textures.length;wt++){let Ot=Bt.get(w.textures[wt]);O.framebufferTextureLayer(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0+wt,Ot.__webglTexture,$,xt)}}else if(w!==null&&$!==0){let xt=Bt.get(w.texture);O.framebufferTexture2D(O.FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,xt.__webglTexture,$)}H=-1};function Hu(w){let F=Bt.get(w);return(F.__readFormat!==w.format||F.__readType!==w.type)&&(F.__readFormat=w.format,F.__readType=w.type,F.__formatReadable=Me.textureFormatReadable(w.format),F.__typeReadable=Me.textureTypeReadable(w.type)),F}this.readRenderTargetPixels=function(w,F,$,q,Y,yt,It,xt=0){if(!(w&&w.isWebGLRenderTarget)){Gt("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let wt=Bt.get(w).__webglFramebuffer;if(w.isWebGLCubeRenderTarget&&It!==void 0&&(wt=wt[It]),Array.isArray(wt)&&(wt=wt[0]),wt){let Ot=dt.getBoundFramebuffer(O.READ_FRAMEBUFFER);dt.bindFramebuffer(O.READ_FRAMEBUFFER,wt);try{let qt=w.textures[xt],he=qt.format,zt=qt.type;w.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+xt);let ae=Hu(qt);if(ae.__formatReadable===!1){Gt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(ae.__typeReadable===!1){Gt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}F>=0&&F<=w.width-q&&$>=0&&$<=w.height-Y&&O.readPixels(F,$,q,Y,lt.convert(he),lt.convert(zt),yt)}finally{dt.bindFramebuffer(O.READ_FRAMEBUFFER,Ot)}}},this.readRenderTargetPixelsAsync=async function(w,F,$,q,Y,yt,It,xt=0){if(!(w&&w.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let wt=Bt.get(w).__webglFramebuffer;if(w.isWebGLCubeRenderTarget&&It!==void 0&&(wt=wt[It]),Array.isArray(wt)&&(wt=wt[0]),wt)if(F>=0&&F<=w.width-q&&$>=0&&$<=w.height-Y){let Ot=dt.getBoundFramebuffer(O.READ_FRAMEBUFFER);dt.bindFramebuffer(O.READ_FRAMEBUFFER,wt);let qt=w.textures[xt],he=qt.format,zt=qt.type;w.textures.length>1&&O.readBuffer(O.COLOR_ATTACHMENT0+xt);let ae=Hu(qt);if(ae.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(ae.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let De=O.createBuffer();O.bindBuffer(O.PIXEL_PACK_BUFFER,De),O.bufferData(O.PIXEL_PACK_BUFFER,yt.byteLength,O.STREAM_READ),O.readPixels(F,$,q,Y,lt.convert(he),lt.convert(zt),0),O.bindBuffer(O.PIXEL_PACK_BUFFER,null),dt.bindFramebuffer(O.READ_FRAMEBUFFER,Ot);let we=O.fenceSync(O.SYNC_GPU_COMMANDS_COMPLETE,0);return O.flush(),await sf(O,we,4),O.bindBuffer(O.PIXEL_PACK_BUFFER,De),O.getBufferSubData(O.PIXEL_PACK_BUFFER,0,yt),O.bindBuffer(O.PIXEL_PACK_BUFFER,null),O.deleteBuffer(De),O.deleteSync(we),yt}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(w,F=null,$=0){let q=Math.pow(2,-$),Y=Math.floor(w.image.width*q),yt=Math.floor(w.image.height*q),It=F!==null?F.x:0,xt=F!==null?F.y:0;Yt.setTexture2D(w,0),dt.activeTexture(O.TEXTURE0),O.copyTexSubImage2D(O.TEXTURE_2D,$,0,0,It,xt,Y,yt),dt.unbindTexture()},this.copyTextureToTexture=function(w,F,$=null,q=null,Y=0,yt=0){let It,xt,wt,Ot,qt,he,zt,ae,De,we=w.isCompressedTexture?w.mipmaps[yt]:w.image;if($!==null)It=$.max.x-$.min.x,xt=$.max.y-$.min.y,wt=$.isBox3?$.max.z-$.min.z:1,Ot=$.min.x,qt=$.min.y,he=$.isBox3?$.min.z:0;else{let fe=Math.pow(2,-Y);It=Math.floor(w.width*fe),xt=Math.floor(w.height*fe),w.isDataArrayTexture?wt=we.depth:w.isData3DTexture?wt=Math.floor(we.depth*fe):wt=1,Ot=0,qt=0,he=0}q!==null?(zt=q.x,ae=q.y,De=q.z):(zt=0,ae=0,De=0);let be=lt.convert(F.format),ei=lt.convert(F.type),Pt;F.isData3DTexture?(Yt.setTexture3D(F,0),Pt=O.TEXTURE_3D):F.isDataArrayTexture||F.isCompressedArrayTexture?(Yt.setTexture2DArray(F,0),Pt=O.TEXTURE_2D_ARRAY):(Yt.setTexture2D(F,0),Pt=O.TEXTURE_2D),dt.activeTexture(O.TEXTURE0),dt.pixelStorei(O.UNPACK_FLIP_Y_WEBGL,F.flipY),dt.pixelStorei(O.UNPACK_PREMULTIPLY_ALPHA_WEBGL,F.premultiplyAlpha),dt.pixelStorei(O.UNPACK_ALIGNMENT,F.unpackAlignment);let ci=dt.getParameter(O.UNPACK_ROW_LENGTH),ge=dt.getParameter(O.UNPACK_IMAGE_HEIGHT),es=dt.getParameter(O.UNPACK_SKIP_PIXELS),ii=dt.getParameter(O.UNPACK_SKIP_ROWS),Oa=dt.getParameter(O.UNPACK_SKIP_IMAGES);dt.pixelStorei(O.UNPACK_ROW_LENGTH,we.width),dt.pixelStorei(O.UNPACK_IMAGE_HEIGHT,we.height),dt.pixelStorei(O.UNPACK_SKIP_PIXELS,Ot),dt.pixelStorei(O.UNPACK_SKIP_ROWS,qt),dt.pixelStorei(O.UNPACK_SKIP_IMAGES,he);let Pn=w.isDataArrayTexture||w.isData3DTexture,is=F.isDataArrayTexture||F.isData3DTexture;if(w.isDepthTexture){let fe=Bt.get(w),Ze=Bt.get(F),Ni=Bt.get(fe.__renderTarget),Ee=Bt.get(Ze.__renderTarget);dt.bindFramebuffer(O.READ_FRAMEBUFFER,Ni.__webglFramebuffer),dt.bindFramebuffer(O.DRAW_FRAMEBUFFER,Ee.__webglFramebuffer);for(let He=0;He<wt;He++)Pn&&(O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Bt.get(w).__webglTexture,Y,he+He),O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Bt.get(F).__webglTexture,yt,De+He)),O.blitFramebuffer(Ot,qt,Ot+It,qt+xt,zt,ae,zt+It,ae+xt,O.DEPTH_BUFFER_BIT,O.NEAREST);dt.bindFramebuffer(O.READ_FRAMEBUFFER,null),dt.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else if(Y!==0||w.isRenderTargetTexture||Bt.has(w)){let fe=Bt.get(w),Ze=Bt.get(F);dt.bindFramebuffer(O.READ_FRAMEBUFFER,N),dt.bindFramebuffer(O.DRAW_FRAMEBUFFER,V);for(let Ni=0;Ni<wt;Ni++)Pn?O.framebufferTextureLayer(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,fe.__webglTexture,Y,he+Ni):O.framebufferTexture2D(O.READ_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,fe.__webglTexture,Y),is?O.framebufferTextureLayer(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,Ze.__webglTexture,yt,De+Ni):O.framebufferTexture2D(O.DRAW_FRAMEBUFFER,O.COLOR_ATTACHMENT0,O.TEXTURE_2D,Ze.__webglTexture,yt),Y!==0?O.blitFramebuffer(Ot,qt,Ot+It,qt+xt,zt,ae,zt+It,ae+xt,O.COLOR_BUFFER_BIT,O.NEAREST):is?O.copyTexSubImage3D(Pt,yt,zt,ae,De+Ni,Ot,qt,It,xt):O.copyTexSubImage2D(Pt,yt,zt,ae,Ot,qt,It,xt);dt.bindFramebuffer(O.READ_FRAMEBUFFER,null),dt.bindFramebuffer(O.DRAW_FRAMEBUFFER,null)}else is?w.isDataTexture||w.isData3DTexture?O.texSubImage3D(Pt,yt,zt,ae,De,It,xt,wt,be,ei,we.data):F.isCompressedArrayTexture?O.compressedTexSubImage3D(Pt,yt,zt,ae,De,we.width,we.height,wt,be,we.data):O.texSubImage3D(Pt,yt,zt,ae,De,It,xt,wt,be,ei,we):w.isDataTexture?O.texSubImage2D(O.TEXTURE_2D,yt,zt,ae,It,xt,be,ei,we.data):w.isCompressedTexture?O.compressedTexSubImage2D(O.TEXTURE_2D,yt,zt,ae,we.width,we.height,be,we.data):O.texSubImage2D(O.TEXTURE_2D,yt,zt,ae,It,xt,be,ei,we);dt.pixelStorei(O.UNPACK_ROW_LENGTH,ci),dt.pixelStorei(O.UNPACK_IMAGE_HEIGHT,ge),dt.pixelStorei(O.UNPACK_SKIP_PIXELS,es),dt.pixelStorei(O.UNPACK_SKIP_ROWS,ii),dt.pixelStorei(O.UNPACK_SKIP_IMAGES,Oa),yt===0&&F.generateMipmaps===!0&&F.mipmapsAutoUpdate===!0&&O.generateMipmap(Pt),dt.unbindTexture()},this.initRenderTarget=function(w){Bt.get(w).__webglFramebuffer===void 0&&Yt.setupRenderTarget(w)},this.initTexture=function(w){w.isCubeTexture?Yt.setTextureCube(w,0):w.isData3DTexture?Yt.setTexture3D(w,0):w.isDataArrayTexture||w.isCompressedArrayTexture?Yt.setTexture2DArray(w,0):Yt.setTexture2D(w,0),dt.unbindTexture()},this.resetState=function(){B=0,C=0,W=null,dt.reset(),vt.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Ci}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=ce._getDrawingBufferColorSpace(t),e.unpackColorSpace=ce._getUnpackColorSpace()}};var bn={tas:{s:3,c:[200,178,142],ses:"tas",del:.25},siva:{s:4,c:[212,194,164],ses:"tas",del:.25},parke:{s:3,c:[158,142,120],ses:"tas",del:.2},toprak:{s:5,c:[176,146,104],ses:"kum",del:.2},ahsap:{s:2,c:[134,98,62],ses:"ahsap",del:.8},sandik:{s:1,c:[156,116,70],ses:"ahsap",del:.8},beton:{s:4,c:[150,148,142],ses:"tas",del:.25},asfalt:{s:5,c:[84,86,88],ses:"tas",del:.2},oluklu:{s:2.4,c:[176,176,176],ses:"metal",del:.5},sac:{s:2,c:[150,154,156],ses:"metal",del:.6},metal:{s:2,c:[128,130,132],ses:"metal",del:.45},fayans:{s:1.6,c:[214,214,206],ses:"tas",del:.25},karo:{s:2.4,c:[148,146,142],ses:"tas",del:.2},balast:{s:2.5,c:[96,92,88],ses:"kum",del:.2},tugla:{s:2,c:[150,92,72],ses:"tas",del:.25},duz:{s:3,c:[200,200,200],ses:"tas",del:.5},kumas:{s:1.5,c:[200,200,200],ses:"kum",del:1},cam:{s:2,c:[52,62,70],ses:"cam",del:1},isik:{s:1,c:[255,255,255],ses:"cam",del:1}},qi=Object.keys(bn);var au=4,Kf={v:"varlik/"},Yl=n=>fetch(Kf.v+n).then(t=>{if(!t.ok)throw Error("Y\xFCklenemedi: "+n);return t}),ba=12,dr=6,ue={uKam:{value:new z},uGun:{value:new z(0,1,0)},uSis:{value:new de},uSisA:{value:new ht(40,200)},uPoz:{value:1},uG:{value:Array.from({length:ba},()=>new _e)},uGn:{value:0},uI:{value:Array.from({length:dr},()=>new _e)},uIr:{value:Array.from({length:dr},()=>new z)},uIn:{value:0},uGo:{value:.3},uZ:{value:0}},fr=`
uniform vec3 uKam,uGun,uSis; uniform vec2 uSisA; uniform float uPoz,uZ;
uniform vec4 uI[${dr}]; uniform vec3 uIr[${dr}]; uniform int uIn;
vec3 tonla(vec3 x){x*=uPoz;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return pow(clamp(x,0.,1.),vec3(1./2.2));}
vec3 disik(vec3 p,vec3 n){vec3 l=vec3(0.);for(int i=0;i<${dr};i++){if(i>=uIn)break;vec3 q=uI[i].xyz-p;float d=length(q),a=max(0.,1.-d/uI[i].w);l+=uIr[i]*a*a*(.3+.7*max(dot(n,q/max(d,.001)),0.));}return l;}
float gurultu(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 bitir(vec3 c,vec3 p){float f=smoothstep(uSisA.x,uSisA.y,distance(p,uKam));c=mix(c,uSis,f);return c+(gurultu(gl_FragCoord.xy)-.5)/255.;}
`,qf=`attribute vec2 uv1;attribute vec3 renk;varying vec2 vUv,vLm;varying vec3 vP,vN,vR;
void main(){vUv=uv;vLm=uv1;vR=renk;vN=normal;vP=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,Yf=`varying vec2 vUv,vLm;varying vec3 vP,vN,vR;uniform sampler2D uD,uLm;uniform float uLs,uPar,uGo;uniform vec4 uG[${ba}];uniform int uGn;
${fr}
void main(){vec4 t=texture2D(uD,vUv);
#ifdef DEKAL
 if(t.a<.02)discard;
#endif
 vec3 a=t.rgb*vR,L=texture2D(uLm,vLm).rgb*uLs,n=normalize(vN);
 float lu=dot(L,vec3(.3,.6,.1)),gu=smoothstep(.45,1.1,lu)*step(.02,dot(n,uGun)),go=0.,ao=0.;
 for(int i=0;i<${ba};i++){if(i>=uGn)break;vec3 w=vP-uG[i].xyz;float h=uG[i].w;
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
 );}`,$_="varying vec3 vY;void main(){vY=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}",Z_=`varying vec3 vY;uniform sampler2D uD;float gur(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}void main(){vec3 d=normalize(vY);float u=atan(d.x,d.z)/6.2831853,e=asin(d.y)/1.5707963;vec2 q=vec2(u,(e+.35)/1.35);
vec2 dx=dFdx(q),dy=dFdy(q);dx.x-=floor(dx.x+.5);dy.x-=floor(dy.x+.5);
vec3 c=textureGrad(uD,q,dx,dy).rgb;gl_FragColor=vec4(c+(gur(gl_FragCoord.xy)-.5)/255.,1.);}`,Kl=new Map;function ur(n,t={}){if(Kl.has(n))return Kl.get(n);let e=new Promise((i,s)=>new ra().load(Kf.v+n+".webp",r=>{r.colorSpace=t.duz?Xi:We,t.sar!==!1&&(r.wrapS=r.wrapT=Hs),r.anisotropy=t.an??8,t.lm&&(r.flipY=!1,r.generateMipmaps=!1,r.minFilter=Qe,r.wrapS=r.wrapT=Ri,r.anisotropy=1),i(r)},void 0,()=>s(Error("Doku y\xFCklenemedi: "+n))));return Kl.set(n,e),e}var $l=class n{static async yukle(t,e=()=>{}){let i=new n,s=i.m=await(await Yl(t+".json")).json();e(.15);let[r,a,o,l,h,u]=await Promise.all([Yl(t+".bin").then(U=>U.arrayBuffer()),Yl(t+".son").then(U=>U.arrayBuffer()),ur(t+"_lm",{lm:1}),ur("dekal",{sar:!1}),Yl("dekal.json").then(U=>U.json()),ur("g_"+s.gokdoku,{duz:1})]);e(.6),i.son=new Uint8Array(a),i.lmDoku=o,i.dkAtlas=h;let f=new Xe,{v:c,i:d,gr:p}=s.orgu,x=0,m=(U,L)=>{let N=new U(r,x,L);return x+=N.byteLength,N};f.setAttribute("position",new Je(m(Float32Array,c*3),3)),f.setAttribute("uv",new Je(m(Float32Array,c*2),2)),f.setAttribute("uv1",new Je(m(Uint16Array,c*2),2,!0)),f.setAttribute("normal",new Je(m(Int8Array,c*4),4,!0)),f.setAttribute("renk",new Je(m(Uint8Array,c*4),4,!0)),f.setIndex(new Je(m(Uint32Array,d),1));let g=[],_={karo:.1,cam:.5,fayans:.1,metal:.05},b=await Promise.all(p.map(U=>ur("d_"+qi[U[0]])));e(.9),p.forEach((U,L)=>{f.addGroup(U[1],U[2],L),g.push(new Ge({vertexShader:qf,fragmentShader:Yf,uniforms:{...ue,uD:{value:b[L]},uLm:{value:o},uLs:{value:au},uPar:{value:_[qi[U[0]]]||0}}}))}),f.computeBoundingSphere(),i.kok=new ri,i.orgu=new ve(f,g),i.orgu.frustumCulled=!1,i.kok.add(i.orgu);let v=s.dek.length,A=[],M=[],y=[],T=[],I=[],k=[];if(s.dek.forEach((U,L)=>{let N=h[U.d];if(!N){console.warn("dekal yok",U.d);return}let V=A.length/3;A.push(...U.v),M.push(N[0],N[1],N[2],N[1],N[2],N[3],N[0],N[3]),y.push(...U.l);let B=[0,1,2].map(Z=>U.v[3+Z]-U.v[Z]),C=[0,1,2].map(Z=>U.v[9+Z]-U.v[Z]),W=[B[1]*C[2]-B[2]*C[1],B[2]*C[0]-B[0]*C[2],B[0]*C[1]-B[1]*C[0]],H=Math.hypot(...W);for(let Z=0;Z<4;Z++)T.push(...U.t),I.push(W[0]/H,W[1]/H,W[2]/H);k.push(V,V+1,V+2,V,V+2,V+3)}),v){let U=new Xe;for(let[V,B,C]of[["position",3,A],["uv",2,M],["uv1",2,y],["renk",3,T],["normal",3,I]])U.setAttribute(V,new pe(C,B));U.setIndex(k);let L=new Ge({vertexShader:qf,fragmentShader:Yf,defines:{DEKAL:1},transparent:!0,depthWrite:!1,polygonOffset:!0,polygonOffsetFactor:-2,polygonOffsetUnits:-2,uniforms:{...ue,uD:{value:l},uLm:{value:o},uLs:{value:au},uPar:{value:0}}}),N=new ve(U,L);N.frustumCulled=!1,N.renderOrder=1,i.kok.add(N)}let D=new ve(new Bn(2,2,2),new Ge({vertexShader:$_,fragmentShader:Z_,uniforms:{uD:{value:u}},side:ti,depthWrite:!1,depthFunc:Un}));return D.frustumCulled=!1,D.renderOrder=.5,i.kok.add(D),e(1),i}uygula(){let t=this.m;ue.uGun.value.set(...t.gun.yon).normalize(),ue.uSis.value.set(t.sis.renk);let e=parseInt(t.sis.renk.slice(1),16);ue.uSis.value.r=(e>>16)/255,ue.uSis.value.g=(e>>8&255)/255,ue.uSis.value.b=(e&255)/255,ue.uSisA.value.set(t.sis.yakin,t.sis.uzak),ue.uPoz.value=t.pozlama,ue.uGo.value=t.gok.kapali?1:.3}sonda(t,e,i,s){let r=this.m.sonda,a=r.ys.length,o=0;for(;o<a-2&&e>r.ys[o+1];)o++;let l=a>1?Math.min(1,Math.max(0,(e-r.ys[o])/(r.ys[o+1]-r.ys[o]))):0,h=Math.min(r.nx-1.001,Math.max(0,(t-r.x)/r.g-.5)),u=Math.min(r.nz-1.001,Math.max(0,(i-r.z)/r.g-.5)),f=h|0,c=u|0,d=h-f,p=u-c,x=this.son;s.fill(0);for(let m=0;m<8;m++){let g=m&1,_=m>>1&1,b=m>>2,v=(g?d:1-d)*(_?p:1-p)*(b?l:1-l);if(v<1e-4)continue;let A=(((o+(b&&a>1?1:0))*r.nz+c+_)*r.nx+f+g)*7;for(let M=0;M<6;M++){let y=x[A+M]/255;s[M]+=y*y*au*v}s[6]+=x[A+6]/255*v}return s}yoket(){this.kok.traverse(t=>{t.geometry?.dispose(),[].concat(t.material||[]).forEach(e=>e.dispose())}),this.lmDoku.dispose(),Kl.delete(this.m.ad+"_lm")}},Sn=[];function Sa(n,t,e,i,s,r,a,o){Sn.push({x:n,y:t,z:e,w:i,r:s,g:r,b:a,t:o,s:o}),Sn.length>24&&Sn.shift()}function Zl(n,t){for(let i=Sn.length-1;i>=0;i--)Sn[i].t-=n,Sn[i].t<=0&&Sn.splice(i,1);let e=(t?Sn.concat(t):Sn).slice(-dr);ue.uIn.value=e.length,e.forEach((i,s)=>{let r=i.s?i.t/i.s:1;ue.uI.value[s].set(i.x,i.y,i.z,i.w),ue.uIr.value[s].set(i.r*r,i.g*r,i.b*r)})}function $f(n,t={}){let e=new Wl({canvas:n,antialias:t.kenar!==!1,powerPreference:"high-performance",stencil:!1,preserveDrawingBuffer:!!t.sakla});return e.toneMapping=Pi,e.autoClear=!1,e.info.autoReset=!1,e}var pr=class{constructor(t){this.n=t.length,this.f=t,this.bb=new Float64Array(this.n*6),this.kutu=new Uint8Array(this.n),this.bay=new Uint8Array(this.n),t.forEach((e,i)=>{this.bb.set([e.a[0],e.a[1],e.a[2],e.b[0],e.b[1],e.b[2]],i*6),this.kutu[i]=e.p?0:1,this.bay[i]=e.f||0}),this.iz={t:1,nx:0,ny:0,nz:0,ic:!1,tam:!1,i:-1}}tara(t,e,i,s,r,a,o,l,h,u,f){let c=this.iz,d=this.bb;c.t=1,c.nx=c.ny=c.nz=0,c.ic=c.tam=!1,c.i=-1;let p=Math.min(t,s)-o-.01,x=Math.min(e,r)-l-.01,m=Math.min(i,a)-h-.01,g=Math.max(t,s)+o+.01,_=Math.max(e,r)+l+.01,b=Math.max(i,a)+h+.01;for(let v=0,A=0;v<this.n;v++,A+=6){if(d[A]>g||d[A+3]<p||d[A+2]>b||d[A+5]<m||d[A+1]>_||d[A+4]<x||!u&&this.bay[v]&1||v===f)continue;let M=-1,y=1,T=!1,I=!1,k=0,D=0,U=0,L=!1;if(this.kutu[v])for(let N=0;N<3;N++){let V=N===0?t:N===1?e:i,B=N===0?s:N===1?r:a,C=N===0?o:N===1?l:h,W=V-(d[A+3+N]+C),H=B-(d[A+3+N]+C);for(let Z=0;Z<2;Z++){if(H>0&&(I=!0),W>0&&(T=!0),W>0&&(H>=.002||H>=W)){L=!0;break}if(!(W<=0&&H<=0))if(W>H){let it=(W-.002)/(W-H);if(it<0&&(it=0),it>M){M=it;let at=Z?-1:1;k=N===0?at:0,D=N===1?at:0,U=N===2?at:0}}else{let it=(W+.002)/(W-H);it>1&&(it=1),it<y&&(y=it)}W=d[A+N]-C-V,H=d[A+N]-C-B}if(L)break}else{let N=this.f[v].p;for(let V=0;V<N.length;V+=4){let B=N[V],C=N[V+1],W=N[V+2],H=N[V+3]+Math.abs(B)*o+Math.abs(C)*l+Math.abs(W)*h,Z=t*B+e*C+i*W-H,it=s*B+r*C+a*W-H;if(it>0&&(I=!0),Z>0&&(T=!0),Z>0&&(it>=.002||it>=Z)){L=!0;break}if(!(Z<=0&&it<=0))if(Z>it){let at=(Z-.002)/(Z-it);at<0&&(at=0),at>M&&(M=at,k=B,D=C,U=W)}else{let at=(Z+.002)/(Z-it);at>1&&(at=1),at<y&&(y=at)}}}if(!L){if(!T){c.ic=!0,I||(c.tam=!0,c.t=0,c.i=v);continue}M<y&&M>-1&&M<c.t&&(c.t=M<0?0:M,c.nx=k,c.ny=D,c.nz=U,c.i=v)}}return c}isin(t,e,i,s,r,a,o,l){return this.tara(t,e,i,t+s*o,e+r*o,i+a*o,0,0,0,!1,l)}gorur(t,e,i,s,r,a){return this.tara(t,e,i,s,r,a,0,0,0,!1).t>=.999&&!this.iz.ic}dolu(t,e,i,s,r,a,o){return this.tara(t,e,i,t,e,i,s,r,a,o).ic}kalinlik(t,e,i,s,r,a,o){let l=1e9,h=this.f[t],u=h.p||[1,0,0,h.b[0],-1,0,0,-h.a[0],0,1,0,h.b[1],0,-1,0,-h.a[1],0,0,1,h.b[2],0,0,-1,-h.a[2]];for(let f=0;f<u.length;f+=4){let c=u[f]*r+u[f+1]*a+u[f+2]*o;if(c<=1e-6)continue;let d=(u[f+3]-(u[f]*e+u[f+1]*i+u[f+2]*s))/c;d<l&&(l=d)}return l}};function mr(n=0,t=0,e=0){return{x:n,y:t,z:e,vx:0,vy:0,vz:0,yer:!1,cuk:0,egik:!1,zipBas:!1,inis:0,yorgun:0,basamak:0,dusus:0,yavas:0}}var Tn=n=>n.egik?1.37:1.83,_s=n=>1.63+(1.17-1.63)*n.cuk;function Jl(n,t,e,i,s){let r=Tn(t)/2;return n.tara(t.x,t.y+r,t.z,e,i+r,s,.38,r,.38,!0)}var Ne=new Float64Array(15);function ou(n,t,e){let i=0,s=e,r=t.vx,a=t.vy,o=t.vz,l=!1;for(let h=0;h<4&&!(t.vx*t.vx+t.vy*t.vy+t.vz*t.vz<1e-10);h++){let f=Jl(n,t,t.x+t.vx*s,t.y+t.vy*s,t.z+t.vz*s);if(f.tam)return t.vy=0,t.sik=!0,!0;if(f.t>0&&(t.x+=t.vx*s*f.t,t.y+=t.vy*s*f.t,t.z+=t.vz*s*f.t),f.t>=1)break;if(l=!0,s-=s*f.t,i>=5){t.vx=t.vy=t.vz=0;break}Ne[i*3]=f.nx,Ne[i*3+1]=f.ny,Ne[i*3+2]=f.nz,i++;let c,d,p,x;for(c=0;c<i;c++){let m=Ne[c*3],g=Ne[c*3+1],_=Ne[c*3+2],b=(r*m+a*g+o*_)*1;d=r-m*b,p=a-g*b,x=o-_*b;let v;for(v=0;v<i&&!(v!==c&&d*Ne[v*3]+p*Ne[v*3+1]+x*Ne[v*3+2]<-1e-6);v++);if(v===i)break}if(c!==i)t.vx=d,t.vy=p,t.vz=x;else{if(i!==2){t.vx=t.vy=t.vz=0;break}let m=Ne[1]*Ne[5]-Ne[2]*Ne[4],g=Ne[2]*Ne[3]-Ne[0]*Ne[5],_=Ne[0]*Ne[4]-Ne[1]*Ne[3],b=Math.sqrt(m*m+g*g+_*_)||1;m/=b,g/=b,_/=b;let v=m*t.vx+g*t.vy+_*t.vz;t.vx=m*v,t.vy=g*v,t.vz=_*v}r=t.vx,a=t.vy,o=t.vz}return l}function Zf(n,t,e){let i=Jl(n,t,t.x,t.y-e,t.z);return i.t<1&&!i.ic&&i.ny>.7?i:null}function jl(n,t,e,i){if(t.sik){t.sik=!1;let c=Tn(t)/2;if(n.dolu(t.x,t.y+c,t.z,.38,c,.38,!0)){t:for(let d of[.02,.08,.2,.45,.9])for(let[p,x,m]of[[0,1,0],[1,0,0],[-1,0,0],[0,0,1],[0,0,-1],[1,1,0],[-1,1,0],[0,1,1],[0,1,-1]])if(!n.dolu(t.x+p*d,t.y+x*d+c,t.z+m*d,.38,c,.38,!0)){t.x+=p*d,t.y+=x*d,t.z+=m*d;break t}}}if(e.comel?1:0)t.cuk=Math.min(1,t.cuk+i/.13),!t.egik&&(t.cuk>=1||!t.yer)&&(t.egik=!0,t.yer||(t.y+=1.83-1.37),t.cuk=1);else if(t.egik||t.cuk>0){if(t.egik){let c=!1;if(t.yer)n.dolu(t.x,t.y+1.83/2+.002,t.z,.38,1.83/2-.001,.38,!0)||(c=!0);else{let p=n.tara(t.x,t.y+.685,t.z,t.x,t.y-.45999999999999996+.685,t.z,.38,.685,.38,!0),x=t.y-(1.83-1.37)*p.t;n.dolu(t.x,x+.915,t.z,.38,.915-.001,.38,!0)||(t.y=x,c=!0)}c&&(t.egik=!1)}t.egik||(t.cuk=Math.max(0,t.cuk-i/.16))}t.yorgun>0&&(t.yorgun=Math.max(0,t.yorgun-i)),t.yavas>0&&(t.yavas=Math.max(0,t.yavas-i)),t.inis=0;let r=e.azami*(t.cuk>.5?.34:e.yuru?.52:1);t.yorgun>0&&(r*=1-.35*Math.min(1,t.yorgun/.3)),t.yavas>0&&(r*=.5),e.zipla&&!e.kilit?(t.yer&&!t.zipBas&&(t.vy=7.670546,t.yer=!1,t.zipladi=!0),t.zipBas=!0):t.zipBas=!1;let a=Math.sin(e.yaw),o=Math.cos(e.yaw),l=-a*e.ileri+o*e.yan,h=-o*e.ileri-a*e.yan;e.kilit&&(l=h=0);let u=Math.sqrt(l*l+h*h);u>1e-6&&(l/=u,h/=u);let f=u>1e-6?r*Math.min(1,u):0;if(t.yer){let c=Math.sqrt(t.vx*t.vx+t.vz*t.vz);if(c>1e-4){let A=Math.max(0,c-Math.max(c,2.032)*5.2*i)/c;t.vx*=A,t.vz*=A}let d=f-(t.vx*l+t.vz*h);if(d>0){let A=Math.min(d,5.5*i*Math.max(6.35*(r/Math.max(.01,e.azami)),f));t.vx+=l*A,t.vz+=h*A}t.vy=0;let p=t.x,x=t.y,m=t.z,g=t.vx,_=t.vz;if(ou(n,t,i)){let A=t.x,M=t.y,y=t.z,T=t.vx,I=t.vz;t.x=p,t.y=x,t.z=m,t.vx=g,t.vy=0,t.vz=_;let k=Jl(n,t,t.x,t.y+.46,t.z),D=.46*k.t;if(k.tam)t.x=A,t.y=M,t.z=y,t.vx=T,t.vz=I;else{t.y+=D,ou(n,t,i),k=Jl(n,t,t.x,t.y-D,t.z),t.y-=D*k.t;let U=(A-p)**2+(y-m)**2,L=(t.x-p)**2+(t.z-m)**2;(k.tam||k.t<1&&k.ny<.7||L<=U+1e-9)&&(t.x=A,t.y=M,t.z=y,t.vx=T,t.vz=I)}}t.vy=0;let v=Zf(n,t,.46);v?t.y-=.46*v.t:t.yer=!1,Math.abs(t.y-x)>.02&&(t.kay=(t.kay||0)+(t.y-x))}else{if(f>0){let d=Math.min(f,.762),p=d-(t.vx*l+t.vz*h);if(p>0){let x=Math.min(p,12*f*i);t.vx+=l*x,t.vz+=h*x}}t.vy-=20.32*i*.5;let c=t.vy;if(ou(n,t,i),t.vy-=20.32*i*.5,t.vy<=.5){let d=Zf(n,t,.03);d&&(t.y-=.03*d.t,t.yer=!0,t.inis=-c,t.vy=0,t.yorgun=.3,t.inis>14.5&&(t.dusus=(t.inis-14.5)*11))}}}var Ql=3,Ta=(n,t)=>{let e=[];for(let i=0;i<n;i++){let s=0;for(;s<t.length-2&&t[s+1][0]<i;)s++;let r=t[s],a=t[s+1],o=Math.min(1,Math.max(0,(i-r[0])/(a[0]-r[0]))),l=o*o*(3-2*o);e.push([r[1]+(a[1]-r[1])*l,r[2]+(a[2]-r[2])*l])}return e},Xt={bicak:{ad:"B\u0131\xE7ak",yuva:3,tur:"bicak",hasar:40,zirh:.85,rpm:120,hiz:250,odul:1500,cek:.45},serce:{ad:"Ser\xE7e",yuva:2,tur:"tabanca",fiyat:200,tk:"A",hasar:30,zirh:.47,rpm:400,sar:20,yed:120,dol:2.2,hiz:240,mz:.85,odul:300,sap:[5.6,4.2,10,90,22],top:.28,itme:.55,cek:.6,del:.6,acik:"H\u0131zl\u0131 tabanca, b\xFCy\xFCk \u015Farj\xF6r",ses:"tab1"},kumru:{ad:"Kumru",yuva:2,tur:"tabanca",fiyat:200,tk:"S",hasar:35,zirh:.505,rpm:352,sar:12,yed:24,dol:2.2,hiz:240,mz:.91,odul:300,sap:[4.4,3.4,11,95,26],top:.32,itme:.7,cek:.65,del:.6,sessiz:1,acik:"Susturuculu, isabetli tabanca",ses:"sus"},dogan:{ad:"Do\u011Fan",yuva:2,tur:"tabanca",fiyat:300,hasar:38,zirh:.64,rpm:400,sar:13,yed:26,dol:2.2,hiz:240,mz:.85,odul:300,sap:[6.2,4.8,13,95,28],top:.33,itme:.85,cek:.6,del:.7,acik:"Z\u0131rha kar\u015F\u0131 ucuz tabanca",ses:"tab2"},sahin:{ad:"\u015Eahin",yuva:2,tur:"tabanca",fiyat:700,hasar:53,zirh:.932,rpm:267,sar:7,yed:35,dol:2.2,hiz:230,mz:.85,odul:300,sap:[4.2,3.2,48,130,58],top:.62,itme:2.6,cek:.75,del:1.2,acik:"A\u011F\u0131r tabanca, kafaya tek mermi",ses:"agir"},ari:{ad:"Ar\u0131",yuva:1,tur:"smg",fiyat:1200,hasar:27,zirh:.59,rpm:830,sar:30,yed:120,dol:2.3,hiz:240,mz:.83,odul:600,oto:1,sap:[9,7,16,60,2.6],top:.3,cek:.7,del:.6,desen:Ta(30,[[0,0,0],[6,.3,2.3],[12,1.1,4],[18,-.7,4.7],[24,.6,5.1],[29,.1,5.3]]),acik:"Ko\u015Farken de vurur, \xF6ld\xFCrme paras\u0131 \xE7ift",ses:"smg"},kirkayak:{ad:"K\u0131rkayak",yuva:1,tur:"smg",fiyat:2350,hasar:26,zirh:.69,rpm:857,sar:50,yed:100,dol:3.2,hiz:230,mz:.86,odul:300,oto:1,sap:[9,7,22,70,2.1],top:.32,cek:.8,del:.7,desen:Ta(50,[[0,0,0],[7,-.3,2.4],[15,.9,3.9],[24,-.9,4.5],[33,.8,4.8],[42,-.5,5],[49,.2,5.1]]),acik:"50 mermilik \u015Farj\xF6r",ses:"smg2"},kirpi:{ad:"Kirpi",yuva:1,tur:"pompali",fiyat:1050,hasar:26,zirh:.5,rpm:68,sar:8,yed:32,dol:.52,tekTek:1,sacma:9,hiz:220,mz:.7,odul:900,sap:[40,38,8,30,0],top:.5,itme:3.4,cek:.8,del:.4,acik:"Dar yerde \xF6l\xFCmc\xFCl pompal\u0131",ses:"pomp"},cakal:{ad:"\xC7akal",yuva:1,tur:"tufek",fiyat:1900,hasar:30,zirh:.74,rpm:666,sar:30,yed:90,dol:3,hiz:217,mz:.97,odul:300,oto:1,sap:[6.2,4.6,120,170,3.4],top:.4,cek:.85,del:1.4,desen:Ta(30,[[0,0,0],[4,.1,2.5],[9,-.6,5.8],[14,.9,7],[20,1.7,7.4],[25,-.8,7.7],[29,-1.3,7.9]]),acik:"Uygun fiyatl\u0131 t\xFCfek",ses:"tuf1"},kurt:{ad:"Kurt",yuva:1,tur:"tufek",fiyat:2700,tk:"A",hasar:36,zirh:.775,rpm:600,sar:30,yed:90,dol:2.45,hiz:215,mz:.98,odul:300,oto:1,sap:[5.6,4.1,165,190,3.9],top:.42,cek:.85,del:2,desen:Ta(30,[[0,0,0],[3,-.1,2.3],[8,.8,7],[11,-.6,8.4],[15,-2.5,8.9],[20,1.4,9.1],[23,2.6,9.2],[29,-.9,9.5]]),acik:"Kask\u0131 bile tek kafa vuru\u015Fu",ses:"tuf2"},pars:{ad:"Pars",yuva:1,tur:"tufek",fiyat:2900,tk:"S",hasar:33,zirh:.7,rpm:666,sar:30,yed:90,dol:3.05,hiz:225,mz:.97,odul:300,oto:1,sap:[4.5,3.3,135,170,3.2],top:.4,cek:.85,del:1.8,desen:Ta(30,[[0,0,0],[4,.1,2.3],[9,-.5,5.6],[13,.5,6.7],[18,1.6,7.1],[23,-1.1,7.3],[29,-.4,7.5]]),acik:"\u0130sabetli, sekmesi kolay",ses:"tuf3"},atmaca:{ad:"Atmaca",yuva:1,tur:"nisanci",fiyat:1700,hasar:88,zirh:.85,rpm:48,sar:10,yed:90,dol:3.4,hiz:230,mz:.98,odul:300,sap:[24,20,60,40,10],sapD:[2.6,2.1],durbun:[40,15],top:.7,itme:1.9,cek:.95,del:1.6,acik:"Hafif keskin ni\u015Fanc\u0131",ses:"nis1"},kartal:{ad:"Kartal",yuva:1,tur:"nisanci",fiyat:4750,hasar:115,zirh:.975,rpm:41,sar:5,yed:30,dol:3.65,hiz:200,hizD:100,mz:.99,odul:100,sap:[62,52,90,200,20],sapD:[1.6,1.3],durbun:[40,10],top:.9,itme:3.2,cek:1.15,del:2.5,acik:"G\xF6vdeye tek mermi",ses:"nis2"},he:{ad:"El bombas\u0131",yuva:4,tur:"el",fiyat:300,hiz:245,odul:300,cek:.5,azami:1,acik:"Patlar, 98 hasara kadar"},flas:{ad:"Fla\u015F",yuva:4,tur:"el",fiyat:200,hiz:245,odul:300,cek:.5,azami:2,acik:"Bakan\u0131n g\xF6z\xFCn\xFC al\u0131r"},sis:{ad:"Sis",yuva:4,tur:"el",fiyat:300,hiz:245,odul:300,cek:.5,azami:1,acik:"18 saniye g\xF6r\xFC\u015F\xFC keser"},molotof:{ad:"Molotof",yuva:4,tur:"el",fiyat:400,hiz:245,odul:300,cek:.5,azami:1,acik:"7 saniye yeri yakar"},c4:{ad:"Bomba",yuva:5,tur:"c4",hiz:250,odul:0,cek:.6}},Li=Object.keys(Xt);Li.forEach((n,t)=>{Xt[n].id=n,Xt[n].no=t});var Yn={yelek:{ad:"Yelek",fiyat:650,acik:"G\xF6vde z\u0131rh\u0131"},kask:{ad:"Yelek ve kask",fiyat:1e3,acik:"Kafa vuru\u015Funu da azalt\u0131r"},kit:{ad:"\xC7\xF6zme kiti",fiyat:400,tk:"S",acik:"Bombay\u0131 10 yerine 5 saniyede \xE7\xF6z"}},Jf=[["Te\xE7hizat",["yelek","kask","kit"]],["Tabanca",["serce","kumru","dogan","sahin"]],["Orta s\u0131n\u0131f",["ari","kirkayak","kirpi"]],["T\xFCfek",["cakal","kurt","pars","atmaca","kartal"]],["El bombas\u0131",["flas","sis","he","molotof"]]],Yi={bas:800,azami:16e3,kazan:3250,bomba:3500,kayip:[1400,1900,2400,2900,3400],kurdu:800,kuran:300,cozen:300},ui={don:8,satin:20,tur:100,c4:40,kur:3.2,coz:10,kit:5,son:5.5,ara:7,sis:18,ates:7,el:1.6,dogum:2.5,koruma:1.5};var jf=[4,1,1.25,.75,1],gr={A:"Sald\u0131r\u0131",S:"Savunma",I:"\u0130zleyici"},wa={A:"#e8742c",S:"#4a9fd8",I:"#b9b6a8"},Qf=["R\u0131za","\u015Eaban","Kemal","Osman","Dursun","Temel","H\xFCsn\xFC","Cemil","Nuri","Bekir","Sad\u0131k","Ya\u015Far","\u0130dris","Fikret"],tp=480,ep=30;function ip(n,t){return n.hasar*Math.pow(n.mz??1,t/(500*.0254))}function np(n,t,e,i){if(!i||e<=0)return[Math.round(n),0];let s=n*t,r=(n-s)*.5;return r>e&&(r=e,s=n-r*2),[Math.round(s),Math.ceil(r)]}function Aa(n,t,e,i,s){if(!n.sap)return 0;let[r,a,o,l]=n.sap,h=i&&n.sapD?t.cuk>.5?n.sapD[1]:n.sapD[0]:t.cuk>.5?a:r;if(!t.yer)h+=l;else{let u=Math.min(1,Math.max(0,(e-.34)/.61));u>0&&(h+=o*Math.pow(u,.25)*(t.cuk>.5?.5:1))}return(h+s)/1e3}var J_=[[0,1.655,1.665,.125,.05],[1,1.17,1.4,.23,0],[2,.95,1.14,.205,0],[3,.2,.86,.19,0]],j_=[[0,1.185,1.195,.125,.14],[1,.76,.98,.24,.05],[2,.56,.73,.23,0],[3,.2,.46,.27,0]];function Q_(n){let t=n.cuk??(n.egik?1:0),e=-Math.sin(n.yaw),i=-Math.cos(n.yaw),s=[];for(let r=0;r<4;r++){let a=J_[r],o=j_[r],l=h=>a[h]+(o[h]-a[h])*t;s.push([a[0],n.x+e*l(4),n.z+i*l(4),n.y+l(1),n.y+l(2),l(3)])}return s}function tv(n,t,e,i,s,r,a,o,l,h,u,f){let c=n-a,d=e-o,p=i*i+r*r;if(p>1e-9){let m=c*i+d*r,g=c*c+d*d-u*u,_=m*m-p*g;if(_<0)return-1;let b=(-m-Math.sqrt(_))/p,v=t+s*b;if(b>0&&b<f&&v>=l&&v<=h)return b}let x=-1;for(let m of[l,h]){let g=t-m,_=c*i+g*s+d*r,b=c*c+g*g+d*d-u*u,v=_*_-b;if(v<0)continue;let A=-_-Math.sqrt(v);A>0&&A<f&&(x<0||A<x)&&(x=A)}return x}function lu(n,t,e,i,s,r,a,o){let l=a.x-n,h=a.y+.9-t,u=a.z-e,f=l*i+h*s+u*r;if(f<-1||f>o+1.2||(l-i*f)**2+(h-s*f)**2+(u-r*f)**2>1.4)return null;let c=null;for(let[d,p,x,m,g,_]of Q_(a)){let b=tv(n,t,e,i,s,r,p,x,m,g,_,o);b>=0&&(!c||b<c.t-(d===0?-.12:0))&&(c={t:b,b:d})}return c}function ev(n,t,e,i,s){let[r,a,o]=e,l=1,h=0,u=-1,f=s.del||.5,[c,d,p]=i,x=[],m=[];for(let g=0;g<4;g++){let _=n.isin(r,a,o,c,d,p,160,u),b=_.i>=0,v=b?_.t*160:160,A=_.i,M=_.nx,y=_.ny,T=_.nz,I=null,k=null;for(let C of t){let W=lu(r,a,o,c,d,p,C,v);W&&(!I||W.t<I.t)&&(I=W,k=C)}if(I){m.push([k.id,I.b,+(h+I.t).toFixed(1),+l.toFixed(2),1]),x.push({x:r+c*I.t,y:a+d*I.t,z:o+p*I.t,k:1,b:I.b});break}let D=r+c*v,U=a+d*v,L=o+p*v;if(x.push({x:D,y:U,z:L,nx:M,ny:y,nz:T,m:b?n.f[A].m:-1,k:0}),!b)break;let N=bn[qi[n.f[A].m]],V=f*N.del*.7,B=n.kalinlik(A,D+c*.004,U+d*.004,L+p*.004,c,d,p);if(B>V||(l*=.72-.5*B/V,f*=.55,l<.15)||(h+=v+B,r=D+c*(B+.012),a=U+d*(B+.012),o=L+p*(B+.012),u=A,n.dolu(r,a,o,.001,.001,.001,!1)&&n.iz.i!==A))break;x.push({x:r,y:a,z:o,nx:-M,ny:-y,nz:-T,m:n.f[A].m,k:2})}return{iz:x,vur:m}}function iv(n,t,e,i=Math.random){let s=i()*6.2831853,r=e*Math.sqrt(i()),a=n+Math.cos(s)*r/Math.max(.2,Math.cos(t)),o=t+Math.sin(s)*r,l=Math.cos(o);return[-Math.sin(a)*l,Math.sin(o),-Math.cos(a)*l]}function th(n,t,e,i,s,r,a,o){let l=[],h=[],u=[];for(let f=0;f<(r.sacma||1);f++){let c=ev(n,t,e,iv(i,s,a,o),r);for(let d of c.iz)l.push(+d.x.toFixed(2),+d.y.toFixed(2),+d.z.toFixed(2)),h.push(d.k?d.k===1?99:0:d.m,Math.round((d.nx||0)*9),Math.round((d.ny||0)*9),Math.round((d.nz||0)*9)),d.k===2&&(h[h.length-4]=50+d.m);for(let d of c.vur){let p=u.find(x=>x[0]===d[0]&&x[1]===d[1]&&x[3]===d[3]);p?p[4]++:u.push(d)}}return{u:l,n:h,h:u}}function Ea(n,t,e,i){return{id:n,tip:t,x:e[0],y:e[1],z:e[2],vx:i[0],vy:i[1],vz:i[2],t:0,dur:!1,sek:0,bir:0}}function ka(n,t){if(t.t+=.015625,t.dur)return 0;t.vy-=8.13*.015625;let e=.015625,i=0;for(let s=0;s<3&&e>1e-5;s++){let r=n.tara(t.x,t.y,t.z,t.x+t.vx*e,t.y+t.vy*e,t.z+t.vz*e,.05,.05,.05,!1);if(r.tam){t.dur=!0;break}if(t.x+=t.vx*e*r.t,t.y+=t.vy*e*r.t,t.z+=t.vz*e*r.t,r.t>=1)break;e*=1-r.t;let a=t.vx*r.nx+t.vy*r.ny+t.vz*r.nz,o=Math.abs(a);if(t.vx-=2*a*r.nx,t.vy-=2*a*r.ny,t.vz-=2*a*r.nz,t.vx*=.45,t.vy*=.45,t.vz*=.45,o>1.2&&(i=o),t.yerde=r.ny>.7,r.ny>.7&&t.vx*t.vx+t.vy*t.vy+t.vz*t.vz<.5){t.dur=!0,t.vx=t.vy=t.vz=0;break}}return i&&t.sek++,i}function sp(n){return n.tip==="molotof"?n.sek>0&&n.yerde||n.t>2.2:n.tip==="sis"?n.t>1.5&&n.dur||n.t>4:n.t>=1.6}function eh(n,t,e,i,s){let r=e+(Math.PI/2-Math.abs(e))*.11,a=Math.cos(r),o=s?17.2*.38:17.2,l=[-Math.sin(t)*a,Math.sin(r),-Math.cos(t)*a];return{o:[n[0]+l[0]*.3,n[1]+l[1]*.3-.05,n[2]+l[2]*.3],v:[l[0]*o+i[0]*1.1,l[1]*o+i[1]*.8,l[2]*o+i[2]*1.1]}}var nv={plastik:0,metal:.25,ahsap:.5,kumas:.75,cam:1},sv=n=>n<=.04045?n/12.92:((n+.055)/1.055)**2.4,rv=n=>[1,3,5].map(t=>sv(parseInt(n.slice(t,t+2),16)/255)),uS=new oe,dS=new Be,fS=new _i,pS=new z,mS=new z(1,1,1),vs=class{constructor(){this.p=[],this.n=[],this.r=[],this.k=[],this.b=0}kemik(t){return this.b=t,this}ekle(t,e,i,s){t.index&&(t=t.toNonIndexed()),s&&t.applyMatrix4(s);let r=t.attributes.position,a=t.attributes.normal,o=typeof e=="string"?rv(e):e,l=nv[i]??0;for(let h=0;h<r.count;h++)this.p.push(r.getX(h),r.getY(h),r.getZ(h)),this.n.push(a.getX(h),a.getY(h),a.getZ(h)),this.r.push(o[0],o[1],o[2],l),this.k.push(this.b);return t.dispose(),this}mat(t,e,i,s=0,r=0,a=0,o=1,l=1,h=1){return new oe().compose(new z(t,e,i),new Be().setFromEuler(new _i(s,r,a)),new z(o,l,h))}prof(t,e,i,s,r={}){let a=new ds(t.map(f=>new ht(f[0]/100,f[1]/100))),o=(r.pah??.18)/100,l=e/100,h=new Js(a,{depth:Math.max(5e-4,l-o*2),bevelEnabled:o>0,bevelSize:o,bevelOffset:-o,bevelThickness:o,bevelSegments:r.yum||1,curveSegments:6});h.translate(0,0,-(l-o*2)/2);let u=new oe().set(0,0,1,(r.kay||0)/100,0,1,0,0,-1,0,0,0,0,0,0,1);return this.ekle(h,i,s,u)}kut(t,e,i,s,r,a,o,l={}){return this.prof([[t,i],[e,i],[e,s],[t,s]],r,a,o,l)}boru(t,e,i,s,r,a,o={}){let l=(e-t)/100,h=new Ae((o.r1??s)/100,s/100,l,o.n||12,1,!!o.acik);return this.ekle(h,r,a,this.mat((o.kay||0)/100,i/100,-(t+e)/200,-Math.PI/2,0,0))}mil(t,e,i,s,r,a,o,l=10){let h=new Ae(r/100,r/100,Math.abs(s-i)/100,l);return this.ekle(h,a,o,this.mat((i+s)/200,e/100,-t/100,0,0,Math.PI/2))}kutu(t,e,i,s,r,a,o,l,h=0,u=0,f=0,c=.15){let d=av(s,r,a,Math.min(s,r,a)*c);return this.ekle(d,o,l,this.mat(t,e,i,h,u,f))}top(t,e,i,s,r,a,o,l,h=0,u=0,f=0,c=12){return this.ekle(new vn(1,c,Math.round(c*.7)),o,l,this.mat(t,e,i,h,u,f,s,r,a))}uzuv(t,e,i,s,r,a,o=9){let l=new z(e[0]-t[0],e[1]-t[1],e[2]-t[2]),h=l.length();l.normalize();let u=[];for(let d=0;d<=4;d++){let p=-Math.PI/2+d/4*Math.PI/2;u.push(new ht(Math.cos(p)*i,Math.sin(p)*i))}for(let d=0;d<=4;d++){let p=d/4*Math.PI/2;u.push(new ht(Math.cos(p)*s,h+Math.sin(p)*s))}let f=new na(u,o),c=new Be().setFromUnitVectors(new z(0,1,0),l);return this.ekle(f,r,a,new oe().compose(new z(...t),c,new z(1,1,1)))}geo(){let t=new Xe;return t.setAttribute("position",new pe(this.p,3)),t.setAttribute("normal",new pe(this.n,3)),t.setAttribute("renk",new pe(this.r,4)),t.setAttribute("kemik",new pe(this.k,1)),t}};function av(n,t,e,i){let s=new ds,r=n/2,a=t/2;s.moveTo(-r+i,-a),s.lineTo(r-i,-a),s.lineTo(r,-a+i),s.lineTo(r,a-i),s.lineTo(r-i,a),s.lineTo(-r+i,a),s.lineTo(-r,a-i),s.lineTo(-r,-a+i),s.closePath();let o=new Js(s,{depth:Math.max(4e-4,e-2*i),bevelEnabled:!0,bevelSize:i,bevelOffset:-i,bevelThickness:i,bevelSegments:1});return o.translate(0,0,-(e-2*i)/2),o}var ov=`attribute vec4 renk;attribute float kemik;uniform mat4 uK[KEMIK];varying vec3 vP,vN,vO;varying vec4 vR;
void main(){mat4 k=modelMatrix*uK[int(kemik+.5)];vec4 p=k*vec4(position,1.);vP=p.xyz;vN=mat3(k)*normal;vO=position;vR=renk;gl_Position=projectionMatrix*viewMatrix*p;}`,lv=`varying vec3 vP,vN,vO;varying vec4 vR;uniform vec3 uAu,uAd,uGr,uVur;uniform float uSv,uKor;
${fr}
float hs(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float gr(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){vec3 n=normalize(vN),v=normalize(uKam-vP),a=vR.rgb;float m=vR.a,sp=.10,gl=14.;
 if(m>.87){sp=.9;gl=90.;}else if(m>.62){a*=.86+.26*gr(vO*90.);sp=.02;gl=6.;}
 else if(m>.37){float t=gr(vec3(vO.x*90.,vO.y*110.,vO.z*9.));float t2=gr(vec3(vO.x*260.,vO.y*300.,vO.z*26.));a*=.62+.55*t+.18*t2;sp=.16;gl=26.;}
 else if(m>.12){a*=.86+.2*gr(vO*vec3(60.,60.,14.))+.10*gr(vO*320.);sp=.55;gl=38.;}
 else a*=.92+.14*gr(vO*240.);
 vec3 am=mix(uAd,uAu,n.y*.5+.5)*(1.+.16*dot(n,normalize(vec3(.5,.3,.6))));float d=max(dot(n,uGun),0.);
 vec3 dl=disik(vP,n),L=am*1.08+uGr*uSv*d*.82+dl+vec3(.05);vec3 c=a*L;vec3 h=normalize(uGun+v);
 float f=pow(1.-max(dot(n,v),0.),3.);vec3 r=reflect(-v,n);vec3 ys=mix(uAd,uAu,smoothstep(-.35,.6,r.y));
 c+=sp*(uGr*uSv*pow(max(dot(n,h),0.),gl)*step(.001,d)*1.3+ys*(.16+1.5*f)*(m>.12&&m<.37?mix(vec3(1.),a*3.,.5):vec3(1.))+dl*.4);
 c=mix(c,uVur,uKor);
 gl_FragColor=vec4(bitir(tonla(c),vP),1.);}`;function wn(n,t={}){return new Ge({vertexShader:ov,fragmentShader:lv,defines:{KEMIK:n},side:t.cift?Ii:on,uniforms:{...ue,uK:{value:Array.from({length:n},()=>new oe)},uAu:{value:new z(.5,.5,.5)},uAd:{value:new z(.3,.3,.3)},uGr:{value:new z},uSv:{value:0},uVur:{value:new z(1,.2,.1)},uKor:{value:0}}})}var di=new Float32Array(7);function An(n,t,e,i,s,r=1){t.sonda(e,i,s,di);let a=n.uniforms,o=a.uAu.value,l=a.uAd.value;r>=1?(o.set(di[0],di[1],di[2]),l.set(di[3],di[4],di[5]),a.uSv.value=di[6]):(o.x+=(di[0]-o.x)*r,o.y+=(di[1]-o.y)*r,o.z+=(di[2]-o.z)*r,l.x+=(di[3]-l.x)*r,l.y+=(di[4]-l.y)*r,l.z+=(di[5]-l.z)*r,a.uSv.value+=(di[6]-a.uSv.value)*r);let h=t.m.gun.renk;a.uGr.value.set(h[0],h[1],h[2])}var At="#26282b",Re="#34373b",wi="#8d9297",Ve="#5a5f64",hu="#8a5230",ih="#6e3f24",rp="#5d6b43",ap="#b79a6d",Se="#1a1b1d",Ki=(n,t,e,i=At)=>n.prof([[t-2.6,e],[t-2.6,e-.5],[t-1.2,e-2.4],[t+2.2,e-2.4],[t+3.2,e],[t+2.6,e],[t+1.8,e-1.8],[t-1,e-1.8],[t-2.1,e-.3],[t-2.1,e]],.9,i,"metal",{pah:.08}).prof([[t-.2,e],[t+.5,e],[t+.1,e-1.5],[t-.5,e-1.4]],.6,i,"metal",{pah:.05}),op=(n,t,e,i,s=At)=>{n.boru(t-i*.5,t+i*.5,e,1.55,s,"metal").boru(t+i*.5-1,t+i*.5+7,e,2.6,s,"metal",{n:16}).boru(t+i*.5-3.5,t+i*.5-1,e,1.55,s,"metal",{r1:2.6,n:16}).boru(t-i*.5-6,t-i*.5+.5,e,2.15,s,"metal",{n:16}).boru(t-i*.5+.5,t-i*.5+2.5,e,2.15,s,"metal",{r1:1.55,n:16}),n.boru(t+i*.5+6.4,t+i*.5+6.7,e,2.35,"#3a5a8a","cam",{n:16}).boru(t-i*.5-5.7,t-i*.5-5.4,e,1.9,"#1c2b44","cam",{n:16}),n.boru(-.01,.01,e,.01,s,"metal"),n.mil(t,e,0,2.9,1.15,s,"metal").kut(t-1.1,t+1.1,e,e+2.8,2.2,s,"metal")},cu=(n,t,e,i,s,r=2.6)=>n.prof([[t-2.4,e],[t+2.2,e],[t+.5,e-4.6],[t-1.4,e-9.8],[t-6.2,e-8.9],[t-4.6,e-4]],r,i,s,{pah:.5}),lp={kurt(n){n.prof([[-14,-4],[-14,1.5],[-10.5,2.4],[10,2.4],[12,1.3],[12,-3.6],[8,-4.2]],3.2,Re,"metal").prof([[-13.4,2],[-12.6,3],[-11.6,3.35],[8.4,3.35],[9.6,2.6],[9.8,2]],2.7,At,"metal",{pah:.55}),n.prof([[-13.6,1.2],[-13.6,-3.6],[-19,-4.4],[-36.4,-10.6],[-37.6,-10.2],[-38,-.4],[-36.6,.2],[-20,.9]],3.4,hu,"ahsap",{pah:.7}).prof([[-37.4,-10.4],[-38.2,-10.2],[-38.6,-.4],[-37.8,.1]],3.2,At,"metal",{pah:.1}),cu(n,-4.2,-4,ih,"ahsap"),Ki(n,1.6,-4),n.prof([[12,-3.3],[12,.7],[30.6,1],[31.6,-.4],[31.2,-2.6],[27,-3.7],[16,-3.7]],4.2,hu,"ahsap",{pah:.9}).prof([[14.4,1.4],[14.8,3.9],[28.6,3.9],[29.6,1.6]],3,hu,"ahsap",{pah:.7}),n.prof([[9.6,2.3],[10,4.3],[14.6,4.7],[15.4,2.3]],2.4,At,"metal").boru(29.4,38.4,2.8,.9,Re,"metal").prof([[36.6,-1],[36.6,1.4],[37.4,3.9],[39.6,3.9],[40.2,-1]],2,At,"metal").boru(30,53.6,0,.78,Ve,"metal").boru(53.4,57.2,0,1.1,At,"metal"),n.prof([[45.6,-1],[45.8,1.1],[47,5],[48.6,5],[49.6,1.1],[49.8,-1]],1.5,At,"metal").kut(31,52,-1.75,-1.35,.5,Ve,"metal",{pah:.06}),n.kut(-6,4.4,-.1,1.5,.4,Se,"metal",{kay:1.55,pah:.05}),n.kemik(1).prof([[3,-3.2],[9.6,-3.2],[10.3,-8.4],[12.2,-13.4],[16.2,-18.8],[11.4,-22.3],[7.2,-16.6],[4.6,-10.2]],2.3,Re,"metal",{pah:.3});for(let[t,e]of[[4.6,9.4],[5.6,10.2]])n.prof([[t,-6],[e,-6],[e+1,-11],[e+4.4,-17.4],[e+3.6,-17.9],[t+5.4,-16.4],[t+1.4,-10.6]],2.5,At,"metal",{pah:.1});return n.kemik(2).kut(-5,3.8,.1,1.3,.5,wi,"metal",{kay:1.5,pah:.1}).mil(3,.9,1.4,3.6,.5,wi,"metal"),{nam:[0,0,-.575],sag:[0,-.078,.062],sol:[0,-.035,-.225],arp:.034,boy:.95}},pars(n){n.prof([[-12,-1.8],[-12,2.1],[10.4,2.1],[11.4,1],[11.4,-1.8]],2.8,At,"metal").prof([[-12,-1.6],[11.2,-1.6],[11.2,-5.8],[3.8,-5.8],[3,-4.2],[-10.4,-4.2],[-12,-2.8]],2.7,Re,"metal").kut(-11,10.4,2.1,2.8,2,Se,"metal",{pah:.1});for(let t=0;t<10;t++)n.kut(-10.4+t*2.1,-9.2+t*2.1,2.7,3.1,2,Se,"metal",{pah:.06});n.boru(-28,-11.6,.5,1.5,Re,"metal").prof([[-19,2.2],[-34.6,2.6],[-36.6,1.8],[-37,-8.6],[-33.4,-8.8],[-27.4,-2.9],[-19,-1.7]],3,At,"plastik",{pah:.5}).kut(-37.6,-36.6,-8.6,2,2.7,Se,"plastik"),cu(n,-4.6,-4.1,At,"plastik",2.5),Ki(n,.8,-4.1),n.boru(11,31.4,0,2.55,Re,"plastik",{n:8}).kut(11.4,31,2.1,2.9,1.9,At,"metal",{pah:.1}).kut(12,30.4,-2.95,-2.2,1.9,At,"metal",{pah:.1});for(let t of[-2.45,2.45])n.kut(13,30,-.8,.8,.5,At,"metal",{kay:t,pah:.08});return n.boru(31,45.4,0,.82,At,"metal").boru(45,49.6,0,1.15,Re,"metal").prof([[32.6,-.6],[32.6,1],[35.4,5.4],[36.8,5.4],[37.4,1],[37.4,-.6]],1.4,At,"metal").prof([[-9.6,2.9],[-9.4,5.2],[-8.4,6],[-6.6,6],[-5.6,5],[-5.4,2.9]],1.9,At,"metal",{pah:.25}),n.kut(-4,5.4,-.9,1.2,.4,Se,"metal",{kay:1.28,pah:.05}),n.kemik(1).prof([[4.2,-5],[10.8,-5],[11.3,-11],[13,-17.6],[7.1,-19.2],[5,-12.4]],2.1,Ve,"metal",{pah:.25}).prof([[6.8,-18.8],[13.3,-17.2],[13.5,-18.2],[6.9,-19.8]],2.4,At,"plastik"),n.kemik(2).kut(-11.8,-9.4,1.9,2.6,3.2,Re,"metal",{pah:.1}),{nam:[0,0,-.5],sag:[0,-.078,.066],sol:[0,-.034,-.22],arp:.06,boy:.87}},cakal(n){n.prof([[-13,-3.8],[-13,1.6],[-9,2.8],[11,2.8],[12.6,1.4],[12.6,-3.8]],3.2,Re,"metal"),n.boru(-34,-12.6,-.4,.75,At,"metal",{kay:-.9}).boru(-34,-12.6,-.4,.75,At,"metal",{kay:.9}).prof([[-34,1.2],[-36.4,.8],[-36.8,-8.2],[-34.6,-8.4],[-32.4,-2]],3.1,At,"plastik",{pah:.4}).prof([[-33,-1.4],[-33,-2.2],[-15,-4],[-15,-3.2]],1.4,At,"metal"),cu(n,-4,-3.8,At,"plastik"),Ki(n,1.6,-3.8),n.prof([[12.6,-3.6],[12.6,1.6],[29,1.8],[30.4,.4],[30,-2.8],[25,-3.8]],4.4,ap,"plastik",{pah:.8});for(let t=0;t<6;t++)n.kut(14.4+t*2.5,15.4+t*2.5,-1.4,.6,4.6,Se,"plastik",{pah:.1});return n.boru(28,44,2.6,.85,At,"metal").boru(30,50,0,.8,Ve,"metal").boru(49.6,53.4,0,1.15,At,"metal").prof([[42.6,-1],[42.8,1.4],[43.8,5],[45.4,5],[46,-1]],1.5,At,"metal").prof([[-8,2.8],[-7.6,4.6],[-5,4.6],[-4,2.8]],2,At,"metal"),n.kut(-12,9.6,2.6,3.3,2.4,At,"metal",{pah:.25}),n.kemik(1).prof([[3.4,-3.2],[9.8,-3.2],[10.6,-9],[12.4,-14.6],[15,-18.6],[9.8,-21],[7,-15.6],[5,-10]],2.3,At,"metal",{pah:.3}),n.kemik(2).kut(-4,4,.4,1.5,.5,wi,"metal",{kay:1.5,pah:.1}).mil(3.4,1.4,1.4,3.4,.5,wi,"metal"),{nam:[0,0,-.54],sag:[0,-.076,.06],sol:[0,-.035,-.21],arp:.05,boy:.9}},kartal(n){n.prof([[-43,.9],[-43.6,-9.4],[-37,-10.4],[-25,-7],[-12.6,-6.4],[-10.6,-11.8],[-5.8,-12.4],[-4.4,-5.6],[-1.6,-4.8],[22,-4.6],[27,-2.6],[27.4,.7],[-9,.9],[-17,1.4],[-24,1.4]],4.6,rp,"plastik",{pah:1}).prof([[-38,.8],[-38,2.8],[-23,2.8],[-20.6,.8]],3.4,Re,"plastik",{pah:.6}).kut(-44.4,-43.2,-9.6,.8,4,Se,"plastik"),n.boru(-10,18,1.7,1.7,Re,"metal",{n:14}).boru(17.6,66,1.7,1.15,At,"metal",{n:12,r1:.95}).kut(65.6,72.4,.2,3.2,3.6,At,"metal",{pah:.4});for(let t of[67,69.2])n.kut(t,t+1,.7,2.7,3.8,Se,"metal",{pah:.05});op(n,3,7.4,17);for(let t of[-3.4,9])n.kut(t-1,t+1,2.9,6.4,1.8,At,"metal");return Ki(n,.4,-4.9),n.boru(20,34,-3.4,.7,At,"metal",{kay:-1.7}).boru(20,34,-3.4,.7,At,"metal",{kay:1.7}),n.kemik(1).prof([[2.6,-4],[10.6,-4],[10.6,-8.6],[3,-8.2]],2.8,At,"metal",{pah:.3}),n.kemik(2).boru(-9,-5,1.7,1.2,wi,"metal").mil(-6.6,1.2,1,4.6,.5,wi,"metal").ekle(new vn(.011,10,8),At,"metal",n.mat(.05,.003,.066)),{nam:[0,.017,-.73],sag:[0,-.082,.088],sol:[0,-.045,-.2],arp:.105,boy:1.16}},atmaca(n){n.prof([[-38,1],[-38.8,-7.6],[-33,-8.2],[-30,-3],[-16,-3.4],[-9.6,-5.2],[-10.8,-11.2],[-6,-11.6],[-3.6,-4.8],[16,-3.6],[24,-2.4],[24.4,.6],[-9,.8],[-14,1.6],[-30,1.8]],3.6,Re,"plastik",{pah:.8}).kut(-39.6,-38.4,-7.6,1.2,3.2,Se,"plastik"),n.boru(-9,14,1.4,1.35,Ve,"metal").boru(13.6,57,1.4,.75,At,"metal").boru(56.6,60,1.4,1.05,At,"metal"),op(n,1,6.2,14);for(let t of[-3.6,6])n.kut(t-.8,t+.8,2.2,5.2,1.6,At,"metal");return Ki(n,.4,-4.4),n.kemik(1).prof([[2.4,-3.2],[8.6,-3.2],[8.8,-7.6],[2.8,-7.4]],2.3,At,"plastik",{pah:.3}),n.kemik(2).boru(-8.4,-5,1.4,1,wi,"metal").mil(-6.4,1,.8,3.8,.42,wi,"metal").ekle(new vn(.009,10,8),At,"plastik",n.mat(.041,.004,.064)),{nam:[0,.014,-.605],sag:[0,-.078,.085],sol:[0,-.036,-.17],arp:.09,boy:1}},ari(n){return n.prof([[-10,-2.4],[-10,2.6],[-9,3.4],[14.6,3.4],[15.8,2.2],[15.8,-1.4],[5,-1.8],[3.6,-2.8]],3.4,Re,"plastik",{pah:.5}).kut(-9,14,3.3,4,1.9,At,"metal",{pah:.1}).prof([[-5,-2.4],[1,-2.4],[-.2,-10.6],[-5.2,-10.4]],2.9,At,"plastik",{pah:.5}).prof([[9.8,-1.6],[13.6,-1.6],[13.2,-7.4],[10.2,-7.6]],2.6,At,"plastik",{pah:.6}),Ki(n,3.6,-2.4),n.boru(15.6,23.4,.8,.95,Ve,"metal").boru(-26,-9.6,.6,.6,At,"metal",{kay:1.4}).boru(-26,-9.6,.6,.6,At,"metal",{kay:-1.4}).kut(-27,-25.6,-6,1.6,3.4,At,"plastik"),n.kut(10.4,11.4,4,5.4,.8,At,"metal").kut(-7.4,-6.4,4,5.4,1.6,At,"metal"),n.kut(0,6,.4,2.2,.4,Se,"metal",{kay:1.62,pah:.05}),n.kemik(1).prof([[-4.4,-8],[-.6,-8],[-1.4,-21],[-5,-20.8]],2,Ve,"metal",{pah:.25}),n.kemik(2).kut(-2,2,3.2,4.6,1.1,Ve,"metal"),{nam:[0,.008,-.24],sag:[0,-.066,.028],sol:[0,-.045,-.118],arp:.054,boy:.5}},kirkayak(n){n.prof([[-27,-6.4],[-27.6,1.4],[-26,2.6],[15,2.6],[19.6,.8],[20,-1.2],[16.4,-3.4],[14,-8.8],[10.4,-9.8],[7.6,-8.6],[6.6,-4.6],[1.6,-4.4],[-.4,-9.6],[-4.4,-10.2],[-7,-8.6],[-8.4,-6.4]],4.6,Re,"plastik",{pah:.9}).prof([[2.4,-4.6],[6.8,-4.6],[7.4,-8.4],[4,-9.4],[.6,-9]],1,At,"plastik",{pah:.1}),n.prof([[-6,4.4],[-5,6.8],[10,6.8],[12,4.4]],2.6,At,"metal",{pah:.4}).boru(4,10,6.9,1.3,At,"metal").boru(9.8,10.1,6.9,1.1,"#3a5a8a","cam").boru(19,27,0,.95,At,"metal").kut(-27.8,-26.8,-6,1.8,3.8,Se,"plastik"),n.kemik(1).kut(-23,13.4,2.5,4.6,3.4,"#7a6a4a","cam",{pah:.5});for(let t=0;t<12;t++)n.boru(-21+t*2.8,-19+t*2.8,3.5,.55,"#c49a48","metal",{n:6});return n.kemik(2).kut(-4,0,.4,1.6,5.2,At,"metal"),{nam:[0,0,-.275],sag:[0,-.062,.03],sol:[0,-.062,-.11],arp:.07,boy:.55}},kirpi(n){n.prof([[-12,-3.2],[-12,1.8],[-10,2.6],[9,2.6],[9.8,1.6],[9.8,-3.2]],3.6,Re,"metal").prof([[-11.6,1.6],[-11.6,-3],[-16,-4.6],[-20,-5],[-38,-9.6],[-39,-9],[-39,.2],[-37.6,.8],[-20,1.4]],3.4,ih,"ahsap",{pah:.8}).kut(-40,-38.8,-9.4,.4,3.4,Se,"plastik"),n.prof([[-9.4,-3],[-5,-3],[-7.8,-8.6],[-12.6,-7.6]],2.6,ih,"ahsap",{pah:.6}),Ki(n,-1.6,-3.1),n.boru(9.4,55,1.2,1.15,At,"metal",{n:14}).boru(9.4,48,-1.6,1.25,Re,"metal",{n:14}).boru(47.6,49.4,-1.6,1.4,At,"metal").kut(44,45.6,-2.2,2,2.2,At,"metal").ekle(new vn(.0032,8,6),wi,"metal",n.mat(0,.027,-.535)),n.kut(-3,5,-.6,1.4,.4,Se,"metal",{kay:1.7,pah:.05}),n.kemik(2).prof([[17,-3.8],[17,.2],[32,.2],[32,-3.8]],4.4,ih,"ahsap",{pah:1});for(let t=0;t<6;t++)n.kut(18.6+t*2.1,19.3+t*2.1,-3.9,-.2,4.7,"#4f2c18","ahsap",{pah:.12});return n.kemik(1).boru(-.01,.01,0,.01,At,"metal"),{nam:[0,.012,-.555],sag:[0,-.066,.092],sol:[0,-.045,-.245],arp:.03,boy:.95,pompa:1}},serce(n){n.prof([[-6.6,.15],[10.2,.15],[10.2,-1.7],[3,-2.2],[2,-2.8],[-.8,-3],[-2.6,-10.4],[-7.8,-9.9],[-5.9,-3],[-8.4,-1]],2.5,At,"plastik",{pah:.35}),Ki(n,2.2,-1.8,At),n.boru(9,11.4,1.1,.7,Ve,"metal").kut(-8,11,-.35,.3,2.1,Re,"metal",{pah:.1}),n.kemik(1).prof([[-6.8,-9.4],[-2.8,-9.8],[-3,-11.2],[-7.8,-10.8]],2.6,Se,"plastik",{pah:.3}),n.kemik(2).prof([[-8.6,.1],[-8.6,2.7],[-8,3],[10.8,3],[11.3,2.5],[11.3,.1]],2.6,Re,"metal",{pah:.3});for(let t=0;t<5;t++)n.kut(-7.8+t*.75,-7.4+t*.75,.6,2.6,2.75,Se,"metal",{pah:.04});return n.kut(9.6,10.4,3,3.5,.4,"#e8e8e0","plastik",{pah:.04}).kut(-7.8,-7,3,3.5,1.5,Se,"metal",{pah:.04}).kut(-1.4,2.4,1.2,2.9,.3,Se,"metal",{kay:1.2,pah:.03}),{nam:[0,.011,-.12],sag:[0,-.058,.042],sol:[-.012,-.064,.03],arp:.036,boy:.2,tab:1}},kumru(n){n.prof([[-6.8,.15],[10,.15],[10,-2.2],[4,-2.4],[2.2,-3],[-.8,-3.2],[-2.4,-10.6],[-7.8,-10.2],[-6,-3.2],[-8.6,-1]],2.6,At,"plastik",{pah:.35}),Ki(n,2.4,-1.9,At),n.boru(10.6,29.4,1.2,1.75,At,"metal",{n:16}).boru(10.4,11.2,1.2,1.5,Ve,"metal").boru(28.8,29.6,1.2,1.6,Se,"metal"),n.kemik(1).prof([[-6.8,-9.8],[-2.6,-10.2],[-2.8,-11.4],[-7.8,-11]],2.7,Se,"plastik",{pah:.3}),n.kemik(2).prof([[-8.8,.1],[-8.8,2.8],[-8,3.2],[9.6,3.2],[10.8,2.4],[10.8,.1]],2.7,Ve,"metal",{pah:.35});for(let t=0;t<5;t++)n.kut(-8+t*.8,-7.6+t*.8,.6,2.8,2.85,At,"metal",{pah:.04});return n.kut(9,9.8,3.2,3.7,.4,"#e8e8e0","plastik",{pah:.04}).kut(-7.8,-7,3.2,3.7,1.6,Se,"metal",{pah:.04}),{nam:[0,.012,-.3],sag:[0,-.06,.042],sol:[-.012,-.066,.03],arp:.038,boy:.38,tab:1}},dogan(n){n.prof([[-6,.15],[8.6,.15],[8.6,-2],[3,-2.3],[2,-2.9],[-.8,-3],[-2.2,-9.4],[-7.2,-9],[-5.6,-3],[-7.8,-1]],2.6,ap,"plastik",{pah:.35}),Ki(n,2.2,-1.9,At),n.boru(8,9.8,1.2,.7,Ve,"metal"),n.kemik(1).prof([[-6.4,-8.6],[-2.2,-9],[-2.4,-10.3],[-7.2,-9.9]],2.7,"#8f7850","plastik",{pah:.3}),n.kemik(2).prof([[-8,.1],[-8,2.9],[-7.2,3.2],[8.2,3.2],[9.6,2],[9.6,.1]],2.7,Re,"metal",{pah:.4});for(let t=0;t<4;t++)n.kut(-7.2+t*.85,-6.8+t*.85,.6,2.8,2.85,Se,"metal",{pah:.04});return n.kut(7.6,8.4,3.2,3.7,.4,"#e8e8e0","plastik",{pah:.04}).kut(-7,-6.2,3.2,3.7,1.6,Se,"metal",{pah:.04}),{nam:[0,.012,-.1],sag:[0,-.056,.04],sol:[-.012,-.062,.028],arp:.038,boy:.18,tab:1}},sahin(n){n.prof([[-8,.1],[14.6,.1],[14.6,-2.2],[5,-2.6],[3,-3.4],[-.8,-3.6],[-2.4,-12],[-8.6,-11.4],[-6.8,-3.6],[-10.4,-1.4]],2.9,At,"metal",{pah:.4}).prof([[-1.8,-3.8],[-3.4,-11.4],[-8,-11],[-6.2,-4]],3.3,Se,"plastik",{pah:.5}),Ki(n,2.8,-2.2,Ve),n.boru(14,17,1.6,.95,Se,"metal"),n.kemik(1).prof([[-8,-11],[-2.8,-11.6],[-3,-13],[-8.6,-12.4]],3,Se,"plastik",{pah:.3}),n.kemik(2).prof([[-10.4,0],[-10.4,2.8],[-9,3.7],[6,3.7],[8,3.9],[15.8,3.2],[16.4,1.8],[16.4,0]],3.2,wi,"metal",{pah:.6});for(let t=0;t<5;t++)n.kut(-9.8+t*.9,-9.4+t*.9,.4,3,3.35,Ve,"metal",{pah:.05});return n.kut(14,15.2,3.2,4.2,.5,At,"metal",{pah:.06}).kut(-9.4,-8.4,3.6,4.4,2,At,"metal",{pah:.06}).kut(-2,3,1.2,3.4,.3,At,"metal",{kay:1.5,pah:.03}),{nam:[0,.016,-.175],sag:[0,-.066,.046],sol:[-.012,-.072,.034],arp:.046,boy:.26,tab:1}},bicak(n){n.prof([[3,-.9],[3,1.5],[15,1.7],[19.6,.6],[22,-.9],[17,-1.5],[8,-1.6]],.42,"#b9bfc4","metal",{pah:.16}).prof([[4,1.2],[14.6,1.4],[14.6,1],[4,.8]],.5,Ve,"metal",{pah:.04}).kut(1.8,3.2,-2.2,2.2,1.6,At,"metal",{pah:.25}).prof([[2,-1.3],[2,1.3],[-4,1.5],[-9.4,1.2],[-10.4,0],[-9.4,-1.5],[-4,-1.2]],2.3,Re,"plastik",{pah:.6});for(let t=0;t<4;t++)n.kut(-7.6+t*2.1,-6.8+t*2.1,-1.5,1.6,2.45,Se,"plastik",{pah:.15});return n.kemik(1).boru(-.01,.01,0,.01,At,"metal").kemik(2).boru(-.01,.01,0,.01,At,"metal"),{nam:[0,0,-.2],sag:[0,0,.03],sol:null,arp:.02,boy:.3,tab:1}},he(n){n.top(0,0,0,.034,.042,.034,rp,"metal",0,0,0,14);for(let t=0;t<3;t++)n.ekle(new js(.034-Math.abs(t-1)*.004,.0022,5,16),"#4a5636","metal",n.mat(0,(t-1)*.017,0,Math.PI/2));return n.ekle(new Ae(.012,.014,.02,10),Ve,"metal",n.mat(0,.046,0)).kutu(.018,.03,0,.006,.06,.013,Ve,"metal",0,0,.28).ekle(new js(.011,.0018,5,12),wi,"metal",n.mat(-.02,.052,0)),{nam:[0,0,0],sag:[0,0,0],sol:null,el:1,boy:.1}},flas(n){n.ekle(new Ae(.026,.026,.092,14),"#8f959a","metal").ekle(new Ae(.0285,.0285,.012,14),Re,"metal",n.mat(0,.043,0)).ekle(new Ae(.0285,.0285,.012,14),Re,"metal",n.mat(0,-.043,0)).ekle(new Ae(.0265,.0265,.014,14),"#3f79b8","plastik",n.mat(0,.012,0));for(let t=0;t<6;t++)n.ekle(new vn(.0052,6,5),Se,"metal",n.mat(Math.cos(t*1.047)*.0245,-.014,Math.sin(t*1.047)*.0245));return n.ekle(new Ae(.011,.012,.018,10),Ve,"metal",n.mat(0,.057,0)).kutu(.017,.034,0,.005,.062,.012,wi,"metal",0,0,.22),{nam:[0,0,0],sag:[0,0,0],sol:null,el:1,boy:.1}},sis(n){return n.ekle(new Ae(.029,.029,.11,16),"#6d7470","metal").ekle(new Ae(.0296,.0296,.02,16),"#d9d4c4","plastik",n.mat(0,.02,0)).ekle(new Ae(.0296,.0296,.008,16),"#4f8a52","plastik",n.mat(0,-.004,0)).ekle(new Ae(.031,.031,.006,16),Re,"metal",n.mat(0,.054,0)).ekle(new Ae(.031,.031,.006,16),Re,"metal",n.mat(0,-.054,0)).ekle(new Ae(.011,.012,.018,10),Ve,"metal",n.mat(0,.066,0)).kutu(.018,.04,0,.005,.07,.012,wi,"metal",0,0,.2),{nam:[0,0,0],sag:[0,0,0],sol:null,el:1,boy:.12}},molotof(n){return n.ekle(new Ae(.033,.034,.1,14),"#4f7a4a","cam",n.mat(0,-.03,0)).ekle(new Ae(.013,.033,.04,14),"#4f7a4a","cam",n.mat(0,.04,0)).ekle(new Ae(.013,.013,.05,12),"#4f7a4a","cam",n.mat(0,.083,0)).ekle(new Ae(.0345,.0345,.035,14),"#e2d7ba","plastik",n.mat(0,-.03,0)).kutu(.008,.115,0,.018,.05,.016,"#cfc3a8","kumas",.2,0,-.5).kutu(.028,.1,.004,.016,.045,.014,"#b3a78c","kumas",0,.4,-1),{nam:[0,.12,0],sag:[0,0,0],sol:null,el:1,boy:.2}},c4(n){for(let t of[-.045,0,.045])n.kutu(t,0,0,.042,.045,.2,"#c9b48a","plastik");for(let t of[-.06,.06])n.kutu(0,0,t,.142,.05,.022,"#2b2d2f","kumas");n.kutu(0,.032,0,.095,.02,.11,Re,"plastik").kutu(0,.044,-.03,.07,.006,.03,"#16301c","cam").kutu(.034,.045,.042,.012,.008,.012,"#d83a2a","plastik");for(let t=0;t<9;t++)n.kutu(-.026+t%3*.018,.044,.002+Math.floor(t/3)*.016,.012,.006,.011,Ve,"plastik");return n.uzuv([.05,.02,-.08],[.02,.04,-.05],.003,.003,"#b8392c","plastik",5).uzuv([-.05,.02,-.08],[-.02,.04,-.05],.003,.003,"#2f6a9c","plastik",5),{nam:[0,0,0],sag:[.06,-.02,.04],sol:[-.06,-.02,.04],c4:1,boy:.2}}},uu=new Map;function pi(n){if(!uu.has(n)){let t=new vs,e=(lp[n]||lp.bicak)(t);uu.set(n,{geo:t.geo(),...e})}return uu.get(n)}var du=null;function hp(){if(du)return du;let n=e=>{let i=new vs,s=e?1:-1,r="#3a3b38",a="#4c4d48";i.kutu(s*.012,-.002,.018,.036,.082,.062,r,"kumas",.12,0,0,.3).kutu(s*.03,.004,.016,.01,.055,.045,a,"plastik",.12,0,0,.3);for(let o=0;o<3;o++){let l=.012-o*.0215;i.uzuv([s*.026,l,-.008],[s*.012,l-.001,-.032],.0105,.01,r,"kumas",7).uzuv([s*.012,l-.001,-.032],[-s*.016,l-.002,-.029],.01,.0095,r,"kumas",7).uzuv([-s*.016,l-.002,-.029],[-s*.021,l-.002,-.008],.0095,.0085,a,"kumas",7)}return i.uzuv([s*.024,.034,-.006],[s*.02,.036,-.044],.0105,.0098,r,"kumas",7).uzuv([s*.02,.036,-.044],[s*.008,.034,-.062],.0098,.0085,a,"kumas",7),i.uzuv([s*.002,.036,.034],[-s*.02,.044,.012],.0125,.0112,r,"kumas",7).uzuv([-s*.02,.044,.012],[-s*.021,.043,-.016],.0112,.0095,a,"kumas",7),i.geo()},t=(()=>{let e=new vs,i="#3a3b38",s="#4c4d48";e.kutu(-.004,-.016,.004,.06,.03,.09,i,"kumas",0,0,.1,.35).kutu(-.004,-.029,.004,.045,.008,.06,s,"plastik",0,0,.1,.35);for(let r=0;r<4;r++){let a=.03-r*.0215;e.uzuv([.02,-.012,a],[.036,.006,a-.003],.0108,.0102,i,"kumas",7).uzuv([.036,.006,a-.003],[.026,.026,a-.004],.0102,.0088,s,"kumas",7)}return e.uzuv([-.026,-.012,.034],[-.038,.008,.012],.0128,.0115,i,"kumas",7).uzuv([-.038,.008,.012],[-.032,.026,-.012],.0115,.0095,s,"kumas",7),e.geo()})();return du={sag:n(!0),sol:n(!1),alt:t}}var fu=new Map;function nh(n){if(!fu.has(n)){let t=new vs,e=cp[n];t.uzuv([0,0,0],[0,.3,0],.036,.056,e.gomlek,"kumas",12).ekle(new Ae(.0385,.0385,.034,12),"#2c2d2b","kumas",t.mat(0,.012,0)).ekle(new Ae(.041,.04,.012,12),e.serit,"kumas",t.mat(0,.06,0)),fu.set(n,t.geo())}return fu.get(n)}var cp={A:{gomlek:"#8c6a42",pantolon:"#5b5038",yelek:"#6f4a2a",bas:"#3d3a2c",ten:"#b98a66",bot:"#4a3626",serit:"#e8742c",gog:"#3a2f22"},S:{gomlek:"#4d6b8c",pantolon:"#454f5a",yelek:"#2f4256",bas:"#41566c",ten:"#c49a78",bot:"#23262a",serit:"#4a9fd8",gog:"#1c2126"}},pu=new Map;function up(n){if(pu.has(n))return pu.get(n);let t=new vs,e=cp[n],i=n==="A";t.kemik(0).kutu(0,0,0,.33,.19,.215,e.pantolon,"kumas",0,0,0,.35).kutu(0,.085,0,.345,.05,.235,e.bot,"kumas",0,0,0,.25).kutu(0,.085,-.118,.05,.036,.012,"#8d9297","metal").kutu(.17,.02,.01,.06,.11,.1,e.gog,"plastik").kutu(-.17,.04,-.03,.05,.09,.09,e.yelek,"kumas"),t.kemik(1).kutu(0,.1,0,.345,.3,.215,e.gomlek,"kumas",0,0,0,.4).kutu(0,.33,.005,.4,.25,.225,e.gomlek,"kumas",0,0,0,.42).top(.185,.4,.005,.075,.07,.08,e.gomlek,"kumas").top(-.185,.4,.005,.075,.07,.08,e.gomlek,"kumas"),t.kutu(0,.275,-.012,.345,.32,.262,e.yelek,"kumas",0,0,0,.22).kutu(.11,.43,0,.06,.05,.25,e.yelek,"kumas").kutu(-.11,.43,0,.06,.05,.25,e.yelek,"kumas");for(let r of[-.105,0,.105])t.kutu(r,.17,-.152,.085,.12,.045,e.gog,"kumas",0,0,0,.2).kutu(r,.222,-.156,.087,.03,.05,e.yelek,"kumas");if(t.kutu(.09,.345,-.15,.09,.07,.03,e.gog,"kumas").kutu(-.1,.36,-.15,.05,.11,.035,"#1e2022","plastik").uzuv([-.1,.41,-.15],[-.115,.53,-.13],.004,.003,"#1e2022","plastik",5).kutu(0,.3,.15,.24,.26,.06,e.gog,"kumas",0,0,0,.25).kutu(0,.385,-.147,.1,.03,.014,e.serit,"kumas").kutu(0,.4,.184,.15,.035,.01,e.serit,"kumas"),t.uzuv([0,.42,.005],[0,.53,-.005],.062,.056,i?e.bas:e.ten,i?"kumas":"plastik",10),t.kemik(2).top(0,0,0,.094,.122,.108,e.ten,"plastik",0,0,0,16),i){let r="#6b5636",a="#8a3a2a";t.top(0,.032,.006,.1,.102,.114,e.bas,"kumas",-.12,0,0,16).kutu(0,.02,0,.198,.036,.222,"#2e2b20","kumas",-.1,0,0,.35).kutu(0,.03,.118,.05,.03,.012,e.serit,"kumas"),t.top(0,-.054,-.006,.1,.074,.114,r,"kumas",.1,0,0,14).kutu(0,-.078,-.092,.1,.07,.045,r,"kumas",.3,0,0,.4).kutu(0,-.136,.008,.2,.075,.205,r,"kumas",0,0,0,.42).kutu(0,-.045,-.108,.118,.012,.022,a,"kumas",.1).kutu(0,-.082,-.114,.1,.01,.02,a,"kumas",.3).kutu(0,-.13,.01,.206,.014,.211,a,"kumas",0,0,0,.3).uzuv([.06,-.13,.1],[.1,-.3,.15],.03,.018,r,"kumas",7);for(let o of[-.036,.036])t.top(o,0,-.097,.017,.0095,.011,"#e6e0d4","plastik",0,0,0,8).top(o,0,-.106,.0072,.0085,.005,"#2a1c12","cam",0,0,0,6)}else t.top(0,.04,.008,.122,.108,.136,e.bas,"plastik",0,0,0,18).kutu(0,.038,-.115,.16,.022,.05,e.bas,"plastik",.25).kutu(0,.012,.125,.2,.07,.04,e.bas,"plastik",0,0,0,.4).kutu(.118,-.012,.01,.03,.075,.075,e.gog,"plastik",0,0,0,.35).kutu(-.118,-.012,.01,.03,.075,.075,e.gog,"plastik",0,0,0,.35).kutu(0,.008,-.1,.165,.052,.045,"#20262c","plastik",0,0,0,.4).kutu(0,.008,-.12,.145,.036,.016,"#4a7f9c","cam",0,0,0,.4).kutu(0,-.066,-.075,.13,.075,.08,e.gog,"kumas",.1,0,0,.4).kutu(0,.1,-.1,.045,.04,.03,"#2a3036","metal").kutu(0,.098,.132,.1,.03,.01,e.serit,"kumas");for(let[r,a]of[[3,4],[5,6]])t.kemik(r).uzuv([0,0,0],[0,.27,0],.062,.05,e.gomlek,"kumas",10).ekle(new Ae(.061,.064,.05,12),e.serit,"kumas",t.mat(0,.1,0)),t.kemik(a).uzuv([0,0,0],[0,.215,0],.05,.037,e.gomlek,"kumas",10).kutu(0,.02,.03,.07,.08,.04,e.gog,"plastik",0,0,0,.4).kutu(0,.262,0,.052,.092,.07,"#3a3b38","kumas",0,0,0,.4).ekle(new Ae(.043,.043,.03,10),"#2c2d2b","kumas",t.mat(0,.205,0));for(let[r,a,o,l]of[[7,8,9,1],[10,11,12,-1]])t.kemik(r).uzuv([0,0,0],[0,.42,0],.104,.076,e.pantolon,"kumas",11).kutu(l*.085,.2,0,.045,.13,.12,e.pantolon,"kumas",0,0,0,.3),t.kemik(a).uzuv([0,0,0],[0,.38,0],.075,.055,e.pantolon,"kumas",10).kutu(0,.01,-.052,.1,.13,.045,i?e.pantolon:"#22272c",i?"kumas":"plastik",0,0,0,.4).uzuv([0,.24,.002],[0,.41,.002],.064,.06,e.bot,"kumas",10),t.kemik(o).kutu(0,-.045,-.045,.1,.085,.27,e.bot,"kumas",0,0,0,.35).kutu(0,-.085,-.045,.106,.022,.28,"#17181a","plastik",0,0,0,.3);t.kemik(13).kutu(0,.2,.24,.26,.3,.12,"#3a3c34","kumas",0,0,0,.3).kutu(0,.25,.31,.16,.12,.05,"#4a4c42","kumas",0,0,0,.3).kutu(.06,.33,.305,.02,.02,.012,"#d83a2a","plastik");let s=t.geo();return pu.set(n,s),s}var Ke=(n=0,t=0,e=0)=>new z(n,t,e),zi=(n,t,e)=>n+(t-n)*e,yr=(n,t=0,e=1)=>Math.min(e,Math.max(t,n)),mu=n=>n*n*(3-2*n),bs=new oe,sh=new oe,En=new Be,Kn=Ke(1,1,1),hv=Ke(0,1,0),Ms=new _i,li=Ke(),oh=Ke(),xr=Ke(),ah=Ke();function dp(n,t,e,i,s,r){li.subVectors(t,n);let a=li.length(),o=(e+i)*.999;a>o&&(li.multiplyScalar(o/a),t.addVectors(n,li),a=o),li.normalize();let l=yr((e*e+a*a-i*i)/(2*e*a),-1,1),h=Math.sqrt(1-l*l);return oh.copy(s).addScaledVector(li,-s.dot(li)).normalize(),r.copy(n).addScaledVector(li,e*l).addScaledVector(oh,e*h)}function rh(n,t,e,i){xr.subVectors(e,t).normalize(),i?(ah.crossVectors(i,xr).normalize(),oh.crossVectors(ah,xr).normalize(),bs.makeBasis(ah,xr,oh),bs.setPosition(t),n.copy(bs)):(En.setFromUnitVectors(hv,xr),n.compose(t,En,Kn))}var _r=class{constructor(t,e){this.sahne=t,this.kok=new ri,this.kok.matrixAutoUpdate=!1,this.faz=Math.random(),this.tk=null,this.takim(e),this.sm=wn(3),this.sil=new ve(pi("bicak").geo,this.sm),this.sil.frustumCulled=!1,this.sil.matrixAutoUpdate=!1,this.silId="bicak",this.kok.add(this.sil),t.add(this.kok),this.vx=this.vz=0,this.cuk=0,this.yon=0,this.hava=0,this.ol=0,this.tep=0,this.dol=0,this.namlu=Ke(),this.gor=!0,this.isT=0,this.zx=0,this.sil2=0}takim(t){t!==this.tk&&(this.tk=t,this.mesh&&this.kok.remove(this.mesh),this.mal||=wn(14),this.mesh=new ve(up(t),this.mal),this.mesh.frustumCulled=!1,this.mesh.matrixAutoUpdate=!1,this.kok.add(this.mesh))}silah(t){t===this.silId||!Xt[t]||(this.silId=t,this.sil.geometry=pi(t).geo,this.cekT=.3)}guncelle(t,e,i,s){let r=this.mal.uniforms.uK.value,a=pi(this.silId),o=1-Math.exp(-e*10);this.vx+=(t.vx-this.vx)*o,this.vz+=(t.vz-this.vz)*o,this.cuk+=((t.cuk?1:0)-this.cuk)*(1-Math.exp(-e*13)),this.hava+=((t.yer?0:1)-this.hava)*(1-Math.exp(-e*12)),this.tep=Math.max(0,this.tep-e*9),this.cekT=Math.max(0,(this.cekT||0)-e);let l=!t.canli;this.ol=l?Math.min(1,this.ol+e*1.9):0;let h=l?zi(this.cuk,.5,mu(this.ol)):this.cuk,u=mu(yr(this.ol*1.15)),f=Math.sin(t.yaw),c=Math.cos(t.yaw),d=this.vx*c-this.vz*f,p=this.vx*f+this.vz*c,x=l?0:Math.hypot(d,p),m=x<.15?0:1.15+x*.17;this.faz=(this.faz+e*m)%1;let g=yr(x/1.2),_=Math.min(.78,x*.5/Math.max(.6,m)*.62),b=x>.1?d/x:0,v=x>.1?p/x:-1,A=x>.4?Math.atan2(-b,-v):0;A>1.6&&(A-=Math.PI),A<-1.6&&(A+=Math.PI),this.yon+=(yr(A,-.8,.8)*g-this.yon)*o;let M=zi(.955,.53,h)-Math.abs(Math.sin(this.faz*2*Math.PI))*.035*g-this.hava*.02-u*.1,y=zi(.05,.34,h)+Math.min(.16,x*.022)*(v<.2?1:-.4)+(l?0:-t.pitch*.16);r[0].compose(li.set(0,M,.015+h*.05),En.setFromEuler(Ms.set(-y*.35,this.yon*.75,0,"YXZ")),Kn);let T=a.tab||a.el||a.c4,I=T?-.06:-.42;r[1].compose(li.set(0,M+.07,.01+h*.05),En.setFromEuler(Ms.set(-y,I*(1-u)+this.yon*.25,0,"YXZ")),Kn),r[13].copy(r[1]),(!t.c4||l)&&r[13].makeScale(0,0,0);let k=zi(1.66,1.19,h)-Math.abs(Math.sin(this.faz*2*Math.PI))*.012*g,D=zi(-.05,-.14,h);l?(li.set(0,.6,-.01).applyMatrix4(r[1]),r[2].compose(li,En.setFromEuler(Ms.set(.3*u,.4*u,.25*u,"YXZ")),Kn)):r[2].compose(li.set(0,k,D),En.setFromEuler(Ms.set(t.pitch*.8,0,0,"YXZ")),Kn);let U=this.sil.matrix,L=this.tep*.035,N=this.cekT/.3,V,B;a.c4?(V=[0,k-.42,-.1],B=[0,0,-.26]):a.el||this.silId==="bicak"?(V=[.2,k-.26,-.02],B=[0,this.at?.25:0,-.36]):a.tab?(V=[.035,k-.14,0],B=[0,.02,-.49+L]):(V=[.115,k-.185,-.03],B=[-.03,.035,-.31+L]),bs.compose(li.set(...V),En.setFromEuler(Ms.set((l?-.9*u:t.pitch)+this.tep*.05-N*.8-(this.dol?.25:0),a.tab||a.el?0:.05,this.dol?.35:0,"YXZ")),Kn),sh.makeTranslation(...B),U.multiplyMatrices(bs,sh),this.silId==="bicak"&&U.multiply(sh.makeRotationX(.6)),this.sil.visible=!l,this.at=Math.max(0,(this.at||0)-e*3),this.dol=t.dol?this.dol+e:0;let C=this.sm.uniforms.uK.value;if(this.dol&&!a.tekTek){let it=this.dol%2.4,at=it>.5&&it<1.2?-.3:0;C[1].makeTranslation(0,at,0)}else C[1].identity();let W=ah.clone().set(...a.sag||[0,0,0]),H=Ke(...a.sol||[-.3,-.1,.1]);if(l)W.set(.42*u+.1,M+.25,-.25+.3*u),H.set(-.45*u-.1,M+.3,-.2+.25*u);else if(W.applyMatrix4(U),a.sol){if(this.dol){let it=this.dol%1.6/1.6,at=Math.sin(it*Math.PI);H.x-=.06*at,H.y-=.2*at,H.z+=.16*at}H.applyMatrix4(U)}else H.set(-.24,k-.55,-.2);for(let[it,at,Rt,K,ut]of[[3,4,.185,W,Ke(.75,-1,.25)],[5,6,-.185,H,Ke(-.7,-1,.15)]]){let St=Ke(Rt,.4,.005).applyMatrix4(r[1]),Lt=dp(St,K,.27,.262,ut,Ke());rh(r[it],St,Lt),xr.subVectors(K,Lt),rh(r[at],Lt,K,Ke(0,0,1))}for(let[it,at,Rt,K,ut]of[[7,8,9,1,0],[10,11,12,-1,.5]]){let St=Ke(K*.095,-.05,0).applyMatrix4(r[0]),Lt=(this.faz+ut)%1,mt,Ut=0,xe=0;if(Lt<.5)mt=zi(.5,-.5,Lt*2);else{let ot=(Lt-.5)*2;mt=zi(-.5,.5,mu(ot)),Ut=Math.sin(ot*Math.PI)*zi(.2,.09,h)*yr(x/3.2),xe=-Math.sin(ot*Math.PI)*.55*yr(x/4)}let Ft=1-g,Vt=Ke(K*zi(.115,.13,h)+b*_*mt*g,.098+Ut*g,v*_*mt*g+(K>0?zi(.13,.24,h):zi(-.12,-.16,h))*Ft+h*.06);this.hava>.02&&(Vt.y+=this.hava*(K>0?.24:.13),Vt.z+=this.hava*(K>0?.16:-.1),xe-=this.hava*.4),l&&(Vt.y=zi(Vt.y,.1,u),Vt.z+=u*(K>0?-.05:.1),Vt.x+=K*u*.08);let ne=this.yon*.8+K*-.12*Ft,tt=Ke(-Math.sin(ne),.1,-Math.cos(ne)),ct=dp(St,Vt,.42,.41,tt,Ke());rh(r[it],St,ct,Ke(-tt.x,0,-tt.z)),rh(r[at],ct,Vt,Ke(-tt.x,0,-tt.z)),r[Rt].compose(Vt,En.setFromEuler(Ms.set(xe,ne,0,"YXZ")),Kn)}let Z=this.kok.matrix;if(Z.compose(li.set(t.x,t.y,t.z),En.setFromEuler(Ms.set(0,t.yaw,0)),Kn),l){let it=(t.olYon||0)-t.yaw,at=Math.cos(it),Rt=-Math.sin(it);bs.makeRotationAxis(li.set(at,0,Rt),u*1.5+Math.sin(u*Math.PI)*.05),Z.multiply(sh.makeTranslation(0,u*.11,0)).multiply(bs)}if(this.kok.matrixWorldNeedsUpdate=!0,this.kok.visible=this.gor,this.namlu.set(...a.nam).applyMatrix4(U).applyMatrix4(Z),this.isT-=e,this.isT<=0||this.ilk===void 0){this.isT=s?.12:.05;let it=this.ilk===void 0?1:.35;this.ilk=1,An(this.mal,i,t.x,t.y+1.1,t.z,it),An(this.sm,i,t.x,t.y+1.1,t.z,it)}}ates(){this.tep=1}vurulma(){this.sil2=1}yoket(){this.sahne.remove(this.kok),this.mal.dispose(),this.sm.dispose()}};var $e=(n,t)=>{if(n<=t[0][0])return t[0][1];for(let e=1;e<t.length;e++)if(n<=t[e][0]){let i=t[e-1],s=t[e],r=(n-i[0])/(s[0]-i[0]||1);return i[1]+(s[1]-i[1])*r*r*(3-2*r)}return t[t.length-1][1]},gu=new z,cv=new z,uv=new z(0,1,0),bS=new z(1,1,1),lh=class{constructor(){this.sah=new Fn,this.kam=new je(50,16/9,.01,6),this.kok=new ri,this.sah.add(this.kok),this.mal=wn(3),this.sil=new ve(pi("bicak").geo,this.mal);let t=hp();this.em=wn(1);let e=i=>{let s=new ve(i,this.em);return s.frustumCulled=!1,s};this.eSag=e(t.sag),this.eSol=e(t.sol),this.eAlt=e(t.alt),this.kSag=e(nh("A")),this.kSol=e(nh("A")),this.sil.frustumCulled=!1,this.gun=new ri,this.gun.add(this.sil),this.kok.add(this.gun,this.eSag,this.eSol,this.eAlt,this.kSag,this.kSol),this.alev=new ve(new an(1,1),new Ks({color:16777215,transparent:!0,blending:la,depthWrite:!1,map:dv()})),this.alev.visible=!1,this.alev.frustumCulled=!1,this.sah.add(this.alev),this.alev2=this.alev.clone(),this.sah.add(this.alev2),this.id="bicak",this.an=null,this.t=0,this.kx=this.ky=0,this.tep=0,this.tepR=0,this.sal=0,this.sy=this.sp=0,this.al=0,this.boz=0,this.namlu=new z,this.kov=new z,this.dus=0,this.gorun=1,this.zumT=0}takim(t){this.kSag.geometry=this.kSol.geometry=nh(t==="S"?"S":"A")}sec(t,e){this.id=t;let i=pi(t);this.sil.geometry=i.geo,this.oyna("cek",(Xt[t].cek||.6)*(e?.6:1))}oyna(t,e,i){this.an={ad:t,sure:e,t:0,ek:i}}ates(t){this.tep=Math.min(1.6,this.tep+1),this.tepR=(Math.random()-.5)*2,this.al=t.sessiz?0:.045,this.sm=!!t.sessiz,this.surT=t.tur==="nisanci"||t.tur==="pompali"?0:.06,(t.tur==="nisanci"||t.tur==="pompali")&&this.oyna(t.tur==="pompali"?"pompa":"surgu",60/t.rpm*.82)}guncelle(t,e){let i=Xt[this.id],s=pi(this.id),r=Math.PI/180;this.t+=t,this.tep*=Math.exp(-t*11),e.yer&&(this.sal+=t*(6.2+e.hiz*5.2)*(e.hiz>.05?1:0)),this.boz+=((e.yer?e.hiz:0)-this.boz)*Math.min(1,t*9);let a=B=>Math.max(-.05,Math.min(.05,B));this.kx+=(a(-e.dx*.9)-this.kx)*Math.min(1,t*10),this.ky+=(a(e.dy*.9)-this.ky)*Math.min(1,t*10),this.dus=this.dus*Math.exp(-t*7)+(e.inis||0)*.004;let o=.115,l=-.128,h=-.285,u=.012,f=.035,c=0;s.tab&&(o=.075,l=-.105,h=-.34,f=.03),s.el&&(o=.15,l=-.12,h=-.3),this.id==="bicak"&&(o=.16,l=-.13,h=-.28,u=.35,f=.5,c=-.25),s.c4&&(o=.02,l=-.15,h=-.33,u=.35),this.id==="kirkayak"&&(o=.1,l=-.14,h=-.24),this.id==="ari"&&(h=-.28,l=-.12),i.tur==="nisanci"&&(l=-.15,h=-.31,o=.125);let d=this.boz,p=Math.sin(this.sal),x=Math.sin(this.sal*2);o+=p*.0085*d+this.kx*.35+Math.sin(this.t*.9)*.0012,l+=-Math.abs(x)*.006*d+this.ky*.3-this.dus+Math.sin(this.t*1.7)*.0014-e.cuk*.006,h+=e.cuk*.012,f+=this.kx*1.1,u+=this.ky*1+(e.yer?0:-.03),c+=-this.kx*1.4+p*.012*d;let m=i.tur==="nisanci"||i.tur==="pompali"?1.9:s.tab?1.35:1;h+=this.tep*.019*m,u+=this.tep*.026*m,f+=this.tep*this.tepR*.006,c+=this.tep*this.tepR*.012,l+=this.tep*.0015*m;let g=this.mal.uniforms.uK.value;g[1].identity(),g[2].identity();let _=null,b=null,v=1,A=1,M=1;this.surT>0&&(this.surT-=t,s.pompa||g[2].makeTranslation(0,0,Math.min(1,this.surT/.045)*(s.tab?.028:.03))),s.tab&&e.bos&&this.an?.ad!=="dol"&&g[2].makeTranslation(0,0,.028);let y=this.an;if(y){y.t+=t;let B=Math.min(1,y.t/y.sure);if(y.t>=y.sure&&y.ad!=="pim")this.an=null;else if(y.ad==="cek"){let C=1-$e(B,[[0,0],[.75,1]]);l-=C*.2,u-=C*.75,c+=C*.35,!s.tab&&!s.el&&B>.45&&i.tur!=="nisanci"&&g[2].makeTranslation(0,0,$e(B,[[.45,0],[.62,.04],[.8,0]]))}else if(y.ad==="dol"){let C=s.tab,W=$e(B,[[0,0],[.14,1],[.72,1],[.95,0]]);c+=W*(C?.35:-.38),u+=W*(C?.28:.16),l+=W*(C?.03:-.005),o-=W*(C?.02:.015),f+=W*(C?.2:.12);let H=$e(B,[[.16,0],[.34,1],[.44,1],[.62,0]]),Z=C?.15:.24;g[1].makeTranslation(0,-H*Z,H*.03),B>.34&&B<.44&&g[1].makeTranslation(0,-1,0);let it=C?[-.012,-.1,.05]:this.id==="kirkayak"?[-.02,.04,.05]:[-.012,-.14,-.075],at=$e(B,[[0,0],[.14,1],[.64,1],[.76,0]]),Rt=s.sol||[-.05,-.05,0];if(b=[Rt[0]+(it[0]-Rt[0])*at,Rt[1]+(it[1]-Rt[1])*at-H*Z*(C?1:.95),Rt[2]+(it[2]-Rt[2])*at+H*.03],!C&&B>.74&&B<.97){let K=$e(B,[[.74,0],[.8,1],[.92,1],[.97,0]]),ut=$e(B,[[.8,0],[.86,1],[.9,0]]),St=[.03,.01,-.02+ut*.05];b=[Rt[0]+(St[0]-Rt[0])*K,Rt[1]+(St[1]-Rt[1])*K+.02*K,Rt[2]+(St[2]-Rt[2])*K],g[2].makeTranslation(0,0,ut*.05)}C&&g[2].makeTranslation(0,0,$e(B,[[0,.028],[.78,.028],[.84,0]])*(y.ek?1:0))}else if(y.ad==="fisek"){let C=Math.min(1,$e(B,[[0,.75],[.4,1],[1,.75]]));c+=.45,u+=.22,o-=.02;let W=$e(B,[[0,0],[.35,1],[.55,1],[1,0]]);b=[-.01*C,-.16+W*.115,.02+W*-.03]}else if(y.ad==="pompa"){let C=$e(B,[[.22,0],[.5,1],[.62,1],[.9,0]]);g[2].makeTranslation(0,0,C*.085),u+=C*.05,c+=C*.06;let W=s.sol;b=[W[0],W[1],W[2]+C*.085]}else if(y.ad==="surgu"){let C=$e(B,[[.12,0],[.26,1],[.8,1],[.95,0]]),W=$e(B,[[.34,0],[.5,1],[.58,1],[.72,0]]);c+=C*-.32,u+=C*.1,o-=C*.012,l+=C*.012,g[2].makeRotationZ(0),g[2].makeTranslation(0,0,W*.062),_=[.05*C+s.sag[0]*(1-C),.01*C+s.sag[1]*(1-C),(.075+W*.062)*C+s.sag[2]*(1-C)]}else if(y.ad==="kes"){let C=$e(B,[[0,0],[.22,1],[.5,.8],[1,0]]),W=y.ek;if(W===2)h-=C*.22,o-=C*.09,u-=C*.25,f-=C*.35,l+=C*.05;else{let H=W?-1:1;o-=C*.22*H-(W?.05:0)*C,l+=C*(.07-.05*B),h-=C*.11,f+=C*1.1*H,c+=C*.9*H,u-=C*.3}}else if(y.ad==="pim"){let C=$e(Math.min(1,y.t/.28),[[0,0],[1,1]]);l+=C*.055,o+=C*.015,h+=C*.05,u+=C*.35,y.t=Math.min(y.t,.3),b=C<1?[-.03-C*.06,.05+C*.02,-.01]:null,v=C<1?1:0}else if(y.ad==="at"){let C=$e(B,[[0,0],[.3,1],[1,1]]);h-=C*.26,l+=(1-C)*.05+Math.sin(C*3.1)*.1-(B>.4?(B-.4)*.5:0),u-=C*.9,M=B<.22?1:0}else if(y.ad==="bak"){let C=$e(B,[[0,0],[.2,1],[.8,1],[1,0]]),W=$e(B,[[.2,0],[.5,1],[.8,0]]);f+=C*(.7-W*1.6),c+=C*(.35-W*.75),u+=C*.15,o-=C*.05,l+=C*.035,h-=C*.03}else if(y.ad==="kur"){let C=$e(Math.min(1,y.t/.3),[[0,0],[1,1]]);l-=C*.05,h-=C*.03,u+=C*.35;let W=y.t*3.2%1;_=[.012+Math.sin(Math.floor(y.t*3.2)*2.4)*.02,.07+Math.sin(W*Math.PI)*.012,.02+Math.cos(Math.floor(y.t*3.2)*1.7)*.02]}}this.gun.position.set(o,l,h),this.gun.rotation.set(u,f,c,"YXZ"),this.gun.updateMatrix(),this.sil.visible=!!M;let T=this.gun.matrix,I=(B,C,W,H,Z)=>{gu.set(...Z),cv.copy(H),B.position.copy(H).addScaledVector(gu.sub(H).normalize(),.035),B.quaternion.setFromUnitVectors(uv,gu)},k=_||s.sag,D=b||s.sol;this.eSag.visible=this.kSag.visible=!!A;let U=new z(...k).applyMatrix4(T);this.eSag.position.copy(U),this.eSag.quaternion.setFromRotationMatrix(T),(s.el||this.id==="bicak")&&this.eSag.rotateX(this.id==="bicak"?-1.45:-.2),_&&y?.ad==="kur"&&this.eSag.rotateX(-1.2),s.c4&&y?.ad!=="kur"&&this.eSag.rotateZ(-.9),I(this.kSag,this.eSag,1,U,[.3,-.46,.16]);let L=!s.tab&&!s.el&&!s.c4&&this.id!=="kirkayak"&&this.id!=="ari";if(this.eAlt.visible=!!D&&L&&!!v,this.eSol.visible=!!D&&!L&&!!v,this.kSol.visible=!!D&&!!v,D){let B=new z(...D).applyMatrix4(T),C=L?this.eAlt:this.eSol;C.position.copy(B),C.quaternion.setFromRotationMatrix(T),s.tab&&C.rotateY(-.35),I(this.kSol,C,-1,B,[-.2,-.46,.1])}let N=e.zum?0:1;this.kok.visible=!!N&&this.gorun>0,this.namlu.set(...s.nam).applyMatrix4(T),this.kov.set(.03,.02,-.03).applyMatrix4(T),this.al-=t;let V=this.al>0&&this.kok.visible;if(this.alev.visible=this.alev2.visible=V,V){let B=(i.tur==="pompali"?.3:s.tab?.15:.2)*(.8+Math.random()*.5);this.alev.position.copy(this.namlu),this.alev.scale.setScalar(B),this.alev.rotation.z=Math.random()*6.28,this.alev.lookAt(0,0,0),this.alev.rotateZ(Math.random()*6.28),this.alev2.position.copy(this.namlu).multiplyScalar(1.03),this.alev2.scale.setScalar(B*.55),this.alev2.lookAt(0,0,0),this.alev2.rotateZ(Math.random()*6.28)}this.isT=(this.isT||0)-t,this.isT<=0&&(this.isT=.05,An(this.mal,e.harita,e.x,e.y,e.z,this.isB?.3:1),An(this.em,e.harita,e.x,e.y,e.z,this.isB?.3:1),this.isB=1)}},Ra;function dv(){if(Ra)return Ra;let n=128,t=document.createElement("canvas");t.width=t.height=n;let e=t.getContext("2d");e.translate(64,64);for(let s=0;s<9;s++){let r=s/9*6.283+Math.sin(s*7)*.3,a=34+s*37%26,o=e.createLinearGradient(0,0,Math.cos(r)*a,Math.sin(r)*a);o.addColorStop(0,"rgba(255,236,170,.95)"),o.addColorStop(.5,"rgba(255,170,60,.5)"),o.addColorStop(1,"rgba(255,90,10,0)"),e.fillStyle=o,e.beginPath(),e.moveTo(Math.cos(r+1.5)*9,Math.sin(r+1.5)*9),e.lineTo(Math.cos(r)*a,Math.sin(r)*a),e.lineTo(Math.cos(r-1.5)*9,Math.sin(r-1.5)*9),e.fill()}let i=e.createRadialGradient(0,0,0,0,0,40);return i.addColorStop(0,"rgba(255,255,240,1)"),i.addColorStop(.25,"rgba(255,220,130,.8)"),i.addColorStop(1,"rgba(255,120,20,0)"),e.fillStyle=i,e.fillRect(-64,-64,128,128),Ra=new us(t),Ra.colorSpace=We,Ra}var Et=(n=1,t)=>t===void 0?Math.random()*n:n+Math.random()*(t-n),fp=new z,pp=new z,mp=new Be,gp=new oe,RS=new z(1,1,1),CS=new z(0,1,0);function fv(){let t=document.createElement("canvas");t.width=256*2,t.height=256*2;let e=t.getContext("2d"),i=11,s=()=>(i=i*16807%2147483647,i/2147483647);((l,h,u,f)=>{for(let c=0;c<60;c++){let d=s()*6.283,p=Math.sqrt(s())*74*u,x=(22+s()*34)*u,m=l+Math.cos(d)*p,g=h+Math.sin(d)*p,_=e.createRadialGradient(m,g,0,m,g,x),b=f(g-h);_.addColorStop(0,`rgba(${b},.30)`),_.addColorStop(1,`rgba(${b},0)`),e.fillStyle=_,e.fillRect(m-x,g-x,x*2,x*2)}})(128,128,1,l=>{let h=Math.round(228-l*.5+s()*24-12);return`${h},${h},${h}`});let a=e.createRadialGradient(384,128,0,384,128,110);a.addColorStop(0,"rgba(255,255,255,1)"),a.addColorStop(.12,"rgba(255,255,255,.9)"),a.addColorStop(.35,"rgba(255,255,255,.25)"),a.addColorStop(1,"rgba(255,255,255,0)"),e.fillStyle=a,e.fillRect(256,0,256,256);{let l=e.createImageData(256,256),h=Array.from({length:64},s),u=(f,c)=>{let d=Math.floor(f),p=Math.floor(c),x=f-d,m=c-p,g=(v,A)=>h[(d+v)*7+(p+A)*13&63],_=x*x*(3-2*x),b=m*m*(3-2*m);return(g(0,0)*(1-_)+g(1,0)*_)*(1-b)+(g(0,1)*(1-_)+g(1,1)*_)*b};for(let f=0;f<256;f++)for(let c=0;c<256;c++){let d=1-(f+8)/250,p=(c-128)/118;if(d<0||d>1)continue;let x=(u(d*3.2,3)-.5)*.9*d,m=.55+.45*Math.sin((p-x)*9+u(d*4,9)*5),g=Math.pow(1-d,.62)*(.3+.42*u(d*5+7,p*2+20))*(.72+.5*m*(1-d*.4)),_=Math.abs(p-x)/Math.max(.02,g),b=Math.max(0,1-_);b=b*b*(3-2*b)*Math.min(1,d*9)*(1-Math.pow(d,3));let v=(f*256+c)*4;l.data[v]=255,l.data[v+1]=Math.min(255,60+b*190),l.data[v+2]=Math.min(255,8+b*b*120),l.data[v+3]=Math.min(255,b*330)}e.putImageData(l,0,256)}e.fillStyle="#fff";for(let l=0;l<5;l++){let h=384+(s()-.5)*110,u=384+(s()-.5)*110,f=14+s()*26;e.beginPath();for(let c=0;c<6;c++){let d=c/6*6.283,p=f*(.6+s()*.6);e.lineTo(h+Math.cos(d)*p,u+Math.sin(d)*p)}e.fill()}let o=new us(t);return o.colorSpace=We,o.flipY=!1,o}var pv=`attribute vec3 yer;attribute vec4 bil;attribute vec4 renk;varying vec2 vU;varying vec4 vR;varying float vA;varying vec3 vP;
void main(){float t=mod(bil.z,4.),ek=floor(bil.z/4.);vec2 q=position.xy;float c=cos(bil.y),s=sin(bil.y);q=vec2(q.x*c-q.y*s,q.x*s+q.y*c)*bil.x;vU=(vec2(mod(t,2.),floor(t/2.))+vec2(position.x+.5,.5-position.y))*.5;vR=renk;vA=ek;vP=yer;vec4 m=viewMatrix*vec4(yer,1.);m.xy+=q;gl_Position=projectionMatrix*m;}`,mv=`varying vec2 vU;varying vec4 vR;varying float vA;varying vec3 vP;uniform sampler2D uD;${fr}
void main(){vec4 t=texture2D(uD,vU);float a=t.a*vR.a;if(a<.004)discard;vec3 c=t.rgb/max(t.a,.001)*vR.rgb;c=vA>.5?tonla(c*1.6):bitir(tonla(c+disik(vP,vec3(0.,1.,0.))*.35*vR.rgb),vP);gl_FragColor=vec4(c*a,vA>.5?0.:a);}`,Ca=900,hh=class{constructor(t,e,i){this.s=t,this.h=e,this.w=i,this.k=new ri,t.add(this.k),this.p=[],this.duman=new Map,this.ates=new Map,this.el=new Map,this.yer=new Map,this.sars=0,this.ic=0,this.son=new Float32Array(7);let s=new tr,r=new an(1,1);s.index=r.index,s.setAttribute("position",r.attributes.position),this.aY=new vi(new Float32Array(Ca*3),3),this.aB=new vi(new Float32Array(Ca*4),4),this.aR=new vi(new Float32Array(Ca*4),4);for(let[o,l]of[["yer",this.aY],["bil",this.aB],["renk",this.aR]])l.setUsage(Bc),s.setAttribute(o,l);this.pm=new ve(s,new Ge({vertexShader:pv,fragmentShader:mv,uniforms:{...ue,uD:{value:fv()}},transparent:!0,depthWrite:!1,blending:ha,blendSrc:sr,blendDst:ca})),this.pm.frustumCulled=!1,this.pm.renderOrder=5,this.k.add(this.pm);let a=new tr;a.index=r.index,a.setAttribute("position",r.attributes.position),this.tA=new vi(new Float32Array(144),3),this.tB=new vi(new Float32Array(192),4),a.setAttribute("a",this.tA),a.setAttribute("b",this.tB),this.iz=[],this.tm=new ve(a,new Ge({vertexShader:"attribute vec3 a;attribute vec4 b;varying float vA;varying vec2 vU;void main(){vec4 p=viewMatrix*vec4(a,1.),q=viewMatrix*vec4(b.xyz,1.);vec3 d=normalize(q.xyz-p.xyz),n=normalize(cross(d,p.xyz+q.xyz));vec3 r=mix(p.xyz,q.xyz,position.y+.5)+n*position.x*.028;vA=b.w;vU=position.xy;gl_Position=projectionMatrix*vec4(r,1.);}",fragmentShader:"varying float vA;varying vec2 vU;void main(){float k=(1.-abs(vU.x)*2.)*smoothstep(-.5,.4,vU.y);gl_FragColor=vec4(vec3(1.,.82,.5)*k*vA,0.);}",transparent:!0,depthWrite:!1,blending:ha,blendSrc:sr,blendDst:sr})),this.tm.frustumCulled=!1,this.tm.renderOrder=6,this.k.add(this.tm),this.dn=0,this.DN=200,ur("dekal",{sar:!1}).then(o=>{let l=this.h.dkAtlas,h=["iz_tas","iz_metal","iz_ahsap","yanik"],u=new an(1,1),f=this.dm=new Xr(u,new Ge({vertexShader:"attribute vec4 bolge;attribute float isi;varying vec2 vU;varying float vI;varying vec3 vP;void main(){vU=mix(bolge.xy,bolge.zw,uv);vI=isi;vec4 p=instanceMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}",fragmentShader:`varying vec2 vU;varying float vI;varying vec3 vP;uniform sampler2D uD;${fr}void main(){vec4 t=texture2D(uD,vU);if(t.a<.03)discard;gl_FragColor=vec4(bitir(tonla(t.rgb*vI),vP),t.a);}`,uniforms:{...ue,uD:{value:o}},transparent:!0,depthWrite:!1,polygonOffset:!0,polygonOffsetFactor:-4,polygonOffsetUnits:-4}),this.DN);this.dB=new vi(new Float32Array(this.DN*4),4),this.dI=new vi(new Float32Array(this.DN),1),u.setAttribute("bolge",this.dB),u.setAttribute("isi",this.dI),f.count=0,f.frustumCulled=!1,f.renderOrder=2,this.dA=h.map(c=>l[c]),this.k.add(f)}),this.kpl=document.createElement("div")}ek(t,e,i,s,r,a,o){this.p.length>=Ca-260&&this.p.shift(),this.p.push({x:t,y:e,z:i,vx:s,vy:r,vz:a,t:0,s:o.s||1,b0:o.b0??.1,b1:o.b1??o.b0??.1,r:o.r||[1,1,1],a:o.a??1,yer:o.g||0,sur:o.sur||0,tip:o.tip||0,ek:o.ek?1:0,d:Et(6.28),dv:o.dv?Et(-o.dv,o.dv):0,k:o.k||0,isik:o.isik})}parlak(t,e,i){this.h.sonda(t,e,i,this.son);let s=this.son,r=this.h.m.gun.renk;return[0,1,2].map(a=>s[a]*.7+s[3+a]*.3+s[6]*r[a]*.45+.03)}delik(t,e,i,s,r,a,o,l){if(!this.dm)return;let h=this.dn++%this.DN,u=qi[o],f=l?3:u==="ahsap"||u==="sandik"?2:bn[u]?.ses==="metal"?1:0,c=l||Et(.085,.12)*(f===0?1.25:1);mp.setFromUnitVectors(fp.set(0,0,1),pp.set(s,r,a)),gp.compose(fp.set(t+s*.004,e+r*.004,i+a*.004),mp,pp.set(c,c,c));let d=new oe().makeRotationZ(Et(6.28));this.dm.setMatrixAt(h,gp.multiply(d)),this.dB.setXYZW(h,...this.dA[f]);let p=this.parlak(t+s*.3,e+r*.3,i+a*.3);this.dI.setX(h,(p[0]+p[1]+p[2])/3),this.dm.count=Math.min(this.DN,this.dn),this.dm.instanceMatrix.needsUpdate=this.dB.needsUpdate=this.dI.needsUpdate=!0}carpma(t,e,i,s,r,a,o,l){let h=qi[o];if(!h)return;let u=bn[h],f=this.parlak(t+s*.3,e+r*.3,i+a*.3),c=u.c.map((p,x)=>(p/255)**2*f[x]*1.15),d=u.ses==="metal";h!=="kumas"&&h!=="isik"&&this.delik(t,e,i,s,r,a,o);for(let p=0;p<(l?2:4);p++)this.ek(t+s*.03,e+r*.03,i+a*.03,s*Et(.4,1.6)+Et(-.4,.4),r*Et(.4,1.6)+Et(-.1,.7),a*Et(.4,1.6)+Et(-.4,.4),{s:Et(.35,.75),b0:.06,b1:Et(.3,.55),r:c,a:d?.25:.55,sur:2.5,tip:0,dv:1});for(let p=0;p<(d?7:5);p++)this.ek(t+s*.02,e+r*.02,i+a*.02,s*Et(1,4)+Et(-1.8,1.8),r*Et(1,4)+Et(0,2.4),a*Et(1,4)+Et(-1.8,1.8),d?{s:Et(.15,.35),b0:.035,b1:.01,r:[4,2.6,1],tip:1,ek:1,g:9}:{s:Et(.35,.6),b0:Et(.02,.05),b1:.02,r:c,tip:3,g:12,dv:8})}kan(t,e,i,s,r,a,o){let l=this.parlak(t,e,i),h=(l[0]+l[1]+l[2])/3;for(let u=0;u<(o?9:6);u++)this.ek(t,e,i,s*Et(-.4,1.6)+Et(-.6,.6),r+Et(-.2,.8),a*Et(-.4,1.6)+Et(-.6,.6),{s:Et(.18,.42),b0:.05,b1:Et(.14,.3),r:[.3*h,.035*h,.03*h],a:.6,sur:3,g:2.5,tip:0,dv:2})}izm(t,e,i,s,r,a,o=1){let l=Math.hypot(s-t,r-e,a-i);l<2.5||(this.iz.length>46&&this.iz.shift(),this.iz.push({ax:t,ay:e,az:i,dx:(s-t)/l,dy:(r-e)/l,dz:(a-i)/l,L:l,u:0,g:o}))}namlu(t,e,i,s,r){let a=s.sessiz?.25:1;s.sessiz||(this.ek(t,e,i,0,0,0,{s:.05,b0:Et(.4,.6),b1:.3,r:[5,3.2,1.2],tip:1,ek:1}),Sa(t,e,i,6,2.6,1.7,.7,.06)),this.ek(t,e,i,r[0]*.8,.3,r[2]*.8,{s:.5,b0:.08,b1:.4,r:[.5,.5,.5],a:.12*a,sur:2,tip:0})}kovan(t,e,i,s,r){this.ek(t,e,i,s*Et(1.4,2.2)+Et(-.3,.3),Et(1.4,2.2),r*Et(1.4,2.2)+Et(-.3,.3),{s:.55,b0:.022,b1:.022,r:[1.1,.75,.25],tip:3,g:14,dv:18})}patla(t,e,i,s=1){let r=this.parlak(t,e+.5,i),a=(r[0]+r[1]+r[2])/3;Sa(t,e+.6,i,13*s,9,5.5,2.2,.28*s),this.ek(t,e+.4,i,0,0,0,{s:.12,b0:3.4*s,b1:4.6*s,r:[6,4,2],tip:1,ek:1});let o=s>1?34:16;for(let h=0;h<o;h++){let u=Et(6.28),f=Et(.1,1.3),c=Et(1,5)*s;this.ek(t,e+.3,i,Math.cos(u)*Math.cos(f)*c,Math.sin(f)*c,Math.sin(u)*Math.cos(f)*c,{s:Et(.22,.5)*Math.sqrt(s),b0:.5*s,b1:Et(1.4,2.2)*s,r:[1.9,1.05,.5],a:.8,tip:2,ek:1,sur:4,dv:2})}for(let h=0;h<o*1.3;h++){let u=Et(6.28),f=Et(0,1.2),c=Et(.6,3.4)*s,d=Et(.12,.3)*a+.01;this.ek(t,e+.3,i,Math.cos(u)*Math.cos(f)*c,Math.sin(f)*c*.8+.4,Math.sin(u)*Math.cos(f)*c,{s:Et(1,2.4)*Math.sqrt(s),b0:.6*s,b1:Et(1.8,3.4)*s,r:[d,d*.95,d*.9],a:.62,tip:0,sur:2.4,dv:.8,k:1})}for(let h=0;h<26*s;h++){let u=Et(6.28),f=Et(.1,1.4),c=Et(5,15);this.ek(t,e+.2,i,Math.cos(u)*Math.cos(f)*c,Math.sin(f)*c,Math.sin(u)*Math.cos(f)*c,{s:Et(.3,.9),b0:.06,b1:.02,r:[5,2.6,.8],tip:1,ek:1,g:14})}let l=this.w.isin(t,e+.2,i,0,-1,0,1.2);l.i>=0&&this.delik(t,e+.2-l.t*1.2,i,l.nx,l.ny,l.nz,0,2.6*s)}flas(t,e,i){Sa(t,e+.1,i,16,14,14,14,.16),this.ek(t,e,i,0,0,0,{s:.14,b0:5,b1:3,r:[8,8,8],tip:1,ek:1});for(let s=0;s<14;s++)this.ek(t,e,i,Et(-5,5),Et(0,6),Et(-5,5),{s:Et(.2,.5),b0:.05,b1:.02,r:[6,6,5],tip:1,ek:1,g:9});for(let s=0;s<6;s++)this.ek(t,e,i,Et(-.7,.7),Et(.2,1),Et(-.7,.7),{s:Et(.7,1.3),b0:.2,b1:1,r:[.5,.5,.5],a:.3,sur:1,tip:0,dv:1})}sisEkle(t,e,i,s,r,a,o){let l=[];for(let h=0;h<30;h++){let u=h*2.39996,f=Math.sqrt((h+.5)/30),c=h%5;l.push({x:Math.cos(u)*f*2.35,y:.55+c*.52+Et(-.15,.15),z:Math.sin(u)*f*2.35,b:Et(2.5,3.2)*(1-c*.07),d:Et(6.28),dv:Et(-.16,.16)})}for(let h of l){let u=this.w.tara(e,i+.6,s,e+h.x,i+h.y,s+h.z,.3,.3,.3,!1);h.x*=u.t,h.z*=u.t,h.y=.6+(h.y-.6)*u.t}this.duman.set(t,{x:e,y:i,z:s,son:r,l,t:o?5:0,del:0})}sisDel(t){let e=this.duman.get(t);e&&(e.del=2.2)}atesEkle(t,e,i,s,r){let a=[];for(let o=0;o<34;o++){let l=Et(6.28),h=Math.sqrt(Et())*2.5,u=e+Math.cos(l)*h,f=s+Math.sin(l)*h,c=this.w.tara(e,i+.4,s,u,i+.4,f,.05,.05,.05,!1),d=c.t,p=e+(u-e)*d*.96,x=s+(f-s)*d*.96,m=this.w.isin(p,i+.5,x,0,-1,0,1.6);m.i<0||a.push({x:p,y:i+.5-m.t*1.6,z:x,b:Et(.7,1.25),f:Et(6.28),u:h*d})}this.ates.set(t,{x:e,y:i,z:s,son:r,l:a,t:0}),this.delik(e,i+.02,s,0,1,0,0,4.6)}elEkle(t,e){let i=new ve(pi(t.tip).geo,wn(3));i.frustumCulled=!1,this.k.add(i),this.el.set(t.id,{e:t,m:i,b:0,r:[Et(8,14),Et(-6,6)],ox:t.x,oy:t.y,oz:t.z})}elSil(t){let e=this.el.get(t);e&&(this.k.remove(e.m),e.m.material.dispose(),this.el.delete(t))}yerdekiler(t,e){let i=new Set,s=(r,a,o,l,h,u,f)=>{i.add(r);let c=this.yer.get(r);if(c&&(c.s!==a||Math.hypot(c.x-o,c.z-h)>.05)&&(this.k.remove(c.m),c.m.material.dispose(),c=null),!c){let d=new ve(pi(a).geo,wn(3));d.frustumCulled=!1;let p=pi(a),x=p.el||a==="c4";d.position.set(o,l+(a==="c4"?.028:x?.035:.03),h),d.rotation.set(0,u,x&&a!=="c4"?1.5:a==="c4"?0:Math.PI/2,"YXZ"),An(d.material,this.h,o,l+.4,h),this.k.add(d),this.yer.set(r,{m:d,s:a,x:o,y:l,z:h})}};for(let r of t)s(r.id,r.s,r.x,r.h,r.z,r.a);e&&s("c4","c4",e.x,e.y,e.z,e.a||0);for(let[r,a]of this.yer)i.has(r)||(this.k.remove(a.m),a.m.material.dispose(),this.yer.delete(r))}guncelle(t,e,i,s){for(let c of this.el.values()){for(c.b+=t;c.b>=.015625;){c.b-=.015625;let d=ka(this.w,c.e);d>1.2&&s?.(c.e,d)}c.m.position.set(c.e.x,c.e.y,c.e.z),c.e.dur||(c.m.rotation.x+=c.r[0]*t*(c.e.sek?.5:1),c.m.rotation.z+=c.r[1]*t),c.is=(c.is||0)-t,c.is<=0&&(c.is=.06,An(c.m.material,this.h,c.e.x,c.e.y+.3,c.e.z)),c.e.tip==="molotof"&&this.ek(c.e.x,c.e.y+.1,c.e.z,0,.6,0,{s:.22,b0:.22,b1:.08,r:[1.8,1,.5],tip:2,ek:1,a:.7})}let r=0,a=this.aY.array,o=this.aB.array,l=this.aR.array,h=(c,d,p,x,m,g,_,b,v,A,M)=>{r>=Ca||(a[r*3]=c,a[r*3+1]=d,a[r*3+2]=p,o[r*4]=x,o[r*4+1]=m,o[r*4+2]=g+_*4,l[r*4]=b,l[r*4+1]=v,l[r*4+2]=A,l[r*4+3]=M,r++)};this.ic=0;let u=[];for(let[c,d]of this.duman){d.t+=t,d.del>0&&(d.del-=t);let p=(d.son-i)/1e3;if(p<=0){this.duman.delete(c);continue}let x=Math.min(1,d.t/.8),m=1-(1-x)**3,g=Math.min(1,p/2.2)*(d.del>0?Math.min(1,.12+Math.max(0,1-d.del/.9)):1),_=Math.hypot(e.x-d.x,(e.y-d.y-1.2)*1.1,e.z-d.z);if(_<3.4&&(this.ic=Math.max(this.ic,Math.min(1,(3.4-_)/1.1)*g*x)),_<2.1&&g>.9)continue;let b=d.p||=this.parlak(d.x,d.y+1.6,d.z);for(let v of d.l){v.d+=v.dv*t;let A=d.x+v.x*m,M=d.y+v.y*(.4+.6*m),y=d.z+v.z*m,T=.62+v.y*.13;u.push([(A-e.x)**2+(M-e.y)**2+(y-e.z)**2,A,M,y,v.b*m,v.d,b[0]*T,b[1]*T,b[2]*T,g*.93])}}if(u.length){u.sort((c,d)=>d[0]-c[0]);for(let c of u)h(c[1],c[2],c[3],c[4],c[5],0,0,Math.min(1.6,c[6]),Math.min(1.6,c[7]),Math.min(1.6,c[8]),c[9])}for(let c=this.p.length-1;c>=0;c--){let d=this.p[c];if(d.t+=t,d.t>=d.s){this.p.splice(c,1);continue}if(d.sur){let g=Math.exp(-d.sur*t);d.vx*=g,d.vy*=g,d.vz*=g}d.vy-=d.yer*t,d.x+=d.vx*t,d.y+=d.vy*t,d.z+=d.vz*t,d.d+=d.dv*t;let p=d.t/d.s,x=d.b0+(d.b1-d.b0)*Math.sqrt(p),m=d.a*(d.tip===0?Math.min(1,p*8)*(1-p):1-p*p);h(d.x,d.y,d.z,x,d.d,d.tip,d.ek,d.r[0],d.r[1],d.r[2],m)}for(let[c,d]of this.ates){d.t+=t;let p=(d.son-i)/1e3;if(p<=0){this.ates.delete(c);continue}let x=Math.min(1,p/.8),m=Math.min(2.7,.8+d.t*2.5);for(let g of d.l){if(g.u>m)continue;g.f+=t*7;let _=g.f*.28%1,b=g.b*x*(.75+.3*Math.sin(g.f*1.7));{let v=(A,M,y,T)=>h(g.x+Math.sin(g.f*.7+A)*.1,g.y+y*.47+M,g.z+Math.cos(g.f*.9+A)*.1,y,Math.sin(g.f*.8+A*2)*.2,2,1,1.15,.8,.55,x*T*(.7+.3*Math.sin(g.f*2.3+A)));v(0,0,b*1.15,.85),v(2.1,_*.2,b*.7,.6*(1-_))}}Et()<t*9&&this.ek(d.x+Et(-2,2),d.y+.8,d.z+Et(-2,2),0,Et(.8,1.4),0,{s:1.5,b0:.5,b1:1.8,r:[.05,.05,.05],a:.3,tip:0,dv:.5}),Sa(d.x,d.y+.7,d.z,8,2.4*x*Et(.8,1.1),1.1*x,.25*x,.034)}this.pm.geometry.instanceCount=r,this.aY.needsUpdate=this.aB.needsUpdate=this.aR.needsUpdate=!0,this.pm.visible=r>0;let f=0;for(let c=this.iz.length-1;c>=0;c--){let d=this.iz[c];d.u+=t*210;let p=Math.max(0,d.u-9),x=Math.min(d.L,d.u);if(p>=d.L){this.iz.splice(c,1);continue}f<48&&(this.tA.setXYZ(f,d.ax+d.dx*p,d.ay+d.dy*p,d.az+d.dz*p),this.tB.setXYZW(f,d.ax+d.dx*x,d.ay+d.dy*x,d.az+d.dz*x,.8*d.g),f++)}this.tm.geometry.instanceCount=f,this.tm.visible=f>0,this.tA.needsUpdate=this.tB.needsUpdate=!0,this.sars=Math.max(0,this.sars-t*2.2)}temizle(){this.p.length=0,this.iz.length=0,this.duman.clear(),this.ates.clear();for(let t of[...this.el.keys()])this.elSil(t);this.dn=0,this.dm&&(this.dm.count=0)}yoket(){this.temizle(),this.yerdekiler([],null),this.s.remove(this.k),this.pm.geometry.dispose(),this.tm.geometry.dispose()}};var Ss=300,kn=Math.PI*2,yp=n=>Math.round((n%kn+kn)%kn/kn*65535)&65535,vr=n=>Math.max(-32767,Math.min(32767,Math.round(n*Ss)));function xp(n,t){let e=new Uint8Array(19),i=new DataView(e.buffer);return e[0]=2,e[1]=n.dn,e[2]=n.bay,e[3]=n.sil,i.setInt16(4,vr(n.x)),i.setInt16(6,vr(n.y)),i.setInt16(8,vr(n.z)),i.setUint16(10,yp(n.yaw)),i.setInt16(12,Math.round(n.pitch*1e4)),e[14]=n.m,e[15]=Math.min(255,n.y2),i.setUint16(16,t&65535),e}function yu(n){let t=new DataView(n.buffer,n.byteOffset,n.length);return{dn:n[1],bay:n[2],sil:n[3],x:t.getInt16(4)/Ss,y:t.getInt16(6)/Ss,z:t.getInt16(8)/Ss,yaw:t.getUint16(10)/65535*kn,pitch:t.getInt16(12)/1e4,m:n[14],y2:n[15],sira:t.getUint16(16)}}function _p(n,t){let e=new Uint8Array(6+t.length*13),i=new DataView(e.buffer);e[0]=1,i.setUint32(1,Math.round(n)>>>0),e[5]=t.length;let s=6;for(let r of t)e[s]=r.id,e[s+1]=r.bay&-130|(r.canli?1:0)|(r.c4?128:0),e[s+2]=Li.indexOf(r.sil),i.setInt16(s+3,vr(r.x)),i.setInt16(s+5,vr(r.y)),i.setInt16(s+7,vr(r.z)),i.setUint16(s+9,yp(r.yaw)),i.setInt16(s+11,Math.round(r.pitch*1e4)),s+=13;return e}function vp(n){let t=new DataView(n.buffer,n.byteOffset,n.length),e=n[5],i=[],s=6;for(let r=0;r<e;r++,s+=13)i.push({id:n[s],bay:n[s+1],sil:n[s+2],x:t.getInt16(s+3)/Ss,y:t.getInt16(s+5)/Ss,z:t.getInt16(s+7)/Ss,yaw:t.getUint16(s+9)/65535*kn,pitch:t.getInt16(s+11)/1e4});return{t:t.getUint32(1),l:i}}var G=n=>document.getElementById(n),$i=n=>String(n).replace(/[&<>"']/g,t=>"&#"+t.charCodeAt(0)+";"),gv=["bicak","serce","kumru","dogan","sahin","ari","kirkayak","kirpi","cakal","kurt","pars","atmaca","kartal","he","flas","sis","molotof","c4","kafa","dus","yelek","kask","kit"],ch=(n,t="")=>{let e=Math.max(0,gv.indexOf(n));return`<span class="ik ${t}" style="background-position:${e%5*25}% ${Math.floor(e/5)*25}%"></span>`},Ai=(n,t)=>{n._v!==t&&(n._v=t,n.innerHTML=t)},hi=(n,t)=>{n._v!==t&&(n._v=t,n.textContent=t)},xu=(n,t)=>{n.hidden===!!t&&(n.hidden=!t)},yv=n=>(n=Math.max(0,Math.ceil(n)),Math.floor(n/60)+":"+String(n%60).padStart(2,"0")),Mp={oldu:"Rakip tak\u0131m t\xFCkendi",sure:"S\xFCre doldu",patladi:"Bomba patlad\u0131",cozuldu:"Bomba \xE7\xF6z\xFCld\xFC"},uh=class{constructor(){this.nisI=[...G("nis").children],this.isrT=0,this.kanA=0,this.yonL=[],this.msT=0,this.soh=[],this.olT=[],this.yG=null,this.ipE="",this.ipT=0,this.rk="#7dff6a"}sifirla(){G("olay").innerHTML="",this.kanA=0,this.yonL.forEach(t=>t.e.remove()),this.yonL=[],G("kan").style.opacity=0,G("flas").style.opacity=0,this.mesaj("","",0),G("sohl").innerHTML="",this.ipucu(""),this.ilerleme(null),this.izle(null)}can(t,e,i){let s=G("hC"),r=G("hZ");hi(s.children[1],Math.max(0,t)),s.classList.toggle("az",t<=25),s.querySelector("i").style.width=Math.max(0,t)+"%",hi(r.children[1],e),hi(r.firstChild,i?"Z\u0131rh, kask":"Z\u0131rh"),r.querySelector("i").style.width=e+"%"}mermi(t,e,i){let s=Xt[t],r=G("mer");hi(r.firstElementChild,s?.ad||""),Ai(r.children[1],e?`${e.m} <small>/ ${e.y}</small>`:s?.yuva===4?`${i}`:""),r.classList.toggle("az",!!e&&e.m<=s.sar*.2)}silahlar(t,e){let i="",s=(r,a)=>{i+=`<div class="${r===e?"sec":""}">${ch(r)}<span>${a}</span></div>`};t.bir&&s(t.bir.s,1),t.iki&&s(t.iki.s,2),s("bicak",3);for(let r of["he","flas","sis","molotof"])for(let a=0;a<(t.el[r]||0);a++)s(r,4);t.c4&&s("c4",5),Ai(G("slh"),i)}para(t,e){hi(G("par"),e?"":t+" \u20BA")}ust(t,e){let i=(t.son-e)/1e3,s=t.faz==="kurulu",r=G("sure");hi(G("skA"),t.mod==="dm"?t.dmB:t.sk[0]),hi(G("skS"),t.mod==="dm"?t.dmE:t.sk[1]),hi(r,s?"BOMBA":t.faz==="bekle"?"...":t.faz==="bitti"?"SON":yv(i)),r.className="sr"+(s?" b":i<11&&t.faz!=="don"?" az":"")}canlar(t,e){if(e){Ai(G("cA"),"<b>Sen</b>"),Ai(G("cS"),"<b>En iyi rakip</b>");return}for(let[i,s]of[["A","cA"],["S","cS"]])Ai(G(s),t.filter(r=>r.tk===i).sort((r,a)=>a.canli-r.canli).map(r=>`<i class="${r.canli?"":"o"}"></i>`).join(""))}yer(t){hi(G("yer"),t)}bilgi(t){hi(G("bil"),t)}nisan(t,e){let i=G("nis");if(xu(i,e),!e)return;let s=Math.round(t),r=this.nisI,a=6,o=2,l=(h,u,f,c,d)=>{h.style.cssText=`left:${u}px;top:${f}px;width:${c}px;height:${d}px;background:${this.rk}`};this._na===s&&this._nr===this.rk||(this._na=s,this._nr=this.rk,l(r[0],-s-a,-o/2,a,o),l(r[1],s,-o/2,a,o),l(r[2],-o/2,-s-a,o,a),l(r[3],-o/2,s,o,a),l(r[4],-1,-1,2,2))}isaret(t){let e=G("isr");e.className="p"+(t?" k":""),this.isrT=t?.32:.2}hasar(t,e){if(this.kanA=Math.min(1,this.kanA+.22+t/90),e===null)return;let i=document.createElement("i");G("yonv").appendChild(i),this.yonL.push({e:i,a:e,t:1.1})}mesaj(t,e="",i=3,s=""){let r=G("msj");hi(r.firstElementChild,t),r.firstElementChild.style.color=s,hi(r.children[1],e),r.style.opacity=t||e?1:0,this.msT=i}ipucu(t,e=0){e?(this.ipT=e,this.ipG=t):this.ipE=t;let i=this.ipT>0?this.ipG:this.ipE;Ai(G("ipu"),i||"")}ilerleme(t,e){let i=G("ilr");xu(i,t),t&&(hi(i.firstElementChild,t),i.querySelector("i").style.cssText=`width:${Math.min(100,e*100)}%;transition:none`)}olay(t,e){let i=document.createElement("div"),s=r=>r?`<span class="c${r.tk}">${$i(r.ad)}</span>`:"";for(i.innerHTML=`${s(t.k)}${t.y?" + "+s(t.y):""}${ch(t.s==="dus"?"dus":t.s)}${t.hs?ch("kafa","kc"):""}${s(t.o)}`,(t.k?.id===e||t.o?.id===e)&&(i.className="b"),G("olay").appendChild(i);G("olay").children.length>6;)G("olay").firstChild.remove();setTimeout(()=>i.remove(),6500)}sohbet(t){let e=document.createElement("p");for(e.innerHTML=t,G("sohl").appendChild(e);G("sohl").children.length>7;)G("sohl").firstChild.remove();setTimeout(()=>e.remove(),11e3)}izle(t){xu(G("izl"),t),t&&Ai(G("izl"),t)}kare(t,e){this.isrT>0?(this.isrT-=t,G("isr").style.opacity=Math.min(1,this.isrT*9)):G("isr").style.opacity!=="0"&&(G("isr").style.opacity=0),this.kanA>0&&(this.kanA=Math.max(0,this.kanA-t*.9),G("kan").style.opacity=this.kanA);for(let i=this.yonL.length-1;i>=0;i--){let s=this.yonL[i];if(s.t-=t,s.t<=0){s.e.remove(),this.yonL.splice(i,1);continue}s.e.style.opacity=Math.min(1,s.t*2),s.e.style.transform=`rotate(${(e-s.a)*180/Math.PI}deg) translateY(-150px)`}this.msT>0&&(this.msT-=t,this.msT<=0&&(G("msj").style.opacity=0)),this.ipT>0&&(this.ipT-=t,this.ipT<=0&&Ai(G("ipu"),this.ipE||""))}};function bp(n,t,e,i,s,r){hi(G("skB"),i),hi(G("skK"),s);let a=h=>`<tr class="${h.canli||r?"":"o"} ${h.id===e?"ben":""}"><td>${$i(h.ad)}</td><td>${h.k}</td><td>${h.a}</td><td>${h.d}</td><td>${h.puan}</td><td>${n.mod==="dm"||h.gizli?"":h.para+" \u20BA"}</td><td>${h.bot?"":h.ping}</td></tr>`,o=(h,u)=>`<table><thead><tr><th style="color:${u}">${h}</th><th>\xD6ld\xFCrme</th><th>Asist</th><th>\xD6l\xFCm</th><th>Puan</th><th>${n.mod==="dm"?"":"Para"}</th><th>ms</th></tr></thead><tbody>`,l=h=>h.sort((u,f)=>f.puan-u.puan||f.k-u.k);Ai(G("skT"),n.mod==="dm"?o("Oyuncular","var(--kum)")+l(t).map(a).join("")+"</tbody></table>":["A","S"].map((h,u)=>o(`${gr[h]} ${n.sk[u]}`,h==="A"?"var(--a)":"var(--s)")+l(t.filter(f=>f.tk===h)).map(a).join("")+"</tbody></table>").join(""))}var dh=class{constructor(t,e){this.al=t,this.sec=-1,this.x=innerWidth/2,this.y=innerHeight/2,this.uz=null,this.dokun=e}get acik(){return!G("mag").hidden}ac(t,e,i){this.sec=-1,this.x=innerWidth/2,this.y=innerHeight*.55,this.ciz(t,e,i),G("mag").hidden=!1,G("iml").hidden=!1,this.tasi(0,0)}kapat(){G("mag").hidden=!0,G("iml").hidden=!0}liste(t,e){return Jf.map(([i,s])=>[i,s.filter(r=>e||!(Yn[r]||Xt[r]).tk||(Yn[r]||Xt[r]).tk===t)])}ciz(t,e,i){this.L=this.liste(e,i),hi(G("mPr"),i?"\xDCcretsiz":t.para+" \u20BA"),Ai(G("mgk"),this.L.map(([s,r],a)=>`<div data-g="${a}"><h3>${a+1}. ${s}</h3>${r.map((o,l)=>{let h=Yn[o]||Xt[o],u=i?0:o==="kask"&&t.zirh>=100?350:h.fiyat,f=o==="yelek"?t.zirh>=100:o==="kask"?t.kask&&t.zirh>=100:o==="kit"?t.kit:h.yuva===4?(t.el[o]||0)>=h.azami:t.bir?.s===o||t.iki?.s===o;return`<button class="ml ${f?"var":u>t.para?"yok":""}" data-al="${o}"><sup>${l+1}</sup>${ch(o)}<span class="ad"><span>${h.ad}</span><em>${f?"Var":i?"":u+" \u20BA"}</em></span><small>${h.acik}</small></button>`}).join("")}</div>`).join("")),this.secG()}secG(){for(let t of G("mgk").children)t.classList.toggle("sec",+t.dataset.g===this.sec)}tus(t){if(this.sec<0){t<this.L.length&&(this.sec=t,this.secG(),this.dokun());return}let e=this.L[this.sec][1][t];e&&this.al(e),this.sec=-1,this.secG()}geri(){return this.sec>=0?(this.sec=-1,this.secG(),!0):!1}tasi(t,e){this.x=Math.max(2,Math.min(innerWidth-4,this.x+t)),this.y=Math.max(2,Math.min(innerHeight-4,this.y+e)),G("iml").style.transform=`translate(${this.x}px,${this.y}px)`;let i=document.elementFromPoint(this.x,this.y)?.closest?.("[data-al]")||null;i!==this.uz&&(this.uz?.classList.remove("uz"),this.uz=i,i?.classList.add("uz"))}tik(){let t=document.elementFromPoint(this.x,this.y)?.closest?.("[data-al]");t&&this.al(t.dataset.al)}},fh=class{constructor(t,e){this.c=G("rad").getContext("2d"),this.r=t.radar,this.m=t,this.im=this.r.kat.map((i,s)=>{let r=new Image;return r.src=`${e}r_${t.ad}${this.r.kat.length>1?"_"+s:""}.webp`,r})}ciz(t,e,i,s,r,a,o){let l=this.c,h=424,u=this.r,f=Math.max(5.4,Math.min(8.4,400/Math.max(u.w,u.h)*u.o));l.setTransform(1,0,0,1,0,0),l.clearRect(0,0,h,h),l.translate(h/2,h/2),l.rotate(s),l.scale(f/u.o,f/u.o);let c=u.kat.length>1&&e>u.kat[0]-.3?1:0;for(let p=0;p<this.im.length;p++){let x=this.im[p];!x.complete||!x.naturalWidth||(l.globalAlpha=p===c?1:.28,l.drawImage(x,-(t-u.x)*u.o,-(i-u.z)*u.o))}l.globalAlpha=1;let d=(p,x,m)=>{let g=(p-t)*f,_=(x-i)*f,b=Math.cos(s),v=Math.sin(s),A=g*b-_*v,M=g*v+_*b,y=Math.hypot(A,M),T=h/2-20;return m&&y>T&&(A*=T/y,M*=T/y),[A,M,y]};l.setTransform(1,0,0,1,h/2,h/2),l.textAlign="center",l.textBaseline="middle";for(let p of o){let[x,m]=d((p.k[0]+p.k[2])/2,(p.k[1]+p.k[3])/2,!0);l.font="700 40px Sten,Sai,sans-serif",l.fillStyle="rgba(20,24,16,.75)",l.fillText(p.ad,x+2,m+3),l.fillStyle=p.ad==="A"?"#f08a3c":"#62b1ea",l.fillText(p.ad,x,m+1)}if(a){let[p,x]=d(a.x,a.z,!0);l.fillStyle=a.yan?"#ef5a43":"#f2c14e",l.fillRect(p-9,x-7,18,14),l.strokeStyle="#14180f",l.lineWidth=3,l.strokeRect(p-9,x-7,18,14)}for(let p of r){let[x,m,g]=d(p.x,p.z,p.dost);if(!(!p.dost&&g>h/2-8)){if(l.save(),l.translate(x,m),l.globalAlpha=p.al??1,p.olu)l.strokeStyle=p.r,l.lineWidth=5,l.beginPath(),l.moveTo(-8,-8),l.lineTo(8,8),l.moveTo(8,-8),l.lineTo(-8,8),l.stroke();else{l.rotate(s-p.yaw),l.fillStyle=p.r,l.strokeStyle="#14180f",l.lineWidth=3,l.beginPath(),l.arc(0,0,10,0,7),l.fill(),l.stroke(),l.beginPath(),l.moveTo(-6,-11),l.lineTo(0,-20),l.lineTo(6,-11),l.fill();let _=p.y-e;if(Math.abs(_)>2.2){l.rotate(p.yaw-s),l.fillStyle="#14180f",l.beginPath();let b=_>0?-1:1;l.moveTo(-5,-2*b),l.lineTo(5,-2*b),l.lineTo(0,5*b),l.fill()}}l.restore()}}l.fillStyle="#fff",l.strokeStyle="#14180f",l.lineWidth=3,l.beginPath(),l.moveTo(0,-15),l.lineTo(10,11),l.lineTo(0,5),l.lineTo(-10,11),l.closePath(),l.fill(),l.stroke()}};var $n=1/128,Zn=Math.PI/180,ph=n=>(n=(n+Math.PI)%kn,(n<0?n+kn:n)-Math.PI),_u=(n,t,e)=>Math.min(e,Math.max(t,n)),vu=["he","flas","sis","molotof"],mh=class{constructor(t,e,i){Object.assign(this,{app:t,h:e,m:e.m,mod:i,ses:t.ses,hud:t.hud});let s=t.sahne;this.w=new pr(e.m.carp),this.ef=new hh(s,e,this.w),this.elde=new lh,this.radar=new fh(e.m,"varlik/"),this.k=new Map,this.d=null,this.env={can:100,zirh:0,para:0,bir:null,iki:null,el:{},sat:0},this.g=mr(),this.yaw=0,this.pitch=0,this.canli=!1,this.dn=0,this.sil="bicak",this.onc=null,this.bir_=0,this.sonAt=0,this.sonraki=0,this.cekBit=0,this.dolBit=0,this.isi=0,this.atS=0,this.pun={x:0,y:0},this.vk={x:0,y:0},this.zum=0,this.ofs=null,this.ofsL=[],this.adimY=0,this.eski={x:0,y:0,z:0},this.ayakY=0,this.sira=0,this.gonT=0,this.hT=0,this.rT=0,this.kor=0,this.korT=0,this.gozY=1.6,this.iz=null,this.olT=0,this.zl=[],this.tetB=!1,this.elB=null,this.kam={x:0,y:0,z:0,yaw:0,pitch:0},this.gorulen=new Map,this.gorT=0,this.bipT=0,this.kurSes=0,this.fps=60,this.dx=this.dy=0,this.fov=t.ayar.fov,this.skorA=!1,this.gorulT=0,this.atisN=0,this.ses.gor=(r,a,o)=>this.w.gorur(this.kam.x,this.kam.y,this.kam.z,r,a,o),this.mag=new dh(r=>this.gonder({t:"sat",s:r}),()=>this.ses.cal("tikla",{g:.5,duz:1})),this.hud.sifirla(),this.ses.cevre(e.m.ortam==="ic"?"ic":e.m.ad==="cati"?"gece":"dis"),this.ses.ortam({liman:"liman",metro:"ic",cati:"gece"}[e.m.ad]||"dis")}gonder(t){this.app.gonder(t)}saat(){return performance.now()-(this.ofs??0)}get ben(){return this.app.benId}bk(){return this.k.get(this.ben)}zamanla(t,e,i=this.silNo){this.zl.push({t:performance.now()+t,f:e,no:i})}get dm(){return this.mod==="dm"}ikili(t){if(t[0]!==1)return;let e=vp(t),i=performance.now(),s=i-e.t;if(this.sonKare!==void 0&&e.t<this.sonKare-1&&this.sonKare-e.t<1e6)return;for(this.sonKare=e.t,this.ofsL.push([i,s]);this.ofsL.length&&i-this.ofsL[0][0]>4e3;)this.ofsL.shift();let r=1e15;for(let o of this.ofsL)r=Math.min(r,o[1]);this.ofs=this.ofs===null||Math.abs(this.ofs-r)>400?r:this.ofs+(r-this.ofs)*.05;let a=s-r;this.ttr=(this.ttr||0)*.95+a*.05;for(let o of e.l){if(o.id===this.ben)continue;let l=this.k.get(o.id);if(!l)continue;o.t=e.t;let h=l.tam;h.length&&Math.hypot(h[h.length-1].x-o.x,h[h.length-1].z-o.z)>3.5&&(h.length=0),h.push(o),h.length>40&&h.shift()}}al(t){let e=this["m_"+t.t];e&&e.call(this,t)}m_d(t){let e=this.d;this.d=t;let i=new Set;for(let o of t.pl){let[l,h,u,f,c,d,p,x,m,g,_,b,v,A,M,y,T]=o;i.add(l);let I=this.k.get(l);I||(I={id:l,tam:[],ol:0,adU:Math.random(),gor:null},this.k.set(l,I));let k=I.tk;Object.assign(I,{ad:h,tk:u,bot:f,canli:!!c,can:d,k:p,a:x,d:m,para:g,ping:_,bir:b,iki:v,zirh:A,kask:M,kit:y,puan:T}),l===this.ben?k!==u&&this.elde.takim(u):I.gor?k!==u&&I.gor.takim(u):I.gor=new _r(this.app.sahne,u)}for(let[o,l]of this.k)i.has(o)||(l.gor?.yoket(),this.k.delete(o));let s=t.c4;this.ef.yerdekiler(t.yer,["yer","kurulu","coz","cozuldu"].includes(s.d)?s:null);let r=[...this.k.values()],a=r.slice().sort((o,l)=>l.k-o.k);t.dmB=this.bk()?.k??0,t.dmE=a.filter(o=>o.id!==this.ben)[0]?.k??0,this.hud.canlar(r,this.dm),e?.faz!==t.faz&&t.faz==="bekle"?this.hud.mesaj("RAK\u0130P BEKLEN\u0130YOR","Biri kat\u0131l\u0131nca ma\xE7 ba\u015Flayacak",1e6):e?.faz==="bekle"&&t.faz!=="bekle"&&this.hud.mesaj("","",0),t.faz==="bitti"&&e?.faz!=="bitti"&&(this.bitT=performance.now()+2600),e?.faz==="bitti"&&t.faz!=="bitti"&&(this.bitN=null,this.app.skorGoster(!1),this.app.durakla(!this.app.kilitli))}m_dog(t){let e=this.g=mr(t.p[0],t.p[1],t.p[2]);e.yer=!0,this.yaw=t.p[3],this.pitch=0,this.dn=t.dn,this.canli=!0,this.olT=0,this.eski={x:e.x,y:e.y,z:e.z},this.adimY=0,this.pun={x:0,y:0},this.isi=this.atS=0,this.dolBit=0,this.zum=0,this.kor=0,this.zl=[],this.iz=null,this.hud.izle(null),this.sil=null,this.sec(t.s,!0),this.elB=null,G("kan").style.opacity=0,this.dm&&this.ses.cal("al",{g:.5,duz:1})}m_env(t){let e=this.env,i=this.sil,s=(r,a)=>r&&a&&r.s===a.s&&Math.abs(r.m-a.m)<4?r:a;this.canli&&e.bir&&t.bir&&!this.yeniT&&(t.bir=s(e.bir,t.bir)),this.canli&&e.iki&&t.iki&&!this.yeniT&&(t.iki=s(e.iki,t.iki)),this.yeniT=!1,Object.assign(e,t),this.canli&&!this.varMi(this.sil)&&this.sec(this.enIyi()),this.mag.acik&&this.mag.ciz(e,this.bk()?.tk,this.dm)}m_aldin(t){this.ses.cal(t.yer?"s_tak":"para",{g:.5,duz:1});let e=Xt[t.s];e&&e.yuva<=2&&(!t.yer||e.yuva===1&&Xt[this.sil]?.yuva!==1)&&(this.sil=null,this.sec(t.s)),t.s==="c4"&&this.hud.ipucu("Bomba sende. Alanda <kbd>E</kbd> ile kur.",4)}m_tur(t){this.yeniT=!0;for(let i of[...this.ef.el.keys()])this.ef.elSil(i);this.ef.duman.clear(),this.ef.ates.clear();for(let i of this.k.values())i.ol=0,i.tam.length=0,i.gor&&(i.gor.ol=0);let e=this.bk()?.tk;setTimeout(()=>{let i=this.bk();i&&this.hud.mesaj(`${t.n}. TUR`,i.tk==="A"?"Bombay\u0131 alana kur ya da rakibi bitir":"Bomban\u0131n kurulmas\u0131n\u0131 engelle",4,wa[i.tk])},60),this.app.magAc&&setTimeout(()=>{this.canli&&this.d?.faz==="don"&&this.hud.ipucu("<kbd>B</kbd> ile silah al",5)},500)}m_bas(){this.ses.cal("tur",{g:.45,duz:1})}m_devre(){setTimeout(()=>this.hud.mesaj("DEVRE","Tak\u0131mlar yer de\u011Fi\u015Ftirdi",4),200)}m_son(t){let e=this.bk();this.hud.mesaj(`${gr[t.kaz].toLocaleUpperCase("tr")} KAZANDI`,`${Mp[t.neden]||""}${t.mvp&&this.k.get(t.mvp)?". Turun y\u0131ld\u0131z\u0131: "+this.k.get(t.mvp).ad:""}`,5,wa[t.kaz]),this.ses.cal(e?.tk===t.kaz?"kazan":"kayip",{g:.5,duz:1})}m_bitti(t){this.bitN=t,this.kapaMag();let e=this.bk(),i=this.dm?t.en===this.ben:e?.tk===t.kaz;this.hud.mesaj(this.dm?`${(this.k.get(t.en)?.ad||"").toLocaleUpperCase("tr")} KAZANDI`:`MA\xC7I ${gr[t.kaz].toLocaleUpperCase("tr")} KAZANDI`,"",4,this.dm?"":wa[t.kaz]),this.ses.cal(i?"kazan":"kayip",{g:.6,duz:1})}m_at(t){let e=Xt[t.s],i=this.k.get(t.i);if(t.i===this.ben||!i?.gor||!e)return;let s=i.gor.namlu,r=s.x,a=s.y,o=s.z;i.gor.ates();let l=i.ciz?.yaw||0;if(this.ef.namlu(r,a,o,e,[-Math.sin(l),0,-Math.cos(l)]),this.ses.cal(e.ses,{x:r,y:a,z:o,g:e.sessiz?.55:1.25,ref:e.sessiz?3:9,rol:e.sessiz?1.3:.9,uz:160,yan:e.sessiz?.2:.7}),i.atT=performance.now(),this.izler(t.u,t.n,r,a,o,e),this.canli&&t.u.length){let h=t.u[0]-r,u=t.u[1]-a,f=t.u[2]-o,c=Math.hypot(h,u,f)||1,d=((this.kam.x-r)*h+(this.kam.y-a)*u+(this.kam.z-o)*f)/c;d>3&&d<c&&Math.hypot(this.kam.x-r-h/c*d,this.kam.y-a-u/c*d,this.kam.z-o-f/c*d)<1.6&&this.ses.cal("sallan",{g:.5,hiz:2.6,duz:1})}}izler(t,e,i,s,r,a){let o=i,l=s,h=r,u=!0;for(let f=0;f<t.length;f+=3){let c=t[f],d=t[f+1],p=t[f+2],x=f/3*4,m=e[x],g=e[x+1]/9,_=e[x+2]/9,b=e[x+3]/9;if(a.sacma&&f&&(o=i,l=s,h=r),u&&(!a.sacma||Math.random()<.5)&&this.ef.izm(o,l,h,c,d,p,a.sessiz?.3:1),m===99){let v=Math.hypot(c-i,d-s,p-r)||1;this.ef.kan(c,d,p,(c-i)/v,(d-s)/v,(p-r)/v)}else m>=50?this.ef.carpma(c,d,p,g,_,b,m-50,!0):m>=0&&(this.ef.carpma(c,d,p,g,_,b,m),Math.random()<(a.sacma?.25:1)&&this.ses.cal("c_"+(bn[qi[m]]?.ses||"tas"),{x:c,y:d,z:p,g:.5,ref:2.5,uz:40,yan:.3}))}}m_bic(t){let e=this.k.get(t.i);if(t.i===this.ben||!e?.gor)return;e.gor.at=1;let i=e.ciz;i&&this.ses.cal("sallan",{x:i.x,y:i.y+1.3,z:i.z,g:.7,ref:2,uz:20})}m_el(t){let e=Ea(t.id,t.tip,t.o,t.v);e.kim=t.i,this.ef.elEkle(e);let i=this.k.get(t.i);t.i!==this.ben&&(i?.gor&&(i.gor.at=1),this.ses.cal("at",{x:t.o[0],y:t.o[1],z:t.o[2],g:.6,ref:2,uz:25}))}m_pat(t){let[e,i,s]=t.p;if(this.ef.elSil(t.id),t.tip==="he")this.ef.patla(e,i,s),this.ses.cal("patla",{x:e,y:i+.3,z:s,g:1.6,ref:12,rol:.8,uz:200,yan:.9}),this.sarsil(e,i,s,14,1);else if(t.tip==="sis")this.ef.sisEkle(t.id,e,i,s,t.son,this.saat(),t.sessiz),t.sessiz||this.ses.cal("sis",{x:e,y:i,z:s,g:.8,ref:3,uz:35});else if(t.tip==="molotof"){this.ef.atesEkle(t.id,e,i,s,t.son),t.sessiz||this.ses.cal("cam",{x:e,y:i,z:s,g:1,ref:5,uz:60});let r=this.ses.cal("ates",{x:e,y:i+.3,z:s,g:.9,ref:2.5,uz:40,don:1});setTimeout(()=>r?.dur(),Math.max(100,t.son-this.saat()-300))}else if(t.tip==="bos")this.ses.cal("cam",{x:e,y:i,z:s,g:.7,ref:4,uz:50});else if(t.tip==="flas"){if(this.ef.flas(e,i,s),this.ses.cal("flas",{x:e,y:i,z:s,g:1.4,ref:10,rol:.9,uz:150,yan:.8}),!this.canli)return;let r=this.kam,a=e-r.x,o=i+.05-r.y,l=s-r.z,h=Math.hypot(a,o,l);if(h>34||!this.w.gorur(r.x,r.y,r.z,e,i+.08,s))return;let u=Math.cos(r.pitch),f=(a*-Math.sin(r.yaw)*u+o*Math.sin(r.pitch)+l*-Math.cos(r.yaw)*u)/h,c=f>.6?1:f>.1?.62:f>-.3?.3:.14,d=3.6*c*(1-Math.max(0,h-8)/34);d>this.kor&&(this.kor=this.korB=d),this.ses.sagir(d*.9),this.ses.cal("cinla",{g:.35*c,duz:1})}}m_del(t){this.ef.sisDel(t.id)}m_sondu(t){this.ef.ates.delete(t.id)}sarsil(t,e,i,s,r){let a=Math.hypot(t-this.kam.x,e-this.kam.y,i-this.kam.z);a<s&&(this.ef.sars=Math.max(this.ef.sars,r*(1-a/s)))}m_vur(t){if(t.v===this.ben){this.env.can=t.can,this.env.zirh=t.zirh,t.zirh||(this.env.kask=!1),this.g.yavas=.35;let e=t.p===t.v?null:Math.atan2(-(t.x-this.g.x),-(t.z-this.g.z));this.hud.hasar(t.h,e),this.vk.y+=Math.min(3,t.h*.035)*(t.b===0?1.6:1),this.vk.x+=(Math.random()-.5)*2,this.ses.cal(t.b===0?"kafa":"vuc",{g:t.b===0?.7:.9,duz:1})}t.p===this.ben&&t.v!==this.ben&&(this.app.ayar.isaret&&this.hud.isaret(t.can<=0),this.ses.cal(t.can<=0?"oldur":t.b===0?"kafa":"vuc",{g:t.can<=0?.45:t.b===0?.55:.4,duz:1}),t.b===0&&t.can<=0&&this.ses.cal("kafa",{g:.5,duz:1}))}m_ac(t){let e=this.k.get(t.v);t.v===this.ben||!e?.ciz||this.ses.cal(t.b===0?"kafa":"vuc",{x:e.ciz.x,y:e.ciz.y+1.3,z:e.ciz.z,g:.7,ref:3,uz:35})}m_ol(t){let e=this.k.get(t.o),i=this.k.get(t.k),s=this.k.get(t.y);e&&(e.canli=!1,e.olY=t.yon,e.can=0),this.hud.olay({o:e,k:i,y:s,s:t.s,hs:t.hs},this.ben);let r=t.o===this.ben?this.g:e?.ciz;if(r&&this.ses.cal("inis",{x:r.x,y:r.y+.3,z:r.z,g:.9,ref:3,uz:30,gec:.3}),t.o===this.ben){this.canli=!1,this.olT=performance.now(),this.zum=0,this.kapaMag(),this.olK={x:this.kam.x,y:this.kam.y,z:this.kam.z,yaw:this.yaw},this.oldK=t,this.elB=null,this.hud.ilerleme(null);let a=Xt[t.s];this.hud.mesaj("","",0),i&&i!==e?this.olY=`<b class="c${i.tk}">${$i(i.ad)}</b> seni ${a?a.ad+" ile":""} indirdi${t.hs?", kafadan":""}. Kalan can\u0131 ${i.can}.`:this.olY=t.s==="c4"?"Bomba patlamas\u0131nda kald\u0131n.":"Kendini indirdin."}}m_kuruldu(t){let e=this.k.get(t.i);this.ses.cal("kuruldu",{g:.55,duz:1}),this.hud.mesaj("BOMBA KURULDU",`${t.h} alan\u0131. ${this.bk()?.tk==="S"?"\xC7\xF6zmek i\xE7in 40 saniyen var":"Patlayana kadar koru"}`,4,"var(--kirmizi)"),this.bipT=0}m_cozuldu(){}m_patladi(t){let[e,i,s]=t.p;this.ef.patla(e,i+.2,s,2.6),this.ses.cal("bomba",{x:e,y:i,z:s,g:2.2,ref:26,rol:.6,uz:300,yan:1}),this.sarsil(e,i,s,60,2.4)}varMi(t){let e=this.env;return t==="bicak"||(t==="c4"?!!e.c4:vu.includes(t)?e.el[t]>0:e.bir?.s===t||e.iki?.s===t)}enIyi(){let t=this.env;return t.bir?.s||t.iki?.s||"bicak"}mer(t=this.sil){let e=this.env;return e.bir?.s===t?e.bir:e.iki?.s===t?e.iki:null}sec(t,e){!t||t===this.sil||!this.varMi(t)&&!e||(this.sil&&Xt[this.sil].yuva!==4&&this.sil!=="c4"&&(this.onc=this.sil),this.sil=t,this.silNo=(this.silNo||0)+1,this.cekBit=performance.now()+(Xt[t].cek||.5)*1e3,this.dolBit=0,this.zum=0,this.elB=null,this.pun.x*=.3,this.pun.y*=.3,this.isi=0,this.atS=0,this.elde.sec(t),e||this.ses.cal("cek",{g:.35,duz:1}))}doldur(){let t=Xt[this.sil],e=this.mer(),i=performance.now();if(!e||this.dolBit||e.m>=t.sar||e.y<=0||i<this.cekBit)return;if(this.zum=0,t.tekTek){this.fisekTak();return}this.dolBit=i+t.dol*1e3,this.elde.oyna("dol",t.dol,e.m===0);let s=this.silNo,r=t.dol*1e3;this.zamanla(r*.16,()=>this.ses.cal("s_cik",{g:.5,duz:1}),s),this.zamanla(r*.58,()=>this.ses.cal("s_tak",{g:.55,duz:1}),s),(t.tur!=="tabanca"||e.m===0)&&this.zamanla(r*.82,()=>this.ses.cal("s_kur",{g:.5,duz:1}),s),this.zamanla(r,()=>{let a=Math.min(t.sar-e.m,e.y);e.m+=a,e.y-=a,this.dolBit=0},s)}fisekTak(){let t=Xt[this.sil],e=this.mer();if(!e||e.m>=t.sar||e.y<=0){this.dolBit=0;return}this.dolBit=performance.now()+t.dol*1e3,this.elde.oyna("fisek",t.dol),this.zamanla(t.dol*420,()=>this.ses.cal("fisek",{g:.5,duz:1})),this.zamanla(t.dol*1e3,()=>{e.m++,e.y--,this.dolBit&&this.fisekTak()})}atesEt(t){let e=this.sil,i=Xt[e],s=this.app.girdi,r=s.fare0,a=r&&!this.tetB;if(this.tetB=r,!i||this.mag.acik)return;let o=this.d?.faz==="don"||this.d?.faz==="bekle"||this.d?.faz==="bitti";if(e==="bicak"){if(o&&!this.dm)return;let _=s.fare2&&!this.fB;this.fB=s.fare2,(r||_)&&t>=this.sonraki&&t>=this.cekBit&&(this.sonraki=t+(_?1e3:480),this.sal2=!this.sal2,this.elde.oyna("kes",_?.55:.42,_?2:this.sal2?1:0),this.ses.cal("sallan",{g:.6,duz:1}),this.zamanla(_?150:80,()=>{let b=this.kam,v=Math.cos(b.pitch),A=[-Math.sin(b.yaw)*v,Math.sin(b.pitch),-Math.cos(b.yaw)*v],M=null;for(let T of this.hedefler()){let I=lu(b.x,b.y,b.z,...A,T,_?1.6:1.9)||(Math.hypot(T.x-b.x,T.z-b.z)<1.25&&(T.x-b.x)*A[0]+(T.z-b.z)*A[2]>.4?{t:1}:null);I&&(!M||I.t<M.t)&&(M={t:I.t,id:T.id})}let y=this.w.isin(b.x,b.y,b.z,...A,1.9);M&&(y.i<0||y.t*1.9>M.t-.3)?(this.ses.cal("kes",{g:.8,duz:1}),this.gonder({t:"bic",g:_?1:0,h:M.id})):(y.i>=0&&(this.ses.cal("kesT",{g:.5,duz:1}),this.ef.carpma(b.x+A[0]*1.9*y.t,b.y+A[1]*1.9*y.t,b.z+A[2]*1.9*y.t,y.nx,y.ny,y.nz,this.w.f[y.i].m,!0)),this.gonder({t:"bic",g:0,h:0}))}));return}if(i.tur==="el"){if(o)return;if(!this.elB)(r||s.fare2)&&t>=this.cekBit&&this.env.el[e]>0&&(this.elB={n:t,h:s.fare2&&!r},this.elde.oyna("pim",9),this.ses.cal("pim",{g:.5,duz:1}));else if(!r&&!s.fare2&&t-this.elB.n>300){let _=this.elB.h;this.elB=null,this.elde.oyna("at",.42),this.ses.cal("at",{g:.6,duz:1});let b=this.g,v=this.kam,A=eh([v.x,v.y,v.z],this.yaw,this.pitch,[b.vx,b.vy,b.vz],_);this.env.el[e]--,this.zamanla(90,()=>this.gonder({t:"el",tip:e,o:A.o.map(M=>+M.toFixed(3)),v:A.v.map(M=>+M.toFixed(3))})),this.sonraki=t+600,this.zamanla(430,()=>{this.env.el[e]>0?(this.sil=null,this.sec(e)):this.sec(this.onc&&this.varMi(this.onc)?this.onc:this.enIyi())})}else this.elB&&(this.elB.h=s.fare2&&!r?!0:r?!1:this.elB.h);return}if(e==="c4")return;i.durbun&&(s.fare2&&!this.fB&&t>=this.cekBit&&!this.dolBit&&(this.zum=(this.zum+1)%(i.durbun.length+1),this.ses.cal("durb",{g:.4,duz:1})),this.fB=s.fare2,this.zumG&&t>=this.zumG&&(this.zum=this.zumE,this.zumG=0));let l=this.mer();if(!l||l.m<=0&&(a&&t>=this.sonraki&&(this.ses.cal("bos",{g:.5,duz:1}),this.sonraki=t+200),!this.dolBit&&t>this.sonraki+60&&this.doldur(),!this.dolBit)||!r||!(i.oto||a||this.tetG&&t-this.tetG<120))return;if(t<this.sonraki||t<this.cekBit){a&&(this.tetG=t);return}if(this.dolBit)if(i.tekTek&&l.m>0)this.dolBit=0,this.zl=[];else return;if(o||(this.tetG=0,l.m<=0))return;let h=6e4/i.rpm;this.sonraki=Math.max(t-8,this.sonraki+h>t?this.sonraki:0)+h,this.sonraki<t&&(this.sonraki=t+h),this.sonAt=t,l.m--;let u=this.g,f=Math.hypot(u.vx,u.vz)/(i.hiz*.0254),c=Aa(i,u,f,this.zum>0,this.isi),d=this.kam,p=this.yaw-this.pun.x*Zn,x=_u(this.pitch+this.pun.y*Zn,-1.55,1.55),m=th(this.w,this.hedefler(),[d.x,d.y,d.z],p,x,i,c);this.gonder({t:"at",s:e,...m});let g=this.namluYeri();if(this.izler(m.u,m.n,g.x,g.y,g.z,i),this.elde.ates(i),this.ef.namlu(g.x,g.y,g.z,{...i,sessiz:i.sessiz||this.zum>0},[-Math.sin(p),0,-Math.cos(p)]),!this.zum&&i.tur!=="nisanci"&&i.tur!=="pompali"){let _=Math.cos(this.yaw),b=Math.sin(this.yaw);this.ef.kovan(d.x+_*.16-b*.4,d.y-.12,d.z-b*.16-_*.4,_,-b)}if(this.ses.cal(i.ses,{g:i.sessiz?.55:.85,yan:i.sessiz?.12:.4}),i.desen){let _=Math.min(i.desen.length-1,Math.floor(this.atS)),b=i.desen[_],v=i.desen[Math.min(i.desen.length-1,_+1)];this.pun.x+=v[0]-b[0]+(Math.random()-.5)*.16,this.pun.y+=v[1]-b[1]+(_===0?.25:0)}else this.pun.y+=i.itme||1,this.pun.x+=(Math.random()-.5)*(i.itme||1)*.35;this.atS++,this.isi=Math.min(120,this.isi+i.sap[4]),i.tur==="nisanci"&&(this.zamanla(180,()=>this.ses.cal("surgu",{g:.5,duz:1})),this.zum&&(this.zumE=this.zum,this.zum=0,this.zumG=t+h*.86)),i.tur==="pompali"&&this.zamanla(220,()=>this.ses.cal("pompa",{g:.55,duz:1})),l.m===0&&(this.sonraki+=80)}namluYeri(){let t=this.elde.namlu.clone(),e=this.app.kam;return this.zum?t.set(.02,-.06,-.5):(t.x*=1.15,t.y*=1.15),t.applyQuaternion(e.quaternion).add(e.position)}hedefler(){let t=this.bk(),e=[];for(let i of this.k.values())i.id!==this.ben&&i.canli&&i.ciz&&(this.dm||i.tk!==t?.tk)&&e.push({id:i.id,x:i.ciz.x,y:i.ciz.y,z:i.ciz.z,yaw:i.ciz.yaw,cuk:i.gor.cuk});return e}tus(t){let e=+t.slice(5)-1;if(this.mag.acik){if(/^Digit[1-9]$/.test(t))return this.mag.tus(e);if(t==="KeyB")return this.kapaMag();if(t==="Backspace")return this.mag.geri()}if(t==="KeyB")return this.acMag();if(!this.canli){t==="Space"&&this.izSonraki(1);return}let i=this.env;switch(t){case"Digit1":return i.bir&&this.sec(i.bir.s);case"Digit2":return i.iki&&this.sec(i.iki.s);case"Digit3":return this.sec("bicak");case"Digit4":{let s=vu.filter(a=>i.el[a]>0),r=s.indexOf(this.sil);s.length&&this.sec(s[(r+1)%s.length]);return}case"Digit5":return this.sec("c4");case"KeyQ":return this.onc&&this.varMi(this.onc)?this.sec(this.onc):this.sec(this.enIyi());case"KeyR":return this.doldur();case"KeyF":!this.dolBit&&!this.elde.an&&this.sil!=="c4"&&this.elde.oyna("bak",2.6);return;case"KeyG":{if(Xt[this.sil].yuva<=2||this.sil==="c4"){let r=this.mer();this.gonder({t:"brk",s:this.sil}),r?i.bir===r?i.bir=null:i.iki=null:i.c4=!1,this.sil=null,this.sec(this.enIyi()),this.ses.cal("at",{g:.4,duz:1})}return}case"KeyE":{let s=this.yerBak();s&&!this.kulYer()&&this.gonder({t:"al",id:s.id});return}}}teker(t){if(!this.canli||this.mag.acik)return;let e=this.env,i=[e.bir?.s,e.iki?.s,"bicak",...vu.filter(r=>e.el[r]>0),e.c4?"c4":null].filter(Boolean),s=i.indexOf(this.sil);this.sec(i[(s+(t>0?1:-1)+i.length)%i.length])}tikla(t){if(this.mag.acik){t===0?this.mag.tik():this.kapaMag();return}this.canli||this.izSonraki(t===2?-1:1)}satAcik(){let t=this.d,e=this.m.alim[this.bk()?.tk],i=this.g;return!this.canli||!t?!1:this.dm?!0:(t.faz==="don"||t.faz==="oyun")&&this.saat()<this.env.sat&&e&&i.x>e[0]-.5&&i.x<e[2]+.5&&i.z>e[1]-.5&&i.z<e[3]+.5}acMag(){if(this.canli){if(!this.satAcik()){this.hud.ipucu(this.saat()>=this.env.sat?"Sat\u0131n alma s\xFCresi doldu":"Do\u011Fdu\u011Fun b\xF6lgede sat\u0131n alabilirsin",2),this.ses.cal("hata",{g:.4,duz:1});return}this.app.magAc=!1,this.mag.ac(this.env,this.bk().tk,this.dm),this.ses.cal("tikla",{duz:1}),this.app.girdi.fare0=!1}}kapaMag(){this.mag.acik&&(this.mag.kapat(),this.app.girdi.fare0=!1,this.tetB=!0)}yerBak(){if(!this.d)return null;let t=this.kam,e=Math.cos(t.pitch),i=[-Math.sin(t.yaw)*e,Math.sin(t.pitch),-Math.cos(t.yaw)*e],s=null,r=.93;for(let a of this.d.yer){let o=a.x-t.x,l=a.h+.05-t.y,h=a.z-t.z,u=Math.hypot(o,l,h);if(u>2.7)continue;let f=(o*i[0]+l*i[1]+h*i[2])/u;f>r&&(r=f,s=a)}return s}bolge(){let t=this.g;return this.m.hedef.find(e=>t.x>e.k[0]&&t.x<e.k[2]&&t.z>e.k[1]&&t.z<e.k[3]&&t.y>e.k[4]&&t.y<e.k[5])}kulYer(){let t=this.d,e=this.bk();if(!t||!this.canli||this.dm)return null;if(e?.tk==="A"&&this.env.c4&&t.faz==="oyun"&&this.bolge())return"kur";let i=t.c4;return e?.tk==="S"&&(i.d==="kurulu"||i.d==="coz")&&t.faz==="kurulu"&&Math.hypot(this.g.x-i.x,this.g.z-i.z)<1.4&&Math.abs(this.g.y-i.y)<1.3?"coz":null}izAday(){let t=this.bk();return[...this.k.values()].filter(e=>e.id!==this.ben&&e.canli&&e.ciz&&(this.dm||e.tk===t?.tk))}izSonraki(t){if(performance.now()-this.olT<700)return;let e=this.izAday();if(!e.length){this.iz=null;return}let i=e.findIndex(s=>s.id===this.iz);this.iz=e[(i+t+e.length)%e.length].id}fare(t,e){if(this.mag.acik){this.mag.tasi(t,e);return}if(!this.canli)return;let i=Math.tan(this.vf/2)/Math.tan(this.app.ayar.fov*Zn/2)||1,s=this.app.ayar.hassas*.022*Zn*(this.zum?i*1:1);this.yaw=ph(this.yaw-t*s),this.pitch=_u(this.pitch-e*s,-1.55,1.55),this.dx+=t*s,this.dy+=e*s}kare(t){let e=performance.now(),i=this.app.girdi,s=!this.app.kilitli,r=this.g,a=this.d;for(let p=0;p<this.zl.length;p++){let x=this.zl[p];e>=x.t&&(this.zl.splice(p--,1),x.no===this.silNo&&(this.canli||x.no===void 0)&&x.f())}let o=Xt[this.sil]||Xt.bicak,l=this.kulYer(),h=!1;this.canli&&!s&&(l==="kur"&&(i.t.KeyE||this.sil==="c4"&&i.fare0)&&(this.sil!=="c4"&&this.sec("c4"),h=!0),l==="coz"&&i.t.KeyE&&(h=!0)),this.kul=h&&r.yer;let u=this.kul&&(a?.c4.d==="kur"||a?.c4.d==="coz")&&a.c4.kim===this.ben;if(this.canli){let p=!this.dm&&(a?.faz==="don"||a?.faz==="bekle")||a?.faz==="bitti",x=s||this.app.yaziyor,m={ileri:x?0:(i.t.KeyW||i.t.ArrowUp?1:0)-(i.t.KeyS||i.t.ArrowDown?1:0),yan:x?0:(i.t.KeyD||i.t.ArrowRight?1:0)-(i.t.KeyA||i.t.ArrowLeft?1:0),zipla:!x&&!!i.t.Space,comel:!x&&!!(i.t.KeyC||i.t.ControlLeft)||this.kul&&l==="coz",yuru:!!i.t.ShiftLeft,yaw:this.yaw,azami:(this.zum&&o.hizD?o.hizD:o.hiz)*.0254,kilit:p||this.kul};for(this.bir_=Math.min(.12,this.bir_+t);this.bir_>=$n;){this.bir_-=$n,this.eski.x=r.x,this.eski.y=r.y,this.eski.z=r.z;let M=r.yer;jl(this.w,r,m,$n),r.kay&&(this.adimY+=r.kay,r.kay=0),this.adimY*=Math.exp(-$n*13),r.inis>3.2&&(this.elde.dus=0,this.inis=r.inis,this.vk.y-=Math.min(4,r.inis*.16),r.inis>5&&this.ses.cal("inis",{g:Math.min(.7,r.inis*.06),duz:1}),this.adimSes(r,.5,!0)),r.dusus&&(this.gonder({t:"dus",h:Math.round(r.dusus)}),r.dusus=0),this.ayir($n),this.gozY+=(_s(r)-this.gozY)*Math.min(1,$n*26);let y=Math.hypot(r.vx,r.vz);r.yer&&y>1&&(this.ayakY+=y*$n,this.ayakY>(y>3.4?2.05:1.5)&&(this.ayakY=0,y>3.4&&!r.egik&&this.adimSes(r,.3,!0)))}let g=this.bir_/$n,_=this.kam;_.x=this.eski.x+(r.x-this.eski.x)*g,_.y=this.eski.y+(r.y-this.eski.y)*g+this.gozY-this.adimY,_.z=this.eski.z+(r.z-this.eski.z)*g,_.yaw=this.yaw,_.pitch=this.pitch,!s&&!this.app.yaziyor?this.atesEt(e):this.tetB=!0;let b=6e4/(o.rpm||100);if(e-this.sonAt>b*1.25){let M=Math.exp(-t*(o.desen?7.5:6.5));this.pun.x*=M,this.pun.y*=M,this.atS*=Math.exp(-t*6)}this.isi*=Math.exp(-t/Math.max(.05,(o.top||.3)*.42));let v=Math.exp(-t*9);this.vk.x*=v,this.vk.y*=v,this.gonT+=t;let A=this.app.gonderAralik();if(this.gonT>=A){this.gonT=Math.min(A,this.gonT-A);let M=this.mer();this.app.gonderDurum(xp({dn:this.dn,bay:1|(r.egik?2:0)|(r.yer?4:0)|(this.zum?16:0)|(this.dolBit?32:0)|(this.kul?64:0),sil:Li.indexOf(this.sil),x:r.x,y:r.y,z:r.z,yaw:this.yaw,pitch:this.pitch,m:M?.m??0,y2:M?.y??0},this.sira++))}}this.digerleri(t,e),this.kamera(t,e,o),this.sahneC4(e),this.gorunenler(e);let f=this.kam,c=Math.cos(f.pitch);this.ses.dinle(f.x,f.y,f.z,f.yaw,f.pitch),this.ef.guncelle(t,f,this.saat(),(p,x)=>this.ses.cal("sek",{x:p.x,y:p.y,z:p.z,g:Math.min(.8,x*.12),ref:2.5,uz:30})),Zl(t),this.golgeler();let d=Math.hypot(r.vx,r.vz)/6.2;this.elde.gorun=this.canli?1:0,this.canli&&(u&&l==="kur"?(this.elde.an?.ad!=="kur"&&this.elde.oyna("kur",99),e>this.kurSes&&(this.kurSes=e+340,this.ses.cal("tus",{g:.5,duz:1,hiz:.9+Math.random()*.3}))):this.elde.an?.ad==="kur"&&(this.elde.an=null),u&&l==="coz"&&e>this.kurSes&&(this.kurSes=e+900,this.ses.cal("coz",{g:.5,duz:1})),this.elde.guncelle(t,{hiz:Math.min(1,d),yer:r.yer,dx:this.dx,dy:this.dy,harita:this.h,x:f.x,y:f.y-.2,z:f.z,cuk:r.cuk,inis:this.inis||0,zum:this.zum>0,bos:this.mer()?.m===0}),this.inis=0),this.dx=this.dy=0,this.gosterge(t,e,o,l,u)}adimSes(t,e,i){let s=this.w.tara(t.x,t.y+.3,t.z,t.x,t.y-.3,t.z,.15,.02,.15,!0),r=s.i>=0?bn[qi[this.w.f[s.i].m]]?.ses:"tas";this.ses.cal("a_"+(r||"tas"),i?{g:e,duz:1}:{x:t.x,y:t.y+.1,z:t.z,g:e,ref:3.2,rol:1.25,uz:26,yan:.3})}ayir(t){let e=this.g;for(let i of this.k.values()){if(i.id===this.ben||!i.canli||!i.ciz)continue;let s=e.x-i.ciz.x,r=e.z-i.ciz.z,a=Math.hypot(s,r);if(a<.74&&a>.001&&Math.abs(i.ciz.y-e.y)<1.5){let o=Math.min(.74-a,t*5),l=Tn(e)/2,h=this.w.tara(e.x,e.y+l+.02,e.z,e.x+s/a*o,e.y+l+.02,e.z+r/a*o,.38,l,.38,!0);h.ic||(e.x+=s/a*o*h.t,e.z+=r/a*o*h.t)}}}digerleri(t,e){let i=Math.max(this.app.dogrudan()?85:210,Math.min(300,60+(this.ttr||0)*3));this.gec=(this.gec||i)+(i-(this.gec||i))*Math.min(1,t);let s=this.saat()-this.gec,r=this.kam.x,a=this.kam.z;for(let o of this.k.values()){if(o.id===this.ben||!o.gor)continue;let l=o.tam;if(!l.length){o.gor.gor=!1,o.gor.kok.visible=!1;continue}for(;l.length>2&&l[1].t<=s;)l.shift();let h=l[0],u=l[1]||h,f=u.t>h.t?(s-h.t)/(u.t-h.t):0;f=_u(f,0,1.6);let c=o.ciz||={x:h.x,y:h.y,z:h.z},d=o.sonP||h,p=h.x+(u.x-h.x)*f,x=h.y+(u.y-h.y)*Math.min(1,f),m=h.z+(u.z-h.z)*f,g=(u.t-h.t)/1e3,_=!!(u.bay&1)&&o.canli;if(_)c.vx=g>.001?(u.x-h.x)/g:0,c.vz=g>.001?(u.z-h.z)/g:0,c.x=p,c.y=x,c.z=m,c.yaw=h.yaw+ph(u.yaw-h.yaw)*Math.min(1,f),c.pitch=h.pitch+(u.pitch-h.pitch)*Math.min(1,f),c.cuk=!!(u.bay&2),c.yer=!!(u.bay&4),c.dol=!!(u.bay&32),c.c4=!!(u.bay&128),c.kul=!!(u.bay&64);else if(o.canli===!1){c.vx=c.vz=0;let v=this.w.tara(c.x,c.y+.5,c.z,c.x,c.y-4,c.z,.1,.05,.1,!1);v.t<1&&(c.y=Math.max(c.y-t*7,c.y+.5-4.5*v.t-.05))}if(c.canli=_,c.olYon=o.olY,_&&!o.canliO&&(o.gor.ol=0,o.gor.cuk=0),o.canliO=_,!_&&!o.canli&&!o.ciz.gorul&&o.gor.ol===0&&!o.olY&&o.olY!==0){o.gor.gor=!1,o.gor.kok.visible=!1;continue}o.gor.gor=!(this.iz===o.id&&this.izIlk),Li[u.sil]&&o.gor.silah(Li[u.sil]);let b=Math.hypot(c.x-r,c.z-a);if(o.gor.guncelle(c,t,this.h,b>25),_){let v=Math.hypot(c.vx,c.vz);if(c.yer&&v>3.4&&!c.cuk&&(o.adU+=v*t,o.adU>2.05&&(o.adU=0,this.adimSes(c,.95))),c.dol&&!o.dolO){let A={x:c.x,y:c.y+1.2,z:c.z,g:.55,ref:2,uz:16};this.ses.cal("s_cik",A),this.ses.cal("s_tak",{...A,gec:1})}o.dolO=c.dol,c.yer?(o.hav>.32&&this.ses.cal("inis",{x:c.x,y:c.y,z:c.z,g:.6,ref:2.5,uz:22}),o.hav=0):o.hav=(o.hav||0)+t}}}kamera(t,e,i){let s=this.kam,r=this.app.kam,a=this.app.ayar.fov,o=a;this.canli&&this.zum&&i.durbun&&(o=i.durbun[this.zum-1]*a/90),this.fov+=(o-this.fov)*(1-Math.exp(-t*30)),Math.abs(this.fov-o)<.1&&(this.fov=o),this.vf=2*Math.atan(Math.tan(this.fov*Zn/2)*3/4);let l=0;if(this.canli)this.iz=null;else{let c=this.olT?(e-this.olT)/1e3:9;if(c>1.9&&!this.iz){let p=this.izAday();p.length&&(this.iz=p[0].id)}let d=this.iz&&this.k.get(this.iz);if(d&&(!d.canli||!d.ciz)&&(this.iz=null,d=null),d){let p=d.ciz;this.izY=this.izY===void 0?p.yaw:this.izY+ph(p.yaw-this.izY)*Math.min(1,t*9),this.izP=(this.izP||0)+((p.pitch||0)-(this.izP||0))*Math.min(1,t*9);let x=Math.cos(this.izP),m=p.y+(p.cuk?1.35:1.85),g=Math.sin(this.izY),_=Math.cos(this.izY),b=p.x+_*.35,v=p.z-g*.35,A=g*x,M=-Math.sin(this.izP)+.12,y=_*x,T=this.w.tara(b,m,v,b+A*2.4,m+M*2.4,v+y*2.4,.16,.16,.16,!1);s.x=b+A*2.4*T.t,s.y=m+M*2.4*T.t,s.z=v+y*2.4*T.t,s.yaw=this.izY,s.pitch=this.izP,this.hud.izle(`<b class="c${d.tk}">${$i(d.ad)}</b><br>${d.can} can, ${Xt[Li[d.tam[d.tam.length-1]?.sil]]?.ad||""}. De\u011Fi\u015Ftirmek i\xE7in t\u0131kla.`)}else if(this.olK){let p=Math.min(1,c/.7),x=p*p*(3-2*p),m=this.w.tara(this.olK.x,this.olK.y,this.olK.z,this.olK.x,this.olK.y-1.35,this.olK.z,.12,.12,.12,!1);s.x=this.olK.x,s.y=this.olK.y-1.35*m.t*x,s.z=this.olK.z,s.yaw=this.olK.yaw,s.pitch=this.pitch*(1-x)+.12*x,l=x*.22,this.hud.izle(this.olY)}else{let p=this.m.mkam?.[0]||this.m.dogS[0];s.x=p[0],s.y=p[1]+1.7,s.z=p[2],s.yaw=p[3],s.pitch=0}}let h=this.ef.sars*this.ef.sars*.05,u=this.canli?s.pitch+(this.pun.y*.5+this.vk.y)*Zn:s.pitch,f=this.canli?s.yaw-(this.pun.x*.5+this.vk.x*.4)*Zn:s.yaw;r.rotation.set(u+(Math.random()-.5)*h,f+(Math.random()-.5)*h,l+(Math.random()-.5)*h*.6,"YXZ"),r.position.set(s.x,s.y,s.z),r.fov=this.vf/Zn,r.updateProjectionMatrix(),ue.uKam.value.set(s.x,s.y,s.z)}golgeler(){let t=[];this.canli&&t.push([0,this.g.x,this.eski.y,this.g.z,this.g.egik?1.3:1.8]);for(let i of this.k.values())if(i.gor&&i.ciz&&i.gor.gor){let s=(i.ciz.x-this.kam.x)**2+(i.ciz.z-this.kam.z)**2;s<2500&&t.push([s,i.ciz.x,i.ciz.y,i.ciz.z,i.ciz.canli?i.ciz.cuk?1.3:1.8:.35])}t.sort((i,s)=>i[0]-s[0]);let e=Math.min(this.app.ayar.kalite>1?ba:4,t.length);ue.uGn.value=e;for(let i=0;i<e;i++)ue.uG.value[i].set(t[i][1],t[i][2],t[i][3],t[i][4])}sahneC4(t){let e=this.d?.c4;if(!e||e.d!=="kurulu"&&e.d!=="coz"||this.d.faz!=="kurulu")return;let i=(e.son-this.saat())/1e3;i>0&&t>=this.bipT&&(this.bipT=t+1e3*Math.max(.1,.08+.92*Math.min(1,i/38)),this.ses.cal("bip",{x:e.x,y:e.y+.1,z:e.z,g:.9,ref:4.5,rol:.9,uz:70,sabit:1,yan:.3}),this.ef.ek(e.x,e.y+.14,e.z,0,0,0,{s:.14,b0:.5,b1:.35,r:[5,.4,.2],tip:1,ek:1}))}gorunenler(t){if(t<this.gorT)return;this.gorT=t+160;let e=this.bk();if(!e||this.dm&&!this.canli)return;let i=[...this.k.values()].filter(s=>s.canli&&(s.id===this.ben?this.canli:!this.dm&&s.tk===e.tk&&s.ciz));for(let s of this.k.values())if(!(s.id===this.ben||!s.canli||!s.ciz||!this.dm&&s.tk===e.tk))for(let r of i){let a=r.id===this.ben?{x:this.kam.x,y:this.kam.y,z:this.kam.z,yaw:this.yaw}:{x:r.ciz.x,y:r.ciz.y+1.6,z:r.ciz.z,yaw:r.ciz.yaw},o=s.ciz.x-a.x,l=s.ciz.z-a.z;if(!(Math.hypot(o,l)>60||Math.abs(ph(Math.atan2(-o,-l)-a.yaw))>.95)&&this.w.gorur(a.x,a.y,a.z,s.ciz.x,s.ciz.y+1.5,s.ciz.z)){this.gorulen.set(s.id,t);break}}}gosterge(t,e,i,s,r){let a=this.hud,o=this.d,l=this.bk(),h=this.env;if(a.kare(t,this.kam.yaw),this.kor>0){this.kor=Math.max(0,this.kor-t);let x=this.kor/this.korB;G("flas").style.opacity=this.canli?Math.min(1,x*2.1):0,this.kor||(G("flas").style.opacity=0)}G("sisi").style.opacity=Math.min(.97,this.ef.ic||0),G("durb").style.display=this.canli&&this.zum&&i.durbun?"block":"none";let u=Math.hypot(this.g.vx,this.g.vz)/((i.hiz||250)*.0254),f=i.sap?Aa(i,this.g,u,!1,this.isi)*1e3:0;if(a.rk=this.app.ayar.nisan,a.nisan(4+Math.min(26,Math.max(0,f-4)*.16),this.canli&&!this.zum&&i.tur!=="nisanci"&&!this.mag.acik&&o?.faz!=="bitti"),this.hT-=t,this.rT-=t,!o)return;if(this.rT<=0){this.rT=.045;let x=[];for(let _ of this.k.values()){if(_.id===this.ben||!_.ciz)continue;if(!this.dm&&_.tk===l?.tk)x.push({..._.ciz,dost:1,r:wa[_.tk],olu:!_.canli,yaw:_.ciz.yaw||0});else{let v=e-(this.gorulen.get(_.id)||-1e9);_.canli&&v<1500&&x.push({..._.ciz,r:"#ef5a43",al:1-Math.max(0,v-700)/800,yaw:_.ciz.yaw||0})}}let m=o.c4,g=l?.tk==="A";this.radar.ciz(this.kam.x,this.canli?this.g.y:this.kam.y-1.6,this.kam.z,this.kam.yaw,x,m.d==="kurulu"||m.d==="coz"||g&&m.d==="yer"?{x:m.x,z:m.z,yan:m.d!=="yer"&&Math.floor(e/300)%2}:null,this.dm?[]:this.m.hedef)}if(this.hT>0)return;this.hT=.08,a.can(this.canli?h.can:0,this.canli?h.zirh:0,h.kask),a.para(h.para,this.dm),a.ust(o,this.saat()),this.canli&&(a.mermi(this.sil,this.mer(),h.el[this.sil]||0),a.silahlar(h,this.sil));for(let x of["sag","mer","slh","par"])G(x).style.visibility=this.canli?"visible":"hidden";let c=this.m.yerler.find(x=>this.kam.x>=x.k[0]&&this.kam.x<=x.k[2]&&this.kam.z>=x.k[1]&&this.kam.z<=x.k[3]&&this.kam.y-1.6>=x.k[4]-.5&&this.kam.y-1.6<=x.k[5]);a.yer(c?.ad||""),a.bilgi(this.app.ayar.hizGoster?`${Math.round(this.fps)} kare, ${this.app.gecikme()}`:"");let d=o.c4;r||(d.d==="kur"||d.d==="coz")&&d.kim===this.iz?a.ilerleme(d.d==="kur"?"Bomba kuruluyor":`Bomba \xE7\xF6z\xFCl\xFCyor${l?.kit||d.sure<6e3?" (kit)":""}`,(this.saat()-d.bas)/d.sure):a.ilerleme(null);let p="";if(this.canli&&!this.mag.acik&&!r)if(s==="kur")p="Bombay\u0131 kurmak i\xE7in <kbd>E</kbd> bas\u0131l\u0131 tut";else if(s==="coz")p="Bombay\u0131 \xE7\xF6zmek i\xE7in <kbd>E</kbd> bas\u0131l\u0131 tut";else{let x=this.yerBak();x?p=`<kbd>E</kbd> ${$i(Xt[x.s].ad)} al`:this.sil==="c4"&&o.faz==="oyun"?p="Bomba yaln\u0131zca A ve B alanlar\u0131nda kurulur":o.faz==="don"&&this.satAcik()&&!h.bir&&h.para>1e3&&(p="<kbd>B</kbd> ile silah al")}a.ipucu(p),this.mag.acik&&(this.satAcik()?G("mSr").textContent=this.dm?"Say\u0131 tu\u015Flar\u0131yla ya da fareyle se\xE7":`${Math.max(0,Math.ceil((h.sat-this.saat())/1e3))} saniye kald\u0131. Say\u0131 tu\u015Flar\u0131yla ya da fareyle se\xE7.`:this.kapaMag()),(this.skorA||this.bitG())&&this.skor()}bitG(){return this.d?.faz==="bitti"&&performance.now()>(this.bitT||0)}skor(){let t=this.d;if(!t)return;let e=t.faz==="bitti",i=this.bk(),s=this.bitN;bp(t,[...this.k.values()].map(r=>({...r,gizli:!e&&r.tk!==i?.tk})),this.ben,e&&s?this.dm?`${this.k.get(s.en)?.ad||""} kazand\u0131`:`${gr[s.kaz]} kazand\u0131`:this.m.baslik,e?"":this.dm?"\xD6l\xFCm ma\xE7\u0131, 30 \xF6ld\xFCrme":`${t.tur}. tur, ${t.hedef} tur alan kazan\u0131r`,e),this.app.skorGoster(!0,e)}yoket(){this.kapaMag();for(let t of this.k.values())t.gor?.yoket();this.k.clear(),this.ef.yoket(),this.ses.ortamDur(),this.ses.gor=null,this.hud.sifirla(),ue.uGn.value=0}};var Jn=new TextEncoder,gh=new TextDecoder,dn=n=>{let t=new Uint32Array(n);return crypto.getRandomValues(t),Array.from(t,e=>"ABCDEFGHJKMNPQRSTUVWXYZ23456789"[e%31]).join("")},Pa=globalThis.BASKIN_AG||{},xv=Pa.mqtt||[["wss://broker.emqx.io:8084/mqtt"],["wss://broker.hivemq.com:8884/mqtt"],["wss://public.cloud.shiftr.io/mqtt","public","public"],["wss://test.mosquitto.org:8081/mqtt"]],Sp=Pa.peer===void 0?"wss://0.peerjs.com/peerjs?key=peerjs":Pa.peer,_v=Pa.ice||[{urls:["stun:stun.l.google.com:19302","stun:stun.cloudflare.com:3478"]},{urls:["turn:eu-0.turn.peerjs.com:3478","turn:us-0.turn.peerjs.com:3478"],username:"peerjs",credential:"peerjsp"}],mi=()=>performance.now(),un={l:new Set,w:null};function Mr(n,t){let e={ms:n,f:t,s:mi()};if(un.l.add(e),!un.w){let i=()=>{let s=mi();for(let r of[...un.l])if(s-r.s>=r.ms-4){r.s=s;try{r.f()}catch(a){console.error(a)}}};try{let s=new Worker(URL.createObjectURL(new Blob(["setInterval(()=>postMessage(0),1000/60)"],{type:"text/javascript"})));s.onmessage=i,un.w=()=>s.terminate()}catch{let r=setInterval(i,16);un.w=()=>clearInterval(r)}}return()=>{un.l.delete(e),!un.l.size&&un.w&&(un.w(),un.w=null)}}var Mu=class{constructor([t,e,i],s,r,a){Object.assign(this,{url:t,kul:e,sif:i,konu:s,onmsg:r,onst:a,ok:!1,w:1e3,bitti:!1}),this.bag()}str(t){let e=Jn.encode(t);return[e.length>>8,e.length&255,...e]}pkt(t,e){let i=e.length,s=[];do{let a=i%128;i=i>>7,s.push(i?a|128:a)}while(i);let r=new Uint8Array(1+s.length+e.length);return r[0]=t,r.set(s,1),r.set(e,1+s.length),r}bag(){if(this.bitti)return;clearTimeout(this.rt),this.pt?.(),this.buf=new Uint8Array(0);let t;try{t=this.ws=new WebSocket(this.url,"mqtt")}catch{return this.tekrar()}t.binaryType="arraybuffer";let e=setTimeout(()=>{!this.ok&&t===this.ws&&this.koptu(t)},9e3);t.onopen=()=>t.send(this.pkt(16,[...this.str("MQTT"),4,2|(this.kul?192:0),0,30,...this.str("bskn"+dn(14)),...this.kul?[...this.str(this.kul),...this.str(this.sif)]:[]])),t.onmessage=i=>{if(t!==this.ws)return;this.last=Date.now();let s=new Uint8Array(i.data),r=new Uint8Array(this.buf.length+s.length);r.set(this.buf),r.set(s,this.buf.length),this.buf=r,this.oku()},t.onclose=()=>{clearTimeout(e),this.koptu(t)},t.onerror=()=>{}}koptu(t){if(t!==this.ws)return;this.ws=null;let e=this.ok;this.ok=!1,this.pt?.();try{t.close()}catch{}e&&this.onst(!1),this.tekrar()}tekrar(){this.bitti||(clearTimeout(this.rt),this.rt=setTimeout(()=>this.bag(),this.w),this.w=Math.min(this.w*1.8,2e4))}oku(){for(;;){let t=this.buf,e=0,i=1,s=1;for(;;){if(s>=t.length)return;let o=t[s++];if(e+=(o&127)*i,i*=128,!(o&128))break;if(s>4)return this.koptu(this.ws)}if(t.length<s+e)return;let r=t[0],a=t.slice(s,s+e);if(this.buf=t.slice(s+e),r>>4===2){if(a[1]!==0)return this.koptu(this.ws);this.ws.send(this.pkt(130,[0,1,...this.str(this.konu),0])),this.pt?.(),this.pt=Mr(15e3,()=>{Date.now()-this.last>45e3?this.koptu(this.ws):this.ws?.readyState===1&&this.ws.send(new Uint8Array([192,0]))})}else if(r>>4===9)this.ok=!0,this.w=1e3,this.onst(!0);else if(r>>4===3){let o=a[0]<<8|a[1];this.onmsg(a.slice(2+o))}}}yay(t,e){if(!this.ok||this.ws?.readyState!==1||this.ws.bufferedAmount>6e4)return!1;let i=Jn.encode(t),s=new Uint8Array(2+i.length+e.length);return s[0]=i.length>>8,s[1]=i.length&255,s.set(i,2),s.set(e,2+i.length),this.ws.send(this.pkt(48,s)),!0}kapat(){this.bitti=!0,clearTimeout(this.rt),this.pt?.();try{this.ws?.close()}catch{}}},vv=n=>{let t="";for(let e=0;e<n.length;e++)t+=String.fromCharCode(n[e]);return btoa(t)},Mv=n=>Uint8Array.from(atob(n),t=>t.charCodeAt(0)),bu=class{constructor(t,e,i,s){Object.assign(this,{id:t,tok:e,onmsg:i,onst:s,ok:!1,w:1500,bitti:!1}),this.bag()}bag(){if(this.bitti)return;let t;try{t=this.ws=new WebSocket(`${Sp}&id=${this.id}&token=${this.tok}&version=1.5.5`)}catch{return}t.onmessage=e=>{let i;try{i=JSON.parse(e.data)}catch{return}if(i.type==="OPEN")this.ok=!0,this.w=1500,this.onst(!0);else if(i.type==="OFFER"&&i.payload?.v)try{this.onmsg(Mv(i.payload.v))}catch{}},t.onclose=()=>{t===this.ws&&(this.ok=!1,this.pt?.(),this.bitti||(this.rt=setTimeout(()=>this.bag(),this.w),this.w=Math.min(this.w*2,3e4)))},t.onerror=()=>{},this.pt?.(),this.pt=Mr(5e3,()=>{t.readyState===1&&t.send('{"type":"HEARTBEAT"}')})}yay(t,e){this.ok&&this.ws.readyState===1&&this.ws.send(JSON.stringify({type:"OFFER",dst:t,payload:{v:vv(e)}}))}kapat(){this.bitti=!0,clearTimeout(this.rt),this.pt?.();try{this.ws?.close()}catch{}}},yh=class{constructor(t,e,i,s){this.kod=t,this.ben=e,this.al=i,this.durum=s,this.gor=new Set,this.hat=[]}async basla(){let t=await crypto.subtle.importKey("raw",Jn.encode(this.kod),"PBKDF2",!1,["deriveBits"]),e=new Uint8Array(await crypto.subtle.deriveBits({name:"PBKDF2",hash:"SHA-256",salt:Jn.encode("baskin-2"),iterations:12e4},t,384));this.key=await crypto.subtle.importKey("raw",e.slice(0,32),"AES-GCM",!1,["encrypt","decrypt"]),this.taban=[...e.slice(32)].map(i=>i.toString(16).padStart(2,"0")).join(""),!this.bitti&&(this.hat=xv.map((i,s)=>new Mu(i,this.konu(this.ben),r=>this.gelen(r,s),()=>this.durum())),Sp&&(this.peer=new bu("bk"+this.taban+this.ben,this.ben==="h"?"t"+this.taban.slice(0,10):dn(12),i=>this.gelen(i,-1),()=>this.durum())))}konu(t){return`baskin/${this.taban}/${t}`}acik(){return this.hat.filter(t=>t.ok).length+(this.peer?.ok?1:0)}aktarir(){return this.hat.some(t=>t.ok)}async sifre(t){let e=crypto.getRandomValues(new Uint8Array(12)),i=new Uint8Array(await crypto.subtle.encrypt({name:"AES-GCM",iv:e},this.key,t)),s=new Uint8Array(12+i.length);return s.set(e),s.set(i,12),s}cerceve(t,e){let i=Jn.encode(this.ben.padEnd(8," ")),s=new Uint8Array(13+e.length);return s[0]=t,s.set(i,1),crypto.getRandomValues(s.subarray(9,13)),s.set(e,13),s}async kontrol(t,e){if(!this.key)return;let i=await this.sifre(this.cerceve(1,Jn.encode(JSON.stringify(e))));for(let s of this.hat)s.yay(this.konu(t),i);this.peer?.yay("bk"+this.taban+t,i)}async veri(t,e,i,s){if(!this.key)return;let r=await this.sifre(this.cerceve(e,i)),a=this.hat[s];if(!(a?.ok&&a.yay(this.konu(t),r))){for(let o of this.hat)if(o.yay(this.konu(t),r))return}}async gelen(t,e){let i;try{i=new Uint8Array(await crypto.subtle.decrypt({name:"AES-GCM",iv:t.slice(0,12)},this.key,t.slice(12)))}catch{return}let s=i[0],r=gh.decode(i.subarray(1,9)).trim(),a=i.slice(13);if(r!==this.ben)if(s===1){let o=r+(i[9]|i[10]<<8|i[11]<<16)+i[12];if(this.gor.has(o))return;this.gor.add(o),this.gor.size>600&&this.gor.delete(this.gor.values().next().value);try{this.al(r,1,JSON.parse(gh.decode(a)),e)}catch(l){console.warn(l)}}else this.al(r,s,a,e)}kapat(){this.bitti=!0,this.hat.forEach(t=>t.kapat()),this.peer?.kapat()}},xh=class{constructor(t,e,i){Object.assign(this,{ag:t,uz:e,ot:i,oN:1,oB:new Map,iN:1,iB:new Map,sonAl:mi(),rtt:0,hat:0,ackT:0,bekA:[],kapali:!1,dog:!1,bas:mi(),sonP:0,den:0})}get mod(){return this.dog?"dogrudan":"aktarma"}gonder(t){let e=this.oN++,i=JSON.stringify(t);this.oB.set(e,{s:i,t:mi(),k:0}),this.yolla(e,i)}yolla(t,e){this.ackT=0;let i=t+"|"+(this.iN-1)+"|"+e;if(this.dog)try{this.g.send(i);return}catch{}this.ag.posta.veri(this.uz,2,Jn.encode(i),this.hat)}hizli(t){if(this.dog&&this.k.readyState==="open"){if(this.k.bufferedAmount<24e3)try{this.k.send(t)}catch{}return!0}return this.ag.posta.veri(this.uz,3,t,this.hat),!1}alMetin(t){this.sonAl=mi();let e=t.indexOf("|"),i=t.indexOf("|",e+1),s=+t.slice(0,e),r=+t.slice(e+1,i);for(let a of this.oB.keys()){if(a>r)break;this.oB.delete(a)}if(s&&(this.ackT||(this.ackT=mi()),!(s<this.iN)))for(this.iB.set(s,t.slice(i+1));this.iB.has(this.iN);){let a=this.iB.get(this.iN);this.iB.delete(this.iN++);let o;try{o=JSON.parse(a)}catch{continue}if(this.ag.olay.mesaj(this,o),this.kapali)return}}alIkili(t){if(this.sonAl=mi(),t[0]===250)t[0]=251,this.hizli(t);else if(t[0]===251){let e=new DataView(t.buffer,t.byteOffset).getFloat64(1),i=mi()-e;this.rtt=this.rtt?this.rtt*.7+i*.3:i}else this.ag.olay.ikili(this,t)}tik(t){if(this.ackT&&t-this.ackT>60){this.ackT=0;let s="0|"+(this.iN-1)+"|";if(this.dog)try{this.g.send(s)}catch{}else this.ag.posta.veri(this.uz,2,Jn.encode(s),this.hat)}let e=0,i=this.dog?1600:500+this.rtt*1.5;for(let[s,r]of this.oB){if(e++>12)break;t-r.t>i*(1+r.k*.6)&&(r.t=t,r.k++,this.yolla(s,r.s))}if(t-this.sonP>(this.dog?1e3:2e3)){this.sonP=t;let s=new Uint8Array(9);s[0]=250,new DataView(s.buffer).setFloat64(1,t),this.hizli(s)}}pcKur(){if(this.pcKapat(),typeof RTCPeerConnection>"u"||Pa.rtc===!1)return null;let t=this.pc=new RTCPeerConnection({iceServers:_v});return this.uzak=!1,this.adB=[],this.adGel=[],t.onicecandidate=e=>{!e.candidate||t!==this.pc||(this.adB.push(e.candidate.toJSON()),clearTimeout(this.adT),this.adT=setTimeout(()=>{let i=this.adB;this.adB=[],this.ag.posta.kontrol(this.uz,{t:"aday",r:this.rn,c:i})},120))},t.onconnectionstatechange=()=>{t===this.pc&&(t.connectionState==="failed"||t.connectionState==="closed")&&this.dogKop()},t}kanal(t){t.label==="g"?(this.g=t,t.onmessage=i=>this.alMetin(i.data)):(this.k=t,t.binaryType="arraybuffer",t.onmessage=i=>this.alIkili(new Uint8Array(i.data)));let e=()=>{this.g?.readyState==="open"&&this.k?.readyState==="open"&&!this.dog&&(this.dog=!0,this.ag.olay.mod?.(this))};t.onopen=e,t.onclose=()=>{(t===this.g||t===this.k)&&this.dogKop()},e()}dogKop(){this.dog&&(this.dog=!1,this.kopT=mi(),this.ag.olay.mod?.(this))}async teklif(){let t=this.pcKur();if(t){this.rn=dn(6),this.den++,this.sonDen=mi(),this.kanal(t.createDataChannel("g",{ordered:!0})),this.kanal(t.createDataChannel("k",{ordered:!1,maxRetransmits:0}));try{await t.setLocalDescription(await t.createOffer()),t===this.pc&&this.ag.posta.kontrol(this.uz,{t:"tek",r:this.rn,s:t.localDescription.sdp})}catch(e){console.warn("teklif",e)}}}async rtcAl(t){try{if(t.t==="tek"){let e=this.erken?.[t.r]||[],i=this.pcKur();if(!i)return;this.rn=t.r,i.ondatachannel=s=>this.kanal(s.channel),await i.setRemoteDescription({type:"offer",sdp:t.s}),this.uzak=!0;for(let s of[...e,...this.adGel])i.addIceCandidate(s).catch(()=>{});await i.setLocalDescription(await i.createAnswer()),i===this.pc&&this.ag.posta.kontrol(this.uz,{t:"cev",r:t.r,s:i.localDescription.sdp})}else if(t.t==="cev"){if(t.r!==this.rn||!this.pc||this.uzak)return;await this.pc.setRemoteDescription({type:"answer",sdp:t.s}),this.uzak=!0;for(let e of this.adGel)this.pc.addIceCandidate(e).catch(()=>{})}else if(t.t==="aday"){if(t.r!==this.rn){(this.erken||={})[t.r]=(this.erken[t.r]||[]).concat(t.c);return}for(let e of t.c)this.uzak?this.pc.addIceCandidate(e).catch(()=>{}):this.adGel.push(e)}}catch(e){console.warn("rtc",e)}}pcKapat(){let t=this.pc;this.pc=this.g=this.k=null,this.dog=!1;try{t?.close()}catch{}}kapat(){this.kapali=!0,this.pcKapat()}},Tp=1e4,_h=class{constructor(t,e){this.olay=e,this.bag=new Map,this.ot=dn(6),this.posta=new yh(t,"h",(i,s,r,a)=>this.al(i,s,r,a),()=>e.durum?.()),this.posta.basla(),this.dur=Mr(50,()=>this.tik())}al(t,e,i,s){let r=this.bag.get(t);if(e===1){if(i.t==="sel"){if(!r||r.ot!==i.o){let a=this.olay.ad(i);if(a)return this.posta.kontrol(t,{t:"red",n:a,o:i.o});r&&(r.kapat(),this.bag.delete(t),this.olay.ayril(r,!0)),r=new xh(this,t,i.o),s>=0&&(r.hat=s),this.bag.set(t,r),this.olay.katil(r,i)}this.posta.kontrol(t,{t:"selam",o:i.o,h:this.ot});return}if(!r)return;if(i.t==="gule"){this.at(t);return}r.rtcAl(i);return}r&&(s>=0&&(r.hat=s),e===2?r.alMetin(gh.decode(i)):r.alIkili(i))}at(t){let e=this.bag.get(t);e&&(e.kapat(),this.bag.delete(t),this.olay.ayril(e))}tik(){let t=mi();for(let[e,i]of this.bag)i.tik(t),t-i.sonAl>Tp&&this.at(e)}herkese(t){for(let e of this.bag.values())e.gonder(t)}kapat(){for(let t of this.bag.values())t.gonder({t:"kapandi"});this.dur(),setTimeout(()=>{this.bag.forEach(t=>t.kapat()),this.posta.kapat()},400)}},vh=class{constructor(t,e,i){this.olay=i,this.bilgi=e,this.cid=dn(8),this.ot=dn(6),this.b=null,this.bas=mi(),this.posta=new yh(t,this.cid,(s,r,a,o)=>this.al(s,r,a,o),()=>i.durum?.()),this.posta.basla(),this.sonS=-1e9,this.dur=Mr(50,()=>this.tik())}al(t,e,i,s){if(t!=="h")return;let r=this.b;if(e===1){if(i.t==="red"&&i.o===this.ot){this.olay.red(i.n);return}if(i.t==="selam"&&i.o===this.ot){if(!r){let a=this.b=new xh(this,"h",this.ot);a.hid=i.h,s>=0&&(a.hat=s),this.olay.baglandi(a),a.teklif()}return}r?.rtcAl(i);return}r&&(s>=0&&(r.hat=s),e===2?r.alMetin(gh.decode(i)):r.alIkili(i))}gonder(t){this.b?.gonder(t)}tik(){let t=mi();if(!this.b){t-this.sonS>1500&&this.posta.acik()&&(this.sonS=t,this.posta.kontrol("h",{t:"sel",o:this.ot,...this.bilgi}));return}if(this.b.tik(t),t-this.b.sonAl>Tp){this.b.kapat(),this.b=null,this.ot=dn(6),this.sonS=-1e9,this.olay.koptu();return}!this.b.dog&&this.b.sonDen&&t-this.b.sonDen>(this.b.den<3?11e3:4e4)&&this.b.teklif()}kapat(){try{this.b?.dog&&this.b.hizli(new Uint8Array([252]))}catch{}this.posta.kontrol("h",{t:"gule"}),this.dur();let t=this.b;setTimeout(()=>{t?.kapat(),this.posta.kapat()},350)}};var Su=["he","flas","sis","molotof"],bv=n=>n.y+(n.egik?1:1.25),Mh=class{constructor({harita:t,dunya:e,nav:i,ayar:s,gonder:r,simdi:a,rast:o}){Object.assign(this,{m:t,w:e,nav:i,ayar:s,gonder:r,simdi:a,rast:o||Math.random}),this.pl=new Map,this.faz="bekle",this.son=0,this.tur=0,this.skor={A:0,S:0},this.seri={A:0,S:0},this.c4={d:"yok"},this.yer=new Map,this.eller=[],this.duman=[],this.ates=[],this.sayac=1,this.kirli=!0,this.sonDurum=0,this.birik=0,this.sesler=[],this.dm=s.mod==="dm",this.gecmis=[]}ekle(t,e,i,s=0){let r={id:t,ad:e,tk:i,bot:s,can:0,canli:!1,zirh:0,kask:!1,kit:!1,para:Yi.bas,bir:null,iki:null,el:{},c4:!1,sil:"bicak",k:0,a:0,d:0,puan:0,ver:new Map,ping:0,x:0,y:0,z:0,vx:0,vz:0,yaw:0,pitch:0,egik:!1,yerde:!0,bay:0,dn:0,kul:!1,jeton:4,jz:0,sesT:0,dogT:0};return this.pl.set(t,r),this.kirli=!0,this.dm&&this.faz==="oyun"?r.dogT=this.simdi()+300:this.faz==="don"&&this.dogur(r,!0),r}cikar(t){let e=this.pl.get(t);e&&(e.canli&&(e.canli=!1,this.dok(e)),this.c4.kim===t&&(this.c4.d==="kur"||this.c4.d==="coz")&&this.c4Birak(),this.pl.delete(t),this.kirli=!0,this.denetle())}hepsi(t,e){return[...this.pl.values()].filter(i=>(!t||i.tk===t)&&(e===void 0||i.canli===e))}dusman(t,e){return t!==e&&(this.dm||t.tk!==e.tk)}basla(){this.skor={A:0,S:0},this.seri={A:0,S:0},this.tur=0;for(let t of this.pl.values())t.k=t.a=t.d=t.puan=0,t.para=Yi.bas,t.bir=t.iki=null,t.zirh=0,t.kask=t.kit=!1,t.el={},t.canli=!1;if(this.dm){this.faz="oyun",this.tur=1,this.son=this.simdi()+tp*1e3;for(let t of this.pl.values())this.dogur(t);this.durum()}else this.turBasla()}dengele(){for(let t=0;t<6;t++){let e=this.hepsi("A"),i=this.hepsi("S");if(Math.abs(e.length-i.length)<2&&e.length&&i.length)return!0;let[s,r]=e.length>i.length?[e,"S"]:[i,"A"];if(s.length<2)return e.length>0&&i.length>0;let a=s.find(o=>o.bot)||s[s.length-1];a.tk=r,a.bir=a.iki=null,a.zirh=0,a.kask=a.kit=!1,a.el={},this.gonder(null,{t:"yazi",x:`${a.ad} ${r==="A"?"Sald\u0131r\u0131":"Savunma"} tak\u0131m\u0131na ge\xE7ti`})}return!0}turBasla(){if(!this.dengele()){this.faz="bekle",this.son=0,this.tur=Math.max(0,this.tur),this.durum();return}this.tur++;let t=this.ayar.hedef;if(this.tur===t&&t>1){for(let h of this.pl.values())h.tk=h.tk==="A"?"S":"A",h.bir=h.iki=null,h.zirh=0,h.kask=h.kit=!1,h.el={},h.para=Yi.bas,h.canli=!1;this.skor={A:this.skor.S,S:this.skor.A},this.seri={A:0,S:0},this.gonder(null,{t:"devre"})}this.yer.clear(),this.eller=[],this.duman=[],this.ates=[],this.kuran=null,this.c4={d:"yok"},this.sesler=[],this.yeniTur?.();let i={A:this.karis(this.m.dogA),S:this.karis(this.m.dogS)};for(let h of this.pl.values())this.dogur(h,!1,i[h.tk].pop()||this.m["dog"+h.tk][0]);let s=this.hepsi("A",!0),r=s.filter(h=>!h.bot),a=this.sec(r.length&&this.rast()<.5?r:s);a&&(a.c4=!0,this.c4={d:"tas",t:a.id}),this.faz="don";let o=this.simdi(),l=ui.don+(this.tur===1?6:0);this.son=o+l*1e3,this.satinSon=o+(l+ui.satin)*1e3;for(let h of this.pl.values())this.env(h);this.durum(),this.gonder(null,{t:"tur",n:this.tur})}karis(t){let e=t.slice();for(let i=e.length-1;i>0;i--){let s=Math.floor(this.rast()*(i+1));[e[i],e[s]]=[e[s],e[i]]}return e}sec(t){return t[Math.floor(this.rast()*t.length)]}dogur(t,e,i){let s=t.canli;t.can=100,t.canli=!0,t.ver.clear(),t.c4=!1,t.kul=!1,t.jeton=4,t.koruma=this.dm?this.simdi()+ui.koruma*1e3:0,!s&&!this.dm&&(t.bir=null,t.iki=null,t.el={},t.zirh=0,t.kask=!1,t.kit=!1),this.dm&&(t.zirh=100,t.kask=!0,t.iki||(t.iki=this.yeniS("sahin")),t.bir||(t.bir=this.yeniS(this.sec(["kurt","pars"]))),t.el={he:1}),t.iki||(t.iki=this.yeniS(t.tk==="A"?"serce":"kumru"));for(let a of[t.bir,t.iki])a&&(a.m=Xt[a.s].sar,a.y=Xt[a.s].yed);t.sil=t.bir?t.bir.s:t.iki.s;let r=i||(this.dm?this.dmYer(t):this.sec(this.m["dog"+t.tk]));t.x=r[0],t.y=r[1]+.02,t.z=r[2],t.yaw=r[3],t.pitch=0,t.vx=t.vz=0,t.egik=!1,t.dn=t.dn+1&255,this.gonder(t.id,{t:"dog",dn:t.dn,p:[t.x,t.y,t.z,t.yaw],s:t.sil}),this.env(t),this.kirli=!0,t.dogdu?.()}yeniS(t){return{s:t,m:Xt[t].sar,y:Xt[t].yed}}dmYer(t){let e=this.nav,i=this.hepsi(null,!0).filter(u=>u!==t),s=null,r=-1e9;for(let u=0;u<40;u++){let f=Math.floor(this.rast()*e.n),c=1e9,d=0;for(let m of i){let g=Math.hypot(m.x-e.x[f],m.z-e.z[f]);c=Math.min(c,g),g<45&&this.w.gorur(e.x[f],e.y[f]+1.5,e.z[f],m.x,m.y+1.5,m.z)&&d++}let p=0;for(let m=0;m<8;m++)e.k[f*8+m]>=0&&p++;let x=Math.min(c,22)-d*12+(p<7?-8:0)+this.rast()*3;x>r&&(r=x,s=f)}let a=e.x[s],o=e.z[s],l=this.m.sonda.x+this.m.sonda.nx*this.m.sonda.g/2-a,h=this.m.sonda.z+this.m.sonda.nz*this.m.sonda.g/2-o;return[a,e.y[s],o,Math.atan2(-l,-h)]}turBitir(t,e){if(this.faz==="son"||this.faz==="bitti"||this.dm)return;let i=t==="A"?"S":"A";this.skor[t]++;let s=Yi.kayip[Math.min(4,this.seri[i])];this.seri[i]++,this.seri[t]=Math.max(0,this.seri[t]-1);for(let o of this.pl.values()){let l=o.tk===t?e==="patladi"||e==="cozuldu"?Yi.bomba:Yi.kazan:s+(i==="A"&&this.kuran?Yi.kurdu:0);o.tk==="A"&&i==="A"&&e==="sure"&&o.canli&&(l=0),this.paraVer(o,l)}let r=this.hepsi(t).sort((o,l)=>(l.turK||0)-(o.turK||0)||l.puan-o.puan)[0],a=e==="cozuldu"?this.pl.get(this.c4.kim):e==="patladi"?this.pl.get(this.kuran):r;a&&(a.puan+=2),this.faz="son",this.son=this.simdi()+ui.son*1e3,this.gecmis.push([t,e]),this.gonder(null,{t:"son",kaz:t,neden:e,mvp:a?.id,sk:[this.skor.A,this.skor.S]});for(let o of this.pl.values())o.turK=0;this.durum()}paraVer(t,e){this.dm||(t.para=Math.max(0,Math.min(Yi.azami,t.para+e)),this.env(t))}denetle(){if(this.dm||this.faz!=="oyun"&&this.faz!=="kurulu")return;let t=this.hepsi("A",!0).length,e=this.hepsi("S",!0).length;this.faz==="oyun"?t?e||this.turBitir("A","oldu"):this.turBitir("S","oldu"):e||this.turBitir("A","oldu")}env(t){this.gonder(t.id,{t:"env",can:t.can,zirh:t.zirh,kask:t.kask,kit:t.kit,para:t.para,bir:t.bir&&{...t.bir},iki:t.iki&&{...t.iki},el:{...t.el},c4:t.c4,sat:this.dm?1e15:this.satinSon||0}),this.kirli=!0}acik(){let t=this.c4;return{t:"d",faz:this.faz,son:this.son,tur:this.tur,sk:[this.skor.A,this.skor.S],hedef:this.ayar.hedef,mod:this.ayar.mod,c4:{...t},yer:[...this.yer.values()],pl:[...this.pl.values()].map(e=>[e.id,e.ad,e.tk,e.bot?1:0,e.canli?1:0,e.can,e.k,e.a,e.d,e.para,e.ping,e.bir?.s||"",e.iki?.s||"",e.zirh,e.kask?1:0,e.kit?1:0,e.puan])}}durum(){this.kirli=!1,this.sonDurum=this.simdi(),this.gonder(null,this.acik())}tamDurum(t){this.gonder(t,this.acik());for(let e of this.duman)this.gonder(t,{t:"pat",tip:"sis",p:[e.x,e.y,e.z],son:e.son,id:e.id,sessiz:1});for(let e of this.ates)this.gonder(t,{t:"pat",tip:"molotof",p:[e.x,e.y,e.z],son:e.son,id:e.id,sessiz:1})}konum(t,e){let i=this.pl.get(t);if(!i||!i.canli||e.dn!==i.dn)return;let s=Math.max(.01,Math.min(.5,(this.simdi()-(i.kz||0))/1e3));i.kz=this.simdi(),this.faz==="don"&&!this.dm&&Math.hypot(e.x-i.x,e.z-i.z)>1.2&&(e.x=i.x,e.z=i.z),i.vx=(e.x-i.x)/s,i.vz=(e.z-i.z)/s,i.x=e.x,i.y=e.y,i.z=e.z,i.yaw=e.yaw,i.pitch=e.pitch,i.egik=!!(e.bay&2),i.yerde=!!(e.bay&4),i.kul=!!(e.bay&64),i.bay=e.bay;let r=Li[e.sil];r&&(i.sil=r);let a=i.bir?.s===r?i.bir:i.iki?.s===r?i.iki:null;a&&e.m<=Xt[r].sar&&(a.m=e.m,a.y=Math.min(a.y,e.y2??a.y),e.y2!==void 0&&(a.y=e.y2))}mesaj(t,e){let i=this.pl.get(t);if(i)switch(e.t){case"at":return this.atis(i,e);case"bic":return this.bicakla(i,e);case"el":return this.firlat(i,e);case"sat":return this.sat(i,e.s);case"brk":return this.birak(i,e.s);case"al":return this.al(i,e.id);case"dus":i.canli&&e.h>0&&this.hasar(i,i,Math.min(200,e.h),null,1,{dus:1});return;case"intihar":i.canli&&this.oldur(i,null,"dus",{});return}}atis(t,e){let i=Xt[e.s];if(!i||!t.canli||!i.rpm||i.tur==="bicak"||this.faz!=="oyun"&&this.faz!=="kurulu"&&this.faz!=="son")return;let s=t.bir?.s===e.s?t.bir:t.iki?.s===e.s?t.iki:null;if(!s)return;let r=this.simdi();if(t.jeton=Math.min(5,t.jeton+(r-t.jz)/6e4*i.rpm*1.15),t.jz=r,!(t.jeton<.6)){t.jeton--,s.m>0&&s.m--,t.koruma=0,t.sil=e.s,this.sesler.push({x:t.x,y:t.y+1.5,z:t.z,r:i.sessiz?13:55,id:t.id,tip:"at"}),this.gonder(null,{t:"at",i:t.id,s:e.s,u:e.u,n:e.n});for(let[a,o,l,h,u]of e.h||[]){let f=this.pl.get(a);if(!f||!f.canli||!this.dusman(t,f))continue;let c=0;for(let d=0;d<Math.min(9,u||1);d++)c+=ip(i,Math.max(0,l))*jf[o]*Math.min(1,h||1);this.hasar(f,t,c,e.s,o,{del:(h||1)<1,sis:this.sisten(t,f)})}}}bicakla(t,e){if(!t.canli||this.faz==="don")return;let i=this.simdi();if(i-(t.bz||0)<330)return;t.bz=i,this.gonder(null,{t:"bic",i:t.id,g:e.g?1:0});let s=this.pl.get(e.h);if(!s||!s.canli||!this.dusman(t,s)||Math.hypot(s.x-t.x,s.z-t.z)>2.6)return;let r=Math.cos(s.yaw-t.yaw)>.5;this.hasar(s,t,e.g?r?180:65:r?90:40,"bicak",1,{})}sisten(t,e){return this.sisKeser(t.x,t.y+1.5,t.z,e.x,e.y+1.3,e.z)}sisKeser(t,e,i,s,r,a){let o=this.simdi();for(let l of this.duman){if(o<l.bas+700||l.delik&&o<l.delik)continue;let h=s-t,u=r-e,f=a-i,c=h*h+u*u+f*f||1,d=Math.max(0,Math.min(1,((l.x-t)*h+(l.y+1.2-e)*u+(l.z-i)*f)/c));if(Math.hypot(t+h*d-l.x,e+u*d-l.y-1.2,i+f*d-l.z)<3.1)return!0}return!1}hasar(t,e,i,s,r,a){if(!t.canli||i<=0||t.koruma&&this.simdi()<t.koruma||this.faz==="don")return;let o=a.dus?!1:r===0?t.kask&&t.zirh>0:r!==3&&t.zirh>0,l=a.oran??Xt[s]?.zirh??1,[h,u]=np(i,l,t.zirh,o);t.zirh=Math.max(0,t.zirh-u),t.zirh||(t.kask=!1);let f=Math.min(t.can,h);t.can-=h,e!==t&&t.ver.set(e.id,(t.ver.get(e.id)||0)+f),e.toplam=(e.toplam||0)+f;let c={t:"vur",v:t.id,p:e.id,h:f,b:r,can:Math.max(0,t.can),zirh:t.zirh,kor:o?1:0,x:a.x??e.x,y:a.y??e.y,z:a.z??e.z};this.gonder(t.id,c),e!==t&&this.gonder(e.id,c),this.gonder(null,{t:"ac",v:t.id,b:r}),t.vuruldu?.(e,f),this.kirli=!0,t.can<=0&&this.oldur(t,e===t?null:e,s||"dus",{hs:r===0,...a})}oldur(t,e,i,s){if(!t.canli)return;t.can=0,t.canli=!1,t.d++;let r=null;for(let[a,o]of t.ver)o>=40&&a!==e?.id&&this.pl.has(a)&&(r=this.pl.get(a));r&&(r.a++,r.puan++),e&&(e.k++,e.turK=(e.turK||0)+1,e.puan+=2,this.paraVer(e,Xt[i]?.odul??300)),this.gonder(null,{t:"ol",o:t.id,k:e?.id??0,y:r?.id??0,s:i,hs:s.hs?1:0,dl:s.del?1:0,sm:s.sis?1:0,yon:e?Math.atan2(t.x-e.x,t.z-e.z):0}),this.c4.kim===t.id&&(this.c4.d==="kur"||this.c4.d==="coz")&&this.c4Birak(),this.dok(t),t.oldu?.(),this.dm&&(t.dogT=this.simdi()+ui.dogum*1e3,e&&e.k>=ep&&this.macBitir()),this.kirli=!0,this.denetle()}dok(t){let e=t.bir||(t.iki&&!["serce","kumru"].includes(t.iki.s)?t.iki:null)||t.iki;if(e&&this.yereKoy(e.s,e.m,e.y,t,1.1),!this.dm){for(let i of Su)if(t.el[i]){this.yereKoy(i,1,0,t,.8);break}}t.c4&&(t.c4=!1,this.c4Dusur(t)),t.bir=t.iki=null,t.el={},t.kit=!1}konumBul(t,e,i,s,r){let a=Ea(0,"x",[t,e,i],[s,1.4,r]);for(let l=0;l<160&&!a.dur;l++)ka(this.w,a);let o=this.w.tara(a.x,a.y,a.z,a.x,a.y-30,a.z,.05,.05,.05,!1);return[a.x,a.y-30*o.t-.04,a.z]}yereKoy(t,e,i,s,r,a){let o=a??this.rast()*6.283,l=r*(a===void 0?this.rast():1),h=this.konumBul(s.x,s.y+1.1,s.z,-Math.sin(o)*l,-Math.cos(o)*l),u=this.sayac++,f={id:u,s:t,m:e,y:i,x:+h[0].toFixed(2),h:+h[1].toFixed(2),z:+h[2].toFixed(2),a:+(this.rast()*6.28).toFixed(2),bas:this.simdi()+(a===void 0?250:900),kim:s.id};return this.yer.set(u,f),this.yer.size>30&&this.yer.delete(this.yer.keys().next().value),this.kirli=!0,f}satabilir(t){if(!t.canli)return!1;if(this.dm)return!0;let e=this.m.alim[t.tk],i=this.simdi();return(this.faz==="don"||this.faz==="oyun")&&i<this.satinSon&&t.x>e[0]-.5&&t.x<e[2]+.5&&t.z>e[1]-.5&&t.z<e[3]+.5}fiyat(t,e){return this.dm?0:Yn[e]?e==="kask"&&t.zirh>=100?350:Yn[e].fiyat:Xt[e].fiyat}sat(t,e){let i=Yn[e],s=Xt[e];if(!i&&!s?.fiyat||!this.satabilir(t))return!1;let r=(i||s).tk;if(r&&r!==t.tk&&!this.dm)return!1;let a=this.fiyat(t,e);if(t.para<a)return!1;if(e==="yelek"){if(t.zirh>=100)return!1;t.zirh=100}else if(e==="kask"){if(t.kask&&t.zirh>=100)return!1;t.kask=!0,t.zirh=100}else if(e==="kit"){if(t.kit||this.dm)return!1;t.kit=!0}else if(s.yuva===4){if((t.el[e]||0)>=s.azami||Su.reduce((o,l)=>o+(t.el[l]||0),0)>=4)return!1;t.el[e]=(t.el[e]||0)+1}else{let o=s.yuva===1?"bir":"iki";if(t[o]?.s===e)return!1;t[o]&&!this.dm&&this.yereKoy(t[o].s,t[o].m,t[o].y,t,1.5,t.yaw),t[o]=this.yeniS(e),t.sil=e}return t.para-=a,this.env(t),this.gonder(t.id,{t:"aldin",s:e}),!0}birak(t,e){if(!t.canli)return;if(e==="c4"){if(!t.c4||this.c4.d==="kur")return;t.c4=!1,this.c4Dusur(t,!0),this.env(t);return}let i=t.bir?.s===e?"bir":t.iki?.s===e?"iki":null;if(i){let s=t[i];t[i]=null,this.yereKoy(s.s,s.m,s.y,t,4.2,t.yaw),this.env(t)}}al(t,e){let i=this.yer.get(e);!i||!t.canli||Math.hypot(i.x-t.x,i.z-t.z)>2.6||Math.abs(i.h-t.y)>2.4||this.alver(t,i)}alver(t,e){let i=Xt[e.s];if(i.yuva===4){if((t.el[e.s]||0)>=i.azami||Su.reduce((s,r)=>s+(t.el[r]||0),0)>=4)return;t.el[e.s]=(t.el[e.s]||0)+1}else{let s=i.yuva===1?"bir":"iki";t[s]&&this.yereKoy(t[s].s,t[s].m,t[s].y,t,2,t.yaw),t[s]={s:e.s,m:e.m,y:e.y}}this.yer.delete(e.id),this.env(t),this.gonder(t.id,{t:"aldin",s:e.s,yer:1})}firlat(t,e){if(!t.canli||!t.el[e.tip]||this.faz==="don"||this.faz==="bekle")return;t.el[e.tip]--;let i=Ea(this.sayac++,e.tip,e.o,e.v);i.kim=t.id,this.eller.push(i),this.gonder(null,{t:"el",id:i.id,tip:e.tip,o:e.o,v:e.v,i:t.id}),this.env(t)}patlat(t){let e=this.simdi(),i=this.pl.get(t.kim),s={t:"pat",tip:t.tip,id:t.id,p:[+t.x.toFixed(2),+t.y.toFixed(2),+t.z.toFixed(2)]};if(t.tip==="he"){this.sesler.push({x:t.x,y:t.y,z:t.z,r:60,id:t.kim,tip:"pat"});for(let o of this.duman)Math.hypot(o.x-t.x,o.z-t.z)<5&&(o.delik=e+2200,this.gonder(null,{t:"del",id:o.id}));this.gonder(null,s),this.patHasar(t.x,t.y,t.z,99,3.25,9.7,.575,i,"he");return}if(t.tip==="flas"){this.gonder(null,s),this.sesler.push({x:t.x,y:t.y,z:t.z,r:40,id:t.kim,tip:"pat"});for(let o of this.hepsi(null,!0))if(o.bot&&o.kor&&Math.hypot(o.x-t.x,o.z-t.z)<28&&this.w.gorur(o.x,o.y+1.6,o.z,t.x,t.y+.1,t.z)){let l=Math.atan2(-(t.x-o.x),-(t.z-o.z))-o.yaw,h=Math.cos(l);o.kor(e+(h>.5?2600:h>0?1500:500))}return}if(t.tip==="sis"){this.ates=this.ates.filter(o=>Math.hypot(o.x-t.x,o.z-t.z)<4&&Math.abs(o.y-t.y)<2?(this.gonder(null,{t:"sondu",id:o.id}),!1):!0),this.duman.push({id:t.id,x:t.x,y:t.y,z:t.z,bas:e,son:e+ui.sis*1e3}),this.gonder(null,{...s,son:e+ui.sis*1e3});return}let r=this.w.tara(t.x,t.y,t.z,t.x,t.y-3.2,t.z,.05,.05,.05,!1);if(r.t>=1){this.gonder(null,{...s,tip:"bos"});return}let a=t.y-3.2*r.t;if(this.duman.some(o=>e<o.son&&Math.hypot(o.x-t.x,o.z-t.z)<3.4&&Math.abs(o.y-a)<2)){this.gonder(null,{...s,tip:"bos"});return}this.ates.push({id:t.id,x:t.x,y:a,z:t.z,bas:e,son:e+ui.ates*1e3,kim:t.kim,tk:i?.tk,son2:0}),s.p[1]=+a.toFixed(2),this.gonder(null,{...s,son:e+ui.ates*1e3})}patHasar(t,e,i,s,r,a,o,l,h){for(let u of this.hepsi(null,!0)){let f=bv(u)-.25,c=Math.hypot(u.x-t,f-e,u.z-i);c>a||h!=="c4"&&!this.w.gorur(t,e+.12,i,u.x,f,u.z)&&!this.w.gorur(t,e+.12,i,u.x,u.y+1.6,u.z)||l&&l!==u&&!this.dusman(l,u)||this.hasar(u,l||u,s*Math.exp(-c*c/(2*r*r)),h,1,{oran:o,x:t,y:e,z:i})}}bolgede(t){return this.m.hedef.find(e=>t.x>e.k[0]&&t.x<e.k[2]&&t.z>e.k[1]&&t.z<e.k[3]&&t.y>e.k[4]&&t.y<e.k[5])}c4Dusur(t,e){let i=this.konumBul(t.x,t.y+1,t.z,e?-Math.sin(t.yaw)*4:0,e?-Math.cos(t.yaw)*4:0);this.c4={d:"yer",x:+i[0].toFixed(2),y:+i[1].toFixed(2),z:+i[2].toFixed(2),bas:this.simdi()+(e?1200:0),at:e?t.id:0},this.durum()}c4Birak(){let t=this.c4;t.d==="kur"?this.c4={d:"tas",t:t.kim}:t.d==="coz"&&(t.d="kurulu",delete t.kim),this.durum()}c4Tik(t){let e=this.c4;if(e.d==="yer"){for(let i of this.hepsi("A",!0))if(Math.hypot(i.x-e.x,i.z-e.z)<.95&&Math.abs(i.y-e.y)<1.2&&!(i.id===e.at&&t<e.bas)){i.c4=!0,this.c4={d:"tas",t:i.id},this.env(i),this.gonder(i.id,{t:"aldin",s:"c4",yer:1}),this.durum();break}}else if(e.d==="tas"&&this.faz==="oyun"){let i=this.pl.get(e.t),s=i?.canli&&i.kul&&i.yerde&&this.bolgede(i);s&&(this.c4={d:"kur",kim:i.id,t:i.id,bas:t,sure:ui.kur*1e3,h:s.ad,x:i.x,z:i.z},this.durum())}else if(e.d==="kur"){let i=this.pl.get(e.kim);if(!i?.canli||!i.kul||Math.hypot(i.x-e.x,i.z-e.z)>.5||this.faz!=="oyun")this.c4Birak();else if(t-e.bas>=e.sure){i.c4=!1;let s=this.w.tara(i.x,i.y+.5,i.z,i.x,i.y-2,i.z,.1,.05,.1,!1);this.kuran=i.id,i.puan+=2,this.paraVer(i,Yi.kuran),this.c4={d:"kurulu",x:+i.x.toFixed(2),y:+(i.y+.5-2.5*s.t-.05).toFixed(2),z:+i.z.toFixed(2),a:+i.yaw.toFixed(2),son:t+ui.c4*1e3,h:e.h},this.faz="kurulu",this.son=this.c4.son,this.env(i),this.gonder(null,{t:"kuruldu",h:e.h,i:i.id}),this.durum(),this.denetle()}}else if(e.d==="kurulu"){if(this.faz==="kurulu"){let i=this.hepsi("S",!0).filter(s=>s.kul&&s.yerde&&Math.hypot(s.x-e.x,s.z-e.z)<1.5&&Math.abs(s.y-e.y)<1.4)[0];i&&(e.d="coz",e.kim=i.id,e.bas=t,e.sure=(i.kit?ui.kit:ui.coz)*1e3,this.durum())}}else if(e.d==="coz"){let i=this.pl.get(e.kim);!i?.canli||!i.kul||Math.hypot(i.x-e.x,i.z-e.z)>1.8?this.c4Birak():t-e.bas>=e.sure&&(e.d="cozuldu",i.puan+=2,this.paraVer(i,Yi.cozen),this.gonder(null,{t:"cozuldu",i:i.id}),this.turBitir("S","cozuldu"))}if((this.c4.d==="kurulu"||this.c4.d==="coz")&&t>=this.c4.son&&this.faz==="kurulu"){let i=this.c4;i.d="patladi",this.gonder(null,{t:"patladi",p:[i.x,i.y,i.z]}),this.turBitir("A","patladi"),this.patHasar(i.x,i.y+.3,i.z,500,7.2,21,1,null,"c4")}}macBitir(){if(this.faz==="bitti")return;this.faz="bitti",this.son=this.simdi()+6e4;let t=[...this.pl.values()].sort((e,i)=>i.k-e.k||e.d-i.d)[0];this.gonder(null,{t:"bitti",kaz:this.dm?null:this.skor.A>this.skor.S?"A":"S",en:t?.id}),this.durum()}tik(t){let e=this.simdi();if(this.faz==="bitti"){this.kirli&&e-this.sonDurum>300&&this.durum();return}if(this.faz==="bekle"){this.hepsi("A").length+this.hepsi("S").length>=2?this.turBasla():e-this.sonDurum>2e3&&this.durum();return}for(this.birik=Math.min(.25,this.birik+t);this.birik>=.015625;){this.birik-=.015625;for(let i=this.eller.length-1;i>=0;i--){let s=this.eller[i];ka(this.w,s),sp(s)?(this.eller.splice(i,1),this.patlat(s)):s.y<-30&&this.eller.splice(i,1)}}this.duman=this.duman.filter(i=>e<i.son),this.ates=this.ates.filter(i=>e<i.son);for(let i of this.ates)if(e-i.son2>250){i.son2=e;let s=this.pl.get(i.kim),r=Math.min(2.7,.8+(e-i.bas)/400);for(let a of this.hepsi(null,!0))Math.hypot(a.x-i.x,a.z-i.z)<r+.38*.5&&a.y>i.y-.7&&a.y<i.y+1.3&&(a===s||!s||this.dusman(s,a))&&this.hasar(a,s||a,9,"molotof",3,{x:i.x,y:i.y,z:i.z})}for(let i of this.pl.values())i.canli&&i.yerde&&!i.egik&&e-i.sesT>330&&Math.hypot(i.vx,i.vz)>3.4&&(i.sesT=e,this.sesler.push({x:i.x,y:i.y,z:i.z,r:15,id:i.id,tip:"adim"}));if(this.faz!=="don"){for(let i of this.pl.values())if(i.canli){if(i.y<-12){this.oldur(i,null,"dus",{});continue}for(let s of this.yer.values()){if(e<s.bas)continue;let r=Xt[s.s],a=r.yuva===1?"bir":r.yuva===2?"iki":0;if(!(a&&i[a])&&!(Math.abs(s.x-i.x)>.8||Math.hypot(s.x-i.x,s.z-i.z)>.8||Math.abs(s.h-i.y)>1.2)){this.alver(i,s);break}}}}if(this.dm||this.c4Tik(e),this.dm){for(let i of this.pl.values())!i.canli&&e>=i.dogT&&this.dogur(i);e>=this.son&&this.macBitir()}else if(e>=this.son)if(this.faz==="don")this.faz="oyun",this.son=e+ui.tur*1e3,this.durum(),this.gonder(null,{t:"bas"}),this.denetle();else if(this.faz==="oyun"){if(this.c4.d==="kur"&&e<this.son+0)return;this.turBitir("S","sure")}else this.faz==="son"&&(Math.max(this.skor.A,this.skor.S)>=this.ayar.hedef?this.macBitir():this.turBasla());this.kirli&&e-this.sonDurum>220?this.durum():e-this.sonDurum>3e3&&this.durum()}};var wp=[null,{tepki:700,hata:3.4,don:190,kafa:.06,kon:1.6,dik:.8},{tepki:430,hata:1.8,don:330,kafa:.25,kon:3.2,dik:1},{tepki:260,hata:.85,don:560,kafa:.55,kon:6,dik:1.15}],br=n=>{for(;n>Math.PI;)n-=2*Math.PI;for(;n<-Math.PI;)n+=2*Math.PI;return n},bh=class{constructor(t,e){this.mac=t,this.zor=wp[e]||wp[2],this.l=new Map,this.tahta={A:{},S:{}},t.yeniTur=()=>this.yeniTur(),this.sira=0}ekle(t){let e=new wu(this,t);return this.l.set(t.id,e),t.kor=i=>{e.kor=Math.max(e.kor,i)},t.vuruldu=i=>e.vuruldu(i),t.dogdu=()=>e.dogdu(),e}cikar(t){this.l.delete(t)}yeniTur(){let t=this.mac.m,e=this.mac.rast,i=t.hedef.map(r=>r.ad);this.tahta.A={hedef:i[Math.floor(e()*i.length)],tarz:e()<.35?"hizli":e()<.6?"bol":"yavas"},this.tahta.S={al:{}};let s=this.mac.hepsi("S").filter(r=>r.bot);s.forEach((r,a)=>{let o=this.l.get(r.id);o&&(o.gorev=a<i.length*2?i[(a+Math.floor(this.mac.tur/2))%i.length]:t.tut.O?"O":i[0]),o&&s.length>=3&&a===2&&t.tut.O&&e()<.6&&(o.gorev="O")});for(let r of this.mac.hepsi("A")){let a=this.l.get(r.id);if(a){let o=t.rota[this.tahta.A.hedef];a.rotaNo=this.tahta.A.tarz==="bol"?Math.floor(e()*o.length):this.mac.tur*7%o.length}}}tik(t){let e=this.mac.simdi(),i=this.mac.sesler;this.mac.sesler=[];for(let s of i)for(let r of this.l.values())if(r.p.canli&&s.id!==r.p.id){let a=this.mac.pl.get(s.id);if(!a||!this.mac.dusman(r.p,a))continue;let o=Math.hypot(s.x-r.p.x,s.z-r.p.z);o<s.r&&r.duy(s,o,e)}for(let s of this.l.values())s.tik(e,t)}},wu=class{constructor(t,e){this.u=t,this.p=e,this.mac=t.mac;let i=this.mac.rast;this.z={...t.zor};for(let s in this.z)this.z[s]*=.85+i()*.3;this.g=mr(),this.kor=0,this.sifirla()}sifirla(){Object.assign(this,{yol:null,yi:0,hedef:null,he:null,ilk:0,sonG:0,sonKon:null,ates:0,seri:0,sbek:0,dolBit:0,ex:0,ey:0,tex:0,tey:0,teT:0,algT:0,karT:0,takT:0,tak:0,takX:0,takZ:0,yan:0,yanT:0,rotaI:0,tutNo:-1,tutT:0,bakT:0,bakY:null,satT:0,kurYer:null,isi:0,atS:0,sekX:0,sekY:0,durb:0,elT:0,cekBit:0,comel:0,bekle:0,silS:null}),this.gorevD=null}dogdu(){let t=this.p;this.sifirla(),this.g=mr(t.x,t.y,t.z),this.g.yer=!0,this.yaw=t.yaw,this.pitch=0;let e=this.mac.simdi();this.satT=e+400+this.mac.rast()*2600,this.bekle=this.mac.rast()*(t.tk==="A"&&this.u.tahta.A.tarz==="yavas"?7e3:900)}vuruldu(t){if(!t||t===this.p)return;let e=this.mac.simdi();this.g.yavas=.35,this.he||(this.sonKon={x:t.x,y:t.y,z:t.z,t:e,kesin:1},this.bakY=null,this.uyar=e+1500)}duy(t,e,i){if(this.he)return;let s=1+e*.12,r=this.mac.rast;(!this.sonKon||i-this.sonKon.t>900||t.tip==="at")&&(this.sonKon={x:t.x+(r()-.5)*s,y:t.y-1.4,z:t.z+(r()-.5)*s,t:i,kesin:0,u:e}),this.uyar=i+1200,this.p.tk==="S"&&this.bildir(t.x,t.z,.34,i)}bildir(t,e,i,s){let r=this.u.tahta.S.al;if(r){for(let a of this.mac.m.hedef)if(Math.hypot((a.k[0]+a.k[2])/2-t,(a.k[1]+a.k[3])/2-e)<19){let l=r[a.ad]||={k:0,t:s};l.k=Math.max(0,l.k-(s-l.t)/5e3)+i,l.t=s}}}gorur(t,e){let i=this.p,s=this.mac.w,r=t.x-i.x,a=t.z-i.z,o=Math.hypot(r,a);if(o>75||Math.abs(br(Math.atan2(-r,-a)-this.yaw))>(e<(this.uyar||0)?1.7:o<3?1.6:.95))return!1;let h=i.y+_s(this.g),u=t.egik?1.15:1.62;return!s.gorur(i.x,h,i.z,t.x,t.y+u,t.z)&&!s.gorur(i.x,h,i.z,t.x,t.y+u*.6,t.z)?!1:!this.mac.sisKeser(i.x,h,i.z,t.x,t.y+1.2,t.z)}algila(t){let e=this.p;if(t<this.kor){this.he=null;return}let i=null,s=1e9;for(let r of this.mac.pl.values()){if(!r.canli||!this.mac.dusman(e,r)||!this.gorur(r,t))continue;let a=Math.hypot(r.x-e.x,r.z-e.z),o=Math.abs(br(Math.atan2(-(r.x-e.x),-(r.z-e.z))-this.yaw)),l=a+o*9-(r===this.he?6:0);l<s&&(s=l,i=r)}if(i){if(i!==this.he){let r=this.mac.rast,a=Math.hypot(i.x-e.x,i.z-e.z),o=t-this.sonG<1200&&this.sonHe===i.id;this.ilk=t+this.z.tepki*(o?.35:1)*(this.vardi&&e.tk==="S"?.62:1)*(.75+r()*.5)*(a>26?1.25:1);let l=this.z.hata*(o?1.2:2.6),h=r()*6.28;this.ex=Math.cos(h)*l,this.ey=Math.sin(h)*l*.5,this.nisanK=r()<this.z.kafa,this.seri=0}this.he=i,this.sonHe=i.id,this.sonG=t,this.sonKon={x:i.x,y:i.y,z:i.z,t,kesin:1},e.tk==="S"&&this.bildir(i.x,i.z,.5,t)}else this.he&&(this.he=null)}satinAl(){let t=this.p,e=this.mac,i=e.rast,s=o=>e.sat(t,o),r=t.tk==="A"?"kurt":"pars";if(e.dm)return;let a=Xt[r].fiyat;t.para>=5750&&i()<.16&&(!t.bir||Xt[t.bir.s].fiyat<3e3)?(s("kartal"),s("kask")):t.para>=a+650?((!t.bir||Xt[t.bir.s].fiyat<2500)&&s(r),t.para>=1e3?s("kask"):s("yelek")):t.bir?s("kask")||s("yelek"):t.para>=2600&&i()<.6?(s(i()<.5?"cakal":"ari"),s("yelek")):t.para>=1900&&i()<.5?(s(i()<.75?"ari":"kirpi"),s("yelek")):t.para<=850?i()<.6?s("yelek"):s("dogan"):i()<.35&&s(i()<.5?"sahin":"dogan"),t.tk==="S"&&t.para>=500&&i()<.7&&s("kit"),t.para>=700&&i()<.5&&s("he"),t.para>=500&&i()<.5&&s("flas"),t.para>=900&&i()<.3&&s("molotof")}git(t,e,i,s,r){let a=this.mac.nav,o=this.hedef;if(o&&o.neden===s&&Math.hypot(o.x-t,o.z-i)<.8&&this.yol)return;this.hedef={x:t,y:e,z:i,neden:s};let l=a.yakin(this.p.x,this.p.y,this.p.z),h=a.yakin(t,e,i,6);this.yol=a.yol(l,h,r??this.p.id),this.yi=0,this.tak=0}dur(){this.hedef=null,this.yol=null}uzak(t){return Math.hypot(t.x-this.p.x,t.z-this.p.z)+Math.abs((t.y??this.p.y)-this.p.y)*.7}karar(t){let e=this.mac,i=this.p,s=e.c4,r=e.rast;if(this.kul=!1,this.yurusun=!1,e.dm){if(this.sonKon&&t-this.sonKon.t<6e3&&!this.he)return this.git(this.sonKon.x,this.sonKon.y,this.sonKon.z,"av");if(!this.yol||this.vardi){let h=Math.floor(r()*e.nav.n);this.git(e.nav.x[h],e.nav.y[h],e.nav.z[h],"gez"+h)}return}if(i.tk==="A"){if(e.faz==="kurulu"){let p=this.uzak(s);if(s.son-t<7500&&p<24){let m=e.m.dogA[0];return this.git(m[0],m[1],m[2],"kac")}return s.d==="coz"?this.git(s.x,s.y,s.z,"engelle"):((!this.kors||this.kors.t!==s.son)&&(this.kors=this.pusu(s,5,13),this.kors.t=s.son),this.git(this.kors.x,this.kors.y,this.kors.z,"koru"))}if(s.d==="yer"&&e.hepsi("A",!0).filter(x=>x.bot).sort((x,m)=>Math.hypot(x.x-s.x,x.z-s.z)-Math.hypot(m.x-s.x,m.z-s.z))[0]===i)return this.git(s.x,s.y,s.z,"bomba");let h=this.u.tahta.A,u=e.m.hedef.find(p=>p.ad===h.hedef),f=e.m.rota[h.hedef],c=f[this.rotaNo%f.length],d=e.bolgede(i);if(i.c4&&(d&&d.ad===h.hedef||d&&this.kurYer)){if(this.kurYer||(this.kurYer=this.bolgeYeri(d)),this.uzak(this.kurYer)<.7||s.d==="kur"){this.dur(),(!this.he||s.d==="kur"&&t-s.bas>1900)&&(this.kul=!0);return}return this.git(this.kurYer.x,this.kurYer.y,this.kurYer.z,"kur")}if(this.rotaI<c.length){let p=c[this.rotaI];return Math.hypot(p[0]-i.x,p[2]-i.z)<2.2&&Math.abs(p[1]-i.y)<1.5?(this.rotaI++,this.rotaI===c.length-1&&h.tarz==="yavas"&&!i.c4&&r()<.5&&(this.bekle=600+r()*1500),this.rotaI>=c.length-1&&this.elDene(t,(u.k[0]+u.k[2])/2,u.k[4]+.3,(u.k[1]+u.k[3])/2),this.karar(t)):(e.son-t<32e3&&i.c4&&(this.rotaI=c.length),this.git(p[0],p[1],p[2],"rota"+this.rotaI+h.hedef))}if(i.c4){let p=this.bolgeYeri(u);return this.kurYer=p,this.git(p.x,p.y,p.z,"kur")}return(!this.yer||this.yer.tur!==e.tur||t>this.yerT)&&(this.yer=this.pusu({x:(u.k[0]+u.k[2])/2,y:u.k[4]+.2,z:(u.k[1]+u.k[3])/2},2,9),this.yer.tur=e.tur,this.yerT=t+6e3+r()*6e3),this.git(this.yer.x,this.yer.y,this.yer.z,"alan")}if(e.faz==="kurulu"){let h=this.uzak(s),u=e.hepsi("S",!0).filter(p=>p.bot).sort((p,x)=>Math.hypot(p.x-s.x,p.z-s.z)-Math.hypot(x.x-s.x,x.z-s.z))[0],f=(i.kit?5:10)*1e3,c=s.son-t,d=s.d==="coz"&&e.pl.get(s.kim);if(c<f-300&&d!==i&&h<24&&!d){let p=e.m.dogS[0];return this.git(p[0],p[1],p[2],"kac")}if(u===i&&!(d&&d!==i)){if(h<1.15){this.dur(),(!this.he||c<f+2500)&&(this.kul=!0);return}return this.git(s.x,s.y,s.z,"coz")}return(!this.kors||this.kors.t!==s.son)&&(this.kors=this.pusu(s,3,9),this.kors.t=s.son),this.git(this.kors.x,this.kors.y,this.kors.z,"cevre")}let a=this.u.tahta.S.al||{};for(let h in a)h!==this.gorev&&a[h].k>1.3&&t-a[h].t<5e3&&!(this.kaydi>t)&&r()<.35&&(this.gorev=h,this.tutNo=-1,this.kaydi=t+9e3);let o=e.m.tut[this.gorev]||e.m.tut.A;if(this.tutNo<0||t>this.tutT){let h=new Set([...this.u.l.values()].filter(f=>f!==this&&f.gorev===this.gorev&&f.p.canli).map(f=>f.tutNo)),u=Math.floor(r()*o.length);for(let f=0;f<6&&h.has(u);f++)u=Math.floor(r()*o.length);this.tutNo=u,this.tutT=t+14e3+r()*16e3}let l=o[this.tutNo%o.length];return this.bakis=[l[3],l[4]],Math.hypot(l[0]-i.x,l[2]-i.z)<5&&this.yol&&e.son-t<8e4&&(this.yurusun=r()<.5),this.git(l[0],l[1],l[2],"tut"+this.gorev+this.tutNo)}bolgeYeri(t){let e=this.mac.nav,i=this.mac.rast;for(let s=0;s<60;s++){let r=t.k[0]+1+i()*(t.k[2]-t.k[0]-2),a=t.k[1]+1+i()*(t.k[3]-t.k[1]-2),o=e.yakin(r,t.k[4]+.3,a,2);if(o>=0&&Math.abs(e.y[o]-t.k[4]-.2)<.5&&e.x[o]>t.k[0]+.4&&e.x[o]<t.k[2]-.4&&e.z[o]>t.k[1]+.4&&e.z[o]<t.k[3]-.4)return{x:e.x[o],y:e.y[o],z:e.z[o]}}return{x:(t.k[0]+t.k[2])/2,y:t.k[4]+.2,z:(t.k[1]+t.k[3])/2}}pusu(t,e,i){let s=this.mac.nav,r=this.mac.rast,a=this.mac.w,o=null,l=-1;for(let h=0;h<40;h++){let u=r()*6.28,f=e+r()*(i-e),c=s.yakin(t.x+Math.cos(u)*f,t.y,t.z+Math.sin(u)*f,2);if(c<0||Math.abs(s.y[c]-t.y)>3.2)continue;let d=0;for(let m=0;m<8;m++)s.k[c*8+m]<0&&d++;let p=a.gorur(s.x[c],s.y[c]+1.5,s.z[c],t.x,t.y+.6,t.z)?3:0,x=p+Math.min(d,3)+r()*1.5;x>l&&(l=x,o={x:s.x[c],y:s.y[c],z:s.z[c]})}return o||{x:t.x,y:t.y,z:t.z}}elDene(t,e,i,s){let r=this.p,a=Math.hypot(e-r.x,s-r.z);if(t<this.elT||a<7||a>26)return!1;let o=["flas","molotof","he"].find(l=>r.el[l]&&this.mac.rast()<.8);return o?(this.elH={tip:o,x:e,y:i,z:s,t:t+500},this.elT=t+5e3,!0):!1}elAt_(t){let e=this.elH,i=this.p,s=i.y+_s(this.g),r=Math.hypot(e.x-i.x,e.z-i.z),a=e.y-s,o=17.2,l=o**4-8.13*(8.13*r*r+2*a*o*o);if(l<0){this.elH=null;return}let h=Math.atan((o*o-Math.sqrt(l))/(8.13*r)),u=(h-.1728)/(h>.1728?.89:1.11);if(this.istY=Math.atan2(-(e.x-i.x),-(e.z-i.z)),this.istP=u,t>=e.t&&Math.abs(br(this.istY-this.yaw))<.06){let f=eh([i.x,s,i.z],this.istY,u,[this.g.vx,0,this.g.vz],!1);this.mac.w.isin(i.x,s,i.z,f.v[0]/o,f.v[1]/o,f.v[2]/o,2.5).t>.98&&this.mac.firlat(i,{tip:e.tip,o:f.o,v:f.v}),this.elH=null,this.cekBit=t+500}else t>e.t+1500&&(this.elH=null)}silahSec(t,e){let i=this.p,s=i.bir,r=i.iki,a=s&&(s.m>0||s.y>0)?s:r;return s&&!s.m&&this.he&&e<16&&r&&r.m>0&&(a=r),a?(this.silS!==a.s&&(this.silS=a.s,this.cekBit=t+Xt[a.s].cek*1e3,this.dolBit=0,this.isi=0,this.atS=0),i.sil=a.s,a):null}atesEt(t,e){let i=this.p,s=this.mac,r=this.he,a=r?this.uzak(r):99,o=this.silahSec(t,a);if(!o)return;let l=Xt[o.s];if(this.isi=Math.max(0,this.isi-e*l.sap[4]*6/Math.max(.2,l.top)),t-this.ates>350&&(this.atS=Math.max(0,this.atS-e*22)),this.dolBit)if(t>=this.dolBit){let A=l.tekTek?1:Math.min(l.sar-o.m,o.y);o.m+=A,o.y-=A,l.tekTek&&o.m<l.sar&&o.y>0&&!this.he?this.dolBit=t+l.dol*1e3:this.dolBit=0}else if(l.tekTek&&this.he&&o.m>0)this.dolBit=0;else return;if(o.m<=0||!r&&o.m<l.sar*.45&&t-this.sonG>1800){o.y>0&&(this.dolBit=t+l.dol*1e3);return}if(this.durb=l.durbun&&r&&a>7?1:0,!r||t<this.ilk||t<this.cekBit||s.faz==="don")return;let h=Math.abs(br(this.hy-this.yaw)),u=Math.abs(this.hp-this.pitch),f=Math.atan(.42/Math.max(1,a))+.008;if(h>f||u>f*1.3||l.durbun&&Math.hypot(this.g.vx,this.g.vz)>1.2||t<this.ates||t<this.sbek)return;let c=s.rast,d=Math.hypot(this.g.vx,this.g.vz)/(l.hiz*.0254),p=Aa(l,this.g,d,this.durb,this.isi)+(a>20?.002:0),x=l.desen?l.desen[Math.min(l.desen.length-1,Math.floor(this.atS))]:[0,0],m=1-Math.min(.92,.45+this.z.kon*.08),g=Math.PI/180,_=[...s.pl.values()].filter(A=>A.canli&&s.dusman(i,A)),b=th(s.w,_,[i.x,i.y+_s(this.g),i.z],this.yaw-x[0]*g*m,this.pitch+x[1]*g*m,l,p,c);s.atis(i,{t:"at",s:o.s,...b}),this.isi+=l.sap[4],this.atS++;let v=6e4/l.rpm;this.ates=t+v*(l.oto?1:1.15+c()*.5)+(!l.oto&&a>14?90:0),l.oto&&(this.seri<=0&&(this.seri=a<8?9+c()*10:a<18?4+c()*5:2+c()*3),--this.seri<=0&&(this.sbek=t+170+c()*(a>18?420:220)))}tik(t,e){let i=this.p,s=this.mac,r=this.g,a=s.rast;if(!i.canli)return;if(s.faz==="don"||s.faz==="bekle"){this.satT&&t>this.satT&&(this.satT=0,this.satinAl()),this.yaz(!1);return}this.satT&&(this.satT=0,this.satinAl()),s.dm&&!this.dmS&&(this.dmS=1),t>this.algT&&(this.algT=t+90+a()*40,this.algila(t)),t>this.karT&&(this.karT=t+260+a()*120,this.karar(t)),this.bekle>0&&(this.bekle-=e*1e3);let o=this.he,l=o?this.uzak(o):0,h=null,u=0,f=i.y+_s(r);if(o){if(t>this.teT){this.teT=t+260+a()*300;let I=this.z.hata,k=a()*6.28;this.tex=Math.cos(k)*I*a(),this.tey=Math.sin(k)*I*a()*.6}let M=Math.min(1,e*this.z.kon);this.ex+=(this.tex-this.ex)*M,this.ey+=(this.tey-this.ey)*M;let y=o.y+(o.egik?this.nisanK?1.17:.8:this.nisanK?1.64:1.12);this.hy=Math.atan2(-(o.x-i.x),-(o.z-i.z)),this.hp=Math.atan2(y-f,Math.max(.3,Math.hypot(o.x-i.x,o.z-i.z)));let T=Math.PI/180*Math.min(1,9/Math.max(3,l)+.25);h=this.hy+this.ex*T,u=this.hp+this.ey*T}else if(this.elH)this.elAt_(t),h=this.istY,u=this.istP;else if(this.sonKon&&t-this.sonKon.t<(this.sonKon.kesin?3200:1800))h=Math.atan2(-(this.sonKon.x-i.x),-(this.sonKon.z-i.z)),u=Math.atan2(this.sonKon.y+1.3-f,Math.max(2,this.uzak(this.sonKon))),this.sonKon.kesin&&t-this.sonKon.t>500&&t-this.sonKon.t<900&&a()<e*1.2&&this.elDene(t,this.sonKon.x,this.sonKon.y,this.sonKon.z);else if(this.yol&&!this.vardi){let M=s.nav,y=this.yol[Math.min(this.yol.length-1,this.yi+7)],T=M.x[y]-i.x,I=M.z[y]-i.z;T*T+I*I>.7&&(h=Math.atan2(-T,-I),u=Math.atan2(M.y[y]+1.5-f,Math.hypot(T,I))*.6)}else{if(t>this.bakT){this.bakT=t+1300+a()*2200;let M=s.faz==="kurulu"?[s.c4.x,s.c4.z]:i.tk==="S"&&this.bakis?this.bakis:[i.x+a()*20-10,i.z+a()*20-10];this.bakY=Math.atan2(-(M[0]-i.x),-(M[1]-i.z))+(a()-.5)*(i.tk==="S"?.5:1.6)}h=this.bakY,u=0}if(t<this.kor&&(h=this.yaw+Math.sin(t/170)*.4),h!==null){let M=br(h-this.yaw),y=u-this.pitch,T=this.z.don*Math.PI/180*e,I=Math.min(1,e*(o?11:6));this.yaw=br(this.yaw+Math.max(-T,Math.min(T,M*I+Math.sign(M)*Math.min(Math.abs(M),.004)))),this.pitch+=Math.max(-T,Math.min(T,y*I)),this.pitch=Math.max(-1.4,Math.min(1.4,this.pitch))}this.atesEt(t,e);let c=0,d=0,p=!1,x=!1,m=!1,g=Xt[i.sil]||Xt.bicak;if(o&&t>this.ilk-250&&!this.kul){let M=g.tur==="tufek"||g.tur==="nisanci";if(t>this.yanT){this.yanT=t+280+a()*620;let k=M&&l>9;this.yan=k&&a()<.62?0:a()<.5?-1:1,this.comel=l>9&&a()<.22?t+700:0}let y=g.oto||M?t-this.ates<60&&l>7:!1,T=Math.cos(this.yaw),I=-Math.sin(this.yaw);if((!y||g.tur==="smg")&&(c=T*this.yan,d=I*this.yan),g.tur==="pompali"&&l>5&&(c-=Math.sin(this.yaw),d-=Math.cos(this.yaw)),x=t<this.comel,c||d){let k=Math.hypot(c,d);s.w.tara(i.x+c/k*.7,i.y+.6,i.z+d/k*.7,i.x+c/k*.7,i.y-1.1,i.z+d/k*.7,.1,.1,.1,!0).t>=1&&(c=d=0,this.yan*=-1)}}else if(this.kul)x=!0;else if(this.bekle<=0&&!this.elH){let M=this.yuru(t,e);M&&([c,d,p]=M,m=this.yurusun,x=M[3])}let _=Math.hypot(c,d);_>1&&(c/=_,d/=_);let b=-Math.sin(this.yaw),v=-Math.cos(this.yaw),A={ileri:c*b+d*v,yan:c*-v+d*b,zipla:p,comel:x,yuru:m,yaw:this.yaw,azami:g.hiz*.0254*(this.durb&&g.hizD?g.hizD/g.hiz:1)};for(let M=0;M<2;M++)if(jl(s.w,r,A,e/2),r.dusus&&(s.mesaj(i.id,{t:"dus",h:r.dusus}),r.dusus=0,!i.canli))return;this.ayir(e),this.yaz(!0)}yaz(){let t=this.p,e=this.g;t.vx=e.vx,t.vz=e.vz,t.x=e.x,t.y=e.y,t.z=e.z,t.yaw=this.yaw,t.pitch=this.pitch,t.egik=e.egik,t.yerde=e.yer,t.kul=!!this.kul,t.bay=1|(e.egik?2:0)|(e.yer?4:0)|(this.durb?16:0)|(this.dolBit?32:0)|(this.kul?64:0)}ayir(t){let e=this.p,i=this.g;for(let s of this.mac.pl.values()){if(s===e||!s.canli)continue;let r=i.x-s.x,a=i.z-s.z,o=Math.hypot(r,a);if(o<.72&&o>.001&&Math.abs(s.y-i.y)<1.5){let l=Math.min(.72-o,t*2.2),h=this.mac.w.tara(i.x,i.y+Tn(i)/2+.02,i.z,i.x+r/o*l,i.y+Tn(i)/2+.02,i.z+a/o*l,.38,Tn(i)/2,.38,!0);h.ic||(i.x+=r/o*l*h.t,i.z+=a/o*l*h.t)}}}yuru(t,e){let i=this.mac.nav,s=this.yol,r=this.g,a=this.mac.w;if(this.vardi=!1,!s)return this.vardi=!0,null;let o=this.yi;for(let x=Math.min(s.length-1,o+7);x>=o;x--)if(Math.hypot(i.x[s[x]]-r.x,i.z[s[x]]-r.z)<.48&&Math.abs(i.y[s[x]]-r.y)<.6){o=Math.min(s.length-1,x+1);break}if(this.yi=o,o>=s.length-1&&Math.hypot(i.x[s[o]]-r.x,i.z[s[o]]-r.z)<.5)return this.vardi=!0,null;let l=(x,m)=>{for(let g=0;g<8;g++)if(i.k[x*8+g]===m)return i.tur[x*8+g];return 0},h=o,u=!1,f=!1;if(o>0&&l(s[o-1],s[o])===1&&i.y[s[o]]-r.y>.3){let x=Math.hypot(i.x[s[o]]-r.x,i.z[s[o]]-r.z);u=r.yer&&x<1.05,f=!r.yer}else for(let x=Math.min(s.length-1,o+5);x>o;x--){let m=Math.abs(i.y[s[x]]-r.y)<.35;for(let M=Math.max(1,o);M<=x&&m;M++)l(s[M-1],s[M])&&(m=!1);if(!m)continue;let g=i.x[s[x]],_=i.z[s[x]],b=Tn(r)/2,v=a.tara(r.x,r.y+b+.3,r.z,g,i.y[s[x]]+b+.3,_,.38+.02,b-.15,.38+.02,!0);if(!(v.t<1||v.ic||a.tara((r.x+g)/2,r.y+.5,(r.z+_)/2,(r.x+g)/2,r.y-.6,(r.z+_)/2,.1,.1,.1,!0).t>=1)){h=x;break}}let c=i.x[s[h]]-r.x,d=i.z[s[h]]-r.z,p=Math.hypot(c,d)||1;if(c/=p,d/=p,t>this.takT){let x=Math.hypot(r.x-this.takX,r.z-this.takZ);if(this.takX=r.x,this.takZ=r.z,this.takT=t+450,x<.22?this.tak++:this.tak=Math.max(0,this.tak-1),this.tak===4){let m=this.hedef;this.hedef=null,m&&this.git(m.x,m.y,m.z,m.neden,this.p.id+Math.floor(t)%97)}this.tak>7&&(this.tak=0,this.kacY=t+500,this.kacA=this.mac.rast()*6.28)}return this.tak>=2&&r.yer&&!u&&(u=this.mac.rast()<e*5),t<(this.kacY||0)&&(c=Math.cos(this.kacA),d=Math.sin(this.kacA)),[c,d,u,f]}};var Sh=class{constructor(t){let e=new Int16Array(t,0,4);this.n=e[0],this.g=e[1]/100,this.x0=e[2]/10,this.z0=e[3]/10;let i=this.n,s=8;this.d=new Int16Array(t,s,i*3),s+=i*6,this.k=new Int16Array(t,s,i*8),s+=i*16,this.tur=new Uint8Array(t,s,i*8),this.x=new Float32Array(i),this.y=new Float32Array(i),this.z=new Float32Array(i),this.iz=new Map;for(let r=0;r<i;r++){this.x[r]=this.x0+(this.d[r*3]+.5)*this.g,this.z[r]=this.z0+(this.d[r*3+1]+.5)*this.g,this.y[r]=this.d[r*3+2]/100;let a=this.d[r*3]*1e3+this.d[r*3+1];(this.iz.get(a)||this.iz.set(a,[]).get(a)).push(r)}this.G=new Float32Array(i),this.F=new Float32Array(i),this.P=new Int32Array(i),this.S=new Int32Array(i),this.sira=0,this.tehlike=new Float32Array(i)}yakin(t,e,i,s=3){let r=Math.floor((t-this.x0)/this.g),a=Math.floor((i-this.z0)/this.g),o=-1,l=1e9;for(let h=0;h<=s;h++){for(let u=-h;u<=h;u++)for(let f=-h;f<=h;f++)if(Math.max(Math.abs(u),Math.abs(f))===h)for(let c of this.iz.get((r+u)*1e3+a+f)||[]){let d=this.y[c]-e,p=(this.x[c]-t)**2+(this.z[c]-i)**2+d*d*(d>.6?12:4);p<l&&(l=p,o=c)}if(o>=0&&l<(h*this.g)**2+.5)break}return o}yol(t,e,i=0){if(t<0||e<0)return null;if(t===e)return[t];let{G:s,F:r,P:a,S:o,k:l,tur:h}=this,u=++this.sira,f=[t],c=m=>Math.hypot(this.x[m]-this.x[e],(this.y[m]-this.y[e])*1.5,this.z[m]-this.z[e]);s[t]=0,r[t]=c(t),a[t]=-1,o[t]=u*2;let d=0,p=m=>{let g=f.length;for(f.push(m);g;){let _=g-1>>1;if(r[f[_]]<=r[m])break;f[g]=f[_],g=_}f[g]=m},x=()=>{let m=f[0],g=f.pop();if(f.length){let _=0,b=f.length;for(;;){let v=2*_+1;if(v>=b||(v+1<b&&r[f[v+1]]<r[f[v]]&&v++,r[f[v]]>=r[g]))break;f[_]=f[v],_=v}f[_]=g}return m};for(;f.length&&d++<3e4;){let m=x();if(o[m]!==u*2+1){if(m===e){let g=[];for(let _=e;_>=0;_=a[_])g.push(_);return g.reverse()}o[m]=u*2+1;for(let g=0;g<8;g++){let _=l[m*8+g];if(_<0||o[_]===u*2+1)continue;let b=h[m*8+g],v=Math.hypot(this.x[m]-this.x[_],this.y[m]-this.y[_],this.z[m]-this.z[_])+(b===1?2.5:b===2?1.5:0)+this.tehlike[_]+(i?(_*7919+i*104729)%97/97*.8:0),A=s[m]+v;o[_]===u*2&&A>=s[_]||(s[_]=A,r[_]=A+c(_),a[_]=m,o[_]=u*2,p(_))}}}return null}uzunluk(t){let e=0;for(let i=1;i<t.length;i++)e+=Math.hypot(this.x[t[i]]-this.x[t[i-1]],this.z[t[i]]-this.z[t[i-1]]);return e}};var Au=10,Ap=n=>String(n||"").replace(/[\u0000-\u001f\u007f<>]/g,"").trim().slice(0,16)||"Oyuncu",Th=class{constructor(t){Object.assign(this,t),this.k=new Map,this.no=1,this.durum="lobi",this.eski=new Map,this.mac=null,this.bot=null,this.son=performance.now(),this.kareT=0,this.sonLobi=0,this.ben=this.yeni(t.ad,t.tok,null),t.agli&&(this.ag=new _h(t.kod,{ad:e=>this.kabul(e),katil:(e,i)=>this.katil(e,i),ayril:(e,i)=>this.ayril(e,i),mesaj:(e,i)=>{e.oy&&this.mesaj(e.oy.id,i)},ikili:(e,i)=>this.ikili(e,i),mod:()=>this.lobi(),durum:()=>t.agDurum?.(this.ag?.posta?.acik()||0)})),this.dur=Mr(0,()=>this.tik())}yeni(t,e,i){let s=this.no++%250||this.no++;t=Ap(t);let r=t,a=2;for(;[...this.k.values()].some(u=>u.ad.toLocaleLowerCase("tr")===r.toLocaleLowerCase("tr"));)r=t.slice(0,13)+" "+a++;let o=this.eski.get(e),l=u=>[...this.k.values()].filter(f=>f.tk===u).length,h={id:s,ad:r,tok:e,bag:i,tk:o?.tk||(l("A")<=l("S")?"A":"S"),hazir:!1,ping:0};return this.k.set(s,h),h}kabul(t){return t.sur!==Ql?"surum":[...this.k.values()].filter(e=>e.tok!==t.tok).length>=Au?"dolu":null}katil(t,e){for(let s of[...this.k.values()])s.tok===e.tok&&s.bag&&this.ayril(s.bag,!0);let i=this.yeni(e.ad,e.tok,t);t.oy=i,this.ver(i.id,{t:"hos",id:i.id}),this.lobi(),this.yaz(`${i.ad} kat\u0131ld\u0131`),this.durum==="mac"&&this.ver(i.id,this.yukleMesaji())}ayril(t,e){let i=t.oy;if(!i||!this.k.has(i.id))return;t.oy=null;let s=this.mac?.pl.get(i.id);this.eski.set(i.tok,{tk:s?.tk||i.tk,k:s?.k||0,a:s?.a||0,d:s?.d||0,para:s?.para,puan:s?.puan||0,mac:this.mac}),this.k.delete(i.id),this.mac&&(this.mac.cikar(i.id),this.botDenge()),e||this.yaz(`${i.ad} ayr\u0131ld\u0131`),this.lobi()}ver(t,e){let i=this.k.get(t);i&&(i.bag?i.bag.gonder(e):queueMicrotask(()=>this.yerel(e)))}hepsi(t){for(let e of this.k.values())this.ver(e.id,t)}yaz(t){this.hepsi({t:"yazi",x:t})}lobi(){this.sonLobi=performance.now();let t=this.mac;this.hepsi({t:"lobi",kod:this.kod,d:this.durum,ayar:this.ayar,sahip:this.ben.id,k:[...this.k.values()].map(e=>({id:e.id,ad:e.ad,tk:t?.pl.get(e.id)?.tk||e.tk,ping:Math.round(e.bag?.rtt||0),mod:e.bag?e.bag.mod:"sahip",h:e.hazir?1:0}))})}ikili(t,e){if(e[0]===252){this.ag.at(t.uz);return}if(e[0]!==2||!t.oy||!this.mac)return;let i=yu(e);t.sira!==void 0&&(i.sira-t.sira&65535)>32768||(t.sira=i.sira,this.mac.konum(t.oy.id,i))}yerelDurum(t){this.mac&&this.mac.konum(this.ben.id,yu(t))}mesaj(t,e){let i=this.k.get(t);if(!i)return;let s=i===this.ben;switch(e.t){case"tk":return!["A","S"].includes(e.tk)||e.tk===i.tk&&!this.mac?void 0:this.mac?this.takimDegis(i,e.tk):(i.tk=e.tk,this.lobi());case"ad":return i.ad=Ap(e.ad),this.lobi();case"sohbet":{let r=String(e.x||"").slice(0,120).trim(),a=performance.now();return!r||a-(i.sohT||0)<500?void 0:(i.sohT=a,this.hepsi({t:"sohbet",i:t,ad:i.ad,tk:this.mac?.pl.get(t)?.tk||i.tk,x:r}))}case"ayar":s&&this.durum==="lobi"&&(Object.assign(this.ayar,e.a),this.lobi());return;case"basla":s&&this.basla();return;case"lobiye":s&&this.lobiyeDon();return;case"at":if(e.kisi){if(s){let r=this.k.get(e.kisi);if(r?.bag){r.bag.gonder({t:"atildin"});let a=r.bag.uz;setTimeout(()=>this.ag?.at(a),300)}}return}break;case"hazir":return this.hazir(i)}this.mac?.mesaj(t,e)}yeterli(){return this.k.size>=2||this.ayar.bot>0}yukleMesaji(){return{t:"yukle",harita:this.ayar.harita,mod:this.ayar.mod}}async basla(){if(!this.yeterli()||this.durum==="mac")return;this.durum="mac";for(let s of this.k.values())s.hazir=!1;this.eski.clear(),this.lobi(),this.hepsi(this.yukleMesaji());let t=await this.haritaVer(this.ayar.harita);if(this.durum!=="mac")return;let e=new pr(t.m.carp),i=new Sh(t.nav);this.mac=new Mh({harita:t.m,dunya:e,nav:i,ayar:{mod:this.ayar.mod,hedef:this.ayar.hedef},simdi:()=>performance.now(),gonder:(s,r)=>s?this.ver(s,r):this.hepsiMac(r)}),this.bot=new bh(this.mac,this.ayar.bot||2),this.basT=performance.now()+14e3,this.basladi=!1;for(let s of this.k.values())s.hazir&&this.macaEkle(s)}hepsiMac(t){for(let e of this.k.values())e.hazir&&this.ver(e.id,t)}hazir(t){this.durum==="mac"&&(t.hazir=!0,this.hepsi({t:"bekle",n:[...this.k.values()].filter(e=>e.hazir).length,m:this.k.size}),this.mac&&this.macaEkle(t))}macaEkle(t){let e=this.mac;if(e.pl.has(t.id))return;let i=t.tk;if(this.basladi){let a=this.eski.get(t.tok),o=[...e.pl.values()].filter(h=>h.tk==="A"&&!h.bot).length,l=[...e.pl.values()].filter(h=>h.tk==="S"&&!h.bot).length;i=a?.mac===e?a.tk:o===l?i:o<l?"A":"S"}let s=e.ekle(t.id,t.ad,i),r=this.eski.get(t.tok);r?.mac===e&&(s.k=r.k,s.a=r.a,s.d=r.d,s.puan=r.puan,r.para!==void 0&&(s.para=r.para)),this.basladi&&(this.botDenge(),e.tamDurum(t.id))}botEkle(t){let e=this.mac,i=new Set([...e.pl.values()].map(o=>o.ad)),s=Qf.map(o=>"BOT "+o).filter(o=>!i.has(o)),r=200;for(;e.pl.has(r);)r++;let a=e.ekle(r,s[Math.floor(Math.random()*s.length)]||"BOT",t,1);this.bot.ekle(a),a.canli&&a.dogdu()}botSil(t){let e=this.mac,i=[...e.pl.values()].filter(s=>s.bot&&s.tk===t).sort((s,r)=>s.canli-r.canli)[0];return i?(this.bot.cikar(i.id),e.cikar(i.id),!0):!1}botDenge(){if(!this.mac)return;let t=this.mac,e=(i,s)=>[...t.pl.values()].filter(r=>r.tk===i&&(s===void 0||!!r.bot===s)).length;if(!this.ayar.bot){for(let i of["A","S"])for(;this.botSil(i););return}for(let i of["A","S"]){let s=Math.max(0,this.ayar.boy-e(i,!1));for(;e(i,!0)>s&&this.botSil(i););for(;e(i,!0)<s&&t.pl.size<20;)this.botEkle(i)}}takimDegis(t,e){let i=this.mac,s=i.pl.get(t.id);if(!s||s.tk===e||i.dm)return;let r=a=>[...i.pl.values()].filter(o=>o.tk===a&&!o.bot).length;if(!this.ayar.bot&&r(e)>r(s.tk)-1)return this.ver(t.id,{t:"yazi",x:"O tak\u0131m zaten kalabal\u0131k"});s.canli&&i.oldur(s,null,"dus",{}),s.tk=e,t.tk=e,s.bir=s.iki=null,s.zirh=0,s.kask=s.kit=!1,s.el={},s.para=Math.min(s.para,800+(i.tur>1?1e3:0)),i.kirli=!0,this.yaz(`${t.ad} tak\u0131m de\u011Fi\u015Ftirdi`),this.botDenge(),i.denetle(),this.lobi()}lobiyeDon(){this.durum="lobi",this.mac=null,this.bot=null,this.basladi=!1;for(let t of this.k.values())t.hazir=!1;this.hepsi({t:"lobiye"}),this.lobi()}yenidenBasla(){this.mac&&(this.botDenge(),this.mac.basla())}tik(){let t=performance.now(),e=Math.min(.25,(t-this.son)/1e3);if(e<1/34)return;this.son=t,t-this.sonLobi>3e3&&this.lobi();let i=this.mac;if(!i)return;if(!this.basladi){let a=[...this.k.values()];if(a.length&&(a.every(o=>o.hazir)||t>this.basT&&this.ben.hazir))this.basladi=!0,this.botDenge(),i.basla(),this.lobi();else return}for(let a of this.k.values()){let o=i.pl.get(a.id);o&&(o.ping=Math.round(a.bag?.rtt||0))}let s=e;for(;s>0;){let a=Math.min(s,.05);i.tik(a),this.bot.tik(a),s-=a}let r=_p(t,[...i.pl.values()]);this.kareT++;for(let a of this.k.values())a.hazir&&(a.bag?(a.bag.dog||this.kareT%3===0)&&a.bag.hizli(r.slice()):this.yerelIkili(r))}kapat(){this.dur(),this.ag?.kapat(),this.mac=null}};var Ce=44100,Ei=Math.PI*2,ee=n=>new Float32Array(Math.ceil(n*Ce)),Eu=1,Ts=()=>(Eu=Eu*16807%2147483647,Eu/10737418235e-1-1),za=(n,t)=>{let e=Math.tanh(t);for(let i=0;i<n.length;i++)n[i]=Math.tanh(n[i]*t)/e;return n},ie=(n,t=.95)=>{let e=0;for(let s of n)e=Math.max(e,Math.abs(s));if(e)for(let s=0;s<n.length;s++)n[s]*=t/e;let i=Math.min(n.length,Math.floor(Ce*.004));for(let s=0;s<i;s++)n[n.length-1-s]*=s/i;return n};function Qt(n,{b:t=0,s:e,g:i=1,f0:s=8e3,f1:r=400,sn:a=.1,at:o=0,yg:l=0}){let h=0,u=0,f=0,c=Math.floor(t*Ce),d=Math.min(n.length-c,Math.floor((e||a*7)*Ce));for(let p=0;p<d;p++){let x=p/Ce,m=r+(s-r)*Math.exp(-x/(a*.6)),g=1-Math.exp(-Ei*m/Ce),_=Ts();h+=g*(_-h),u+=g*(h-u);let b=u;l&&(f+=(1-Math.exp(-Ei*l/Ce))*(b-f),b-=f),n[c+p]+=b*i*Math.exp(-x/a)*(o?Math.min(1,x/o):1)}return n}function Te(n,{b:t=0,f0:e,f1:i=e,sn:s=.1,g:r=1,k:a=.03,at:o=0}){let l=0,h=Math.floor(t*Ce),u=Math.min(n.length-h,Math.floor(s*8*Ce));for(let f=0;f<u;f++){let c=f/Ce;l+=Ei*(i+(e-i)*Math.exp(-c/a))/Ce,n[h+f]+=Math.sin(l)*r*Math.exp(-c/s)*(o?Math.min(1,c/o):1)}return n}var Le=(n,t,e,i,s=.012)=>(Te(n,{b:t,f0:e,sn:s,g:i*.5}),Te(n,{b:t,f0:e*1.51,sn:s*.7,g:i*.35}),Te(n,{b:t,f0:e*2.32,sn:s*.5,g:i*.25}),Qt(n,{b:t,f0:9e3,f1:2500,sn:.004,g:i*1.2,yg:1200}),n),Zi=n=>()=>{let t=ee(n.u||.9);return Qt(t,{f0:15e3,f1:5e3,sn:.0035,g:n.c??1.4,yg:1500}),Qt(t,{f0:n.f||6500,f1:n.f2||700,sn:n.sn||.055,g:n.n||2}),Te(t,{f0:n.b||190,f1:n.b2||52,k:.025,sn:n.bs||.07,g:n.bg??1.1}),Qt(t,{b:.012,f0:n.kf||1700,f1:260,sn:n.ks||.22,g:n.kg??.55,at:.02}),n.mek&&Le(t,.055,2100,.12),ie(za(t,n.d||2.2),n.p||.95)},La=n=>()=>{let t=ee(.22);return Te(t,{f0:n.f0,f1:n.f1,k:.012,sn:n.s||.025,g:n.g||.8}),Qt(t,{f0:n.n0,f1:n.n1,sn:n.ns,g:n.ng,yg:n.yg||0}),Qt(t,{b:.045+Math.random()*.02,f0:n.n0*.7,f1:n.n1,sn:n.ns*.7,g:n.ng*.5,yg:n.yg||0}),n.r&&(Te(t,{f0:n.r*(1+Ts()*.04),sn:.06,g:.22}),Te(t,{f0:n.r*2.41,sn:.04,g:.12})),ie(t,.8)},jn=(n,t,e=0)=>()=>{let i=ee(t);for(let[s,r,a,o]of n){let l=Math.floor(s*Ce);for(let h=0;h<a*Ce*2&&l+h<i.length;h++){let u=h/Ce,f=Math.min(1,u/.012)*Math.exp(-u/a*1.6),c=Math.sin(Ei*r*u)+.35*Math.sin(Ei*2*r*u)*Math.exp(-u*6)+.18*Math.sin(Ei*3*r*u)*Math.exp(-u*9);e&&(c+=.3*Math.sin(Ei*r*1.006*u)),i[l+h]+=c*o*f}}return ie(i,.8)},ku={tab1:Zi({f:7500,sn:.032,b:260,b2:80,bs:.04,ks:.13,kg:.35,u:.6,mek:1}),tab2:Zi({f:6800,sn:.04,b:230,b2:70,bs:.05,ks:.16,kg:.4,u:.65,mek:1}),agir:Zi({f:6e3,sn:.075,b:170,b2:42,bs:.11,ks:.32,kg:.75,u:1.1,d:3}),sus:()=>{let n=ee(.3);return Qt(n,{f0:3400,f1:700,sn:.028,g:2,yg:180}),Te(n,{f0:210,f1:90,sn:.03,g:.5}),Le(n,.04,2600,.3),ie(za(n,1.5),.75)},smg:Zi({f:7e3,sn:.034,b:240,b2:76,bs:.042,ks:.14,kg:.36,u:.55,mek:1}),smg2:Zi({f:8200,sn:.028,b:280,b2:92,bs:.036,ks:.12,kg:.32,u:.5,mek:1}),pomp:Zi({f:5200,sn:.09,b:150,b2:38,bs:.13,ks:.36,kg:.85,u:1.2,d:3}),tuf1:Zi({f:6800,sn:.05,b:210,b2:58,bs:.065,ks:.24,kg:.5,u:.85}),tuf2:Zi({f:5900,sn:.062,b:185,b2:48,bs:.085,ks:.28,kg:.62,u:.95,d:2.7}),tuf3:Zi({f:7600,sn:.046,b:225,b2:62,bs:.06,ks:.22,kg:.46,u:.85,mek:1}),nis1:Zi({f:6600,sn:.075,b:180,b2:46,bs:.1,ks:.42,kg:.75,u:1.4,d:2.8}),nis2:Zi({f:5e3,sn:.12,b:140,b2:32,bs:.17,ks:.62,kg:1.05,u:2,d:3.6}),a_tas:La({f0:150,f1:70,n0:3600,n1:700,ns:.022,ng:1.3}),a_metal:La({f0:210,f1:110,n0:5200,n1:1200,ns:.018,ng:.8,r:420,yg:300}),a_ahsap:La({f0:190,f1:92,s:.045,g:1.3,n0:1900,n1:420,ns:.02,ng:.9}),a_kum:La({f0:110,f1:60,g:.4,n0:4800,n1:1300,ns:.04,ng:1.3,yg:500}),a_cam:La({f0:220,f1:130,n0:6500,n1:2600,ns:.015,ng:.8,r:1500}),inis:()=>{let n=ee(.3);return Te(n,{f0:130,f1:48,sn:.06,g:1.4}),Qt(n,{f0:2600,f1:500,sn:.035,g:1.4}),ie(n,.9)},c_tas:()=>{let n=ee(.25);return Qt(n,{f0:9e3,f1:1600,sn:.012,g:2,yg:600}),Te(n,{f0:900,f1:300,sn:.012,g:.5}),Qt(n,{b:.03,f0:5e3,f1:2e3,sn:.05,g:.25,yg:900}),ie(n,.7)},c_metal:()=>{let n=ee(.4);for(let[t,e]of[[1450,.6],[2380,.45],[3710,.3],[5200,.2]])Te(n,{f0:t,sn:.06,g:e});return Qt(n,{f0:11e3,f1:4e3,sn:.006,g:1.4,yg:1500}),ie(n,.7)},c_ahsap:()=>{let n=ee(.2);return Te(n,{f0:420,f1:210,sn:.022,g:1}),Qt(n,{f0:5200,f1:900,sn:.012,g:1.5}),ie(n,.7)},c_kum:()=>ie(Qt(ee(.2),{f0:4e3,f1:800,sn:.03,g:1}),.6),c_cam:()=>{let n=ee(.4);for(let t=0;t<9;t++)Te(n,{b:t*.012*Math.random(),f0:2600+Math.random()*5200,sn:.03+Math.random()*.04,g:.3});return ie(n,.6)},vuc:()=>{let n=ee(.2);return Te(n,{f0:190,f1:80,sn:.03,g:1.2}),Qt(n,{f0:2200,f1:500,sn:.018,g:1.5}),ie(n,.8)},kafa:()=>{let n=ee(.5);for(let[t,e,i]of[[2050,.8,.09],[3260,.5,.07],[4870,.3,.05],[980,.4,.05]])Te(n,{f0:t,sn:i,g:e});return Qt(n,{f0:12e3,f1:4e3,sn:.005,g:1.2,yg:1500}),ie(n,.8)},sallan:()=>{let n=ee(.28);return Qt(n,{f0:1400,f1:3200,sn:.07,at:.06,g:1.2,yg:500}),ie(n,.45)},kes:()=>{let n=ee(.25);return Qt(n,{f0:6e3,f1:1400,sn:.03,g:1.4,yg:400}),Te(n,{f0:260,f1:110,sn:.03,g:.7}),ie(n,.7)},kesT:()=>Le(Qt(ee(.3),{f0:8e3,f1:3e3,sn:.01,g:1,yg:1500}),0,1900,.8,.05),s_cik:()=>{let n=ee(.3);return Le(n,0,1300,.7),Qt(n,{b:.02,f0:3600,f1:1200,sn:.04,g:.5,at:.01,yg:400}),ie(n,.55)},s_tak:()=>{let n=ee(.3);return Qt(n,{f0:2600,f1:900,sn:.025,g:.5,yg:300}),Le(n,.05,900,1.1,.02),Te(n,{b:.05,f0:260,f1:140,sn:.025,g:.7}),ie(n,.65)},s_kur:()=>{let n=ee(.35);return Le(n,0,1700,.8),Qt(n,{b:.01,f0:5200,f1:2200,sn:.03,g:.5,yg:900}),Le(n,.12,1250,1,.018),ie(n,.65)},fisek:()=>{let n=ee(.2);return Le(n,0,1500,.6),Le(n,.06,1e3,.9,.016),ie(n,.55)},pompa:()=>{let n=ee(.5);return Qt(n,{f0:3800,f1:1200,sn:.04,g:.8,yg:400}),Le(n,.05,1e3,1,.02),Qt(n,{b:.2,f0:3400,f1:1e3,sn:.04,g:.8,yg:400}),Le(n,.27,820,1.1,.024),ie(n,.75)},surgu:()=>{let n=ee(.9);return Le(n,0,2100,.6),Qt(n,{b:.1,f0:4600,f1:1800,sn:.05,g:.5,yg:700}),Le(n,.2,1500,.9,.02),Qt(n,{b:.38,f0:4600,f1:1800,sn:.05,g:.5,yg:700}),Le(n,.48,1200,1,.02),Le(n,.62,1900,.6),ie(n,.65)},bos:()=>ie(Le(ee(.1),0,2600,1,.008),.5),cek:()=>{let n=ee(.35);return Qt(n,{f0:1600,f1:700,sn:.07,at:.03,g:.9}),Le(n,.13,1500,.45),ie(n,.4)},durb:()=>ie(Le(ee(.12),0,1900,.8,.012),.35),pim:()=>{let n=ee(.3);return Le(n,0,3100,.7,.02),Le(n,.09,2400,.6,.016),ie(n,.5)},at:()=>{let n=ee(.3);return Qt(n,{f0:900,f1:2200,sn:.08,at:.05,g:1,yg:300}),ie(n,.4)},sek:()=>{let n=ee(.25);for(let[t,e]of[[1150,.7],[1920,.5],[3050,.3]])Te(n,{f0:t,sn:.03,g:e});return Te(n,{f0:240,f1:120,sn:.02,g:.5}),ie(n,.55)},patla:()=>{let n=ee(2.4);return Qt(n,{f0:9e3,f1:1800,sn:.02,g:2.4}),Qt(n,{f0:2400,f1:130,sn:.3,g:3}),Te(n,{f0:95,f1:26,k:.09,sn:.34,g:2}),Qt(n,{b:.08,f0:700,f1:90,sn:.75,g:1.3,at:.08}),ie(za(n,3),.98)},bomba:()=>{let n=ee(4.5);return Qt(n,{f0:8e3,f1:900,sn:.05,g:2.4}),Qt(n,{f0:1500,f1:70,sn:.9,g:3.4}),Te(n,{f0:70,f1:20,k:.2,sn:.9,g:2.4}),Qt(n,{b:.25,f0:500,f1:60,sn:1.4,g:1.7,at:.2}),ie(za(n,3.4),.98)},flas:()=>{let n=ee(1.6);return Qt(n,{f0:15e3,f1:2400,sn:.03,g:3}),Te(n,{f0:160,f1:50,sn:.07,g:1.4}),Qt(n,{b:.02,f0:1500,f1:300,sn:.3,g:.7}),ie(za(n,3),.95)},cinla:()=>{let n=ee(3);for(let t=0;t<n.length;t++){let e=t/Ce;n[t]=(Math.sin(Ei*3650*e)+.4*Math.sin(Ei*3662*e))*Math.exp(-e*1.1)*Math.min(1,e*30)}return ie(n,.5)},sis:()=>{let n=ee(2.6);return Qt(n,{f0:9e3,f1:3200,sn:.8,at:.05,g:1,yg:900}),Qt(n,{f0:2500,f1:500,sn:.03,g:1.2}),ie(n,.6)},cam:()=>{let n=ee(.9);Qt(n,{f0:14e3,f1:5e3,sn:.03,g:1.6,yg:1800});for(let t=0;t<26;t++)Te(n,{b:Math.random()*.22,f0:2200+Math.random()*6500,sn:.02+Math.random()*.06,g:.22});return Qt(n,{b:.05,f0:900,f1:220,sn:.3,at:.08,g:1.3}),ie(n,.85)},ates:()=>{let n=ee(3),t=0,e=0;for(let r=0;r<n.length;r++)t+=.035*(Ts()-t),e+=.004*(t-e),n[r]=(t-e)*2+(Math.random()<.0011?Ts()*1.4:0);let i=0;for(let r=0;r<n.length;r++)i+=.4*(n[r]-i),n[r]=i;let s=Math.floor(.4*Ce);for(let r=0;r<s;r++){let a=r/s;n[r]=n[r]*a+n[n.length-s+r]*(1-a)}return ie(n.slice(0,n.length-s),.6)},bip:()=>{let n=ee(.16);return Te(n,{f0:2350,sn:.05,g:1,at:.002}),Te(n,{f0:4700,sn:.03,g:.25}),ie(n,.7)},tus:()=>{let n=ee(.1);return Te(n,{f0:1500,sn:.02,g:.8,at:.001}),ie(n,.4)},coz:()=>{let n=ee(.5);return Le(n,0,1400,.7),Le(n,.16,1900,.7),Le(n,.3,1600,.6),ie(n,.5)},tikla:()=>ie(Te(Qt(ee(.06),{f0:5e3,f1:2e3,sn:.006,g:.8}),{f0:900,f1:600,sn:.012,g:.6}),.3),al:jn([[0,660,.06,.8],[.06,990,.12,.8]],.35),para:jn([[0,1320,.05,.6],[.05,1760,.1,.6]],.3),hata:jn([[0,190,.1,.9],[.02,180,.1,.6]],.25,1),oldur:jn([[0,1046,.05,.7],[.045,1568,.14,.8]],.35),tur:jn([[0,196,.3,.9],[0,294,.3,.6],[.18,392,.5,.8]],1.1,1),kazan:jn([[0,392,.16,.8],[.13,494,.16,.8],[.26,587,.2,.8],[.4,784,.7,1],[.4,988,.7,.6]],1.7,1),kayip:jn([[0,392,.2,.8],[.17,370,.2,.8],[.34,311,.3,.8],[.55,233,.8,1],[.55,155,.8,.6]],1.9,1),kuruldu:jn([[0,880,.08,.9],[.12,880,.08,.9],[.24,1175,.3,1]],.8,1),o_dis:()=>wh(6,.0018,.02,1),o_liman:()=>{let n=wh(8,.003,.05,1);for(let t=0;t<n.length;t++)n[t]*=.55+.45*Math.sin(t/n.length*Ei*2)**2;return n},o_ic:()=>{let n=wh(5,.001,.008,.5);for(let t=0;t<n.length;t++){let e=t/Ce;n[t]+=(Math.sin(Ei*50*e)*.5+Math.sin(Ei*100*e)*.35+Math.sin(Ei*200*e)*.1)*.35}return ie(n,.5)},o_gece:()=>wh(6,.0012,.006,1)};function wh(n,t,e,i){let s=ee(n+.6),r=0,a=0,o=0;for(let h=0;h<s.length;h++){let u=Ts();r+=t*(u-r),a+=e*(u-a),o+=2e-4*(Ts()-o),s[h]=r*9+a*(1.2+o*60)}let l=Math.floor(.6*Ce);for(let h=0;h<l;h++){let u=h/l;s[h]=s[h]*u+s[s.length-l+h]*(1-u)}return ie(s.slice(0,s.length-l),.5*i)}var Ah=class{constructor(){this.buf=new Map,this.ses=.8,this.hazir=!1,this.don=[],this.gor=null}ac(){if(this.c){this.c.state==="suspended"&&this.c.resume();return}let t=window.AudioContext||window.webkitAudioContext;if(!t)return;let e=this.c=new t({latencyHint:"interactive"});Ce=e.sampleRate,this.ana=e.createGain(),this.ana.gain.value=this.ses;let i=e.createDynamicsCompressor();i.threshold.value=-14,i.ratio.value=5,i.attack.value=.002,i.release.value=.14,this.bog=e.createBiquadFilter(),this.bog.type="lowpass",this.bog.frequency.value=2e4,this.bog.connect(this.ana),this.ana.connect(i),i.connect(e.destination),this.yan=e.createConvolver(),this.yanG=e.createGain(),this.yanG.gain.value=.2,this.yan.connect(this.yanG),this.yanG.connect(this.bog);let s=Object.keys(ku),r=0,a=()=>{let o=performance.now();for(;r<s.length&&performance.now()-o<10;)this.uret(s[r++]);r<s.length?setTimeout(a,4):this.hazir=!0};a(),this.cevre("dis")}uret(t){if(this.buf.has(t)||!ku[t])return this.buf.get(t);let e=/^a_|^c_/.test(t)?3:1,i=[];for(let s=0;s<e;s++){let r=ku[t](),a=this.c.createBuffer(1,r.length,Ce);a.copyToChannel(r,0),i.push(a)}return this.buf.set(t,i),i}cevre(t){if(!this.c){this.ort=t;return}let e=t==="ic"?1.7:t==="gece"?.7:.9,i=Math.floor(e*Ce),s=this.c.createBuffer(2,i,Ce);for(let r=0;r<2;r++){let a=s.getChannelData(r),o=0;for(let l=0;l<i;l++){let h=l/Ce;o+=.35*(Ts()-o),a[l]=o*Math.exp(-h*(t==="ic"?3:6.5))*(l<Ce*.012?0:1)}if(t!=="ic")for(let l of[.043,.071,.118,.19]){let h=Math.floor((l+r*.006)*Ce);h<i&&(a[h]+=(1-l*3)*.9)}}this.yan.buffer=s,this.yanG.gain.value=t==="ic"?.5:.28,this.ort=t}ortam(t){if(this.ortamDur(),!t||!this.c)return;let e=this.uret("o_"+t);if(!e)return;let i=this.c.createBufferSource(),s=this.c.createGain();i.buffer=e[0],i.loop=!0,s.gain.value=0,s.gain.linearRampToValueAtTime(t==="ic"?.1:.16,this.c.currentTime+2),i.connect(s),s.connect(this.ana),i.start(),this.oS=[i,s]}ortamDur(){if(this.oS){try{this.oS[0].stop()}catch{}this.oS=null}}ayarla(t){this.ses=t,this.ana&&(this.ana.gain.value=t*t*1.1)}dinle(t,e,i,s,r){if(!this.c)return;this.kx=t,this.ky=e,this.kz=i;let a=this.c.listener,o=Math.cos(r),l=[-Math.sin(s)*o,Math.sin(r),-Math.cos(s)*o];if(a.positionX){let h=this.c.currentTime;a.positionX.setTargetAtTime(t,h,.012),a.positionY.setTargetAtTime(e,h,.012),a.positionZ.setTargetAtTime(i,h,.012),a.forwardX.setTargetAtTime(l[0],h,.012),a.forwardY.setTargetAtTime(l[1],h,.012),a.forwardZ.setTargetAtTime(l[2],h,.012),a.upX.value=0,a.upY.value=1,a.upZ.value=0}else a.setPosition(t,e,i),a.setOrientation(...l,0,1,0)}cal(t,e={}){let i=this.c;if(!i||i.state!=="running")return null;let s=this.uret(t);if(!s)return null;let r=i.createBufferSource();r.buffer=s[Math.floor(Math.random()*s.length)],r.playbackRate.value=(e.hiz||1)*(e.sabit?1:.97+Math.random()*.06),e.don&&(r.loop=!0);let a=i.createGain();a.gain.value=e.g??1;let o=r;if(e.x!==void 0){let l=Math.hypot(e.x-this.kx,e.y-this.ky,e.z-this.kz);if(l>(e.uz||70)&&!e.don)return null;let h=i.createBiquadFilter();h.type="lowpass";let u=this.gor&&l>1.5?!this.gor(e.x,e.y,e.z):!1;h.frequency.value=Math.max(420,19e3*Math.exp(-l/26)*(u?.32:1)),u&&(a.gain.value*=.72),r.connect(h);let f=i.createPanner();if(f.panningModel="HRTF",f.distanceModel="inverse",f.refDistance=e.ref||4,f.rolloffFactor=e.rol||1.15,f.maxDistance=200,f.positionX?(f.positionX.value=e.x,f.positionY.value=e.y,f.positionZ.value=e.z):f.setPosition(e.x,e.y,e.z),h.connect(a),a.connect(f),f.connect(this.bog),e.yan!==0){let c=i.createGain();c.gain.value=(e.yan??.5)*Math.min(1,6/(l+4))**.5,a.connect(c),c.connect(this.yan)}o=f}else if(r.connect(a),a.connect(e.duz?this.ana:this.bog),e.yan){let l=i.createGain();l.gain.value=e.yan,a.connect(l),l.connect(this.yan)}return r.start(i.currentTime+(e.gec||0)),{dur:()=>{try{a.gain.setTargetAtTime(0,i.currentTime,.08),r.stop(i.currentTime+.4)}catch{}},g:a}}sagir(t){if(!this.c)return;let e=this.c.currentTime,i=this.bog.frequency;i.cancelScheduledValues(e),i.setValueAtTime(520,e),i.setValueAtTime(520,e+t*.45),i.exponentialRampToValueAtTime(2e4,e+t)}};var Cn={g(n,t){try{return JSON.parse(localStorage.getItem("baskin_"+n))??t}catch{return t}},s(n,t){try{localStorage.setItem("baskin_"+n,JSON.stringify(t))}catch{}}},kh=[["tashan","Ta\u015Fhan","Ta\u015F sokaklar ve han avlusu"],["liman","Liman","G\xFCn bat\u0131m\u0131nda konteyner sahas\u0131"],["metro","Metro","\u0130ki katl\u0131 kapal\u0131 istasyon"],["cati","\xC7at\u0131","Gece, dar ve h\u0131zl\u0131. 1v1 i\xE7in"]],Np={tashan:[[33.6,3.2,26.4,.12,.03],[51,4.7,14.6,.62,-.08],[30.6,1.9,53.4,-.1,.1]],liman:[[46.4,1.9,13.2,-1.35,.13],[22.4,2,9.6,-1.45,.1],[59.8,4.9,56.6,.85,-.2]],metro:[[25,6.75,22.2,-.75,-.22],[10.4,1.8,18.6,-1.5,.06]],cati:[[36,1.9,24.8,.85,.05],[6.6,1.8,7.6,-1.9,.04]]},R=window.B={ayar:{hassas:2,ses:.8,fov:90,kalite:3,nisan:"#7dff6a",isaret:!0,hizGoster:!1,tam:!0,...Cn.g("ayar",{})},sahne:new Fn,kam:new je(74,16/9,.045,500),ses:new Ah,hud:new uh,girdi:{t:{},fare0:!1,fare2:!1},kilitli:!1,yaziyor:!1,magAc:!0,ist:null,sun:null,kon:null,lobiD:null,benId:0,hb:new Map,hBek:null,menuT:Math.random()*100,tok:Cn.g("tok","")||(()=>{let n=dn(20);return Cn.s("tok",n),n})()},Qn=G("t"),fi;try{fi=$f(Qn,{kenar:R.ayar.kalite>1,sakla:!!window.BASKIN_TEST})}catch(n){console.warn(n)}var Eh=n=>{G("uya").textContent=n,G("uya").hidden=!n};if(fi){let n="";try{let t=fi.getContext(),e=t.getExtension("WEBGL_debug_renderer_info");n=String(t.getParameter(e?e.UNMASKED_RENDERER_WEBGL:t.RENDERER))}catch{}/swiftshader|llvmpipe|softpipe|basic render/i.test(n)&&!window.BASKIN_TEST&&Eh("Taray\u0131c\u0131n ekran kart\u0131n\u0131 kullanm\u0131yor, oyun \xE7ok yava\u015F olur. Taray\u0131c\u0131 ayarlar\u0131nda donan\u0131m h\u0131zland\u0131rmay\u0131 a\xE7\u0131p taray\u0131c\u0131y\u0131 yeniden ba\u015Flat.")}else{R.ucYok=!0;let n=()=>{};fi={setSize:n,info:{reset:n,render:{}},clear:n,clearDepth:n,render:n},Eh("Taray\u0131c\u0131n 3B g\xF6r\xFCnt\xFCy\xFC a\xE7amad\u0131, oyun g\xF6r\xFCnmez. Taray\u0131c\u0131 ayarlar\u0131nda donan\u0131m h\u0131zland\u0131rmay\u0131 a\xE7\u0131p taray\u0131c\u0131y\u0131 yeniden ba\u015Flat.")}Qn.addEventListener("webglcontextlost",n=>{n.preventDefault(),Eh("Ekran kart\u0131 ba\u011Flant\u0131s\u0131 koptu. Sayfay\u0131 yenile, odaya kald\u0131\u011F\u0131n yerden d\xF6nersin.")});Qn.addEventListener("webglcontextrestored",()=>Eh(""));R.r=fi;var Na=1,Da=0,Ep=0,kp=0;function As(n){let t=R.ayar.kalite,e=Math.min(devicePixelRatio||1,t===3?1.5:1)*(t===1?.72:1)*Na,i=Math.max(320,Math.round(innerWidth*e)),s=Math.max(200,Math.round(innerHeight*e));!n&&i===Ep&&s===kp||(Ep=i,kp=s,fi.setSize(i,s,!1),R.kam.aspect=innerWidth/innerHeight,R.kam.updateProjectionMatrix(),R.ist&&(R.ist.elde.kam.aspect=R.kam.aspect,R.ist.elde.kam.updateProjectionMatrix()))}addEventListener("resize",()=>As());R.haritaVer=n=>(R.hb.has(n)||R.hb.set(n,Promise.all([fetch(`varlik/${n}.json`).then(t=>t.json()),fetch(`varlik/${n}.nav`).then(t=>t.arrayBuffer())]).then(([t,e])=>({m:t,nav:e})).catch(t=>{throw R.hb.delete(n),t})),R.hb.get(n));R.harita=async(n,t)=>{if(R.h?.m.ad===n)return t?.(1),R.h;let e=R.hNo=(R.hNo||0)+1,i=await $l.yukle(n,t);return i.m.mkam=Np[n],e!==R.hNo?(i.yoket(),R.h):(R.h&&(R.sahne.remove(R.h.kok),R.h.yoket()),R.h=i,R.sahne.add(i.kok),i.uygula(),ue.uGn.value=0,R.menuT=0,i)};var Tv=["menu","lobi","hud","yukle","tel"];function Tr(n){for(let t of Tv)G(t).hidden=t!==n;R.ek=n,n!=="hud"&&(G("skr").hidden=G("dura").hidden=G("mag").hidden=G("iml").hidden=!0)}var Ua=n=>{G("mh").textContent=n||""};R.skorGoster=(n,t)=>{G("skr").hidden=!n,G("skr").classList.toggle("tk",!!t),G("skD").hidden=!(t&&R.sun),G("skBek").hidden=!(t&&!R.sun),n&&t&&R.kilitli&&document.exitPointerLock?.(),t&&(G("dura").hidden=!0)};R.gonder=n=>{R.sun?R.sun.mesaj(R.sun.ben.id,n):R.kon?.gonder(n)};R.gonderDurum=n=>{R.sun?R.sun.yerelDurum(n):R.kon?.b?.hizli(n)};R.dogrudan=()=>!!R.sun||!!R.kon?.b?.dog;R.gonderAralik=()=>R.dogrudan()?1/32:1/14;R.gecikme=()=>R.sun?"oda sahibi":R.kon?.b?`${Math.round(R.kon.b.rtt)} ms${R.kon.b.dog?"":", yedek yol"}`:"kopuk";function Up(n){switch(n.t){case"hos":R.benId=n.id;return;case"lobi":R.lobiD=n,R.sun&&(R.benId=R.sun.ben.id),n.d==="lobi"&&R.ek!=="lobi"&&!R.ist&&Bp(),Pu();return;case"yukle":return Av(n);case"bekle":G("yDur").textContent=n.n<n.m?`${n.n} / ${n.m} oyuncu haz\u0131r`:"";return;case"lobiye":return Ev();case"atildin":ws("Oda sahibi seni odadan \xE7\u0131kard\u0131.");return;case"kapandi":ws("Oda sahibi oday\u0131 kapatt\u0131.");return;case"yazi":R.hud.sohbet($i(n.x)),R.ek==="lobi"&&(G("lDur").textContent=n.x);return;case"sohbet":R.hud.sohbet(`<b class="c${n.tk}">${$i(n.ad)}</b> ${$i(n.x)}`),R.ses.cal("tikla",{g:.6,duz:1});return}R.ist?.al(n)}var Fp=n=>{R.ist&&R.ist.ikili(n)};async function wv(n){if(R.ucYok)return;let t=n.elde,e=R.sahne,i=[];R.isin||=["A","S"].map(s=>new _r(new Fn,s));for(let s of R.isin)e.add(s.kok);try{await Promise.race([Promise.all([fi.compileAsync(e,R.kam),fi.compileAsync(t.sah,t.kam)]),new Promise(r=>setTimeout(r,5e3))]);for(let r of[e,t.sah])r.traverse(a=>{i.push([a,a.visible,a.frustumCulled]),a.visible=!0,a.frustumCulled=!1});let s=t.sil.geometry;fi.render(e,R.kam);for(let r of Li)t.sil.geometry=pi(r).geo,fi.render(t.sah,t.kam);t.sil.geometry=s}catch(s){console.warn(s)}for(let[s,r,a]of i)s.visible=r,s.frustumCulled=a;for(let s of R.isin)e.remove(s.kok)}async function Av(n){let t=kh.find(e=>e[0]===n.harita);R.ist&&(R.ist.yoket(),R.ist=null),R.ses.ac(),G("yAd").textContent=t[1],G("yAc").textContent=n.mod==="dm"?"\xD6l\xFCm ma\xE7\u0131":"Bomba kurma",G("yC").style.width="4%",G("yDur").textContent="Harita y\xFCkleniyor",G("yukle").style.backgroundImage=`url(varlik/k_${n.harita}.webp)`,Tr("yukle");try{let e=await R.harita(n.harita,r=>{G("yC").style.width=Math.round(r*100)+"%"});if(R.ek!=="yukle")return;let i=R.ist=new mh(R,e,n.mod);if(As(!0),G("yDur").textContent="Haz\u0131rlan\u0131yor",await wv(i),R.ist!==i)return;G("yDur").textContent="Di\u011Fer oyuncular bekleniyor",R.gonder({t:"hazir"}),R.magAc=!0;let s=()=>{R.ist&&(R.ist.d?(Tr("hud"),Ih(!R.kilitli,!0)):setTimeout(s,60))};s()}catch(e){console.error(e),ws("Harita y\xFCklenemedi. Ba\u011Flant\u0131n\u0131 kontrol edip tekrar dene.")}}function Ev(){R.ist&&(R.ist.yoket(),R.ist=null),document.pointerLockElement&&document.exitPointerLock(),R.skorGoster(!1),Bp(),Pu()}function Cu(){let n=G("ad").value.trim();return n?(Cn.s("ad",n),R.ad=n,Ua(""),R.ses.ac(),n):(Ua("\xD6nce ad\u0131n\u0131 yaz."),G("ad").focus(),null)}function Op(n,t={}){let e=Cu();if(!e)return;let i=Cn.g("oda",{});R.sun=new Th({kod:dn(6),ad:e,tok:R.tok,agli:n,ayar:{harita:kh.some(s=>s[0]===i.harita)?i.harita:"tashan",mod:i.mod||"bomba",hedef:i.hedef||7,bot:n?i.bot??0:i.bot||2,boy:i.boy||(n?3:4),...t},yerel:Up,yerelIkili:Fp,haritaVer:R.haritaVer,agDurum:()=>Pu()}),R.agli=n,R.benId=R.sun.ben.id,n&&history.replaceState(null,"","#"+R.sun.kod),R.sun.lobi()}function Iu(n){let t=Cu();if(t){if(n=n.toUpperCase().replace(/[^A-Z0-9]/g,""),n.length!==6){Ua("Oda kodu 6 karakter olmal\u0131.");return}R.agli=!0,R.kod=n,history.replaceState(null,"","#"+n),Rp("Odaya ba\u011Flan\u0131l\u0131yor"),R.kon=new vh(n,{ad:t,tok:R.tok,sur:Ql},{baglandi:()=>{R.kop=!1,clearTimeout(R.girZ),R.ist&&R.hud.mesaj("","",0)},koptu:()=>{R.kop=!0,R.ist?R.hud.mesaj("BA\u011ELANTI KOPTU","Yeniden ba\u011Flan\u0131l\u0131yor",1e6):Rp("Ba\u011Flant\u0131 koptu, yeniden deneniyor"),clearTimeout(R.girZ),R.girZ=setTimeout(()=>ws("Oda sahibine ula\u015F\u0131lam\u0131yor. Oda kapanm\u0131\u015F olabilir."),4e4)},red:e=>ws(e==="dolu"?`Oda dolu. En fazla ${Au} ki\u015Fi girebilir.`:"Oyun g\xFCncellenmi\u015F. Sayfay\u0131 yenileyip tekrar dene."),mesaj:(e,i)=>Up(i),ikili:(e,i)=>Fp(i),mod:()=>{},durum:()=>{}}),R.girZ=setTimeout(()=>{R.lobiD||ws("Odaya ula\u015F\u0131lamad\u0131. Kodu ve oda sahibinin sayfay\u0131 a\xE7\u0131k tuttu\u011Funu kontrol et.")},25e3)}}function Rp(n){Tr("menu"),G("mk").hidden=G("mg").hidden=G("md").hidden=!0,Ua(""),G("mh").textContent=n,G("mh").style.color="var(--kum)"}function Rh(n){Tr("menu"),G("mk").hidden=!1,G("mg").hidden=!1,G("mh").style.color="",Ua(n),kv(Cn.g("oda",{}).harita||"tashan");let t=location.hash.slice(1).toUpperCase(),e=/^[A-Z0-9]{6}$/.test(t);G("md").hidden=!e,G("mg").hidden=e,G("bKur").classList.toggle("i",e),G("bKur").textContent=e?"Kendi odan\u0131 kur":"Oda kur",e&&(G("kod").value=t,G("mdK").textContent=t),G("ad").value||G("ad").focus({preventScroll:!0})}function ws(n){clearTimeout(R.girZ),R.ist&&(R.ist.yoket(),R.ist=null),R.sun?.kapat(),R.kon?.kapat(),R.sun=R.kon=null,R.lobiD=null,document.pointerLockElement&&document.exitPointerLock(),history.replaceState(null,"",location.pathname+location.search),G("kod").value="",Rh(n)}function Bp(){Tr("lobi")}async function kv(n){try{await R.harita(n);let t=kh.find(e=>e[0]===n);G("mAd").textContent=t[1],G("mAc").textContent=t[2]}catch(t){console.warn(t)}}var Rv=()=>location.origin+location.pathname+"#"+(R.sun?.kod||R.kod||"");async function Cv(n){let t=Rv(),e=n.textContent;try{await navigator.clipboard.writeText(t),n.textContent="Kopyaland\u0131"}catch{prompt("Linki kopyala:",t)}setTimeout(()=>{n.textContent=e},1800)}function Pu(){let n=R.lobiD;if(!n||R.ek!=="lobi")return;let t=!!R.sun,e=n.ayar;G("lk").hidden=!R.agli,G("lKod").textContent=n.kod,R.h?.m.ad!==e.harita&&R.hIs!==e.harita&&(R.hIs=e.harita,R.harita(e.harita).catch(()=>{}).finally(()=>{R.hIs=null}));for(let a of["A","S"]){let o=n.k.filter(h=>h.tk===a);Ai(G("l"+a),o.map(h=>`<li><span>${$i(h.ad)}</span><small></small>${t&&h.id!==R.benId?`<button data-at="${h.id}">\xC7\u0131kar</button>`:""}</li>`).join("")+(e.bot>0&&e.boy>o.length?`<li class="bos">+ ${e.boy-o.length} bot</li>`:o.length?"":'<li class="bos">Bo\u015F</li>')),o.forEach((h,u)=>{G("l"+a).children[u].children[1].textContent=(h.id===n.sahip?"oda sahibi":h.mod==="aktarma"?`${h.ping} ms, yedek yol`:h.ping+" ms")+(h.id===R.benId?", sen":"")});let l=document.querySelector(`[data-tk=${a}]`);l.hidden=n.k.find(h=>h.id===R.benId)?.tk===a}Ai(G("hrt"),kh.map(a=>`<button class="hk" data-h="${a[0]}"><img src="varlik/k_${a[0]}.webp" alt=""><div><b>${a[1]}</b><small>${a[2]}</small></div></button>`).join(""));for(let a of G("hrt").children){let o=a.dataset.h===e.harita;a.classList.toggle("sec",o),a.setAttribute("aria-pressed",o),a.disabled=!t}for(let a of document.querySelectorAll(".sg[data-a]"))for(let o of a.children)o.classList.toggle("sec",String(e[a.dataset.a])===o.dataset.v),o.disabled=!t;G("aHd").hidden=e.mod==="dm",G("aBy").hidden=!(e.bot>0);let i=n.k.length,s=i>=2||e.bot>0,r=G("bBas");r.hidden=!1,r.disabled=!t||!s,r.textContent=t?s?"Ba\u015Flat":"En az 2 oyuncu gerekli":"Oda sahibi ba\u015Flatacak",t&&R.agli&&(R.sun.ag?.posta?.acik()||0?G("lDur").textContent.startsWith("Davet")&&(G("lDur").textContent="Linki g\xF6nder, arkada\u015Flar\u0131n girince burada g\xF6r\xFCn\xFCr."):G("lDur").textContent="Davet sunucular\u0131na ba\u011Flan\u0131l\u0131yor")}G("lobi").addEventListener("click",n=>{let t=n.target.closest("button");if(!(!t||t.disabled)){if(R.ses.cal("tikla",{duz:1}),t.dataset.tk)R.gonder({t:"tk",tk:t.dataset.tk});else if(t.dataset.at)R.gonder({t:"at",kisi:+t.dataset.at});else if(t.dataset.h)Cp({harita:t.dataset.h});else if(t.dataset.v!==void 0){let e=t.parentNode.dataset.a;Cp({[e]:e==="mod"?t.dataset.v:+t.dataset.v})}}});function Cp(n){R.sun&&(R.gonder({t:"ayar",a:n}),Cn.s("oda",R.sun.ayar))}async function Ch(){R.ses.ac(),R.girdi.t={},R.kilIst=performance.now();try{let n=Qn.requestPointerLock({unadjustedMovement:!0});R.ayar.tam&&!document.fullscreenElement&&Gp(),n?.catch&&await n.catch(async t=>{if(t.name==="NotSupportedError")await Qn.requestPointerLock();else throw t})}catch{G("dA").textContent="Bir saniye bekleyip tekrar t\u0131kla."}}document.addEventListener("fullscreenchange",()=>{As(!0),document.fullscreenElement&&!R.kilitli&&performance.now()-(R.kilIst||-1e9)<6e3&&setTimeout(()=>{if(!R.kilitli&&R.ek==="hud"&&!R.ist?.bitG())try{Qn.requestPointerLock()?.catch?.(()=>{})}catch{}},80)});R.durakla=n=>Ih(n);async function Gp(){try{await document.documentElement.requestFullscreen({navigationUI:"hide"}),navigator.keyboard?.lock?.(["KeyW","KeyA","KeyS","KeyD","KeyQ","KeyE","KeyR","KeyT","KeyN","ControlLeft","Tab"]).catch(()=>{})}catch{}}function Ih(n,t){R.ek!=="hud"||R.ist?.bitG()&&n||(G("dura").hidden=!n,n&&(G("dB").textContent=t?"Haz\u0131r m\u0131s\u0131n?":"Oyun s\xFCr\xFCyor",G("dA").textContent=t?"Fare oyunun i\xE7ine al\u0131nacak. \xC7\u0131kmak i\xE7in Esc.":"Ma\xE7 arkada devam ediyor.",G("bDev").textContent=t?"Oyuna gir":"Oyuna d\xF6n",G("dSah").hidden=!R.sun,G("bLink2").hidden=!R.agli,G("bTkm").hidden=R.ist?.dm,setTimeout(()=>G("bDev").focus({preventScroll:!0}),0)))}document.addEventListener("pointerlockchange",()=>{R.kilitli=document.pointerLockElement===Qn,R.girdi.t={},R.girdi.fare0=R.girdi.fare2=!1,R.kilitli?(G("dura").hidden=!0,G("ayar").hidden=G("tus").hidden=!0):R.ist&&R.ek==="hud"&&!R.yaziyor&&Ih(!0)});G("bDev").onclick=()=>{if(window.BASKIN_TEST){R.kilitli=!0,G("dura").hidden=!0,R.ses.ac();return}Ch()};Qn.addEventListener("mousedown",()=>{R.ist&&!R.kilitli&&R.ek==="hud"&&!R.ist.bitG()&&G("dura").hidden&&Ch()});G("bTam").onclick=()=>{R.ayar.tam=!R.ayar.tam,In(),document.fullscreenElement?document.exitFullscreen().catch(()=>{}):R.ayar.tam&&Gp()};G("bTkm").onclick=()=>{let n=R.ist?.bk();n&&R.gonder({t:"tk",tk:n.tk==="A"?"S":"A"}),Ch()};G("bLob2").onclick=G("bLob").onclick=()=>R.gonder({t:"lobiye"});G("bYen").onclick=()=>{R.skorGoster(!1),R.ist.bitN=null,R.sun?.yenidenBasla(),Ch()};var Iv=new Set(["KeyW","KeyA","KeyS","KeyD","Space","Tab","KeyC","ShiftLeft","ControlLeft","KeyE","KeyQ","KeyR","KeyG","KeyF","KeyB","KeyY","Digit1","Digit2","Digit3","Digit4","Digit5","Digit6","Digit7","Digit8","Digit9","ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Slash","Quote","Backspace","AltLeft","F1","F3"]);addEventListener("keydown",n=>{if(!(R.yaziyor||!R.ist||R.ek!=="hud")&&R.kilitli&&(Iv.has(n.code)&&n.preventDefault(),!n.repeat)){if(R.girdi.t[n.code]=!0,n.code==="Tab"){R.ist.skorA=!0,R.ist.skor();return}if(n.code==="KeyY"){R.yaziyor=!0,R.girdi.t={};let t=G("sohg");t.hidden=!1,t.value="",t.placeholder="Mesaj yaz, Enter ile g\xF6nder",setTimeout(()=>t.focus(),0);return}R.ist.tus(n.code)}});addEventListener("keyup",n=>{R.girdi.t[n.code]=!1,n.code==="Tab"&&R.ist&&(R.ist.skorA=!1,R.ist.bitG()||R.skorGoster(!1))});G("sohg").addEventListener("keydown",n=>{n.stopPropagation(),(n.key==="Enter"||n.key==="Escape")&&(n.key==="Enter"&&n.target.value.trim()&&R.gonder({t:"sohbet",x:n.target.value}),n.target.hidden=!0,n.target.blur(),setTimeout(()=>{R.yaziyor=!1,R.kilitli||Ih(!0)},0))});G("sohg").addEventListener("blur",n=>{n.target.hidden=!0,setTimeout(()=>{R.yaziyor=!1},0)});addEventListener("mousemove",n=>{if(!R.kilitli||!R.ist)return;let t=n.movementX,e=n.movementY;Math.abs(t)>500||Math.abs(e)>500||R.ist.fare(t,e)});addEventListener("mousedown",n=>{if(!(!R.kilitli||!R.ist)){if(n.preventDefault(),R.ist.mag.acik||!R.ist.canli){R.ist.tikla(n.button);return}n.button===0&&(R.girdi.fare0=!0),n.button===2&&(R.girdi.fare2=!0)}});addEventListener("mouseup",n=>{n.button===0&&(R.girdi.fare0=!1),n.button===2&&(R.girdi.fare2=!1)});addEventListener("wheel",n=>{R.kilitli&&R.ist&&R.ist.teker(n.deltaY)},{passive:!0});addEventListener("contextmenu",n=>n.preventDefault());addEventListener("blur",()=>{R.girdi.t={},R.girdi.fare0=R.girdi.fare2=!1});addEventListener("beforeunload",n=>{R.ist&&!window.BASKIN_TEST&&(n.preventDefault(),n.returnValue="")});addEventListener("pagehide",()=>{try{R.kon?.kapat()}catch{}});var Lu=[["hassas","Fare hassasiyeti",.2,8,.05],["ses","Ses",0,1,.02],["fov","G\xF6r\xFC\u015F a\xE7\u0131s\u0131",75,100,1]];G("ayl").innerHTML=Lu.map(n=>`<label for="r_${n[0]}">${n[1]}</label><input type="range" id="r_${n[0]}" min="${n[2]}" max="${n[3]}" step="${n[4]}"><output id="o_${n[0]}"></output>`).join("");var Pv=["#7dff6a","#54e6ff","#fff35c","#ff6ad5","#ffffff"];G("aNis").innerHTML=Pv.map((n,t)=>`<button data-v="${n}" aria-label="${["Ye\u015Fil","Camg\xF6be\u011Fi","Sar\u0131","Pembe","Beyaz"][t]}"><span style="display:block;width:26px;height:18px;background:${n}"></span></button>`).join("");function In(){let n=R.ayar;for(let[t]of Lu)G("r_"+t).value=n[t],G("o_"+t).textContent=t==="ses"?Math.round(n[t]*100):t==="fov"?n[t]:n[t].toFixed(2);for(let t of G("aKal").children)t.classList.toggle("sec",+t.dataset.v===n.kalite);for(let t of G("aNis").children)t.style.outline=t.dataset.v===n.nisan?"3px solid var(--kum)":"none",t.style.outlineOffset="-3px";G("aIsr").checked=n.isaret,G("aFps").checked=n.hizGoster,G("aTam").checked=n.tam,G("bTam").textContent=n.tam?"Pencerede oyna":"Tam ekran oyna",R.ses.ayarla(n.ses),Cn.s("ayar",n)}for(let[n]of Lu)G("r_"+n).oninput=t=>{R.ayar[n]=+t.target.value,In()};G("aKal").onclick=n=>{let t=n.target.dataset.v;t&&(R.ayar.kalite=+t,Na=1,In(),As(!0))};G("aNis").onclick=n=>{let t=n.target.closest("[data-v]");t&&(R.ayar.nisan=t.dataset.v,R.hud._na=null,In())};G("aIsr").onchange=n=>{R.ayar.isaret=n.target.checked,In()};G("aTam").onchange=n=>{R.ayar.tam=n.target.checked,In()};G("aFps").onchange=n=>{R.ayar.hizGoster=n.target.checked,In()};var Lv=[["W A S D","Hareket"],["Sol t\u0131k","Ate\u015F"],["Sa\u011F t\u0131k","D\xFCrb\xFCn, a\u011F\u0131r b\u0131\xE7ak, hafif at\u0131\u015F"],["Bo\u015Fluk","Z\u0131pla"],[navigator.keyboard?.lock?"C (tam ekranda Ctrl de)":"C","\xC7\xF6mel"],["Shift","Sessiz y\xFCr\xFC"],["R","\u015Earj\xF6r de\u011Fi\u015Ftir"],["B","Sat\u0131n al"],["1 2 3 4 5","Silah, tabanca, b\u0131\xE7ak, el bombas\u0131, bomba"],["Q","\xD6nceki silah"],["E","Bomba kur, \xE7\xF6z, yerden al"],["G","Silah\u0131 b\u0131rak"],["F","Silaha bak"],["Tab","Skor tablosu"],["Y","Sohbet"],["Esc","Men\xFC"]];G("tusl").innerHTML=Lv.map(n=>`<kbd>${n[0]}</kbd><span>${n[1]}</span>`).join("");for(let n of["bAyar","bAyar2","bAyar3"])G(n).onclick=()=>{In(),G("ayar").hidden=!1};for(let n of["bTus","bTus2","bTus3"])G(n).onclick=()=>{G("tus").hidden=!1};G("bAyK").onclick=()=>{G("ayar").hidden=!0};G("bTuK").onclick=()=>{G("tus").hidden=!0};addEventListener("keydown",n=>{n.key==="Escape"&&!R.kilitli&&(G("ayar").hidden=G("tus").hidden=!0)});G("bKur").onclick=()=>{R.ses.ac(),Op(!0)};G("bTek").onclick=()=>{R.ses.ac(),Op(!1)};G("bGir").onclick=G("bDav").onclick=()=>Iu(G("kod").value);G("kod").onkeydown=n=>{n.key==="Enter"&&Iu(G("kod").value)};G("ad").onkeydown=n=>{n.key==="Enter"&&(G("kod").value.length===6?Iu(G("kod").value):Cu()&&G("bKur").focus())};G("bBas").onclick=()=>{R.ses.ac(),R.gonder({t:"basla"})};G("bLink").onclick=G("bLink2").onclick=n=>Cv(n.target);G("bCik").onclick=G("bCik2").onclick=()=>ws("");G("ad").value=Cn.g("ad","");G("bTel").onclick=async()=>{let n=location.href;try{if(navigator.share){await navigator.share({title:"Bask\u0131n",url:n});return}}catch(t){if(t.name==="AbortError")return}try{await navigator.clipboard.writeText(n),G("bTel").textContent="Link kopyaland\u0131"}catch{prompt("Link:",n)}};G("bZor").onclick=()=>Rh("");var Ip=performance.now(),Sr=0,Ru=0,Pp=new z,Lp=new z,zp=new Be;function Vp(n){requestAnimationFrame(Vp);let t=Math.min(.1,Math.max(5e-4,(n-Ip)/1e3));if(Ip=n,Sr+=t,Ru++,Sr>.5){let e=Ru/Sr;R.ist&&(R.ist.fps=e),R.ist&&R.ek==="hud"&&document.visibilityState==="visible"&&!window.BASKIN_TEST&&(e<48?Da+=Sr:Da=Math.max(0,Da-Sr*.4),Da>3&&Na>.55&&(Na=Math.max(.55,Na-.12),Da=0,As())),Sr=Ru=0}if(R.h&&(As(),R.ist&&R.ek==="hud"?R.ist.kare(t):zv(t),fi.info.reset(),fi.clear(),fi.render(R.sahne,R.kam),R.ist&&R.ek==="hud"&&R.ist.canli)){let e=R.ist.elde;fi.clearDepth(),Lp.copy(ue.uKam.value),Pp.copy(ue.uGun.value),ue.uKam.value.set(0,0,0),zp.copy(R.kam.quaternion).invert(),ue.uGun.value.applyQuaternion(zp);let i=ue.uIn.value;ue.uIn.value=0,fi.render(e.sah,e.kam),ue.uIn.value=i,ue.uKam.value.copy(Lp),ue.uGun.value.copy(Pp)}}function zv(n){R.menuT+=n;let t=Np[R.h.m.ad],e=Math.floor(R.menuT/14)%t.length,i=t[e],s=R.menuT%14/14,r=R.kam;r.fov=58,r.aspect=innerWidth/innerHeight,r.updateProjectionMatrix(),r.position.set(i[0]+(s-.5)*.9,i[1]+Math.sin(s*3)*.05,i[2]),r.rotation.set(i[4],i[3]+(s-.5)*.16+(innerWidth>1e3?.2:0),0,"YXZ"),ue.uKam.value.copy(r.position),ue.uGn.value=0,Zl(n)}var Dv=matchMedia("(pointer:coarse)").matches&&!matchMedia("(any-pointer:fine)").matches;In();As(!0);var Dp=location.hash.slice(1).toUpperCase();/^[A-Z0-9]{6}$/.test(Dp)&&(G("kod").value=Dp);Dv&&!window.BASKIN_TEST?Tr("tel"):Rh("");requestAnimationFrame(Vp);addEventListener("hashchange",()=>{let n=location.hash.slice(1).toUpperCase();/^[A-Z0-9]{6}$/.test(n)&&!R.sun&&!R.kon&&R.ek==="menu"&&Rh("")});})();
