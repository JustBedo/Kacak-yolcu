class_name Ana
extends Control
# Ana menü: maç kurma, talim, haritayı gezme, ayarlar
const ZOR := ["Kolay", "Orta", "Zor", "Çok zor"]
var _fk: FontFile = load("res://yazi/BarlowCondensed-Bold.ttf")
var _fo: FontFile = load("res://yazi/BarlowCondensed-SemiBold.ttf")
var _res := TextureRect.new()
var _sol := VBoxContainer.new()
var _pan := PanelContainer.new()
var _t := 0.0
var menu := Menu.new()
var ses := Ses.new()
func _ready() -> void:
	Ayarlar.yukle(); Girdi.kur(Ayarlar.d.tuslar); Ayarlar.uygula(get_viewport()); Input.mouse_mode = Input.MOUSE_MODE_VISIBLE; set_anchors_preset(PRESET_FULL_RECT); theme = Menu.tema(_fo); add_child(ses)
	_res.texture = load("res://doku/ana.jpg"); _res.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; _res.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED; _res.set_anchors_preset(PRESET_FULL_RECT); add_child(_res)
	var g := Gradient.new(); g.set_color(0, Color(.02, .025, .035, .90)); g.set_color(1, Color(.02, .025, .035, 0)); g.add_point(.45, Color(.02, .025, .035, .62)); var d := GradientTexture2D.new(); d.gradient = g; var k := TextureRect.new(); k.texture = d; k.anchor_bottom = 1; k.anchor_right = .62; k.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; add_child(k)
	_sol.anchor_top = 0; _sol.anchor_bottom = 1; _sol.offset_left = 110; _sol.offset_top = 96; _sol.offset_bottom = -60; _sol.custom_minimum_size.x = 430; _sol.add_theme_constant_override("separation", 6); add_child(_sol)
	_sol.add_child(_yaz("BASKIN", 132, Menu.YAZI, _fk)); _sol.add_child(_yaz("Taşhan  ·  Bomba", 30, Menu.TURUNCU)); var ara := Control.new(); ara.custom_minimum_size.y = 46; _sol.add_child(ara)
	for q in [["OYNA", _oyna], ["TALİM ALANI", func(): _gec("res://talim.tscn")], ["TAŞHAN'I GEZ", func(): _gec("res://tashan.tscn")], ["AYARLAR", func(): _pan.visible = false; menu.ac(true)], ["ÇIKIŞ", func(): get_tree().quit()]]: _sol.add_child(_buyuk(q[0], q[1]))
	_panel(); add_child(menu); menu.degisti.connect(func(): Ayarlar.uygula(get_viewport()))
	var s := _yaz("Yapım aşamasında", 20, Color(Menu.YAZI, .45)); s.anchor_left = 1; s.anchor_right = 1; s.anchor_top = 1; s.anchor_bottom = 1; s.grow_horizontal = GROW_DIRECTION_BEGIN; s.grow_vertical = GROW_DIRECTION_BEGIN; s.offset_right = -30; s.offset_bottom = -20; add_child(s)
func _yaz(s: String, b: int, r := Menu.YAZI, f: Font = null) -> Label:
	var l := Label.new(); l.text = s; l.add_theme_font_size_override("font_size", b); l.add_theme_color_override("font_color", r)
	if f: l.add_theme_font_override("font", f)
	return l
func _buyuk(ad: String, is_: Callable) -> Button:
	var b := Button.new(); b.text = ad; b.alignment = HORIZONTAL_ALIGNMENT_LEFT; b.add_theme_font_override("font", _fk); b.add_theme_font_size_override("font_size", 46); b.custom_minimum_size.y = 66; var bos := StyleBoxEmpty.new(); bos.content_margin_left = 4
	for q in ["normal", "focus", "pressed"]: b.add_theme_stylebox_override(q, bos)
	var u := StyleBoxFlat.new(); u.bg_color = Color(1, 1, 1, .06); u.border_color = Menu.TURUNCU; u.border_width_left = 5; u.content_margin_left = 20; b.add_theme_stylebox_override("hover", u); b.add_theme_color_override("font_hover_color", Color.WHITE); b.add_theme_color_override("font_color", Color(Menu.YAZI, .82))
	b.mouse_entered.connect(func(): ses.cal("tikla", .18, 1.5)); b.pressed.connect(func(): ses.cal("tikla", .5); is_.call()); return b
