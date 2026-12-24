shader_type spatial;
// Sis bulutu: 3B dokudaki hacmin içinden ışın yürütülür. Doku: R hücreye varış maliyeti, G güneşin ne kadar geçtiği, B gökyüzü ışığı (kod/sis.gd)
render_mode unshaded, blend_premul_alpha, cull_front, depth_test_disabled, depth_draw_never, shadows_disabled, fog_disabled;
uniform sampler3D hacim : filter_linear, repeat_disable;
uniform sampler3D gur : filter_linear, repeat_enable;
uniform sampler2D derinlik : hint_depth_texture, filter_nearest, repeat_disable;
uniform vec3 kok; uniform vec3 boy; // ızgaranın köşesi ve boyu (m)
uniform vec3 ka; uniform vec3 kb; // dolan yerin kutusu
uniform float cephe = 0.; // bu maliyete kadar dolmuş
uniform float sol = 1.; // 1 tam, 0 dağılmış
uniform float saat = 0.;
uniform float kenar = 30.;
uniform vec3 gunes = vec3(.5, .6, .5);
uniform vec3 gunes_renk = vec3(1.62, 1.46, 1.24);
uniform vec3 gok_renk = vec3(.50, .57, .68);
uniform vec3 renk = vec3(.66, .665, .66);
uniform float iri = .135; // iri kabarıkların sıklığı
uniform float ince = .40;
uniform float ic = 1.75; uniform float oy = 1.30; // içe doğru sıklaşma, gürültünün oyduğu
uniform vec4 tun_a[16]; uniform vec4 tun_b[16]; uniform int tun_say = 0; // mermi delikleri: a.xyz r, b.xyz güç
uniform vec4 kure[4]; uniform vec4 kure_guc = vec4(0.); // el bombasının açtığı boşluk
uniform float adim = 1.; // kalite: 1 yüksek, 1.6 düşük
varying vec3 dunya;
void vertex() { dunya = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz; }
void fragment() {
	vec3 o = CAMERA_POSITION_WORLD; vec3 d = normalize(dunya - o); vec3 id = 1. / (d + vec3(1e-6)); vec3 A = (ka - o) * id; vec3 B = (kb - o) * id; vec3 mn = min(A, B); vec3 mx = max(A, B);
	float t0 = max(max(mn.x, mn.y), max(mn.z, .02)); float t1 = min(mx.x, min(mx.y, mx.z)); float z = texture(derinlik, SCREEN_UV).r; vec4 u = INV_PROJECTION_MATRIX * vec4(SCREEN_UV * 2. - 1., z, 1.); t1 = min(t1, length(u.xyz / u.w));
	if (t1 <= t0) { discard; }
	float ji = fract(52.9829189 * fract(dot(FRAGCOORD.xy, vec2(.06711056, .00583715))) + floor(saat * 60.) * .6180340); float t = t0; float T = 1.; vec3 S = vec3(0.); float hiz = .085 * adim * (1. + t0 * .035); t += ji * hiz;
	float mu = dot(d, gunes); float faz = .80 + .60 * pow(max(mu, 0.), 5.) + .14 * mu * mu; vec3 akis = vec3(saat * .050, -saat * .075, saat * .030); float dag = (1. - sol) * 1.45;
	for (int i = 0; i < 110; i++) {
		if (t >= t1 || T < .012) { break; }
		vec3 p = o + d * t; vec3 pk = p - kok + .07 * sin(p.yzx * 6.1); vec3 v = texture(hacim, pk / boy).rgb; float m = v.r * 255.; float e = clamp((cephe - m) / kenar, 0., 1.);
		if (e <= 0.) { t += clamp((m - cephe) / 40. * .22, hiz, .45); continue; }
		vec3 y = p + .14 * sin(p.zxy * 1.25 + saat * vec3(.42, .35, .47)) + akis; float n1 = texture(gur, y * iri).r; float n2 = texture(gur, y * ince + .37).r; float n = n1 * .70 + n2 * .30;
		float puruz = .52 + .96 * n2;
		for (int k = 0; k < tun_say; k++) {
			vec3 a = tun_a[k].xyz; vec3 b = tun_b[k].xyz - a; float s = tun_b[k].w; vec3 q = p - a; float w = clamp(dot(q, b) / max(dot(b, b), 1e-4), 0., 1.); float r = length(q - b * w) / (tun_a[k].w * (.45 + .55 * s)); e *= 1. - s * (1. - smoothstep(.62, 1.15, r * puruz));
		}
		for (int k = 0; k < 4; k++) { float s = kure_guc[k]; if (s > 0.) { float r = length(p - kure[k].xyz) / (kure[k].w * (.45 + .55 * s)); e *= 1. - s * (1. - smoothstep(.62, 1.15, r * puruz)); } }
		float h = e * ic - n * oy - dag; float g = smoothstep(0., .46, h) * clamp((t1 - t) * 5. + .15, 0., 1.);
		if (g > .004) {
			vec3 ps = gunes * .30; float es = clamp((cephe - texture(hacim, (pk + ps) / boy).r * 255.) / kenar, 0., 1.); float ns = texture(gur, (y + ps) * iri).r * .70 + texture(gur, (y + ps) * ince + .37).r * .30; float hs = es * ic - ns * oy - dag;
			float oz = clamp(.34 + (h - hs) * 1.45, .06, 1.25) * mix(.40, 1., exp(-1.8 * max(hs, 0.))); float cukur = clamp(.42 + h * 1.1, .42, 1.); // güneşe dönük kabarık açık, arkası gölge; girintiler koyu kalır
			vec3 c = renk * (gunes_renk * v.g * faz * oz + gok_renk * (.30 + .70 * v.b) * cukur);
			float a = 1. - exp(-6.5 * g * hiz); S += T * a * c; T *= 1. - a;
		}
		t += hiz * (1. + (1. - g) * .4);
	}
	float al = 1. - T;
	if (al > .985) { S /= al; al = 1.; }
	ALBEDO = S; ALPHA = al;
}
