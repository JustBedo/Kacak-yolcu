shader_type spatial;
render_mode blend_mix, depth_draw_never, cull_disabled, diffuse_lambert_wrap, specular_disabled, shadows_disabled;
uniform sampler2D doku : source_color, filter_linear_mipmap;
varying float yas; varying vec4 rk;
void vertex() {
	yas = clamp(INSTANCE_CUSTOM.y, 0., 1.); rk = COLOR; float a = INSTANCE_CUSTOM.x; float b = INSTANCE_CUSTOM.z; vec2 p = VERTEX.xy * b; p = vec2(p.x * cos(a) - p.y * sin(a), p.x * sin(a) + p.y * cos(a));
	VERTEX = (inverse(MODELVIEW_MATRIX) * vec4((MODELVIEW_MATRIX * vec4(0., 0., 0., 1.)).xyz + vec3(p, 0.), 1.)).xyz; NORMAL = normalize((inverse(MODELVIEW_MATRIX) * vec4(0., .5, 1., 0.)).xyz);
	float k = float(INSTANCE_ID % 16); UV = (UV + vec2(mod(k, 4.), floor(k / 4.))) / 4.;
}
void fragment() { vec4 t = texture(doku, UV); ALBEDO = rk.rgb * t.rgb * 1.5; ROUGHNESS = 1.; ALPHA = t.a * rk.a * (1. - smoothstep(.8, 1., yas)); }
