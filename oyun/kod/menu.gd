class_name Menu
extends Control
# Duraklatma ve ayarlar: üstte sekmeler, altta düğmeler. Oyun arkada sürer
signal kapandi
signal degisti
const TURUNCU := Color(.93, .47, .18)
const YAZI := Color(.95, .94, .91)
const SEKME := {"oda": "Oda", "genel": "Genel", "goruntu": "Görüntü", "ses": "Ses", "tus": "Tuşlar", "nisan": "Nişangâh"}
var _f: FontFile = load("res://yazi/BarlowCondensed-SemiBold.ttf")
var _fk: FontFile = load("res://yazi/BarlowCondensed-Bold.ttf")
var _ana := false
var baslik := "DURAKLATILDI"
var silahlar: Callable # duraklatma penceresinden açılan kaplama sayfası
var ek: Callable # oyun sahnesinin ekleyeceği satırlar (oda kodu, takım ...)
var onay: Callable # maçtan çıkarken sorulacak uyarı, boşsa sorulmaz
var _bas: Label
var _ust := HBoxContainer.new() # sekme düğmeleri
var _ic := HBoxContainer.new() # sekmenin içi: yan yana sütunlar
var _alt := HBoxContainer.new()
var _k: VBoxContainer # satırların eklendiği sütun
var _sek := "genel"
func _init() -> void:
	set_anchors_preset(PRESET_FULL_RECT); visible = false; theme = tema(_f); _kur()
static func tema(f: Font) -> Theme:
	var t := Theme.new(); t.default_font = f; t.default_font_size = 24
	for q in [["Button", "normal", Color(1, 1, 1, .05)], ["Button", "hover", Color(1, 1, 1, .13)], ["Button", "pressed", Color(TURUNCU, .85)], ["Button", "focus", Color(1, 1, 1, 0)], ["OptionButton", "normal", Color(1, 1, 1, .07)], ["OptionButton", "hover", Color(1, 1, 1, .15)], ["OptionButton", "focus", Color(1, 1, 1, 0)]]: var b := StyleBoxFlat.new(); b.bg_color = q[2]; b.set_content_margin_all(12); b.content_margin_left = 18; b.set_corner_radius_all(3); t.set_stylebox(q[1], q[0], b)
	t.set_color("font_color", "Button", YAZI); t.set_color("font_color", "Label", YAZI); return t
func _kur() -> void:
	var kr := ColorRect.new(); kr.color = Color(.03, .035, .045, .66); kr.set_anchors_preset(PRESET_FULL_RECT); add_child(kr)
	var p := PanelContainer.new(); var s := StyleBoxFlat.new(); s.bg_color = Color(.055, .06, .075, .95); s.set_content_margin_all(40); s.content_margin_top = 26; s.border_color = TURUNCU; s.border_width_top = 4; p.add_theme_stylebox_override("panel", s); p.custom_minimum_size = Vector2(1300, 770)
	p.set_anchors_preset(PRESET_CENTER); p.grow_horizontal = GROW_DIRECTION_BOTH; p.grow_vertical = GROW_DIRECTION_BOTH; add_child(p)
	var v := VBoxContainer.new(); v.add_theme_constant_override("separation", 22); p.add_child(v); var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 44); v.add_child(h); _bas = _yaz("", 44, YAZI, _fk); h.add_child(_bas); _ust.add_theme_constant_override("separation", 6); h.add_child(_ust)
	var c := ColorRect.new(); c.color = Color(1, 1, 1, .09); c.custom_minimum_size.y = 2; v.add_child(c); _ic.size_flags_vertical = SIZE_EXPAND_FILL; _ic.add_theme_constant_override("separation", 56); v.add_child(_ic); _alt.add_theme_constant_override("separation", 14); v.add_child(_alt)
# ---- satırlar ----
func _yaz(s: String, b: int, r := YAZI, f: Font = null) -> Label:
	var l := Label.new(); l.text = s; l.add_theme_font_size_override("font_size", b); l.add_theme_color_override("font_color", r)
	if f: l.add_theme_font_override("font", f)
	return l
