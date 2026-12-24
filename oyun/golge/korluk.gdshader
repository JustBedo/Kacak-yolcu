shader_type canvas_item;
// Flaş: önce bembeyaz, sonra gözde kalan son görüntü solarak dağılır
uniform sampler2D kare : filter_linear, repeat_disable; // patladığı andaki ekran
uniform float beyaz = 0.; // 0-1 beyazlık
uniform float iz = 0.; // 0-1 gözde kalan görüntü
void fragment() {
	vec2 u = UV - .5; vec3 k = vec3(0.); for (int i = 0; i < 6; i++) { float s = 1. + float(i) * .012 * iz; k += textureLod(kare, u / s + .5, 0.).rgb; } k /= 6.;
	float p = dot(k, vec3(.3, .55, .15)); vec3 c = mix(vec3(1.), mix(vec3(p), k, .45) * 1.25 + .32, .55); float kr = 1. - .25 * dot(u, u);
	vec3 r = mix(c, vec3(1.), clamp(beyaz * 1.25, 0., 1.)); COLOR = vec4(r * mix(1., kr, .4), clamp(max(beyaz, iz * .86), 0., 1.));
}
