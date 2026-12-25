shader_type spatial;
// Havada asılı toz zerreleri: gözün çevresindeki kutuda sarılarak tekrar eder, yalnız güneş vuran yerde parlar
render_mode blend_add, skip_vertex_transform, depth_draw_never, cull_disabled, ambient_light_disabled, specular_disabled, fog_disabled;
uniform vec3 kutu = vec3(11.0, 5.5, 11.0);
uniform float parlak = 1.0;
varying float gor;
varying vec3 bak;
void vertex() {
	vec3 t = MODEL_MATRIX[3].xyz / kutu; float r = INSTANCE_CUSTOM.x, z = TIME * mix(0.6, 1.4, INSTANCE_CUSTOM.y);
	t += (vec3(0.022, -0.010, 0.016) * z + 0.05 * vec3(sin(z * 0.31 + r * 40.0), sin(z * 0.23 + r * 71.0) * 0.8, cos(z * 0.27 + r * 57.0))) / kutu * 3.0;
	vec3 o = (fract(t - CAMERA_POSITION_WORLD / kutu + 0.5) - 0.5) * kutu, k = o + CAMERA_POSITION_WORLD; float u = length(o);
	float boy = mix(0.0012, 0.0032, INSTANCE_CUSTOM.z), pik = u * 1.35 * tan(0.5 * 1.2) * 2.0 / VIEWPORT_SIZE.y, b = max(boy, pik); // bir pikselin altına inmez, sönükleşir
	gor = min(1.0, boy * boy / (b * b) * 2.6) * smoothstep(0.35, 1.1, u) * (1.0 - smoothstep(kutu.x * 0.30, kutu.x * 0.48, u)) * (0.45 + 0.55 * sin(z * 1.7 + r * 90.0));
	bak = normalize(o); VERTEX = (VIEW_MATRIX * vec4(k, 1.0)).xyz + vec3(VERTEX.xy * b, 0.0); NORMAL = vec3(0.0, 0.0, 1.0);
}
void fragment() { float d = length(UV - 0.5) * 2.0; ALBEDO = vec3(1.0); ALPHA = max(0.0, gor) * (1.0 - smoothstep(0.35, 1.0, d)); }
void light() {
	if (LIGHT_IS_DIRECTIONAL) { float c = dot(-VIEW, LIGHT); DIFFUSE_LIGHT += LIGHT_COLOR * ATTENUATION * parlak * (0.05 + 0.55 * pow(max(0.0, c * 0.5 + 0.5), 6.0)); } // güneşe doğru bakınca parlar
}
