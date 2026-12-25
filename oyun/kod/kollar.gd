class_name Kollar
extends SkeletonModifier3D
# Üçüncü şahısta kollar ve silah: sol eli silahın üstündeki yerine oturtur; doldurma, çekme, bıçaklama, bomba kurma gibi
# hareketleri birinci şahıs kayıtlarından okuyup gövdenin kollarına uygular (her silah için ayrı bir gövde hareketi gerekmez)
signal olay(ad: String) # hareketin içindeki an: şarjör çıktı, tuşa basıldı ...
const HZ := 30.0
const PARMAK := ["thumb", "index", "middle", "ring", "pinky"]
const TUTUS := ["kurt", "kumru", "karambit", "c4"] # duruş hareketleri bu silahlarla kuruldu, parmakları zaten yerinde

# bir birinci şahıs hareketinin silaha göre okunmuş hali
class Kayit extends RefCounted:
	var sure := 0.0
	var n := 0
	var yer := PackedVector3Array() # silahın göz eksenindeki kayması (duruşa göre)
	var don: Array[Quaternion] = []
	var ham: Array[Transform3D] = [] # silahın göz eksenindeki yeri
	var el := [[], []] # 0 sağ, 1 sol: el kemiğinin silahtaki yeri
	var par := [[], []] # kare başına 15 parmak kemiği
	var parca := {} # şarjör, sürgü ...: kare başına yer
	var olay := []
static var _kayit := {}
static func kayit(model: String, klip: String) -> Kayit:
	var ad := "%s_%s" % [model, klip]
	if not _kayit.has(ad): _kayit[ad] = _oku(model, klip)
	return _kayit[ad]
static func _oku(model: String, klip: String) -> Kayit:
	var y := "res://varlik/k_fp_%s_%s.res" % [model, klip]; var y0 := "res://varlik/k_fp_%s_dur.res" % model
	if not ResourceLoader.exists(y) or not ResourceLoader.exists(y0): return null
	var a: Animation = Depo.al(y); var s: Skeleton3D = (Depo.al("res://varlik/iskelet.scn") as PackedScene).instantiate(); var k := Kayit.new(); var d := _iz(Depo.al(y0), "silah", 0, Transform3D()); k.sure = a.length; k.n = int(a.length * HZ) + 1; k.olay = a.get_meta("olay", [])
	var zincir := []; var pk := []
	for q in ["r", "l"]:
		var l := []; var i := s.find_bone("hand_" + q)
		while i >= 0: l.push_front(i); i = s.get_bone_parent(i)
		zincir.append(l); var p := []
		for a_ in PARMAK: for j in 3: p.append(s.find_bone("%s_0%d_%s" % [a_, j + 1, q]))
		pk.append(p)
	var adlar := []
	for t in a.get_track_count(): var u := String(a.track_get_path(t)); if u.begins_with("silah/") and a.track_get_type(t) == Animation.TYPE_POSITION_3D: adlar.append(u.trim_prefix("silah/"))
	for x in adlar: k.parca[x] = []
	for f in k.n:
		var t := minf(f / HZ, a.length); var W := _iz(a, "silah", t, Transform3D()); var ters := W.affine_inverse(); k.ham.append(W); k.yer.append(W.origin - d.origin); k.don.append((W.basis * d.basis.inverse()).get_rotation_quaternion())
		for q in 2:
			var g := Transform3D()
			for i: int in zincir[q]: g *= _iz(a, "Iskelet:" + s.get_bone_name(i), t, s.get_bone_rest(i))
			k.el[q].append((ters * g).orthonormalized()); var p: Array[Quaternion] = []
			for i: int in pk[q]: p.append(_iz(a, "Iskelet:" + s.get_bone_name(i), t, s.get_bone_rest(i)).basis.get_rotation_quaternion())
			k.par[q].append(p)
		for x: String in adlar: k.parca[x].append(_iz(a, "silah/" + x, t, Transform3D()))
	s.free(); return k
