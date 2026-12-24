shader_type spatial;
// Hızı yönünde uzayan parlak kıvılcım
render_mode blend_add, depth_draw_never, cull_disabled, unshaded, shadows_disabled, fog_disabled;
uniform sampler2D doku : source_color, filter_linear_mipmap;
uniform float uzama = .018;
varying float yas; varying vec4 rk;
void vertex() {
	yas = clamp(INSTANCE_CUSTOM.y, 0., 1.); rk = COLOR; float b = INSTANCE_CUSTOM.z; vec3 h = MODEL_MATRIX[1].xyz; vec3 c = (MODELVIEW_MATRIX * vec4(0., 0., 0., 1.)).xyz; vec3 y = (VIEW_MATRIX * vec4(h, 0.)).xyz; float L = length(y); y = L > .0001 ? y / L : vec3(0., 1., 0.);
	vec3 x = normalize(cross(y, normalize(c))); vec3 q = c + x * VERTEX.x * b + y * VERTEX.y * (b + uzama * 1.); VERTEX = (inverse(MODELVIEW_MATRIX) * vec4(q, 1.)).xyz;
}
void fragment() { float t = texture(doku, UV).r; ALBEDO = rk.rgb * t * pow(max(0., 1. - yas), 1.5) * rk.a; ALPHA = 1.; }
