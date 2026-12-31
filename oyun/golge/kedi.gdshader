shader_type spatial;
// Kedinin derisi. Uzakta tüy katmanları çizilmez, deri tüyün yarısı kadar şişer
render_mode diffuse_burley, specular_schlick_ggx;
#include "kedi_post.gdshaderinc"
varying vec3 yer;
varying vec3 tara;
varying float uz;
void vertex() { yer = CUSTOM0.xyz; tara = TANGENT.xyz; uz = smoothstep(7.0, 10.0, length((MODELVIEW_MATRIX * vec4(VERTEX, 1.0)).xyz)); VERTEX += NORMAL * UV2.y * 0.02 * mix(0.12, 0.62, uz); }
void fragment() { float c; vec3 r = post(yer, UV2.x, normalize(TANGENT * 0.0 + tara), c); ALBEDO = r * mix(mix(0.42, 0.85, uz), 1.0, c); ROUGHNESS = mix(0.88, 0.38, c); SPECULAR = mix(0.22, 0.5, c); }
