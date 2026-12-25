# Deneme: karambit talim alanında, gerçek tuş olaylarıyla. -- deneme [çıktı öneki: verilirse kare kaydeder]
extends Node3D
var t: Talim
var hata := 0
func tus(k: int) -> void:
	for b in [true, false]: var e := InputEventKey.new(); e.physical_keycode = k; e.pressed = b; Input.parse_input_event(e)
func fare(k: int, b: bool) -> void: var e := InputEventMouseButton.new(); e.button_index = k; e.pressed = b; Input.parse_input_event(e)
func bekle(sn: float) -> void:
	var b := Oyuncu.simdi() + sn
	while Oyuncu.simdi() < b: await get_tree().process_frame
func bak(k: bool, s: String) -> void:
	print("ok   " if k else "HATA ", s)
	if not k: hata += 1
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var on := a[1] if a.size() > 1 else ""; t = load("res://talim.tscn").instantiate(); add_child(t)
	while t.oy == null or t.hed.size() < 6: await get_tree().process_frame
	var o := t.oy; Input.mouse_mode = Input.MOUSE_MODE_CAPTURED; await bekle(1.2); var E := o.elde; var sesler := []; o.ses.connect(func(s, _g): sesler.append(s)); var kes := []; o.kesti.connect(func(b): kes.append(b))
	bak(o.sil == "kurt", "başta tüfek"); tus(KEY_3); await get_tree().process_frame; await get_tree().process_frame; bak(o.sil == "bicak" and E.ad == "karambit" and E._hareket == "cek", "3: karambit çekildi")
	if on: await _cek(on + "cek", [.05, .15, .22, .27, .34, .42, .47, .55, .62, .70, .85, 1.0])
	await bekle(1.2); bak(E._hareket == "dur", "çektikten sonra bekleme"); bak("k_cek" in sesler, "çekme sesi")
	tus(KEY_Y); await bekle(.3); bak(E._hareket == "incele", "Y: inceleme başladı")
	if on: await _cek(on + "inc", [.35, .45, .55, .72, .90, 1.07, 1.25, 1.42, 1.60, 2.0, 2.5, 3.0, 3.2, 3.4, 3.7, 4.1, 4.4, 4.7, 4.95, 5.2])
	else: await bekle(2.0)
	if on: # yalnız resimler: vuruşlar ve duvardaki çizik
		await bekle(.6); o.g.y = Vector3(0, .02, 16.4); o._y0 = o.g.y; o.yaw = PI; await bekle(.2); fare(MOUSE_BUTTON_LEFT, true); await get_tree().process_frame; await get_tree().process_frame; fare(MOUSE_BUTTON_LEFT, false); await _cek(on + "vur", [.06, .10, .13, .17, .21, .30]); await bekle(.4); fare(MOUSE_BUTTON_RIGHT, true); await get_tree().process_frame; await get_tree().process_frame; fare(MOUSE_BUTTON_RIGHT, false); await _cek(on + "agir", [.10, .22, .28, .32, .36, .60]); await bekle(1.0); Derle.cik(get_tree()); return
	tus(KEY_Y); await bekle(.4); sesler.clear(); fare(MOUSE_BUTTON_LEFT, true); await bekle(.05); fare(MOUSE_BUTTON_LEFT, false); bak(E._hareket in ["vur1", "vur2"], "inceleme ateşle anında kesildi: " + E._hareket); bak("k_sus" in sesler, "yarım kalan ses sustu"); await bekle(.2); bak("k_savur" in sesler, "savurma sesi"); await bekle(.6)
	# hedefe önden: hedefin baktığı yön oyuncuya döner, arkadan için yönünü çevir
	var h: Dictionary = t.hed[5]; h.can = 100.0; o.g.y = h.y + Vector3(0, 0, 1.25); o._y0 = o.g.y; o.yaw = 0; o.pitch = -.05; await bekle(.5); kes.clear(); fare(MOUSE_BUTTON_LEFT, true); await bekle(.05); fare(MOUSE_BUTTON_LEFT, false); await bekle(.4); bak(kes.size() == 1 and kes[0].kim == h.id and not kes[0].ark, "önden hızlı vuruş değdi"); print("     can ", snappedf(h.can, .1)); await bekle(.4)
	var c0: float = h.can; kes.clear(); fare(MOUSE_BUTTON_RIGHT, true); await bekle(.05); fare(MOUSE_BUTTON_RIGHT, false); bak(E._hareket == "agir", "sağ tık: ağır vuruş"); await bekle(.7); bak(kes.size() == 1 and kes[0].agir, "ağır vuruş değdi"); print("     can ", snappedf(h.can, .1), " eksilen ", snappedf(c0 - h.can, .1)); await bekle(3.2)
	bak(h.can > 0, "hedef yeniden doğdu"); var kv := {"id": 9, "y": h.y, "yaw": o.yaw, "cuk": 0.0}; var v := Bicak.vur(t.w, [kv], o.kam.global_position, o.yaw, 0, true); bak(v and v.ark and Bicak.hasar(true, v.ark) == 180.0, "arkadan ağır vuruş 180")
	kv.yaw = o.yaw + PI; kv.y = o.g.y + Vector3(0, 0, -2.6); var uz := Bicak.vur(t.w, [kv], o.kam.global_position, 0, 0, false); bak(uz.is_empty() or uz.kim == null, "2,6 metreden değmiyor")
	# duvar
	o.g.y = Vector3(0, .02, 16.5); o._y0 = o.g.y; o.yaw = PI; o.pitch = 0; await bekle(.3); kes.clear(); fare(MOUSE_BUTTON_LEFT, true); await bekle(1.2); fare(MOUSE_BUTTON_LEFT, false); await bekle(.5); bak(kes.size() >= 2 and kes[0].kim == null, "basılı tutunca duvara arka arkaya: %d %s" % [kes.size(), kes[0].m if kes else ""])
	tus(KEY_Q); await bekle(.1); bak(o.sil == "kurt", "Q: tüfeğe dönüş"); await bekle(1.3); var m0: int = o.mer().m; fare(MOUSE_BUTTON_LEFT, true); await bekle(.3); fare(MOUSE_BUTTON_LEFT, false); await bekle(.1); bak(o.mer().m < m0, "tüfek ateş ediyor"); fare(MOUSE_BUTTON_WHEEL_DOWN, true); fare(MOUSE_BUTTON_WHEEL_DOWN, false); await bekle(.1); bak(o.sil == "bicak", "tekerlek: bıçak"); fare(MOUSE_BUTTON_WHEEL_DOWN, true); await bekle(.1); bak(o.sil == "kurt", "tekerlek: tüfek")
	print("SONUÇ ", "TAMAM" if hata == 0 else "%d HATA" % hata); get_tree().quit(hata)
func _cek(on: String, L: Array) -> void: # canlandırmanın verilen anlarını kaydeder
	var E := t.oy.elde
	for i in L.size():
		while E.oyn.is_playing() and E.oyn.current_animation_position < L[i] and E._hareket != "dur": await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg("%s%02d.jpg" % [on, i], .9)
