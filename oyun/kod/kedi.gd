class_name Kedi
extends Node3D
# Sokak kedisi: oturur, yalanır, güneşte yatar, dolaşır, sandığa atlar; koşan biri yaklaşınca ya da silah patlayınca kaçıp saklanır.
# Güvercinler gibi yalnız görüntüdür: mermiyi ve oyuncuyu engellemez, ağdan gitmez. Yerleri veri/kediler_<harita>.json, gövdesi atolye/kedi.py
const POST := { # taban, çizgi, karın, yama, çizgili, beyaz, yamalı, burun, göz
	"tekir": [Color("8a7156"), Color("2b221b"), Color("bfa888"), Color("8a7156"), 1.0, .0, .0, Color("9c5a50"), Color(.40, .50, .10)],
	"boz": [Color("85837c"), Color("26262a"), Color("b9b6ae"), Color("85837c"), 1.0, .62, .0, Color("b07468"), Color(.34, .52, .16)],
	"sarman": [Color("cf8a45"), Color("9a4c17"), Color("eccda4"), Color("cf8a45"), .9, .34, .0, Color("cf8478"), Color(.72, .42, .06)],
	"smokin": [Color("1d1b1b"), Color("0e0d0d"), Color("262322"), Color("1d1b1b"), .0, .66, .0, Color("2c2220"), Color(.62, .55, .08)],
	"uclu": [Color("201d1c"), Color("201d1c"), Color("c9a27c"), Color("c2702c"), .0, .80, 1.0, Color("c07a70"), Color(.50, .46, .10)],
	"kara": [Color("1a1818"), Color("0c0b0b"), Color("211e1d"), Color("1a1818"), .15, .0, .0, Color("1c1615"), Color(.75, .48, .05)],
	"beyaz": [Color("d8cfc0"), Color("b08a62"), Color("e2dbcf"), Color("c07c42"), .0, 1.0, .75, Color("d08c82"), Color(.22, .42, .60)]}
const DINLEN := {"otur": 3.0, "yala": 2.2, "yat": 2.6, "somun": 2.4, "uyu": 2.4}
const YURUME := .52
const KOSMA := 5.4
enum {DUR, GEZ, KAC, SICRA, GERIN}
static var hepsi: Array[Kedi] = []
static var _k: Dictionary # iskelet ve duruşlar
static var _t := {} # klip -> [[kök yeri], [[dönüş]]]
var ses: Ses
var dunya: Dunya
var kisiler := Callable()
var yol: Yol
var yerler := [] # [yer, bakış, üstte mi, dinleme mi (dar yer), yerdeki ayağı]
var ev := 0 # evinin yer numarası
var gez := 14.0
var no := 0 # durduğu yer
var ne := DUR
var y := Vector3.ZERO
var yon := 0.0
var sur := 0.0
var klip := "otur"
var faz := 0.0
var _eski: Array[Quaternion] = []
var _eskik := Vector3.ZERO
var _poz: Array[Quaternion] = []
var _pozk := Vector3.ZERO
var _gec := 1.0
var _gs := .5
var _P := PackedVector3Array()
var _pi := 0
var _hed := -1
var hiz := 0.0
var _a := Vector3.ZERO
var _b := Vector3.ZERO
var _u := 0.0
var _us := .4
var _son := Callable()
var _bak := 0.0
var _bakis := Vector2.ZERO # başın çevrildiği yön (y, x)
var _bhed := Vector3.INF
var _an := 0.0
var _kacan := INF
var _urken := Vector3.ZERO
var _kork := -99.0
var _onceki := {}
var _goz := 0.0
var _kirp := randf_range(3, 8)
var _sesle := 0.0
var isk := Skeleton3D.new()
var _gm: ShaderMaterial
var _mir: AudioStreamPlayer3D
func _enter_tree() -> void: hepsi.append(self)
func _exit_tree() -> void: hepsi.erase(self)
static func gurultu(p: Vector3, r: float) -> void:
	for k in hepsi: k.urk(p, r)
