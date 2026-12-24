shader_type particles;
// Elle atılan parçacıklar: emit_particle yer, hız, renk ve CUSTOM (dönme, yaş, boy, ömür) verir
render_mode keep_data, disable_force;
uniform float yercekimi = 0.0;
uniform float surt = 1.0;
uniform float donme = 0.0;
uniform float savrul = 0.0; // havada kıvrılarak gitme (kor)
void start() {}
void process() {
	CUSTOM.y += DELTA / max(CUSTOM.w, .001);
	if (CUSTOM.y >= 1.0) { ACTIVE = false; }
	VELOCITY.y -= yercekimi * DELTA;
	VELOCITY *= exp(-surt * DELTA);
	if (savrul > 0.0) { float q = CUSTOM.y * CUSTOM.w; float e = float(INDEX) * 1.7; VELOCITY += vec3(sin(q * 5.1 + e), .35 * sin(q * 7.3 + e * 2.0), cos(q * 4.3 + e * 1.3)) * savrul * DELTA; }
	CUSTOM.x += donme * DELTA * (float(INDEX % 7u) - 3.0) / 3.0;
}
