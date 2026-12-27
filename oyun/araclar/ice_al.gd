# Atölyeden gelen .bin kutularını oyun kaynaklarına çevirir (örgü + LOD, iskelet, hareket)
# Çalıştırma: godot --headless --path oyun --script res://araclar/ice_al.gd -- [ad ...]
extends SceneTree

func kutu(yol: String) -> Dictionary:
	var f := FileAccess.open(yol, FileAccess.READ)
	if f == null or f.get_buffer(4).get_string_from_ascii() != "BSK1": push_error("okunamadı: " + yol); return {}
	var h := f.get_32(); var b: Dictionary = JSON.parse_string(f.get_buffer(h).get_string_from_utf8())
	b["ham"] = f.get_buffer(f.get_length() - f.get_position()); return b

func f32(b: Dictionary, ad: String) -> PackedFloat32Array:
	var d: Dictionary = b.dizi[ad]; return (b.ham as PackedByteArray).slice(int(d.bas), int(d.bas) + int(d.say) * 4).to_float32_array()
func i32(b: Dictionary, ad: String) -> PackedInt32Array:
	var d: Dictionary = b.dizi[ad]; return (b.ham as PackedByteArray).slice(int(d.bas), int(d.bas) + int(d.say) * 4).to_int32_array()
func v3(b: Dictionary, ad: String) -> PackedVector3Array:
	var d: Dictionary = b.dizi[ad]; return (b.ham as PackedByteArray).slice(int(d.bas), int(d.bas) + int(d.say) * 4).to_vector3_array()
func v2(b: Dictionary, ad: String) -> PackedVector2Array:
	var d: Dictionary = b.dizi[ad]; return (b.ham as PackedByteArray).slice(int(d.bas), int(d.bas) + int(d.say) * 4).to_vector2_array()

func orgu(b: Dictionary, ad: String) -> void:
	var im := ImporterMesh.new()
	for y in b.yuzey:
		var g: String = y.ad; var a := []; a.resize(Mesh.ARRAY_MAX)
		a[Mesh.ARRAY_VERTEX] = v3(b, g + "_p"); a[Mesh.ARRAY_NORMAL] = v3(b, g + "_n"); a[Mesh.ARRAY_TANGENT] = f32(b, g + "_t"); a[Mesh.ARRAY_TEX_UV] = v2(b, g + "_u"); a[Mesh.ARRAY_INDEX] = i32(b, g + "_f")
		if b.dizi.has(g + "_u2"): a[Mesh.ARRAY_TEX_UV2] = v2(b, g + "_u2")
		if b.dizi.has(g + "_c"): # kaplama bölgeleri: köşe rengi
			var c := f32(b, g + "_c"); var r := PackedColorArray(); r.resize(c.size() / 4)
			for i in r.size(): r[i] = Color(c[i * 4], c[i * 4 + 1], c[i * 4 + 2], c[i * 4 + 3])
			a[Mesh.ARRAY_COLOR] = r
		if b.get("kemikli", false): a[Mesh.ARRAY_BONES] = i32(b, g + "_k"); a[Mesh.ARRAY_WEIGHTS] = f32(b, g + "_w")
		im.add_surface(Mesh.PRIMITIVE_TRIANGLES, a, [], {}, null, y.doku)
	if not b.get("kol", false): im.generate_lods(25, 60, [])
	var m := im.get_mesh(); ResourceSaver.save(m, "res://varlik/%s.res" % ad, ResourceSaver.FLAG_COMPRESS)
	var l := []; for i in m.get_surface_count(): l.append(im.get_surface_lod_count(i))
	print(ad, " yüzey ", m.get_surface_count(), " lod ", l)

func iskelet(b: Dictionary) -> void:
	var s := Skeleton3D.new(); s.name = "Iskelet"; var y := f32(b, "yerel"); var d := f32(b, "dunya"); var skin := Skin.new()
	for i in b.ad.size(): s.add_bone(b.ad[i])
	for i in b.ad.size():
		var e := int(b.ebeveyn[i]); if e >= 0: s.set_bone_parent(i, e)
		s.set_bone_rest(i, tr12(y, i * 12)); s.set_bone_pose(i, tr12(y, i * 12)); skin.add_named_bind(b.ad[i], tr12(d, i * 12).affine_inverse())
	ResourceSaver.save(skin, "res://varlik/deri.res"); var p := PackedScene.new(); p.pack(s); ResourceSaver.save(p, "res://varlik/iskelet.scn"); s.free(); print("iskelet ", b.ad.size())

