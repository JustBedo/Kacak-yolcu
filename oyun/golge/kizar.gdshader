shader_type canvas_item;
// Ekran kenarında kızarma: hasar alınca ve can azken
uniform float guc = 0.0;
void fragment() { vec2 p = (UV - .5) * vec2(1.0, .92) * 2.0; float r = length(p * vec2(.80, .88)); COLOR = vec4(.42, .015, .01, smoothstep(.62, 1.18, r) * guc * .85); }
