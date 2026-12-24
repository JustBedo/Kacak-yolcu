shader_type spatial;
// Işık alan duman topu: kareden (8x4) biri seçilir, kameraya döner, yaşla büyür ve söner
render_mode blend_mix, depth_draw_never, cull_disabled, diffuse_lambert_wrap, specular_disabled, shadows_disabled, fog_disabled;
uniform sampler2D doku : source_color, filter_linear_mipmap;
uniform sampler2D nor : hint_normal, filter_linear_mipmap;
uniform sampler2D derinlik : hint_depth_texture, filter_nearest;
uniform float buyume = 2.2;
uniform float yumusak = .35;
varying float yas; varying vec4 rk; varying vec2 dn;
void vertex() {
	yas = clamp(INSTANCE_CUSTOM.y, 0., 1.); rk = COLOR; float a = INSTANCE_CUSTOM.x; dn = vec2(cos(a), sin(a)); float b = INSTANCE_CUSTOM.z * mix(1., buyume, 1. - pow(1. - yas, 2.5));
	vec2 p = VERTEX.xy * b; p = vec2(p.x * dn.x - p.y * dn.y, p.x * dn.y + p.y * dn.x); VERTEX = (inverse(MODELVIEW_MATRIX) * vec4((MODELVIEW_MATRIX * vec4(0., 0., 0., 1.)).xyz + vec3(p, 0.), 1.)).xyz; NORMAL = normalize((inverse(MODELVIEW_MATRIX) * vec4(0., 0., 1., 0.)).xyz);
	float k = float(INSTANCE_ID % 32); UV = (UV + vec2(mod(k, 8.), floor(k / 8.))) / vec2(8., 4.);
}
void fragment() {
	vec4 t = texture(doku, UV); vec3 n = texture(nor, UV).xyz * 2. - 1.; n.z = sqrt(max(0., 1. - dot(n.xy, n.xy))); n.xy = vec2(n.x * dn.x - n.y * dn.y, n.x * dn.y + n.y * dn.x);
	float d = texture(derinlik, SCREEN_UV).r; vec4 u = INV_PROJECTION_MATRIX * vec4(SCREEN_UV * 2. - 1., d, 1.); float f = clamp((VERTEX.z - u.z / u.w) / yumusak, 0., 1.);
	float yak = clamp((-VERTEX.z - .12) / .35, 0., 1.); float s = smoothstep(0., .06, yas) * pow(max(0., 1. - yas), 1.4); float al = smoothstep(yas * .35, 1., t.a + .25 * (1. - yas));
	ALBEDO = rk.rgb * t.rgb; NORMAL = normalize(n); ROUGHNESS = 1.; ALPHA = clamp(t.a * al * rk.a * s * f * yak, 0., 1.);
}