static func kur(s: Node3D, sesi: Ses, w: Dunya, kim: Callable) -> Array[Kedi]:
	var L: Array[Kedi] = []; var d := Harita.dosya("res://veri/kediler.json")
	if not FileAccess.file_exists(d): return L
	var v: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(d)); var ag: Yol = load(Harita.dosya("res://varlik/h_yol.res")); ag.kur(); var Y := []
	for q in v.yer: Y.append([Vector3(q[0], q[1], q[2]), deg_to_rad(q[3]), q[4] == 1, q[5], Vector3(q[6], q[7], q[8]) if q.size() > 6 else Vector3(q[0], q[1], q[2])])
	for q in v.kedi: var k := Kedi.new(q, Y, ag, sesi, w); k.kisiler = kim; s.add_child(k); L.append(k)
	return L
static func klipler() -> void:
	if _k: return
	_k = JSON.parse_string(FileAccess.get_file_as_string("res://veri/kedi.json"))
	for a: String in _k.klip:
		var q: Dictionary = _k.klip[a]; var K := []; var D := []
		for i in q.kok.size():
			K.append(Vector3(q.kok[i][0], q.kok[i][1], q.kok[i][2])); var L: Array[Quaternion] = []; var f: Array = q.q[i]
			for j in range(0, f.size(), 4): L.append(Quaternion(f[j], f[j + 1], f[j + 2], f[j + 3]).normalized())
			D.append(L)
		_t[a] = [K, D, float(q.sure), float(q.goz)]
static func govde(p: Array, toh: float, ust: Node3D) -> ShaderMaterial: # iskelete deri, tüy ve göz takar; dönen: göz malzemesi
	var mz := []
	for a in ["kedi", "kedi_tuy"]:
		var m := ShaderMaterial.new(); m.shader = Depo.al("res://golge/%s.gdshader" % a); mz.append(m)
		for i in 4: m.set_shader_parameter(["taban", "cizgi", "alt", "yama"][i], p[i])
		m.set_shader_parameter("cizgili", p[4]); m.set_shader_parameter("beyaz", p[5]); m.set_shader_parameter("yamali", p[6]); m.set_shader_parameter("burun", p[7]); m.set_shader_parameter("tohum", toh)
	var g := ShaderMaterial.new(); g.shader = Depo.al("res://golge/kedi_goz.gdshader"); g.set_shader_parameter("iris", p[8]); g.set_shader_parameter("kapak_renk", (p[0] as Color).darkened(.52))
	var b := StandardMaterial3D.new(); b.albedo_color = Color(.86, .84, .80); b.roughness = .5; b.cull_mode = BaseMaterial3D.CULL_DISABLED; b.distance_fade_mode = BaseMaterial3D.DISTANCE_FADE_PIXEL_ALPHA; b.distance_fade_min_distance = 2.4; b.distance_fade_max_distance = .9 # uzakta bıyık kırpışmasın
	for q in [["kedi_govde", [mz[0], g]], ["kedi_tuy", [mz[1], b]]]:
		var o := MeshInstance3D.new(); o.mesh = Depo.al("res://varlik/%s.res" % q[0]); o.layers = Efekt.KISI_K; o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; o.name = q[0]; o.extra_cull_margin = .4
		for i in 2: o.set_surface_override_material(i, q[1][i])
		if q[0] == "kedi_tuy": o.visibility_range_end = 11.0; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		ust.add_child(o)
	return g
static func iskelet(s: Skeleton3D) -> void:
	klipler()
	for i in _k.kemik.size():
		s.add_bone(_k.kemik[i]); var a := int(_k.ana[i]); var p := Vector3(_k.yer[i][0], _k.yer[i][1], _k.yer[i][2])
		if a >= 0: s.set_bone_parent(i, a); p -= Vector3(_k.yer[a][0], _k.yer[a][1], _k.yer[a][2])
		s.set_bone_rest(i, Transform3D(Basis.IDENTITY, p))
	s.reset_bone_poses(); s.set_bone_pose_scale(4, Vector3.ONE * 1.10)
static func bagla(s: Skeleton3D) -> void:
	var d := s.create_skin_from_rest_transforms()
	for o in s.get_children(): if o is MeshInstance3D: o.skin = d; o.skeleton = NodePath("..")
