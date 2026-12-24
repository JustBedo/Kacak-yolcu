# Deneme: üçüncü şahıs hareketleri. -- <kim> <silah> <hızx,hızy,çuk,eğim;...> <çıktı> 
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); add_child(Ortam.new()); var L := []; var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.42, .38, .33); zm.roughness = .95; var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(60, 60); z.mesh = pm; z.material_override = zm; add_child(z)
	var P := a[2].split(";"); var i := 0
	for p in P:
		var q := p.split_floats(","); var k := Karakter.new(); add_child(k); k.takim(("S" if i % 2 == 0 else "A") if a[0] == "ikisi" else a[0]); k.sec(a[1]); k.position = Vector3((i - (P.size() - 1) / 2.0) * 1.15, 0, 0); L.append([k, q]); i += 1
	var c := Camera3D.new(); add_child(c); c.fov = 30; c.position = Vector3(-P.size() * .55, 1.45, P.size() * 1.0 + 1.6); c.look_at(Vector3(0, .92, 0)); c.current = true
	get_viewport().disable_3d = true
	for f in 40:
		for l in L: l[0].guncelle(1 / 60.0, Vector3(-l[1][0], 0, l[1][1]), PI, l[1][3], l[1][2])
		await get_tree().process_frame
	get_viewport().disable_3d = false
	for f in 3: await get_tree().process_frame
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(a[3]); get_tree().quit()
