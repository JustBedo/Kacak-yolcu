class_name Korluk
extends ColorRect
# Flaşın gözde ve kulakta bıraktığı: beyaz perde, gözde kalan görüntü, boğuk ses ve çınlama
var _t := 99.0
var _tut := 0.0
var _sol := 1.0
var _g := 0.0
var ses: Ses
func _init(s: Ses) -> void: ses = s; set_anchors_preset(Control.PRESET_FULL_RECT); mouse_filter = Control.MOUSE_FILTER_IGNORE; material = ShaderMaterial.new(); material.shader = load("res://golge/korluk.gdshader"); visible = false
var guc: float: # 0-1: şu an ne kadar kör
	get: return 0.0 if _t > _tut + _sol else _g if _t < _tut else _g * pow(1 - (_t - _tut) / _sol, 1.6)
func vur(e: Array) -> void: # [beyaz, solma, güç]
	if e[0] + e[1] <= _tut + _sol - _t: return # süren körlük daha uzun
	var r := get_viewport().get_texture().get_image() if DisplayServer.get_name() != "headless" else null
	if r and not r.is_empty(): r.resize(maxi(1, r.get_width() / 2), maxi(1, r.get_height() / 2), Image.INTERPOLATE_BILINEAR); material.set_shader_parameter(&"kare", ImageTexture.create_from_image(r))
	_t = 0; _tut = e[0]; _sol = e[1]; _g = e[2]; ses.cal("e_cinla", .55 * minf(1, .25 + e[0] * .5)); _process(0)
func sil() -> void: _t = 99; _process(0)
func _process(dt: float) -> void:
	_t += dt; var u := _t - _tut; var b := guc; visible = u < _sol
	if visible: material.set_shader_parameter(&"beyaz", b); material.set_shader_parameter(&"iz", 1.0 if u < 0 else clampf(1 - u / _sol, 0, 1) ** .7 * _g)
	Ses.bogukluk(b)
