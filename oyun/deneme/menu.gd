# Ana menü ve ayar resimleri: -- deneme <önek> [resim harfleri]
extends Node
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var m: Control = load("res://ana.tscn").instantiate(); add_child(m)
	for i in 8: await get_tree().process_frame
	for q in [["1", func(): pass], ["2", func(): m._ac("bot")], ["3", func(): m._ac("kur")], ["4", func(): m._ac("gir"); m._ara.odalar = {"192.168.1.7:47300": {"ad": "Harun", "kod": "K7RTB", "var": 3, "en": 10, "t": 1e9}}], ["5", func(): m._olmadi("Bu kodla açık oda yok")], ["6", func(): m._kapa(); m.menu.ac(true); m.menu._sekme("genel")], ["7", func(): m.menu._sekme("goruntu")], ["8", func(): m.menu._sekme("ses")], ["9", func(): m.menu._sekme("tus")], ["a", func(): m.menu._sekme("nisan")]]:
		if a.size() > 2 and not q[0] in a[2]: continue
		q[1].call()
		for i in 6: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png(a[1] + q[0] + ".png")
	get_tree().quit()
