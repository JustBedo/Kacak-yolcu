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
var _dol := false
func _init(d: Dunya) -> void: w = d; near = .03; far = 600; add_child(elde); elde.silah.add_child(alev); elde.visible = false
func ol(goz: Vector3, yaw: float, pitch: float, acı: float) -> void: _o = goz; _yaw = yaw; _pitch = pitch; gecen = 0; fov = acı; sec(null); global_position = goz; make_current()
func sec(o: Oteki) -> void:
	if kim == o: return
	if kim: kim.gizle(false)
	kim = o; elde.visible = o != null
	if o == null: return
	o.gizle(true); elde.takim(o.b.tk); _yaw = o.yaw; _pitch = o.pitch; _goz = lerpf(Govde.GOZ_AYAK, Govde.GOZ_CUK, o.cuk); _dol = o.dol; _silah()
func _silah() -> void:
	if kim.sil == "" or not ResourceLoader.exists("res://varlik/k_fp_%s_dur.res" % Elde.MODEL.get(kim.sil, kim.sil)): return
	elde.sec(kim.sil); elde.oyna("dur", 0); _katman(elde)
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
	if kim == null: # yere düşerken bakış yana yatar
		var t := smoothstep(0, .7, gecen); var o := w.isin(_o, _o - Vector3(0, 1.5, 0)); var ins := minf(1.38, _o.distance_to(o.position) - .16 if o else 1.38); global_position = _o - Vector3(0, ins * t, 0); rotation = Vector3(lerpf(_pitch, .10, t), _yaw, .24 * t); return
	if elde.ad != Elde.MODEL.get(kim.sil, kim.sil): _silah()
	if kim.dol and not _dol: elde.oyna("doldur", .08)
	_dol = kim.dol; var q := 1 - exp(-dt * 30); var dy := angle_difference(_yaw, kim.yaw) * q; var dp := (kim.pitch - _pitch) * q; _yaw = wrapf(_yaw + dy, -PI, PI); _pitch += dp; _goz = lerpf(_goz, lerpf(Govde.GOZ_AYAK, Govde.GOZ_CUK, kim.cuk), 1 - exp(-dt * 14)); global_position = Vector3(kim.y.x, kim._yy + _goz, kim.y.z); rotation = Vector3(_pitch, _yaw, 0)
	elde.guncelle(dt, {"hiz": minf(1, Vector2(kim.h.x, kim.h.z).length() / 6.2), "yer": kim.yerde, "dx": -dy, "dy": -dp, "cuk": kim.cuk, "inis": 0.0})
