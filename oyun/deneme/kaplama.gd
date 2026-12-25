extends Node3D
# Kaplamaların toplu resmi: satır silah, sütun kaplama; tek silahta üçer üçer. -- <çıktı.png> <silah,...> <kaplama no,...> [aşınma] [açı] [desen] [yakınlık]
func _ready() -> void:
	Ayarlar.yukle(); var a := OS.get_cmdline_user_args(); var S := a[1].split(","); var K := a[2].split(","); var asi := int(a[3]) if a.size() > 3 else 12; var aci := float(a[4]) if a.size() > 4 else 0.0
	var e := WorldEnvironment.new(); var v := Environment.new(); v.background_mode = Environment.BG_COLOR; v.background_color = Color(.16, .165, .175); var g := Sky.new(); var gm := ProceduralSkyMaterial.new(); gm.sky_top_color = Color(.55, .62, .72); gm.sky_horizon_color = Color(.95, .90, .82); gm.ground_horizon_color = Color(.35, .30, .26); gm.ground_bottom_color = Color(.10, .09, .08); gm.sun_angle_max = 40; g.sky_material = gm; v.sky = g; v.ambient_light_source = Environment.AMBIENT_SOURCE_SKY; v.reflected_light_source = Environment.REFLECTION_SOURCE_SKY; v.tonemap_mode = Environment.TONE_MAPPER_AGX; v.tonemap_exposure = 1.25; e.environment = v; add_child(e)
	for q in [[-38, 35, 1.7, Color(1, .96, .9)], [-12, -120, .8, Color(.75, .85, 1)]]: var l := DirectionalLight3D.new(); l.rotation_degrees = Vector3(q[0], q[1], 0); l.light_energy = q[2]; l.light_color = q[3]; add_child(l)
	var des := int(a[5]) if a.size() > 5 else 0; var yk := float(a[6]) if a.size() > 6 else 1.0; var gx := .92; var gy := .42; var tek := S.size() == 1 and K.size() > 3; var kam := Camera3D.new(); add_child(kam); kam.projection = Camera3D.PROJECTION_ORTHOGONAL; var n := 3 if tek else K.size(); var m := ceili(K.size() / 3.0) if tek else S.size(); var oran := float(get_window().size.x) / get_window().size.y
	kam.size = maxf(gy * m, gx * n / oran) / yk; kam.position = Vector3(gx * (n - 1) / 2, -gy * (m - 1) / 2, 6)
	for i in m:
		var ad := Ayar.model(S[0 if tek else i]); var b := Ayar.bilgi(ad)
		for j in n:
			var kk := i * 3 + j if tek else j
			if kk >= K.size(): continue
			var d := Node3D.new(); add_child(d); d.position = Vector3(gx * j, -gy * i, 0); var ic := Node3D.new(); d.add_child(ic); var kut := AABB()
			for gr in b.gruplar: var o := MeshInstance3D.new(); o.name = gr; o.mesh = load("res://varlik/s_%s_%s.res" % [ad, gr]); ic.add_child(o); Kaplama.ver(o, ad, Kaplama.kod(int(K[kk]), des, asi)); kut = o.mesh.get_aabb() if kut.size == Vector3.ZERO else kut.merge(o.mesh.get_aabb())
			ic.position = -kut.get_center(); d.rotation = Vector3(deg_to_rad(aci * .6), deg_to_rad(90 + aci), 0) if aci >= 0 else Vector3(0, deg_to_rad(-90 + aci), 0); d.scale = Vector3.ONE * minf(1.0 / 1.0 * .84 / maxf(kut.size.z, .01), .36 / kut.size.y)
	for i in 6: await get_tree().process_frame
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png(a[0]); Derle.cik(get_tree())
