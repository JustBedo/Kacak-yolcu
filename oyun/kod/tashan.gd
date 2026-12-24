class_name Tashan
extends Talim
# Taşhan: harita, yükleme ekranı, doğuş yeri ve gezinen adamlar. Maç kuralları gelene kadar serbest dolaşılır
const PARCA := ["han", "sokak", "esya"]
# ad, yer, bakış yönü (derece, 0 kuzey, artı sola)
const YERLER := [["Saldırı doğuşu", Vector3(31.7, .05, 58.3), -52.0], ["Orta sokak", Vector3(38.6, .05, 53), 0.0], ["Çarşı", Vector3(45.4, 1.85, 27), 50.0], ["Han avlusu", Vector3(24.6, 1.85, 24.6), 45.0], ["Çınar Meydanı", Vector3(52.2, 1.85, 13.8), -65.0], ["Balkon", Vector3(58, 3.65, 18), 0.0], ["A uzun", Vector3(68, .05, 56), 0.0], ["Savunma doğuşu", Vector3(32.4, 1.85, 4.8), 180.0], ["Abbara", Vector3(9, .05, 60), 0.0]]
var harita: Harita
var _yer := 0
var _perde: CanvasLayer
var _oran: ColorRect
func _init() -> void: takim = "A"
func dogus() -> Array: return [YERLER[_yer][1], deg_to_rad(YERLER[_yer][2])]
func adamlar() -> Array:
	return [["S", Vector3(51.6, 1.8, 14), Vector3(70.8, 1.8, 12.8), 5.4, 0.0], ["S", Vector3(54.4, 3.6, 19.2), Vector3(62.8, 3.6, 16), 2.8, 0.0], ["S", Vector3(70, 1.8, 20.4), Vector3(67.6, 1.8, 41.2), 5.4, 0.0], ["S", Vector3(46, 1.8, 26.4), Vector3(31.2, 1.8, 19.2), 5.4, 0.0], ["S", Vector3(9.2, 1.8, 25.2), Vector3(25.6, 1.8, 15.2), 2.8, 0.0],
		["S", Vector3(41.2, 0, 55.6), Vector3(36, 0, 37.6), 2.8, 0.0], ["S", Vector3(29.6, 1.8, 9.6), Vector3(44.8, 1.8, 4.4), 2.8, 0.0], ["A", Vector3(50, 0, 63.2), Vector3(26.4, 0, 59.6), 5.4, 0.0], ["S", Vector3(6.4, 0, 42.8), Vector3(18.8, 0, 41.2), 2.8, 0.0], ["S", Vector3(16.2, 1.8, 28), Vector3(16.2, 1.8, 28), 0.0, 1.0], ["A", Vector3(26, 0, 63.6), Vector3(6.4, 0, 61.2), 2.8, 0.0]]
func _alan() -> void:
	_perdeKur(); await _kare(2); harita = Harita.new([]); add_child(harita)
	for i in PARCA.size(): harita.ekle(PARCA[i]); await _ilerle(.1 + .45 * (i + 1) / PARCA.size())
	harita.isik(); await _ilerle(.6)
	if DisplayServer.get_name() != "headless" and not OS.has_environment("YANSIMASIZ"): # yansıma kutuları bir kez çekilir; hepsini gören bir kamera gerekir
		var n := harita.yansima(); var k := Camera3D.new(); k.position = Vector3(38, 95, 34); k.rotation.x = -PI / 2; k.fov = 60; k.far = 200; add_child(k); k.make_current(); var vp := get_viewport(); vp.use_occlusion_culling = false; var e := vp.mesh_lod_threshold; vp.mesh_lod_threshold = 12
		for i in n * 15 + 4:
			await _kare(1)
			if i % 6 == 0: _oran.anchor_right = .6 + .4 * i / (n * 15.0)
		vp.mesh_lod_threshold = e; vp.use_occlusion_culling = true; k.queue_free()
	_perde.queue_free()
func _kare(n: int) -> void: for i in n: await get_tree().process_frame
func _ilerle(o: float) -> void: _oran.anchor_right = o; await _kare(2)
func _perdeKur() -> void:
	_perde = CanvasLayer.new(); _perde.layer = 20; add_child(_perde); var z := ColorRect.new(); z.color = Color(.05, .05, .06); z.set_anchors_preset(Control.PRESET_FULL_RECT); _perde.add_child(z)
	for q in [["TAŞHAN", 92, .40, Menu.YAZI], ["yükleniyor", 26, .53, Color(Menu.YAZI, .6)]]: var l := Label.new(); l.text = q[0]; l.add_theme_font_override("font", load("res://yazi/BarlowCondensed-Bold.ttf")); l.add_theme_font_size_override("font_size", q[1]); l.add_theme_color_override("font_color", q[3]); l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; l.anchor_right = 1; l.anchor_top = q[2]; l.anchor_bottom = q[2]; l.grow_vertical = Control.GROW_DIRECTION_BOTH; z.add_child(l)
	var c := ColorRect.new(); c.color = Color(1, 1, 1, .10); c.anchor_left = .35; c.anchor_right = .65; c.anchor_top = .60; c.anchor_bottom = .60; c.offset_bottom = 4; z.add_child(c); _oran = ColorRect.new(); _oran.color = Menu.TURUNCU; _oran.anchor_bottom = 1; _oran.anchor_right = .05; c.add_child(_oran)
func _unhandled_input(ev: InputEvent) -> void:
	if oy == null: return
	if ev is InputEventKey and ev.pressed and not ev.echo and ev.keycode == KEY_F2 and not menu.visible: _yer = (_yer + 1) % YERLER.size(); var d := dogus(); oy.dog(d[0], d[1]); gos.ipucu = YERLER[_yer][0]; get_tree().create_timer(2.5).timeout.connect(func(): gos.ipucu = "")
	super(ev)
