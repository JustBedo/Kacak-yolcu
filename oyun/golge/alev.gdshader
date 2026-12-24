shader_type spatial;
// Namlu alevi: 4x2 karelik dokudan biri, toplamalı
render_mode blend_add, depth_draw_never, cull_disabled, unshaded, shadows_disabled, fog_disabled;
uniform sampler2D doku : source_color, filter_linear_mipmap;
instance uniform vec4 kare = vec4(0., 0., 1., 0.); // sütun, satır, parlaklık, dönme
uniform float guc = 9.0;
uniform float fov = 0.0; // birinci şahısta silahın görüş açısı
void vertex() {
	UV = (UV + kare.xy) / vec2(4., 2.);
	if (fov > 0.) { float en = PROJECTION_MATRIX[1][1] / PROJECTION_MATRIX[0][0]; float f = sign(PROJECTION_MATRIX[1][1]) / tan(fov * PI / 360.); PROJECTION_MATRIX[0][0] = f / en; PROJECTION_MATRIX[1][1] = f; Z_CLIP_SCALE = .12; }
}
void fragment() { ALBEDO = texture(doku, UV).rgb * guc * kare.z; ALPHA = 1.; }