static func _iz(a: Animation, yol: String, t: float, yok: Transform3D) -> Transform3D:
	var r := a.find_track(NodePath(yol), Animation.TYPE_ROTATION_3D); var p := a.find_track(NodePath(yol), Animation.TYPE_POSITION_3D)
	return Transform3D(Basis(a.rotation_track_interpolate(r, t)) if r >= 0 else yok.basis, a.position_track_interpolate(p, t) if p >= 0 else yok.origin)

var silah: Node3D # sağ el kemiğine bağlı düğüm
var parca := {} # ad -> silahın parçası
var egim := 0.0 # yukarı bakış: silahın kayması bakışla birlikte döner
var birak := 0.0 # 0-1: silah yere, ayakların önüne iner
var rahat := 0.0 # 0-1: silah nişandan iner, gövdenin önünde çapraz taşınır (tanıtım ve maç sonu)
var tasima := "tufek" # taşıma biçimi: TASI
var _yere := false # bomba kuruluyor: hareketin sonunda yerde kalır
var _pimli := false # el bombası
var _cozme := false # bomba çözüyor: iki el yerdeki bombanın üstünde, hareket döner
var cuk := 0.0
var nisan # Karakter.Nisan: gövdenin dönüşü
var _klip := ""
var _sav := 0.0 # atış yayının ağırlığı
var _solu := 0.0 # sol kolun öne uzanması
var _tut := false # pim çekme ve atış: son karede bekler
var _sarjor := false
var _tek := false # fişekleri tek tek dolduruyor
var _elde_fisek := false # fişek yalnız doldururken görünür (şarjörsüz silah)
var _eldeki := Vector3.ZERO # şarjörün eldeki kayması (silahta)
var _bel := -1
var _gogus := -1
var _cep: Vector3 # yelekteki şarjörlük, bel kemiğinde
var _model := ""
var _elde: Transform3D
var _sag: Transform3D # sağ elin silahtaki yeri
var _sol: Transform3D
var _solvar := false
var _parmak := [[], []] # tutuş: 15 dönme
var _k: Kayit = null
var _t := 0.0
var _hiz := 1.0
var _g := 0.0 # ağırlık
var _cik := false
var _olay := []
var _at: Kayit = null # yalnız parçalar oynar (ateş)
var _att := 0.0
var _b := [] # kemik sıraları: köprücük, üst kol, ön kol, el, üst burulma, ön burulma, orta burulma
var _pk := []
var _don := [] # dinlenme dönmeleri

func tut(model: String, bilgi: Dictionary, s: Node3D, p: Dictionary) -> void:
	_model = model; silah = s; parca = p; _elde = Transform3D(_mat(bilgi.elde)); _sag = _elde.affine_inverse(); _solvar = bilgi.has("sol"); _k = null; _at = null; _g = 0; _olay = []; birak = 0; silah.transform = _elde; _tek = false; _elde_fisek = bilgi.gruplar.has("fisek") and not bilgi.gruplar.has("sarjor"); _son = ""
	if _elde_fisek: p.fisek.visible = false
	_pimli = p.has("halka") or p.has("cakmak")
	if p.has("cakmak"): p.cakmak.visible = false
	if _solvar: _sol = _mat(bilgi.sol)
	_parmak = [_dort(bilgi.get("sagp", [])), _dort(bilgi.get("solp", []))]
static func _mat(t: Array) -> Transform3D: return Transform3D(Basis(Vector3(t[0], t[4], t[8]), Vector3(t[1], t[5], t[9]), Vector3(t[2], t[6], t[10])), Vector3(t[3], t[7], t[11]))
static func _dort(l: Array) -> Array[Quaternion]:
	var r: Array[Quaternion] = []
	for q in l: r.append(Quaternion(q[0], q[1], q[2], q[3]).normalized())
	return r
func oyna(klip: String, hiz := 1.0) -> void:
	var y := kayit(_model, klip)
	if y == null: return
	_k = y; _klip = klip; _t = 0; _hiz = hiz; _cik = false; _olay = y.olay.duplicate(); _yere = klip == "kur"; _tut = klip in ["pim", "at", "altat"]; _sarjor = klip.begins_with("dol"); _eldeki = Vector3.ZERO; birak = 0; _tek = klip == "dolbas" or klip == "dolbir" and _tek; _cozme = _model == "pense"
	if _cozme: parca.govde.visible = klip != "elle"
