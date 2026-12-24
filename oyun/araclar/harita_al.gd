# Atölyeden gelen harita kutusunu sahneye çevirir: godot --headless --path oyun --script res://araclar/harita_al.gd -- <harita>
extends "res://araclar/ice_al.gd"
func _init() -> void:
	for ad in OS.get_cmdline_user_args():
		var b := kutu("res://ham/h_%s.bin" % ad); if b.is_empty(): continue
		var kok := Node3D.new(); kok.name = ad.capitalize(); var bolge := {}
		for y in b.yuzey:
			if y.mal == "golge": y.bolge += "_golge" # yalnız gölge düşüren gövdeler ayrı nesne
			if not bolge.has(y.bolge): bolge[y.bolge] = ArrayMesh.new()
			var m: ArrayMesh = bolge[y.bolge]; var g: String = y.ad; var a := []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = v3(b, g + "_p"); a[Mesh.ARRAY_NORMAL] = v3(b, g + "_n"); a[Mesh.ARRAY_TANGENT] = f32(b, g + "_t"); a[Mesh.ARRAY_TEX_UV] = v2(b, g + "_u"); a[Mesh.ARRAY_INDEX] = i32(b, g + "_f")
			var c := f32(b, g + "_c"); var r := PackedColorArray(); r.resize(c.size() / 4)
			for i in r.size(): r[i] = Color(c[i * 4], c[i * 4 + 1], c[i * 4 + 2], c[i * 4 + 3])
			a[Mesh.ARRAY_COLOR] = r
			if b.dizi.has(g + "_u2"): a[Mesh.ARRAY_TEX_UV2] = v2(b, g + "_u2")
			m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); m.surface_set_name(m.get_surface_count() - 1, y.mal)
		for k in bolge:
			var o := MeshInstance3D.new(); o.name = k; var yol := "res://varlik/h_%s_%s.res" % [ad, k]; ResourceSaver.save(bolge[k], yol, ResourceSaver.FLAG_COMPRESS); o.mesh = load(yol); kok.add_child(o); o.owner = kok
		var P := v3(b, "k_p"); var N := i32(b, "k_n"); var M := i32(b, "k_m"); var j := 0; var g2 := {}
		for i in N.size():
			var m: String = b.engel[M[i]]
			if not g2.has(m): var c := StaticBody3D.new(); c.name = "engel_" + m; c.set_meta(&"m", m); kok.add_child(c); c.owner = kok; g2[m] = c
			var s := CollisionShape3D.new(); var q := ConvexPolygonShape3D.new(); q.points = P.slice(j, j + N[i]); j += N[i]; s.shape = q; g2[m].add_child(s); s.owner = kok
		kok.set_meta(&"nesne", b.nesne); kok.set_meta(&"isik", b.isik); var p := PackedScene.new(); p.pack(kok); ResourceSaver.save(p, "res://varlik/h_%s.scn" % ad, ResourceSaver.FLAG_COMPRESS); print(ad, ": ", bolge.size(), " bölge, ", N.size(), " engel")
	quit()
