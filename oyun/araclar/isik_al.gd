# Pişmiş ışığı oyun kaynağına çevirir: godot --path oyun --script res://araclar/isik_al.gd -- [hizli]
# Önce --headless ... -- sikistir (4 katman, 5 dakika kadar), sonra pencereli: doku dizisi ekran kartı sürücüsünden geri okunup kaydedilir
extends "res://araclar/ice_al.gd"
# harita=<ad>: başka haritanın ışığı (ham/isik_<ad>.bin -> varlik/isik_<ad>.res)
func _init() -> void:
	for q in OS.get_cmdline_user_args(): if q.begins_with("harita="): Harita.sec(q.substr(7))
	var ek := "" if Harita.ad == "tashan" else "_" + Harita.ad
	ProjectSettings.set_setting("rendering/textures/vram_compression/compress_with_gpu", false) # ekran kartındaki sıkıştırıcı renk lekesi bırakıyor, işlemcideki iki kat temiz
	var b := kutu("res://ham/isik%s.bin" % ek); var w := int(b.en); var h := int(b.boy); var f := FileAccess.open("res://ham/isik_doku%s.bin" % ek, FileAccess.READ); var I: Array[Image] = []; var hizli := "hizli" in OS.get_cmdline_user_args()
	var yalniz := -1; for q in OS.get_cmdline_user_args(): if q.begins_with("katman="): yalniz = int(q.substr(7)) # katmanlar ayrı ayrı, aynı anda sıkıştırılabilir
	for k in 4:
		if yalniz >= 0 and k != yalniz: f.seek(f.get_position() + w * h * 6); continue
		var im := Image.create_from_data(w, h, false, Image.FORMAT_RGBH, f.get_buffer(w * h * 6)); var t := Time.get_ticks_msec(); var on := "res://ham/isik%s_k%d.bin" % [ek, k]
		if hizli: im.convert(Image.FORMAT_RGBE9995)
		elif FileAccess.file_exists(on) and FileAccess.get_modified_time(on) > FileAccess.get_modified_time("res://ham/isik_doku%s.bin" % ek): im = Image.create_from_data(w, h, false, Image.FORMAT_BPTC_RGBFU, FileAccess.get_file_as_bytes(on))
		else:
			im.compress(Image.COMPRESS_BPTC, Image.COMPRESS_SOURCE_GENERIC)
			if im.get_format() == Image.FORMAT_BPTC_RGBFU: var y := FileAccess.open(on, FileAccess.WRITE); y.store_buffer(im.get_data()); y.close()
		I.append(im); print("katman ", k, " biçim ", im.get_format(), " ", im.get_data().size() / 1048576, " MB ", Time.get_ticks_msec() - t, " ms")
	if "sikistir" in OS.get_cmdline_user_args(): quit(); return
	var a := Texture2DArray.new(); a.create_from_images(I); ResourceSaver.save(a, Harita.dosya("res://varlik/isik_doku.res"), ResourceSaver.FLAG_COMPRESS); a = load(Harita.dosya("res://varlik/isik_doku.res"))
	var d := LightmapGIData.new(); d.lightmap_textures = [a]; d.set_uses_spherical_harmonics(true); d.set("_uses_packed_directional", true); var n := 0
	for p in Harita.PARCA.filter(func(q): return not q.ends_with("ufuk")):
		var s: Node = load("res://varlik/h_%s.scn" % p).instantiate()
		for o in s.get_children():
			if o is MeshInstance3D and not o.name.ends_with("_yaprak") and not o.name.ends_with("_golge"): d.add_user(NodePath("../%s/%s" % [s.name, o.name]), Rect2(0, 0, 1, 1), 0, -1); n += 1
		s.free()
	var c := f32(b, "sh"); var sh := PackedColorArray(); sh.resize(c.size() / 4)
	for i in sh.size(): sh[i] = Color(c[i * 4], c[i * 4 + 1], c[i * 4 + 2], 1)
	d.set("probe_data", {bounds = AABB(Vector3(b.sinir[0], b.sinir[1], b.sinir[2]), Vector3(b.sinir[3], b.sinir[4], b.sinir[5])), points = v3(b, "nokta"), sh = sh, tetrahedra = i32(b, "tet"), bsp = i32(b, "dugum"), interior = false, baked_exposure = 1.0}); ResourceSaver.save(d, Harita.dosya("res://varlik/isik.res"), ResourceSaver.FLAG_COMPRESS); print(n, " örgü, ", v3(b, "nokta").size(), " sonda"); quit()