func yeter(bosdu: bool) -> void: # tek tek doldurma bitti: eldeki fişeği tak, tutuşa dön
	if _tek: _tek = false; _son = "dolsonbos" if bosdu else "dolson"
var _son := ""
func kes() -> void: _cik = true; _olay = []
func yerinde() -> bool: return _k != null and (_cozme or _yere) # ayaklar bombaya dönük kalır
func atis() -> void:
	_son = ""
	if _k == null: _at = kayit(_model, "ates"); _att = 0

func _kur(s: Skeleton3D) -> void:
	for q in ["r", "l"]:
		var l := PackedInt32Array(); for a in ["clavicle_", "upperarm_", "lowerarm_", "hand_", "upperarm_twist_", "lowerarm_twist_", "lowerarm_orta_"]: l.append(s.find_bone(a + q))
		_b.append(l); _don.append(Array(l).map(func(i): return s.get_bone_global_rest(i).basis.orthonormalized())); var p := PackedInt32Array()
		for a in PARMAK: for j in 3: p.append(s.find_bone("%s_0%d_%s" % [a, j + 1, q]))
		_pk.append(p)
	_gogus = s.find_bone("spine_03"); _bel = s.find_bone("spine_02"); var r := s.get_bone_global_rest(_bel); _cep = r.affine_inverse() * (r.origin + Vector3(-.13, .0, -.215))
func _process_modification_with_delta(dt: float) -> void:
	var s := get_skeleton()
	if _b.is_empty(): _kur(s)
	if silah == null: return
	if _at: # sürgü, tetik
		_att += dt
		if _att >= _at.sure: _parcalar(null, 0, 0, 0); _at = null
		else: var u := _att * HZ; _parcalar(_at, int(u), mini(int(u) + 1, _at.n - 1), u - int(u))
	if _k:
		_t += dt * _hiz
		while _olay and _t >= float(_olay[0][0]): var o: String = _olay[0][1]; _olay.remove_at(0); olay.emit(o)
		if _cozme:
			if _t >= _k.sure: _t = fmod(_t, _k.sure); _olay = _k.olay.duplicate()
		elif _yere: birak = smoothstep(2.5, 3.1, _t) * _g; _t = minf(_t, _k.sure - .001)
		elif _tut: _t = minf(_t, _k.sure - .001)
		if _t >= _k.sure and (_tek or _son): var a := "dolbir" if _tek else _son; _son = ""; oyna(a)
		if _t >= _k.sure or _cik and _g <= 0: _k = null; _g = 0; _parcalar(null, 0, 0, 0); silah.transform = _elde
		else: _g = move_toward(_g, 0.0 if _cik else 1.0, dt / .10)
	if _k == null:
		if _sav > 0: _sav = 0; nisan.ek = Vector3.ZERO
		if rahat > 0: _tasi(s)
		elif _solvar: var H := s.get_bone_global_pose(_b[0][3]) * _elde * _sol; _coz(s, 1, H)
		if not _model in TUTUS: for q in 2: _parmakla(s, q, _parmak[q])
		return
	var u := clampf(_t * HZ, 0, _k.n - 1); var i := int(u); var j := mini(i + 1, _k.n - 1); var f := u - i
	if _cozme: _bombada(s, i, j, f); return
	var W := s.get_bone_global_pose(_b[0][3]) * _elde; var E := Basis(Vector3.RIGHT, egim); var D := E * Basis(Quaternion.IDENTITY.slerp(_k.don[i].slerp(_k.don[j], f), _g)) * E.inverse()
	W = Transform3D(D * W.basis, W.origin + E * _k.yer[i].lerp(_k.yer[j], f) * _g)
	if _pimli: W = _savur(s, W, E)
	if birak > 0: W = W.interpolate_with(Transform3D(Basis(), Vector3(0, .02, -.45)), birak)
	var Hr := W * _sag.interpolate_with((_k.el[0][i] as Transform3D).interpolate_with(_k.el[0][j], f), _g); var r := _coz(s, 0, Hr); silah.transform = r.affine_inverse() * W
	if _solvar:
		var Hl := W * _sol.interpolate_with((_k.el[1][i] as Transform3D).interpolate_with(_k.el[1][j], f), _g)
		if _sarjor: # silahtan uzaklaşan el, içindeki şarjörle birlikte yelekteki şarjörlüğe iner
			var y := Hl.origin; Hl.origin = y.lerp(s.get_bone_global_pose(_bel) * _cep, .9 * smoothstep(.27, .40, y.distance_to(W.origin)) * _g); _eldeki = W.basis.inverse() * (Hl.origin - y)
		_coz(s, 1, Hl)
	var solg := _g
	if _pimli: # el bombası: sol el silaha yaklaşınca (pim, çakmak) kayıttaki yerine gelir, uzaktayken gövdeyle salınır
		var E1 := (_k.el[1][i] as Transform3D).interpolate_with(_k.el[1][j], f); solg = _g * (1 - smoothstep(.17, .33, E1.origin.length()))
		if solg > .001: _coz(s, 1, s.get_bone_global_pose(_b[1][3]).interpolate_with(W * E1, solg * (1 - _solu)))
		if _solu > .001: _uzat(s, E)
	for q in (2 if _solvar or _pimli and solg > .001 else 1):
		if q == 1 and _pimli: _parmak[1] = _dort(range(15).map(func(x): var h := s.get_bone_pose_rotation(_pk[1][x]); return [h.x, h.y, h.z, h.w]))
		var l: Array[Quaternion] = []; var a: Array = _k.par[q][i]; var b: Array = _k.par[q][j]; var t: Array = _parmak[q]
		for x in 15: var y: Quaternion = (a[x] as Quaternion).slerp(b[x], f); l.append((t[x] as Quaternion).slerp(y, _g if q == 0 or not _pimli else solg) if t else y)
		_parmakla(s, q, l)
	_parcalar(_k, i, j, f)
	for a in ["sarjor", "fisek"]:
		if parca.has(a): parca[a].position += _eldeki; parca[a].visible = _eldeki.length_squared() < .012 # şarjörlüğe giren şarjör gözden kaybolur
