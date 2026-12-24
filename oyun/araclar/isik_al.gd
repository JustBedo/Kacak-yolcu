# Pişmiş ışığı oyun kaynağına çevirir: godot --headless --path oyun --script res://araclar/isik_al.gd -- [hizli]
extends "res://araclar/ice_al.gd"
func _init() -> void:
	var b := kutu("res://ham/isik.bin"); var w := int(b.en); var h := int(b.boy); var f := FileAccess.open("res://ham/isik_doku.bin", FileAccess.READ); var I: Array[Image] = []; var hizli := "hizli" in OS.get_cmdline_user_args()
	for k in 4:
		var im := Image.create_from_data(w, h, false, Image.FORMAT_RGBH, f.get_buffer(w * h * 6)); var t := Time.get_ticks_msec()
		if hizli: im.convert(Image.FORMAT_RGBE9995)
		else: im.compress(Image.COMPRESS_BPTC, Image.COMPRESS_SOURCE_GENERIC)
		I.append(im); print("katman ", k, " biçim ", im.get_format(), " ", im.get_data().size() / 1048576, " MB ", Time.get_ticks_msec() - t, " ms")
	var a := Texture2DArray.new(); a.create_from_images(I); ResourceSaver.save(a, "res://varlik/isik_doku.res", ResourceSaver.FLAG_COMPRESS); a = load("res://varlik/isik_doku.res")
	var d := LightmapGIData.new(); d.lightmap_textures = [a]; d.set_uses_spherical_harmonics(true); d.set("_uses_packed_directional", true); var n := 0
	for p in ["han", "sokak", "esya"]:
		var s: Node = load("res://varlik/h_%s.scn" % p).instantiate()
		for o in s.get_children():
			if o is MeshInstance3D and not o.name.ends_with("_yaprak") and not o.name.ends_with("_golge"): d.add_user(NodePath("../%s/%s" % [s.name, o.name]), Rect2(0, 0, 1, 1), 0, -1); n += 1
		s.free()
	var c := f32(b, "sh"); var sh := PackedColorArray(); sh.resize(c.size() / 4)
	for i in sh.size(): sh[i] = Color(c[i * 4], c[i * 4 + 1], c[i * 4 + 2], 1)
	d.set("probe_data", {bounds = AABB(Vector3(b.sinir[0], b.sinir[1], b.sinir[2]), Vector3(b.sinir[3], b.sinir[4], b.sinir[5])), points = v3(b, "nokta"), sh = sh, tetrahedra = i32(b, "tet"), bsp = i32(b, "dugum"), interior = false, baked_exposure = 1.0}); ResourceSaver.save(d, "res://varlik/isik.res", ResourceSaver.FLAG_COMPRESS); print(n, " örgü, ", v3(b, "nokta").size(), " sonda"); quit()
