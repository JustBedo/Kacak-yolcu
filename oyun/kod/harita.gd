class_name Harita
extends Node3D
static var ad := "" # kurulu harita (Haritalar.HEPSI)
static var DOGUS: Dictionary
static var DOGUS_BAK: Dictionary
static var HEDEF: Dictionary
static var ALIM: Dictionary
static var YER: Array
static var ROTA: Dictionary
static var TOPLAN: Dictionary
static var ORTA: Array
static var TUT: Dictionary
static var PARCA: Array
static var ISARET: Array
static var YANSIMA: Array
static func _static_init() -> void: sec("tashan")
static func sec(a: String) -> void: # oynanacak haritayı değiştirir: bütün noktalar buradan okunur
	if not Haritalar.HEPSI.has(a) or a in Haritalar.GIZLI and not OS.is_debug_build(): a = "tashan"
	if a == ad: return
	ad = a; var v: Dictionary = Haritalar.HEPSI[a].veri.call()
	DOGUS = v.DOGUS
	DOGUS_BAK = v.DOGUS_BAK
	HEDEF = v.HEDEF
	ALIM = v.ALIM
	YER = v.YER
	ROTA = v.ROTA
	TOPLAN = v.TOPLAN
	ORTA = v.ORTA
	TUT = v.TUT
	PARCA = v.PARCA
	ISARET = v.ISARET
	YANSIMA = v.YANSIMA
static func dosya(yol: String) -> String: return yol if ad == "tashan" else yol.get_basename() + "_" + ad + "." + yol.get_extension() # haritaya özel dosya: veri/kasa.json -> veri/kasa_<harita>.json
static func baslik() -> String: return Haritalar.HEPSI[ad].ad
# Harita: örgü sahneleri, malzemeler, su, eşyalar ve ışıklar
# ---- oyun noktaları (metre; x doğu, z güney) ----
# doğuş yerleri: kımıldamadan ne karşı doğuş ne de düşmanın ilk 7 saniyede varabildiği bir yer görünür (deneme/dogus.gd)
# bomba alanları: [zemindeki dikdörtgen, en alt, en üst]
# botların bomba alanına giden yollarındaki ara noktalar, alan başına üç yol
# savunmanın tuttuğu yerler: [yer, baktığı nokta]; O orta
static func yer_adi(p: Vector3) -> String:
	for q in YER: if (q[1] as Rect2).has_point(Vector2(p.x, p.z)): return q[0]
	return ""
static func alan(p: Vector3) -> String:
	for a in HEDEF: if (HEDEF[a][0] as Rect2).has_point(Vector2(p.x, p.z)) and p.y > HEDEF[a][1] and p.y < HEDEF[a][2]: return a
	return ""
static func alan_orta(a: String) -> Vector3: var c: Vector2 = (HEDEF[a][0] as Rect2).get_center(); return Vector3(c.x, HEDEF[a][1] + .2, c.y)
static var _m := {}
static var _t: Dictionary = {}
static func _ph(ad: String, ek: String) -> Texture2D:
	var y := "res://doku/%s%s_%s.jpg" % ["" if ad.begins_with("oz_") else "ph_", ad, ek]; return load(y) if ResourceLoader.exists(y) else null
