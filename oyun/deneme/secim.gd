# Menüden harita seçimi, gerçek düğmelerle ve maçtaki ayar okumasıyla (başka denemeler menüyü atlar). "deneme" sözü VERİLMEZ:
# HOME=<boş klasör> godot --headless --path oyun --script res://deneme/secim.gd -- <bot|gez|kur|gir:adres> <harita adı> [...]; kur ve gir <bekleme sn> kadar açık kalır
extends SceneTree
func _initialize() -> void: _kos.call_deferred()
func _bas(m: Node, ad: String) -> void:
	for b in m.find_children("*", "Button", true, false): if b.text == ad and b.is_visible_in_tree(): b.button_pressed = true; b.pressed.emit(); return
	print("X düğme yok: ", ad)
func _kos() -> void:
	var a := OS.get_cmdline_user_args(); var tur := a[0].get_slice(":", 0); var H: GDScript = load("res://kod/harita.gd"); var yanlis := 0
	for ad in a.slice(1):
		change_scene_to_file("res://ana.tscn"); await create_timer(1.2).timeout; var m = current_scene
		if tur == "gir": # kendi seçimi başka harita: odanınki geçerli olmalı
			m._ac("bot"); await process_frame; _bas(m, "Haliç" if ad == "Taşhan" else "Taşhan"); m._ac("gir"); await process_frame; m._kod.text = a[0].get_slice(":", 1) + ":" + a[0].get_slice(":", 2)
		else: m._ac(tur); await process_frame; _bas(m, ad)
		m._basla(); var n := 0
		while n < 900 and (current_scene == null or current_scene == m or current_scene.get("harita") == null or current_scene.get("oy") == null): await create_timer(.05).timeout; n += 1
		var t = current_scene; var acilan: String = H.baslik() if t and t != m else "açılmadı"; var parca: Array = [] if acilan == "açılmadı" else t.harita.get_children().filter(func(c): return c.scene_file_path != "").map(func(c): return c.scene_file_path.get_file()); yanlis += int(acilan != ad)
		print("DOĞRU " if acilan == ad else "YANLIŞ ", tur, " seçilen ", ad, " açılan ", acilan, " ", parca, " kapı ", load("res://kod/bulus.gd").su._kapi if load("res://kod/bulus.gd").su else 0)
		if tur == "kur": await create_timer(45).timeout
	print("yanlış ", yanlis); quit(yanlis)
