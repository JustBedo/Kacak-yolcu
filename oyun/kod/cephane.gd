class_name Cephane
extends Control
# Ana menüdeki "Silahlarım" sayfası: dönen silah, kaplama, desenin yeri ve aşınma. Seçim Ayarlar.d.kap'a yazılır, odaya girerken herkese gider
signal kapandi
var ses: Ses
var _s := "kurt" # seçili silah
var _f: FontFile = load("res://yazi/BarlowCondensed-SemiBold.ttf")
var _fk: FontFile = load("res://yazi/BarlowCondensed-Bold.ttf")
var _vp := SubViewport.new()
var _yer := SubViewportContainer.new()
var _don := Node3D.new()
var _ic := Node3D.new()
var _kam := Camera3D.new()
var _parca: Array[MeshInstance3D] = []
var _mal := {} # model -> değiştirilebilen malzeme
var _yaw := 0.0
var _pitch := 0.0
var _uz := 1.0 # yakınlık: tekerlek
var _uzh := 1.0
var _hiz := Vector2.ZERO
var _tut := false
var _bos := 9.0 # son dokunuştan beri geçen süre: boşta kendi kendine salınır
var _sl := {} # silah -> [düğme, kaplama yazısı]
var _kl: Array[Button] = []
var _baslik: Label
var _alt: Label
var _des: HSlider
var _asi: HSlider
var _kay := false # sürgüler koddan ayarlanıyor
func _init() -> void:
	set_anchors_preset(PRESET_FULL_RECT); visible = false; theme = Menu.tema(_f); mouse_filter = MOUSE_FILTER_STOP
func _yaz(s: String, b: int, r := Menu.YAZI, f: Font = null) -> Label:
	var l := Label.new(); l.text = s; l.add_theme_font_size_override("font_size", b); l.add_theme_color_override("font_color", r); l.mouse_filter = MOUSE_FILTER_IGNORE
	if f: l.add_theme_font_override("font", f)
	return l
