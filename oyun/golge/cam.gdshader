shader_type spatial;
// Pencere camı: arkasında derinliği olan karanlık oda, perdeler; öndeki eski cam hafif dalgalı ve tozlu
// UV pencere içindeki yer (0-1, alttan yukarı), COLOR: en/4, boy/4, pencereye özgü iki rastgele sayı (atolye/harita/duzelt.py camlar)
render_mode blend_mix, depth_draw_opaque, cull_back, diffuse_burley, specular_schlick_ggx;
uniform sampler2D benek : hint_default_white, filter_linear_mipmap, repeat_enable;
varying flat vec4 r;
varying float ic; // odanın içi mi: dolaysız güneş oraya düşmez
float rs(float a, float b) { return fract(sin(a * 127.1 + b * 311.7) * 43758.5453); }
vec3 oda(vec3 o, vec3 d, vec2 b, float s) { // pencerenin arkasındaki dikdörtgen oda
	vec3 en = vec3(-.35 - rs(s, 1.) * .9, -.95, 0.); vec3 ust = vec3(b.x + .35 + rs(s, 2.) * .9, b.y + .32, 2.1 + rs(s, 3.) * 1.7);
	vec3 t = mix((en - o) / d, (ust - o) / d, step(vec3(0.), d)); float k = min(min(t.x, t.y), t.z); vec3 p = o + d * k; vec3 duv = mix(vec3(.55, .47, .36), vec3(.36, .44, .42), step(.5, rs(s, 4.))); duv = mix(duv, vec3(.58, .54, .48), rs(s, 5.) * .6); vec3 c;
	if (k == t.y) c = d.y < 0. ? vec3(.20, .12, .07) * (.75 + .25 * step(.06, fract(p.x * 5.5))) : vec3(.55, .53, .49) * (.8 + .2 * step(.12, fract(p.z * 1.8)));
	else {
		c = duv * mix(.62, 1., smoothstep(-.02, .0, p.y - .05)); // alt yarısı lambri
		if (k == t.z) {
			float g = ust.x - en.x; vec2 q = vec2((p.x - en.x) / g, p.y + .95); float m = .22 + rs(s, 6.) * .5;
			if (abs(q.x - m) < .42 / g && q.y < 2.05) c = vec3(.17, .095, .05) * (.8 + .4 * step(.07, abs(fract((q.x - m) * g * 2.4 + .5) - .5))); // kapı
			else { float n = fract(m + .5); vec2 e = abs(vec2((q.x - n) * g, q.y - 1.55)) - vec2(.24, .17); float w = max(e.x, e.y); if (w < 0.) c = w > -.035 ? vec3(.28, .17, .07) : mix(vec3(.10, .15, .17), vec3(.42, .33, .20), rs(s, 7.)); } // çerçeveli resim
		}
	}
	return c * (.10 + .75 / (1. + p.z * p.z * 1.6)) * (k == t.x ? .72 : 1.);
}
void vertex() { r = COLOR; }
void fragment() {
	vec2 b = r.xy * 4.; vec2 u = UV * b; vec3 yuk = normalize((VIEW_MATRIX * vec4(0., 1., 0., 0.)).xyz); vec3 d = vec3(dot(-VIEW, TANGENT), dot(-VIEW, yuk), dot(VIEW, NORMAL)); d.z = max(d.z, .02); float s = r.z * 57. + r.w * 13.;
	vec3 c = oda(vec3(u, 0.), d + vec3(1e-4), b, s) * .34; ic = 1.;
	// perdeler camın 7 cm arkasında: yanlarda toplanmış, tül ya da tam kapalı
	vec2 q = u + d.xy / d.z * .07; float tur = r.z; vec2 en = tur < .42 ? vec2(.17, .17) + vec2(rs(s, 8.), rs(s, 9.)) * .16 : tur < .60 ? vec2(.10 + rs(s, 8.) * .1, .55) : tur < .74 ? vec2(.52) : vec2(0.); en *= b.x;
	float kat = sin(q.x * (46. + rs(s, 11.) * 18.) + sin(q.y * 2.6 + s) * .7) * .5 + .5; float dal = sin(q.y * 3.1 + s) * .012 + (1. - UV.y) * .02; float ke = fwidth(q.x) + .002;
	vec3 pr = rs(s, 10.) < .4 ? vec3(.66, .61, .50) : rs(s, 10.) < .6 ? vec3(.36, .075, .055) : rs(s, 10.) < .8 ? vec3(.50, .32, .10) : vec3(.17, .27, .24);
	if (tur > .74 && tur < .90) { vec3 tul = vec3(.74, .72, .66) * (.62 + .38 * kat); c = mix(c, tul * .40, .50 + .28 * kat); ic = .35; } // boydan boya tül
	float pe = max(1. - smoothstep(en.x - ke, en.x + ke, q.x + dal), smoothstep(b.x - en.y - ke, b.x - en.y + ke, q.x - dal)) * step(.001, en.x); c = mix(c, pr * (.20 + .34 * kat), pe); ic = mix(ic, .12, pe);
	c *= vec3(.80, .86, .84);
	// cam: her göz biraz başka açıda, yüzeyi dalgalı; kenarlarda ve altta toz
	vec2 g = vec2(step(.5, UV.x), step(.62, UV.y)); vec4 n = texture(benek, u * .23 + r.zw); vec4 n2 = texture(benek, u * .9 + r.wz); vec2 eg = (vec2(rs(s + g.x * 3. + g.y * 7., 20.), rs(s + g.x * 3. + g.y * 7., 21.)) - .5) * .035 + (n.rg - .5) * .030;
	NORMAL = normalize(NORMAL + TANGENT * eg.x + yuk * eg.y); vec2 k2 = min(UV, 1. - UV) * b; float toz = clamp(.10 + .75 * exp(-min(min(k2.x, abs(u.x - b.x * .5)), k2.y) * 22.) + (n2.b - .45) * .55, 0., 1.);
	ALBEDO = mix(c, vec3(.42, .37, .29), toz * .13); ROUGHNESS = .045 + toz * .16; SPECULAR = .55; METALLIC = 0.; AO = 1.; AO_LIGHT_AFFECT = 0.;
}
void light() {
	float nl = clamp(dot(NORMAL, LIGHT), 0., 1.); DIFFUSE_LIGHT += LIGHT_COLOR * ATTENUATION * nl / PI * mix(1., .10, ic);
	vec3 h = normalize(LIGHT + VIEW); float a = max(ROUGHNESS * ROUGHNESS, .004); float nh = clamp(dot(NORMAL, h), 0., 1.); float x = nh * nh * (a * a - 1.) + 1.; float f = .045 + .955 * pow(1. - clamp(dot(h, VIEW), 0., 1.), 5.); SPECULAR_LIGHT += LIGHT_COLOR * ATTENUATION * nl * min(a * a / (PI * x * x), 60.) * f * .25;
}
