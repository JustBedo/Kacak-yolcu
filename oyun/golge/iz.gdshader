shader_type spatial;
// Mermi izi: iki uç arasında kameraya dönen ince ışık çizgisi. MODEL: yer = baş, x ekseni = uzunluk yönü
render_mode blend_add, depth_draw_never, cull_disabled, unshaded, shadows_disabled, fog_disabled, world_vertex_coords;
instance uniform vec4 renk : source_color = vec4(1., .75, .4, 1.);
uniform float en = .012;
varying vec2 k;
void vertex() {
	vec3 a = MODEL_MATRIX[3].xyz, d = MODEL_MATRIX[0].xyz; k = VERTEX.xy; float s = UV.x; vec3 p = a + d * s; vec3 g = p - CAMERA_POSITION_WORLD; vec3 n = normalize(cross(d, g)); float w = max(en, length(g) * .0011); VERTEX = p + n * (UV.y - .5) * 2. * w; k = UV;
}
void fragment() { float y = max(0., 1. - abs(k.y - .5) * 2.); float u = smoothstep(0., .7, k.x) * (1. - smoothstep(.93, 1., k.x)); ALBEDO = renk.rgb * renk.a * u * (pow(y, 3.) * 5. + pow(y, .8) * .5); ALPHA = 1.; }
