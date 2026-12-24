shader_type spatial;
// Durgun havuz suyu: küçük dalgalar, derinliğe göre koyulaşan renk, kenarda köpüksüz geçiş
render_mode blend_mix, depth_draw_opaque, cull_back, diffuse_burley, specular_schlick_ggx;
uniform sampler2D benek : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform sampler2D ekran : hint_screen_texture, repeat_disable, filter_linear_mipmap;
uniform sampler2D derin : hint_depth_texture, repeat_disable, filter_nearest;
uniform vec3 sig : source_color = vec3(.30, .47, .44);
uniform vec3 koyu : source_color = vec3(.035, .13, .14);
uniform float dalga = .045;
varying vec3 wp;
void vertex() { wp = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz; }
float h(vec2 p) { return texture(benek, p * .9 + TIME * vec2(.021, .013)).r + texture(benek, p * 1.7 - TIME * vec2(.017, .029)).g * .6; }
void fragment() {
	vec2 p = wp.xz; float e = .012; float a = h(p); vec3 n = normalize(vec3((a - h(p + vec2(e, 0.))) * dalga / e * .35, 1., (a - h(p + vec2(0., e))) * dalga / e * .35)); NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.)).xyz);
	vec2 s = SCREEN_UV + (n.xz) * .035; float d = texture(derin, s).r; vec4 q = INV_PROJECTION_MATRIX * vec4(s * 2. - 1., d, 1.); float z = -q.z / q.w + VERTEX.z; if (z < 0.) { s = SCREEN_UV; d = texture(derin, s).r; q = INV_PROJECTION_MATRIX * vec4(s * 2. - 1., d, 1.); z = -q.z / q.w + VERTEX.z; }
	float k = 1. - exp(-max(z, 0.) * 1.9); vec3 dip = textureLod(ekran, s, 0.).rgb; EMISSION = dip * mix(vec3(.86, .96, .95), vec3(.10, .30, .31), k) * (1. - k * .55); ALBEDO = mix(sig, koyu, k) * k * .5; ROUGHNESS = .045; SPECULAR = .5; METALLIC = 0.;
}
