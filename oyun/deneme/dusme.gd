# Ölünce düşme denemesi: -- deneme <resim öneki ya da ""> ; farklı duruşlarda ölen gövdeler, eklem ve zemin ölçümü
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); Ayarlar.yukle(); Engine.physics_ticks_per_second = 64; var res: String = a[1] if a.size() > 1 else ""
	if res: add_child(Ortam.new())
	var w := Dunya.new(get_world_3d().direct_space_state, get_world_3d().space); var m := StandardMaterial3D.new(); m.albedo_color = Color(.52, .47, .40); m.roughness = .95; seed(5)
	for q in [[Vector3(0, -.5, 0), Vector3(60, 1, 60)], [Vector3(-4.6, .5, 1.2), Vector3(1.2, 1.0, 1.2)], [Vector3(0, 1.5, -3.1), Vector3(14, 3, .3)], [Vector3(4.4, .09, 1.6), Vector3(3, .18, .6)], [Vector3(4.4, .27, 2.2), Vector3(3, .54, .6)]]: var b := StaticBody3D.new(); b.position = q[0]; var s := CollisionShape3D.new(); s.shape = BoxShape3D.new(); s.shape.size = q[1]; b.add_child(s); var o := MeshInstance3D.new(); o.mesh = BoxMesh.new(); o.mesh.size = q[1]; o.material_override = m; b.add_child(o); add_child(b)
	var K := Camera3D.new(); add_child(K); K.position = Vector3(0, 2.6, 7.6); K.look_at(Vector3(0, .5, 0)); K.fov = 60
	# yer, bakış, hız, çömelme, itme yönü, bölge
	var L := [[Vector3(-5.2, 0, 0), 0.0, Vector3.ZERO, 0.0, Vector3(0, 0, 1), 0], [Vector3(-3, 0, -.4), PI, Vector3(0, 0, 5.4), 0.0, Vector3(0, 0, -1), 1], [Vector3(-1.6, 0, .4), PI * .5, Vector3(-5, 0, 0), 0.0, Vector3(1, 0, 0), 2], [Vector3(0, 0, 0), PI, Vector3.ZERO, 0.0, Vector3(0, 0, -1), 0], [Vector3(1.3, 0, .6), PI * .8, Vector3.ZERO, 1.0, Vector3(1, 0, -.3), 1], [Vector3(2.4, 0, -2.4), 0.0, Vector3.ZERO, 0.0, Vector3(0, 0, -1), 1], [Vector3(4.3, 0, .6), PI, Vector3(0, 0, 4.5), 0.0, Vector3(0, 0, 1), 3]]
	var O: Array[Oteki] = []
	for i in L.size():
		var q: Array = L[i]; var o := Oteki.new(i + 2, {"tk": "S" if i % 2 else "A", "ad": "", "renk": 0, "c4": false}, w); add_child(o); o.dogdu(); O.append(o)
	for n in 50:
		for i in L.size(): var q: Array = L[i]; O[i].ekle({"t": n / 60.0, "y": q[0], "h": q[2], "yaw": q[1], "pitch": -.05, "cuk": q[3], "yerde": true, "sil": "kurt", "dol": false, "kul": false}, n / 60.0); O[i].guncelle(n / 60.0, 1 / 60.0)
		await get_tree().process_frame
	if res: await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg(res + "0.jpg", .92)
	for i in L.size(): O[i].ol((L[i][4] as Vector3) + Vector3(0, .12, 0), 46, L[i][5])
	var ayr := []; var enk := []; var enb := []; var alt := []; var hiz := []; var bit := []
	for i in L.size(): ayr.append(0.0); enk.append(999.0); enb.append(-999.0); alt.append(9.0); hiz.append(0.0); bit.append(-1.0)
	var t := 0.0; var resim := [.2, .45, .8, 1.4, 3.0, 6.9]
	while t < 7.2:
		await get_tree().physics_frame
		t += 1.0 / 64
		for i in L.size():
			var d := O[i].dus
			if d.bitti:
				if bit[i] < 0: bit[i] = t
				continue
			for j in Dusme.G.size():
				var B: Transform3D = PhysicsServer3D.body_get_state(d._g[j], PhysicsServer3D.BODY_STATE_TRANSFORM); alt[i] = minf(alt[i], B.origin.y); hiz[i] = maxf(hiz[i], (PhysicsServer3D.body_get_state(d._g[j], PhysicsServer3D.BODY_STATE_LINEAR_VELOCITY) as Vector3).length()); var u: int = Dusme.G[j][1]
				if u < 0: continue
				var A: Transform3D = PhysicsServer3D.body_get_state(d._g[u], PhysicsServer3D.BODY_STATE_TRANSFORM); var kb := d.isk.find_bone(Dusme.G[j][0]); if not d.has_meta("e%d" % j): d.set_meta("e%d" % j, d._a[u].affine_inverse() * d._a[j].origin if t < .02 else Vector3.INF)
				var yr: Vector3 = d.get_meta("e%d" % j); if yr.is_finite(): ayr[i] = maxf(ayr[i], (A * yr).distance_to(B.origin)) if t > .05 else 0.0
				if Dusme.G[j][4].size() == 2: # bükülme açısı: düz = 0
					var ek: Array = Dusme._bil[j].ek; var x0: Basis = A.basis * ek[0]; var x1: Basis = B.basis * ek[1]; var ac := rad_to_deg(x0.x.signed_angle_to(x1.x, x0.z)) + float(Dusme.G[j][4][0]) - rad_to_deg(ek[2]); enk[i] = minf(enk[i], ac); enb[i] = maxf(enb[i], ac)
		if res and resim and t >= resim[0]:
			for q in 1: await get_tree().process_frame
			for o in O: o.guncelle(t, 1 / 60.0)
			await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg(res + "%d.jpg" % int(resim.pop_front() * 100), .92)
	for i in L.size(): print("%d ayrılma %.1f cm, diz/dirsek %.0f..%.0f derece, en alt %.3f, en hızlı %.1f m/s, durma %.1f sn" % [i, ayr[i] * 100, enk[i], enb[i], alt[i], hiz[i], bit[i]])
	get_tree().quit()