func dugme(ad: String, is_: Callable, en := 200.0) -> Button: var b := Button.new(); b.text = ad; b.custom_minimum_size = Vector2(en, 54); b.pressed.connect(is_); return b
func _sutun(en: float) -> VBoxContainer: _k = VBoxContainer.new(); _k.custom_minimum_size.x = en; _k.add_theme_constant_override("separation", 13); _ic.add_child(_k); return _k
func _not(s: String) -> void: var l := _yaz(s, 21, Color(YAZI, .55)); l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; l.custom_minimum_size.x = _k.custom_minimum_size.x; _k.add_child(l)
func _satir(ad: String, c: Control, deger: Control = null) -> void:
	var h := HBoxContainer.new(); h.custom_minimum_size.y = 46; h.add_theme_constant_override("separation", 20); var l := _yaz(ad, 24, Color(YAZI, .86)); l.custom_minimum_size.x = 230; h.add_child(l); c.size_flags_horizontal = SIZE_EXPAND_FILL; c.size_flags_vertical = SIZE_SHRINK_CENTER; h.add_child(c)
	if deger: deger.custom_minimum_size.x = 84; h.add_child(deger)
	_k.add_child(h)
# elle: değer kutuya da yazılabilir
func _surgu(ad: String, D: Dictionary, k: String, a: float, b: float, adim: float, bicim: Callable, elle := false) -> void:
	var s := HSlider.new(); s.min_value = a; s.max_value = b; s.step = adim; s.allow_greater = elle; s.value = D[k]; s.custom_minimum_size.y = 30
	if elle:
		var e := LineEdit.new(); e.text = bicim.call(D[k]); e.max_length = 6; e.alignment = HORIZONTAL_ALIGNMENT_RIGHT; e.select_all_on_focus = true; e.add_theme_font_override("font", _fk); e.add_theme_color_override("font_color", TURUNCU)
		var al := func(_x = "") -> void:
			var x := e.text.replace(",", ".")
			if x.is_valid_float(): s.value = clampf(x.to_float(), a, b * 2)
			e.text = bicim.call(s.value)
		e.text_submitted.connect(func(x): al.call(x); e.release_focus()); e.focus_exited.connect(al); s.value_changed.connect(func(v): D[k] = v; e.text = bicim.call(v); _uy()); _satir(ad, s, e)
	else:
		var d := _yaz(bicim.call(s.value), 24, TURUNCU, _fk); d.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT; s.value_changed.connect(func(v): D[k] = v; d.text = bicim.call(v); _uy()); _satir(ad, s, d)
func _secim(ad: String, D: Dictionary, k: String, L: Array, deger: Array) -> void: # açılır liste
	var o := OptionButton.new(); o.custom_minimum_size.y = 46
	for q in L: o.add_item(q)
	o.selected = maxi(0, deger.find(D[k])); o.item_selected.connect(func(i): D[k] = deger[i]; _uy()); _satir(ad, o)
func _yanyana(ad: String, D: Dictionary, k: String, L: Array, deger: Array) -> void: # az seçenek: yan yana düğmeler
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 6); var G := ButtonGroup.new()
	for i in L.size(): var b := dugme(L[i], func(): D[k] = deger[i]; _uy(), 0.0); b.custom_minimum_size.y = 46; b.toggle_mode = true; b.button_group = G; b.size_flags_horizontal = SIZE_EXPAND_FILL; b.button_pressed = D[k] == deger[i]; h.add_child(b)
	_satir(ad, h)
func _uy() -> void: Ayarlar.elle(); Ayarlar.kaydet(); degisti.emit()
static func yuzde(v: float) -> String: return "%d" % roundi(v * 100)
static func tam(v: float) -> String: return "%d" % roundi(v)
static func iki(v: float) -> String: return "%.2f" % v
# ---- açma, kapama, sekmeler ----
func ac(ana := false) -> void: # ana: ana menüden açıldı, yalnız ayarlar
	_ana = ana; _bas.text = "AYARLAR" if ana else baslik; var oda := ek.is_valid() and not ana and baslik == "ODA"
	for c in _ust.get_children() + _alt.get_children(): c.get_parent().remove_child(c); c.queue_free()
	for a in SEKME:
		if a == "oda" and not oda: continue
		var b := Button.new(); b.name = a; b.text = SEKME[a]; b.custom_minimum_size = Vector2(0, 54); b.add_theme_font_size_override("font_size", 27); b.pressed.connect(_sekme.bind(a)); _ust.add_child(b)
	for q in ([["Geri", kapat]] if ana else [["Devam", kapat]] + ([["Silahlarım", silahlar]] if silahlar.is_valid() else []) + [["Ana menü", _cik.bind(func(): get_tree().change_scene_to_file("res://ana.tscn"))], ["Oyundan çık", _cik.bind(func(): Derle.cik(get_tree()))]]): _alt.add_child(dugme(q[0], q[1], 220.0))
	_sekme("oda" if oda else "genel" if _sek == "oda" else _sek); visible = true; Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