func _gec(y: String) -> void: get_tree().change_scene_to_file(y)
# ---- maç kurma ----
func _oyna() -> void: _pan.visible = not _pan.visible
func _secmeli(k: VBoxContainer, ad: String, anahtar: String, L: Array, D: Array) -> void: # yan yana seçenek düğmeleri
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 8); var l := _yaz(ad, 25, Color(Menu.YAZI, .75)); l.custom_minimum_size.x = 150; h.add_child(l); var G := ButtonGroup.new()
	for i in L.size():
		var b := Button.new(); b.text = L[i]; b.toggle_mode = true; b.button_group = G; b.size_flags_horizontal = SIZE_EXPAND_FILL; b.custom_minimum_size.y = 50; b.button_pressed = Ayarlar.d.mac[anahtar] == D[i]; b.pressed.connect(func(): Ayarlar.d.mac[anahtar] = D[i]; Ayarlar.kaydet(); ses.cal("tikla", .4, 1.2)); h.add_child(b)
	k.add_child(h)
func _panel() -> void:
	var s := StyleBoxFlat.new(); s.bg_color = Color(.045, .05, .065, .90); s.set_content_margin_all(38); s.border_color = Menu.TURUNCU; s.border_width_top = 4; _pan.add_theme_stylebox_override("panel", s); _pan.anchor_left = 1; _pan.anchor_right = 1; _pan.anchor_top = .5; _pan.anchor_bottom = .5; _pan.offset_right = -110; _pan.grow_horizontal = GROW_DIRECTION_BEGIN; _pan.grow_vertical = GROW_DIRECTION_BOTH; _pan.custom_minimum_size = Vector2(760, 0); _pan.visible = false; add_child(_pan); var k := VBoxContainer.new(); k.add_theme_constant_override("separation", 14); _pan.add_child(k)
	k.add_child(_yaz("BOTLARLA BOMBA MAÇI", 44, Menu.YAZI, _fk)); var a := LineEdit.new(); a.text = Ayarlar.d.ad; a.max_length = 16; a.size_flags_horizontal = SIZE_EXPAND_FILL; a.custom_minimum_size.y = 50; a.text_changed.connect(func(x): Ayarlar.d.ad = Ayarlar.ad_duzelt(x); Ayarlar.kaydet()); var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 8); var l := _yaz("Adın", 25, Color(Menu.YAZI, .75)); l.custom_minimum_size.x = 150; h.add_child(l); h.add_child(a); k.add_child(h)
	_secmeli(k, "Botlar", "zorluk", ZOR, [1, 2, 3, 4]); _secmeli(k, "Takımın", "taraf", ["Saldırı", "Savunma", "Rastgele"], ["A", "S", "?"]); _secmeli(k, "Kişi", "kisi", ["1'e 1", "2'ye 2", "3'e 3", "4'e 4", "5'e 5"], [1, 2, 3, 4, 5]); _secmeli(k, "Uzunluk", "hedef", ["5 tur alan", "8 tur alan", "13 tur alan"], [5, 8, 13])
	var b := Button.new(); b.text = "BAŞLA"; b.add_theme_font_override("font", _fk); b.add_theme_font_size_override("font_size", 38); b.custom_minimum_size.y = 74; var t := StyleBoxFlat.new(); t.bg_color = Color(Menu.TURUNCU, .92); t.set_corner_radius_all(3); b.add_theme_stylebox_override("normal", t); var u: StyleBoxFlat = t.duplicate(); u.bg_color = Menu.TURUNCU.lightened(.14); b.add_theme_stylebox_override("hover", u); b.pressed.connect(func(): ses.cal("tikla", .5); _gec("res://oyun.tscn")); k.add_child(b)
func _process(dt: float) -> void: # arka plan çok yavaş yaklaşır, fareyle hafifçe kayar
	_t += dt; var o := 1.035 + .02 * sin(_t * .10); var m := (get_viewport().get_mouse_position() / get_viewport_rect().size - Vector2(.5, .5)).clamp(Vector2(-.5, -.5), Vector2(.5, .5)); _res.pivot_offset = _res.size / 2; _res.scale = Vector2.ONE * o; _res.position = _res.position.lerp(-m * 18, 1 - exp(-dt * 3))
