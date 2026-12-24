# Tanıtım resmi: haritada poz veren karakterler. -- deneme <çıktı.jpg> <kamera x,y,z> <bakılan x,y,z> <görüş açısı> "<A|S>:x,y,z:yön°:hız ileri,yan:çömelme:eğim:kare;..." [odak uzaklığı]
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); Ayarlar.yukle(); Ayarlar.d.kalite = 3; Ayarlar.d.olcek = 1.0; var ort := Ortam.new(); add_child(ort); var vp := get_viewport(); vp.disable_3d = true; var h := await Harita.yukle(self); Ayarlar.uygula(vp, ort); var K := Camera3D.new(); add_child(K); var p := a[2].split_floats(","); var b := a[3].split_floats(","); K.position = Vector3(p[0], p[1], p[2]); K.look_at(Vector3(b[0], b[1], b[2])); K.fov = float(a[4]); K.make_current(); var L := []
	h.yansima(K.position)
	if a.size() > 6: var q := CameraAttributesPractical.new(); q.dof_blur_far_enabled = true; q.dof_blur_far_distance = float(a[6]) * 1.9; q.dof_blur_far_transition = float(a[6]) * 3.0; q.dof_blur_amount = .045; K.attributes = q
	for s in a[5].split(";", false):
		var c := s.split(":"); var y := c[1].split_floats(","); var v := c[3].split_floats(","); var k := Karakter.new(); add_child(k); k.takim(c[0]); k.sec("kurt"); k.position = Vector3(y[0], y[1], y[2]); L.append([k, deg_to_rad(float(c[2])), v, float(c[4]), deg_to_rad(float(c[5])), int(c[6])])
	for f in 90:
		for l in L:
			if f < l[5]: l[0].guncelle(1 / 60.0, Basis(Vector3.UP, l[1]) * Vector3(l[2][1], 0, -l[2][0]), l[1], l[4], l[3])
			elif f == l[5]: l[0].agac.active = false
		await get_tree().process_frame
	vp.disable_3d = false
	for f in 26: await get_tree().process_frame # yansıma kutuları ve ışık otursun
	await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_jpg(a[1], .95); get_tree().quit()
