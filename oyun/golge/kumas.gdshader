shader_type spatial;
// Kumaş: güneşlik, bez, kilim. Işığı arkadan geçirir, hafif dalgalanır, solmuş ve tozlu
render_mode blend_mix, depth_draw_opaque, cull_back, diffuse_burley, specular_schlick_ggx;
uniform sampler2D desen : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D nor : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D benek : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform bool desenli = false;
uniform vec3 a = vec3(.6);
uniform vec3 b = vec3(.6);
uniform float serit = 0.0;
uniform float gecir = .5;
uniform float ruzgar = 0.0;
uniform vec3 gunes = vec3(0., 1., 0.); // güneşe giden yön (dünya)
varying vec3 wp;
void vertex() {
	wp = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz; float t = TIME; vec3 y = vec3(wp.x, wp.z, wp.y);
	float w = sin(t * 1.15 + wp.x * 1.3 + wp.z * .9) * .6 + sin(t * 2.3 + wp.z * 2.1 - wp.y * 1.7) * .3 + sin(t * 3.9 + wp.x * 3.7 + wp.y * 2.9) * .14; VERTEX += vec3(.35, .8, .35) * w * .022 * ruzgar;
}
void fragment() {
	vec4 g = texture(benek, wp.xz * .21 + wp.y * .17); vec3 c;
	if (desenli) { vec4 d = texture(desen, UV + vec2(0., 1.)); c = d.rgb; ALPHA = d.a; ALPHA_SCISSOR_THRESHOLD = .5; NORMAL_MAP = texture(nor, UV * vec2(5., 9.)).xyz; }
	else { c = a; if (serit > 0.) { float s = abs(fract(UV.x / serit * .5) - .5) * 2.; float e = fwidth(UV.x / serit) + .001; c = mix(a, b, smoothstep(.5 - e, .5 + e, s)); } NORMAL_MAP = texture(nor, UV * 3.3).xyz; }
	c = mix(c, vec3(dot(c, vec3(.33))) * vec3(1.08, 1., .88), .10 + .18 * g.g); c *= .82 + .36 * g.r; c *= mix(vec3(1.), vec3(.62, .55, .47), smoothstep(.55, .9, g.b) * .5);
	ALBEDO = c; ROUGHNESS = .96; SPECULAR = .18; NORMAL_MAP_DEPTH = .7; BACKLIGHT = c * gecir;
	LIGHT_VERTEX += (VIEW_MATRIX * vec4(gunes, 0.)).xyz * .22; // ince bez kendi gölgesini üstüne düşürmez, yoksa çizgi çizgi olur
}
