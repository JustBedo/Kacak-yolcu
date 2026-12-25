# Tanıtım resmi: haritada poz veren karakterler. Birden çok kamera "|" ile ayrılır, resimler <önek>_<no>.jpg olur
# -- deneme <önek> "<kamera x,y,z>><bakılan x,y,z>><görüş açısı>|..." "<A|S>:x,y,z:yön°:hız ileri,yan:çömelme:eğim:kare[:silah[:baş eki no[:taşıma]]];..." [odak uzaklığı] [silah]
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); Ayarlar.yukle(); Ayarlar.d.kalite = int(OS.get_environment("KALITE")) if OS.has_environment("KALITE") else 3; Ayarlar.d.olcek = 1.0; var ort := Ortam.new(); add_child(ort); var vp := get_viewport(); vp.disable_3d = true; var h := await Harita.yukle(self); Ayarlar.uygula(vp, ort); var K := Camera3D.new(); add_child(K); K.make_current(); var L := []; var odak := float(a[4]) if a.size() > 4 else 0.0
	if odak > 0: var q := CameraAttributesPractical.new(); q.dof_blur_far_enabled = true; q.dof_blur_far_distance = odak * 2.2; q.dof_blur_far_transition = odak * 3.5; q.dof_blur_amount = .035; K.attributes = q
	for s in a[3].split(";", false):
		var c := s.split(":"); var y := c[1].split_floats(","); var v := c[3].split_floats(","); var k := Karakter.new(); add_child(k); k.takim(c[0], int(c[8]) if c.size() > 8 else L.size()); k.sec(c[7] if c.size() > 7 else a[5] if a.size() > 5 else "kurt"); if c.size() > 9: k.kol.tasima = c[9]; k.kol.rahat = 1
		k.position = Vector3(y[0], y[1], y[2]); L.append([k, deg_to_rad(float(c[2])), v, float(c[4]), deg_to_rad(float(c[5])), int(c[6])])
	if OS.has_environment("ISIK"): # güneş yönünden, yalnız verilen yere düşen ışık: x,y,z,açı,güç
		var b := OS.get_environment("ISIK").split_floats(","); var g := SpotLight3D.new(); g.light_color = ort.gunes.light_color; g.light_energy = b[4]; g.spot_range = 60; g.spot_attenuation = 0; g.spot_angle = b[3]; g.spot_angle_attenuation = .6; g.shadow_enabled = true; g.light_size = .06; var y := Vector3(b[0], b[1], b[2]); g.position = y + ort.gunes.global_basis.z * 5.5; add_child(g); g.look_at(y)
	for f in 90:
		for l in L:
			if f < l[5]: l[0].guncelle(1 / 60.0, Basis(Vector3.UP, l[1]) * Vector3(l[2][1], 0, -l[2][0]), l[1], l[4], l[3])
			elif f == l[5]: l[0].agac.active = false
		await get_tree().process_frame
	var no := 0
	for c in a[2].split("|", false):
		var q := c.split(">"); var p := q[0].split_floats(","); var b := q[1].split_floats(","); K.position = Vector3(p[0], p[1], p[2]); K.look_at(Vector3(b[0], b[1], b[2])); K.fov = float(q[2]); h.yansima(K.position); vp.disable_3d = false; vp.scaling_3d_scale = .12
		for f in (14 if no == 0 else 6): await get_tree().process_frame # yansıma kutuları otursun: bu kareler küçük çizilir
		vp.scaling_3d_scale = 1.0
		for f in 3: await get_tree().process_frame
		await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_jpg("%s_%d.jpg" % [a[1], no], .95); print("resim ", no, " ", Time.get_ticks_msec() / 1000); no += 1
	Derle.cik(get_tree())
