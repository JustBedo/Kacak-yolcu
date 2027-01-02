class_name Ana
extends Control
# Ana menü: maç kurma, talim, haritayı gezme, silah kaplamaları, ayarlar
const ZOR := ["Kolay", "Orta", "Zor", "Çok zor"]
var _fk: FontFile = load("res://yazi/BarlowCondensed-Bold.ttf")
var _fo: FontFile = load("res://yazi/BarlowCondensed-SemiBold.ttf")
var _res := TextureRect.new()
var _sol := VBoxContainer.new()
var _pan := PanelContainer.new()
var _t := 0.0
var menu := Menu.new()
var ses := Ses.new()
var cep := Cephane.new()
func _ready() -> void:
	Ayarlar.tavan = 120; Ayarlar.yukle(); Girdi.kur(Ayarlar.d.tuslar); Ayarlar.uygula(get_viewport()); Derle.basla(get_tree()); Input.mouse_mode = Input.MOUSE_MODE_VISIBLE; set_anchors_preset(PRESET_FULL_RECT); theme = Menu.tema(_fo); add_child(ses)
	_res.texture = load("res://doku/ana.jpg"); _res.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; _res.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED; _res.set_anchors_preset(PRESET_FULL_RECT); add_child(_res)
	var g := Gradient.new(); g.set_color(0, Color(.02, .025, .035, .90)); g.set_color(1, Color(.02, .025, .035, 0)); g.add_point(.45, Color(.02, .025, .035, .62)); var d := GradientTexture2D.new(); d.gradient = g; var k := TextureRect.new(); k.texture = d; k.anchor_bottom = 1; k.anchor_right = .62; k.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; add_child(k)
	_sol.anchor_top = 0; _sol.anchor_bottom = 1; _sol.offset_left = 110; _sol.offset_top = 96; _sol.offset_bottom = -60; _sol.custom_minimum_size.x = 430; _sol.add_theme_constant_override("separation", 6); add_child(_sol)
	_sol.add_child(_yaz("BASKIN", 132, Menu.YAZI, _fk)); _sol.add_child(_yaz("Taşhan ve Haliç  ·  Bomba", 30, Menu.TURUNCU)); var ara := Control.new(); ara.custom_minimum_size.y = 46; _sol.add_child(ara)
	for q in [["OYNA", _ac.bind("bot")], ["ODA KUR", _ac.bind("kur")], ["KODLA GİR", _ac.bind("gir")], ["TALİM ALANI", func(): _gec("res://talim.tscn")], ["HARİTAYI GEZ", _ac.bind("gez")], ["SİLAHLARIM", func(): _kapa(); _sol.visible = false; cep.ac()], ["AYARLAR", func(): _kapa(); menu.ac(true)], ["ÇIKIŞ", func(): Derle.cik(get_tree())]]: _sol.add_child(_buyuk(q[0], q[1]))
	Muzik.cal("m_menu", .8, 1.6, true); _panel(); add_child(menu); cep.ses = ses; add_child(cep); cep.kapandi.connect(func(): _sol.visible = true); menu.degisti.connect(func(): Ayarlar.uygula(get_viewport())); _ara.ara(); add_child(_ara)
	if Ag.su: Ag.su.kapat()
	if Bulus.su: Bulus.su.kapat()
	if Oyun.son_ileti: _ac("gir"); _bilgi(Oyun.son_ileti, true); Oyun.son_ileti = ""
	var gu := Guncel.new(); gu.anchor_left = 1; gu.anchor_right = 1; gu.anchor_top = 1; gu.anchor_bottom = 1; gu.grow_horizontal = GROW_DIRECTION_BEGIN; gu.grow_vertical = GROW_DIRECTION_BEGIN; gu.offset_right = -30; gu.offset_bottom = -62; add_child(gu)
	var s := _yaz("Sürüm %d" % Guncel.NO, 20, Color(Menu.YAZI, .45)); s.anchor_left = 1; s.anchor_right = 1; s.anchor_top = 1; s.anchor_bottom = 1; s.grow_horizontal = GROW_DIRECTION_BEGIN; s.grow_vertical = GROW_DIRECTION_BEGIN; s.offset_right = -30; s.offset_bottom = -20; add_child(s)
