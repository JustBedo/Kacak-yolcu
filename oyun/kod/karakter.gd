class_name Karakter
extends Node3D
# Üçüncü şahıs karakter: gövde, elindeki silah, hıza ve yöne göre adım, nişan eğimi, geri tepme ve vurulma sarsıntısı
const YURU := 2.84
const KOS := 5.46
const COK := 1.86
const YONLER := 8
var isk: Skeleton3D
var gov := MeshInstance3D.new()
var agac := AnimationTree.new()
var el := BoneAttachment3D.new()
var silah := Node3D.new()
var parca := {} # silahın parçaları
var nisan := Nisan.new()
var kol := Kollar.new()
var ad := "" # silahın adı
var model := ""
var bilgi: Dictionary
var hizi := Vector2.ZERO # gövdeye göre yumuşatılmış hız: x sağ, y ileri
var cuk := 0.0
var hava := false # ayağı yerden kesildi
var ucus := 0.0
var _ayak := INF # ayakların baktığı yön
var _doner := false
var ayaklar := Ayaklar.new()
var _yon := 0.0 # adımların yönü (gövdenin altına göre, sağa +)
var _geri := false # geri koşu düzeni
var _yuru := 0.0 # yürüyüşün ağırlığı
var evre := 0.0 # adımların evresi (0-1): 0 = sol, .5 = sağ ayak yere basar
var basti := false # bu karede bir ayak yere bastı

# Nişan eğimi, geri tepme ve vurulma: omurgaya kemik üstünden biner
class Nisan extends SkeletonModifier3D:
	var egim := 0.0 # yukarı bakış (radyan)
	var burul := 0.0 # ayaklar yerinde dururken gövdenin dönüşü
	var ek := Vector3.ZERO # el bombası atarken gövdenin dönüşü (kollar.gd verir); baş ileri bakmayı sürdürür
	var tep := Elde.Yay.new(260, 24)
	var sars := Elde.Yay.new(120, 14)
	var _k := PackedInt32Array()
	func _process_modification_with_delta(dt: float) -> void:
		var s := get_skeleton()
		if _k.is_empty():
			for a in ["spine_01", "spine_02", "spine_03", "neck_01", "head"]: _k.append(s.find_bone(a))
		var t := tep.adim(dt); var v := sars.adim(dt); var pay := [.22, .33, .45]; var b := 0.0
		for i in 3: var once := b; b += burul * pay[i]; _dondur(s, _k[i], Vector3(egim * pay[i] + t.x * .5 + v.x * .33 + ek.x / 3, v.y * .33 + ek.y / 3, v.z * .33 + ek.z / 3), once, b)
		_dondur(s, _k[4], Vector3(v.x * .8 - ek.x * .8, v.y * .6 - ek.y * .85, v.z * .6 - ek.z * .8), b, b)
	# b0: altındaki kemiklerin, b1: bu kemikle birlikte toplam burulma; eğilme hep bakılan yöne göre olur
	func _dondur(s: Skeleton3D, k: int, a: Vector3, b0: float, b1: float) -> void:
		if a.length_squared() < 1e-10 and is_equal_approx(b0, b1): return
		var d := Basis(Vector3.UP, b1) * Basis.from_euler(a) * Basis(Vector3.UP, -b0)
		var g := s.get_bone_global_pose(k); var u := s.get_bone_global_pose(s.get_bone_parent(k)); s.set_bone_pose_rotation(k, (u.basis.inverse() * d * g.basis).get_rotation_quaternion())

func _init() -> void:
	kol.nisan = nisan; isk = (Depo.al("res://varlik/iskelet.scn") as PackedScene).instantiate(); isk.name = "Iskelet"; add_child(isk)
	gov.skin = Depo.al("res://varlik/deri.res"); isk.add_child(gov); gov.skeleton = NodePath("..")
	el.bone_name = "hand_r"; isk.add_child(ayaklar); isk.add_child(nisan); isk.add_child(kol); isk.add_child(el); el.add_child(silah)
	add_child(agac)
