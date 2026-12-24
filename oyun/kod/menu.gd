class_name Menu
extends Control
# Duraklatma ve ayarlar. Oyun arkada sürer
signal kapandi
signal degisti
const TURUNCU := Color(.93, .47, .18)
const YAZI := Color(.95, .94, .91)
var _f: FontFile = load("res://yazi/BarlowCondensed-SemiBold.ttf")
var _fk: FontFile = load("res://yazi/BarlowCondensed-Bold.ttf")
var _k: VBoxContainer # ayarlar
var _sag: VBoxContainer # oda ve tuşlar
func _init() -> void:
	set_anchors_preset(PRESET_FULL_RECT); visible = false; theme = tema(_f); _kur()
static func tema(f: Font) -> Theme:
	var t := Theme.new(); t.default_font = f; t.default_font_size = 24
	for q in [["Button", "normal", Color(1, 1, 1, .05)], ["Button", "hover", Color(1, 1, 1, .13)], ["Button", "pressed", Color(TURUNCU, .85)], ["Button", "focus", Color(1, 1, 1, 0)], ["OptionButton", "normal", Color(1, 1, 1, .07)], ["OptionButton", "hover", Color(1, 1, 1, .15)], ["OptionButton", "focus", Color(1, 1, 1, 0)]]: var b := StyleBoxFlat.new(); b.bg_color = q[2]; b.set_content_margin_all(12); b.content_margin_left = 18; b.set_corner_radius_all(3); t.set_stylebox(q[1], q[0], b)
	t.set_color("font_color", "Button", YAZI); t.set_color("font_color", "Label", YAZI); return t
func _kur() -> void:
	var kr := ColorRect.new(); kr.color = Color(.03, .035, .045, .66); kr.set_anchors_preset(PRESET_FULL_RECT); add_child(kr)
	var p := PanelContainer.new(); var s := StyleBoxFlat.new(); s.bg_color = Color(.055, .06, .075, .93); s.set_content_margin_all(44); s.border_color = TURUNCU; s.border_width_left = 4; p.add_theme_stylebox_override("panel", s); p.anchor_left = .5; p.anchor_right = .5; p.anchor_top = .5; p.anchor_bottom = .5; p.grow_horizontal = GROW_DIRECTION_BOTH; p.grow_vertical = GROW_DIRECTION_BOTH; add_child(p)
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 56); p.add_child(h); _k = VBoxContainer.new(); _sag = VBoxContainer.new()
	for q in [[_k, 640], [_sag, 560]]: q[0].custom_minimum_size.x = q[1]; q[0].add_theme_constant_override("separation", 12); h.add_child(q[0])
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
	for c in _k.get_children() + _sag.get_children(): c.queue_free()
	_bekle = ""; _k.add_child(_yaz("AYARLAR" if ana else baslik, 46, YAZI, _fk)); _surgu("Fare duyarlığı", "duyarlik", .1, 6, .01, func(v): return "%.2f" % v); _surgu("Ses", "ses", 0, 1, .01, func(v): return "%d" % roundi(v * 100)); _surgu("Konuşma sesi", "konusma", 0, 1.5, .01, func(v): return "%d" % roundi(v * 100)); _surgu("Görüş açısı", "fov", 80, 120, 1, func(v): return "%d" % v)
	_secim("Görüntü kalitesi", "kalite", Ayarlar.KALITE, [0, 1, 2, 3]); _surgu("Çözünürlük oranı", "olcek", .5, 1, .01, func(v): return "%%%d" % roundi(v * 100)); _secim("Ekran", "tam", ["Pencere", "Tam ekran"], [false, true]); _secim("Dikey eşitleme", "vsync", ["Kapalı", "Açık"], [false, true]); _secim("Kare sınırı", "kare", ["Yok", "60", "120", "144", "165", "240"], [0, 60, 120, 144, 165, 240])
	var M := Array(AudioServer.get_input_device_list()); if not "Default" in M: M.push_front("Default")
	_secim("Mikrofon", "mik", M.map(func(a): return "Varsayılan" if a == "Default" else a.left(34)), M)
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 14); _k.add_child(h)
	for q in ([["Geri", kapat]] if ana else [["Devam", kapat], ["Ana menü", func(): get_tree().change_scene_to_file("res://ana.tscn")], ["Oyundan çık", func(): get_tree().quit()]]): h.add_child(dugme(q[0], q[1]))
	if ek and not ana: ek.call(_sag)
	_tus_ciz(); visible = true; Input.mouse_mode = Input.MOUSE_MODE_VISIBLE; _ana = ana