func _yaz(s: String, b: int, r := Menu.YAZI, f: Font = null) -> Label:
	var l := Label.new(); l.text = s; l.add_theme_font_size_override("font_size", b); l.add_theme_color_override("font_color", r)
	if f: l.add_theme_font_override("font", f)
	return l
func _buyuk(ad: String, is_: Callable) -> Button:
	var b := Button.new(); b.text = ad; b.alignment = HORIZONTAL_ALIGNMENT_LEFT; b.add_theme_font_override("font", _fk); b.add_theme_font_size_override("font_size", 41); b.custom_minimum_size.y = 58; var bos := StyleBoxEmpty.new(); bos.content_margin_left = 4
	for q in ["normal", "focus", "pressed"]: b.add_theme_stylebox_override(q, bos)
	var u := StyleBoxFlat.new(); u.bg_color = Color(1, 1, 1, .06); u.border_color = Menu.TURUNCU; u.border_width_left = 5; u.content_margin_left = 20; b.add_theme_stylebox_override("hover", u); b.add_theme_color_override("font_hover_color", Color.WHITE); b.add_theme_color_override("font_color", Color(Menu.YAZI, .82))
	b.mouse_entered.connect(func(): ses.cal("tikla", .18, 1.5)); b.pressed.connect(func(): ses.cal("tikla", .5); is_.call()); return b
func _gec(y: String) -> void: get_tree().change_scene_to_file(y)
# ---- sağdaki pencere: botlarla maç, oda kurma, kodla girme ----
var _tur := ""
var _k := VBoxContainer.new() # pencerenin içi
var _dur: Label # bağlantı bilgisi
var _bas: Button
var _kod: LineEdit
var _liste: VBoxContainer # aynı ağdaki odalar
var _liste_x := ""
var _ara := Bulus.new()
var _mesgul := false
func _panel() -> void:
	var s := StyleBoxFlat.new(); s.bg_color = Color(.045, .05, .065, .90); s.set_content_margin_all(38); s.border_color = Menu.TURUNCU; s.border_width_top = 4; _pan.add_theme_stylebox_override("panel", s); _pan.anchor_left = 1; _pan.anchor_right = 1; _pan.anchor_top = .5; _pan.anchor_bottom = .5; _pan.offset_right = -110; _pan.grow_horizontal = GROW_DIRECTION_BEGIN; _pan.grow_vertical = GROW_DIRECTION_BOTH; _pan.custom_minimum_size = Vector2(760, 0); _pan.visible = false; add_child(_pan)
	_k.add_theme_constant_override("separation", 14); _pan.add_child(_k)
func _kapa() -> void:
	if _mesgul: _vazgec()
	_tur = ""; _pan.visible = false