# taşıma: [namlunun yönü, silahın üstünün yönü, göğse göre yeri, sağ dirseğin yönü, sol dirseğin yönü] (iskelet ekseninde: x sağ, y yukarı, -z ileri)
const TASI := {"omuz": [Vector3(-.14, -.50, -.85), Vector3(0, .86, -.50), Vector3(.075, .085, -.27), Vector3(.45, -.80, .40), Vector3(-.22, -.95, .12)], "gogus": [Vector3(-.62, -.20, -.76), Vector3(-.10, .95, -.20), Vector3(.01, .125, -.33), Vector3(.68, -.70, .20), Vector3(-.30, -.95, 0)],
	"yukari": [Vector3(.08, .72, -.69), Vector3(0, .69, .72), Vector3(.165, .05, -.31), Vector3(.55, -.80, .25), Vector3(-.25, -.95, -.1)], "tabanca": [Vector3(-.10, -.42, -.90), Vector3(0, .90, -.42), Vector3(.02, .10, -.40), Vector3(.45, -.86, .22), Vector3(-.45, -.88, .15)], "nisan": []}
var _bas := -1
func _tasi(s: Skeleton3D) -> void:
	var o := smoothstep(0, 1, rahat); _dikel(s, o * (1 - cuk)); var g := s.get_bone_global_pose(_gogus).origin; var q: Array = TASI[tasima]
	if q.is_empty(): # nişan ya da bıçak duruşu: yalnız dizler açılır
		if _solvar: _coz(s, 1, s.get_bone_global_pose(_b[0][3]) * _elde * _sol)
		return
	var z: Vector3 = -q[0].normalized(); var x: Vector3 = q[1].cross(z).normalized(); var W := s.get_bone_global_pose(_b[0][3]) * _elde
	if _bas < 0: _bas = s.find_bone("head")
	var B := s.get_bone_global_pose(_bas).basis.orthonormalized(); B = B.slerp(s.get_bone_global_rest(_bas).basis.orthonormalized(), o * .85); s.set_bone_pose_rotation(_bas, (s.get_bone_global_pose(s.get_bone_parent(_bas)).basis.orthonormalized().inverse() * B).get_rotation_quaternion()) # yanağını dipçikten kaldırır
	W = W.interpolate_with(Transform3D(Basis(x, z.cross(x), z), g + q[2]), o); var r := _coz(s, 0, W * _sag, q[3], o); silah.transform = r.affine_inverse() * W
	if _solvar: _coz(s, 1, W * _sol, q[4], o)
