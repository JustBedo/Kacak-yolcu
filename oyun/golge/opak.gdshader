shader_type canvas_item;
// Desen örneği: resmin alfası metal payıdır, görünmesin
void fragment() { COLOR = vec4(texture(TEXTURE, UV).rgb, 1.); }