func _init(q: Dictionary, Y: Array, ag: Yol, sesi: Ses, w: Dunya) -> void:
	name = "Kedi_" + str(q.ad); yerler = Y; yol = ag; ses = sesi; dunya = w; ev = int(q.ev); gez = float(q.get("gez", 14)); iskelet(isk); add_child(isk); isk.scale = Vector3.ONE * float(q.get("boy", 1)); _gm = govde(POST[q.post], float(q.get("tohum", ev)), isk)
	bagla(isk)
	_poz.assign(_t.otur[1][0]); _pozk = _t.otur[0][0]; yeniden()
func yeniden() -> void: # tur başı
	no = ev; _kork = -99; _kacan = INF; ne = DUR; hiz = 0; _onceki.clear(); y = yerler[no][0]; yon = yerler[no][1]; _bhed = Vector3.INF; _dinlen(true); _gec = 1; faz = randf(); sur = randf_range(4, 26)
func oyna(k: String, sr := .5) -> void:
	if k == klip and _gec >= 1: return
	_eski = _poz.duplicate(); _eskik = _pozk; _gec = 0; _gs = sr; klip = k; faz = 0
func _dinlen(ilk := false) -> void:
	var r: String = yerler[no][3]; var L: Array = Array(r.split(",")) if r != "" else ["otur", "otur", "yala", "yat", "somun", "uyu"]
	if _an - _kork < 14 and not ilk: L = ["otur"]
	ne = DUR; hiz = 0; oyna(L.pick_random(), .9); sur = randf_range(5, 9) if klip == "yala" else randf_range(10, 34)
func urk(p: Vector3, r: float) -> void:
	var d := y.distance_to(p)
	if d > r or _kacan < INF or ne == SICRA: return
	_kork = _an; _urken = p
	if ne != KAC: _kacan = randf_range(.03, .22) + d * .004
func _git(h: int, kac: bool) -> bool: # h numaralı yere yola çıkar
	var b: Vector3 = yerler[no][4] if yerler[no][2] and ne != GEZ and ne != KAC else y; var c := yol.yol(b, yerler[h][4], ev)
	if c.is_empty(): return false
	for k in c[1]: if k == 1: return false # yüksekten atlamalı yoldan gitmez
	_P = c[0]; _P.append(yerler[h][4]); _pi = 0; _hed = h; var git := func() -> void: ne = KAC if kac else GEZ; oyna("kos" if kac else "yuru", .12 if kac else .35)
	if yerler[no][2] and ne != GEZ and ne != KAC and y.distance_to(b) > .2: _atla(y, b, git)
	else: git.call()
	return true
func _atla(a: Vector3, b: Vector3, son: Callable) -> void: ne = SICRA; _a = a; _b = b; _u = 0; _us = clampf(.26 + a.distance_to(b) * .16, .3, .62); _son = son; oyna("cok", .10); if absf(b.x - a.x) + absf(b.z - a.z) > .05: _bhed = Vector3.INF
func _kac() -> void: # en iyi saklanma yeri: gürültüden uzak, kediye yakın, yolu gürültünün üstünden geçmeyen
	_kacan = INF; var iyi := -1; var en := -INF; var d0 := y - _urken; d0.y = 0
	for i in yerler.size():
		if i == no or hepsi.any(func(k): return k != self and (k.no == i and k.ne == DUR or k._hed == i)): continue
		var d: float = y.distance_to(yerler[i][0]); var v: Vector3 = yerler[i][0] - y; v.y = 0
		if d < 3.5 or d > 24: continue
		var s: float = minf((yerler[i][0] as Vector3).distance_to(_urken), 26) - d * .45 + v.normalized().dot(d0.normalized()) * 7 + randf_range(0, 4)
		if s > en: en = s; iyi = i
	if iyi < 0 or not _git(iyi, true):
		sur = 2
		if ne == DUR: oyna("cok", .1)
	elif ses and randf() < .35: ses.cal3("o_miyav%d" % (3 + randi() % 2), y + Vector3(0, .25, 0), .42, 2.4, 22, randf_range(.95, 1.12))
func _gezin() -> void:
	var L := []
	for i in yerler.size(): if i != no and (yerler[i][0] as Vector3).distance_to(yerler[ev][0]) < gez and not hepsi.any(func(k): return k != self and (k.no == i or k._hed == i)): L.append(i)
	if L.is_empty() or not _git(L.pick_random(), false): _dinlen()