func _ready() -> void: agac.active = true
# Takımdakiler birbirinin kopyası durmaz: her birinin başında ayrı ek (kafa kemiğine bağlı), giysisinde hafif ton farkı var.
# no: takım içindeki oyuncu rengi, o yüzden aynı takımda iki kişi aynı eki takmaz
const EK := {"A": ["", "kasket", "bere", "kenarli", "kulaklik"], "S": ["", "gece", "cene", "ortu", "kamera"]}
const TON := {"A": [[1.0, 1.0, 1.0, 1.0, 1.0, 1.0], [1.0, .93, .84, .80, .79, .80], [.88, .91, .95, .93, .96, .88], [.96, .98, .84, .74, .77, .66], [.84, .82, .80, .97, .90, .80]], # üstün ve altın tonu
	"S": [[1.0, 1.0, 1.0, 1.0, 1.0, 1.0], [.88, .91, .95, .90, .92, .95], [1.0, 1.0, .97, .80, .82, .87], [.95, .99, 1.0, .97, 1.0, 1.0], [.84, .86, .90, .93, .95, 1.0]]}
var bas := MeshInstance3D.new() # baştaki ek
func takim(tk: String, no := 0) -> void:
	no %= EK[tk].size(); var t: Array = TON[tk][no]
	_tk = tk
	gov.mesh = Depo.al("res://varlik/%s.res" % ("savunan" if tk == "S" else "saldiran")); Malzeme.ver(gov)
	for i in 2: gov.set_surface_override_material(i, Malzeme.tonlu(gov.mesh.surface_get_name(i), Color(t[i * 3], t[i * 3 + 1], t[i * 3 + 2])))
	if bas.get_parent() == null:
		var b := BoneAttachment3D.new(); b.bone_name = "head"; isk.add_child(b); b.add_child(bas); bas.transform = isk.get_bone_global_rest(isk.find_bone("head")).affine_inverse()
	bas.mesh = Depo.al("res://varlik/b_%s.res" % EK[tk][no]) if EK[tk][no] else null
	if bas.mesh: Malzeme.ver(bas)
# birinci şahısta aşağı bakınca görülen kendi bacakları
var bacak: MeshInstance3D
var _tk := ""
func bacaklar(ac: bool) -> void:
	if not ac:
		if bacak: bacak.visible = false
		return
	if bacak == null: bacak = MeshInstance3D.new(); bacak.name = "bacak"; bacak.skin = gov.skin; bacak.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; isk.add_child(bacak); bacak.skeleton = NodePath("..")
	bacak.visible = true; bacak.mesh = Bacaklar.orgu(gov.mesh, _tk); var n := bacak.mesh.get_surface_count()
	for i in n: bacak.set_surface_override_material(i, gov.get_active_material(1 if i == n - 1 else 0))
var kap := 0 # silahının kaplaması
func sec(yeni: String, kp := 0) -> void:
	if ad == yeni and kap == kp: return
	ad = yeni; _sinif(Ayar.durus(ad))
	if model == Ayar.model(ad):
		if kap != kp: kap = kp; for g in parca: Kaplama.ver(parca[g], model, kap)
		return
	kap = kp
	model = Ayar.model(ad); bilgi = Ayar.bilgi(model)
	for c in parca.values(): silah.remove_child(c); c.queue_free()
	parca.clear()
	for g in bilgi.gruplar:
		var o := MeshInstance3D.new(); o.name = g; o.mesh = Depo.orgu(model, g); silah.add_child(o); Kaplama.ver(o, model, kap); parca[g] = o
	kol.tut(model, bilgi, silah, parca)
# taşıyanın sırtındaki bomba
var _sirt: BoneAttachment3D
func sirtta(a: bool) -> void:
	if a and _sirt == null:
		_sirt = BoneAttachment3D.new(); _sirt.bone_name = "spine_03"; isk.add_child(_sirt); var b := Node3D.new(); var i := isk.find_bone("spine_03"); var r := isk.get_bone_global_rest(i); b.transform = r.affine_inverse() * Transform3D(Basis(Vector3.RIGHT, PI / 2), r.origin + SIRT); _sirt.add_child(b)
		for g in ["govde", "ekran", "led"]: var o := MeshInstance3D.new(); o.mesh = Depo.orgu("c4", g); b.add_child(o); Malzeme.ver(o)
	if _sirt: _sirt.visible = a
