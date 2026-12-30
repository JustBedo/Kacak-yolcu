# Atölyeden gelen harita kutusunu sahneye çevirir: godot --headless --path oyun --script res://araclar/harita_al.gd -- <harita>
extends "res://araclar/ice_al.gd"
const SAYDAM := ["cam", "su", "yaprak"] # cam ve su gölge düşürmez, yaprak kendi deliklerini bildiği için kendi düşürür
static func _golge_kat(gol: Dictionary, k: String, v: PackedVector3Array, f: PackedInt32Array) -> void: # bölgenin gölge örgüsü: yalnız konumlar, aynı yerdeki köşeler tek
	if not gol.has(k): gol[k] = [[], [], {}]
	var V: Array = gol[k][0]; var F: Array = gol[k][1]; var H: Dictionary = gol[k][2]; var y := PackedInt32Array(); y.resize(v.size())
	for i in v.size():
		if not H.has(v[i]): H[v[i]] = V.size(); V.append(v[i])
		y[i] = H[v[i]]
	for i in range(0, f.size(), 3): if y[f[i]] != y[f[i + 1]] and y[f[i + 1]] != y[f[i + 2]] and y[f[i]] != y[f[i + 2]]: F.append(y[f[i]]); F.append(y[f[i + 1]]); F.append(y[f[i + 2]])
func _init() -> void:
	for ad in OS.get_cmdline_user_args():
		var b := kutu("res://ham/h_%s.bin" % ad); if b.is_empty(): continue
		var kok := Node3D.new(); kok.name = ad.capitalize(); var bolge := {}; var gol := {}; var perdeV := PackedVector3Array(); var perdeI := PackedInt32Array(); var yi := PackedFloat32Array(); var yk := 0; var yy := "res://ham/yi_%s.bin" % ad
		if FileAccess.file_exists(yy): yi = FileAccess.get_file_as_bytes(yy).to_float32_array()
		for y in b.yuzey:
			var g: String = y.ad
			if not ad.ends_with("ufuk") and y.mal not in SAYDAM: _golge_kat(gol, y.bolge, v3(b, g + "_p"), i32(b, g + "_f"))
			if y.mal == "golge": var ofs := perdeV.size(); perdeV.append_array(v3(b, g + "_p")); for i in i32(b, g + "_f"): perdeI.append(i + ofs)
			if y.mal == "golge": continue
			if not bolge.has(y.bolge): bolge[y.bolge] = ImporterMesh.new()
			var m: ImporterMesh = bolge[y.bolge]
			var a := []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = v3(b, g + "_p"); a[Mesh.ARRAY_NORMAL] = v3(b, g + "_n"); a[Mesh.ARRAY_TANGENT] = f32(b, g + "_t"); a[Mesh.ARRAY_TEX_UV] = v2(b, g + "_u"); a[Mesh.ARRAY_INDEX] = i32(b, g + "_f")
			var c := f32(b, g + "_c"); var r := PackedColorArray(); r.resize(c.size() / 4)
			for i in r.size(): r[i] = Color(c[i * 4], c[i * 4 + 1], c[i * 4 + 2], c[i * 4 + 3])
			a[Mesh.ARRAY_COLOR] = r
			if b.dizi.has(g + "_u2"): a[Mesh.ARRAY_TEX_UV2] = v2(b, g + "_u2")
			var bay := 0
			if y.mal == "yaprak": # pişmiş ışık köşede taşınır
				var n: int = a[Mesh.ARRAY_VERTEX].size(); var q := PackedByteArray(); q.resize(n * 4); q.fill(120)
				if yi.size() >= (yk + n) * 3:
					for i in n:
						for e in 3: q[i * 4 + e] = int(sqrt(clampf(yi[(yk + i) * 3 + e] / 2., 0., 1.)) * 255.)
				yk += n; a[Mesh.ARRAY_CUSTOM0] = q; bay = Mesh.ARRAY_CUSTOM_RGBA8_UNORM << Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT
			m.add_surface(Mesh.PRIMITIVE_TRIANGLES, a, [], {}, null, y.mal, bay)
		for k in gol: # gölgeye bütün malzemeler tek örgüde çizilir: kare başına çizim sayısı dörtte bire iner
			var L := []; L.resize(Mesh.ARRAY_MAX); L[Mesh.ARRAY_VERTEX] = PackedVector3Array(gol[k][0]); L[Mesh.ARRAY_INDEX] = PackedInt32Array(gol[k][1]); var im := ImporterMesh.new(); im.add_surface(Mesh.PRIMITIVE_TRIANGLES, L, [], {}, null, "golge"); bolge[k + "_golge"] = im
		for k in bolge:
			var o := MeshInstance3D.new(); o.name = k; var yol := "res://varlik/h_%s_%s.res" % [ad, k]; var im: ImporterMesh = bolge[k]
			if not k.ends_with("_yaprak"): im.generate_lods(25, 60, [])
			ResourceSaver.save(im.get_mesh(), yol, ResourceSaver.FLAG_COMPRESS); o.mesh = load(yol); kok.add_child(o); o.owner = kok
		if perdeI.size(): var pd := OccluderInstance3D.new(); pd.name = "perde"; var ao := ArrayOccluder3D.new(); ao.set_arrays(perdeV, perdeI); pd.occluder = ao; kok.add_child(pd); pd.owner = kok; print("perde üçgen ", perdeI.size() / 3)
		var P := v3(b, "k_p"); var N := i32(b, "k_n"); var M := i32(b, "k_m"); var j := 0; var g2 := {}
		for i in N.size():
			var m: String = b.engel[M[i]]
			if not g2.has(m): # y: yalnız yürüyeni durdurur, m: yalnız mermi ve bomba çarpar, öneksiz: ikisi de
				var c := StaticBody3D.new(); c.name = "engel_" + m.replace(":", "_"); c.set_meta(&"m", m.get_slice(":", 1) if ":" in m else m); c.collision_layer = Govde.KATMAN_ENGEL if m.begins_with("y:") else Dunya.MERMI if m.begins_with("m:") else Govde.KATMAN; c.collision_mask = 0; kok.add_child(c); c.owner = kok; g2[m] = c
			var s := CollisionShape3D.new(); var q := ConvexPolygonShape3D.new(); q.points = P.slice(j, j + N[i]); j += N[i]; s.shape = q; g2[m].add_child(s); s.owner = kok
		kok.set_meta(&"nesne", b.nesne); kok.set_meta(&"isik", b.isik); var p := PackedScene.new(); p.pack(kok); ResourceSaver.save(p, "res://varlik/h_%s.scn" % ad, ResourceSaver.FLAG_COMPRESS); print(ad, ": ", bolge.size(), " bölge, ", N.size(), " engel")
	quit()
