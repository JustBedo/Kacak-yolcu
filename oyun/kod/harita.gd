class_name Harita
extends Node3D
# Harita: örgü sahneleri, malzemeler, su, eşyalar ve ışıklar
static var _m := {}
static var _t: Dictionary = {}
static func _ph(ad: String, ek: String) -> Texture2D:
	var y := "res://doku/ph_%s_%s.jpg" % [ad, ek]; return load(y) if ResourceLoader.exists(y) else null
static func malzeme(ad: String) -> Material:
	if _m.has(ad): return _m[ad]
	if _t.is_empty(): _t = JSON.parse_string(FileAccess.get_file_as_string("res://veri/h_malzeme.json"))
	var s: Material
	match ad:
		"cam": var c := StandardMaterial3D.new(); c.albedo_color = Color(.035, .045, .05); c.roughness = .06; c.metallic_specular = .8; s = c
		"karanlik": var c := StandardMaterial3D.new(); c.albedo_color = Color(.012, .011, .010); c.roughness = 1.0; c.metallic_specular = 0.0; s = c
		"fenercam": var c := StandardMaterial3D.new(); c.albedo_color = Color(.9, .62, .34); c.emission_enabled = true; c.emission = Color(1, .60, .26); c.emission_energy_multiplier = 2.2; c.roughness = .25; s = c
		"su": var c := ShaderMaterial.new(); c.shader = load("res://golge/su.gdshader"); c.set_shader_parameter(&"benek", load("res://doku/benek.png")); s = c
		_:
			var q: Dictionary = _t.get(ad, _t.tas); var c := ShaderMaterial.new(); c.shader = load("res://golge/yapi.gdshader"); c.set_shader_parameter(&"benek", load("res://doku/benek.png"))
			for k in ["renk", "nor", "orm"]: c.set_shader_parameter(k, _ph(q.doku, k))
			c.set_shader_parameter(&"boy", q.boy); c.set_shader_parameter(&"ton", Vector3(q.ton[0], q.ton[1], q.ton[2])); c.set_shader_parameter(&"doy", q.doy); c.set_shader_parameter(&"iri", q.get("iri", .12)); c.set_shader_parameter(&"metal", q.get("metal", 0.0)); s = c
	_m[ad] = s; return s
func _init(parcalar: Array) -> void:
	for a in parcalar:
		var y := "res://varlik/h_%s.scn" % a
		if not ResourceLoader.exists(y): push_error("harita parçası yok: " + a); continue
		var k: Node3D = load(y).instantiate(); add_child(k)
		for o in k.find_children("*", "MeshInstance3D", true, false):
			for i in o.mesh.get_surface_count(): o.set_surface_override_material(i, malzeme(o.mesh.surface_get_name(i)))