var _emin := 0 # uyarıyı gördükten sonraki ikinci basış için
func _cik(is_: Callable) -> void: # oda sahibi çıkınca oda kapanır: önce sorulur
	var x: String = onay.call() if onay.is_valid() else ""
	if x == "" or Time.get_ticks_msec() < _emin: is_.call(); return
	_emin = Time.get_ticks_msec() + 4000; var l := _yaz(x, 24, Color(1, .6, .45)); l.size_flags_vertical = SIZE_SHRINK_CENTER; _alt.add_child(l); get_tree().create_timer(4).timeout.connect(func(): if is_instance_valid(l): l.queue_free())
func _sekme(a: String) -> void:
	_sek = a; _bekle = ""; _tus_k = null
	for c in _ic.get_children(): _ic.remove_child(c); c.queue_free()
	for b: Button in _ust.get_children():
		var sec := b.name == a
		for q in ["normal", "hover", "pressed", "focus"]: var s := StyleBoxFlat.new(); s.bg_color = Color(1, 1, 1, .07 if sec or q == "hover" else 0.0); s.content_margin_left = 20; s.content_margin_right = 20; s.border_width_bottom = 4; s.border_color = TURUNCU if sec else Color(1, 1, 1, 0); b.add_theme_stylebox_override(q, s)
		b.add_theme_color_override("font_color", YAZI if sec else Color(YAZI, .62))
	var D := Ayarlar.d
	match a:
		"oda": ek.call(_sutun(900))
		"genel":
			_sutun(720); _surgu("Fare duyarlığı", D, "duyarlik", .1, 6, .01, iki, true); _surgu("Dürbünde duyarlık", D, "durbun", .3, 2, .01, iki, true); _surgu("Görüş açısı", D, "fov", 80, 120, 1, tam); _yanyana("Kare sayısı", D, "fps", ["Göster", "Gizle"], [true, false])
			_sutun(400); _not("Duyarlık CS2 ile aynı ölçüdedir. CS2'deki sayını buraya yazarsan fare aynı uzaklığa döner."); _not("Görüş açısı yalnız çevreyi genişletir, elindeki silahın boyu değişmez.")
		"goruntu":
			_sutun(720); _yanyana("Görüntü kalitesi", D, "kalite", Ayarlar.KALITE, [0, 1, 2, 3]); _surgu("Çözünürlük oranı", D, "olcek", .5, 1, .01, yuzde); _surgu("Parlaklık", D, "parlak", .7, 1.5, .01, yuzde); _yanyana("Ekran", D, "tam", ["Pencere", "Tam ekran"], [false, true]); _yanyana("Dikey eşitleme", D, "vsync", ["Kapalı", "Açık"], [false, true]); _secim("Kare sınırı", D, "kare", ["Yok", "60", "120", "144", "165", "240"], [0, 60, 120, 144, 165, 240])
			_sutun(400); _not("Ekran kartın: %s" % RenderingServer.get_video_adapter_name()); _not("Oyun takılıyorsa önce kaliteyi bir basamak indir. Yetmezse çözünürlük oranını 75'e çek."); _not("Dikey eşitleme yırtılmayı önler ama fareyi biraz geciktirir.")
		"ses":
			var M := Array(AudioServer.get_input_device_list()); if not "Default" in M: M.push_front("Default")
			_sutun(720); _surgu("Ses", D, "ses", 0, 1, .01, yuzde); _surgu("Müzik", D, "muzik", 0, 1, .01, yuzde); _surgu("Çevre sesleri", D, "ortam", 0, 1.5, .01, yuzde); _surgu("Konuşma sesi", D, "konusma", 0, 1.5, .01, yuzde); _secim("Mikrofon", D, "mik", M.map(func(m): return "Varsayılan" if m == "Default" else m.left(40)), M)
			_sutun(400); _not("Çevre sesleri: şadırvan, rüzgâr, kuşlar, çarşı. Ayak seslerini daha iyi duymak için kısabilirsin."); _not("Konuşmak için %s tuşunu basılı tut." % Girdi.ad("konus"))
		"tus": _tus_ciz()
		"nisan": _nisan_ici()
