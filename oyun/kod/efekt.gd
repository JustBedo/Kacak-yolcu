class_name Efekt
extends Node3D
# Efektler: mermi izi ve deliği, toz, kırıntı, kıvılcım, kan, namlu alevi, kovan
const DUNYA_K := 1 # harita katmanı (izler yalnız buna düşer)
const KISI_K := 2 # karakterler
const EL_K := 4 # birinci şahıs
const IZ_AZAMI := 160
const IZLER := ["d_ahsap0", "d_ahsap1", "d_cam0", "d_cam1", "d_kan0", "d_kan1", "d_kan2", "d_kesm0", "d_kesm1", "d_kest0", "d_kest1", "d_metal0", "d_metal1", "d_siva0", "d_siva1", "d_tas0", "d_tas1", "d_toprak0", "d_toprak1", "d_yanik"]
var w: Dunya
var _p := {}
var _iz: Array[Decal] = []
var _izs := 0
var _cz: Array[MeshInstance3D] = []
var _czv: Array = []
var _czs := 0
var _isik: Array[OmniLight3D] = []
var _isikv: Array = []
var _kov: Array = []
var _kovs := 0
var kovan_sesi: Callable
var kapsamayan := [] # kalıcı kan izleri

func _init(d: Dunya) -> void:
	w = d
	var kare := QuadMesh.new(); kare.size = Vector2.ONE
	_p["duman"] = _sistem(260, _mal("duman", {"doku": _t("e_duman"), "nor": _t("e_duman_nor")}), {"surt": 2.6, "donme": .7}, kare)
	_p["kirinti"] = _sistem(320, _mal("kirinti", {"doku": _t("e_kirinti")}), {"yercekimi": 13.0, "surt": .5, "donme": 14.0}, kare)
	_p["kivilcim"] = _sistem(260, _mal("kivilcim", {"doku": _t("e_isik")}), {"yercekimi": 9.0, "surt": 1.6}, kare); _p.kivilcim.transform_align = GPUParticles3D.TRANSFORM_ALIGN_Y_TO_VELOCITY
	_p["kor"] = _sistem(120, _mal("kivilcim", {"doku": _t("e_isik"), "uzama": .008}), {"yercekimi": -1.6, "surt": 1.1, "savrul": 7.0}, kare); _p.kor.transform_align = GPUParticles3D.TRANSFORM_ALIGN_Y_TO_VELOCITY
	_p["ates"] = _sistem(120, _mal("ates", {"doku": _t("e_duman"), "nor": _t("e_duman_nor")}), {"surt": 3.4, "donme": .9, "yercekimi": -2.2}, kare)
	_p["kurum"] = _sistem(140, _mal("duman", {"doku": _t("e_duman"), "nor": _t("e_duman_nor"), "yumusak": .8, "buyume": 3.0}), {"surt": 1.5, "donme": .35, "yercekimi": -.55}, kare)
	for i in 40:
		var m := MeshInstance3D.new(); m.mesh = _serit(); m.material_override = _mal("iz", {}) if i == 0 else _cz[0].material_override; m.visible = false; m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; m.extra_cull_margin = 200; add_child(m); _cz.append(m); _czv.append(null)
	for i in 6:
		var l := OmniLight3D.new(); l.light_color = Color(1, .68, .36); l.omni_range = 7; l.omni_attenuation = 1.4; l.visible = false; l.shadow_enabled = i < 2; add_child(l); _isik.append(l); _isikv.append([0.0, 0.0, 0.0])
	for a in IZLER: # izlerin dokuları ortak resimde hep dursun: yoksa her turun ilk mermisi o resmi yeniden kurdurur
		var q := Decal.new(); q.visible = false; q.texture_albedo = _t(a); if a != "d_yanik": q.texture_normal = _t(a + "_nor"); q.texture_orm = _t(a + "_orm")
		add_child(q)
	for i in 28:
		var m := MeshInstance3D.new(); m.mesh = _kovan_orgu(); m.visible = false; add_child(m); _kov.append({"d": m, "h": Vector3.ZERO, "a": Vector3.ZERO, "t": 0.0, "dur": true, "sek": 0})
