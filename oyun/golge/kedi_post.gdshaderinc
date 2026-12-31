// Kedi postu: renk, dinlenme duruşundaki yerden hesaplanır (doku yok). Gövde ve tüy katmanları aynı rengi kullanır
uniform vec3 taban : source_color = vec3(0.42, 0.33, 0.23);
uniform vec3 cizgi : source_color = vec3(0.07, 0.055, 0.045);
uniform vec3 alt : source_color = vec3(0.72, 0.62, 0.50);
uniform vec3 yama : source_color = vec3(0.75, 0.33, 0.09);
uniform float cizgili = 1.0; // tekir çizgisi
uniform float beyaz = 0.0; // göğüs, karın, pati, ağız çevresi beyazı (0-1)
uniform float yamali = 0.0; // ikinci renkten yamalar
uniform float tohum = 0.0;
uniform vec3 burun : source_color = vec3(0.62, 0.30, 0.27);
float kar1(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float gur(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); i += 200.0; return mix(mix(mix(kar1(i), kar1(i + vec3(1, 0, 0)), f.x), mix(kar1(i + vec3(0, 1, 0)), kar1(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(kar1(i + vec3(0, 0, 1)), kar1(i + vec3(1, 0, 1)), f.x), mix(kar1(i + vec3(0, 1, 1)), kar1(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
vec3 post(vec3 p, float m, vec3 tara, out float ciplak) {
	float ax = abs(p.x), bas = smoothstep(-0.150, -0.168, p.z) * smoothstep(0.235, 0.262, p.y), kuy = smoothstep(0.180, 0.195, p.z) * step(0.19, p.y), bacak = smoothstep(0.150, 0.115, p.y) * (1.0 - bas); vec3 t = p + tohum * 0.37;
	float n = gur(t * 24.0), n2 = gur(t * 60.0 + 7.0), n3 = gur(t * 11.0 + 3.0);
	// kıl boyunca uzayan ince ton farkı
	vec3 yan = normalize(cross(tara, vec3(0.31, 0.83, 0.42))); vec3 yan2 = cross(tara, yan); vec3 kl = vec3(dot(p, tara) * 90.0, dot(p, yan) * 620.0, dot(p, yan2) * 620.0); float kil = gur(kl);
	float s = 0.0; // çizgiler
	float go = sin(p.z * 205.0 + (n - 0.5) * 7.5 + (n2 - 0.5) * 2.6 + p.y * 22.0 + tohum); go = smoothstep(0.05, 0.75, go) * smoothstep(0.34, 0.60, n2 * 0.45 + n3 * 0.55 + 0.14) * smoothstep(0.150, 0.19, p.y) * mix(1.0, 0.25, smoothstep(-0.095, -0.12, p.z) * smoothstep(0.25, 0.225, p.y)); go = max(go, smoothstep(0.011, 0.005, ax + (n2 - 0.5) * 0.006) * smoothstep(0.235, 0.25, p.y) * smoothstep(-0.14, -0.11, p.z));
	float ba = smoothstep(0.25, 0.75, sin(p.y * 300.0 + (n - 0.5) * 4.0 + p.z * 30.0)) * smoothstep(0.035, 0.055, p.y) * 0.8;
	float ku = max(smoothstep(-0.1, 0.4, sin(p.z * 172.0 + (n - 0.5) * 1.5)), smoothstep(0.375, 0.392, p.z));
	float al = smoothstep(0.15, 0.7, sin(ax * 520.0 + 1.1 + (n2 - 0.5) * 1.3)) * smoothstep(0.3125, 0.320, p.y) * smoothstep(0.026, 0.020, ax); // alındaki M
	float ya = smoothstep(0.0030, 0.0012, abs(p.y - 0.296 - (p.z + 0.200) * 0.10 + (n - 0.5) * 0.003)) * smoothstep(0.026, 0.032, ax) + smoothstep(0.0030, 0.0012, abs(p.y - 0.283 + (n - 0.5) * 0.004)) * smoothstep(0.024, 0.030, ax); // gözden ve yanaktan arkaya giden çizgi
	s = mix(mix(mix(go, ba, bacak), ku, kuy), max(al, ya * 0.9), bas); s *= cizgili;
	vec3 c = taban * mix(0.78, 1.20, kil) * mix(0.86, 1.12, n3); float karin = max(smoothstep(0.182, 0.152, p.y) * smoothstep(0.056, 0.036, ax) * (1.0 - bacak) * (1.0 - kuy), smoothstep(0.292, 0.276, p.y) * bas); karin = max(karin, smoothstep(0.013, 0.004, ax) * smoothstep(-0.205, -0.225, p.z) * smoothstep(0.30, 0.285, p.y));
	c = mix(c, alt * mix(0.85, 1.12, kil), karin * 0.85); c = mix(c, yama * mix(0.75, 1.18, kil), yamali * smoothstep(0.50, 0.535, gur(t * 13.0 + 19.0) + (kil - 0.5) * 0.05)); c = mix(c, cizgi * mix(0.7, 1.4, kil), clamp(s, 0.0, 1.0) * (1.0 - karin * 0.7) * 0.90);
	// beyaz
	float yu = p.y + (n - 0.5) * 0.05 + (kil - 0.5) * 0.012, b = smoothstep(0.012, -0.012, yu - mix(0.03, 0.180, beyaz) - smoothstep(-0.07, -0.13, p.z) * 0.075 * beyaz) * (1.0 - bas) * (1.0 - kuy);
	b = max(b, bas * smoothstep(0.004, -0.004, p.y - 0.290 + (n2 - 0.5) * 0.006 + ax * 0.12 - smoothstep(0.009, 0.0, ax) * 0.055 * beyaz) * step(0.05, beyaz)); b = max(b, kuy * smoothstep(0.392, 0.398, p.z + (n - 0.5) * 0.02) * step(0.55, beyaz)); c = mix(c, vec3(0.80, 0.77, 0.72) * mix(0.84, 1.08, kil), b * step(0.01, beyaz));
	// göz kenarı, burun, ağız
	vec3 g = vec3(ax - 0.0188, p.y - 0.3015, p.z + 0.2070); float gz = length(g); c = mix(c, vec3(0.030, 0.024, 0.020), smoothstep(0.0142, 0.0126, gz)); c = mix(c, mix(alt, c, 0.45), smoothstep(0.0030, 0.0, abs(gz - 0.0165)) * step(0.3015, p.y) * 0.6 * (1.0 - b));
	float br = smoothstep(0.0012, -0.0006, max(ax - (p.y - 0.2850) * 0.72, p.y - 0.2945)) * smoothstep(-0.2270, -0.2290, p.z); c = mix(c, burun, br); float ag = max(smoothstep(0.0009, 0.0003, ax) * step(p.y, 0.2860) * step(0.2795, p.y), smoothstep(0.0011, 0.0004, abs(p.y - 0.2792 - ax * ax * 28.0)) * step(ax, 0.0125)) * smoothstep(-0.2200, -0.2240, p.z); c = mix(c, vec3(0.05, 0.028, 0.025), ag * 0.85);
	ciplak = max(br, max(ag, smoothstep(0.0142, 0.0130, gz))); // tüysüz yer
	if (m > 0.1) { c = m < 0.3 ? mix(c, taban, 0.0) * 0.92 : mix(mix(alt, vec3(0.55, 0.27, 0.23), 0.55), c, smoothstep(0.52, 0.88, m)); ciplak = 0.0; } // kulak: dış, iç
	return c;
}
