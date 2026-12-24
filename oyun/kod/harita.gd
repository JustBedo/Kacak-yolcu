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
			var q: Dictionary = _t.get(ad, _t.tas)
			if q.get("tur") == "duz": var d := StandardMaterial3D.new(); d.albedo_color = Color(q.renk[0], q.renk[1], q.renk[2]).linear_to_srgb(); d.roughness = q.puruz; d.metallic = q.metal; _m[ad] = d; return d
			var c := ShaderMaterial.new()
			if q.get("tur") == "yaprak": c.shader = load("res://golge/yaprak.gdshader"); c.set_shader_parameter(&"renk", load("res://doku/h_yaprak_renk.png")); c.set_shader_parameter(&"nor", load("res://doku/h_yaprak_nor.png")); _m[ad] = c; return c
			c.set_shader_parameter(&"benek", load("res://doku/benek.png"))
			if q.get("tur") == "kumas":
				c.shader = load("res://golge/kumas.gdshader"); c.set_shader_parameter(&"nor", _ph("rough_linen", "nor")); c.set_shader_parameter(&"a", Vector3(q.a[0], q.a[1], q.a[2])); c.set_shader_parameter(&"b", Vector3(q.b[0], q.b[1], q.b[2]))
				for k in ["serit", "gecir", "ruzgar"]: c.set_shader_parameter(k, q[k])
				if q.desen: c.set_shader_parameter(&"desenli", true); c.set_shader_parameter(&"desen", load("res://doku/h_%s.png" % q.desen))
				_m[ad] = c; return c
			c.shader = load("res://golge/yapi.gdshader")
			for k in ["renk", "nor", "orm"]:
				if q.doku[0] != "@": c.set_shader_parameter(k, _ph(q.doku, k))
				elif ResourceLoader.exists("res://doku/h_%s_%s.png" % [q.doku.substr(1), k]): c.set_shader_parameter(k, load("res://doku/h_%s_%s.png" % [q.doku.substr(1), k]))
			c.set_shader_parameter(&"boy", q.boy); c.set_shader_parameter(&"ton", Vector3(q.ton[0], q.ton[1], q.ton[2])); c.set_shader_parameter(&"doy", q.doy); c.set_shader_parameter(&"iri", q.get("iri", .12)); c.set_shader_parameter(&"metal", q.get("metal", 0.0)); s = c
	_m[ad] = s; return s
static var _n := {}
static func hazir(ad: String) -> Array: # hazır model (glTF) içindeki örgüler: [örgü, dönüşüm]
	if not _n.has(ad):
		var y := ""
		for f in ResourceLoader.list_directory("res://model/" + ad): if f.ends_with(".gltf"): y = "res://model/%s/%s" % [ad, f]
		var L := []
		if y == "": push_error("model yok: " + ad)
		else:
			var k: Node3D = load(y).instantiate()
			for o in k.find_children("*", "MeshInstance3D", true, false):
				var t: Transform3D = o.transform; var u: Node = o.get_parent()
				while u is Node3D and u != k: t = u.transform * t; u = u.get_parent()
				L.append([o.mesh, k.transform * t])
			k.free()
		_n[ad] = L
	return _n[ad]
var isiklar := [] # [yer, renk, güç, menzil]
func _init(parcalar: Array) -> void:
	for a in parcalar:
		var y := "res://varlik/h_%s.scn" % a
		if not ResourceLoader.exists(y): push_error("harita parçası yok: " + a); continue
		var k: Node3D = load(y).instantiate(); add_child(k)
		for o in k.find_children("*", "MeshInstance3D", true, false):
			for i in o.mesh.get_surface_count(): o.set_surface_override_material(i, malzeme(o.mesh.surface_get_name(i)))
			if o.name.ends_with("_golge"): o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
			if o.name.ends_with("_yaprak"): o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC
		for q in k.get_meta(&"nesne", []):
			var t := Transform3D(Basis(Vector3.UP, deg_to_rad(q.don)).scaled(Vector3.ONE * float(q.olcek)), Vector3(q.yer[0], q.yer[1], q.yer[2]))
			for m in hazir(q.ad): var o := MeshInstance3D.new(); o.mesh = m[0]; o.transform = t * m[1]; o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; o.visibility_range_end = 70.0; k.add_child(o)
		for q in k.get_meta(&"isik", []): isiklar.append([Vector3(q.yer[0], q.yer[1], q.yer[2]), Color(q.renk[0], q.renk[1], q.renk[2]), q.guc, q.menzil])
