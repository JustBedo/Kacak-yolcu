# Merdiven ve duvar dibi ayrıntısı: orta sokak merdivenine değişik açılarla koşu; ek argümanlar x,y,z,açı izini yazar
extends "res://deneme/gez.gd"
func _ready() -> void:
	for a in ["han", "sokak", "esya"]: var k: Node = load("res://varlik/h_%s.scn" % a).instantiate(); add_child(k); for o in k.find_children("*", "VisualInstance3D", true, false): o.queue_free()
	for i in 3: await get_tree().physics_frame
	g = Govde.new(get_world_3d().space)
	for ac in [-60, -45, -30, -15, 0, 15, 30, 45, 60]:
		var L := []
		for x in [36.2, 37.0, 38.0, 39.3, 40.4]:
			koy(Vector3(x, .02, 38.2)); var t := gi({"ileri": 1.0, "yaw": deg_to_rad(ac)})
			for k in 160: g.adim(t, 1.0 / 64)
			L.append("(%.1f %.2f %.1f)" % [g.y.x, g.y.y, g.y.z])
		print(ac, "  ", " ".join(L))
	for q in OS.get_cmdline_user_args():
		var v := q.split_floats(","); koy(Vector3(v[0], v[1], v[2])); var t := gi({"ileri": 1.0, "yaw": deg_to_rad(v[3])}); print("--- ", q, " dolu ", g.dolu(g.y, false))
		for k in 60:
			g.adim(t, 1.0 / 64)
			if k % 6 == 0: print("   %.3f %.3f %.3f  hız %.2f %.2f %.2f yer %s n %s" % [g.y.x, g.y.y, g.y.z, g.h.x, g.h.y, g.h.z, g.yer, g._n.snapped(Vector3.ONE * .01)])
	g.birak(); get_tree().quit()
