shader_type spatial;
// Güvercin sürüsü: tek örgü, poz örnek verisinden gelir. UV2.x = parça no + ağırlık
// INSTANCE_CUSTOM: x kanat açısı, y kanat açıklığı (0 kapalı, 1 açık), z başın eğimi, w kanat ucunun ek açısı. COLOR: renk çarpanı, a = adım
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
uniform sampler2D renk : source_color, filter_linear_mipmap_anisotropic;
uniform sampler2D orm : filter_linear_mipmap;
uniform sampler2D nor : hint_normal, filter_linear_mipmap;
const vec3 BOYUN = vec3(0.0, 0.1376, -0.0516);
const vec3 OMUZ = vec3(0.020, 0.131, -0.036);
const vec3 KALCA = vec3(0.0, 0.0845, 0.004);
varying vec3 ton;
varying float gol;
vec2 don(vec2 p, float a) { float c = cos(a), s = sin(a); return vec2(c * p.x - s * p.y, s * p.x + c * p.y); }
void vertex() {
	float par = floor(UV2.x + 0.001), w = UV2.x - par, kan = clamp(INSTANCE_CUSTOM.y, 0.0, 1.0); ton = COLOR.rgb; gol = 1.0;
	if (par < 0.5) { // baş ve boyun: boynun dibinden uca doğru artan eğim
		float k = max(w, UV2.y); k = k * k * (3.0 - 2.0 * k); float a = INSTANCE_CUSTOM.z * k; vec3 q = VERTEX - BOYUN; q.yz = don(q.yz, -a); VERTEX = mix(VERTEX, q + BOYUN, step(0.0001, k)); NORMAL.yz = don(NORMAL.yz, -a); TANGENT.yz = don(TANGENT.yz, -a);
	} else if (par < 1.5) { if (kan > 0.35) VERTEX = KALCA; } // kapalı kanat uçarken gövdenin içine saklanır
	else if (par < 2.5) {
		if (kan <= 0.35) VERTEX = KALCA;
		else {
			float y = sign(VERTEX.x), t = w, ac = INSTANCE_CUSTOM.x + INSTANCE_CUSTOM.w * smoothstep(0.30, 1.0, t); vec3 o = vec3(OMUZ.x * y, OMUZ.yz), q = VERTEX - o; q.x *= mix(0.45, 1.0, kan); q.z += (1.0 - kan) * abs(q.x) * 0.9; // yarı açıkken geriye toplanır
			q.xy = don(q.xy, ac * y); NORMAL.xy = don(NORMAL.xy, ac * y); TANGENT.xy = don(TANGENT.xy, ac * y); VERTEX = q + o; gol = 0.92;
		}
	} else if (par < 3.5) VERTEX.x *= 1.0 + 1.5 * kan * w; // kuyruk yelpazesi
	else { vec3 k = vec3(VERTEX.x, KALCA.yz), q = VERTEX - k; float a = COLOR.a * sign(VERTEX.x) * w; q.yz = don(q.yz, a); q.y += abs(a) * 0.010 * step(a, 0.0); q = mix(q, vec3(0.0, q.y * 0.25, 0.045 * w), kan); VERTEX = q + k; }
}
void fragment() {
	vec4 r = texture(renk, UV); vec3 o = texture(orm, UV).rgb; NORMAL_MAP = texture(nor, UV).rgb; float f = 1.0 - clamp(dot(normalize(NORMAL), normalize(VIEW)), 0.0, 1.0);
	vec3 yanar = mix(vec3(0.030, 0.150, 0.085), vec3(0.150, 0.040, 0.140), smoothstep(0.15, 0.75, f)); // boyundaki yeşil-mor yansıma
	ALBEDO = mix(r.rgb * ton, r.rgb * 0.5 * ton + yanar * min(ton.g, 1.0), r.a * 0.85); AO = o.r * gol; ROUGHNESS = o.g; METALLIC = 0.0; SPECULAR = 0.35 + 0.3 * r.a; BACKLIGHT = vec3(0.05);
}