static func _t(a: String) -> Texture2D: return Depo.al("res://doku/%s.png" % a)
static func _mal(a: String, v: Dictionary) -> ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader = Depo.al("res://golge/%s.gdshader" % a)
	for k in v: m.set_shader_parameter(k, v[k])
	return m
static var _gur: ImageTexture3D
static func gurultu() -> ImageTexture3D: # duman ve alevin ortak 3B gürültüsü (atolye/gurultu.py)
	if _gur == null:
		var b := FileAccess.get_file_as_bytes("res://veri/gurultu.bin"); var L: Array[Image] = []; var n := 64; var k := n * n * 2
		for i in n: L.append(Image.create_from_data(n, n, false, Image.FORMAT_RG8, b.slice(i * k, (i + 1) * k)))
		_gur = ImageTexture3D.new(); _gur.create(Image.FORMAT_RG8, n, n, n, false, L)
	return _gur
func _sistem(n: int, m: Material, v: Dictionary, orgu: Mesh) -> GPUParticles3D:
	var g := GPUParticles3D.new(); g.amount = n; g.lifetime = 8.0; g.emitting = false; g.local_coords = false; g.fixed_fps = 0; g.interpolate = false; g.process_material = _mal("parcacik", v); var q: Mesh = orgu.duplicate(); q.surface_set_material(0, m) if q is ArrayMesh else q.set("material", m)
	g.draw_pass_1 = q; g.visibility_aabb = AABB(Vector3(-200, -40, -200), Vector3(400, 100, 400)); g.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; add_child(g); return g
static func _serit() -> ArrayMesh:
	var a := []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = PackedVector3Array([Vector3.ZERO, Vector3.RIGHT, Vector3(1, 1, 0), Vector3.UP]); a[Mesh.ARRAY_TEX_UV] = PackedVector2Array([Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)]); a[Mesh.ARRAY_INDEX] = PackedInt32Array([0, 1, 2, 0, 2, 3]); var m := ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); return m
static var _kvo: ArrayMesh
static var _fso: ArrayMesh
static func _kovan_orgu() -> ArrayMesh:
	if _kvo == null: _kvo = ArrayMesh.new(); _torna(_kvo, [[0, 0], [.0052, 0], [.0056, .0012], [.0046, .0022], [.0055, .0034], [.0053, .026], [.0038, .031], [.0038, .037], [.0032, .037], [.0032, .030]], .018, _pirinc())
	return _kvo
static func _fisek_orgu() -> ArrayMesh: # atılmış av fişeği: pirinç dip, kırmızı gövde, açılmış ağız
	if _fso == null:
		_fso = ArrayMesh.new(); _torna(_fso, [[0, 0], [.0105, 0], [.0110, .0012], [.0101, .0024], [.0101, .013]], .030, _pirinc()); var m := StandardMaterial3D.new(); m.albedo_color = Color(.52, .045, .035); m.roughness = .42; m.cull_mode = BaseMaterial3D.CULL_DISABLED
		_torna(_fso, [[.0099, .013], [.0099, .058], [.0103, .064], [.0094, .064], [.0088, .050], [0, .046]], .030, m)
	return _fso
static func _pirinc() -> StandardMaterial3D: var m := StandardMaterial3D.new(); m.albedo_color = Color(.78, .55, .24); m.metallic = 1; m.roughness = .28; return m
static func _torna(o: ArrayMesh, P: Array, orta: float, mal: Material) -> void: # P: [yarıçap, boy]
	var s := SurfaceTool.new(); s.begin(Mesh.PRIMITIVE_TRIANGLES); var n := 12
	for i in P.size() - 1:
		for j in n:
			var a0 := TAU * j / n; var a1 := TAU * (j + 1) / n; var A := Vector3(P[i][0] * cos(a0), P[i][1] - orta, P[i][0] * sin(a0)); var B := Vector3(P[i][0] * cos(a1), P[i][1] - orta, P[i][0] * sin(a1)); var D := Vector3(P[i + 1][0] * cos(a0), P[i + 1][1] - orta, P[i + 1][0] * sin(a0)); var E := Vector3(P[i + 1][0] * cos(a1), P[i + 1][1] - orta, P[i + 1][0] * sin(a1))
			for v in [A, D, B, B, D, E]: s.set_smooth_group(i); s.add_vertex(v)
	s.generate_normals(); s.set_material(mal); s.commit(o)