func _ac(tur: String) -> void: # aynı düğmeye ikinci basış kapatır
	if _tur == tur: _kapa(); return
	_kapa(); _tur = tur; _pan.visible = true
	for c in _k.get_children(): _k.remove_child(c); c.queue_free()
	_k.add_child(_yaz({"bot": "BOTLARLA BOMBA MAÇI", "kur": "ARKADAŞLARLA BOMBA MAÇI", "gir": "ARKADAŞININ ODASINA GİR", "gez": "HARİTAYI TEK BAŞINA GEZ"}[tur], 44, Menu.YAZI, _fk))
	if tur != "gez": _ad_satiri()
	if tur == "gir": _gir_ici()
	elif tur == "gez": _harita_satiri()
	else:
		_harita_satiri(); _secmeli("Botlar", "zorluk", ZOR, [1, 2, 3, 4]); _secmeli("Takımın", "taraf", ["Saldırı", "Savunma", "Rastgele"], ["A", "S", "?"]); _secmeli("Kişi", "kisi", ["1'e 1", "2'ye 2", "3'e 3", "4'e 4", "5'e 5"], [1, 2, 3, 4, 5]); _secmeli("Uzunluk", "hedef", ["5 tur alan", "8 tur alan", "13 tur alan"], [5, 8, 13])
		if tur == "kur": _secmeli("Boş yerler", "bot", ["Botlar gelsin", "Boş kalsın"], [true, false]); _secmeli("Modem", "modem", ["Dokunma", "Geçici kapı aç"], [false, true], "Arkadaşın odaya giremezse dene. Oda kapanınca kapı da kapanır")
	_bas = Button.new(); _bas.text = {"bot": "BAŞLA", "kur": "ODAYI AÇ", "gir": "GİR", "gez": "GEZ"}[tur]; _bas.add_theme_font_override("font", _fk); _bas.add_theme_font_size_override("font_size", 38); _bas.custom_minimum_size.y = 74; var t := StyleBoxFlat.new(); t.bg_color = Color(Menu.TURUNCU, .92); t.set_corner_radius_all(3); _bas.add_theme_stylebox_override("normal", t); var u: StyleBoxFlat = t.duplicate(); u.bg_color = Menu.TURUNCU.lightened(.14); _bas.add_theme_stylebox_override("hover", u); _bas.pressed.connect(_basla); _k.add_child(_bas)
	_dur = _yaz("", 23, Color(Menu.YAZI, .75)); _dur.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; _dur.visible = false; _k.add_child(_dur)
	if tur == "gir": _liste = VBoxContainer.new(); _liste.add_theme_constant_override("separation", 8); _k.add_child(_liste); _liste_x = "-"; _liste_ciz()
func _satir(ad: String, c: Control) -> void:
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 8); var l := _yaz(ad, 25, Color(Menu.YAZI, .75)); l.custom_minimum_size.x = 150; h.add_child(l); c.size_flags_horizontal = SIZE_EXPAND_FILL; h.add_child(c); _k.add_child(h)
func _ad_satiri() -> void:
	var a := LineEdit.new(); a.text = "" if Ayarlar.d.ad == "Oyuncu" else Ayarlar.d.ad; a.placeholder_text = "Adını yaz"; a.max_length = 16; a.custom_minimum_size.y = 50; a.text_changed.connect(func(x): Ayarlar.d.ad = Ayarlar.ad_duzelt(x); Ayarlar.kaydet()); _satir("Adın", a)
func _secmeli(ad: String, anahtar: String, L: Array, D: Array, ipucu := "") -> void: # yan yana seçenek düğmeleri
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 8); var G := ButtonGroup.new()
	for i in L.size():
		var b := Button.new(); b.text = L[i]; b.toggle_mode = true; b.button_group = G; b.tooltip_text = ipucu; b.size_flags_horizontal = SIZE_EXPAND_FILL; b.custom_minimum_size.y = 50; b.button_pressed = Ayarlar.d.mac[anahtar] == D[i]; b.pressed.connect(func(): Ayarlar.d.mac[anahtar] = D[i]; Ayarlar.kaydet(); ses.cal("tikla", .4, 1.2)); h.add_child(b)
	_satir(ad, h)
func _harita_satiri() -> void: _secmeli("Harita", "harita", Haritalar.acik().map(func(a): return Haritalar.HEPSI[a].ad), Haritalar.acik())
func _gir_ici() -> void:
	_secmeli("Takımın", "taraf", ["Saldırı", "Savunma", "Rastgele"], ["A", "S", "?"])
	_kod = LineEdit.new(); _kod.text = Ayarlar.d.kod; _kod.placeholder_text = "Oda kodu"; _kod.max_length = 45; _kod.alignment = HORIZONTAL_ALIGNMENT_CENTER; _kod.add_theme_font_override("font", _fk); _kod.add_theme_font_size_override("font_size", 64); _kod.custom_minimum_size.y = 96; _kod.select_all_on_focus = true
	_kod.text_changed.connect(func(x: String): var c := _kod.caret_column; if not x.contains("."): _kod.text = x.to_upper(); _kod.caret_column = c); _kod.text_submitted.connect(func(_x): if not _mesgul: _basla()); _k.add_child(_kod); _kod.grab_focus.call_deferred()
