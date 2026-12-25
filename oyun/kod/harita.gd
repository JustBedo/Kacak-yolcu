class_name Harita
extends Node3D
# Harita: örgü sahneleri, malzemeler, su, eşyalar ve ışıklar
# ---- oyun noktaları (metre; x doğu, z güney) ----
# doğuş yerleri: kımıldamadan ne karşı doğuş ne de düşmanın ilk 7 saniyede varabildiği bir yer görünür (deneme/dogus.gd)
const DOGUS := {"A": [Vector3(31.68, 0, 58.32), Vector3(29.88, 0, 60), Vector3(27.72, 0, 61.44), Vector3(30.24, 0, 63.24), Vector3(44.88, 0, 58.32), Vector3(47.52, 0, 58.8), Vector3(45.84, 0, 61.08), Vector3(48.48, 0, 61.56)],
	"S": [Vector3(29.9, 1.8, 6.2), Vector3(31.5, 1.8, 7.5), Vector3(30.2, 1.8, 8.8), Vector3(32.3, 1.8, 8.6), Vector3(44.6, 1.8, 5.2), Vector3(43.2, 1.8, 6.6), Vector3(44.7, 1.8, 7.7), Vector3(42.9, 1.8, 8.1)]}
const DOGUS_BAK := {"A": Vector3(38.4, 0, 51.6), "S": Vector3(37.8, 1.8, 15.6)} # doğunca bakılan yer
# bomba alanları: [zemindeki dikdörtgen, en alt, en üst]
const HEDEF := {"A": [Rect2(55.2, 4.8, 12.6, 8.64), 1.6, 5.3], "B": [Rect2(8.16, 9.6, 10.32, 11.28), 1.6, 5.3]}
const ALIM := {"A": Rect2(26.4, 56.4, 24, 9.6), "S": Rect2(28.8, 2.4, 16.8, 8.4)} # satın alma alanı
const YER := [["Saldırı doğuş", Rect2(26.4, 56.4, 24, 9.6)], ["Doğu yolu", Rect2(50.4, 57.6, 21.6, 7.2)], ["A uzun", Rect2(63.6, 19.2, 8.4, 38.4)], ["A alanı", Rect2(50.4, 3.6, 21.6, 11.52)], ["A balkon", Rect2(50.4, 15.12, 13.2, 6.48)], ["A kısa", Rect2(48, 21.6, 12, 6)], ["Orta sokak", Rect2(34.8, 30, 7.2, 26.4)], ["Çarşı", Rect2(31.2, 14.4, 16.8, 15.6)], ["Dükkan", Rect2(26.4, 21, 4.8, 9)], ["B kapı", Rect2(26.4, 17.4, 4.8, 3.6)], ["Han avlusu", Rect2(3.6, 4.8, 22.8, 21.6)], ["Abbara", Rect2(6, 39.6, 13.2, 19.2)], ["Alt geçit", Rect2(19.2, 40.2, 15.6, 3.6)], ["B merdiven", Rect2(13.2, 26.4, 6, 13.2)], ["Batı yolu", Rect2(6, 58.8, 20.4, 6)], ["Savunma doğuş", Rect2(28.8, 2.4, 16.8, 8.4)], ["Kemer", Rect2(34.8, 10.8, 6, 3.6)], ["A geçit", Rect2(45.6, 4.2, 4.8, 4.8)], ["B geçit", Rect2(26.4, 5.4, 2.4, 3.6)]]
# botların bomba alanına giden yollarındaki ara noktalar, alan başına üç yol
const ROTA := {"A": [[Vector3(63.6, 0, 61.2), Vector3(67.8, 0, 57), Vector3(67.8, 1.8, 31.2), Vector3(66.6, 1.8, 16.8)], [Vector3(38.4, 0, 50.4), Vector3(32.4, 0, 42), Vector3(38.4, 1.8, 26.4), Vector3(50.4, 1.8, 24.6), Vector3(57.6, 3.6, 22.8), Vector3(57, 3.6, 17.4)], [Vector3(38.4, 0, 50.4), Vector3(32.4, 0, 42), Vector3(38.4, 1.8, 26.4), Vector3(37.8, 1.8, 12.6), Vector3(48, 1.8, 6.6)]],
	"B": [[Vector3(9.6, 0, 61.2), Vector3(9, 0, 48), Vector3(16.2, 0, 40.8), Vector3(16.2, 1.8, 25.2)], [Vector3(38.4, 0, 50.4), Vector3(28.8, 0, 42), Vector3(16.2, 0, 40.8), Vector3(16.2, 1.8, 25.2)], [Vector3(38.4, 0, 50.4), Vector3(32.4, 0, 42), Vector3(37.2, 1.8, 26.4), Vector3(30, 1.8, 19.2), Vector3(24, 1.8, 19.2)]]}
