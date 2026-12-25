# Aşağı bakınca kendi bacakların. -- "<S|A>:<hızx>,<hızy>:<çömelme>:<bakış°>:<silah>[:<dönüş°>];..." <çıktı.png>: her kare gözden bakış, yan yana
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); add_child(Ortam.new()); var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.42, .38, .33); zm.roughness = .95; var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(90, 60); z.mesh = pm; z.material_override = zm; add_child(z)
	var P := a[0].split(";"); var c := Camera3D.new(); add_child(c); c.current = true; c.fov = Ayarlar.dikey(106.0); c.near = .05; get_viewport().disable_3d = true; var R := []
	for i in P.size():
		var q := P[i].split(":"); var h := q[1].split_floats(","); var k := Karakter.new(); add_child(k); k.takim(q[0]); k.sec(q[4]); k.position = Vector3(i * 4.0, 0, 0); var don := deg_to_rad(float(q[5])) if q.size() > 5 else 0.0
		for f in 50: k.guncelle(1 / 60.0, Basis(Vector3.UP, don * f / 50) * Vector3(h[0], 0, -h[1]), don * f / 50, deg_to_rad(float(q[3])), float(q[2])); await get_tree().process_frame
		k.position = Vector3(i * 4.0, 0, 0) + Basis(Vector3.UP, don) * Vector3(0, 0, Bacaklar.GERI); k.bacaklar(true)
		for n in k.find_children("*", "GeometryInstance3D", true, false): if n != k.bacak: n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
		c.position = Vector3(i * 4.0, lerpf(Govde.GOZ_AYAK, Govde.GOZ_CUK, float(q[2])), 0); c.rotation = Vector3(deg_to_rad(float(q[3])), don, 0); get_viewport().disable_3d = false
		for f in 2: await get_tree().process_frame
		await RenderingServer.frame_post_draw; R.append(get_viewport().get_texture().get_image()); get_viewport().disable_3d = true
	var g: Image = R[0]; var s := mini(4, R.size()); var T := Image.create(g.get_width() * s, g.get_height() * ceili(R.size() / float(s)), false, g.get_format())
	for i in R.size(): T.blit_rect(R[i], Rect2i(Vector2i.ZERO, g.get_size()), Vector2i(i % s * g.get_width(), i / s * g.get_height()))
	T.save_png(a[1]); print("tamam"); Derle.cik(get_tree())
