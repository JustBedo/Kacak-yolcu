extends SceneTree
# Hangi hazır doku yalnız hangi haritada geçiyor: paketten çıkarılacakları bulmak için
func _init() -> void:
	var K := {}; var B := {}
	for f in DirAccess.get_files_at("res://varlik"):
		if not f.begins_with("h_") or not f.ends_with(".res"): continue
		var m := load("res://varlik/" + f) as ArrayMesh
		if m: for i in m.get_surface_count(): (K if f.begins_with("h_k") else B)[m.surface_get_name(i)] = true
	print("KAMPUS ", JSON.stringify(K.keys())); print("OTEKI ", JSON.stringify(B.keys())); quit()