static func malzeme(ad: String) -> Material:
	if _m.has(ad): return _m[ad]
	if _t.is_empty(): _t = JSON.parse_string(FileAccess.get_file_as_string("res://veri/h_malzeme.json"))
	var s: Material
	match ad:
		"cam": var c := ShaderMaterial.new(); c.shader = load("res://golge/cam.gdshader"); c.set_shader_parameter(&"benek", load("res://doku/benek.png")); s = c
		"golge": var c := StandardMaterial3D.new(); c.cull_mode = BaseMaterial3D.CULL_DISABLED; s = c # yalnız gölge düşürür, iki yüzlü
		"karanlik": var c := StandardMaterial3D.new(); c.albedo_color = Color(.012, .011, .010); c.roughness = 1.0; c.metallic_specular = 0.0; s = c
		"fenercam": var c := StandardMaterial3D.new(); c.albedo_color = Color(.9, .62, .34); c.emission_enabled = true; c.emission = Color(1, .60, .26); c.emission_energy_multiplier = 2.2; c.roughness = .25; s = c
		"ledisik": var c := StandardMaterial3D.new(); c.albedo_color = Color(1, .98, .94); c.emission_enabled = true; c.emission = Color(1, .95, .86); c.emission_energy_multiplier = 3.0; s = c
		"su": var c := ShaderMaterial.new(); c.shader = load("res://golge/su.gdshader"); c.set_shader_parameter(&"benek", load("res://doku/benek.png")); s = c
		_:
			var q: Dictionary = _t.get(ad, _t.tas)
			if q.get("tur") == "duz": var d := StandardMaterial3D.new(); d.albedo_color = Color(q.renk[0], q.renk[1], q.renk[2]).linear_to_srgb(); d.roughness = q.puruz; d.metallic = q.metal; d.cull_mode = BaseMaterial3D.CULL_DISABLED if ad in ["bakir", "porselen", "camuzak"] else BaseMaterial3D.CULL_BACK; d.emission_enabled = q.get("isir", 0.0) > 0; d.emission = d.albedo_color; d.emission_energy_multiplier = 2.2 * q.get("isir", 0.0); _m[ad] = d; return d
			var c := ShaderMaterial.new()
			if q.get("tur") == "yaprak": c.shader = load("res://golge/yaprak.gdshader"); c.set_shader_parameter(&"renk", load("res://doku/h_yaprak_renk.png")); c.set_shader_parameter(&"nor", load("res://doku/h_yaprak_nor.png")); _m[ad] = c; return c
			c.set_shader_parameter(&"benek", load("res://doku/benek.png"))
			if q.get("tur") == "kumas":
				c.shader = load("res://golge/kumas.gdshader"); c.set_shader_parameter(&"nor", _ph("rough_linen", "nor")); c.set_shader_parameter(&"a", Vector3(q.a[0], q.a[1], q.a[2])); c.set_shader_parameter(&"b", Vector3(q.b[0], q.b[1], q.b[2]))
				for k in ["serit", "gecir", "ruzgar"]: c.set_shader_parameter(k, q[k])
				c.set_shader_parameter(&"gunes", Sis.gunes)
				if q.desen: c.set_shader_parameter(&"desenli", true); c.set_shader_parameter(&"desen", load("res://doku/h_%s.png" % q.desen))
				_m[ad] = c; return c
			c.shader = load("res://golge/yapi.gdshader")
			for k in ["renk", "nor", "orm"]:
				if q.doku[0] != "@": c.set_shader_parameter(k, _ph(q.doku, k))
				elif ResourceLoader.exists("res://doku/h_%s_%s.png" % [q.doku.substr(1), k]): c.set_shader_parameter(k, load("res://doku/h_%s_%s.png" % [q.doku.substr(1), k]))
			c.set_shader_parameter(&"boy", q.boy); c.set_shader_parameter(&"ton", Vector3(q.ton[0], q.ton[1], q.ton[2])); c.set_shader_parameter(&"doy", q.doy); c.set_shader_parameter(&"iri", q.get("iri", .12)); c.set_shader_parameter(&"metal", q.get("metal", 0.0)); c.set_shader_parameter(&"kirguc", q.get("kir", 1.0)); c.set_shader_parameter(&"ic", .45 if ad == "comlek" else .10); s = c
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
# Haritayı yükleme ekranıyla parça parça kurar. Yansıma kutuları bir kez çekilir; bunun için hepsini gören bir kamera gerekir
static func yukle(s: Node3D) -> Harita:
	Ayarlar.sinir(false); var h: Harita = await _yukle(s); Ayarlar.sinir(); return h # adımlar kare sayarak ilerler: kare sınırı yüklemeyi uzatırdı