func tr12(a: PackedFloat32Array, k: int) -> Transform3D:
	return Transform3D(Basis(Vector3(a[k], a[k + 4], a[k + 8]), Vector3(a[k + 1], a[k + 5], a[k + 9]), Vector3(a[k + 2], a[k + 6], a[k + 10])), Vector3(a[k + 3], a[k + 7], a[k + 11]))

func klip(b: Dictionary, ad: String, isk: Dictionary) -> void:
	# iskelet kemikleri "Iskelet:kemik", ek parçalar (silah, şarjör ...) kendi düğümleriyle
	var a := Animation.new(); var n := int(b.kare); var fps := float(b.fps); var N: int = isk.ad.size(); var yer := v3(b, "yer"); var don := f32(b, "don"); a.length = (n if b.dongu else n - 1) / fps; a.step = 1.0 / fps
	a.loop_mode = Animation.LOOP_LINEAR if b.dongu else Animation.LOOP_NONE
	for k in N:
		var t := a.add_track(Animation.TYPE_ROTATION_3D); a.track_set_path(t, NodePath("Iskelet:" + isk.ad[k])); a.track_set_interpolation_loop_wrap(t, b.dongu)
		for i in n: var q := (i * N + k) * 4; a.rotation_track_insert_key(t, i / fps, Quaternion(don[q], don[q + 1], don[q + 2], don[q + 3]).normalized())
		var oyn := false
		for i in range(1, n): if yer[i * N + k].distance_squared_to(yer[k]) > 1e-9: oyn = true; break
		var y := i32fark(isk, k, yer[k])
		if oyn or y:
			var p := a.add_track(Animation.TYPE_POSITION_3D); a.track_set_path(p, NodePath("Iskelet:" + isk.ad[k])); a.track_set_interpolation_loop_wrap(p, b.dongu)
			for i in (n if oyn else 1): a.position_track_insert_key(p, i / fps, yer[i * N + k])
	for e: String in b.ek:
		if ad.begins_with("k_fp_") and e.begins_with("silah/") and not e.trim_prefix("silah/") in Ayar.bilgi(ad.trim_prefix("k_fp_").rsplit("_", true, 1)[0]).gruplar: continue # Kirpi'nin şarjörü yok
		var y := v3(b, "e_" + e + "_yer"); var d := f32(b, "e_" + e + "_don"); var t := a.add_track(Animation.TYPE_ROTATION_3D); var p := a.add_track(Animation.TYPE_POSITION_3D); a.track_set_path(t, NodePath(e)); a.track_set_path(p, NodePath(e))
		for i in n: a.rotation_track_insert_key(t, i / fps, Quaternion(d[i * 4], d[i * 4 + 1], d[i * 4 + 2], d[i * 4 + 3]).normalized()); a.position_track_insert_key(p, i / fps, y[i])
	a.set_meta("olay", b.get("olay", []))
	a.optimize(.0005, .002, 4); a.compress(8192, int(fps * 2), 4.0) if n > 400 else null
	ResourceSaver.save(a, "res://varlik/%s.res" % ad, ResourceSaver.FLAG_COMPRESS); print(ad, " ", n, " kare, ", a.get_track_count(), " iz")
func i32fark(isk: Dictionary, k: int, y: Vector3) -> bool: return tr12(isk.yer_, k * 12).origin.distance_squared_to(y) > 1e-8

func _init() -> void:
	var sec := OS.get_cmdline_user_args(); var isk := kutu("res://ham/iskelet.bin"); isk["yer_"] = f32(isk, "yerel")
	for f in DirAccess.get_files_at("res://ham"):
		if not f.ends_with(".bin"): continue
		var ad := f.get_basename()
		if sec.size() and not (ad in sec) and not Array(sec).any(func(s): return s.ends_with("*") and ad.begins_with(s.trim_suffix("*"))): continue
		var b := kutu("res://ham/" + f); if b.is_empty(): continue
		match b.tur:
			"orgu": orgu(b, ad)
			"iskelet": iskelet(b)
			"klip": klip(b, ad, isk)
	quit()