const HEP := GPUParticles3D.EMIT_FLAG_POSITION | GPUParticles3D.EMIT_FLAG_VELOCITY | GPUParticles3D.EMIT_FLAG_COLOR | GPUParticles3D.EMIT_FLAG_CUSTOM
func at(tur: String, p: Vector3, h: Vector3, r: Color, boy: float, omur: float) -> void:
	_p[tur].emit_particle(Transform3D(Basis.IDENTITY, p), h, r, Color(randf() * TAU, 0, boy, omur), HEP)
static func _rv(a: float) -> Vector3: return Vector3(randf_range(-a, a), randf_range(-a, a), randf_range(-a, a))
# ---- mermi izleri ----
func iz(p: Vector3, n: Vector3, ad: String, boy: float, orm := true, don := INF) -> void: # don: izin duvardaki açısı, verilmezse rastgele
	var d: Decal
	if _iz.size() < IZ_AZAMI: d = Decal.new(); d.cull_mask = DUNYA_K; d.distance_fade_enabled = true; d.distance_fade_begin = 28; d.distance_fade_length = 10; d.upper_fade = 1e-3; d.lower_fade = 1e-3; d.normal_fade = .3; add_child(d); _iz.append(d)
	else: d = _iz[_izs]
	_izs = (_izs + 1) % IZ_AZAMI
	var y := n.normalized(); var x := y.cross(Vector3.UP if absf(y.y) < .9 else Vector3.RIGHT).normalized(); d.transform = Transform3D(Basis(x, y, x.cross(y)).rotated(y, don if is_finite(don) else randf() * TAU if ad.left(3) != "d_a" else (PI if randf() < .5 else 0.0)), p); d.size = Vector3(boy, .12, boy); d.texture_albedo = _t(ad); d.texture_normal = _t(ad + "_nor") if orm else null; d.texture_orm = _t(ad + "_orm") if orm else null
const IZBOY := {"tas": .135, "siva": .17, "ahsap": .10, "metal": .085, "toprak": .16, "cam": .20}
func carpma(p: Vector3, n: Vector3, m: String, cikis := false) -> void:
	var M: Dictionary = Dunya.MAL.get(m, Dunya.MAL.tas); var c: Color = M.toz
	if M.iz: iz(p, n, "d_%s%d" % [M.iz, randi() % 2], IZBOY[M.iz] * randf_range(.85, 1.2) * (1.2 if cikis else 1.0))
	var met := m == "metal"; var g := .45 if met else 1.0
	for i in (3 if cikis else 5): at("duman", p + n * .03, n * randf_range(.5, 2.4) + _rv(.45), Color(c.r, c.g, c.b, .55 * g), randf_range(.10, .20), randf_range(.45, 1.0))
	at("duman", p + n * .02, n * randf_range(3.0, 5.0), Color(c.r, c.g, c.b, .7 * g), .06, .35)
	if met or m == "tas" and randf() < .35:
		for i in (10 if met else 4): at("kivilcim", p + n * .01, (n + _rv(.8)).normalized() * randf_range(3, 9), Color(9, 5.2, 1.9, 1), randf_range(.008, .016), randf_range(.12, .4))
	if not met:
		for i in 7: at("kirinti", p + n * .02, n * randf_range(1.2, 4.2) + _rv(1.5) + Vector3(0, randf() * 1.6, 0), Color(c.r, c.g, c.b, 1), randf_range(.010, .032), randf_range(.4, .8))
# bıçağın duvarda bıraktığı çizik; aci: kesiğin yatayla yaptığı açı
func kesik(p: Vector3, n: Vector3, m: String, aci: float) -> void:
	var M: Dictionary = Dunya.MAL.get(m, Dunya.MAL.tas); var c: Color = M.toz; var met := m == "metal"
	if M.iz: iz(p, n, ("d_kesm%d" if met else "d_kest%d") % (randi() % 2), randf_range(.20, .27), true, aci + randf_range(-.15, .15))
	for i in 3: at("duman", p + n * .02, n * randf_range(.3, 1.2) + _rv(.35), Color(c.r, c.g, c.b, .15 if met else .40), randf_range(.05, .11), randf_range(.3, .7))
	if met or m in ["tas", "siva", "tugla"]:
		for i in (9 if met else 4): at("kivilcim", p + n * .01, (n + _rv(1.1)).normalized() * randf_range(1.5, 5), Color(9, 5.2, 1.9, 1), randf_range(.005, .010), randf_range(.10, .30))
	if not met:
		for i in 4: at("kirinti", p + n * .02, n * randf_range(.6, 2.2) + _rv(.9), Color(c.r, c.g, c.b, 1), randf_range(.006, .016), randf_range(.3, .6))
