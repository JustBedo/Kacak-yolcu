class_name Zerre
extends MultiMeshInstance3D
# Güneş ışığında uçuşan toz zerreleri. Yerleri gölgelendirici belirler: her karede gözün çevresini sarar, hesabı ekran kartındadır
func _init(n := 700) -> void:
	var q := QuadMesh.new(); q.size = Vector2.ONE; var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; m.mesh = q; m.instance_count = n; var r := RandomNumberGenerator.new(); r.seed = 5
	for i in n: m.set_instance_transform(i, Transform3D(Basis.IDENTITY, Vector3(r.randf() * 11.0, r.randf() * 5.5, r.randf() * 11.0))); m.set_instance_custom_data(i, Color(r.randf(), r.randf(), r.randf() * r.randf(), 0))
	m.custom_aabb = AABB(Vector3(-300, -50, -300), Vector3(600, 150, 600)); multimesh = m; var g := ShaderMaterial.new(); g.shader = Depo.al("res://golge/zerre.gdshader"); material_override = g; cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; layers = Efekt.DUNYA_K; gi_mode = GeometryInstance3D.GI_MODE_DISABLED
