extends Node3D
# Güvercin pozları: -- <çıktı.png> [açı] [yakınlık]
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var e := WorldEnvironment.new(); var v := Environment.new(); v.background_mode = Environment.BG_COLOR; v.background_color = Color(.62, .56, .48); v.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; v.ambient_light_color = Color(.62, .70, .82); v.ambient_light_energy = .55; v.tonemap_mode = Environment.TONE_MAPPER_AGX; e.environment = v; add_child(e)
	var l := DirectionalLight3D.new(); l.rotation_degrees = Vector3(-42, 40, 0); l.light_energy = 2.6; l.light_color = Color(1, .93, .82); l.shadow_enabled = true; l.directional_shadow_max_distance = 6; add_child(l)
	var z := MeshInstance3D.new(); var zp := PlaneMesh.new(); zp.size = Vector2(12, 12); z.mesh = zp; var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.62, .54, .43); zm.roughness = .9; z.material_override = zm; add_child(z)
	# [yer, sağa sola dönüş, gövde eğimi, kanat açısı, açıklık, baş, uç açısı, adım, renk]
	var P := [[Vector3(-.62, 0, 0), 90, 0, 0, 0, 0, 0, 0, Color.WHITE], [Vector3(-.30, 0, .05), 35, 0, 0, 0, .15, 0, .45, Color(.62, .64, .68)], [Vector3(.02, 0, .0), 120, -.30, 0, 0, 1.75, 0, 0, Color(1.5, 1.5, 1.48)], [Vector3(.34, 0, .02), 180, 0, 0, 0, -.1, 0, -.4, Color(1.1, .82, .66)], [Vector3(.62, 0, .05), -60, 0, 0, 0, 0, 0, .2, Color.WHITE],
		[Vector3(-.45, .52, 0), 60, .15, .95, 1, .5, .15, 0, Color.WHITE], [Vector3(.12, .50, 0), 150, -.30, .10, 1, .75, .05, 0, Color(.7, .72, .76)], [Vector3(.62, .55, -.1), 20, -.25, -.65, 1, .7, -.35, 0, Color(1.45, 1.45, 1.42)]]
	var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; mm.use_custom_data = true; mm.mesh = load("res://varlik/guvercin.res"); mm.instance_count = P.size()
	for i in P.size(): var p: Array = P[i]; mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, deg_to_rad(p[1])) * Basis(Vector3.RIGHT, p[2]), p[0])); mm.set_instance_custom_data(i, Color(p[3], p[4], p[5], p[6])); var r: Color = p[8]; mm.set_instance_color(i, Color(r.r, r.g, r.b, p[7]))
	var g := MultiMeshInstance3D.new(); g.multimesh = mm; var m := ShaderMaterial.new(); m.shader = load("res://golge/guvercin.gdshader")
	for k in ["renk", "orm", "nor"]: m.set_shader_parameter(k, load("res://doku/guvercin_%s.png" % k))
	g.material_override = m; add_child(g); var yk := float(a[2]) if a.size() > 2 else 1.0
	var kam := Camera3D.new(); add_child(kam); kam.fov = 30.0 / yk; var ac := deg_to_rad(float(a[1])) if a.size() > 1 else 0.0; kam.position = Vector3(sin(ac) * 2.6, .75, cos(ac) * 2.6); kam.look_at(Vector3(0, .32, 0) if yk < 1.5 else Vector3(-.3, .12, 0)); get_viewport().msaa_3d = Viewport.MSAA_4X
	for i in 6: await get_tree().process_frame
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png(a[0]); Derle.cik(get_tree())