# dizler açılır: kalça yükselir, ayaklar yerinde kalır
var _bac := []
func _dikel(s: Skeleton3D, g: float) -> void:
	if _bac.is_empty():
		for q in ["r", "l"]: _bac.append([s.find_bone("thigh_" + q), s.find_bone("calf_" + q), s.find_bone("foot_" + q)])
	var kal := s.get_bone_parent(_bac[0][0]); var P := s.get_bone_global_pose(kal); var F := _bac.map(func(b): return s.get_bone_global_pose(b[2])); var yuk := .12
	for i in 2:
		var A := s.get_bone_global_pose(_bac[i][0]).origin; var B := s.get_bone_global_pose(_bac[i][1]).origin; var C: Vector3 = F[i].origin; var L := (A.distance_to(B) + B.distance_to(C)) * .988; var r := Vector2(C.x - A.x, C.z - A.z).length(); yuk = minf(yuk, sqrt(maxf(0, L * L - r * r)) - (A.y - C.y))
	P.origin.y += maxf(0, yuk) * g; var ust := s.get_bone_parent(kal); s.set_bone_pose_position(kal, (s.get_bone_global_pose(ust) if ust >= 0 else Transform3D()).affine_inverse() * P.origin)
	for i in 2:
		var b: Array = _bac[i]; var A := s.get_bone_global_pose(b[0]); var B := s.get_bone_global_pose(b[1]); var v := B.origin - A.origin; var w := s.get_bone_global_pose(b[2]).origin - B.origin; var h: Vector3 = F[i].origin - A.origin; var a := v.length(); var c := w.length(); var m := minf(h.length(), (a + c) * .999); var u := h.normalized()
		var k := (v - u * v.dot(u)).normalized(); var x := (a * a + m * m - c * c) / (2 * m); var v1 := u * x + k * sqrt(maxf(0, a * a - x * x)); var w1 := u * m - v1; var A1 := Basis(Quaternion(v.normalized(), v1.normalized())) * A.basis; var B1 := Basis(Quaternion(w.normalized(), w1.normalized())) * B.basis
		s.set_bone_pose_rotation(b[0], (P.basis.inverse() * A1).get_rotation_quaternion()); s.set_bone_pose_rotation(b[1], (A1.inverse() * B1).get_rotation_quaternion()); s.set_bone_pose_rotation(b[2], (B1.inverse() * F[i].basis).get_rotation_quaternion())
# bomba çözerken eller: birinci şahıs kaydı, eğilen başın önünde yere yakın bir yere taşınır
const KESIM := Vector3(-.035, -.137, -.449) # kablonun kesildiği yer (göz ekseninde)
func _bombada(s: Skeleton3D, i: int, j: int, f: float) -> void:
	var c := smoothstep(0, 1, cuk); var B := Basis(Vector3.RIGHT, lerpf(-.70, -.90, c)); var Y := Transform3D(B, Vector3(0, .74, -.60).lerp(Vector3(0, .33, -.56), c) - B * KESIM); var W := Y * _k.ham[i].interpolate_with(_k.ham[j], f); var g := smoothstep(0, 1, _g)
	for q in 2:
		var E := (_k.el[q][i] as Transform3D).interpolate_with(_k.el[q][j], f); _coz(s, q, s.get_bone_global_pose(_b[q][3]).interpolate_with(W * E, g)); var l: Array[Quaternion] = []
		for x in 15: l.append((_k.par[q][i][x] as Quaternion).slerp(_k.par[q][j][x], f))
		_parmakla(s, q, l)
		if q == 0: silah.transform = E.affine_inverse()
	_parcalar(_k, i, j, f)