func _nisan_ici() -> void:
	var n: Dictionary = Ayarlar.d.nis; _sutun(684); var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 6)
	for ad in Nisangah.HAZIR: var b := dugme(ad, func(): n.merge(Nisangah.VARS.merged(Nisangah.HAZIR[ad], true).merged({"renk": n.renk, "sayd": n.sayd}, true), true); _uy(); _sekme.call_deferred("nisan"), 0.0); b.custom_minimum_size.y = 44; b.add_theme_font_size_override("font_size", 21); b.size_flags_horizontal = SIZE_EXPAND_FILL; h.add_child(b)
	_k.add_child(h); var r := HBoxContainer.new(); r.add_theme_constant_override("separation", 8); var G := ButtonGroup.new()
	for i in Nisangah.RENK.size():
		var b := dugme("", func(): n.renk = i; _uy(), 0.0); b.custom_minimum_size.y = 38; b.toggle_mode = true; b.button_group = G; b.button_pressed = n.renk == i; b.size_flags_horizontal = SIZE_EXPAND_FILL
		for q in ["normal", "hover", "pressed"]: var s := StyleBoxFlat.new(); s.bg_color = Color(Nisangah.RENK[i], 1.0 if q == "pressed" else .55 if q == "hover" else .38); s.set_border_width_all(3 if q == "pressed" else 0); s.border_color = Color.WHITE; b.add_theme_stylebox_override(q, s)
		r.add_child(b)
	_satir("Renk", r); _surgu("Boy", n, "boy", 0, 24, 1, tam); _surgu("Orta boşluk", n, "ara", -2, 14, 1, tam); _surgu("Kalınlık", n, "kalin", 1, 6, 1, tam); _surgu("Görünürlük", n, "sayd", .3, 1, .01, yuzde)
	var c := HFlowContainer.new(); c.add_theme_constant_override("h_separation", 8); c.add_theme_constant_override("v_separation", 8)
	for q in [["nokta", "Orta nokta"], ["t", "Üst çizgi yok"], ["cerceve", "Koyu kenar"], ["oynar", "Koşarken açılır"]]: var b := dugme(q[1], func(): n[q[0]] = not n[q[0]]; _uy(), 164.0); b.custom_minimum_size.y = 44; b.add_theme_font_size_override("font_size", 21); b.toggle_mode = true; b.button_pressed = n[q[0]]; c.add_child(b)
	_k.add_child(c); _sutun(470); var o := Nisangah.Ornek.new(); o.custom_minimum_size = Vector2(470, 330); _k.add_child(o); _not("Örnek gerçek boyundadır. Hazır biçimlerden birini seçip üstünde oynayabilirsin.")
# ---- tuşlar: basınca yeni tuş beklenir ----
const TUSLAR := {"ileri": "İleri", "geri": "Geri", "sol": "Sola", "sag": "Sağa", "zipla": "Zıpla", "comel": "Çömel", "yuru": "Sessiz yürü", "doldur": "Doldur", "kullan": "Kullan, al", "birak": "Yere bırak", "onceki": "Son silah", "incele": "Silahı incele", "magaza": "Satın al", "skor": "Puanlar", "isaret": "İşaretle", "telsiz": "Telsiz", "konus": "Konuş", "yaz": "Yaz", "takimyaz": "Takımına yaz"}
var _bekle := "" # yeni tuşu beklenen iş
var _tus_k: GridContainer
func _tus_ciz() -> void:
	if _tus_k == null:
		_sutun(1200); _tus_k = GridContainer.new(); _tus_k.columns = 6; _tus_k.add_theme_constant_override("h_separation", 16); _tus_k.add_theme_constant_override("v_separation", 10); _k.add_child(_tus_k); _not("Değiştirmek için tuşun üstüne bas. 1-5 silah ve bomba seçer, F11 tam ekran yapar.")
		var b := dugme("Baştaki tuşlara dön", func(): Ayarlar.d.tuslar = {}; Girdi.kur(); _uy(); _tus_ciz.call_deferred(), 260.0); b.size_flags_horizontal = SIZE_SHRINK_BEGIN; _k.add_child(b)
	for c in _tus_k.get_children(): _tus_k.remove_child(c); c.queue_free()
	for a in TUSLAR:
		var l := _yaz(TUSLAR[a], 23, Color(YAZI, .8)); l.custom_minimum_size.x = 170; _tus_k.add_child(l); var b := dugme("Tuşa bas" if _bekle == a else Girdi.ad(a), func(): _bekle = a; _tus_ciz.call_deferred(), 180.0); b.custom_minimum_size.y = 46; b.add_theme_font_size_override("font_size", 22); b.focus_mode = FOCUS_NONE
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
func kapat() -> void:
	_bekle = ""; visible = false; kapandi.emit()
	if not _ana: Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
