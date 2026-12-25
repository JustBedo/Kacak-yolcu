# Oyunun simgesi: kasklı savunan, düz zemin önünde. -- deneme <çıktı.png> "<kamera x,y,z>><bakılan x,y,z>><açı>" [gövde yönü°] [kafa eğimi°]
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); Ayarlar.yukle(); Ayarlar.d.kalite = 3; Ayarlar.d.olcek = 1.0; var vp := get_viewport(); vp.disable_3d = true; var ort := Ortam.new(); add_child(ort); Ayarlar.uygula(vp, ort); var e: Environment = ort.e
	e.background_mode = Environment.BG_COLOR; e.background_color = Color(1.0, .30, .035); e.background_energy_multiplier = 1.0; e.reflected_light_source = Environment.REFLECTION_SOURCE_SKY; e.ambient_light_source = Environment.AMBIENT_SOURCE_SKY; e.ambient_light_energy = .55; e.fog_enabled = false; e.volumetric_fog_enabled = false; e.glow_enabled = true
	ort.gunes.visible = false
	for q in [[Vector3(-1.6, 2.6, -2.4), Color(1, .90, .78), 9.0, 34.0], [Vector3(1.7, 2.3, 1.6), Color(1, .42, .10), 34.0, 30.0], [Vector3(-1.9, 1.9, 1.5), Color(.35, .55, 1), 12.0, 30.0]]:
		var g := SpotLight3D.new(); g.light_color = q[1]; g.light_energy = q[2]; g.spot_range = 9; g.spot_angle = q[3]; g.shadow_enabled = true; g.light_size = .08; g.position = q[0]; add_child(g); g.look_at(Vector3(0, 1.62, 0))
	var k := Karakter.new(); add_child(k); k.takim("S"); k.sec("pars"); var yaw := deg_to_rad(float(a[3]) if a.size() > 3 else 0.0); var eg := deg_to_rad(float(a[4]) if a.size() > 4 else 0.0)
	var q := a[2].split(">"); var p := q[0].split_floats(","); var b := q[1].split_floats(","); var K := Camera3D.new(); add_child(K); K.position = Vector3(p[0], p[1], p[2]); K.look_at(Vector3(b[0], b[1], b[2])); K.fov = float(q[2]); K.make_current()
	for f in 60: k.guncelle(1 / 60.0, Vector3.ZERO, yaw, eg, 0.0); await get_tree().process_frame
	vp.disable_3d = false
	for f in 12: await get_tree().process_frame
	await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_png(a[1]); print("resim ", Time.get_ticks_msec() / 1000); Derle.cik(get_tree())