static func _yukle(s: Node3D) -> Harita: # sahne bu sırada kapanabilir (oda sahibi çıkar): her beklemeden sonra bakılır
	var t := s.get_tree(); var p := Perde.new(Haritalar.HEPSI[ad].buyuk, "Bomba  ·  A ve B alanı", dosya("res://doku/yukle_%d.jpg" % (randi() % 3))); s.add_child(p); await t.process_frame; await t.process_frame
	if not sag(s): return null
	var h := Harita.new([]); s.add_child(h); var z := Zerre.new(); z.add_to_group(&"zerre"); h.add_child(z)
	if "ort" in s and s.ort: s.ort.huzme = true
	p.dilim(0, .25); p.yaz("silahlar ve karakterler okunuyor"); await Depo.yukle(t, p.oran); await Derle.basla(t)
	if not sag(s): return null
	# parçalar 3B çizim kapalıyken kurulur, programları bitince eklenir (bkz. Derle)
	p.dilim(.25, .4); p.yaz(baslik() + " kuruluyor"); var gor := s.get_viewport(); var kapali: bool = not s.uc_boyut if s is Sahne else gor.disable_3d; gor.disable_3d = true; var K: Array[Node3D] = []
	for i in PARCA.size():
		K.append(h.kur(PARCA[i])); p.oran((i + 1.0) / PARCA.size()); await t.process_frame
		if not sag(s): _birak(K); return null
	await Derle.bekle(t, p)
	if not sag(s): _birak(K); return null
	gor.disable_3d = kapali; p.dilim(.4, .6); p.yaz("sokaklar yerleşiyor"); print_verbose("Harita: parçalar ekleniyor")
	for i in K.size():
		h.add_child(K[i]); p.oran((i + 1.0) / K.size()); await t.process_frame; await t.process_frame
		if not sag(s): _birak(K); return null
	p.dilim(.6, 1); p.yaz("ışık ve yansımalar yerleşiyor"); print_verbose("Harita: ışık"); h.isik(); h.isaret(); await t.process_frame
	if not sag(s): return null
	if DisplayServer.get_name() != "headless" and not OS.has_environment("YANSIMASIZ"):
		var n := h.yansima() * 15 + 4; var k := Camera3D.new(); k.position = Vector3(42, 105, 37) if ad == "kampus" else Vector3(38, 95, 34); k.rotation.x = -PI / 2; k.fov = 60; k.far = 200; k.cull_mask = YANSIMA_K; s.add_child(k); k.make_current(); var e := gor.mesh_lod_threshold; gor.use_occlusion_culling = false; gor.mesh_lod_threshold = 12 # kamera kutuları görür, haritayı çizmez: her karede yalnız bir kutunun bir yüzü çizilir
		for i in n:
			await t.process_frame
			if not sag(s): break
			if i % 6 == 0: p.oran(float(i) / n)
		gor.mesh_lod_threshold = e; gor.use_occlusion_culling = true
		if not sag(s): return null
		k.queue_free()
	if s is Sahne: p.yaz("son hazırlıklar"); await Isitma.yap(s, p, {"tashan": Vector3(41.5, 3.2, 19), "kampus": Vector3(49.6, 3.9, 21.6), "halic": Vector3(52.6, 4.1, 20.6)}[ad])
	if not sag(s): return null
	p.queue_free(); return h
static func sag(s) -> bool: return is_instance_valid(s) and s.is_inside_tree()
static func _birak(K: Array[Node3D]) -> void: # sahneye giremeden kalan parçalar
	for i in K.size(): if is_instance_valid(K[i]) and not K[i].is_inside_tree(): K[i].queue_free()
var isiklar := [] # [yer, renk, güç, menzil]
func _init(parcalar: Array) -> void:
	for a in parcalar: ekle(a)
	if parcalar: isik(); isaret()
func ekle(a: String) -> void: add_child(kur(a))
func kur(a: String) -> Node3D:
	var y := "res://varlik/h_%s.scn" % a
	if not ResourceLoader.exists(y): push_error("harita parçası yok: " + a); return Node3D.new()
	var k: Node3D = load(y).instantiate()
	for o in k.find_children("*", "MeshInstance3D", true, false):
		for i in o.mesh.get_surface_count(): o.set_surface_override_material(i, malzeme(o.mesh.surface_get_name(i)))
		if o.name.ends_with("_golge"): o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY; o.gi_mode = GeometryInstance3D.GI_MODE_DISABLED
		elif not o.name.ends_with("_yaprak"): o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF # gölgesini bölgenin tek parça gölge örgüsü düşürür
		if o.name.ends_with("_yaprak"): o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC
		if a.ends_with("ufuk"): o.gi_mode = GeometryInstance3D.GI_MODE_DISABLED; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for q in k.get_meta(&"nesne", []):
		var t := Transform3D(Basis(Vector3.UP, deg_to_rad(q.don)).scaled(Vector3.ONE * float(q.olcek)), Vector3(q.yer[0], q.yer[1], q.yer[2]))
		for m in hazir(q.ad): var o := MeshInstance3D.new(); o.mesh = m[0]; o.transform = t * m[1]; o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; o.visibility_range_end = 70.0; k.add_child(o)
	for q in k.get_meta(&"isik", []): isiklar.append([Vector3(q.yer[0], q.yer[1], q.yer[2]), Color(q.renk[0], q.renk[1], q.renk[2]), q.guc, q.menzil])
	if a.ends_with("esya"): k.add_child(_kasalar())
	return k
