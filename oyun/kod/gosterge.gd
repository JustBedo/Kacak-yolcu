class_name Gosterge
extends Control
# Maç göstergesi: nişangâh, can, mermi, bildirimler (hepsi çizimle, doku yok)
var f_kalin: FontFile = load("res://yazi/BarlowCondensed-Bold.ttf")
var f_orta: FontFile = load("res://yazi/BarlowCondensed-SemiBold.ttf")
var oy: Oyuncu
var can := 100
var zirh := 100
var ipucu := ""
var isaret := 0.0
var isaret_kafa := false
var fps_goster := true
var mercek := ColorRect.new() # dürbünün içi
var _kay := Vector2.ZERO
var _bakti := Vector2.ZERO
const YAZI := Color(.96, .95, .92)
const GOLGE := Color(0, 0, 0, .55)
func _init(o: Oyuncu) -> void: oy = o; set_anchors_preset(PRESET_FULL_RECT); mouse_filter = MOUSE_FILTER_IGNORE; mercek.set_anchors_preset(PRESET_FULL_RECT); mercek.mouse_filter = MOUSE_FILTER_IGNORE; mercek.show_behind_parent = true; mercek.visible = false; var s := ShaderMaterial.new(); s.shader = load("res://golge/durbun.gdshader"); mercek.material = s; add_child(mercek)
func _process(dt: float) -> void: isaret = maxf(0, isaret - dt * 4); durbun_ciz(oy.durb, oy.sil, Vector2(oy.yaw, oy.pitch), oy.g.h, oy.g.cuk, oy.g.yer, oy.isi, dt); queue_redraw()
func durbun_ciz(bas: int, sil: String, bak: Vector2, h: Vector3, cuk: float, yer: bool, isi: float, dt: float) -> void:
	var d := Vector2(angle_difference(_bakti.x, bak.x), bak.y - _bakti.y); _bakti = bak; mercek.visible = bas > 0
	if bas == 0: _kay = Vector2.ZERO; return
	var s := Ayar.silah(sil); var hz := Vector2(h.x, h.z).length(); _kay = _kay.lerp((Vector2(d.x, d.y) / maxf(dt, .001) * .035 + Vector2(0, -h.y * .006)).limit_length(.09), 1 - exp(-dt * 12)); var sp := Ayar.sapma(s, cuk, yer, hz / (s.hiz * Ayar.U), true, isi); var m := mercek.material as ShaderMaterial
	m.set_shader_parameter(&"oran", size.x / maxf(1, size.y)); m.set_shader_parameter(&"kay", _kay); m.set_shader_parameter(&"bulan", clampf((sp - s.sapD[0] * .00108) / (2 * tan(deg_to_rad(Oyuncu.dikey(s.durbun[bas - 1])) / 2)) * .5, 0, .06))
func yazi(f: Font, p: Vector2, s: String, b: int, r: Color, hiza := 0) -> void:
	var g := f.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, b).x; var q := p - Vector2(g * hiza / 2.0, 0); draw_string_outline(f, q + Vector2(0, 1), s, HORIZONTAL_ALIGNMENT_LEFT, -1, b, 4, GOLGE); draw_string(f, q, s, HORIZONTAL_ALIGNMENT_LEFT, -1, b, r)
func _draw() -> void:
	var k := size.y / 1080.0; var c := (size / 2).round(); var n := maxf(2, round(2 * k)); var u := round(9 * k); var b := round(4 * k)
	for d: Vector2 in [] if oy.sil and Ayar.silah(oy.sil).has("durbun") else [Vector2(1, 0), Vector2(-1, 0), Vector2(0, 1), Vector2(0, -1)]:
		var a: Vector2 = c + d * b; var z: Vector2 = c + d * (b + u); var y := Vector2(absf(d.y), absf(d.x)) * n / 2; var r := Rect2(a, Vector2.ZERO).expand(z).grow_individual(y.x, y.y, y.x, y.y); draw_rect(r.grow(1), Color(0, 0, 0, .55)); draw_rect(r, Color(.35, 1, .5, .95))
	if isaret > 0:
		for d: Vector2 in [Vector2(1, 1), Vector2(-1, 1), Vector2(1, -1), Vector2(-1, -1)]: draw_line(c + d * 7 * k, c + d * 14 * k, Color(1, .25 if isaret_kafa else 1.0, .2 if isaret_kafa else 1.0, isaret), 2 * k, true)
	var x0 := 40 * k; var y0 := size.y - 40 * k; yazi(f_kalin, Vector2(x0, y0), str(can), int(58 * k), YAZI if can > 25 else Color(1, .35, .28)); yazi(f_orta, Vector2(x0 + 100 * k, y0), "CAN", int(22 * k), Color(YAZI, .7)); yazi(f_kalin, Vector2(x0 + 180 * k, y0), str(zirh), int(58 * k), YAZI); yazi(f_orta, Vector2(x0 + 280 * k, y0), "ZIRH", int(22 * k), Color(YAZI, .7))
	var e = oy.mer()
	if e:
		var s := Ayar.silah(oy.sil); yazi(f_kalin, Vector2(size.x - 140 * k, y0), str(e.m), int(66 * k), YAZI if e.m > s.sar * .2 else Color(1, .45, .3), 2); yazi(f_orta, Vector2(size.x - 128 * k, y0), "/ ∞" if oy.yedek_bitmez else "/ %d" % (e.y * (1 if s.has("tekTek") else s.sar)), int(32 * k), Color(YAZI, .75)); yazi(f_orta, Vector2(size.x - 40 * k, y0 - 62 * k), s.ad.to_upper(), int(26 * k), Color(YAZI, .8), 2)
		if oy.uclu.get(oy.sil): yazi(f_orta, Vector2(size.x - 40 * k, y0 - 92 * k), "ÜÇLÜ ATIŞ", int(20 * k), Color(1, .86, .62, .9), 2)
	elif oy.sil: yazi(f_orta, Vector2(size.x - 40 * k, y0), Ayar.silah(oy.sil).ad.to_upper(), int(30 * k), Color(YAZI, .85), 2)
	if ipucu: yazi(f_orta, Vector2(size.x / 2, size.y * .84), ipucu, int(26 * k), YAZI, 1)
	if fps_goster: yazi(f_orta, Vector2(size.x - 16 * k, 28 * k), "%d kare/sn" % Engine.get_frames_per_second(), int(20 * k), Color(YAZI, .8), 2)