# El bombası atışının gövdeye göre yayı: kol omzun arkasına kurulur, başın üstünden öne savrulur; alttan atışta kalçadan. Birinci şahıs kaydı eli ve parmakları verir
const AT_AN := .165
const ALT_AN := .235
func _savur(s: Skeleton3D, W: Transform3D, E: Basis) -> Transform3D:
	var S := s.get_bone_global_pose(_b[0][1]).origin; var L := _k.sure; var y := Vector3.ZERO; var aci := 0.0; var ek := Vector3.ZERO; var A := Vector3(.17, .17, .21); var EA := Vector3(.12, -.50, .06); _solu = 0
	match _klip:
		"pim": _sav = smoothstep(L * .62, L, _t); y = A; aci = 1.0; ek = EA; _solu = _sav
		"hazir": _sav = 1; y = A; aci = 1.0; ek = EA; _solu = 1
		"at":
			var u := clampf(_t / AT_AN, 0, 1); var d := smoothstep(0, 1, (_t - AT_AN) / .17); u = u * u * (1.7 - .7 * u); y = A.lerp(Vector3(.08, .46, -.06), u).lerp(Vector3(.08, .46, -.06).lerp(Vector3(-.03, .18, -.53), u), u).lerp(Vector3(-.27, -.30, -.36), d); aci = lerpf(1.0, -.45, u); ek = EA.lerp(Vector3(-.20, .30, -.04), u).lerp(Vector3(-.26, .46, -.06), d); _sav = 1 - smoothstep(AT_AN + .14, L, _t); _solu = _sav * (1 - u)
		"altat":
			var g := smoothstep(0, .12, _t); var u := smoothstep(.12, ALT_AN, _t); y = A.lerp(Vector3(.12, -.50, .20), g).lerp(Vector3(.02, -.26, -.50), u); aci = lerpf(1.0, -.2, g); ek = EA.lerp(Vector3(-.10, -.34, 0), g).lerp(Vector3(-.06, .22, 0), u); _sav = 1 - smoothstep(ALT_AN + .06, L, _t); _solu = _sav * (1 - g) * .6
		_: _sav = 0
	nisan.ek = ek * _sav
	if _sav <= 0: return W
	var B := E * Basis(Vector3.RIGHT, aci) * E.inverse() * W.basis; return Transform3D(W.basis.slerp(B, _sav), W.origin.lerp(S + Basis(Vector3.RIGHT, egim * .7) * y, _sav))
func _uzat(s: Skeleton3D, E: Basis) -> void: # sol kol hedefe doğru uzanır, bilek düz kalır
	var S := s.get_bone_global_pose(_b[1][1]).origin; var B := s.get_bone_global_pose(_b[1][2]).origin; var C := s.get_bone_global_pose(_b[1][3]); var H := S + E * Vector3(-.02, .02, -.47); var k := S + E * Vector3(-.10, -.16, -.20); var d := Basis(Quaternion((C.origin - B).normalized(), (H - k).normalized()))
	_coz(s, 1, C.interpolate_with(Transform3D(d * C.basis, H), _solu))
func _parcalar(k: Kayit, i: int, j: int, f: float) -> void:
	for a in parca:
		if a == "govde": continue
		(parca[a] as Node3D).visible = (_klip != "elle" if a == "cene" else a.ends_with("0")) if _cozme else not (a == "fisek" and _elde_fisek or a == "cakmak") or k != null and (_sarjor or a == "cakmak"); (parca[a] as Node3D).transform = (k.parca[a][i] as Transform3D).interpolate_with(k.parca[a][j], f) if k and k.parca.has(a) else Transform3D()