static func _kutu(r: Color, kenar := Color(0, 0, 0, 0), kal := 0) -> StyleBoxFlat: var s := StyleBoxFlat.new(); s.bg_color = r; s.set_corner_radius_all(3); s.border_color = kenar; s.set_border_width_all(kal); s.set_content_margin_all(8); return s
func _ready() -> void:
	var kr := ColorRect.new(); kr.color = Color(.028, .032, .042, .93); kr.set_anchors_preset(PRESET_FULL_RECT); kr.mouse_filter = MOUSE_FILTER_IGNORE; add_child(kr)
	# ortada silah
	_yer.set_anchors_preset(PRESET_FULL_RECT); _yer.stretch = true; _yer.offset_left = 330; _yer.offset_right = -430; _yer.offset_top = 90; _yer.offset_bottom = -130; _yer.gui_input.connect(_fare); add_child(_yer); _vp.own_world_3d = true; _vp.transparent_bg = true; _vp.msaa_3d = Viewport.MSAA_4X; _vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; _yer.add_child(_vp)
	var o := WorldEnvironment.new(); var e := Environment.new(); var g := Sky.new(); var m := PanoramaSkyMaterial.new(); m.panorama = load("res://doku/studyo.hdr"); g.sky_material = m; g.radiance_size = Sky.RADIANCE_SIZE_256; e.background_mode = Environment.BG_COLOR; e.background_color = Color(0, 0, 0, 0); e.sky = g; e.ambient_light_source = Environment.AMBIENT_SOURCE_SKY; e.reflected_light_source = Environment.REFLECTION_SOURCE_SKY; e.ambient_light_energy = .8; e.tonemap_mode = Environment.TONE_MAPPER_AGX; e.tonemap_exposure = 1.15; o.environment = e; _vp.add_child(o)
	for q in [[-42, -28, 1.5, Color(1, .96, .90), true], [-14, 128, .8, Color(.74, .85, 1), false]]: var l := DirectionalLight3D.new(); l.rotation_degrees = Vector3(q[0], q[1], 0); l.light_energy = q[2]; l.light_color = q[3]; l.shadow_enabled = q[4]; l.directional_shadow_max_distance = 6; l.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL; l.shadow_bias = .02; _vp.add_child(l)
	_vp.add_child(_don); _don.add_child(_ic); _vp.add_child(_kam); _kam.fov = 24; _kam.near = .05; _kam.far = 20
	# solda silahlar
	var b := _yaz("SİLAHLARIM", 50, Menu.YAZI, _fk); b.position = Vector2(48, 24); add_child(b); var v := VBoxContainer.new(); v.size_flags_horizontal = SIZE_EXPAND_FILL; v.add_theme_constant_override("separation", 6); var kd := ScrollContainer.new(); kd.anchor_bottom = 1; kd.offset_left = 48; kd.offset_top = 104; kd.offset_right = 344; kd.offset_bottom = -104; kd.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED; kd.follow_focus = true; add_child(kd); kd.add_child(v); var G := ButtonGroup.new()
	for a in Kaplama.silahlar():
		var d := Button.new(); d.name = "s_" + a; d.toggle_mode = true; d.button_group = G; d.custom_minimum_size = Vector2(282, 66); d.pressed.connect(func(): _tikla(); _silah(a)); v.add_child(d); _bicim(d)
		var i := TextureRect.new(); var y := "res://doku/i_%s.png" % Ayar.model(a); i.texture = load(y) if ResourceLoader.exists(y) else null; i.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; i.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED; i.position = Vector2(12, 12); i.size = Vector2(104, 42); i.modulate = Color(1, 1, 1, .9); i.mouse_filter = MOUSE_FILTER_IGNORE; d.add_child(i)
		var n := _yaz(Ayar.silah(a).ad, 25, Menu.YAZI, _fk); n.position = Vector2(130, 6); d.add_child(n); var k := _yaz("", 18, Color(Menu.TURUNCU, .95)); k.position = Vector2(130, 36); d.add_child(k); _sl[a] = [d, k]
	# sağda kaplamalar
	var p := VBoxContainer.new(); p.anchor_left = 1; p.anchor_right = 1; p.anchor_bottom = 1; p.offset_left = -400; p.offset_right = -48; p.offset_top = 38; p.add_theme_constant_override("separation", 10); add_child(p); p.add_child(_yaz("Kaplama", 26, Color(Menu.YAZI, .75))); var gr := GridContainer.new(); gr.columns = 2; gr.add_theme_constant_override("h_separation", 8); gr.add_theme_constant_override("v_separation", 8); p.add_child(gr); var K := ButtonGroup.new()
	var opak := ShaderMaterial.new(); opak.shader = load("res://golge/opak.gdshader") # desenin alfası metal payıdır, saydamlık değil
	for i in Kaplama.L.size():
		var q: Dictionary = Kaplama.L[i]; var d := Button.new(); d.name = "k_%d" % i; d.toggle_mode = true; d.button_group = K; d.custom_minimum_size = Vector2(172, 84); d.clip_contents = true; d.tooltip_text = q.yaz; d.pressed.connect(func(): _tikla(); _sec(i, -1, -1)); gr.add_child(d)
		if q.has("d"): var t := TextureRect.new(); var at := AtlasTexture.new(); at.atlas = Malzeme.doku("k_" + q.d); at.region = Rect2(120, 260, 820, 400) if q.kare > 0 else Rect2(0, 0, 1024, 500); t.texture = at; t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; t.set_anchors_preset(PRESET_FULL_RECT); t.offset_left = 3; t.offset_top = 3; t.offset_right = -3; t.offset_bottom = -3; t.mouse_filter = MOUSE_FILTER_IGNORE; t.material = opak; d.add_child(t)
		var s := ColorRect.new(); s.color = Color(.02, .025, .03, .78); s.anchor_top = 1; s.anchor_bottom = 1; s.anchor_right = 1; s.offset_top = -30; s.offset_left = 3; s.offset_right = -3; s.offset_bottom = -3; s.mouse_filter = MOUSE_FILTER_IGNORE; d.add_child(s); var n := _yaz(q.ad, 20); n.position = Vector2(8, 0); s.add_child(n); _bicim(d); _kl.append(d)
	_des = _surgu(p, "Desenin yeri", 99); _asi = _surgu(p, "Aşınma", 100)
	var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 8); p.add_child(h)
	for q in [["Rastgele", func(): _sec(randi_range(1, Kaplama.L.size() - 1), randi() % 100, int(pow(randf(), 1.6) * 70))], ["Hepsine uygula", _hepsine]]: var d := Button.new(); d.text = q[0]; d.size_flags_horizontal = SIZE_EXPAND_FILL; d.custom_minimum_size.y = 48; d.pressed.connect(func(): _tikla(); q[1].call()); h.add_child(d)
	# altta adı
	var a := VBoxContainer.new(); a.anchor_left = 0; a.anchor_right = 1; a.anchor_top = 1; a.anchor_bottom = 1; a.offset_left = 330; a.offset_right = -430; a.offset_top = -142; a.offset_bottom = -30; a.mouse_filter = MOUSE_FILTER_IGNORE; a.add_theme_constant_override("separation", 0); add_child(a)
	_baslik = _yaz("", 46, Menu.YAZI, _fk); _alt = _yaz("", 24, Color(Menu.YAZI, .66)); var ip := _yaz("Döndürmek için sürükle, yaklaşmak için tekerleği çevir", 19, Color(Menu.YAZI, .38))
	for l in [_baslik, _alt, ip]: l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; a.add_child(l)
	var ge := Button.new(); ge.text = "Geri"; ge.custom_minimum_size = Vector2(282, 54); ge.anchor_top = 1; ge.anchor_bottom = 1; ge.offset_left = 48; ge.offset_top = -84; ge.offset_bottom = -30; ge.offset_right = 330; ge.pressed.connect(kapat); add_child(ge)