const SIRT := Vector3(0, .02, .165) # omurgadan arkaya
# hareket kümesi: silah sınıfına göre
var sinif := ""
static var _kume := {}
static var _agac := {}
func _sinif(s: String) -> void:
	if sinif == s: return
	sinif = s
	if not _kume.has(s):
		var l := AnimationLibrary.new()
		for k in _adlar(): l.add_animation(k, Depo.al("res://varlik/k_tp_%s_%s.res" % [s, k]))
		_kume[s] = l; _agac[s] = _kur()
	# klipler ağacın kendisine takılır: AnimationPlayer üzerinden bir kare geç gelirlerdi, ortak karışım alanı o karede bütün klipleri sıfır uzunlukta sanıp adımları donduruyordu
	if agac.has_animation_library(""): agac.remove_animation_library("")
	agac.add_animation_library("", _kume[s]); agac.tree_root = _agac[s]
static func _adlar() -> Array:
	var l := ["dur", "cokdur", "hava"]
	for k in ["yuru", "kos", "cok"]:
		for i in YONLER: l.append("%s_%d" % [k, i * 360 / YONLER])
	return l
static func _klip(a: String) -> AnimationNodeAnimation:
	var n := AnimationNodeAnimation.new(); n.animation = a; return n
static func _alan(halkalar: Array) -> AnimationNodeBlendSpace2D:
	var b := AnimationNodeBlendSpace2D.new(); b.min_space = Vector2(-6, -6); b.max_space = Vector2(6, 6); b.sync_mode = AnimationNodeBlendSpace2D.SYNC_MODE_CYCLIC_MUTABLE
	for h in halkalar:
		for i in YONLER: var a: float = TAU * i / YONLER; b.add_blend_point(_klip("%s_%d" % [h[0], i * 360 / YONLER]), Vector2(sin(a), cos(a)) * float(h[1]), -1, StringName("%s%d" % [h[0], i]))
	return b
static func _kur() -> AnimationNodeBlendTree:
	var t := AnimationNodeBlendTree.new()
	t.add_node(&"adim", _alan([["yuru", YURU], ["kos", KOS]])); t.add_node(&"cokadim", _alan([["cok", COK]])); t.add_node(&"dur", _klip("dur")); t.add_node(&"cokdur", _klip("cokdur")); t.add_node(&"hava", _klip("hava")); t.add_node(&"ucus", AnimationNodeBlend2.new())
	t.add_node(&"hiz", AnimationNodeTimeScale.new()); t.add_node(&"cokhiz", AnimationNodeTimeScale.new()); t.add_node(&"ayakta", AnimationNodeBlend2.new()); t.add_node(&"cokuk", AnimationNodeBlend2.new()); t.add_node(&"boy", AnimationNodeBlend2.new())
	t.connect_node(&"hiz", 0, &"adim"); t.connect_node(&"cokhiz", 0, &"cokadim"); t.connect_node(&"ayakta", 0, &"dur"); t.connect_node(&"ayakta", 1, &"hiz"); t.connect_node(&"cokuk", 0, &"cokdur"); t.connect_node(&"cokuk", 1, &"cokhiz")
	t.connect_node(&"boy", 0, &"ayakta"); t.connect_node(&"boy", 1, &"cokuk"); t.connect_node(&"ucus", 0, &"boy"); t.connect_node(&"ucus", 1, &"hava"); t.connect_node(&"output", 0, &"ucus"); return t