func _parmakla(s: Skeleton3D, q: int, l: Array) -> void:
	for i in l.size(): s.set_bone_pose_rotation(_pk[q][i], l[i])
# iki kemikli kol: el verilen yere gider, dirsek bulunduğu yana bükülür; burulma kemikleri yeniden dağıtılır. Dönen: elin vardığı yer
func _coz(s: Skeleton3D, q: int, H: Transform3D, kut := Vector3.ZERO, gk := 0.0) -> Transform3D: # kut: dirseğin bakacağı yön, gk: ne kadar
	var b: PackedInt32Array = _b[q]; var R: Array = _don[q]; var K := s.get_bone_global_pose(b[0]); var A := s.get_bone_global_pose(b[1]); var B := s.get_bone_global_pose(b[2]); var C := s.get_bone_global_pose(b[3])
	var v := B.origin - A.origin; var w := C.origin - B.origin; var a := v.length(); var c := w.length(); var h := H.origin - A.origin; var d := clampf(h.length(), absf(a - c) + .01, (a + c) * .998); var u := h.normalized()
	var k := v - u * v.dot(u); k = k.normalized() if k.length_squared() > 1e-6 else Vector3.DOWN; if gk > 0: k = _dik(k.lerp(_dik(kut, u), gk), u)
	var x := (a * a + d * d - c * c) / (2 * d); var v1 := u * x + k * sqrt(maxf(0, a * a - x * x)); var w1 := u * d - v1; var n0 := v.cross(w); var n1 := v1.cross(w1)
	var A1: Basis; var B1: Basis
	if n0.length_squared() > 1e-6 and n1.length_squared() > 1e-6: A1 = _eksen(v1, n1) * _eksen(v, n0).transposed() * A.basis; B1 = _eksen(w1, n1) * _eksen(w, n0).transposed() * B.basis
	else: A1 = Basis(Quaternion(v.normalized(), v1.normalized())) * A.basis; B1 = Basis(Quaternion(w.normalized(), w1.normalized())) * B.basis
	A1 = A1.orthonormalized(); B1 = B1.orthonormalized(); var H1 := H.basis.orthonormalized()
	s.set_bone_pose_rotation(b[1], (K.basis.inverse() * A1).get_rotation_quaternion()); s.set_bone_pose_rotation(b[2], (A1.transposed() * B1).get_rotation_quaternion()); s.set_bone_pose_rotation(b[3], (B1.transposed() * H1).get_rotation_quaternion())
	# ön kol: elin burulması bileğe doğru artar; üst kol: omuz ucu burulmadan izler
	var e: Vector3 = (s.get_bone_global_rest(b[3]).origin - s.get_bone_global_rest(b[2]).origin).normalized(); var D: Quaternion = ((B1 * R[2].transposed()).transposed() * (H1 * R[3].transposed())).get_rotation_quaternion(); var t := wrapf(2 * atan2(Vector3(D.x, D.y, D.z).dot(e), D.w), -PI, PI); var y: Basis = R[2].transposed()
	s.set_bone_pose_rotation(b[5], (y * Basis(e, t) * R[5]).get_rotation_quaternion()); s.set_bone_pose_rotation(b[6], (y * Basis(e, t / 2) * R[6]).get_rotation_quaternion())
	var g: Vector3 = (s.get_bone_global_rest(b[2]).origin - s.get_bone_global_rest(b[1]).origin).normalized(); var kt: Basis = R[0].transposed(); var G: Vector3 = (K.basis.orthonormalized() * kt).transposed() * (A1 * R[1].transposed()) * g
	s.set_bone_pose_rotation(b[4], (kt * Basis(Quaternion(g, G.normalized())) * R[4]).get_rotation_quaternion()); return Transform3D(H1, A.origin + u * d)
static func _dik(a: Vector3, u: Vector3) -> Vector3: return (a - u * a.dot(u)).normalized()
static func _eksen(x: Vector3, n: Vector3) -> Basis: var a := x.normalized(); var b := n.normalized(); return Basis(a, b, a.cross(b))