const TOPLAN := {"A": [0, 1, 1], "B": [2, 2, 1]} # her yolda, alana birlikte girmek için beklenen ara noktanın sırası
const ORTA := [Vector3(38.4, 0, 45), Vector3(38.4, 1.8, 30)] # tek başına önden yoklayan botun gittiği yer (saldıran, savunan)
# savunmanın tuttuğu yerler: [yer, baktığı nokta]; O orta
const TUT := {"A": [[Vector3(53.4, 1.8, 6.6), Vector3(69.6, 1.8, 16.8)], [Vector3(70.32, 1.8, 7.8), Vector3(67.2, 1.8, 24)], [Vector3(61.2, 3.6, 17.28), Vector3(57.6, 1.8, 24)], [Vector3(56.64, 1.8, 8.88), Vector3(66, 1.8, 16.8)], [Vector3(52.08, 1.8, 12.6), Vector3(60, 1.8, 14.4)]],
	"B": [[Vector3(5.28, 1.8, 12), Vector3(16.2, 1.8, 25.2)], [Vector3(23.52, 1.8, 11.28), Vector3(16.2, 1.8, 25.2)], [Vector3(19.68, 1.8, 6.48), Vector3(26.4, 1.8, 19.2)], [Vector3(22.32, 1.8, 24.96), Vector3(15.6, 1.8, 25.2)], [Vector3(5.52, 1.8, 22.08), Vector3(16.2, 1.8, 25.2)]],
	"O": [[Vector3(43.2, 1.8, 15.48), Vector3(38.4, 1.8, 36)], [Vector3(28.8, 1.8, 25.68), Vector3(38.4, 1.8, 28.8)], [Vector3(37.2, 1.8, 9.12), Vector3(38.4, 1.8, 33.6)]]}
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
	var y := "res://doku/ph_%s_%s.jpg" % [ad, ek]; return load(y) if ResourceLoader.exists(y) else null
static func malzeme(ad: String) -> Material:
	if _m.has(ad): return _m[ad]
	if _t.is_empty(): _t = JSON.parse_string(FileAccess.get_file_as_string("res://veri/h_malzeme.json"))
	var s: Material
	match ad:
		"cam": var c := ShaderMaterial.new(); c.shader = load("res://golge/cam.gdshader"); c.set_shader_parameter(&"benek", load("res://doku/benek.png")); s = c
		"golge": var c := StandardMaterial3D.new(); c.cull_mode = BaseMaterial3D.CULL_DISABLED; s = c # yalnız gölge düşürür, iki yüzlü
		"karanlik": var c := StandardMaterial3D.new(); c.albedo_color = Color(.012, .011, .010); c.roughness = 1.0; c.metallic_specular = 0.0; s = c
		"fenercam": var c := StandardMaterial3D.new(); c.albedo_color = Color(.9, .62, .34); c.emission_enabled = true; c.emission = Color(1, .60, .26); c.emission_energy_multiplier = 2.2; c.roughness = .25; s = c
		"su": var c := ShaderMaterial.new(); c.shader = load("res://golge/su.gdshader"); c.set_shader_parameter(&"benek", load("res://doku/benek.png")); s = c
		_:
			var q: Dictionary = _t.get(ad, _t.tas)
			if q.get("tur") == "duz": var d := StandardMaterial3D.new(); d.albedo_color = Color(q.renk[0], q.renk[1], q.renk[2]).linear_to_srgb(); d.roughness = q.puruz; d.metallic = q.metal; d.cull_mode = BaseMaterial3D.CULL_DISABLED if ad in ["bakir", "porselen", "camuzak"] else BaseMaterial3D.CULL_BACK; _m[ad] = d; return d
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
			c.set_shader_parameter(&"boy", q.boy); c.set_shader_parameter(&"ton", Vector3(q.ton[0], q.ton[1], q.ton[2])); c.set_shader_parameter(&"doy", q.doy); c.set_shader_parameter(&"iri", q.get("iri", .12)); c.set_shader_parameter(&"metal", q.get("metal", 0.0)); c.set_shader_parameter(&"ic", .45 if ad == "comlek" else .10); s = c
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
const PARCA := ["han", "sokak", "esya", "ufuk"] # ufuk: çatıların üstünden görünen şehir (atolye/harita/ufuk.py)
# Haritayı yükleme ekranıyla parça parça kurar. Yansıma kutuları bir kez çekilir; bunun için hepsini gören bir kamera gerekir
static func yukle(s: Node3D) -> Harita:
	Ayarlar.sinir(false); var h: Harita = await _yukle(s); Ayarlar.sinir(); return h # adımlar kare sayarak ilerler: kare sınırı yüklemeyi uzatırdı