func kan(p: Vector3, d: Vector3, kafa: bool) -> void:
	for i in (7 if kafa else 5): at("duman", p, d * randf_range(-.4, 2.2) + _rv(.7), Color(.30, .018, .014, .75), randf_range(.06, .13), randf_range(.25, .55))
	for i in (12 if kafa else 7): at("kirinti", p, d * randf_range(-1, 4.0) + _rv(1.6) + Vector3(0, randf(), 0), Color(.22, .010, .008, 1), randf_range(.006, .018), randf_range(.35, .7))
	var o := w.isin(p + d * .3, p + d * 2.6)
	if o: iz(o.position, o.normal, "d_kan%d" % (randi() % 3), randf_range(.35, .75))
# ---- mermi çizgisi ----
func izmermi(a: Vector3, b: Vector3, guc := 1.0) -> void:
	var L := a.distance_to(b)
	if L < 3: return
	var i := _czs; _czs = (_czs + 1) % _cz.size(); _czv[i] = {"a": a, "d": (b - a) / L, "L": L, "u": 0.0, "g": guc}; _cz[i].visible = true; _cz[i].set_instance_shader_parameter(&"renk", Color(1, .72, .38, guc)); _cizgi(i, 0)
func _cizgi(i: int, dt: float) -> void:
	var v: Dictionary = _czv[i]; v.u += dt * 210.0; var bas := minf(v.u, v.L); var kuyruk := maxf(0, v.u - 9.0)
	if kuyruk >= v.L: _cz[i].visible = false; _czv[i] = null; return
	_cz[i].global_transform = Transform3D(Basis(v.d * (bas - kuyruk + .01), Vector3.UP, Vector3.BACK), v.a + v.d * kuyruk)
# ---- namlu ----
func isik(p: Vector3, guc: float, sure: float, r := Color(1, .68, .36), menzil := 7.0, katman := DUNYA_K | KISI_K | EL_K) -> void:
	var i := 0
	for k in _isik.size(): if _isikv[k][1] < _isikv[i][1]: i = k
	var l := _isik[i]; l.global_position = p; l.light_color = r; l.omni_range = menzil; l.light_energy = guc; l.light_cull_mask = katman; l.visible = true; _isikv[i] = [guc, sure, sure]
func namlu_dumani(p: Vector3, d: Vector3, sessiz := false) -> void:
	for i in (1 if sessiz else 2): at("duman", p + d * .05, d * randf_range(.8, 2.0) + Vector3(0, .3, 0) + _rv(.15), Color(.62, .60, .58, .20 if sessiz else .30), randf_range(.05, .09), randf_range(.5, .9))
