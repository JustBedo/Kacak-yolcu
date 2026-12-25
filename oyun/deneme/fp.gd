# Deneme: birinci şahıs kollar ve silah, gerçek ışıkla. -- <kim> <silah> <klip> <zaman,zaman,...> <çıktı öneki> [fov]
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var kim := a[0]; var sil := a[1]; var fov := float(a[5]) if a.size() > 5 else 54.0
	var gj: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://veri/gok.json"))
	var ort := WorldEnvironment.new(); var e := Environment.new(); var sky := Sky.new(); var sm := PanoramaSkyMaterial.new(); sm.panorama = load("res://doku/gok.hdr"); sky.sky_material = sm; sky.radiance_size = Sky.RADIANCE_SIZE_256; e.background_mode = Environment.BG_SKY; e.sky = sky; e.ambient_light_source = Environment.AMBIENT_SOURCE_SKY; e.tonemap_mode = Environment.TONE_MAPPER_AGX; e.tonemap_exposure = 1.0; e.ssao_enabled = true; e.ssao_radius = .35; e.ssao_intensity = 2.0; e.glow_enabled = true; ort.environment = e; add_child(ort)
	var y := Vector3(gj.yon[0], gj.yon[1], gj.yon[2]); var g := DirectionalLight3D.new(); g.look_at_from_position(y, Vector3.ZERO); g.light_energy = 3.2; g.light_color = Color(1, .93, .82); g.shadow_enabled = true; g.light_angular_distance = .5; g.directional_shadow_max_distance = 30; add_child(g)
	var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.46, .40, .33); zm.roughness = .95; var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(40, 40); z.mesh = pm; z.material_override = zm; add_child(z)
	for i in 3:
		var d := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = Vector3(14, 4, .4) if i == 0 else Vector3(.4, 4, 9); d.mesh = b; d.position = [Vector3(0, 2, -9), Vector3(7, 2, -7), Vector3(-7, 2, -7)][i]; d.material_override = zm; add_child(d)
	var k := Camera3D.new(); k.position = Vector3(0, 1.62, 0); k.fov = fov; k.near = .02; add_child(k); k.current = true
	var kok := Node3D.new(); k.add_child(kok); var isk: Skeleton3D = load("res://varlik/iskelet.scn").instantiate(); isk.name = "Iskelet"; kok.add_child(isk)
	var m := MeshInstance3D.new(); m.mesh = load("res://varlik/fp_%s.res" % kim); m.skin = load("res://varlik/deri.res"); isk.add_child(m); m.skeleton = m.get_path_to(isk); Malzeme.ver(m); m.extra_cull_margin = 2
	var s := Node3D.new(); s.name = "silah"; kok.add_child(s); var j: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://veri/s_%s.json" % sil))
	for q in j.gruplar:
		var o := MeshInstance3D.new(); o.name = q; o.mesh = load("res://varlik/s_%s_%s.res" % [sil, q]); s.add_child(o); Malzeme.ver(o)
	var ap := AnimationPlayer.new(); kok.add_child(ap); var l := AnimationLibrary.new(); l.add_animation("k", load("res://varlik/k_%s.res" % a[2])); ap.add_animation_library("", l); ap.play("k"); var n := 0
	for t in a[3].split(","):
		ap.seek(float(t), true); ap.pause()
		for i in (6 if n == 0 else 2): await get_tree().process_frame
		await RenderingServer.frame_post_draw
		get_viewport().get_texture().get_image().save_png("%s%d.png" % [a[4], n]); n += 1; ap.play("k")
	Derle.cik(get_tree())