static func _yukle(s: Node3D) -> Harita: # sahne bu sırada kapanabilir (oda sahibi çıkar): her beklemeden sonra bakılır
	var t := s.get_tree(); var p := Perde.new("TAŞHAN", "Bomba  ·  A ve B alanı", "res://doku/yukle_%d.jpg" % (randi() % 3)); s.add_child(p); await t.process_frame; await t.process_frame
	if not sag(s): return null
	var h := Harita.new([]); s.add_child(h); var z := Zerre.new(); z.add_to_group(&"zerre"); h.add_child(z)
	if "ort" in s and s.ort: s.ort.huzme = true
	p.dilim(0, .25); p.yaz("silahlar ve karakterler okunuyor"); await Depo.yukle(t, p.oran); await Derle.basla(t)
	if not sag(s): return null
	# parçalar 3B çizim kapalıyken kurulur, programları bitince eklenir (bkz. Derle)
	p.dilim(.25, .4); p.yaz("Taşhan kuruluyor"); var gor := s.get_viewport(); var kapali: bool = not s.uc_boyut if s is Sahne else gor.disable_3d; gor.disable_3d = true; var K: Array[Node3D] = []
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
		var n := h.yansima() * 15 + 4; var k := Camera3D.new(); k.position = Vector3(38, 95, 34); k.rotation.x = -PI / 2; k.fov = 60; k.far = 200; k.cull_mask = YANSIMA_K; s.add_child(k); k.make_current(); var e := gor.mesh_lod_threshold; gor.use_occlusion_culling = false; gor.mesh_lod_threshold = 12 # kamera kutuları görür, haritayı çizmez: her karede yalnız bir kutunun bir yüzü çizilir
		for i in n:
			await t.process_frame
			if not sag(s): break
			if i % 6 == 0: p.oran(float(i) / n)
		gor.mesh_lod_threshold = e; gor.use_occlusion_culling = true
		if not sag(s): return null
		k.queue_free()
	if s is Sahne: p.yaz("son hazırlıklar"); await Isitma.yap(s, p); if sag(s): await Uyum.yap(s, p)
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
		if a == "ufuk": o.gi_mode = GeometryInstance3D.GI_MODE_DISABLED; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for q in k.get_meta(&"nesne", []):
		var t := Transform3D(Basis(Vector3.UP, deg_to_rad(q.don)).scaled(Vector3.ONE * float(q.olcek)), Vector3(q.yer[0], q.yer[1], q.yer[2]))
		for m in hazir(q.ad): var o := MeshInstance3D.new(); o.mesh = m[0]; o.transform = t * m[1]; o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; o.visibility_range_end = 70.0; k.add_child(o)
	for q in k.get_meta(&"isik", []): isiklar.append([Vector3(q.yer[0], q.yer[1], q.yer[2]), Color(q.renk[0], q.renk[1], q.renk[2]), q.guc, q.menzil])
	if a == "esya": k.add_child(_kasalar())
	return k
# sandıkların içindeki karanlık kutular: tahtaların arasından güneşli zemin görünmesin (atolye/harita/kasaici.py)
static func _kasalar() -> MultiMeshInstance3D:
	var L: Array = JSON.parse_string(FileAccess.get_file_as_string("res://veri/kasa.json")); var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.mesh = BoxMesh.new(); m.mesh.size = Vector3.ONE * 2; m.instance_count = L.size()
	for i in L.size(): var q: Array = L[i]; m.set_instance_transform(i, Transform3D(Basis(Vector3.UP, deg_to_rad(q[3])) * Basis.from_scale(Vector3(q[4], q[5], q[6])), Vector3(q[0], q[1], q[2])))
	var o := MultiMeshInstance3D.new(); o.multimesh = m; o.material_override = malzeme("karanlik"); o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; return o
# duvarlardaki boyalı yol işaretleri (atolye/harita/isaretler.py): [harf, yer, duvarın baktığı yön, ok (-1 sol, 0 yok, 1 sağ)]
const ISARET := [["b", Vector3(30.8, 1.95, 56.5), Vector3.BACK, -1], ["a", Vector3(42.19, 1.95, 55.7), Vector3.LEFT, 1], ["a", Vector3(71.943, 1.95, 63), Vector3.LEFT, -1], ["b", Vector3(10.7, 1.95, 39.6), Vector3.BACK, 1], ["b", Vector3(34.748, 1.95, 39.2), Vector3.RIGHT, -1],
	["b", Vector3(31.2, 3.75, 22.3), Vector3.RIGHT, 1], ["a", Vector3(53.4, 4.45, 21.6), Vector3.BACK, 1], ["b", Vector3(33.6, 3.75, 2.327), Vector3.BACK, -1], ["a", Vector3(41.4, 3.75, 2.377), Vector3.BACK, 1],
	["b", Vector3(13.2, 4.15, 26.4), Vector3.FORWARD, 0], ["a", Vector3(61.6, 4.15, 3.445), Vector3.BACK, 0], ["a", Vector3(72, 4.15, 15.2), Vector3.LEFT, 0]]