# h: dünya hızı, yaw: bakış yönü, egim: yukarı bakış, cuk: 0-1
func guncelle(dt: float, h: Vector3, yaw: float, egim: float, cuk_: float) -> void:
	if _ayak == INF: _ayak = yaw
	var f := angle_difference(_ayak, yaw)
	if hava or kol.yerinde(): _ayak = rotate_toward(_ayak, yaw, dt * 9); _doner = false
	elif Vector2(h.x, h.z).length() > .5: _ayak = rotate_toward(_ayak, yaw, dt * (3 + absf(f) * 14)); _doner = false
	else: # dururken gövde döner, ayaklar geride kalır; fark büyüyünce adım atıp yetişir
		if absf(f) > .80: _doner = true
		elif absf(f) < .04: _doner = false
		if _doner: _ayak = rotate_toward(_ayak, yaw, dt * 4.2)
	f = angle_difference(_ayak, yaw)
	if absf(f) > 1.25: _ayak = yaw - signf(f) * 1.25
	rotation.y = _ayak; nisan.burul = angle_difference(_ayak, yaw); var y := Basis(Vector3.UP, -_ayak) * h; hizi = hizi.lerp(Vector2(y.x, -y.z), 1 - exp(-dt * 14)); cuk = cuk_; nisan.egim = egim; kol.egim = egim; kol.cuk = cuk
	var v := hizi.length()
	if v > .3: _yonver(atan2(hizi.x, hizi.y), dt)
	var a := (signf(_yon) * maxf(absf(_yon), GERI)) if _geri else clampf(_yon, -PI / 2, PI / 2); ayaklar.kalan = angle_difference(a, _yon); ayaklar.duruyor = v < .3 and not hava and _yuru < .3 and kol.rahat <= 0
	var d := Vector2(sin(a), cos(a)); _yuru = move_toward(_yuru, smoothstep(.15, 1.3, v), dt / .15)
	agac["parameters/adim/blend_position"] = d * clampf(v, YURU * 1.001, KOS); agac["parameters/cokadim/blend_position"] = d * COK
	agac["parameters/hiz/scale"] = clampf(v / clampf(v, YURU, KOS), .35, 1.25); agac["parameters/cokhiz/scale"] = clampf(v / COK, .4, 1.6)
	agac["parameters/ayakta/blend_amount"] = _yuru; agac["parameters/cokuk/blend_amount"] = _yuru; agac["parameters/boy/blend_amount"] = smoothstep(0, 1, cuk)
	var al := "parameters/cokadim/" if cuk > .5 else "parameters/adim/"; var e: float = agac[al + "current_position"] / maxf(agac[al + "current_length"], .01); basti = _yuru > .5 and int(e * 2) != int(evre * 2); evre = e
	ucus = move_toward(ucus, 1.0 if hava else 0.0, dt / (.21 if hava else .10)); agac["parameters/ucus/blend_amount"] = smoothstep(0, 1, ucus)
# İleri ve geri koşunun ayak düzeni ayrıdır, ikisi karıştırılmaz: arada kalan yönlerde biri seçilir, bacaklar kalan açı kadar döner. Yön birden değişince poz yumuşatılır
const GERI := PI * .75
func _yonver(a: float, dt: float) -> void:
	var g := absf(a) > (1.80 if _geri else 2.05)
	if g != _geri or absf(angle_difference(_yon, a)) > .9: _yon = a; _geri = g; ayaklar.basla()
	else: _yon = wrapf(rotate_toward(_yon, a, dt * 10), -PI, PI)
func dondur() -> void: # ölünce: hareket durur, omurganın o anki eğimi pozda kalır
	agac.active = false
	if nisan.active: nisan.active = false; kol.active = false; ayaklar.active = false; ayaklar._process_modification_with_delta(0); nisan._process_modification_with_delta(0); kol._process_modification_with_delta(0)
func canlan() -> void: _ayak = INF; isk.reset_bone_poses(); agac.active = true; ayaklar.active = true; ayaklar.sifirla(); _yuru = 0; nisan.active = true; kol.active = true
func ates(el := false) -> void: # el: atıştan sonra sürgüyü ya da pompayı elle çeker
	nisan.tep.it(Vector3(1.1, 0, 0))
	if el: kol.oyna("ates")
	else: kol.atis()
# yon: merminin gidiş yönü (dünya)
func vuruldu(yon: Vector3, kafa: bool) -> void:
	var y := Basis(Vector3.UP, -rotation.y) * yon; nisan.sars.it(Vector3(y.z, 0, -y.x) * (5.5 if kafa else 3.2) + Vector3(0, randf_range(-1, 1), 0))
var orta: Vector3: # gövdenin ortası (düşerken de)
	get: return isk.global_transform * isk.get_bone_global_pose(isk.find_bone("pelvis")).origin
func nokta(k: String) -> Vector3:
	var q: Array = bilgi.nokta[k]; return silah.global_transform * Vector3(q[0], q[1], q[2])
