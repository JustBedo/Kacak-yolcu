// Silah kaplaması: silahın kendi dokuları + üç yandan izdüşen desen. Köşe rengi: r metal gövde, g ahşap/polimer, b parçaya özgü sayı
render_mode blend_mix, depth_draw_opaque, cull_back, diffuse_burley, specular_schlick_ggx;
uniform sampler2D renk : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D orm : hint_default_white, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D nor : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D kap : hint_default_black, filter_linear_mipmap_anisotropic, repeat_enable; // r kenar, g oyuk, b derinlik
uniform sampler2D desen : source_color, filter_linear_mipmap_anisotropic, repeat_enable; // a: metal payı (köz: ışıma)
uniform sampler2D benek : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform vec2 bolge = vec2(1.); // metal gövde, ahşap/polimer
uniform float olcek = 10.; // bir metrede kaç desen
uniform vec3 kayma = vec3(0.);
uniform float asinma = .12;
uniform vec2 puruz = vec2(.5, .3); // desenin mat ve parlak yeri
uniform vec2 metal = vec2(0., 1.);
uniform vec2 boy = vec2(0.); // boydan boya geçiş: silahın iki ucu (z)
uniform float isima = 0.;
varying vec3 yp; varying vec3 yn; varying vec2 yb;
void vertex() {
	yp = VERTEX; yn = NORMAL; yb = vec2(dot(COLOR.rg, bolge), COLOR.b);
#ifdef EL
	Z_CLIP_SCALE = .12;
	if (!IN_SHADOW_PASS) { float c = sign(PROJECTION_MATRIX[1][1]); float o = PROJECTION_MATRIX[1][1] / PROJECTION_MATRIX[0][0]; float f = c / tan(54. * PI / 360.); PROJECTION_MATRIX[0][0] = f / o; PROJECTION_MATRIX[1][1] = f; }
#endif
}
void fragment() {
	vec4 a = texture(renk, UV); vec3 o = texture(orm, UV).rgb; vec3 k = texture(kap, UV).rgb; NORMAL_MAP = texture(nor, UV).xyz;
	vec3 al = a.rgb; float pu = o.g; float me = o.b; float b = step(.5, yb.x);
	if (b > 0.) {
		vec4 d; vec3 bn = texture(benek, UV * 2.7).rgb; vec3 bi = texture(benek, UV * 9.).rgb;
		if (boy.x != boy.y) { float u = clamp((yp.z - boy.x) / (boy.y - boy.x) + kayma.x, 0.004, .996); float g = 1. - abs(dot(NORMAL, VIEW)); u = clamp(u + .10 * g * g - .02, .004, .996); d = textureGrad(desen, vec2(u, yp.y * 3. + yp.x * 3.), vec2(dFdx(yp.z) * 2., 0.), vec2(dFdy(yp.z) * 2., 0.)); }
		else {
			vec3 w = pow(abs(yn), vec3(7.)); w /= w.x + w.y + w.z; vec3 q = yp * olcek + kayma; vec3 qx = dFdx(yp) * olcek; vec3 qy = dFdy(yp) * olcek; d = vec4(0.);
			if (w.x > .02) d += w.x * textureGrad(desen, vec2(-q.z * sign(yn.x), -q.y), vec2(-qx.z * sign(yn.x), -qx.y), vec2(-qy.z * sign(yn.x), -qy.y));
			if (w.y > .02) d += w.y * textureGrad(desen, vec2(-q.z, q.x) + .37, vec2(-qx.z, qx.x), vec2(-qy.z, qy.x));
			if (w.z > .02) d += w.z * textureGrad(desen, vec2(q.x, -q.y) + .61, vec2(qx.x, -qx.y), vec2(qy.x, -qy.y));
		}
		// boya kenarlardan ve elin sürttüğü yerlerden atar
		float g = k.r * .78 + (bn.r - .5) * .70 + (bi.g - .5) * .36 - k.g * .45; float e = mix(1.25, .16, pow(asinma, .72)); float at = smoothstep(e, e + .10, g); float ince = smoothstep(e - .16, e, g) * (1. - at); at *= step(.004, asinma);
		vec3 p = d.rgb * (1. - .55 * k.g) * mix(.74, 1., o.r); p *= 1. - .30 * ince * step(.004, asinma); float kir = clamp(asinma * 1.3 * (.25 + k.g) * smoothstep(.25, .8, bn.g), 0., .5); p = mix(p, vec3(.055, .042, .028), kir);
		float pm = mix(metal.x, metal.y, d.a) * (1. - kir); float pr = mix(puruz.x, puruz.y, d.a) + (o.g - .5) * .18 + (bi.r - .5) * .10 + asinma * .16;
		// boyanın altı: metalde parlak çelik, ahşap ve polimerde kendi yüzeyi
		vec3 c = mix(al, vec3(.40, .39, .375) * (.75 + .5 * bi.r), .72 * smoothstep(.3, .7, me)); float cr = mix(pu, .34, .7 * me);
		if (isima > 0.) { float n = .55 + .45 * sin(TIME * 1.1 + yp.z * 23. + bn.r * 9.); EMISSION = d.rgb * d.a * isima * mix(.45, 1.25, n) * (1. - at); }
		al = mix(p, c, at); pu = clamp(mix(pr, cr, at), .06, 1.); me = mix(pm, me, at); NORMAL_MAP_DEPTH = mix(.65, 1., at);
	}
	ALBEDO = al; ROUGHNESS = pu; METALLIC = me; AO = o.r; AO_LIGHT_AFFECT = .35;
}