func _cevre() -> void:
	if not kisiler.is_valid(): return
	var yeni := {}; var en := 6.5; _bhed = Vector3.INF
	for k in kisiler.call():
		var p: Vector3 = k[1]; var hz: float = p.distance_to(_onceki.get(k[0], p)) / .125; yeni[k[0]] = p; var d := y.distance_to(p)
		if hz > 30 or d > 9: continue
		if d < en: en = d; _bhed = p + Vector3(0, 1.5, 0)
		if ne != KAC and ne != SICRA and _kacan == INF and d < (4.6 if hz > 3.4 else 1.1 if hz > .3 else 0.0): _kork = _an; _urken = p; _kacan = randf_range(.02, .16)
	_onceki = yeni
func _process(dt: float) -> void:
	dt = minf(dt, .1); _an += dt; _bak -= dt; sur -= dt
	if _bak <= 0: _bak = .125; _cevre()
	if _kacan < INF and ne != SICRA:
		_kacan -= dt
		if _kacan <= 0: _kac()
	match ne:
		DUR: if sur <= 0: _karar()
		GERIN: if sur <= 0: ne = DUR; _gezin()
		SICRA: _ucus(dt)
		_: _yuru(dt)
	var kam := get_viewport().get_camera_3d(); var uz := kam.global_position.distance_to(y) if kam else 0.0; visible = uz < 75
	position = y; rotation.y = yon
	if not visible: return
	_gec = minf(1, _gec + dt / _gs); var T: Array = _t[klip]; var hz := 1.0
	if klip == "yuru": hz = maxf(hiz, .1) / (YURUME * isk.scale.x)
	elif klip == "kos": hz = maxf(hiz, 1.5) / (KOSMA * isk.scale.x)
	faz = fmod(faz + dt / T[2] * hz, 1.0); _ornek(T); _basi(dt); _gozu(dt, T)
	if uz < 45 or Engine.get_process_frames() % 3 == ev % 3: _yaz()
	_sesler(dt)
func _karar() -> void:
	var r := randf()
	if klip == "uyu" and r < .4: sur = randf_range(10, 25)
	elif r < .62: _dinlen()
	elif klip in ["uyu", "somun", "yat"] and r < .84: ne = GERIN; sur = 1.9; oyna("gerin", .6)
	else: _gezin()
func _yuru(dt: float) -> void:
	var kac := ne == KAC; var h: Vector3 = _P[_pi]; var d := h - y; d.y = 0; var son := _pi == _P.size() - 1; var u := d.length()
	var kal := u
	for i in range(_pi, _P.size() - 1): kal += _P[i].distance_to(_P[i + 1])
	var hh := (minf(KOSMA, 1.2 + kal * 2.6) if kac else minf(YURUME, .16 + kal * 1.2)); hiz = move_toward(hiz, hh, dt * (16.0 if kac else 1.2))
	var hy := atan2(-d.x, -d.z); if u > .03: yon = rotate_toward(yon, hy, dt * (11.0 if kac else 4.2))
	var il := Vector3(-sin(yon), 0, -cos(yon)); var uy := clampf(il.dot(d.normalized()), 0.0, 1.0) if u > .001 else 1.0
	y += d.normalized() * minf(hiz * dt * (uy if uy > .35 else .15), u); y.y = lerpf(y.y, _zemin(h), 1 - exp(-dt * (18.0 if kac else 12.0)))
	if u < (.10 if son else .5 if kac else .22):
		if not son: _pi += 1
		else: _vardi()
func _zemin(h: Vector3) -> float: # merdivende de ayağı bassın
	if dunya: var o := dunya.isin(y + Vector3(0, .45, 0), y - Vector3(0, .8, 0)); if o and o.normal.y > .5: return o.position.y
	return h.y
func _vardi() -> void:
	no = _hed; _hed = -1; hiz = 0
	if yerler[no][2]: _atla(y, yerler[no][0], _dinlen)
	else: _dinlen()
