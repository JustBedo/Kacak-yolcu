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
const YAZI := Color(.96, .95, .92)
const GOLGE := Color(0, 0, 0, .55)
func _init(o: Oyuncu) -> void: oy = o; set_anchors_preset(PRESET_FULL_RECT); mouse_filter = MOUSE_FILTER_IGNORE
func _process(dt: float) -> void: isaret = maxf(0, isaret - dt * 4); queue_redraw()
func yazi(f: Font, p: Vector2, s: String, b: int, r: Color, hiza := 0) -> void:
	var g := f.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, b).x; var q := p - Vector2(g * hiza / 2.0, 0); draw_string_outline(f, q + Vector2(0, 1), s, HORIZONTAL_ALIGNMENT_LEFT, -1, b, 4, GOLGE); draw_string(f, q, s, HORIZONTAL_ALIGNMENT_LEFT, -1, b, r)
func _draw() -> void:
	var k := size.y / 1080.0; var c := (size / 2).round(); var n := maxf(2, round(2 * k)); var u := round(9 * k); var b := round(4 * k)
	for d: Vector2 in [Vector2(1, 0), Vector2(-1, 0), Vector2(0, 1), Vector2(0, -1)]:
		var a: Vector2 = c + d * b; var z: Vector2 = c + d * (b + u); var y := Vector2(absf(d.y), absf(d.x)) * n / 2; var r := Rect2(a, Vector2.ZERO).expand(z).grow_individual(y.x, y.y, y.x, y.y); draw_rect(r.grow(1), Color(0, 0, 0, .55)); draw_rect(r, Color(.35, 1, .5, .95))
	if isaret > 0:
		for d: Vector2 in [Vector2(1, 1), Vector2(-1, 1), Vector2(1, -1), Vector2(-1, -1)]: draw_line(c + d * 7 * k, c + d * 14 * k, Color(1, .25 if isaret_kafa else 1.0, .2 if isaret_kafa else 1.0, isaret), 2 * k, true)
	var x0 := 40 * k; var y0 := size.y - 40 * k; yazi(f_kalin, Vector2(x0, y0), str(can), int(58 * k), YAZI if can > 25 else Color(1, .35, .28)); yazi(f_orta, Vector2(x0 + 100 * k, y0), "CAN", int(22 * k), Color(YAZI, .7)); yazi(f_kalin, Vector2(x0 + 180 * k, y0), str(zirh), int(58 * k), YAZI); yazi(f_orta, Vector2(x0 + 280 * k, y0), "ZIRH", int(22 * k), Color(YAZI, .7))
	var e = oy.mer()
	if e: var s := Ayar.silah(oy.sil); yazi(f_kalin, Vector2(size.x - 140 * k, y0), str(e.m), int(66 * k), YAZI if e.m > s.sar * .2 else Color(1, .45, .3), 2); yazi(f_orta, Vector2(size.x - 128 * k, y0), "/ ∞" if oy.yedek_bitmez else "/ %d" % (e.y * s.sar), int(32 * k), Color(YAZI, .75)); yazi(f_orta, Vector2(size.x - 40 * k, y0 - 62 * k), s.ad.to_upper(), int(26 * k), Color(YAZI, .8), 2)
	elif oy.sil: yazi(f_orta, Vector2(size.x - 40 * k, y0), Ayar.silah(oy.sil).ad.to_upper(), int(30 * k), Color(YAZI, .85), 2)
	if ipucu: yazi(f_orta, Vector2(size.x / 2, size.y * .84), ipucu, int(26 * k), YAZI, 1)
	if fps_goster: yazi(f_orta, Vector2(size.x - 16 * k, 28 * k), "%d kare/sn" % Engine.get_frames_per_second(), int(20 * k), Color(YAZI, .8), 2)
