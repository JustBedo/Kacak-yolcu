class_name Menu
extends Control
# Duraklatma ve ayarlar. Oyun arkada sürer
signal kapandi
signal degisti
const TURUNCU := Color(.93, .47, .18)
const YAZI := Color(.95, .94, .91)
var _f: FontFile = load("res://yazi/BarlowCondensed-SemiBold.ttf")
var _fk: FontFile = load("res://yazi/BarlowCondensed-Bold.ttf")
var _k: VBoxContainer
func _init() -> void:
	set_anchors_preset(PRESET_FULL_RECT); visible = false; theme = tema(_f); _kur()
static func tema(f: Font) -> Theme:
	var t := Theme.new(); t.default_font = f; t.default_font_size = 24
	for q in [["Button", "normal", Color(1, 1, 1, .05)], ["Button", "hover", Color(1, 1, 1, .13)], ["Button", "pressed", Color(TURUNCU, .85)], ["Button", "focus", Color(1, 1, 1, 0)], ["OptionButton", "normal", Color(1, 1, 1, .07)], ["OptionButton", "hover", Color(1, 1, 1, .15)], ["OptionButton", "focus", Color(1, 1, 1, 0)]]: var b := StyleBoxFlat.new(); b.bg_color = q[2]; b.set_content_margin_all(12); b.content_margin_left = 18; b.set_corner_radius_all(3); t.set_stylebox(q[1], q[0], b)
	t.set_color("font_color", "Button", YAZI); t.set_color("font_color", "Label", YAZI); return t
func _kur() -> void:
	var kr := ColorRect.new(); kr.color = Color(.03, .035, .045, .66); kr.set_anchors_preset(PRESET_FULL_RECT); add_child(kr)
	var p := PanelContainer.new(); var s := StyleBoxFlat.new(); s.bg_color = Color(.055, .06, .075, .93); s.set_content_margin_all(44); s.border_color = TURUNCU; s.border_width_left = 4; p.add_theme_stylebox_override("panel", s); p.anchor_left = .5; p.anchor_right = .5; p.anchor_top = .5; p.anchor_bottom = .5; p.grow_horizontal = GROW_DIRECTION_BOTH; p.grow_vertical = GROW_DIRECTION_BOTH; p.custom_minimum_size = Vector2(780, 0); add_child(p); _k = VBoxContainer.new(); _k.add_theme_constant_override("separation", 12); p.add_child(_k)
func _yaz(s: String, b: int, r := YAZI, f: Font = null) -> Label:
	var l := Label.new(); l.text = s; l.add_theme_font_size_override("font_size", b); l.add_theme_color_override("font_color", r)
	if f: l.add_theme_font_override("font", f)
	return l
func _satir(ad: String, c: Control, deger: Label = null) -> void:
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 20); var l := _yaz(ad, 24, Color(YAZI, .86)); l.custom_minimum_size.x = 260; h.add_child(l); c.size_flags_horizontal = SIZE_EXPAND_FILL; c.size_flags_vertical = SIZE_SHRINK_CENTER; h.add_child(c)
	if deger: deger.custom_minimum_size.x = 90; deger.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT; h.add_child(deger)
	_k.add_child(h)
func _surgu(ad: String, k: String, a: float, b: float, adim: float, bicim: Callable) -> void:
	var s := HSlider.new(); s.min_value = a; s.max_value = b; s.step = adim; s.value = Ayarlar.d[k]; s.custom_minimum_size.y = 30; var d := _yaz(bicim.call(s.value), 24, TURUNCU, _fk); s.value_changed.connect(func(v): Ayarlar.d[k] = v; d.text = bicim.call(v); _uy()); _satir(ad, s, d)
func _secim(ad: String, k: String, L: Array, deger: Array) -> void:
	var o := OptionButton.new()
	for q in L: o.add_item(q)
	o.selected = maxi(0, deger.find(Ayarlar.d[k])); o.item_selected.connect(func(i): Ayarlar.d[k] = deger[i]; _uy()); _satir(ad, o)
func _uy() -> void: Ayarlar.kaydet(); degisti.emit()
func ac(ana := false) -> void: # ana: ana menüden açıldı, yalnız ayarlar
	for c in _k.get_children(): c.queue_free()
	_k.add_child(_yaz("AYARLAR" if ana else "DURAKLATILDI", 46, YAZI, _fk)); _surgu("Fare duyarlığı", "duyarlik", .1, 6, .01, func(v): return "%.2f" % v); _surgu("Ses", "ses", 0, 1, .01, func(v): return "%d" % roundi(v * 100)); _surgu("Görüş açısı", "fov", 80, 120, 1, func(v): return "%d" % v); _secim("Görüntü kalitesi", "kalite", Ayarlar.KALITE, [0, 1, 2, 3]); _surgu("Çözünürlük oranı", "olcek", .5, 1, .05, func(v): return "%%%d" % roundi(v * 100)); _secim("Ekran", "tam", ["Pencere", "Tam ekran"], [false, true]); _secim("Dikey eşitleme", "vsync", ["Kapalı", "Açık"], [false, true]); _secim("Kare sınırı", "kare", ["Yok", "60", "120", "144", "165", "240"], [0, 60, 120, 144, 165, 240])
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 14); _k.add_child(h)
	for q in ([["Geri", kapat]] if ana else [["Devam", kapat], ["Ana menü", func(): get_tree().change_scene_to_file("res://ana.tscn")], ["Oyundan çık", func(): get_tree().quit()]]): h.add_child(dugme(q[0], q[1]))
	for x in ["W A S D yürü   Boşluk zıpla   Ctrl çömel   Shift sessiz yürü   R doldur   E kullan   Tab puanlar   F11 tam ekran", "1 tüfek   3 karambit   Q son silah   Sol tık hızlı, sağ tık ağır vuruş   Y silahı incele   G bırak"]: _k.add_child(_yaz(x, 20, Color(YAZI, .55)))
	visible = true; Input.mouse_mode = Input.MOUSE_MODE_VISIBLE; _ana = ana
func dugme(ad: String, is_: Callable, en := 200.0) -> Button: var b := Button.new(); b.text = ad; b.custom_minimum_size = Vector2(en, 54); b.pressed.connect(is_); return b
var _ana := false
func kapat() -> void:
	visible = false; kapandi.emit()
	if not _ana: Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
