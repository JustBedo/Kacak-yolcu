shader_type spatial;
// Yaprak kartları: çınar, sarmaşık, begonvil, ot. Işığı arkadan geçirir, rüzgarda oynar
// COLOR: r açıklık (taç içi loşluk), g rüzgar payı, b renk tonu
render_mode cull_disabled, depth_draw_opaque, diffuse_burley, specular_schlick_ggx, ambient_light_disabled;
uniform sampler2D renk : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D nor : hint_normal, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float ruzgar = 1.0;
varying vec3 wp; varying vec3 cevre; // cevre: pişmiş ışık (köşe başına)
void vertex() {
	cevre = CUSTOM0.rgb * CUSTOM0.rgb * 2.; wp = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz; float t = TIME; float a = sin(t * .8 + wp.x * .35 + wp.z * .27) * .6 + sin(t * 1.7 + wp.z * .8 - wp.x * .4) * .3; float b = sin(t * 5.3 + wp.x * 6.1 + wp.y * 4.7) + sin(t * 7.1 + wp.z * 5.3 - wp.y * 3.1); float g = .55 + .45 * sin(t * .23 + wp.x * .06);
	VERTEX += (vec3(.055, .012, .035) * a + vec3(.008, .012, .008) * b) * COLOR.g * g * ruzgar;
}
void fragment() {
	vec4 d = texture(renk, UV); float m = textureQueryLod(renk, UV).y; float k = d.a * (1. + max(0., m - 1.) * .22);
	if (!IN_SHADOW_PASS) k *= smoothstep(.10, .34, abs(dot(normalize(cross(dFdx(VERTEX), dFdy(VERTEX))), VIEW))); // yandan görünen kart çizgi çizgi durur: silinir, yerini öbür kartlar doldurur
	ALPHA = clamp((k - .5) / max(fwidth(k), .0001) + .5, 0., 1.); ALPHA_SCISSOR_THRESHOLD = .5;
	vec3 c = d.rgb * mix(.90, 1.55, COLOR.b); c = mix(c, c * vec3(1.25, 1.02, .70), smoothstep(.75, 1., COLOR.b) * .5); c = mix(c, dot(c, vec3(.4, .5, .1)) * vec3(2.1, 1.35, .55), smoothstep(.06, .03, COLOR.b)); // düşmüş yaprak kahverengi
	float ys = smoothstep(.0, .05, c.g - max(c.r, c.b)); c = mix(c, mix(vec3(dot(c, vec3(.25, .62, .13))), c, .66) * vec3(1.07, .97, .90), ys); // yeşiller tozlu, zeytine çalar
	ALBEDO = c * mix(.55, 1., COLOR.r); NORMAL_MAP = texture(nor, UV).xyz; NORMAL_MAP_DEPTH = .8; ROUGHNESS = .58; SPECULAR = .28 * COLOR.r; BACKLIGHT = c * vec3(1.25, 1.35, .75) * mix(.85, .70, ys) * COLOR.r; EMISSION = ALBEDO * cevre * mix(.6, 1., COLOR.r) * 1.7;
	if (!FRONT_FACING) NORMAL = -NORMAL; // taç normali iki yüzde de aynı kalsın
}
