shader_type canvas_item;
// Nişancı dürbünü: yuvarlak mercek, dışı kara. İnce artı, uçlarda kalın kollar ve basamak çizgileri; hareket ettikçe çizgiler bulanır
uniform float oran = 1.7778; // en / boy
uniform float bulan = 0.0; // çizgi bulanıklığı (ekran boyuna göre)
uniform vec2 kay = vec2(0.0); // göz mercekten kaydıkça kenarda büyüyen gölge
const float R = .462;
float cizgi(float d, float kal) { float s = kal + bulan; return min(1.0, kal * 1.35 / s) * exp(-d * d / (s * s)); }
void fragment() {
	vec2 p = (UV - .5) * vec2(oran, 1.0); float r = length(p); float px = max(fwidth(p.y), .0004); float ince = max(.00075, px * .62); vec2 q = abs(p);
	float a = max(cizgi(p.x, ince), cizgi(p.y, ince)) * .92; // ince artı
	float kol = smoothstep(.255 - px, .255 + px, max(q.x, q.y)); // dış yarıda kalın kollar (üstte yok)
	a = max(a, kol * (q.x > q.y ? cizgi(p.y, .0034) : p.y > 0.0 ? cizgi(p.x, .0034) : 0.0));
	float b = abs(fract(max(q.x, q.y) / .0425 + .5) - .5) * .0425; float ic = step(.02, max(q.x, q.y)) * step(max(q.x, q.y), .235); // basamaklar
	a = max(a, ic * step(min(q.x, q.y), .0065) * cizgi(b, ince) * .85);
	float g = smoothstep(R * .74, R * 1.0, length(p - kay)); g = g * g * .94; // kenar gölgesi
	float dis = smoothstep(R - px, R + px, r);
	float hal = exp(-pow((r - R - .0065) / .0035, 2.0)) * (.05 + .10 * smoothstep(-.3, .9, dot(p / max(r, .001), normalize(vec2(-.6, -.8))))); // tüpün iç kenarında ince ışık
	COLOR = vec4(vec3(.006, .007, .008) + dis * hal * vec3(.8, .9, 1.0), max(max(a, g), dis));
}
