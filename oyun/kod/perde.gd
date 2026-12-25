class_name Perde
extends CanvasLayer
# Yükleme ekranı: harita adı ve ilerleme çizgisi
var _oran := ColorRect.new()
var _alt: Label
func _init(ad: String) -> void:
	layer = 20; var z := ColorRect.new(); z.color = Color(.05, .05, .06); z.set_anchors_preset(Control.PRESET_FULL_RECT); add_child(z)
	for q in [[ad, 92, .40, Menu.YAZI], ["yükleniyor", 26, .53, Color(Menu.YAZI, .6)]]: var l := Label.new(); l.text = q[0]; l.add_theme_font_override("font", load("res://yazi/BarlowCondensed-Bold.ttf")); l.add_theme_font_size_override("font_size", q[1]); l.add_theme_color_override("font_color", q[3]); l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; l.anchor_right = 1; l.anchor_top = q[2]; l.anchor_bottom = q[2]; l.grow_vertical = Control.GROW_DIRECTION_BOTH; z.add_child(l); _alt = l
	var c := ColorRect.new(); c.color = Color(1, 1, 1, .10); c.anchor_left = .35; c.anchor_right = .65; c.anchor_top = .60; c.anchor_bottom = .60; c.offset_bottom = 4; z.add_child(c); _oran.color = Menu.TURUNCU; _oran.anchor_bottom = 1; c.add_child(_oran); oran(.05)
var _a := 0.0
var _b := 1.0
func dilim(a: float, b: float) -> void: _a = a; _b = b # işin çizgideki payı
func oran(o: float) -> void: _oran.anchor_right = lerpf(_a, _b, o)
func yaz(x: String) -> void: _alt.text = x
