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
var yuz: BombaYuz # bombanın göstergesi
var _yan := 0.0
var ad := ""
func _init(d: Dunya, ad_: String, p: Vector3, o: Vector3, h: Vector3, yaw_: float, kp := 0) -> void:
	w = d; ad = ad_; son = p; yaw = yaw_; var m := Ayar.model(ad); var b := Ayar.bilgi(m); var ic := Node3D.new(); var P := {}; add_child(ic)
	for g in b.gruplar.filter(func(q): return q != "cakmak" and (q != "fisek" or b.gruplar.has("sarjor"))): var e := MeshInstance3D.new(); e.name = g; e.mesh = load("res://varlik/s_%s_%s.res" % [m, g]); e.layers = Efekt.KISI_K; ic.add_child(e); Kaplama.ver(e, m, kp); P[g] = e
	if m == "c4": yuz = BombaYuz.new(b.nokta, P.led, false); ic.add_child(yuz); yuz.get_child(0).layers = Efekt.KISI_K; yuz.yaz(" ")
	else: ic.rotation.z = PI / 2; ic.position.y = .035 # silah yan yatar
	if h.length() > .3: u = Atilan.new(o, h); position = o; _don = Vector3(randf_range(-6, 6), randf_range(-4, 4), 0)
	else: koy(p, yaw)
	rotation.y = yaw
func koy(p: Vector3, y: float) -> void: u = null; position = p; rotation = Vector3(0, y, 0); set_process(yuz != null)
func _process(dt: float) -> void:
	if _yan > 0: _yan -= dt; if _yan <= 0: yuz.yak(false)
	if u == null: set_process(yuz != null); return
	_bir += dt
	while _bir >= Atilan.DT:
		_bir -= Atilan.DT; var s := u.adim(w, .30)
		if s > 0: carpti.emit(u.y, s); _don *= .3
	position = u.y; rotation += _don * dt
	if u.dur or u.t > 3: koy(son, rotation.y)
func yan() -> void: yuz.yaz("-------"); yuz.yak(true); _yan = .12 # kurulu bombanın her vuruşu
func sus() -> void: _yan = 0; yuz.yaz(" "); yuz.yak(false) # çözüldü
