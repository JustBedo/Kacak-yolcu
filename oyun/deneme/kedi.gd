extends Node3D
# Kedi duruşları: -- <çıktı.png> [açı] [yakınlık] [klipler: dur,otur ya da yuru:0.25] [postlar]
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var e := WorldEnvironment.new(); var v := Environment.new(); v.background_mode = Environment.BG_COLOR; v.background_color = Color(.62, .56, .48); v.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; v.ambient_light_color = Color(.62, .70, .82); v.ambient_light_energy = .6; v.tonemap_mode = Environment.TONE_MAPPER_AGX; e.environment = v; add_child(e)
	var l := DirectionalLight3D.new(); l.rotation_degrees = Vector3(-42, 40, 0); l.light_energy = 2.4; l.light_color = Color(1, .93, .82); l.shadow_enabled = true; l.directional_shadow_max_distance = 6; add_child(l)
	var z := MeshInstance3D.new(); var zp := PlaneMesh.new(); zp.size = Vector2(12, 12); z.mesh = zp; var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.50, .47, .43); zm.roughness = .9; z.material_override = zm; add_child(z)
	var K: PackedStringArray = (a[3] if a.size() > 3 else "dur,otur,yala,yat,somun,uyu,yuru:.1,yuru:.4,kos:.0,kos:.5,cok,sicra,gerin").split(","); var P: Array = Array((a[4] if a.size() > 4 else "tekir,sarman,smokin,uclu,boz,kara,beyaz").split(",")); var ac := deg_to_rad(float(a[1])) if a.size() > 1 else 0.0; var sut := ceili(sqrt(K.size() * 1.5))
	for i in K.size():
		var k := K[i].split(":"); var s := Skeleton3D.new(); Kedi.iskelet(s); add_child(s); var g := Kedi.govde(Kedi.POST[P[i % P.size()]], i * 1.7, s)
		Kedi.bagla(s); for o in s.get_children(): if o is MeshInstance3D: o.visibility_range_end = 0
		var T: Array = Kedi._t[k[0]]; var n: int = T[0].size(); var f := int(float(k[1]) * n) % n if k.size() > 1 else 0; s.position = Vector3((i % sut - (sut - 1) * .5) * .62, 0, 0).rotated(Vector3.UP, ac) + Vector3(0, 0, (i / sut - (ceili(float(K.size()) / sut) - 1) * .5) * .75).rotated(Vector3.UP, ac); s.rotation.y = 0; s.set_bone_pose_position(0, s.get_bone_rest(0).origin + T[0][f]); g.set_shader_parameter("kapak", T[3])
		for b in T[1][f].size(): s.set_bone_pose_rotation(b, T[1][f][b])
	var yk := float(a[2]) if a.size() > 2 else 1.0; var kam := Camera3D.new(); add_child(kam); kam.fov = 34.0 / yk; kam.near = .02; var yuk := .34 if yk >= 3 else 1.5; kam.position = Vector3(sin(ac) * 3.4, yuk, cos(ac) * 3.4); kam.look_at(Vector3(0, .17 if yk < 3 else .19, 0)); get_viewport().msaa_3d = Viewport.MSAA_4X
	for i in 6: await get_tree().process_frame
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png(a[0]); Derle.cik(get_tree())
