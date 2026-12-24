shader_type spatial;
// Alev dilleri (yangın, molotofun yanan bezi, çakmak): düşey eksende kameraya dönen kareler, 3B gürültüyle yukarı akar.
// INSTANCE_CUSTOM: x evre, y doğduğu an, z söndüğü an, w yatıklık
render_mode blend_premul_alpha, depth_draw_never, cull_disabled, unshaded, shadows_disabled, fog_disabled;
uniform sampler3D gur : filter_linear_mipmap, repeat_enable;
uniform sampler2D derinlik : hint_depth_texture, filter_nearest;
uniform float guc = 7.0;
uniform float kapa = .72; // arkasını ne kadar kapatır
uniform float saat = 0.0; // yangının yaşı (sn)
uniform float hiz = 1.0; // küçük alev daha hızlı oynar
uniform float yumusak = .35;
uniform vec3 ruzgar = vec3(0.); // alevin tepesinin kaydığı yön (m)
uniform float fov = 0.0;
varying float evre; varying float can; varying float oran;
void vertex() {
	evre = INSTANCE_CUSTOM.x; float b = smoothstep(INSTANCE_CUSTOM.y, INSTANCE_CUSTOM.y + .45, saat) * (1. - smoothstep(INSTANCE_CUSTOM.z - .7, INSTANCE_CUSTOM.z, saat)); can = b;
	vec3 o = MODEL_MATRIX[3].xyz; float en = length(MODEL_MATRIX[0].xyz); float boy = length(MODEL_MATRIX[1].xyz) * (.25 + .75 * b) * (.86 + .14 * sin(saat * 7.3 * hiz + evre * 40.)); oran = en / max(boy, .001);
	vec3 u = normalize((VIEW_MATRIX * vec4(0., 1., 0., 0.)).xyz); vec3 m = (VIEW_MATRIX * vec4(o, 1.)).xyz; vec3 r = normalize(cross(u, -normalize(m))); float y = UV.y; UV.y = 1. - y; y = UV.y;
	vec3 k = (VIEW_MATRIX * vec4(ruzgar, 0.)).xyz; vec3 p = m + r * ((UV.x - .5) * en * (.35 + .65 * b) + INSTANCE_CUSTOM.w * y * y * boy) + u * boy * y + k * y * y;
	VERTEX = (inverse(MODELVIEW_MATRIX) * vec4(p, 1.)).xyz;
	if (b <= 0.) { VERTEX = vec3(0.); }
	if (fov > 0.) { float e = PROJECTION_MATRIX[1][1] / PROJECTION_MATRIX[0][0]; float f = sign(PROJECTION_MATRIX[1][1]) / tan(fov * PI / 360.); PROJECTION_MATRIX[0][0] = f / e; PROJECTION_MATRIX[1][1] = f; Z_CLIP_SCALE = .12; }
}
void fragment() {
	float t = saat * hiz; float y = UV.y; vec2 q = vec2((UV.x - .5) * oran, y);
	float n1 = texture(gur, vec3(q.x * .42 + evre * 3.7, q.y * .36 - t * .62, t * .13 + evre)).r - .5; float n2 = texture(gur, vec3(q.x * .95 + evre * 5.1, q.y * .62 - t * 1.05, t * .21 + evre * 2.)).g - .5;
	float x = (UV.x - .5) * 2. + (n1 * 1.05 + n2 * .35) * min(1., y * 1.7);
	float en = mix(.80, .16, pow(y, .75)); float s = 1. - smoothstep(0., 1., abs(x) / en); // ortada 1, kenarda 0
	float k = s * 1.30 * smoothstep(0., .10, y + .03) - y * 1.02 + n2 * .75 * (.25 + y) + n1 * .55 * y + .10;
	float a = smoothstep(.04, .34, k) * smoothstep(1., .86, y) * smoothstep(1., .80, abs(UV.x - .5) * 2.); float isi = clamp(k * 1.05 + .06, 0., 1.);
	float f = 1.;
	if (fov <= 0.) { float d = texture(derinlik, SCREEN_UV).r; vec4 u = INV_PROJECTION_MATRIX * vec4(SCREEN_UV * 2. - 1., d, 1.); f = clamp((VERTEX.z - u.z / u.w) / yumusak, 0., 1.) * clamp((-VERTEX.z - .15) / .5, 0., 1.); }
	vec3 c = vec3(.12 + .88 * pow(isi, .9), .010 + .40 * pow(isi, 2.1), .001 + .045 * pow(isi, 4.)); a *= f * can; ALBEDO = c * guc * a; ALPHA = a * kapa;
}
