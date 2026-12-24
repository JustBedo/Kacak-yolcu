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
		"golge": var c := StandardMaterial3D.new(); c.cull_mode = BaseMaterial3D.CULL_DISABLED; s = c # yalnız gölge düşürür, iki yüzlü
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
const TON := {"covered_car": Color(1.75, 1.62, 1.42)} # hazır modelde renk çarpanı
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
				if TON.has(ad):
					for i in o.mesh.get_surface_count(): var m = o.mesh.surface_get_material(i); if m is BaseMaterial3D: m.albedo_color = TON[ad]
			k.free()
		_n[ad] = L
	return _n[ad]
var isiklar := [] # [yer, renk, güç, menzil]
func _init(parcalar: Array) -> void:
	for a in parcalar: ekle(a)
	if parcalar: isik()
func ekle(a: String) -> void:
	var y := "res://varlik/h_%s.scn" % a
	if not ResourceLoader.exists(y): push_error("harita parçası yok: " + a); return
	var k: Node3D = load(y).instantiate(); add_child(k)
	for o in k.find_children("*", "MeshInstance3D", true, false):
		for i in o.mesh.get_surface_count(): o.set_surface_override_material(i, malzeme(o.mesh.surface_get_name(i)))
		if o.name.ends_with("_golge"): o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
		if o.name.ends_with("_yaprak"): o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC
	for q in k.get_meta(&"nesne", []):
		var t := Transform3D(Basis(Vector3.UP, deg_to_rad(q.don)).scaled(Vector3.ONE * float(q.olcek)), Vector3(q.yer[0], q.yer[1], q.yer[2]))
		for m in hazir(q.ad): var o := MeshInstance3D.new(); o.mesh = m[0]; o.transform = t * m[1]; o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; o.visibility_range_end = 70.0; k.add_child(o)
	for q in k.get_meta(&"isik", []): isiklar.append([Vector3(q.yer[0], q.yer[1], q.yer[2]), Color(q.renk[0], q.renk[1], q.renk[2]), q.guc, q.menzil])
func isik() -> void:
	if ResourceLoader.exists("res://varlik/isik.res"): var g := LightmapGI.new(); g.name = "Isik"; g.light_data = load("res://varlik/isik.res"); add_child(g)
# yansıma kutuları: [orta, boy, kapalı mı]
const YANSIMA := [[Vector3(17, 6, 17.6), Vector3(19.4, 9.6, 18.2), false], [Vector3(15, 4.1, 6.8), Vector3(23, 5.2, 4.2), true], [Vector3(5.6, 4.1, 17.6), Vector3(4.2, 5.2, 18), true], [Vector3(37.2, 5.8, 6.6), Vector3(17.2, 9, 8.8), false], [Vector3(39.6, 5.6, 22.2), Vector3(17.2, 8.6, 16), false],
	[Vector3(54, 6, 24.6), Vector3(12.4, 9.4, 6.4), false], [Vector3(61.2, 6, 11.3), Vector3(22, 9.4, 16.2), false], [Vector3(67.8, 5.6, 30), Vector3(8.8, 8.6, 22), false], [Vector3(67.8, 4.4, 47.6), Vector3(8.8, 9.4, 13.4), false], [Vector3(61.2, 4, 61.2), Vector3(22.4, 8.4, 7.8), false], [Vector3(38.4, 4, 61.2), Vector3(24.4, 8.4, 9.9), false],
	[Vector3(16.2, 4, 61.8), Vector3(20.6, 8.4, 6.2), false], [Vector3(38.4, 4.6, 37), Vector3(7.7, 9.6, 14.4), false], [Vector3(38.4, 4, 50.2), Vector3(7.7, 8.4, 12.6), false], [Vector3(9, 4, 49.9), Vector3(6.2, 8.4, 5.4), false], [Vector3(12.6, 2.3, 42.6), Vector3(13.4, 4.8, 6.2), true], [Vector3(27, 1.8, 42), Vector3(15, 3.8, 3.2), true],
	[Vector3(16.2, 4.4, 33), Vector3(6.2, 9, 12.2), false], [Vector3(9, 2, 55.6), Vector3(4.6, 4.4, 5.4), true], [Vector3(29, 3.9, 19.2), Vector3(4.4, 4.4, 3.2), true], [Vector3(37.8, 4.2, 12.6), Vector3(4.8, 5, 3.8), true], [Vector3(48, 4, 6.6), Vector3(5, 4.6, 3.8), true], [Vector3(28.85, 3.5, 25.2), Vector3(3.7, 3.6, 8.3), true]]
func yansima(yakin = null) -> int: # yakin: yalnız bu noktaya yakın olanlar (deneme için)
	var n := 0
	for q in YANSIMA:
		if yakin != null and not AABB(q[0] - q[1] * .5, q[1]).grow(5.).has_point(yakin): continue
		n += 1; var r := ReflectionProbe.new(); r.position = q[0]; r.size = q[1]; r.interior = q[2]; r.ambient_mode = ReflectionProbe.AMBIENT_DISABLED; r.box_projection = true; r.enable_shadows = true; r.blend_distance = .6; r.max_distance = 70; r.mesh_lod_threshold = 4.; r.origin_offset = Vector3.ZERO if q[2] else Vector3(0, -1.2, 0); r.update_mode = ReflectionProbe.UPDATE_ONCE; add_child(r)
	return n
