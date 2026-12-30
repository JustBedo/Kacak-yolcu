# Zeminde delik arar (resimsiz): bütün yürünür noktalardan aşağı ışın atılır; mermi, bomba ve gövde için ayrı ayrı bakılır
# godot --headless --path . res://deneme/delik.tscn
extends Node3D
func _ready() -> void:
	if OS.has_environment("HARITA"): Harita.sec(OS.get_environment("HARITA"))
	add_child(Harita.new(Harita.PARCA))
	for i in 4: await get_tree().physics_frame
	var y: Yol = load(Harita.dosya("res://varlik/h_yol.res"))
	var u := get_world_3d().direct_space_state; var q := PhysicsRayQueryParameters3D.new(); var r := RandomNumberGenerator.new(); r.seed = 5; var kac := {"mermi": 0, "govde": 0}; var L := {"mermi": {}, "govde": {}}; var n := 0
	for p in y.nokta:
		for i in 6:
			var s := p + Vector3(r.randf_range(-.2, .2), 0, r.randf_range(-.2, .2)); n += 1
			for k in kac:
				q.collision_mask = Dunya.KATI if k == "mermi" else 3; q.from = s + Vector3(0, .9, 0); q.to = s - Vector3(0, .9, 0)
				if u.intersect_ray(q).is_empty(): kac[k] += 1; var a := Vector2i(roundi(s.x), roundi(s.z)); L[k][a] = L[k].get(a, 0) + 1
	print("nokta %d, ışın %d" % [y.nokta.size(), n])
	for k in kac: print("%s: %d boşa giden ışın, yerler (metre): %s" % [k, kac[k], str(L[k]).left(6000)])
	q.collision_mask = Dunya.KATI; var g := 0
	for p in y.nokta: # boşa gidenlerin çevresi: zemin nerede
		if g > 14: break
		q.from = p + Vector3(0, .9, 0); q.to = p - Vector3(0, .9, 0)
		if u.intersect_ray(q): continue
		g += 1; q.from = p + Vector3(0, 6, 0); q.to = p - Vector3(0, 6, 0); var o := u.intersect_ray(q); q.from = p + Vector3(0, .05, 0); var o2 := u.intersect_ray(q); print("  ", p, " üstten: ", (o.position.y - p.y if o else NAN), " ", (o.collider.get_parent().name if o else ""), "  noktadan aşağı: ", (o2.position.y - p.y if o2 else NAN))
	for p in [Vector3(31.7, 0, 50), Vector3(31.7, 0, 58.3)]:
		var i := -1; var eu := INF
		for j in y.nokta.size(): if y.nokta[j].distance_to(p) < eu: eu = y.nokta[j].distance_to(p); i = j
		print("en yakın yürünür nokta ", p, " -> ", y.nokta[i], " uzaklık %.2f" % eu)
	get_tree().quit()
