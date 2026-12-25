class_name Izle
extends Camera3D
# Öldükten sonraki kamera: önce düştüğü yerde kalır, sonra takım arkadaşını kendi gözünden izler
const DUSME := 1.9 # izlemeye geçmeden önceki süre
var w: Dunya
var elde := Elde.new()
var alev := Alev.new(true, Efekt.EL_K)
var kim: Oteki = null
var gecen := 0.0
var _o := Vector3.ZERO # öldüğü andaki göz
var _yaw := 0.0
var _pitch := 0.0
var _goz := 0.0
var _fz := 0.0 # izlenenin adım sayacı
var _dol := false
var _dolbos := false
var durb := 0 # izlenenin dürbün basamağı
var aci := 74.0 # dürbünsüz görüş açısı
var _kur := false
var _coz := false
var _eld := 0
func _init(d: Dunya) -> void: w = d; near = .03; far = 600; add_child(elde); elde.silah.add_child(alev); elde.visible = false
var _olen: Oteki # düşen: izlemeye geçene kadar ona arkasından bakılır
func ol(o: Oteki, goz: Vector3, yaw: float, pitch: float, acı: float) -> void: _olen = o; _o = goz; _yaw = yaw; _pitch = pitch; gecen = 0; aci = acı; fov = acı; sec(null); global_position = goz; make_current()
func sec(o: Oteki) -> void:
	if kim == o: return
	if kim: kim.gizle(false)
	kim = o; elde.visible = o != null; durb = 0; fov = aci
	if o == null: return
	o.gizle(true); elde.takim(o.b.tk); _yaw = o.yaw; _pitch = o.pitch; _goz = lerpf(Govde.GOZ_AYAK, Govde.GOZ_CUK, o.cuk); _dol = o.dol; _kur = false; _coz = false; _silah()
func _silah() -> void:
	if kim.sil == "": return
	elde.sec(kim.sil, kim.kap()); elde.oyna("dur", 0); _katman(elde); _eld = 0
	if elde.bilgi.nokta.has("namlu"): var q: Array = elde.bilgi.nokta.namlu; alev.position = Vector3(q[0], q[1], q[2])
func _katman(n: Node) -> void:
	if n is VisualInstance3D: n.layers = Efekt.EL_K
	for c in n.get_children(): _katman(c)
func ates(s: Dictionary) -> void:
	elde.ates(s)
	if not s.has("sessiz"): alev.yak(.30 if s.tur != "tabanca" else .2)
func el_yeri(a: String) -> Vector3: var v := global_transform.affine_inverse() * elde.nokta(a); var o := tan(deg_to_rad(fov) / 2) / tan(deg_to_rad(Elde.ACI) / 2); return global_transform * Vector3(v.x * o, v.y * o, v.z)
func guncelle(dt: float) -> void:
	gecen += dt
	if kim == null: # göz gövdeden ayrılır, arkadan ve biraz yukarıdan düşene bakar
		var t := smoothstep(0, .6, gecen); var p := (_olen.k.orta if is_instance_valid(_olen) and _olen.dus else _o - Vector3(0, 1.3, 0)) + Vector3(0, .25, 0); var y := p + Basis(Vector3.UP, _yaw) * Vector3(.35, .95, 2.1); var c := w.isin(p, y)
		if c: y = c.position + (p - y).normalized() * .2
		global_position = _o.lerp(y, t); var q := Quaternion(Basis.from_euler(Vector3(_pitch, _yaw, 0))); var u := p - global_position
		if u.length_squared() > .01 and absf(u.normalized().y) < .99: q = q.slerp(Quaternion(Basis.looking_at(u)), t)
		global_basis = Basis(q); return
	if kim.coz != _coz:
		_coz = kim.coz
		if _coz: elde.cozme(kim.b.get("kit", false)); _katman(elde)
		else: _silah()
	if elde.ad != Ayar.model(kim.sil) and not _coz: _silah()
	if kim.kur != _kur: _kur = kim.kur; elde.oyna("kur" if _kur else "dur", .1)
	if kim.eld != _eld:
		_eld = kim.eld
		if _eld: elde.oyna(["pim", "at", "altat"][_eld - 1], .06)
	elde.bos = kim.bos
	if kim.dol != _dol:
		var tek := Ayar.silah(kim.sil).has("tekTek")
		if kim.dol:
			_dolbos = kim.bos
			if tek: elde.tek(99, _dolbos)
			else: elde.oyna("doldurbos" if _dolbos and elde.kit.has_animation("doldurbos") else "doldur", .08)
		elif tek: elde.tek_yeter()
	if kim.durb != durb: durb = kim.durb; elde.visible = durb == 0
	fov = lerpf(fov, Oyuncu.dikey(Ayar.silah(kim.sil).durbun[durb - 1]) if durb and Ayar.silah(kim.sil).has("durbun") else aci, 1 - exp(-dt * 32))
	_dol = kim.dol; var q := 1 - exp(-dt * 30); var dy := angle_difference(_yaw, kim.yaw) * q; var dp := (kim.pitch - _pitch) * q; _yaw = wrapf(_yaw + dy, -PI, PI); _pitch += dp; _goz = lerpf(_goz, lerpf(Govde.GOZ_AYAK, Govde.GOZ_CUK, kim.cuk), 1 - exp(-dt * 14)); global_position = Vector3(kim.y.x, kim._yy + _goz, kim.y.z); rotation = Vector3(_pitch, _yaw, 0)
	var v := Vector2(kim.h.x, kim.h.z).length(); _fz += dt * 3.33 * sqrt(v / 5.46); _fz += wrapf(kim.k.evre * 2 - _fz, -1, 1) * (1 - exp(-dt * 8)) # bacakların evresini izler
	elde.guncelle(dt, {"hiz": minf(1, v / 6.2), "yer": kim.yerde, "fz": _fz, "dx": -dy, "dy": -dp, "cuk": kim.cuk, "inis": 0.0})
