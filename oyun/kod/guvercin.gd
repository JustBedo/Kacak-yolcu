class_name Guvercin
extends Node3D
# Avludaki ve çarşıdaki güvercinler: yürür, yem yer; koşan biri yaklaşınca ya da silah patlayınca çatılara havalanır, ortalık durulunca döner.
# Yalnız görüntüdür: mermiyi ve oyuncuyu engellemez, ağdan gitmez. Yerleri atolye/harita/tunek.py bulur, uçuş yolları orada sınanır
const TON := [Color(1, 1, 1), Color(.62, .64, .68), Color(1, 1, 1), Color(1.55, 1.55, 1.52), Color(.88, .90, .94), Color(1.1, .82, .66), Color(.48, .50, .53)]
const ARA := .6 # zemin noktalarının aralığı (tunek.py ile aynı)
enum {DUR, YURU, YEM, UC}
class Kus:
	var ne := DUR
	var y := Vector3.ZERO
	var yon := 0.0
	var sur := 0.0 # yaptığı işin kalan süresi
	var yer := -1 # zemindeki noktası, tünekteyse -1
	var tun := -1 # tüneği
	var h := Vector3.ZERO
	var hy := 0.0 # konunca bakacağı yön
	var kac := INF # ürktü: şu kadar sonra havalanır
	var a := Vector3.ZERO # uçuş eğrisinin zemindeki ve tünekteki ucu
	var b := Vector3.ZERO
	var u := 0.0
	var ters := false # tünekten zemine
	var hiz := 0.0
	var faz := randf() * TAU
	var egim := 0.0
	var kan := 0.0
	var bas := 0.0
	var vur := 0.0 # kanat vuruşunun gücü
	var hizli := false
var ses: Ses
var kisiler := Callable() # [[no, yer], ...]
var mm := MultiMesh.new()
var kus: Array[Kus] = []
var yer: Array[Vector3] = []
var tunek := []
var orta := Vector3.ZERO
var _no := {} # ızgara gözü -> nokta
var _bak := 0.0
var _an := 0.0
var _son := -99.0 # son ürküş
var _eski := {} # kişi -> yer: hızı buradan
static var hepsi: Array[Guvercin] = []
func _enter_tree() -> void: hepsi.append(self)
func _exit_tree() -> void: hepsi.erase(self)
static func gurultu(p: Vector3, r: float) -> void: # silah, patlama: bütün sürülere
	for g in hepsi: g.urk(p, r)
static func kur(s: Node3D, sesi: Ses, kim: Callable) -> Array[Guvercin]:
	var L: Array[Guvercin] = []
	for q in JSON.parse_string(FileAccess.get_file_as_string(Harita.dosya("res://veri/kuslar.json"))): var g := Guvercin.new(q, sesi); g.kisiler = kim; s.add_child(g); L.append(g)
	return L
func _init(q: Dictionary, sesi: Ses) -> void:
	ses = sesi; name = "Guvercin_" + str(q.ad); var kut := AABB()
	for p in q.yer: var v := Vector3(p[0], p[1], p[2]); _no[_goz(v)] = yer.size(); yer.append(v); orta += v
	orta /= yer.size(); kut = AABB(orta, Vector3.ZERO)
	for p in q.tunek: tunek.append([Vector3(p[0], p[1], p[2]), float(p[3])]); kut = kut.expand(Vector3(p[0], p[1] + 2, p[2]))
	for v in yer: kut = kut.expand(v)
	mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; mm.use_custom_data = true; mm.mesh = Depo.al("res://varlik/guvercin.res"); mm.custom_aabb = kut.grow(1.5); mm.instance_count = int(q.say)
	var g := MultiMeshInstance3D.new(); g.multimesh = mm; g.layers = Efekt.KISI_K; g.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; g.material_override = mal(); add_child(g)
	for i in mm.instance_count: kus.append(Kus.new())
	yeniden()
static var _m: ShaderMaterial
static func mal() -> ShaderMaterial:
	if _m == null:
		_m = ShaderMaterial.new(); _m.shader = Depo.al("res://golge/guvercin.gdshader")
		for k in ["renk", "orm", "nor"]: _m.set_shader_parameter(k, Depo.al("res://doku/guvercin_%s.png" % k))
	return _m
func _goz(v: Vector3) -> Vector2i: return Vector2i(roundi(v.x / ARA), roundi(v.z / ARA))
func yeniden() -> void: # tur başı: çoğu yerde, birkaçı çatıda
	var k := range(tunek.size()); k.shuffle(); var o: Vector3 = yer.pick_random(); _son = -99.0; _eski.clear()
	for i in kus.size():
		var q := kus[i]; q.ne = DUR; q.sur = randf_range(0, 3); q.kac = INF; q.kan = 0; q.egim = 0; q.bas = 0; q.yon = randf_range(-PI, PI); q.tun = -1; q.yer = -1
		if i % 5 == 4: q.tun = k[i]; q.y = tunek[k[i]][0]; q.yon = tunek[k[i]][1] + randf_range(-.6, .6)
		else: q.yer = _bos(o, 3.4); q.y = yer[q.yer] + Vector3(randf_range(-.12, .12), 0, randf_range(-.12, .12))