func _ucus(dt: float) -> void: # çömelir, sıçrar, konar
	var d := _b - _a; d.y = 0
	if d.length() > .05: yon = rotate_toward(yon, atan2(-d.x, -d.z), dt * 14)
	_u += dt; var t := clampf((_u - .16) / _us, 0, 1)
	if _u > .13 and klip == "cok" and t < .5: oyna("sicra", .10)
	if t > .78 and klip == "sicra": oyna("cok", .10)
	var yk := maxf(.10, .22 - (_b.y - _a.y) * .08); y = _a.lerp(_b, t); y.y = lerpf(_a.y, _b.y, t if _b.y < _a.y else 1 - (1 - t) * (1 - t)) + yk * 4 * t * (1 - t)
	if _u > .16 + _us + .10: y = _b; ne = DUR; _son.call()
func _ornek(T: Array) -> void:
	var K: Array = T[0]; var D: Array = T[1]; var n := K.size(); var f := faz * n; var i := int(f) % n; var j := (i + 1) % n; var t := f - floorf(f); var g := _gec * _gec * (3 - 2 * _gec); var A: Array[Quaternion] = D[i]; var B: Array[Quaternion] = D[j]
	_pozk = (K[i] as Vector3).lerp(K[j], t)
	for k in A.size(): _poz[k] = A[k] if n == 1 else A[k].slerp(B[k], t)
	if g < 1:
		_pozk = _eskik.lerp(_pozk, g)
		for k in A.size(): _poz[k] = _eski[k].slerp(_poz[k], g)
func _basi(dt: float) -> void: # yakındaki insanı gözler
	var h := Vector2.ZERO
	if _bhed != Vector3.INF and klip in ["otur", "yat", "dur", "somun"] and _gec > .5:
		var v := (_bhed - y - Vector3(0, .28, 0)).rotated(Vector3.UP, -yon); h = Vector2(clampf(atan2(-v.x, -v.z), -1.25, 1.25), clampf(atan2(v.y, Vector2(v.x, v.z).length()), -.3, .6) * .7); if absf(atan2(-v.x, -v.z)) > 2.3: h = Vector2.ZERO
	elif klip == "otur": h = Vector2(.7 * sin(_an * .31 + ev) * smoothstep(.2, .7, absf(sin(_an * .17 + ev))), .05)
	_bakis = _bakis.lerp(h, 1 - exp(-dt * 5))
	if _bakis.length_squared() < 1e-5: return
	var G := _poz[0] * _poz[1] * _poz[2]; var ek := Quaternion(Vector3.UP, _bakis.x * .45); _poz[3] = G.inverse() * ek * G * _poz[3]; G = G * _poz[3]; ek = Quaternion(Vector3.UP, _bakis.x * .55) * Quaternion(Vector3.RIGHT.rotated(Vector3.UP, _bakis.x), _bakis.y); _poz[4] = G.inverse() * ek * G * _poz[4]
func _gozu(dt: float, T: Array) -> void:
	_kirp -= dt; if _kirp < -.16: _kirp = randf_range(2, 7)
	var h: float = 1.0 if _kirp < 0 else T[3]; if _an - _kork < 3 and ne != DUR: h = 0
	_goz = move_toward(_goz, h, dt * (14.0 if _kirp < 0 or T[3] < _goz and _kirp > 1 else 5.0)); _gm.set_shader_parameter("kapak", _goz); _gm.set_shader_parameter("bebek", .78 if _an - _kork < 6 else .26)
func _yaz() -> void:
	isk.set_bone_pose_position(0, isk.get_bone_rest(0).origin + _pozk)
	for i in _poz.size(): isk.set_bone_pose_rotation(i, _poz[i])
func _sesler(dt: float) -> void: # arada miyavlar; uyuklarken yanına sokulunca mırıldar
	if ses == null: return
	_sesle -= dt
	if _sesle <= 0:
		_sesle = randf_range(16, 48)
		if ne in [DUR, GEZ] and klip != "uyu" and _an - _kork > 20 and _an > 3: ses.cal3("o_miyav%d" % (randi() % 3), y + Vector3(0, .25, 0), randf_range(.22, .40), 2.2, 20, randf_range(.93, 1.10))
	var mir: bool = ne == DUR and klip in ["yat", "somun", "uyu"] and _bhed != Vector3.INF
	if mir and _mir == null: _mir = ses.dongu("o_mir", y + Vector3(0, .15, 0), .8, 5.0)
	if _mir: _mir.global_position = y + Vector3(0, .15, 0); _mir.volume_db = move_toward(_mir.volume_db, -9.0 if mir else -60.0, dt * 40)