# sandıkların içindeki karanlık kutular: tahtaların arasından güneşli zemin görünmesin (atolye/harita/kasaici.py)
static func _kasalar() -> MultiMeshInstance3D:
	var L: Array = JSON.parse_string(FileAccess.get_file_as_string(dosya("res://veri/kasa.json"))); var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.mesh = BoxMesh.new(); m.mesh.size = Vector3.ONE * 2; m.instance_count = L.size()
	for i in L.size(): var q: Array = L[i]; m.set_instance_transform(i, Transform3D(Basis(Vector3.UP, deg_to_rad(q[3])) * Basis.from_scale(Vector3(q[4], q[5], q[6])), Vector3(q[0], q[1], q[2])))
	var o := MultiMeshInstance3D.new(); o.multimesh = m; o.material_override = malzeme("karanlik"); o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; return o
# duvarlardaki boyalı yol işaretleri (atolye/harita/isaretler.py): [harf, yer, duvarın baktığı yön, ok (-1 sol, 0 yok, 1 sağ)]
func isaret() -> void:
	for q in ISARET:
		var n: Vector3 = q[2]; var b := Basis(Vector3.UP.cross(n), n, Vector3.DOWN); var ok: int = q[3]
		_boya("h_isr_" + q[0], Transform3D(b, q[1] + Vector3.UP * (.28 if ok else 0.0)), Vector2.ONE * (1.2 if ok else 1.75))
		if ok: _boya("h_isr_ok", Transform3D(b.rotated(n, 0.0 if ok > 0 else PI), q[1] + Vector3.DOWN * .64), Vector2(1.16, .58))
func _boya(ad: String, t: Transform3D, boy: Vector2) -> void:
	var d := Decal.new(); d.texture_albedo = Depo.al("res://doku/%s.png" % ad); d.transform = t; d.size = Vector3(boy.x, .3, boy.y); d.cull_mask = Efekt.DUNYA_K; d.upper_fade = 1e-3; d.lower_fade = 1e-3; d.normal_fade = .4; d.albedo_mix = .94; d.distance_fade_enabled = true; d.distance_fade_begin = 55; d.distance_fade_length = 12; add_child(d)
func isik() -> void:
	var iy := dosya("res://varlik/isik.res")
	if ResourceLoader.exists(iy): var g := LightmapGI.new(); g.name = "Isik"; g.light_data = load(iy); add_child(g)
# yansıma kutuları: [orta, boy, kapalı mı]
const YANSIMA_K := 1 << 19 # yükleme kamerasının gördüğü tek katman
func yansima(yakin = null) -> int: # yakin: yalnız bu noktaya yakın olanlar (deneme için)
	var n := 0
	for q in YANSIMA:
		if yakin != null and not AABB(q[0] - q[1] * .5, q[1]).grow(5.).has_point(yakin): continue
		n += 1; var r := ReflectionProbe.new(); r.position = q[0]; r.size = q[1]; r.interior = q[2]; r.ambient_mode = ReflectionProbe.AMBIENT_DISABLED; r.box_projection = true; r.enable_shadows = true; r.blend_distance = .6; r.max_distance = 70; r.mesh_lod_threshold = 4.; r.origin_offset = Vector3.ZERO if q[2] else Vector3(0, -1.2, 0); r.update_mode = ReflectionProbe.UPDATE_ONCE; r.layers = 1 | YANSIMA_K; add_child(r)
	return n