func _bos(o: Vector3, r: float) -> int: # o çevresinde kimsenin durmadığı nokta
	var en := -1; var iyi := -INF
	for i in 14:
		var n := randi() % yer.size(); var d := yer[n].distance_to(o); var s := -absf(d - r * .5) if d > r else 0.0
		for q in kus: if q.yer == n: s -= 50
		if s > iyi: iyi = s; en = n
	return en
func urk(p: Vector3, r: float) -> void: # p'de gürültü koptu: r içindekiler kaçar
	for q in kus:
		if q.ne != UC and q.kac == INF and q.y.distance_to(p) < r: q.kac = randf_range(.02, .30) + q.y.distance_to(p) * .006
	if orta.distance_to(p) < r + 8: _son = _an
func _cevre() -> void: # yakındaki insanlar
	if not kisiler.is_valid(): return
	var L: Array = kisiler.call(); var yeni := {}
	for k in L:
		var p: Vector3 = k[1]; var hz: float = p.distance_to(_eski.get(k[0], p)) / .125; yeni[k[0]] = p
		if hz > 30: continue # yeni doğdu
		if p.distance_to(orta) > 26: continue
		for q in kus:
			if q.ne == UC or q.kac < INF: continue
			var d := q.y.distance_to(p)
			if d < (4.2 if hz > 3.4 else 1.0): _korkut(q, p)
			elif d < 2.6 and q.yer >= 0 and hz > .3: _uzaklas(q, p)
	_eski = yeni
func _korkut(q: Kus, _p: Vector3) -> void: # biri kaçınca yanındakiler de kaçar
	q.kac = randf_range(.0, .12); _son = _an
	for r in kus: var d := r.y.distance_to(q.y); if r != q and r.ne != UC and r.kac == INF and d < 3.2 and r.yer >= 0: r.kac = .10 + d * .10 + randf_range(0, .25)
func _uzaklas(q: Kus, p: Vector3) -> void:
	var n := _komsu(q.yer, (q.y - p).normalized(), .2)
	if n >= 0: q.ne = YURU; q.yer = n; q.h = yer[n]; q.sur = 2.5; q.hizli = true
func _komsu(i: int, d: Vector3, en: float) -> int: # d yönüne en uygun boş komşu nokta
	var g := _goz(yer[i]); var iyi := en; var c := -1
	for a in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1), Vector2i(1, 1), Vector2i(-1, -1), Vector2i(1, -1), Vector2i(-1, 1)]:
		var n: int = _no.get(g + a, -1)
		if n < 0 or kus.any(func(q): return q.yer == n): continue
		var s := Vector3(a.x, 0, a.y).normalized().dot(d) + randf_range(0, .25)
		if s > iyi: iyi = s; c = n
	return c
func _kalk(q: Kus) -> void: # zeminden ya da çatıdan havalanır
	var iyi := -1; var en := -INF
	for i in tunek.size():
		if kus.any(func(r): return r.tun == i): continue
		var s: float = randf_range(0, 6) - absf((tunek[i][0] as Vector3).distance_to(q.y) - 9) * .35
		if s > en: en = s; iyi = i
	if iyi < 0: q.kac = INF; return
	q.ters = false; q.a = q.y; q.b = tunek[iyi][0]; q.hy = tunek[iyi][1] + randf_range(-.5, .5); q.tun = iyi; q.yer = -1; _ucur(q)
func _ucur(q: Kus) -> void:
	q.ne = UC; q.u = 0; q.kac = INF; q.hiz = 1.6; q.vur = 1; q.faz = randf() * TAU
	if ses: ses.cal3("o_kanat%d" % (randi() % 3), q.y + Vector3(0, .2, 0), randf_range(.5, .8), 3.0, 34, randf_range(.92, 1.1))
func _don(q: Kus) -> void: # çatıdan yemliğe
	var n := _bos(orta if randf() < .3 else yer.pick_random(), 3.0)
	if kisiler.is_valid() and (kisiler.call() as Array).any(func(k): return (k[1] as Vector3).distance_to(yer[n]) < 8.5): q.sur = randf_range(3, 7); return
	q.ters = true; q.a = yer[n]; q.b = q.y; q.hy = randf_range(-PI, PI); q.tun = -1; q.yer = n; _ucur(q)
static func egri(a: Vector3, b: Vector3) -> Array[Vector3]: # tunek.py'deki yol() ile aynı: zeminden çatıya
	var d := b - a; d.y = 0; return [a, a + Vector3.UP * (1.4 + .35 * maxf(0, b.y - a.y)) + d * .18, b + Vector3.UP * 1.1 - d * .22, b]
