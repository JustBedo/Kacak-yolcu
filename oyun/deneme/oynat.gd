# Talim alanını (ya da SAHNE=tashan) elle değil, yazılı girdiyle oynatır ve resim çeker: -- deneme <çıktı öneki> "süre:yaw:pitch:tuşlar[:resim];..."
extends Node3D
func _ready() -> void:
	get_viewport().disable_3d = true; var a := OS.get_cmdline_user_args(); var t: Talim = load("res://%s.tscn" % (OS.get_environment("SAHNE") if OS.has_environment("SAHNE") else "talim")).instantiate(); add_child(t)
	while t.oy == null: await get_tree().process_frame
	var o := t.oy; get_viewport().disable_3d = true; Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
	var olay := []; var cek := []
	for p in a[2].split(";"): # süre:yaw:pitch:tuşlar[:resim]
		var q := p.split(":"); olay.append(q)
	var n := 0
	for q in olay:
		o.yaw = deg_to_rad(float(q[1])); o.pitch = deg_to_rad(float(q[2])); var T: PackedStringArray = q[3].split("+", false)
		for k in T:
			if k == "doldur": o.doldur()
			elif k == "incele": o.incele()
			elif k.begins_with("sec_"): o.sec(k.trim_prefix("sec_"))
			elif k.begins_with("ver_"): o.ver(k.trim_prefix("ver_")); o.sec(k.trim_prefix("ver_"))
			elif k.begins_with("mer_"): o.mer().m = int(k.trim_prefix("mer_"))
			elif k == "yaz": print("%.2f " % (Engine.get_process_frames() / 60.0), o.mer(), " dürbün ", o.durb, " açı %.1f" % o.kam.fov, " üçlü ", o.uclu, " ", o.elde._hareket, " silah görünür ", o.elde.visible)
			elif k == "kurma": o.elde.oyna("kur", .1)
			elif k.begins_with("yer_"): var y := k.trim_prefix("yer_").split_floats(","); o.dog(Vector3(y[0], y[1], y[2]), deg_to_rad(float(q[1]))); o.pitch = deg_to_rad(float(q[2]))
			elif k == "menu": t.oy.girdi = false; t.menu.ac()
			elif k.begins_with("at_"): var y := k.trim_prefix("at_").split("_"); var v := y[1].split_floats(","); t.kural.firlat(0, y[0], Vector3(v[0], v[1], v[2]), Vector3.ZERO) # el bombasını bir yere bırak
			elif k == "ates_et": var e: Vector3 = o.kam.global_position; t.bom.mermi(e, [[{"p": e - o.kam.global_basis.z * 60}]], Ayar.silah("kartal")) # sisi delen mermi
			else: Input.action_press(k)
		var kare := maxi(1, int(float(q[0]) * 60)); var res: bool = q.size() > 4
		for i in kare:
			if res and i >= kare - 3: get_viewport().disable_3d = false
			await get_tree().process_frame
		if res: await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s%d.png" % [a[1], n]); n += 1; get_viewport().disable_3d = true
		for k in T:
			if InputMap.has_action(k): Input.action_release(k)
	print("yer ", o.g.y, " hız ", o.g.h.length(), " mermi ", o.mer(), " hedef ", t.hed.map(func(h): return roundi(h.can))); Derle.cik(get_tree())