# ---- patlama ---- (boy 1: el bombası, 2,4: C4)
func patlama(p: Vector3, boy := 1.0) -> void:
	var o := w.isin(p + Vector3(0, .3, 0), p - Vector3(0, 2.4, 0)); var z: Vector3 = o.position if o else p; var m := Dunya.malzeme(o); var c: Color = Dunya.MAL[m].toz; var kk := sqrt(boy)
	isik(p + Vector3(0, .9 * kk, 0), 34 * boy, .11, Color(1, .90, .74), 17 * boy); isik(p + Vector3(0, 1.1 * boy, 0), 11 * boy, .95, Color(1, .46, .16), 11 * boy)
	for i in int(9 + 15 * boy): # ateş topu
		var d := _rv(1).normalized(); d.y = absf(d.y) * .9 + .08; at("ates", p + d * randf_range(.1, .5) * boy, d * randf_range(2.5, 10.5) * kk, Color(randf_range(.86, 1.0), randf_range(1.5, 2.6), randf_range(.05, .11), .95), randf_range(.40, .92) * boy, randf_range(.28, .72) * (.2 + .8 * boy) * kk)
	for i in int(10 + 9 * boy): # yükselen kurum dumanı
		var d := _rv(1); d.y = absf(d.y) + .5; var g := randf_range(.12, .25); at("kurum", p + d * .35 * boy, d * randf_range(1.0, 3.6) * kk, Color(g, g * .95, g * .89, randf_range(.6, .95)), randf_range(.65, 1.2) * boy, randf_range(2.4, 5.0) * kk)
	if o:
		var n := int(18 + 12 * boy)
		for i in n: # yerden dışarı savrulan toz halkası
			var a := TAU * (i + randf()) / n; var d := Vector3(cos(a), 0, sin(a)); at("duman", z + d * randf_range(.2, .8) * boy + Vector3(0, .18, 0), d * randf_range(3.5, 11) * kk + Vector3(0, randf_range(.1, 1.3), 0), Color(c.r, c.g, c.b, randf_range(.35, .62)), randf_range(.55, 1.05) * boy, randf_range(1.1, 2.6) * kk)
		for i in int(26 * boy): var d := _rv(1); d.y = absf(d.y) * 1.6 + .25; at("kirinti", z + Vector3(d.x, .1, d.z) * .3, d.normalized() * randf_range(4, 13) * kk, Color(c.r, c.g, c.b, 1) * randf_range(.5, 1.0), randf_range(.018, .07) * kk, randf_range(.8, 1.7))
		iz(z, o.normal, "d_yanik", 2.3 * boy, false, randf() * TAU)
	for i in int(40 * boy): var d := _rv(1).normalized(); d.y = absf(d.y) * .85 + .05; at("kivilcim", p + d * .15, d * randf_range(8, 27) * kk, Color(16, 8.2, 2.6, 1), randf_range(.014, .034) * kk, randf_range(.35, 1.25))
# ---- kovan ----
func kovan(p: Vector3, h: Vector3, olcek := 1.0, katman := 1, fisek := false) -> void:
	var k: Dictionary = _kov[_kovs]; k.d.mesh = _fisek_orgu() if fisek else _kovan_orgu(); _kovs = (_kovs + 1) % _kov.size(); k.d.visible = true; k.d.layers = katman; k.d.global_transform = Transform3D(Basis.from_euler(_rv(3)).scaled(Vector3.ONE * olcek), p); k.h = h; k.a = _rv(26); k.t = 0.0; k.dur = false; k.sek = 0
func _process(dt: float) -> void:
	for i in _cz.size(): if _czv[i]: _cizgi(i, dt)
	for i in _isik.size():
		var v: Array = _isikv[i]
		if v[1] > 0: v[1] -= dt; _isik[i].light_energy = v[0] * maxf(0, v[1] / v[2]) ** 1.5; _isik[i].visible = v[1] > 0
	for k in _kov:
		if k.dur: continue
		k.t += dt; k.h.y -= 9.8 * dt; var p: Vector3 = k.d.global_position; var q: Vector3 = p + k.h * dt; var o := w.isin(p, q) if k.t > .03 else {}
		if o:
			var n: Vector3 = o.normal; q = o.position + n * .006; k.h = k.h.bounce(n) * .38; k.a *= .5; k.sek += 1
			if k.sek == 1 and kovan_sesi: kovan_sesi.call(q, Dunya.malzeme(o))
			if k.sek > 3 or k.h.length() < .35: k.dur = true; k.d.global_transform = Transform3D(Basis(Vector3.UP, randf() * TAU) * Basis(Vector3.RIGHT, PI / 2) * Basis.from_scale(k.d.scale), q); continue
		k.d.global_transform = Transform3D(Basis.from_euler(k.a * dt) * k.d.global_basis, q)
func temizle() -> void:
	for d in _iz: d.queue_free()
	_iz.clear(); _izs = 0
	for k in _kov: k.d.visible = false; k.dur = true
func sifirla() -> void: # havadaki toz ve alevler de silinir
	temizle()
	for p: GPUParticles3D in _p.values(): p.restart(); p.emitting = false
	for i in _isik.size(): _isikv[i] = [0.0, 0.0, 0.0]; _isik[i].visible = false
	for i in _cz.size(): _cz[i].visible = false; _czv[i] = null
