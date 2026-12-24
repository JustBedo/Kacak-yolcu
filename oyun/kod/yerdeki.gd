class_name Yerdeki
extends Node3D
# Yerdeki eşya (silah, bomba): atıldığı yerden uçup hakemin bildirdiği yere oturur
signal carpti(p: Vector3, hiz: float)
var u: Atilan = null
var son: Vector3
var yaw: float
var w: Dunya
var _bir := 0.0
var _dur := Vector3.ZERO # yan yatmış duruş
var _don := Vector3.ZERO
func _init(d: Dunya, ad: String, p: Vector3, o: Vector3, h: Vector3, yaw_: float) -> void:
	w = d; son = p; yaw = yaw_; var m: String = Oteki.MODEL.get(ad, ad); var y := "res://veri/s_%s.json" % m
	if not FileAccess.file_exists(y): m = "kurt"; y = "res://veri/s_kurt.json"
	var b: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(y)); var ic := Node3D.new(); add_child(ic)
	for g in b.gruplar: var e := MeshInstance3D.new(); e.mesh = load("res://varlik/s_%s_%s.res" % [m, g]); e.layers = Efekt.KISI_K; ic.add_child(e); Malzeme.ver(e)
	if m != "c4": ic.rotation.z = PI / 2; ic.position.y = .035 # silah yan yatar
	if h.length() > .3: u = Atilan.new(o, h); position = o; _don = Vector3(randf_range(-6, 6), randf_range(-4, 4), 0)
	else: koy(p, yaw)
	rotation.y = yaw
func koy(p: Vector3, y: float) -> void: u = null; position = p; rotation = Vector3(0, y, 0); set_process(false)
func _process(dt: float) -> void:
	if u == null: set_process(false); return
	_bir += dt
	while _bir >= Atilan.DT:
		_bir -= Atilan.DT; var s := u.adim(w, .30)
		if s > 0: carpti.emit(u.y, s); _don *= .3
	position = u.y; rotation += _don * dt
	if u.dur or u.t > 3: koy(son, rotation.y)
func yan() -> void: pass