func _bicim(b: Button) -> void: # seçili düğme turuncu çerçeveli
	b.add_theme_stylebox_override("normal", _kutu(Color(1, 1, 1, .045))); b.add_theme_stylebox_override("hover", _kutu(Color(1, 1, 1, .11), Color(1, 1, 1, .25), 2)); b.add_theme_stylebox_override("focus", _kutu(Color(0, 0, 0, 0)))
	for q in ["pressed", "hover_pressed"]: b.add_theme_stylebox_override(q, _kutu(Color(Menu.TURUNCU, .20), Menu.TURUNCU, 3))
func _surgu(p: Control, ad: String, en: int) -> HSlider:
	var h := HBoxContainer.new(); h.custom_minimum_size.y = 40; h.add_theme_constant_override("separation", 12); var l := _yaz(ad, 23, Color(Menu.YAZI, .8)); l.custom_minimum_size.x = 112; h.add_child(l); var s := HSlider.new(); s.max_value = en; s.step = 1; s.size_flags_horizontal = SIZE_EXPAND_FILL; s.size_flags_vertical = SIZE_SHRINK_CENTER; s.custom_minimum_size.y = 30; h.add_child(s); var d := _yaz("0", 23, Menu.TURUNCU, _fk); d.custom_minimum_size.x = 34; d.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT; h.add_child(d); p.add_child(h)
	s.value_changed.connect(func(v): d.text = str(int(v)); if not _kay: _sec(-1, int(_des.value), int(_asi.value))); return s
func _tikla() -> void: if ses: ses.cal("tikla", .4, 1.2)
var _hazir := false
func ac() -> void:
	visible = true; _vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS; _vp.disable_3d = not _hazir
	for a in _sl: _yazi(a)
	_silah(_s)
	if not _hazir: await Derle.basla(get_tree()); await Derle.bekle(get_tree()); _hazir = true; _vp.disable_3d = false # ilk açılışta silah, programları bitince görünür
func kapat() -> void:
	if not visible: return
	visible = false; _vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; Ayarlar.kaydet(); kapandi.emit()
