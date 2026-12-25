shader_type spatial;
// Harita yüzeyi: gerçek boyuna göre döşenen doku, geniş ölçekli renk değişimi, dipte ve kuytuda kir, yağmur izi, blok başına ton
render_mode blend_mix, depth_draw_opaque, cull_disabled, diffuse_burley, specular_schlick_ggx; // iki yüzü de çizilir: taşların arasındaki aralıktan arkadaki gök değil, taşın karanlık içi görünür
uniform sampler2D renk : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D nor : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D orm : hint_default_white, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D benek : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform float boy = 2.0;
uniform vec3 ton = vec3(1.0);
uniform float doy = 1.0;
uniform float iri = .15;
uniform float metal = 0.0;
uniform float puruz = 1.0;
uniform float ngu = 1.0;
uniform float kirguc = 1.0;
uniform vec3 kirton = vec3(.47, .40, .33);
uniform float ic = .10; // arka yüzün (içi boş gövdenin iç yanı) parlaklığı
varying vec3 wp; varying vec3 wn;
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz; wn = normalize(MODEL_NORMAL_MATRIX * NORMAL); }
void fragment() {
	vec2 u = UV / boy; vec3 a = texture(renk, u).rgb; vec3 o = texture(orm, u).rgb; vec3 w = abs(wn); bool dik = w.y < .6; vec2 q = !dik ? wp.xz : (w.x > w.z ? wp.zy : wp.xy);
	vec4 g1 = texture(benek, q * .13); vec4 g2 = texture(benek, q * .029 + .37); vec4 g3 = texture(benek, q * vec2(.55, .045) + .11);
	a = mix(vec3(dot(a, vec3(.2126, .7152, .0722))), a, doy) * ton;
	a *= 1. + iri * ((g1.r - .5) * 1.6 + (g2.g - .5) * 2.2); a *= mix(vec3(1.03, 1., .955), vec3(.975, 1., 1.035), g2.b); a *= mix(vec3(.76, .74, .72), vec3(1.20, 1.19, 1.17), COLOR.b);
	float iz = dik ? smoothstep(.56, .86, g3.r) * .35 : 0.; float k = clamp(COLOR.r * 1.15 + iz * (.4 + COLOR.r) + (g1.a - .5) * .5 * smoothstep(.02, .3, COLOR.r) + (1. - o.r) * .25, 0., 1.) * kirguc; k = smoothstep(.10, .95, k);
	a = mix(a, a * kirton, k); ALBEDO = clamp(a, 0., .92); ROUGHNESS = clamp(o.g * puruz + k * .08, .04, 1.); METALLIC = metal * (1. - k * .6); SPECULAR = mix(.42, .20, smoothstep(.55, .92, ROUGHNESS)); AO = o.r; AO_LIGHT_AFFECT = .25; NORMAL_MAP = texture(nor, u).xyz; NORMAL_MAP_DEPTH = ngu;
	if (!FRONT_FACING) { ALBEDO *= ic; SPECULAR = .1; ROUGHNESS = 1.; }
}
