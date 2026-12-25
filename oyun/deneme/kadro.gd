# Deneme: takım duruşları, haritasız düz zeminde. -- <A|S> "<silah,taşıma,rahat,dönüş,çömelme>;..." <çıktı> [kamera yanı]
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); add_child(Ortam.new()); var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.42, .38, .33); zm.roughness = .95; var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(60, 60); z.mesh = pm; z.material_override = zm; add_child(z); var L := []; var P := a[1].split(";")
	for i in P.size():
		var q := P[i].split(","); var k := Karakter.new(); add_child(k); k.takim(("S" if i % 2 == 0 else "A") if a[0] == "ikisi" else a[0], int(OS.get_environment("EK")) + (i / 2 if a[0] == "ikisi" else i)); k.sec(q[0]); k.kol.tasima = q[1]; k.kol.rahat = float(q[2]); k.position = Vector3((i - (P.size() - 1) / 2.0) * 1.05, 0, 0); L.append([k, float(q[3]), float(q[4])])
	var c := Camera3D.new(); add_child(c); c.fov = 28; c.position = Vector3(float(a[3]) if a.size() > 3 else 0.0, 1.35, 5.4); c.look_at(Vector3(0, .98, 0));
	if OS.has_environment("YAKIN"): c.fov = 9.5; c.position.y = 1.80; c.look_at(Vector3(0, 1.60, 0)) # yalnız başlar
	if OS.has_environment("KAM"): var q := OS.get_environment("KAM").split_floats(","); c.position = Vector3(q[0], q[1], q[2]); c.look_at(Vector3(q[3], q[4], q[5])); c.fov = q[6] # KAM=göz,hedef,fov
	c.current = true; get_viewport().disable_3d = true
	for f in 40:
		for l in L: l[0].guncelle(1 / 60.0, Vector3.ZERO, PI + deg_to_rad(l[1]), -.03, l[2])
		await get_tree().process_frame
	get_viewport().disable_3d = false
	for f in 3: await get_tree().process_frame
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png(a[2]); Derle.cik(get_tree())
