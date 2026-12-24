# Patlama resimleri: -- deneme <önek> <boy>
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); Ayarlar.yukle(); add_child(Ortam.new()); var w := Dunya.new(get_world_3d().direct_space_state); var ef := Efekt.new(w); add_child(ef); var m := StandardMaterial3D.new(); m.albedo_color = Color(.52, .47, .40); m.roughness = .95
	for q in [[Vector3(0, -.5, 0), Vector3(60, 1, 60)], [Vector3(-7, 2, -7), Vector3(8, 4, 1)], [Vector3(5, .6, -3), Vector3(1.2, 1.2, 1.2)]]: var b := StaticBody3D.new(); b.position = q[0]; var s := CollisionShape3D.new(); s.shape = BoxShape3D.new(); s.shape.size = q[1]; b.add_child(s); var o := MeshInstance3D.new(); o.mesh = BoxMesh.new(); o.mesh.size = q[1]; o.material_override = m; b.add_child(o); add_child(b)
	var K := Camera3D.new(); add_child(K); K.position = Vector3(3, 1.7, 14); K.look_at(Vector3(0, 2.2, 0)); K.fov = 55
	for i in 6: await get_tree().physics_frame
	ef.patlama(Vector3(0, .1, 0), float(a[2])); var t := 0.0
	for z in [.034, .10, .22, .45, 1.0, 2.2]:
		while t < z - .001: await get_tree().process_frame; t += 1.0 / 60
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_jpg(a[1] + "%d.jpg" % int(z * 1000), .92)
	get_tree().quit()