func _yazi(a: String) -> void: _sl[a][1].text = Kaplama.L[Kaplama.coz(Ayarlar.d.kap.get(a, 0))[0]].ad
func _silah(a: String) -> void:
	_s = a; _sl[a][0].set_pressed_no_signal(true)
	for o in _parca: _ic.remove_child(o); o.queue_free()
	_parca.clear(); var m := Ayar.model(a); var kut := AABB()
	for g in Ayar.bilgi(m).gruplar: var o := MeshInstance3D.new(); o.name = g; o.mesh = Depo.orgu(m, g); _ic.add_child(o); _parca.append(o); kut = o.mesh.get_aabb() if _parca.size() == 1 else kut.merge(o.mesh.get_aabb())
	_ic.position = -kut.get_center(); _don.scale = Vector3.ONE / maxf(kut.size.z, kut.size.y * 1.9); _yaw = deg_to_rad(-90); _pitch = deg_to_rad(10); _uz = 1; _uzh = 1; _hiz = Vector2.ZERO; _bos = 9; _goster()
func _goster() -> void: # seçili kaplamayı silaha ve düğmelere işler
	var k: int = Ayarlar.d.kap.get(_s, 0); var c := Kaplama.coz(k); var m := Ayar.model(_s); var q: Dictionary = Kaplama.L[c[0]]
	if k:
		if not _mal.has(m): _mal[m] = Kaplama.yeni(m, false)
		Kaplama.ayarla(_mal[m], m, k)
	for o in _parca:
		if k and Kaplama.boyali(m, o.name): for i in o.mesh.get_surface_count(): o.set_surface_override_material(i, _mal[m])
		else: Malzeme.ver(o)
	_kay = true; _des.value = c[1]; _asi.value = c[2]; _kay = false; _des.editable = k > 0; _asi.editable = k > 0; _des.get_parent().modulate.a = 1.0 if k else .35; _asi.get_parent().modulate.a = 1.0 if k else .35
	_kl[c[0]].set_pressed_no_signal(true); var ad: String = Ayar.silah(_s).ad; _baslik.text = MacGosterge.buyuk("%s  ·  %s" % [ad, q.ad] if k else ad); _alt.text = q.yaz; _yazi(_s)
func _sec(no: int, des: int, asi: int) -> void: # -1: olduğu gibi kalsın
	var c := Kaplama.coz(Ayarlar.d.kap.get(_s, 0)); var k := Kaplama.kod(no if no >= 0 else c[0], des if des >= 0 else c[1], asi if asi >= 0 else c[2])
	if k: Ayarlar.d.kap[_s] = k
	else: Ayarlar.d.kap.erase(_s)
	_goster()
func _hepsine() -> void:
	var k: int = Ayarlar.d.kap.get(_s, 0)
	for a in _sl:
		if k: Ayarlar.d.kap[a] = k
		else: Ayarlar.d.kap.erase(a)
		_yazi(a)
func _fare(ev: InputEvent) -> void:
	if ev is InputEventMouseButton:
		if ev.button_index == MOUSE_BUTTON_LEFT: _tut = ev.pressed; _bos = 0
		elif ev.pressed and ev.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]: _uzh = clampf(_uzh * (1.12 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1 / 1.12), .8, 3.2); _bos = 0
	elif ev is InputEventMouseMotion and _tut: _hiz = ev.relative * .0085; _yaw += _hiz.x; _pitch = clampf(_pitch + _hiz.y, -1.3, 1.3); _bos = 0
func _unhandled_input(ev: InputEvent) -> void:
	if visible and ev is InputEventKey and ev.pressed and ev.keycode == KEY_ESCAPE: kapat(); get_viewport().set_input_as_handled()
func _process(dt: float) -> void:
	if not visible: return
	_bos += dt; _uz = lerpf(_uz, _uzh, 1 - exp(-dt * 10))
	if not _tut: _hiz *= exp(-dt * 5); _yaw += _hiz.x; _pitch = clampf(_pitch + _hiz.y, -1.3, 1.3)
	var s := smoothstep(2.0, 5.0, _bos); var t := Time.get_ticks_msec() / 1000.0; _don.rotation = Vector3(_pitch + s * .03 * sin(t * .5), _yaw + s * .22 * sin(t * .42), 0); _don.basis = Basis(Vector3.RIGHT, _don.rotation.x) * Basis(Vector3.UP, _don.rotation.y) * Basis.from_scale(_don.scale)
	var en := _yer.size.x / maxf(1, _yer.size.y); _kam.position = Vector3(0, 0, .56 / tan(deg_to_rad(_kam.fov) / 2) / minf(en, 1.6) / _uz)