func isaret() -> void:
	for q in ISARET:
		var n: Vector3 = q[2]; var b := Basis(Vector3.UP.cross(n), n, Vector3.DOWN); var ok: int = q[3]
		_boya("h_isr_" + q[0], Transform3D(b, q[1] + Vector3.UP * (.28 if ok else 0.0)), Vector2.ONE * (1.2 if ok else 1.75))
		if ok: _boya("h_isr_ok", Transform3D(b.rotated(n, 0.0 if ok > 0 else PI), q[1] + Vector3.DOWN * .64), Vector2(1.16, .58))
func _boya(ad: String, t: Transform3D, boy: Vector2) -> void:
	var d := Decal.new(); d.texture_albedo = Depo.al("res://doku/%s.png" % ad); d.transform = t; d.size = Vector3(boy.x, .3, boy.y); d.cull_mask = Efekt.DUNYA_K; d.upper_fade = 1e-3; d.lower_fade = 1e-3; d.normal_fade = .4; d.albedo_mix = .94; d.distance_fade_enabled = true; d.distance_fade_begin = 55; d.distance_fade_length = 12; add_child(d)
func isik() -> void:
	if ResourceLoader.exists("res://varlik/isik.res"): var g := LightmapGI.new(); g.name = "Isik"; g.light_data = load("res://varlik/isik.res"); add_child(g)
# yansıma kutuları: [orta, boy, kapalı mı]
const YANSIMA := [[Vector3(17, 6, 17.6), Vector3(19.4, 9.6, 18.2), false], [Vector3(15, 4.1, 6.8), Vector3(23, 5.2, 4.2), true], [Vector3(5.6, 4.1, 17.6), Vector3(4.2, 5.2, 18), true], [Vector3(37.2, 5.8, 6.6), Vector3(17.2, 9, 8.8), false], [Vector3(39.6, 5.6, 22.2), Vector3(17.2, 8.6, 16), false],
	[Vector3(54, 6, 24.6), Vector3(12.4, 9.4, 6.4), false], [Vector3(61.2, 6, 11.3), Vector3(22, 9.4, 16.2), false], [Vector3(67.8, 5.6, 30), Vector3(8.8, 8.6, 22), false], [Vector3(67.8, 4.4, 47.6), Vector3(8.8, 9.4, 13.4), false], [Vector3(61.2, 4, 61.2), Vector3(22.4, 8.4, 7.8), false], [Vector3(38.4, 4, 61.2), Vector3(24.4, 8.4, 9.9), false],
	[Vector3(16.2, 4, 61.8), Vector3(20.6, 8.4, 6.2), false], [Vector3(38.4, 4.6, 37), Vector3(7.7, 9.6, 14.4), false], [Vector3(38.4, 4, 50.2), Vector3(7.7, 8.4, 12.6), false], [Vector3(9, 4, 49.9), Vector3(6.2, 8.4, 5.4), false], [Vector3(12.6, 2.3, 42.6), Vector3(13.4, 4.8, 6.2), true], [Vector3(27, 1.8, 42), Vector3(15, 3.8, 3.2), true],
	[Vector3(16.2, 4.4, 33), Vector3(6.2, 9, 12.2), false], [Vector3(9, 2, 55.6), Vector3(4.6, 4.4, 5.4), true], [Vector3(29, 3.9, 19.2), Vector3(4.4, 4.4, 3.2), true], [Vector3(37.8, 4.2, 12.6), Vector3(4.8, 5, 3.8), true], [Vector3(48, 4, 6.6), Vector3(5, 4.6, 3.8), true], [Vector3(28.85, 3.5, 25.2), Vector3(3.7, 3.6, 8.3), true]]
const YANSIMA_K := 1 << 19 # yükleme kamerasının gördüğü tek katman
func yansima(yakin = null) -> int: # yakin: yalnız bu noktaya yakın olanlar (deneme için)
	var n := 0
	for q in YANSIMA:
		if yakin != null and not AABB(q[0] - q[1] * .5, q[1]).grow(5.).has_point(yakin): continue
		n += 1; var r := ReflectionProbe.new(); r.position = q[0]; r.size = q[1]; r.interior = q[2]; r.ambient_mode = ReflectionProbe.AMBIENT_DISABLED; r.box_projection = true; r.enable_shadows = true; r.blend_distance = .6; r.max_distance = 70; r.mesh_lod_threshold = 4.; r.origin_offset = Vector3.ZERO if q[2] else Vector3(0, -1.2, 0); r.update_mode = ReflectionProbe.UPDATE_ONCE; r.layers = 1 | YANSIMA_K; add_child(r)
	return n
