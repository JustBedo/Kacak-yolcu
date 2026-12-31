extends SceneTree
# atolye/kedi.py çıktısını örgüye çevirir: varlik/kedi_govde.res (gövde, göz) ve varlik/kedi_tuy.res (tüy katmanları, bıyık)
func _init() -> void:
	var b: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("/tmp/kedi/kedi.json")); var h := FileAccess.get_file_as_bytes("/tmp/kedi/kedi.bin"); var i := [0]; var Y := {}
	for ad in ["govde", "tuy", "goz", "biyik"]:
		var n := int(b[ad][0]); var m := int(b[ad][1]); var D := []; D.resize(Mesh.ARRAY_MAX); var al := func(bo: int) -> PackedByteArray: var r := h.slice(i[0], i[0] + bo); i[0] += bo; return r
		D[Mesh.ARRAY_VERTEX] = al.call(n * 12).to_vector3_array(); D[Mesh.ARRAY_NORMAL] = al.call(n * 12).to_vector3_array(); D[Mesh.ARRAY_TANGENT] = al.call(n * 16).to_float32_array(); D[Mesh.ARRAY_CUSTOM0] = al.call(n * 16).to_float32_array()
		D[Mesh.ARRAY_TEX_UV2] = al.call(n * 8).to_vector2_array(); D[Mesh.ARRAY_BONES] = al.call(n * 16).to_int32_array(); D[Mesh.ARRAY_WEIGHTS] = al.call(n * 16).to_float32_array(); D[Mesh.ARRAY_INDEX] = al.call(m * 12).to_int32_array(); Y[ad] = D
	for q in [["kedi_govde", ["govde", "goz"]], ["kedi_tuy", ["tuy", "biyik"]]]:
		var o := ArrayMesh.new()
		for ad in q[1]: o.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, Y[ad], [], {}, Mesh.ARRAY_CUSTOM_RGBA_FLOAT << Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT); o.surface_set_name(o.get_surface_count() - 1, ad)
		print(q[0], " ", ResourceSaver.save(o, "res://varlik/%s.res" % q[0], ResourceSaver.FLAG_COMPRESS), " ", o.get_surface_count(), " ", o.get_aabb())
	quit()