# ---- tuşlar: basınca yeni tuş beklenir ----
const TUSLAR := {"ileri": "İleri", "geri": "Geri", "sol": "Sola", "sag": "Sağa", "zipla": "Zıpla", "comel": "Çömel", "yuru": "Sessiz yürü", "doldur": "Doldur", "kullan": "Kullan, al", "birak": "Yere bırak", "onceki": "Son silah", "incele": "Silahı incele", "magaza": "Satın al", "skor": "Puanlar", "konus": "Konuş", "yaz": "Yaz", "takimyaz": "Takımına yaz"}
var _bekle := "" # yeni tuşu beklenen iş
var _tus_k: GridContainer
func _tus_ciz() -> void:
	if _tus_k == null or not is_instance_valid(_tus_k) or _tus_k.is_queued_for_deletion():
		_sag.add_child(_yaz("TUŞLAR", 34, YAZI, _fk)); _tus_k = GridContainer.new(); _tus_k.columns = 4; _tus_k.add_theme_constant_override("h_separation", 12); _tus_k.add_theme_constant_override("v_separation", 5); _sag.add_child(_tus_k)
		_sag.add_child(_yaz("Değiştirmek için üstüne bas. 1-5 silah ve bomba seçer, F11 tam ekran", 18, Color(YAZI, .5)))
	for c in _tus_k.get_children(): _tus_k.remove_child(c); c.queue_free()
	for a in TUSLAR:
		var l := _yaz(TUSLAR[a], 21, Color(YAZI, .8)); l.custom_minimum_size.x = 128; _tus_k.add_child(l); var b := dugme("Tuşa bas" if _bekle == a else Girdi.ad(a), func(): _bekle = a; _tus_ciz.call_deferred(), 128.0); b.custom_minimum_size.y = 38; b.add_theme_font_size_override("font_size", 20); b.focus_mode = FOCUS_NONE
		if _bekle == a: b.add_theme_color_override("font_color", TURUNCU)
		_tus_k.add_child(b)
func _input(ev: InputEvent) -> void:
	if _bekle == "" or not visible or not ev.is_pressed() or not (ev is InputEventKey or ev is InputEventMouseButton): return
	var a := _bekle; _bekle = ""
	if ev is InputEventMouseButton and ev.button_index < 3: _tus_ciz(); return # başka yere tıklamak vazgeçmektir
	get_viewport().set_input_as_handled()
	if not (ev is InputEventKey and ev.physical_keycode == KEY_ESCAPE): Girdi.degistir(a, ev.physical_keycode if ev is InputEventKey else -ev.button_index); _uy()
	_tus_ciz()
func _unhandled_input(ev: InputEvent) -> void: if visible and _ana and ev is InputEventKey and ev.pressed and ev.keycode == KEY_ESCAPE: kapat()
func dugme(ad: String, is_: Callable, en := 200.0) -> Button: var b := Button.new(); b.text = ad; b.custom_minimum_size = Vector2(en, 54); b.pressed.connect(is_); return b
var _ana := false
var baslik := "DURAKLATILDI"
var ek: Callable # oyun sahnesinin ekleyeceği satırlar (oda kodu, takım ...)
func kapat() -> void:
	visible = false; kapandi.emit()
	if not _ana: Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