func _bilgi(x: String, hata := false) -> void:
	if _dur: _dur.text = x; _dur.visible = x != ""; _dur.add_theme_color_override("font_color", Color(1, .55, .45) if hata else Color(Menu.YAZI, .75))
func _liste_ciz() -> void: # aynı ağdaki odalar kendiliğinden görünür
	var L := {}
	for k in _ara.odalar: var o: Dictionary = _ara.odalar[k]; if not L.has(o.kod) or k.begins_with("127."): L[o.kod] = [k, o]
	var x := str(L.values().map(func(q): return [q[0], q[1].ad, q[1].var, q[1].en])); if x == _liste_x: return
	_liste_x = x
	for c in _liste.get_children(): c.queue_free()
	_liste.add_child(_yaz("Aynı ağdaki odalar" if L else "Aynı ağda açık oda görünmüyor", 22, Color(Menu.YAZI, .5)))
	for q in L.values(): var b := Button.new(); b.text = "%s   %d/%d   %s" % [q[1].ad, q[1].var, q[1].en, q[1].kod]; b.custom_minimum_size.y = 52; b.pressed.connect(func(): if not _mesgul: _gir(q[0])); _liste.add_child(b)
func _basla() -> void:
	ses.cal("tikla", .5)
	if _mesgul: _vazgec(); return
	match _tur:
		"bot": _gec("res://oyun.tscn")
		"gez": _gec("res://tashan.tscn")
		"kur":
			_mesgul = true; _bas.text = "VAZGEÇ"; var m: Dictionary = Ayarlar.d.mac; var b := Bulus.kur(get_tree()); b.modem = m.modem; b.durum.connect(_bilgi); b.olmadi.connect(_olmadi); b.acildi.connect(_gec.bind("res://oyun.tscn")); b.sahip_ol(Ayarlar.d.ad, {"harita": m.harita, "kisi": m.kisi, "hedef": m.hedef, "zorluk": m.zorluk, "bot": m.bot})
		"gir":
			var x := _kod.text.strip_edges(); if x == "": _bilgi("Arkadaşının verdiği 5 harfli kodu yaz", true); return
			Ayarlar.d.kod = x; Ayarlar.kaydet(); _gir(x)
func _gir(x: String) -> void:
	_mesgul = true; _bas.text = "VAZGEÇ"; var b := Bulus.kur(get_tree()); b.durum.connect(_bilgi); b.olmadi.connect(_olmadi); b.girildi.connect(_gec.bind("res://oyun.tscn")); b.konuk_ol(Ayarlar.d.ad, x)
func _vazgec() -> void: _olmadi("")
func _olmadi(x: String) -> void:
	_mesgul = false; _bilgi(x, true)
	if _bas: _bas.text = {"kur": "ODAYI AÇ", "gir": "GİR"}.get(_tur, "BAŞLA")
	if Bulus.su: Bulus.su.kapat()
	if Ag.su: Ag.su.kapat()
func _process(dt: float) -> void: # arka plan çok yavaş yaklaşır, fareyle hafifçe kayar
	if _tur == "gir": _liste_ciz()
	_t += dt; var o := 1.035 + .02 * sin(_t * .10); var m := (get_viewport().get_mouse_position() / get_viewport_rect().size - Vector2(.5, .5)).clamp(Vector2(-.5, -.5), Vector2(.5, .5)); _res.pivot_offset = _res.size / 2; _res.scale = Vector2.ONE * o; _res.position = _res.position.lerp(-m * 18, 1 - exp(-dt * 3))
