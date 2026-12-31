shader_type spatial;
// Tüy: gövdenin üstünde 16 ince katman; her katmanda kılların o yükseklikteki kesiti kalır
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "kedi_post.gdshaderinc"
varying vec4 yer;
varying vec3 tara;
void vertex() { yer = CUSTOM0; tara = TANGENT.xyz; }
void fragment() {
	vec3 t = normalize(tara), p = yer.xyz; float h = yer.w; vec3 y1 = normalize(cross(t, vec3(0.31, 0.83, 0.42))), y2 = cross(t, y1);
	float ol = 460.0; vec3 q = vec3(dot(p, y1), dot(p, y2), dot(p, t) * 0.45) * ol; vec3 i = floor(q), f = fract(q) - 0.5; float a = kar1(i + 311.0), b = kar1(i + 97.0); vec2 k = f.xy - (vec2(a, b) - 0.5) * 0.45;
	float px = length(fwidth(q.xy)); float bo = mix(0.45, 1.0, kar1(i + 13.0)), kal = 0.62 * (1.0 - h / bo * 0.80); float dol = mix(kal - length(k) * 0.9 - step(bo, h), 0.52 - h, smoothstep(0.8, 2.0, px)); // uzaktan tek tek kıllar yerine dolu post
	float c; vec3 r = post(p, UV2.x, t, c); if (dol < 0.0 || c > 0.5) discard;
	ALBEDO = r * mix(mix(0.52, 1.14, h), 0.90, smoothstep(0.8, 2.0, px)) * mix(0.90, 1.10, a); ROUGHNESS = 0.78; SPECULAR = 0.25; BACKLIGHT = r * 0.16 * h; if (!FRONT_FACING) NORMAL = -NORMAL;
}
