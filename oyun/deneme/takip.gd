extends RefCounted
# Maçta koşan bir botu yandan izler, ardışık kareleri tek resme dizer. TAKIP=<çıktı.png>, ARA=<kaç karede bir>, KAC=<kaç resim>, YAN=<kamera açısı°>
var t: Oyun
func _init(o: Oyun) -> void: t = o; _cek()
func _cek() -> void:
	var vp := t.get_viewport(); var ag := t.get_tree(); var q: Oteki; var say := 0; var c := Camera3D.new(); t.add_child(c); c.fov = 32; c.cull_mask = Efekt.DUNYA_K | Efekt.KISI_K; vp.disable_3d = true; var ara := int(OS.get_environment("ARA")) if OS.has_environment("ARA") else 3; var kac := int(OS.get_environment("KAC")) if OS.has_environment("KAC") else 12
	while true: # yarım saniyedir düzgün koşan bir bot
		await ag.process_frame
		if q and q.canli and q.k.hizi.length() > 4.5: say += 1
		else:
			say = 0; q = null
			for p in t.ot.values(): if p.canli and p.k.hizi.length() > 4.5: q = p; break
		if say > 12: break
	var R: Array[Image] = []; var yan := deg_to_rad(float(OS.get_environment("YAN")) if OS.has_environment("YAN") else 80.0)
	for i in kac:
		for j in ara: await ag.process_frame
		var y := q.k.global_position; var B := Basis(Vector3.UP, q.k.rotation.y + yan); var yer := y + Vector3(0, 1.0, 0); var d := t.get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(yer, yer + B * Vector3(0, .15, 4.2), 1)); var u := 4.2 if d.is_empty() else maxf(1.6, yer.distance_to(d.position) - .2)
		c.global_position = yer + B * Vector3(0, .15, u); c.look_at(yer - Vector3(0, .05, 0)); c.fov = rad_to_deg(2 * atan(1.12 / u)); c.current = true; vp.disable_3d = false
		var z := Engine.time_scale; Engine.time_scale = 0; await RenderingServer.frame_post_draw; R.append(vp.get_texture().get_image()); Engine.time_scale = z; vp.disable_3d = true
		print("resim ", i, " ", q.b.ad, " hız ", snappedf(q.k.hizi.length(), .1), " yön ", roundf(rad_to_deg(atan2(q.k.hizi.x, q.k.hizi.y))), " canlı ", q.canli)
	var n := 6; var w := R[0].get_width() / 2; var h := R[0].get_height(); var im := Image.create(w * n, h * ceili(R.size() / float(n)), false, R[0].get_format())
	for i in R.size(): im.blit_rect(R[i], Rect2i(w / 2, 0, w, h), Vector2i(i % n * w, i / n * h))
	im.save_png(OS.get_environment("TAKIP")); print("takip bitti")
