shader_type spatial;
// Kedi gözü: dik göz bebeği, ıslak parlaklık, kapak. CUSTOM0.xyz: göz küresindeki yön (z öne)
uniform vec3 iris : source_color = vec3(0.42, 0.50, 0.12);
uniform vec3 kapak_renk : source_color = vec3(0.2, 0.16, 0.12);
uniform float kapak = 0.0;
uniform float bebek = 0.30;
varying vec3 d;
void vertex() { d = CUSTOM0.xyz; }
void fragment() {
	vec3 n = normalize(d); float r = length(n.xy); vec2 b = vec2(n.x / bebek, n.y / 0.78); float gb = smoothstep(1.06, 0.92, length(vec2(abs(b.x) + b.y * b.y * 0.45, b.y))); float a = atan(n.y, n.x), cz = 0.5 + 0.5 * sin(a * 37.0 + sin(a * 11.0) * 2.0);
	vec3 c = iris * mix(0.65, 1.25, cz * smoothstep(0.15, 0.7, r)) * mix(1.25, 0.60, smoothstep(0.55, 0.86, r)); c = mix(c, iris * vec3(1.35, 1.0, 0.55), smoothstep(0.5, 0.2, r) * 0.6); c = mix(c, vec3(0.004), gb); c = mix(c, vec3(0.012, 0.010, 0.008), smoothstep(0.84, 0.92, r));
	float us = mix(0.60, -0.52, kapak) - n.x * 0.16 - n.x * n.x * 0.15, al = mix(-0.86, -0.55, kapak) + n.x * n.x * 0.25; float ka = max(smoothstep(us - 0.03, us + 0.03, n.y), smoothstep(al + 0.03, al - 0.03, n.y)); float go = 1.0 - 0.55 * smoothstep(us - 0.38, us, n.y);
	ALBEDO = mix(c * go, kapak_renk * mix(0.35, 1.0, smoothstep(0.0, 0.18, max(n.y - us, al - n.y))), ka); ROUGHNESS = mix(0.06, 0.8, ka); SPECULAR = mix(0.75, 0.2, ka); EMISSION = c * 0.05 * (1.0 - ka);
}