func _process(dt: float) -> void:
	dt = minf(dt, .1); _an += dt; _bak -= dt
	if _bak <= 0: _bak = .125; _cevre()
	var kam := get_viewport().get_camera_3d(); var uzak := kam != null and kam.global_position.distance_to(orta) > 70
	for i in kus.size():
		var q := kus[i]; q.sur -= dt
		if q.kac < INF:
			q.kac -= dt; q.bas = move_toward(q.bas, -.15, dt * 4)
			if q.kac <= 0: _kalk(q)
		match q.ne:
			UC: _uc(q, dt)
			YURU: _yuru(q, dt)
			YEM:
				q.egim = move_toward(q.egim, -.34, dt * 2.2); q.bas = move_toward(q.bas, 1.42 + .42 * absf(sin(q.sur * 6.5)), dt * 9)
				if q.sur <= 0: _sirada(q)
			_:
				q.egim = move_toward(q.egim, 0, dt * 2.2); q.bas = move_toward(q.bas, .06 * sin(q.sur * 2.1 + i), dt * 5)
				if q.sur <= 0: _sirada(q)
		if not uzak: _yaz(i, q)
func _sirada(q: Kus) -> void: # ne yapsın
	if q.yer < 0: # çatıda
		if _an - _son > 13 and randf() < .45: _don(q); return
		q.sur = randf_range(2, 6); q.yon += randf_range(-.5, .5); return
	var r := randf()
	if r < .42: q.ne = YEM; q.sur = randf_range(1.0, 3.4)
	elif r < .84:
		var n := _komsu(q.yer, Vector3(-sin(q.yon), 0, -cos(q.yon)), -.9)
		if n < 0: q.ne = DUR; q.sur = 1.0; return
		q.ne = YURU; q.yer = n; q.h = yer[n] + Vector3(randf_range(-.14, .14), 0, randf_range(-.14, .14)); q.sur = 4; q.hizli = false
	else: q.ne = DUR; q.sur = randf_range(.6, 2.4)
func _yuru(q: Kus, dt: float) -> void:
	var d := q.h - q.y; d.y = 0; var v := .62 if q.hizli else .27; q.egim = move_toward(q.egim, 0, dt * 2.5); q.yon = rotate_toward(q.yon, atan2(-d.x, -d.z), dt * (9.0 if q.hizli else 5.0)); q.faz += dt * v * 34.0; q.bas = move_toward(q.bas, .10 + .20 * sin(q.faz * 2.0), dt * 8)
	q.y += Vector3(-sin(q.yon), 0, -cos(q.yon)) * minf(v * dt, d.length()) * clampf(d.normalized().dot(Vector3(-sin(q.yon), 0, -cos(q.yon))), .15, 1.0)
	if d.length() < .06 or q.sur <= 0: _sirada(q)
func _uc(q: Kus, dt: float) -> void:
	var E := egri(q.a, q.b); var t := 1.0 - q.u if q.ters else q.u; var v := E[0].bezier_derivative(E[1], E[2], E[3], t); var L := maxf(v.length(), .5); v = v / L * (-1.0 if q.ters else 1.0)
	var kal := (1.0 - q.u) * L; q.hiz = move_toward(q.hiz, clampf(kal * 2.2, 1.8, 7.5), dt * (9.0 if q.u < .5 else 14.0)); q.u += q.hiz * dt / L; t = clampf(1.0 - q.u if q.ters else q.u, 0, 1); q.y = E[0].bezier_interpolate(E[1], E[2], E[3], t)
	var sz := q.ters and q.u > .18 and q.u < .72 # inerken süzülür
	q.vur = move_toward(q.vur, 0.0 if sz else 1.0 if q.u < .35 or q.u > .8 else .62, dt * 3.5); q.faz += dt * TAU * (9.6 if q.u < .3 or q.u > .8 else 6.8); q.kan = move_toward(q.kan, 1.0, dt * 9)
	if Vector2(v.x, v.z).length() > .08: q.yon = lerp_angle(q.yon, atan2(-v.x, -v.z), 1 - exp(-dt * 10))
	var eg := asin(clampf(v.y, -1, 1)); q.egim = lerpf(q.egim, -.32 + clampf(eg, -.7, .8) * .55 + (.45 if q.u > .84 else 0.0), 1 - exp(-dt * 9)); q.bas = lerpf(q.bas, .70 - clampf(eg, -.5, .8) * .35, 1 - exp(-dt * 8))
	if q.u >= 1: q.ne = DUR; q.kan = 0; q.yon = q.yon if q.ters else q.hy; q.sur = randf_range(.4, 2) if q.ters else randf_range(4, 9); q.y = q.a if q.ters else q.b
func _yaz(i: int, q: Kus) -> void:
	var c := sin(q.faz); var A := q.vur; var ucar := q.ne == UC
	mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, q.yon) * Basis(Vector3.RIGHT, q.egim), q.y))
	mm.set_instance_custom_data(i, Color(.14 + .82 * A * c, q.kan if ucar else 0.0, q.bas, -.42 * A * cos(q.faz) + .10))
	var r: Color = TON[i % TON.size()]; mm.set_instance_color(i, Color(r.r, r.g, r.b, .48 * sin(q.faz) if q.ne == YURU else 0.0))
